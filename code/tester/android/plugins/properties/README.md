# Android read-only property plugins

Add a Python file here with one or more functions named `test_*`. Each function accepts
one `tester.android.properties.PropertyContext` and raises `AssertionError` for a
violation or `PropertyInconclusive` when the property cannot be evaluated.

Plugins receive UI XML and state hashes before and after an exploration action. They may use
the controlled `tap(**selector)`, `input(text, **selector)`, and `press_back()` methods. Each
property action is rate-limited by the device adapter, captured as an action event with
screenshots/XML, and becomes available to task replay. Use only on authorized test data.

```python
from tester.android.properties import PropertyContext


def test_target_stays_visible(context: PropertyContext) -> None:
    context.assert_target_visible(after=True)
```
