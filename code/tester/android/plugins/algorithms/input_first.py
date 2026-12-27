from tester.android.actions import AndroidAction
from tester.android.algorithms import Explorer, RandomExplorer, StateGraph


class InputFirstExplorer(Explorer):
    name = "input-first"

    def choose(self, state: str, actions: list[AndroidAction], graph: StateGraph, rng) -> AndroidAction:
        return next((action for action in actions if action.kind == "input"), RandomExplorer().choose(state, actions, graph, rng))
