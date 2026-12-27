from typing import Any

def normalize_crash(item: dict[str, Any]) -> dict[str, Any]:
    return {"type": "crash", "process": item.get("process", ""), "pid": item.get("pid"), "exit_code": item.get("exit_code"), "exception": item.get("exception", ""), "timestamp": item.get("timestamp"), "log": item.get("log", ""), "dump": item.get("dump")}


def unavailable_crash_detector(reason: str = "Windows 隔离运行环境未配置，未启动目标软件。") -> dict[str, Any]:
    return {"type": "crash_detection", "crashes": [], "status": "unavailable", "tool_errors": [reason]}
