import random
import unittest
from unittest.mock import Mock

from .actions import AndroidAction, candidates
from .algorithms import StateGraph, create_explorer
from .device import AndroidDevice
from .state import parse_xml, state_hash


class ExplorationTest(unittest.TestCase):
    def test_controls(self):
        xml = """<hierarchy>
          <node package="demo" clickable="true" bounds="[0,0][20,40]"/>
          <node package="demo" text="title" bounds="[0,40][20,80]"/>
          <node package="demo" enabled="false" clickable="true" bounds="[0,80][20,90]"/>
          <node package="system" clickable="true" bounds="[0,90][20,100]"/>
          <node package="demo" class="EditText" bounds="[0,100][20,140]"/>
        </hierarchy>"""
        options = candidates(parse_xml(xml), "demo")
        self.assertEqual([a.kind for a in options], ["click", "input", "click", "swipe", "back"])
        self.assertEqual(options[0].coordinates, (10, 20))
        self.assertNotEqual(state_hash(xml), state_hash(xml.replace('enabled="false"', 'enabled="true"')))

    def test_navigation(self):
        first = AndroidAction("click", coordinates=(10, 10))
        second = AndroidAction("click", coordinates=(20, 20))
        swipe = AndroidAction("swipe", {"direction": "up"})
        back = AndroidAction("back")
        pages = {"home": [first, second, swipe, back], "detail": [back]}
        for name in ("dfs", "bfs"):
            graph = StateGraph()
            explorer = create_explorer(name)
            state = "home"
            for expected, target in [(first, "detail"), (back, "home"), (second, "home"),
                                     (swipe, "home"), (back, "home")]:
                action = explorer.choose(state, pages[state], graph, random.Random(1))
                self.assertEqual(action, expected)
                graph.add_edge(state, action, target)
                state = target

    def test_swipe(self):
        device = AndroidDevice.__new__(AndroidDevice)
        device.client = Mock()
        device.client.window_size.return_value = (720, 1280)
        device.min_interval_seconds = device._last_action_at = 0
        device.perform(AndroidAction("swipe", {"direction": "left"}))
        device.client.swipe.assert_called_once_with(576, 640, 144, 640)
