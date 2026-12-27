from __future__ import annotations

import os
import shutil
import subprocess
import time
from pathlib import Path

from .actions import AndroidAction
from .state import state_hash


def _android_tool(name: str) -> str | None:
    installed = shutil.which(name)
    if installed:
        return installed
    executable = f"{name}.exe" if os.name == "nt" else name
    sdk_roots = [
        os.getenv("ANDROID_HOME"),
        os.getenv("ANDROID_SDK_ROOT"),
        str(Path(os.getenv("LOCALAPPDATA", "")) / "Android" / "Sdk"),
    ]
    for root in sdk_roots:
        if not root:
            continue
        build_tools = Path(root) / "build-tools"
        if not build_tools.is_dir():
            continue
        for version_dir in sorted(build_tools.iterdir(), reverse=True):
            candidate = version_dir / executable
            if candidate.is_file():
                return str(candidate)
    return None


class AndroidDevice:
    def __init__(self, device_id: str, min_interval_seconds: float = 1.0) -> None:
        self.device_id = device_id
        self.min_interval_seconds = min_interval_seconds
        self.package_name = ""
        self._last_action_at = 0.0
        if not shutil.which("adb"):
            raise RuntimeError("adb is not available on PATH")
        try:
            import uiautomator2 as u2
        except ImportError as error:
            raise RuntimeError("uiautomator2 is required by the Android Worker") from error
        self.client = u2.connect(device_id)

    def _adb(self, *arguments: str, check: bool = False) -> str:
        result = subprocess.run(["adb", "-s", self.device_id, *arguments], capture_output=True, text=True, encoding="utf-8", errors="replace")
        output = result.stdout + result.stderr
        if check and result.returncode:
            raise RuntimeError(output.strip() or "adb command failed")
        return output

    def install(self, apk_path: Path) -> str:
        packages_before = self._third_party_packages()
        self._adb("install", "-r", str(apk_path), check=True)
        for tool, arguments in (
            ("aapt", ["dump", "badging", str(apk_path)]),
            ("aapt2", ["dump", "packagename", str(apk_path)]),
            ("apkanalyzer", ["manifest", "application-id", str(apk_path)]),
        ):
            executable = _android_tool(tool)
            if not executable:
                continue
            output = subprocess.run([executable, *arguments], capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
            if tool == "aapt":
                import re
                match = re.search(r"package: name='([^']+)'", output)
                if match:
                    self.package_name = match.group(1)
                    return self.package_name
            elif output.strip():
                self.package_name = output.strip().splitlines()[0]
                return self.package_name
        new_packages = self._third_party_packages() - packages_before
        if len(new_packages) == 1:
            self.package_name = new_packages.pop()
            return self.package_name
        raise RuntimeError(
            "Cannot determine APK package name. Install aapt, aapt2, or apkanalyzer; "
            f"package-list fallback found {len(new_packages)} new package(s)."
        )

    def installation_diagnostics(self) -> dict[str, str | bool]:
        return {
            "device_id": self.device_id,
            "adb_available": bool(shutil.which("adb")),
            "aapt_available": bool(_android_tool("aapt")),
            "aapt2_available": bool(_android_tool("aapt2")),
            "apkanalyzer_available": bool(_android_tool("apkanalyzer")),
            "android_release": self._adb("shell", "getprop", "ro.build.version.release").strip(),
            "android_sdk": self._adb("shell", "getprop", "ro.build.version.sdk").strip(),
            "device_model": self._adb("shell", "getprop", "ro.product.model").strip(),
        }

    def _third_party_packages(self) -> set[str]:
        output = self._adb("shell", "pm", "list", "packages", "-3")
        return {
            line.removeprefix("package:").strip()
            for line in output.splitlines()
            if line.startswith("package:") and line.removeprefix("package:").strip()
        }

    def reset(self) -> None:
        self._adb("shell", "am", "force-stop", self.package_name)
        self._adb("shell", "pm", "clear", self.package_name)
        self._adb("logcat", "-c")
        self.client.app_start(self.package_name)
        self.allow_permissions()

    def allow_permissions(self) -> int:
        granted = 0
        for _ in range(5):
            button = self.client(textMatches=r"(?i)(allow|允许|仅在使用中允许|始终允许)")
            if not button.exists:
                return granted
            button.click()
            granted += 1
            time.sleep(0.4)
        return granted

    def ensure_target_app(self) -> bool:
        try:
            current = self.client.app_current().get("package", "")
        except Exception:
            current = ""
        if current == self.package_name:
            return False
        self.client.app_start(self.package_name)
        self.allow_permissions()
        return True

    def xml(self) -> str:
        value = str(self.client.dump_hierarchy(compressed=False))
        if not value:
            raise RuntimeError("Android UI hierarchy is empty")
        return value

    def screenshot(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.client.screenshot(str(path))

    def wait_stable(self, timeout_seconds: float = 4.0) -> str:
        deadline = time.monotonic() + timeout_seconds
        latest = self.xml()
        previous = state_hash(latest)
        while time.monotonic() < deadline:
            latest = self.xml()
            current = state_hash(latest)
            if current == previous:
                return latest
            previous = current
            time.sleep(0.4)
        return latest

    def perform(self, action: AndroidAction) -> None:
        remaining = self.min_interval_seconds - (time.monotonic() - self._last_action_at)
        if remaining > 0:
            time.sleep(remaining)
        if action.kind == "click" and action.coordinates:
            self.client.click(*action.coordinates)
        elif action.kind == "long_click" and action.coordinates:
            self.client.long_click(*action.coordinates, duration=0.8)
        elif action.kind == "input" and action.coordinates:
            self.client.click(*action.coordinates)
            self.client.send_keys(action.text or "codex-test", clear=True)
        elif action.kind == "back":
            self.client.press("back")
        elif action.kind == "swipe":
            direction = (action.selector or {}).get("direction", "up")
            width, height = self.client.window_size()
            x, y = width // 2, height // 2
            gestures = {
                "up": (x, height * 4 // 5, x, height // 5),
                "down": (x, height // 5, x, height * 4 // 5),
                "left": (width * 4 // 5, y, width // 5, y),
                "right": (width // 5, y, width * 4 // 5, y),
            }
            self.client.swipe(*gestures.get(direction, gestures["up"]))
        self._last_action_at = time.monotonic()

    def crash_log(self) -> str | None:
        output = self._adb("logcat", "-d", "-t", "1500", "-v", "brief")
        if "FATAL EXCEPTION" not in output or self.package_name not in output:
            return None
        return output
