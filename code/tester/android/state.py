from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as element_tree
from dataclasses import dataclass


@dataclass(frozen=True)
class UiNode:
    package: str
    class_name: str
    resource_id: str
    text: str
    description: str
    bounds: tuple[int, int, int, int] | None
    editable: bool
    children: tuple["UiNode", ...]
    enabled: bool = True
    clickable: bool = False
    long_clickable: bool = False


def parse_bounds(raw: str) -> tuple[int, int, int, int] | None:
    values = [int(value) for value in re.findall(r"-?\d+", raw)]
    return tuple(values) if len(values) == 4 else None  # type: ignore[return-value]


def _clean(value: str | None) -> str:
    text = re.sub(r"\s+", " ", value or "").strip()
    text = re.sub(r"https?://\S+", "<url>", text)
    text = re.sub(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F-]{27,}\b", "<uuid>", text)
    text = re.sub(r"\b\d{1,2}:\d{2}(?::\d{2})?\b", "<time>", text)
    return re.sub(r"\b\d+\b", "<num>", text)


def parse_xml(xml_text: str) -> UiNode:
    root = element_tree.fromstring(xml_text)
    return _parse(root)


def _parse(element: element_tree.Element) -> UiNode:
    children = tuple(_parse(child) for child in element if child.attrib.get("visible-to-user", "true") != "false")
    class_name = element.attrib.get("class", element.tag)
    return UiNode(
        package=element.attrib.get("package", ""),
        class_name=class_name,
        resource_id=element.attrib.get("resource-id", "").split("/", 1)[-1],
        text=_clean(element.attrib.get("text")),
        description=_clean(element.attrib.get("content-desc")),
        bounds=parse_bounds(element.attrib.get("bounds", "")),
        editable=class_name.endswith("EditText") or element.attrib.get("password") == "true",
        children=children,
        enabled=element.get("enabled") != "false",
        clickable=element.get("clickable") == "true",
        long_clickable=element.get("long-clickable") == "true",
    )


def _representation(node: UiNode) -> str:
    children = []
    seen: set[str] = set()
    for child in node.children:
        value = _representation(child)
        if value not in seen:
            seen.add(value)
            children.append(value)
    flags = (node.enabled, node.clickable, node.long_clickable, node.editable)
    return f"({node.package}|{flags}|{node.class_name}|{node.resource_id}|{node.text}|{node.description}[{','.join(children)}])"


def state_hash(xml_text: str) -> str:
    return hashlib.sha256(_representation(parse_xml(xml_text)).encode("utf-8")).hexdigest()[:16]


def iter_nodes(node: UiNode):
    yield node
    for child in node.children:
        yield from iter_nodes(child)
