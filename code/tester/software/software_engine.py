import json
from pathlib import Path
from typing import Any
from tester.base_engine import TestEngine
from .static_analyzer import analyze_file
from .dependency_scanner import scan_dependencies


class SoftwareSecurityEngine(TestEngine):
    """Safe MVP: analyze only; execution is delegated to a future Windows Worker."""

    def create_task(self) -> None:
        self.artifacts_dir.mkdir(parents=True, exist_ok=True)

    def run(self) -> dict[str, Any]:
        self.create_task()
        path = Path(self.target)
        if path.suffix.lower() not in {".exe", ".msi"}:
            raise ValueError("仅支持 .exe 或 .msi 文件")
        static = analyze_file(path)
        dependency = scan_dependencies(path)
        dynamic = {"type": "dynamic_analysis", "events": [], "tool_errors": []}
        crash = {"type": "crash_detection", "crashes": [], "tool_errors": []}
        findings = []
        for error in static["tool_errors"] + dependency["tool_errors"] + dynamic["tool_errors"] + crash["tool_errors"]:
            findings.append({"id": f"FIND-{len(findings)+1:03d}", "type": "security", "category": "tool_unavailable", "severity": "info", "title": "安全测试能力未配置", "description": error, "evidence": [error], "steps": [], "source": "software-engine", "status": "potential"})
        result = {"static_analysis": static, "dependency_scan": dependency, "dynamic_analysis": dynamic, "crash_detection": crash, "findings": findings}
        (self.artifacts_dir / "software_results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        (self.artifacts_dir / "findings.json").write_text(json.dumps(findings, ensure_ascii=False, indent=2), encoding="utf-8")
        return result

    def collect_results(self) -> dict[str, Any]:
        return json.loads((self.artifacts_dir / "software_results.json").read_text(encoding="utf-8"))

    def stop(self) -> None:
        return None
