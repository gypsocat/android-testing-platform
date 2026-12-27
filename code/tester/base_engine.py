from abc import ABC, abstractmethod
from pathlib import Path
from typing import Any


class TestEngine(ABC):
    """Common lifecycle for web and software engines."""

    def __init__(self, target: str, artifacts_dir: Path):
        self.target = target
        self.artifacts_dir = artifacts_dir

    @abstractmethod
    def create_task(self) -> None: ...

    @abstractmethod
    def run(self) -> dict[str, Any]: ...

    @abstractmethod
    def collect_results(self) -> dict[str, Any]: ...

    @abstractmethod
    def stop(self) -> None: ...
