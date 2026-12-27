import hashlib
import json
import shutil
import subprocess
import re
import os
from pathlib import Path
from typing import Any


def _tool_json(command: list[str], cwd: Path) -> tuple[dict[str, Any] | None, str | None]:
    if shutil.which(command[0]) is None:
        return None, f"工具不可用：{command[0]}。未伪造静态分析结果。"
    try:
        env = os.environ.copy()
        # capa caches normalized rules; the service may run with a read-only
        # home directory, so keep its cache beside the analysis artifacts.
        cache_dir = cwd / ".capa-cache"
        cache_dir.mkdir(parents=True, exist_ok=True)
        env.setdefault("XDG_CACHE_HOME", str(cache_dir))
        timeout_seconds = 180 if command[0] == "capa" else 60
        completed = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout_seconds, check=False)
        if completed.returncode != 0:
            detail = (completed.stderr or completed.stdout).strip().replace("\n", " ")
            suffix = f"：{detail[:400]}" if detail else "。"
            return None, f"工具执行失败：{command[0]}（退出码 {completed.returncode}）{suffix}"
        return json.loads(completed.stdout), None
    except (OSError, subprocess.TimeoutExpired, json.JSONDecodeError) as exc:
        return None, f"工具输出无效：{command[0]}（{exc}）。"


def analyze_file(path: Path) -> dict[str, Any]:
    path = path.resolve()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    result: dict[str, Any] = {
        "type": "static_analysis", "file": path.name, "size": path.stat().st_size,
        "sha256": digest.hexdigest(), "file_type": path.suffix.lower(),
        "signed": None, "imports": [], "capabilities": [], "findings": [], "tool_errors": [],
    }
    # Lightweight, non-invasive string triage supplements external PE tools.
    try:
        blob = path.read_bytes()
        strings = [s.decode("ascii", "ignore") for s in re.findall(rb"[ -~]{6,}", blob)]
        result["suspicious_strings"] = [s for s in strings if any(k in s.lower() for k in ("powershell", "cmd.exe", "http://", "https://", "reg add", "schtasks"))][:200]
    except OSError as exc:
        result["tool_errors"].append(f"无法读取文件字符串：{exc}")
    try:
        import pefile  # optional dependency
        pe = pefile.PE(str(path), fast_load=True)
        result["pe_info"] = {"machine": hex(pe.FILE_HEADER.Machine), "sections": pe.FILE_HEADER.NumberOfSections, "timestamp": pe.FILE_HEADER.TimeDateStamp, "entry_point": hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint)}
        imports = []
        if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
            imports = [entry.dll.decode("utf-8", "replace") for entry in pe.DIRECTORY_ENTRY_IMPORT if entry.dll]
        result["imports"] = sorted(set(imports))
        result["signed"] = bool(getattr(pe, "DIRECTORY_ENTRY_SECURITY", None))
    except ImportError:
        result["tool_errors"].append("可选依赖不可用：pefile。未伪造 PE 结构结果。")
    except Exception as exc:
        result["tool_errors"].append(f"PE 解析失败：{exc}")
    try:
        import yara  # optional dependency
        rules = yara.compile(source='rule suspicious_strings { strings: $a = "powershell" nocase $b = "schtasks" nocase condition: any of them }')
        result["yara_matches"] = [m.rule for m in rules.match(str(path))]
    except ImportError:
        result["tool_errors"].append("可选依赖不可用：yara。未伪造 YARA 结果。")
    except Exception as exc:
        result["tool_errors"].append(f"YARA 执行失败：{exc}")
    # Adapters are intentionally optional: these tools must be installed separately.
    for command in (_capa_command(path), _diec_command(path)):
        data, error = _tool_json(command, path.parent)
        if error:
            # A Python capa install may lack its optional signature database.
            # Keep the diagnostic, but provide a deterministic local fallback
            # from strings so capability analysis remains useful.
            if command[0] == "capa" and result.get("suspicious_strings"):
                result["capabilities"] = [{
                    "name": "embedded-command-or-script-indicator",
                    "source": "local-string-triage",
                    "evidence": result["suspicious_strings"],
                    "capa_error": error,
                }]
            result["tool_errors"].append(error)
        elif data:
            result["capabilities" if command[0] == "capa" else "pe_info"] = data
    return result


def _capa_command(path: Path) -> list[str]:
    """Build a capa command, supplying rules when the Python package lacks them.

    flare-capa wheels intentionally omit the default rules.  Prefer an explicit
    CAPA_RULES path, then project-local and conventional system locations.
    """
    command = ["capa", "-j"]
    configured = os.environ.get("CAPA_RULES")
    candidates = [
        Path(configured) if configured else None,
        Path.cwd() / ".tools" / "capa-rules",
        path.parent / ".capa-rules",
        Path("/usr/share/capa-rules"),
        Path("/opt/capa-rules"),
    ]
    for rules in candidates:
        if rules and rules.is_dir() and any(rules.rglob("*.yml")):
            command += ["-r", str(rules)]
            break
    signatures = os.environ.get("CAPA_SIGNATURES")
    signature_candidates = [
        Path(signatures) if signatures else None,
        Path.cwd() / ".tools" / "capa-signatures",
        Path("/usr/share/capa-signatures"),
    ]
    for sigs in signature_candidates:
        if sigs and sigs.is_dir():
            command += ["-s", str(sigs)]
            break
    command.append(str(path))
    return command


def _diec_command(path: Path) -> list[str]:
    local_cli = Path(__file__).resolve().parents[2] / ".tools" / "bin" / "diec"
    executable = str(local_cli) if local_cli.is_file() else "diec"
    return [executable, "-j", str(path)]
