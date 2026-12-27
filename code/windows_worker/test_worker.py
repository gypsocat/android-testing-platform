import unittest

from windows_worker.worker import action_key, control_identifier, stable_snapshot


def sample_control(name: str, left: int) -> dict:
    return {
        "control_type": "Button",
        "name": name,
        "automation_id": "",
        "enabled": True,
        "visible": True,
        "bounding_rectangle": {"left": left, "top": 2, "right": left + 10, "bottom": 12},
    }


class WorkerIdentityTests(unittest.TestCase):
    def test_snapshot_hash_is_independent_of_control_order(self) -> None:
        first = sample_control("First", 1)
        second = sample_control("Second", 20)
        self.assertEqual(stable_snapshot([first, second])[1], stable_snapshot([second, first])[1])

    def test_action_key_includes_state_action_and_control(self) -> None:
        first = control_identifier(sample_control("Same", 1))
        second = control_identifier(sample_control("Same", 20))
        self.assertNotEqual(action_key("state-a", "click", first), action_key("state-a", "click", second))
        self.assertNotEqual(action_key("state-a", "click", first), action_key("state-b", "click", first))


if __name__ == "__main__":
    unittest.main()
