from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
import threading
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable


EDIT_VALUES = ("", "test", "123", "test@example.com", "中文测试")
SUPPORTED_CONTROLS = {"Button", "Edit", "ComboBox", "CheckBox"}


def retry_uia(operation: Any, attempts: int = 3, delay: float = 0.5) -> Any:
    last_error: Exception | None = None
    for _ in range(attempts):
        try:
            return operation()
        except Exception as error:
            last_error = error
            time.sleep(delay)
    if last_error is not None:
        raise last_error


def stable_snapshot(controls: Iterable[dict[str, Any]]) -> tuple[list[dict[str, Any]], str]:
    normalized = sorted(
        controls,
        key=lambda item: (
            item["control_type"],
            item["automation_id"],
            item["name"],
            tuple(item["bounding_rectangle"].values()),
        ),
    )
    encoded = json.dumps(normalized, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return normalized, f"sha256:{hashlib.sha256(encoded).hexdigest()}"


def control_identifier(control: dict[str, Any]) -> str:
    rectangle = control["bounding_rectangle"]
    bounds = ",".join(str(rectangle[key]) for key in ("left", "top", "right", "bottom"))
    return "|".join((control["control_type"], control["automation_id"], control["name"], bounds))


def action_key(state_hash: str, action_type: str, identifier: str) -> str:
    raw = f"{state_hash}|{action_type}|{identifier}".encode("utf-8")
    return f"sha256:{hashlib.sha256(raw).hexdigest()}"


@dataclass(frozen=True)
class Candidate:
    action_type: str
    identifier: str
    wrapper: Any
    value: str | None = None


class ApiClient:
    def __init__(self, server: str, worker_id: str, token: str | None) -> None:
        import requests

        self.server = server.rstrip("/")
        self.worker_id = worker_id
        self.session = requests.Session()
        if token:
            self.session.headers["X-Worker-Token"] = token

    def claim(self) -> dict[str, Any] | None:
        response = self.session.post(
            f"{self.server}/api/software-worker/tasks/claim",
            json={"worker_id": self.worker_id},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    def download(self, task: dict[str, Any], destination: Path) -> None:
        url = f"{self.server}{task['download_url']}"
        with self.session.get(url, params={"worker_id": self.worker_id}, stream=True, timeout=120) as response:
            response.raise_for_status()
            digest = hashlib.sha256()
            with destination.open("wb") as output:
                for chunk in response.iter_content(1024 * 1024):
                    if chunk:
                        digest.update(chunk)
                        output.write(chunk)
        if digest.hexdigest() != task["sha256"]:
            destination.unlink(missing_ok=True)
            raise RuntimeError("Downloaded EXE SHA-256 does not match task metadata")

    def heartbeat(self, task_id: int) -> None:
        response = self.session.post(
            f"{self.server}/api/software-worker/tasks/{task_id}/heartbeat",
            json={"worker_id": self.worker_id},
            timeout=15,
        )
        response.raise_for_status()

    def event(self, task_id: int, event_type: str, message: str, payload: dict[str, Any]) -> None:
        response = self.session.post(
            f"{self.server}/api/software-worker/tasks/{task_id}/events",
            params={"worker_id": self.worker_id},
            json={"event_type": event_type, "message": message, "payload": payload},
            timeout=30,
        )
        response.raise_for_status()

    def artifact(self, task_id: int, path: Path) -> str:
        with path.open("rb") as artifact:
            response = self.session.post(
                f"{self.server}/api/software-worker/tasks/{task_id}/artifacts",
                data={"worker_id": self.worker_id},
                files={"artifact": (path.name, artifact, "image/png")},
                timeout=60,
            )
        response.raise_for_status()
        return response.json()["url"]

    def complete(self, task_id: int, status: str, result: dict[str, Any], error: str | None = None) -> None:
        response = self.session.post(
            f"{self.server}/api/software-worker/tasks/{task_id}/complete",
            params={"worker_id": self.worker_id},
            json={"status": status, "result": result, "error_message": error},
            timeout=30,
        )
        response.raise_for_status()


class Explorer:
    def __init__(
        self,
        client: ApiClient,
        task: dict[str, Any],
        exe_path: Path,
        work_dir: Path,
        *,
        phase: str = "application",
        input_values: tuple[str, ...] = EDIT_VALUES,
        executed: set[str] | None = None,
    ) -> None:
        self.client = client
        self.task = task
        self.exe_path = exe_path
        self.work_dir = work_dir
        self.phase = phase
        self.input_values = input_values
        self.executed = executed if executed is not None else set()
        self.states: set[str] = set()
        self.actions_executed = 0
        self.started = time.monotonic()
        self.application: Any = None
        self.window: Any = None

    def expired(self) -> bool:
        return time.monotonic() - self.started >= self.task["timeout_seconds"]

    def connect(self) -> None:
        from pywinauto import Application

        self.application = Application(backend="uia").start(str(self.exe_path))
        deadline = time.monotonic() + min(60, self.task["timeout_seconds"])
        last_error: Exception | None = None
        while time.monotonic() < deadline:
            try:
                self.window = self.application.top_window()
                self.window.wait("visible enabled ready", timeout=2)
                return
            except Exception as error:
                last_error = error
                time.sleep(0.5)
        raise RuntimeError("Main window did not appear before timeout") from last_error

    def controls(self) -> list[tuple[dict[str, Any], Any]]:
        result: list[tuple[dict[str, Any], Any]] = []
        for wrapper in self.window.descendants():
            try:
                control_type = wrapper.element_info.control_type or ""
                visible = bool(wrapper.is_visible())
                enabled = bool(wrapper.is_enabled())
                if control_type not in SUPPORTED_CONTROLS or not visible or not enabled:
                    continue
                rectangle = wrapper.rectangle()
                item = {
                    "control_type": control_type,
                    "name": wrapper.element_info.name or "",
                    "automation_id": wrapper.element_info.automation_id or "",
                    "enabled": enabled,
                    "visible": visible,
                    "bounding_rectangle": {
                        "left": rectangle.left,
                        "top": rectangle.top,
                        "right": rectangle.right,
                        "bottom": rectangle.bottom,
                    },
                }
                result.append((item, wrapper))
            except Exception:
                continue
        return result

    def snapshot(self, sequence: int, phase: str) -> tuple[str, list[tuple[dict[str, Any], Any]]]:
        wrapped = retry_uia(self.controls)
        controls, state_hash = stable_snapshot(item for item, _ in wrapped)
        screenshot_name = f"{self.phase}-state-{sequence:04d}-{phase}.png"
        screenshot_path = self.work_dir / screenshot_name
        retry_uia(lambda: self.window.capture_as_image()).save(screenshot_path)
        screenshot_url = self.client.artifact(self.task["task_id"], screenshot_path)
        self.client.event(
            self.task["task_id"],
            "state",
            f"{self.phase}: snapshot {phase} action {sequence}",
            {"phase": self.phase, "state_hash": state_hash, "screenshot": screenshot_name, "screenshot_url": screenshot_url, "controls": controls},
        )
        self.states.add(state_hash)
        return state_hash, wrapped

    def candidates(self, state_hash: str, wrapped: list[tuple[dict[str, Any], Any]]) -> list[Candidate]:
        candidates: list[Candidate] = []
        for control, wrapper in wrapped:
            identifier = control_identifier(control)
            control_type = control["control_type"]
            if control_type == "Button":
                candidates.append(Candidate("click", identifier, wrapper))
            elif control_type == "CheckBox":
                candidates.append(Candidate("toggle", identifier, wrapper))
            elif control_type == "Edit":
                candidates.extend(Candidate("input", identifier, wrapper, value) for value in self.input_values)
            elif control_type == "ComboBox":
                candidates.append(Candidate("select", identifier, wrapper))
        return [candidate for candidate in candidates if action_key(state_hash, candidate.action_type, candidate.identifier + (f"|{candidate.value}" if candidate.value is not None else "")) not in self.executed]

    @staticmethod
    def perform(candidate: Candidate) -> None:
        if candidate.action_type == "click":
            candidate.wrapper.click_input()
        elif candidate.action_type == "toggle":
            candidate.wrapper.toggle()
        elif candidate.action_type == "input":
            candidate.wrapper.set_edit_text(candidate.value or "")
        elif candidate.action_type == "select":
            candidate.wrapper.expand()
            items = [
                item
                for item in candidate.wrapper.descendants(control_type="ListItem")
                if item.is_visible() and item.is_enabled()
            ]
            if not items:
                candidate.wrapper.collapse()
                raise RuntimeError("ComboBox has no selectable UIA items")
            items[0].select()

    def wait_until_stable(self, timeout: float = 5.0) -> None:
        deadline = time.monotonic() + timeout
        previous_hash = None
        stable_reads = 0
        while time.monotonic() < deadline:
            try:
                _, current_hash = stable_snapshot(item for item, _ in self.controls())
            except Exception:
                return
            if current_hash == previous_hash:
                stable_reads += 1
                if stable_reads >= 2:
                    return
            else:
                stable_reads = 0
                previous_hash = current_hash
            time.sleep(0.35)

    def run(self) -> str:
        self.connect()
        stop_reason = "no_new_actions"
        while self.actions_executed < self.task["max_actions"] and not self.expired():
            sequence = self.actions_executed + 1
            before_hash, wrapped = self.snapshot(sequence, "before")
            candidates = self.candidates(before_hash, wrapped)
            if not candidates:
                break
            candidate = candidates[0]
            identifier = candidate.identifier + (f"|{candidate.value}" if candidate.value is not None else "")
            key = action_key(before_hash, candidate.action_type, identifier)
            self.executed.add(key)
            success = True
            error = None
            try:
                retry_uia(lambda: self.perform(candidate))
            except Exception as exc:
                success = False
                error = str(exc)
            self.actions_executed += 1
            self.wait_until_stable()
            after_hash, _ = self.snapshot(sequence, "after")
            self.client.event(
                self.task["task_id"],
                "action",
                f"Executed {candidate.action_type}",
                {
                    "phase": self.phase,
                    "before_state_hash": before_hash,
                    "after_state_hash": after_hash,
                    "action_type": candidate.action_type,
                    "control_identifier": identifier,
                    "action_key": key,
                    "changed": before_hash != after_hash,
                    "success": success,
                    "error": error,
                },
            )
            try:
                self.window = self.application.top_window()
            except Exception:
                stop_reason = "process_exited"
                break
        if self.expired():
            stop_reason = "timeout"
        elif self.actions_executed >= self.task["max_actions"]:
            stop_reason = "max_actions"
        return stop_reason

    def close(self) -> None:
        if self.application is not None:
            try:
                self.application.kill()
            except Exception:
                pass


class InstallerRunner:
    def __init__(self, client: ApiClient, task: dict[str, Any], exe_path: Path, install_dir: Path) -> None:
        self.client = client
        self.task = task
        self.exe_path = exe_path
        self.install_dir = install_dir
        self.application: Any = None

    def run(self) -> str:
        from pywinauto import Application

        self.application = Application(backend="uia").start(str(self.exe_path))
        deadline = time.monotonic() + max(10, self.task["timeout_seconds"] // 2)
        seen: set[str] = set()
        while time.monotonic() < deadline:
            try:
                window = self.application.top_window()
                window.wait("visible enabled ready", timeout=2)
                controls = retry_uia(window.descendants)
            except Exception:
                if self.application and not self.application.is_process_running():
                    return "installer_exited"
                time.sleep(0.5)
                continue
            for wrapper in controls:
                try:
                    if wrapper.element_info.control_type == "Edit" and wrapper.is_visible() and wrapper.is_enabled():
                        rectangle = wrapper.rectangle()
                        identifier = f"Edit|{wrapper.element_info.automation_id}|{rectangle.left},{rectangle.top},{rectangle.right},{rectangle.bottom}"
                        if identifier not in seen:
                            wrapper.set_edit_text(str(self.install_dir))
                            seen.add(identifier)
                except Exception:
                    continue
            buttons = []
            for wrapper in controls:
                try:
                    if wrapper.element_info.control_type == "Button" and wrapper.is_visible() and wrapper.is_enabled():
                        rectangle = wrapper.rectangle()
                        identifier = f"Button|{wrapper.element_info.automation_id}|{rectangle.left},{rectangle.top},{rectangle.right},{rectangle.bottom}"
                        if identifier not in seen:
                            buttons.append((identifier, wrapper))
                except Exception:
                    continue
            if not buttons:
                time.sleep(0.5)
                continue
            identifier, button = buttons[0]
            seen.add(identifier)
            try:
                button.click_input()
            except Exception:
                continue
            time.sleep(1)
            if not self.application.is_process_running():
                return "installer_exited"
        return "installer_timeout"

    def close(self) -> None:
        if self.application is not None:
            try:
                self.application.kill()
            except Exception:
                pass


def process_task(client: ApiClient, task: dict[str, Any]) -> None:
    task_id = task["task_id"]
    stop = threading.Event()

    def heartbeat() -> None:
        while not stop.wait(45):
            client.heartbeat(task_id)

    with tempfile.TemporaryDirectory(prefix=f"software-test-{task_id}-") as temporary:
        work_dir = Path(temporary)
        exe_path = work_dir / Path(task["filename"]).name
        explorer: Explorer | None = None
        installer_runner: InstallerRunner | None = None
        started = time.monotonic()
        try:
            client.download(task, exe_path)
            client.heartbeat(task_id)
            heartbeat_thread = threading.Thread(target=heartbeat, daemon=True)
            heartbeat_thread.start()
            downloads = Path.home() / "Downloads"
            install_dir = downloads / f"software-test-{task_id}"
            install_dir.mkdir(parents=True, exist_ok=True)
            existing = {path.resolve() for path in install_dir.rglob("*.exe")}
            client.event(task_id, "log", "Starting installer exploration", {"phase": "installer", "install_directory": str(install_dir)})
            installer_runner = InstallerRunner(client, task, exe_path, install_dir)
            installer_reason = installer_runner.run()
            installer_runner.close()
            installed = [
                path for path in install_dir.rglob("*.exe")
                if path.resolve() not in existing and path.resolve() != exe_path.resolve()
            ]
            installed.sort(key=lambda path: path.stat().st_size, reverse=True)
            target_exe = installed[0] if installed else exe_path
            remaining_actions = task["max_actions"]
            remaining_seconds = max(10, task["timeout_seconds"] - int(time.monotonic() - started))
            application_task = {**task, "max_actions": remaining_actions, "timeout_seconds": remaining_seconds}
            client.event(
                task_id,
                "log",
                "Starting installed application exploration" if installed else "No installed EXE found; treating upload as a portable application",
                {"phase": "application", "executable": str(target_exe)},
            )
            explorer = Explorer(
                client,
                application_task,
                target_exe,
                work_dir,
                phase="application",
            )
            reason = explorer.run()
            result = {
                "actions_executed": explorer.actions_executed,
                "states_discovered": len(explorer.states),
                "stop_reason": reason,
                "duration_seconds": round(time.monotonic() - started, 3),
                "install_directory": str(install_dir),
                "installed_executable": str(target_exe),
                "installer_stop_reason": installer_reason,
            }
            client.complete(task_id, "completed", result)
        except Exception as exc:
            result = {
                "actions_executed": explorer.actions_executed if explorer else 0,
                "states_discovered": len(explorer.states) if explorer else 0,
                "stop_reason": "error",
                "duration_seconds": round(time.monotonic() - started, 3),
            }
            client.complete(task_id, "failed", result, str(exc))
        finally:
            stop.set()
            if explorer:
                explorer.close()
            if installer_runner:
                installer_runner.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Windows GUI software test worker")
    parser.add_argument("--server", default=os.getenv("SOFTWARE_TEST_SERVER"), required=not os.getenv("SOFTWARE_TEST_SERVER"))
    parser.add_argument("--worker-id", default=os.getenv("SOFTWARE_WORKER_ID", os.environ.get("COMPUTERNAME", "windows-worker")))
    parser.add_argument("--poll-seconds", type=float, default=3.0)
    args = parser.parse_args()
    client = ApiClient(args.server, args.worker_id, os.getenv("SOFTWARE_WORKER_TOKEN"))
    while True:
        try:
            task = client.claim()
            if task is None:
                time.sleep(args.poll_seconds)
                continue
            process_task(client, task)
        except KeyboardInterrupt:
            return
        except Exception as exc:
            print(f"Worker API error: {exc}", flush=True)
            time.sleep(args.poll_seconds)


if __name__ == "__main__":
    main()
