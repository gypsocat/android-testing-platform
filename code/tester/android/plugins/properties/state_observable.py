from tester.android.properties import PropertyContext


def test_state_remains_observable(context: PropertyContext) -> None:
    context.assert_state_changed_or_visible()
