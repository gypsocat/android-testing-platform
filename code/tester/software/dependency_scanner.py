from pathlib import Path
from typing import Any
from .static_analyzer import _tool_json


def _local_tool(name: str) -> str:
    executable = Path(__file__).resolve().parents[2] / ".tools" / "bin" / name
    return str(executable) if executable.is_file() else name


def scan_dependencies(path: Path) -> dict[str, Any]:
    result = {"type": "dependency_scan", "components": [], "vulnerabilities": [], "tool_errors": []}
    # Prefer SBOM generation (Syft), then scan with Grype/Trivy.
    sbom, error = _tool_json([_local_tool("syft"), str(path), "-o", "json"], path.parent)
    if sbom:
        result["components"] = sbom.get("artifacts", [])
        data, scan_error = _tool_json([_local_tool("grype"), "sbom:-", "-o", "json"], path.parent)
        if data: result["vulnerabilities"] = data.get("matches", [])
        elif scan_error: result["tool_errors"].append(scan_error)
    elif error:
        data, scan_error = _tool_json([_local_tool("trivy"), "fs", "--format", "json", str(path)], path.parent)
        if data: result["vulnerabilities"] = data.get("Results", [])
    return result
