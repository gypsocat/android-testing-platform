"""Optional command adapters. Missing tools are reported, never fabricated."""
import shutil, subprocess
from typing import Any

def run_json_tool(command: list[str], timeout: int = 120) -> tuple[dict[str, Any] | None, str | None]:
    if not shutil.which(command[0]):
        return None, f"工具不可用：{command[0]}"
    try:
        p = subprocess.run(command, capture_output=True, text=True, timeout=timeout, check=False)
        if p.returncode != 0:
            return None, f"工具执行失败：{command[0]}（退出码 {p.returncode}）"
        import json
        return json.loads(p.stdout), None
    except Exception as exc:
        return None, f"工具输出无效：{command[0]}（{exc}）"
