from __future__ import annotations

import importlib.util
import inspect
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Protocol

from .actions import AndroidAction
from .state import UiNode, iter_nodes, parse_xml, state_hash


class PropertyInconclusive(Exception):
    pass


class PropertyDevice(Protocol):
    def perform(self, action: AndroidAction) -> None: ...
    def wait_stable(self, timeout_seconds: float = 4.0) -> str: ...


PropertyActionRecorder = Callable[[AndroidAction, str, str], None]
PropertyPermissionHandler = Callable[[], int]
PropertySystemRecorder = Callable[[int, str, str], None]


@dataclass
class PropertyContext:
    package_name: str
    before_xml: str
    after_xml: str
    before_state_hash: str
    after_state_hash: str
    action: AndroidAction
    device: PropertyDevice | None = None
    action_recorder: PropertyActionRecorder | None = None
    permission_handler: PropertyPermissionHandler | None = None
    system_recorder: PropertySystemRecorder | None = None
    max_actions: int = 3
    action_count: int = 0

    def target_node_count(self, after: bool = True) -> int:
        xml = self.after_xml if after else self.before_xml
        return sum(1 for node in iter_nodes(parse_xml(xml)) if node.package == self.package_name)

    def assert_target_visible(self, after: bool = True) -> None:
        if self.target_node_count(after) == 0:
            stage = "after" if after else "before"
            raise AssertionError(f"target application has no visible UI nodes {stage} action")

    def assert_state_changed_or_visible(self) -> None:
        if self.before_state_hash == self.after_state_hash:
            self.assert_target_visible(after=True)

    def require_exists(self, **selector: str) -> None:
        if self._find_node(selector) is None:
            raise PropertyInconclusive(f"target does not exist: {selector}")

    def tap(self, **selector: str) -> None:
        node = self._require_node(selector)
        self._perform(AndroidAction("click", dict(selector), _center(node.bounds)))

    def input(self, text: str, **selector: str) -> None:
        node = self._require_node(selector)
        if not node.editable:
            raise PropertyInconclusive(f"target is not editable: {selector}")
        self._perform(AndroidAction("input", dict(selector), _center(node.bounds), text))

    def press_back(self) -> None:
        self._perform(AndroidAction("back"))

    def _require_node(self, selector: dict[str, str]) -> UiNode:
        node = self._find_node(selector)
        if node is None:
            raise PropertyInconclusive(f"target does not exist: {selector}")
        return node

    def _find_node(self, selector: dict[str, str]) -> UiNode | None:
        for node in iter_nodes(parse_xml(self.after_xml)):
            if node.package != self.package_name:
                continue
            values = {
                "resourceId": node.resource_id,
                "text": node.text,
                "description": node.description,
                "className": node.class_name,
            }
            if all(values.get(key) == value for key, value in selector.items()):
                return node
        return None

    def _perform(self, action: AndroidAction) -> None:
        if self.device is None or self.action_recorder is None:
            raise PropertyInconclusive("property actions are unavailable during a read-only check")
        if self.action_count >= self.max_actions:
            raise PropertyInconclusive(f"property action limit ({self.max_actions}) reached")
        previous_xml = self.after_xml
        self.device.perform(action)
        permission_count = self.permission_handler() if self.permission_handler else 0
        self.after_xml = self.device.wait_stable()
        self.after_state_hash = state_hash(self.after_xml)
        self.action_count += 1
        self.action_recorder(action, previous_xml, self.after_xml)
        if permission_count and self.system_recorder:
            self.system_recorder(permission_count, previous_xml, self.after_xml)


def _center(bounds: tuple[int, int, int, int] | None) -> tuple[int, int] | None:
    if bounds is None:
        return None
    left, top, right, bottom = bounds
    return (left + right) // 2, (top + bottom) // 2


Property = Callable[[PropertyContext], None]


def load_properties(plugin_directory: Path | None = None) -> dict[str, Property]:
    properties: dict[str, Property] = {"builtin.test_target_ui_visible": test_target_ui_visible}
    directory = plugin_directory or Path(__file__).resolve().parent / "plugins" / "properties"
    if not directory.is_dir():
        return properties
    for path in sorted(directory.glob("*.py")):
        module = _load_module(path)
        for name, value in vars(module).items():
            if name.startswith("test_") and callable(value):
                _validate_property(value)
                properties[f"{path.stem}.{name}"] = value
    return properties


def test_target_ui_visible(context: PropertyContext) -> None:
    """The target app should retain a visible hierarchy after an exploration action."""
    context.assert_target_visible(after=True)


def run_property(name: str, property_test: Property, context: PropertyContext) -> dict[str, str]:
    try:
        property_test(context)
        return {"name": name, "status": "passed"}
    except PropertyInconclusive as error:
        return {"name": name, "status": "inconclusive", "detail": str(error)}
    except AssertionError as error:
        return {"name": name, "status": "failed", "detail": str(error)}
    except Exception as error:
        return {"name": name, "status": "error", "detail": str(error)}


def _validate_property(property_test: Property) -> None:
    if len(inspect.signature(property_test).parameters) != 1:
        raise ValueError(f"{property_test.__name__} must accept one PropertyContext argument")


def _load_module(path: Path):
    spec = importlib.util.spec_from_file_location(f"android_property_{path.stem}", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load Android property plugin: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
