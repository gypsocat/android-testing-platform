from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import tempfile
import threading
import time
from pathlib import Path
from typing import Any

import requests

from tester.android.actions import AndroidAction, candidates
from tester.android.algorithms import StateGraph, create_explorer
from tester.android.device import AndroidDevice
from tester.android.properties import PropertyContext, load_properties, run_property
from tester.android.state import parse_xml, state_hash


class CancellationRequested(Exception):
    pass


class ApiClient:
    def __init__(self, server: str, worker_id: str, token: str | None, device_id: str | None) -> None:
        self.server, self.worker_id, self.device_id = server.rstrip("/"), worker_id, device_id
        self.session = requests.Session()
        if token:
            self.session.headers["X-Worker-Token"] = token

    def _post(self, path: str, **kwargs):
        response = self.session.post(f"{self.server}{path}", timeout=60, **kwargs)
        response.raise_for_status()
        return response

    def claim(self) -> dict[str, Any] | None:
        return self._post("/api/android-worker/tasks/claim", json={"worker_id": self.worker_id, "device_id": self.device_id}).json()

    def heartbeat(self, task_id: int) -> dict[str, bool]:
        response = self._post(f"/api/android-worker/tasks/{task_id}/heartbeat", json={"worker_id": self.worker_id, "device_id": self.device_id})
        payload = response.json()
        return {"cancel_requested": bool(payload.get("cancel_requested")), "pause_requested": bool(payload.get("pause_requested"))}

    def download(self, task: dict[str, Any], destination: Path) -> None:
        response = self.session.get(f"{self.server}{task['download_url']}", params={"worker_id": self.worker_id}, timeout=120)
        response.raise_for_status()
        destination.write_bytes(response.content)
        if hashlib.sha256(destination.read_bytes()).hexdigest() != task["sha256"]:
            raise RuntimeError("Downloaded APK hash does not match task metadata")

    def event(self, task_id: int, event_type: str, message: str, payload: dict[str, Any]) -> None:
        self._post(f"/api/android-worker/tasks/{task_id}/events", params={"worker_id": self.worker_id}, json={"event_type": event_type, "message": message, "payload": payload})

    def artifact(self, task_id: int, path: Path) -> str:
        with path.open("rb") as source:
            response = self._post(f"/api/android-worker/tasks/{task_id}/artifacts", data={"worker_id": self.worker_id}, files={"artifact": (path.name, source)})
        return response.json()["url"]

    def complete(self, task_id: int, status: str, result: dict[str, Any], error: str | None = None) -> None:
        self._post(f"/api/android-worker/tasks/{task_id}/complete", params={"worker_id": self.worker_id}, json={"status": status, "result": result, "error_message": error})


def process_task(client: ApiClient, task: dict[str, Any]) -> None:
    task_id, device_id = task["task_id"], task["device_id"]
    stop = threading.Event()
    cancellation = threading.Event()
    pause = threading.Event()
    heartbeat = threading.Thread(target=lambda: _heartbeat_loop(client, task_id, stop, cancellation, pause), daemon=True)
    with tempfile.TemporaryDirectory(prefix=f"android-test-{task_id}-") as temporary:
        work_dir = Path(temporary)
        apk_path = work_dir / task["filename"]
        executed = 0
        states: set[str] = set()
        errors: list[dict[str, Any]] = []
        finding_fingerprints: set[str] = set()
        try:
            client.download(task, apk_path)
            control = client.heartbeat(task_id)
            if control["cancel_requested"]:
                raise CancellationRequested("Cancellation requested before Android test started")
            if control["pause_requested"]:
                pause.set()
            heartbeat.start()
            device = AndroidDevice(device_id)
            package_name = device.install(apk_path)
            installation = device.installation_diagnostics()
            client.event(task_id, "log", "APK installed", {"package_name": package_name, "installation": installation})
            rng = random.Random(task.get("seed"))
            algorithm = task.get("algorithm", "random")
            replay_actions = task.get("replay_actions") or []
            explorer = None if replay_actions else create_explorer(algorithm)
            graph = StateGraph()
            properties = load_properties() if task.get("enable_properties") else {}
            for case_index in range(1, task["test_cases"] + 1):
                _wait_if_paused(client, task_id, pause, cancellation)
                device.reset()
                for event_index in range(1, task["events_per_case"] + 1):
                    _wait_if_paused(client, task_id, pause, cancellation)
                    before_xml = device.wait_stable()
                    before_hash = state_hash(before_xml)
                    states.add(before_hash)
                    if replay_actions:
                        replay_index = executed
                        if replay_index >= len(replay_actions):
                            break
                        action = _action_from_payload(replay_actions[replay_index])
                    else:
                        options = candidates(parse_xml(before_xml), package_name, tuple(task.get("swipe_directions") or ["up"]))
                        weights = task.get("action_weights")
                        if algorithm == "random" and weights:
                            scores = [max(0.0, float(weights.get(item.kind, 1.0))) for item in options]
                            action = rng.choices(options, weights=scores, k=1)[0] if any(scores) else AndroidAction("back")
                        else:
                            action = explorer.choose(before_hash, options, graph, rng)
                    device.perform(action)
                    after_xml = device.wait_stable()
                    after_hash = state_hash(after_xml)
                    states.add(after_hash)
                    graph.add_edge(before_hash, action, after_hash)
                    executed += 1
                    prefix = f"case-{case_index:03d}-event-{event_index:04d}"
                    screenshot = work_dir / f"{prefix}.png"
                    hierarchy = work_dir / f"{prefix}.xml"
                    device.screenshot(screenshot)
                    hierarchy.write_text(after_xml, encoding="utf-8")
                    screenshot_url = client.artifact(task_id, screenshot)
                    hierarchy_url = client.artifact(task_id, hierarchy)
                    client.event(task_id, "action", f"Executed {action.kind}", {"case_index": case_index, "event_index": event_index, "algorithm": algorithm, "action": action.to_dict(), "before_state_hash": before_hash, "after_state_hash": after_hash, "screenshot_url": screenshot_url, "hierarchy_url": hierarchy_url})
                    def record_permission_grants(permission_count: int, permission_before_xml: str, permission_after_xml: str) -> None:
                        permission_prefix = f"case-{case_index:03d}-event-{event_index:04d}-permissions"
                        permission_screenshot = work_dir / f"{permission_prefix}.png"
                        permission_hierarchy = work_dir / f"{permission_prefix}.xml"
                        device.screenshot(permission_screenshot)
                        permission_hierarchy.write_text(permission_after_xml, encoding="utf-8")
                        permission_screenshot_url = client.artifact(task_id, permission_screenshot)
                        permission_hierarchy_url = client.artifact(task_id, permission_hierarchy)
                        client.event(task_id, "state", "Auto-allowed Android permissions", {"case_index": case_index, "event_index": event_index, "system": "permission_allow", "permission_count": permission_count, "before_state_hash": state_hash(permission_before_xml), "after_state_hash": state_hash(permission_after_xml), "screenshot_url": permission_screenshot_url, "hierarchy_url": permission_hierarchy_url})

                    permission_count = device.allow_permissions()
                    if permission_count:
                        permission_before_xml = after_xml
                        after_xml = device.wait_stable()
                        record_permission_grants(permission_count, permission_before_xml, after_xml)
                    def recover_target(current_xml: str) -> str:
                        if not device.ensure_target_app():
                            return current_xml
                        recovery_xml = device.wait_stable()
                        recovery_prefix = f"case-{case_index:03d}-event-{event_index:04d}-recovery"
                        recovery_screenshot = work_dir / f"{recovery_prefix}.png"
                        recovery_hierarchy = work_dir / f"{recovery_prefix}.xml"
                        device.screenshot(recovery_screenshot)
                        recovery_hierarchy.write_text(recovery_xml, encoding="utf-8")
                        recovery_screenshot_url = client.artifact(task_id, recovery_screenshot)
                        recovery_hierarchy_url = client.artifact(task_id, recovery_hierarchy)
                        client.event(task_id, "state", "Recovered target application", {"case_index": case_index, "event_index": event_index, "recovery": True, "before_state_hash": state_hash(current_xml), "after_state_hash": state_hash(recovery_xml), "screenshot_url": recovery_screenshot_url, "hierarchy_url": recovery_hierarchy_url})
                        return recovery_xml

                    after_xml = recover_target(after_xml)
                    after_hash = state_hash(after_xml)
                    states.add(after_hash)
                    if properties and rng.random() < float(task.get("property_probability", 0)):
                        property_name = rng.choice(list(properties))
                        def record_property_action(property_action: AndroidAction, property_before_xml: str, property_after_xml: str) -> None:
                            nonlocal executed
                            executed += 1
                            property_prefix = f"case-{case_index:03d}-event-{event_index:04d}-property-{executed:04d}"
                            property_screenshot = work_dir / f"{property_prefix}.png"
                            property_hierarchy = work_dir / f"{property_prefix}.xml"
                            device.screenshot(property_screenshot)
                            property_hierarchy.write_text(property_after_xml, encoding="utf-8")
                            property_screenshot_url = client.artifact(task_id, property_screenshot)
                            property_hierarchy_url = client.artifact(task_id, property_hierarchy)
                            client.event(task_id, "action", f"Property executed {property_action.kind}", {"case_index": case_index, "event_index": event_index, "algorithm": "property", "property_name": property_name, "action": property_action.to_dict(), "before_state_hash": state_hash(property_before_xml), "after_state_hash": state_hash(property_after_xml), "screenshot_url": property_screenshot_url, "hierarchy_url": property_hierarchy_url})

                        property_context = PropertyContext(package_name, before_xml, after_xml, before_hash, after_hash, action, device, record_property_action, device.allow_permissions, record_permission_grants)
                        property_result = run_property(property_name, properties[property_name], property_context)
                        recover_target(property_context.after_xml)
                        property_payload = {"case_index": case_index, "event_index": event_index, "action": action.to_dict(), **property_result}
                        client.event(task_id, "state", f"Property {property_name}: {property_result['status']}", property_payload)
                        if property_result["status"] in {"failed", "error"}:
                            finding = {"type": "property", "fingerprint": _finding_fingerprint("property", property_name, property_result.get("detail", "")), **property_payload}
                            if finding["fingerprint"] not in finding_fingerprints:
                                finding_fingerprints.add(finding["fingerprint"])
                                errors.append(finding)
                                client.event(task_id, "error", f"Property {property_name} failed", finding)
                    crash = device.crash_log()
                    if crash:
                        log_path = work_dir / f"{prefix}-logcat.txt"
                        log_path.write_text(crash, encoding="utf-8")
                        log_url = client.artifact(task_id, log_path)
                        finding = {"type": "crash", "fingerprint": _finding_fingerprint("crash", crash), "case_index": case_index, "event_index": event_index, "logcat_url": log_url, "state_hash": after_hash}
                        if finding["fingerprint"] not in finding_fingerprints:
                            finding_fingerprints.add(finding["fingerprint"])
                            errors.append(finding)
                            client.event(task_id, "error", "Target application FATAL EXCEPTION", finding)
                        break
            client.complete(task_id, "completed", {"package_name": package_name, "algorithm": algorithm, "installation": installation, "actions_executed": executed, "states_discovered": len(states), "errors": errors})
        except CancellationRequested as error:
            client.complete(task_id, "cancelled", {"actions_executed": executed, "states_discovered": len(states), "errors": errors}, str(error))
        except Exception as error:
            client.complete(task_id, "failed", {"actions_executed": executed, "states_discovered": len(states), "errors": errors}, str(error))
        finally:
            stop.set()


def _heartbeat_loop(client: ApiClient, task_id: int, stop: threading.Event, cancellation: threading.Event, pause: threading.Event) -> None:
    while not stop.wait(45):
        control = client.heartbeat(task_id)
        if control["cancel_requested"]:
            cancellation.set()
            return
        if control["pause_requested"]:
            pause.set()
        else:
            pause.clear()


def _wait_if_paused(client: ApiClient, task_id: int, pause: threading.Event, cancellation: threading.Event) -> None:
    while pause.is_set():
        if cancellation.is_set():
            raise CancellationRequested("Cancellation requested while Android test was paused")
        control = client.heartbeat(task_id)
        if control["cancel_requested"]:
            cancellation.set()
            raise CancellationRequested("Cancellation requested while Android test was paused")
        if not control["pause_requested"]:
            pause.clear()
            return
        time.sleep(2)
    if cancellation.is_set():
        raise CancellationRequested("Cancellation requested")


def _action_from_payload(payload: Any) -> AndroidAction:
    if not isinstance(payload, dict) or not isinstance(payload.get("kind"), str):
        raise ValueError("Recorded replay action is invalid")
    coordinates = payload.get("coordinates")
    if isinstance(coordinates, list) and len(coordinates) == 2:
        coordinates = tuple(int(value) for value in coordinates)
    elif not isinstance(coordinates, tuple):
        coordinates = None
    selector = payload.get("selector") if isinstance(payload.get("selector"), dict) else None
    text = payload.get("text") if isinstance(payload.get("text"), str) else None
    return AndroidAction(payload["kind"], selector, coordinates, text)


def _finding_fingerprint(kind: str, *parts: Any) -> str:
    normalized = "\n".join(str(part).strip() for part in parts)
    return hashlib.sha256(f"{kind}\n{normalized}".encode("utf-8")).hexdigest()[:32]


def main() -> None:
    parser = argparse.ArgumentParser(description="Android UI testing worker")
    parser.add_argument("--server", default=os.getenv("ANDROID_TEST_SERVER"), required=not os.getenv("ANDROID_TEST_SERVER"))
    parser.add_argument("--worker-id", default=os.getenv("ANDROID_WORKER_ID", os.environ.get("COMPUTERNAME", "android-worker")))
    parser.add_argument("--device-id", default=os.getenv("ANDROID_DEVICE_ID"), required=not os.getenv("ANDROID_DEVICE_ID"))
    parser.add_argument("--poll-seconds", type=float, default=3.0)
    args = parser.parse_args()
    client = ApiClient(args.server, args.worker_id, os.getenv("ANDROID_WORKER_TOKEN") or os.getenv("SOFTWARE_WORKER_TOKEN"), args.device_id)
    while True:
        try:
            task = client.claim()
            if task is None:
                time.sleep(args.poll_seconds)
            else:
                process_task(client, task)
        except KeyboardInterrupt:
            return
        except Exception as error:
            print(f"Android Worker API error: {error}", flush=True)
            time.sleep(args.poll_seconds)


if __name__ == "__main__":
    main()
