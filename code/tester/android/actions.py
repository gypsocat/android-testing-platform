from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from .state import UiNode, iter_nodes


@dataclass(frozen=True)
class AndroidAction:
    kind: str
    selector: dict[str, Any] | None = None
    coordinates: tuple[int, int] | None = None
    text: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def candidates(root: UiNode, package_name: str, swipe_directions: tuple[str, ...] = ("up",)) -> list[AndroidAction]:
    actions: list[AndroidAction] = []
    seen: set[tuple[str, tuple[int, int] | None]] = set()
    for node in iter_nodes(root):
        if node.package != package_name or not node.bounds:
            continue
        if not node.enabled:
            continue
        left, top, right, bottom = node.bounds
        if right <= left or bottom <= top:
            continue
        point = ((left + right) // 2, (top + bottom) // 2)
        selector = {"className": node.class_name}
        if node.resource_id:
            selector["resourceId"] = node.resource_id
        if node.text:
            selector["text"] = node.text
        if node.description:
            selector["description"] = node.description

        kinds = []
        if node.editable:
            kinds.append("input")
        if node.clickable or node.editable:
            kinds.append("click")
        if node.long_clickable:
            kinds.append("long_click")
        for kind in kinds:
            key = (kind, point)
            if key not in seen:
                seen.add(key)
                value = "codex-test" if kind == "input" else None
                actions.append(AndroidAction(kind, selector, point, value))
    actions.extend(AndroidAction("swipe", {"direction": direction}) for direction in swipe_directions)
    actions.append(AndroidAction("back"))
    return actions
