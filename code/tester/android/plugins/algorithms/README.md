# Android exploration algorithm plugins

Add a Python module containing an `Explorer` subclass with a unique `name` and a
`choose(state, actions, graph, rng)` method. The method must return one of `actions`.
Plugins execute in the Backend and Worker Python processes, so only install code trusted by
the deployment owner.

```python
from tester.android.algorithms import Explorer, StateGraph


class MyExplorer(Explorer):
    name = "my-algorithm"

    def choose(self, state, actions, graph: StateGraph, rng):
        return actions[0]
```
