from typing import Any
from .worker import UnconfiguredWindowsWorker

EVENT_TYPES = {"process_create", "process_exit", "file_create", "file_modify", "file_delete", "registry_create", "registry_modify", "registry_delete", "network_connect", "permission_change", "abnormal_exit"}

def normalize_event(event: dict[str, Any]) -> dict[str, Any]:
    return {"timestamp": event.get("timestamp"), "process": event.get("process", ""), "event_type": event.get("event_type", "unknown") if event.get("event_type") in EVENT_TYPES else "unknown", "target": event.get("target", ""), "details": event.get("details", {})}


def unavailable_monitor(reason: str = "Windows Worker/VM 未配置，未在 API 服务器执行软件。") -> dict[str, Any]:
    worker = UnconfiguredWindowsWorker()
    result = worker.start("")
    return {"type": "dynamic_analysis", "events": [], "status": "unavailable", "tool_errors": [reason, result["error"]]}
