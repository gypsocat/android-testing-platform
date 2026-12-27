"""Run a standalone Android exploration on a local emulator."""
import argparse
import os
import time
from uuid import uuid4

from android_worker.worker import ApiClient
import json
import random
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

from tester.android.actions import candidates
from tester.android.algorithms import StateGraph, create_explorer
from tester.android.device import AndroidDevice
from tester.android.state import parse_xml, state_hash

ROOT = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apk", type=Path, default=ROOT / "reports/android-tests/28/清水河畔.apk")
    parser.add_argument("--device", default="emulator-5554")
    parser.add_argument("--steps", type=int, default=10)
    parser.add_argument("--algorithm", choices=["dfs", "bfs", "random"], default="dfs")
    parser.add_argument("--server", default="http://127.0.0.1:8000")
    parser.add_argument("--import-run", type=Path)
    args = parser.parse_args()
    if not args.device.startswith("emulator-") or args.steps < 1 or not args.apk.is_file():
        parser.error("Provide an emulator serial, a positive step count and an existing APK")

    out = args.import_run or ROOT / "reports/exploration" / datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    history = None
    if args.import_run:
        history = json.loads((out / "result.json").read_text("utf8"))
        args.steps = len(history["events"])
        args.algorithm = history["algorithm"]
        args.device = history["device"]
    else:
        out.mkdir(parents=True)
    client = ApiClient(args.server, "exploration-" + uuid4().hex, os.getenv("ANDROID_WORKER_TOKEN") or os.getenv("SOFTWARE_WORKER_TOKEN"), args.device)
    with args.apk.open("rb") as source:
        created = client._post("/api/android-tests", files={"apk": (args.apk.name, source)},
                               data=dict(device_id=args.device, test_cases=1, events_per_case=args.steps,
                                         algorithm=args.algorithm, seed=42)).json()
    task_id = created["task_id"]
    print("Android task", task_id, out, flush=True)
    task = client.claim()
    if not task or task["task_id"] != task_id:
        raise RuntimeError("Device busy or earlier task queued")
    result = dict(algorithm=args.algorithm, actions_executed=0, states_discovered=0, errors=[])
    try:
        if history:
            result["imported_from"] = out.name
            result["package_name"] = history["package"]
            for step in range(args.steps + 1):
                publish(client, task_id, out, step, history["events"][step-1] if step else None, args.algorithm)
                result["actions_executed"] = step
            result["states_discovered"] = history["states"]
            if history.get("error"):
                raise RuntimeError(history["error"])
        else:
            explore(args, out, client, task_id, result)
    except BaseException as exc:
        result["errors"].append(str(exc))
        client.complete(task_id, "cancelled" if isinstance(exc, InterruptedError) else "failed", result, str(exc))
        raise
    client.complete(task_id, "completed", result)


def publish(client, task_id, out, step, event, algorithm):
    payload = dict(case_index=1, event_index=step, algorithm=algorithm,
                   screenshot_url=client.artifact(task_id, out / f"{step:03}.png"),
                   hierarchy_url=client.artifact(task_id, out / f"{step:03}.xml"))
    if event:
        payload.update(action=event["action"], before_state_hash=event["before"], after_state_hash=event["after"])
        client.event(task_id, "action", "Executed " + event["action"]["kind"], payload)
    else:
        client.event(task_id, "state", "Initial screen", payload)


def explore(args, out, client, task_id, summary):
    device = AndroidDevice(args.device)
    # Windows aapt can fail on Chinese filenames.
    with tempfile.TemporaryDirectory() as tmp:
        apk = Path(tmp) / "app.apk"
        shutil.copyfile(args.apk, apk)
        package = device.install(apk)
    summary["package_name"] = package
    device.client.app_start(package, stop=True)
    device.client.app_wait(package, front=True, timeout=10)
    graph = StateGraph()
    explorer = create_explorer(args.algorithm)
    rng = random.Random(42)
    events = []
    states = set()
    result = dict(package=package, device=args.device, algorithm=args.algorithm, events=events)
    for step in range(args.steps + 1):
        xml = device.wait_stable()
        if "Android App Compatibility" in xml and "16 KB" in xml:
            device.client(resourceId="android:id/button2", text="OK").click(timeout=2)
            xml = device.wait_stable()
        current = state_hash(xml)
        states.add(current)
        (out / f"{step:03}.xml").write_text(xml, encoding="utf8")
        device.screenshot(out / f"{step:03}.png")
        if step:
            graph.add_edge(previous, action, current)
            events.append(dict(before=previous, action=action.to_dict(), after=current))
        summary.update(actions_executed=step, states_discovered=len(states))
        publish(client, task_id, out, step, events[-1] if step else None, args.algorithm)
        control = client.heartbeat(task_id)
        while control["pause_requested"] and not control["cancel_requested"]:
            time.sleep(1)
            control = client.heartbeat(task_id)
        if control["cancel_requested"]:
            raise InterruptedError("Cancelled")
        log = device.crash_log() or ""
        if f"Process: {package}," in log:
            result["error"] = "Crash detected in recent logcat"
            break
        if step == args.steps:
            break
        if device.client.app_current()["package"] != package:
            result["error"] = "Target left foreground"
            break
        options = candidates(parse_xml(xml), package)
        action = explorer.choose(current, options, graph, rng)
        print(step + 1, action.kind, action.coordinates, flush=True)
        previous = current
        device.perform(action)
    result.update(steps=len(events), states=len(states))
    (out / "result.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf8")
    print(len(events), "actions,", len(states), "states")
    if "error" in result:
        raise SystemExit(result["error"])


if __name__ == "__main__":
    main()
