"""Pluggable Windows isolation worker contract; never executes on API host."""
from abc import ABC, abstractmethod
from typing import Any

class SoftwareWorker(ABC):
    @abstractmethod
    def start(self, target: str, timeout_seconds: int = 120) -> dict[str, Any]: ...
    @abstractmethod
    def stop(self) -> None: ...
    @abstractmethod
    def collect(self) -> dict[str, Any]: ...

class UnconfiguredWindowsWorker(SoftwareWorker):
    def start(self, target: str, timeout_seconds: int = 120) -> dict[str, Any]:
        return {"status": "unavailable", "error": "Windows VM/Sandbox Worker 未配置"}
    def stop(self) -> None: return None
    def collect(self) -> dict[str, Any]: return {"events": [], "status": "unavailable"}
