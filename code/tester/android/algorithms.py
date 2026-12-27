from __future__ import annotations

import random
import importlib.util
from collections import Counter, deque
from dataclasses import dataclass, field
from pathlib import Path

from .actions import AndroidAction


@dataclass
class StateGraph:
    edges: dict[str, list[tuple[AndroidAction, str]]] = field(default_factory=dict)
    def add_edge(self, source: str, action: AndroidAction, target: str) -> None:
        self.edges.setdefault(source, []).append((action, target))


class Explorer:
    name = "base"
    def choose(self, state: str, actions: list[AndroidAction], graph: StateGraph, rng: random.Random) -> AndroidAction:
        raise NotImplementedError


class RandomExplorer(Explorer):
    name = "random"
    def choose(self, state: str, actions: list[AndroidAction], graph: StateGraph, rng: random.Random) -> AndroidAction:
        return rng.choice(actions)


class DFSExplorer(Explorer):
    name = "dfs"

    def choose(self, state, actions, graph, rng):
        # Follow new controls before retracing a known transition.
        visits = Counter(action_key(action) for action, _ in graph.edges.get(state, []))
        return min(actions, key=lambda action: visits[action_key(action)])


class BFSExplorer(Explorer):
    name = "bfs"

    def __init__(self) -> None:
        self.options: dict[str, list[AndroidAction]] = {}

    def choose(self, state, actions, graph, rng):
        self.options[state] = actions
        # Carry the first step of each shortest path to an unexplored action.
        queue = deque([(state, None)])
        seen = {state}
        while queue:
            page, first = queue.popleft()
            available = {action_key(item): item for item in self.options.get(page, [])}
            edges = graph.edges.get(page, [])
            tried = {action_key(item) for item, _ in edges}
            for key, item in available.items():
                if key not in tried:
                    return first or item
            for item, target in edges:
                key = action_key(item)
                if target not in seen and key in available:
                    seen.add(target)
                    queue.append((target, first or available[key]))
        return DFSExplorer().choose(state, actions, graph, rng)


def action_key(action: AndroidAction):
    return action.kind, action.coordinates, tuple(sorted((action.selector or {}).items())), action.text


def create_explorer(name: str) -> Explorer:
    explorers = load_algorithms()
    try:
        return explorers[name]
    except KeyError as error:
        raise ValueError(f"Unsupported Android exploration algorithm: {name}") from error


def load_algorithms(plugin_directory: Path | None = None) -> dict[str, Explorer]:
    algorithms: dict[str, Explorer] = {
        RandomExplorer.name: RandomExplorer(),
        DFSExplorer.name: DFSExplorer(),
        BFSExplorer.name: BFSExplorer(),
    }
    directory = plugin_directory or Path(__file__).resolve().parent / "plugins" / "algorithms"
    if not directory.is_dir():
        return algorithms
    for path in sorted(directory.glob("*.py")):
        module = _load_module(path)
        for value in vars(module).values():
            if isinstance(value, type) and issubclass(value, Explorer) and value is not Explorer:
                instance = value()
                if not isinstance(instance.name, str) or not instance.name:
                    raise ValueError(f"Android algorithm plugin {path.name} has no name")
                algorithms[instance.name] = instance
    return algorithms


def _load_module(path: Path):
    spec = importlib.util.spec_from_file_location(f"android_algorithm_{path.stem}", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Cannot load Android algorithm plugin: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
