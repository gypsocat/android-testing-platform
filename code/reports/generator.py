import html
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Any


ERROR_LABELS = {
    "javascript-error": "JavaScript 异常",
    "console-error": "控制台错误",
    "network-error": "网络请求失败",
    "http-5xx": "HTTP 5xx",
    "page-crash": "页面崩溃",
    "navigation-timeout": "页面导航超时",
    "navigation-error": "页面导航错误",
    "input-error": "输入控件异常",
    "select-error": "下拉控件异常",
    "button-error": "按钮操作异常",
}


def _escape(value: Any) -> str:
    return html.escape(str(value or ""))


def _load_json(path: Path, fallback: list[dict[str, Any]]) -> list[dict[str, Any]]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return fallback
    return value if isinstance(value, list) else fallback


def _severity(error_type: str) -> str:
    if error_type in {"page-crash", "http-5xx", "javascript-error"}:
        return "高"
    if error_type in {"network-error", "navigation-error", "navigation-timeout"}:
        return "中"
    return "低"


def _cause(error_type: str) -> str:
    causes = {
        "javascript-error": "页面脚本执行时抛出了未处理异常。",
        "console-error": "浏览器控制台输出了 error 级别日志。",
        "network-error": "页面发起的请求未能完成，可能是服务不可用、跨域或网络配置问题。",
        "http-5xx": "服务端返回了 5xx 错误，表示服务端处理请求失败。",
        "page-crash": "浏览器页面进程发生崩溃。",
        "navigation-timeout": "页面未能在规定时间内完成加载。",
        "navigation-error": "页面导航过程中发生错误。",
    }
    return causes.get(error_type, "自动化操作未能按预期完成。")


def _recommendation(error_type: str) -> str:
    recommendations = {
        "javascript-error": "检查异常堆栈对应的脚本、空值访问和异步错误处理，并补充回归测试。",
        "console-error": "检查控制台错误来源，移除生产环境错误日志并修复对应运行时问题。",
        "network-error": "检查请求地址、服务状态、CORS、超时和失败重试策略。",
        "http-5xx": "检查服务端日志、接口参数和异常处理，确保接口返回稳定的错误响应。",
        "page-crash": "检查页面内存占用、无限循环和大规模 DOM 操作。",
        "navigation-timeout": "检查页面加载性能、第三方资源和服务端响应时间。",
        "navigation-error": "检查目标地址、重定向、证书和页面路由配置。",
    }
    return recommendations.get(error_type, "检查对应控件的定位器、状态和交互逻辑。")


def _error_card(error: dict[str, Any], analysis: dict[str, Any] | None = None) -> str:
    error_type = str(error.get("type", "unknown"))
    label = ERROR_LABELS.get(error_type, error_type)
    severity = analysis["severity"] if analysis else _severity(error_type)
    cause = analysis["cause"] if analysis else _cause(error_type)
    recommendation = analysis["recommendation"] if analysis else _recommendation(error_type)
    reproduction = analysis["reproduction_steps"] if analysis else [
        "打开报告中的目标页面。", "执行自动化探索记录中的对应操作。",
        "观察浏览器控制台、网络请求或页面响应。",
    ]
    source = (
        f'<p class="muted">AI 待核实判断 · 置信度：{_escape(analysis["confidence"])} · {_escape(analysis["title"])}</p>'
        f'<p>证据：{_escape(analysis["evidence"])}</p>'
        if analysis else '<p class="muted">规则分析，非 AI 判断</p>'
    )
    detail_rows = []
    for key in ("url", "request_url", "method", "resource_type", "status", "target"):
        if error.get(key) is not None:
            detail_rows.append(
                f"<div><dt>{_escape(key)}</dt><dd>{_escape(error[key])}</dd></div>"
            )
    return f"""
    <article class="bug-card severity-{_escape(severity)}">
      <div class="bug-heading">
        <div>
          <p class="eyebrow">Bug #{_escape(error.get("index", ""))}</p>
          <h3>{_escape(label)}：{_escape(error.get("message", "未提供错误消息"))}</h3>
        </div>
        <span class="severity">{_escape(severity)}严重</span>
      </div>
      <dl class="details">{''.join(detail_rows)}</dl>
      {source}
      <div class="bug-section">
        <h4>错误原因</h4>
        <p>{_escape(cause)}</p>
      </div>
      <div class="bug-section">
        <h4>复现步骤</h4>
        <ol>
          {''.join(f'<li>{_escape(step)}</li>' for step in reproduction)}
        </ol>
      </div>
      <div class="bug-section">
        <h4>修复建议</h4>
        <p>{_escape(recommendation)}</p>
      </div>
    </article>
    """


def _step_rows(steps: list[dict[str, Any]]) -> str:
    rows = []
    for step in steps:
        screenshot = step.get("screenshot")
        screenshot_cell = (
            f'<a href="artifacts/{_escape(screenshot)}"><img src="artifacts/{_escape(screenshot)}" alt="步骤 {_escape(step.get("index"))} 截图" loading="lazy" style="width:240px;max-height:180px;object-fit:contain"><br>查看截图</a>'
            if screenshot
            else "-"
        )
        rows.append(
            f"""
            <tr>
              <td>{_escape(step.get("index", ""))}</td>
              <td>{_escape(step.get("action", ""))}</td>
              <td>{_escape(step.get("target", ""))}</td>
              <td>{_escape(step.get("url", ""))}</td>
              <td>{screenshot_cell}</td>
            </tr>
            """
        )
    return "".join(rows) or '<tr><td colspan="5">没有记录到操作步骤。</td></tr>'


def generate_report(
    *,
    task_id: int,
    url: str,
    artifacts_dir: Path,
    status: str = "completed",
) -> Path:
    software_results = None
    try:
        software_results = json.loads((artifacts_dir / "software_results.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        pass
    if software_results is not None:
        return _generate_software_report(task_id, url, artifacts_dir, software_results, status)
    steps = _load_json(artifacts_dir / "steps.json", [])
    errors = _load_json(artifacts_dir / "errors.json", [])
    try:
        analysis = json.loads((artifacts_dir / "analysis.json").read_text(encoding="utf-8"))
        if not isinstance(analysis, dict):
            analysis = {}
    except (OSError, json.JSONDecodeError):
        analysis = {}
    ai_bugs = {
        error_index: bug
        for bug in analysis.get("bugs", [])
        for error_index in bug.get("error_indices", [])
    } if analysis.get("status") == "completed" else {}
    analysis_note = _escape(analysis.get("summary", "此历史报告没有 AI 分析，使用规则分析。"))
    if analysis.get("status") == "completed":
        analysis_note += (
            f'<br>模型：{_escape(analysis.get("model"))} · 已分析 '
            f'{_escape(analysis.get("analyzed_error_count"))}/{len(errors)} 个错误事件；未覆盖事件使用规则分析。'
        )
    high_count = sum(
        1 for error in errors
        if (ai_bugs[error["index"]]["severity"] if error.get("index") in ai_bugs else _severity(str(error.get("type", "")))) == "高"
    )
    error_counts = Counter(str(error.get("type", "unknown")) for error in errors)
    generated_at = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    error_summary = "、".join(
        f"{ERROR_LABELS.get(error_type, error_type)} {count} 次"
        for error_type, count in error_counts.items()
    ) or "未发现错误"
    bug_cards = "".join(_error_card(error, ai_bugs.get(error.get("index"))) for error in errors)
    if not bug_cards:
        bug_cards = '<div class="empty">本次测试未发现可记录的错误。</div>'

    document = f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>测试报告 #{_escape(task_id)}</title>
  <style>
    :root {{ color-scheme: light; font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: #f4f6f8; color: #17212b; }}
    main {{ width: min(1120px, calc(100% - 32px)); margin: 0 auto; padding: 48px 0 72px; }}
    header {{ border-bottom: 1px solid #d9e0e5; padding-bottom: 28px; }}
    h1, h2, h3, h4, p {{ margin-top: 0; }}
    h1 {{ margin-bottom: 14px; font-size: clamp(28px, 5vw, 46px); line-height: 1.1; }}
    h2 {{ margin: 40px 0 16px; font-size: 22px; }}
    h3 {{ margin: 0; font-size: 17px; line-height: 1.45; overflow-wrap: anywhere; }}
    h4 {{ margin-bottom: 8px; font-size: 13px; }}
    .eyebrow {{ margin-bottom: 8px; color: #0f766e; font-size: 11px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; }}
    .muted {{ color: #61707c; }}
    .meta {{ display: grid; gap: 8px; margin: 0; color: #46545f; font-size: 14px; }}
    .meta div {{ display: grid; grid-template-columns: 120px 1fr; gap: 12px; }}
    .meta dt {{ color: #72808a; }}
    .meta dd {{ margin: 0; overflow-wrap: anywhere; }}
    .summary {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 24px; }}
    .metric {{ border: 1px solid #d9e0e5; background: white; padding: 18px; }}
    .metric strong {{ display: block; font-size: 28px; }}
    .metric span {{ color: #61707c; font-size: 13px; }}
    .bug-card {{ margin-top: 14px; border: 1px solid #d9e0e5; border-left: 4px solid #94a3ad; background: white; padding: 22px; }}
    .severity-高 {{ border-left-color: #c2410c; }}
    .severity-中 {{ border-left-color: #ca8a04; }}
    .severity-低 {{ border-left-color: #0f766e; }}
    .bug-heading {{ display: flex; align-items: flex-start; justify-content: space-between; gap: 20px; }}
    .severity {{ flex: 0 0 auto; color: #64717a; font-size: 12px; font-weight: 700; }}
    .details {{ display: grid; gap: 6px; margin: 18px 0; color: #4d5b65; font-size: 12px; }}
    .details div {{ display: grid; grid-template-columns: 100px 1fr; gap: 12px; }}
    .details dt {{ color: #84909a; }}
    .details dd {{ margin: 0; overflow-wrap: anywhere; }}
    .bug-section {{ border-top: 1px solid #edf0f2; padding-top: 14px; margin-top: 14px; color: #4d5b65; font-size: 14px; line-height: 1.65; }}
    .bug-section p, .bug-section ol {{ margin-bottom: 0; }}
    .bug-section ol {{ padding-left: 20px; }}
    .table-wrap {{ overflow-x: auto; border: 1px solid #d9e0e5; background: white; }}
    table {{ width: 100%; border-collapse: collapse; min-width: 720px; font-size: 12px; }}
    th, td {{ border-bottom: 1px solid #edf0f2; padding: 12px; text-align: left; vertical-align: top; }}
    th {{ background: #fafbfc; color: #61707c; font-weight: 700; }}
    td {{ overflow-wrap: anywhere; }}
    a {{ color: #0f766e; }}
    .empty {{ border: 1px dashed #bdc8ce; padding: 24px; color: #61707c; background: white; }}
    @media (max-width: 680px) {{
      main {{ width: min(100% - 24px, 1120px); padding-top: 28px; }}
      .summary {{ grid-template-columns: 1fr; }}
      .bug-heading {{ display: block; }}
      .severity {{ display: block; margin-top: 12px; }}
      .meta div, .details div {{ grid-template-columns: 1fr; gap: 2px; }}
    }}
  </style>
</head>
<body>
  <main>
    <header>
      <p class="eyebrow">AI Web Test Lab</p>
      <h1>测试报告 #{_escape(task_id)}</h1>
      <dl class="meta">
        <div><dt>目标 URL</dt><dd>{_escape(url)}</dd></div>
        <div><dt>测试状态</dt><dd>{_escape(status)}</dd></div>
        <div><dt>生成时间</dt><dd>{_escape(generated_at)}</dd></div>
        <div><dt>错误摘要</dt><dd>{_escape(error_summary)}</dd></div>
      </dl>
      <div class="summary">
        <div class="metric"><strong>{len(steps)}</strong><span>操作步骤</span></div>
        <div class="metric"><strong>{len(errors)}</strong><span>错误事件</span></div>
        <div class="metric"><strong>{high_count}</strong><span>高严重度错误（待核实）</span></div>
      </div>
    </header>
    <section>
      <h2>Bug 分析</h2>
      <p class="muted">{analysis_note}</p>
      <p class="muted">自动化异常是待核实的问题线索；未发现错误不代表网站没有缺陷。</p>
      {bug_cards}
    </section>
    <section>
      <h2>操作步骤</h2>
      <div class="table-wrap">
        <table>
          <thead><tr><th>#</th><th>操作</th><th>目标</th><th>页面</th><th>截图</th></tr></thead>
          <tbody>{_step_rows(steps)}</tbody>
        </table>
      </div>
    </section>
  </main>
</body>
</html>
"""
    report_path = artifacts_dir / "report.html"
    report_path.write_text(document, encoding="utf-8")
    return report_path

def _generate_software_report(task_id: int, target: str, artifacts_dir: Path, result: dict[str, Any], status: str) -> Path:
    static, dep = result.get("static_analysis", {}), result.get("dependency_scan", {})
    findings = result.get("findings", [])
    rows = "".join(f"<tr><td>{_escape(f.get('id'))}</td><td>{_escape(f.get('category'))}</td><td>{_escape(f.get('severity'))}</td><td>{_escape(f.get('title'))}</td><td>{_escape(f.get('description'))}</td><td>{_escape(f.get('status'))}</td></tr>" for f in findings)
    components = "".join(f"<li>{_escape(v.get('artifact', v.get('component','unknown')) if isinstance(v, dict) else v)}</li>" for v in dep.get('vulnerabilities', [])) or '<li>未识别到依赖漏洞（工具可能不可用）</li>'
    html_doc = f"""<!doctype html><html lang='zh-CN'><meta charset='utf-8'><title>Windows 软件安全报告 #{task_id}</title><style>body{{font-family:system-ui;max-width:1100px;margin:40px auto;padding:0 20px}}table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #ddd;padding:8px;text-align:left}}th{{background:#f5f5f5}}code{{word-break:break-all}}</style><h1>Windows 软件安全报告 #{task_id}</h1><p>目标：{_escape(target)} · 状态：{_escape(status)}</p><h2>基础信息</h2><ul><li>文件：{_escape(static.get('file'))}</li><li>大小：{_escape(static.get('size'))}</li><li>SHA256：<code>{_escape(static.get('sha256'))}</code></li><li>类型：{_escape(static.get('file_type'))}</li><li>数字签名：{_escape(static.get('signed'))}</li></ul><h2>静态分析</h2><pre>{_escape(json.dumps(static, ensure_ascii=False, indent=2))}</pre><h2>依赖与漏洞</h2><ul>{components}</ul><h2>动态分析</h2><pre>{_escape(json.dumps(result.get('dynamic_analysis', {}), ensure_ascii=False, indent=2))}</pre><h2>Crash</h2><pre>{_escape(json.dumps(result.get('crash_detection', {}), ensure_ascii=False, indent=2))}</pre><h2>Security Findings</h2><table><tr><th>ID</th><th>Category</th><th>Severity</th><th>Title</th><th>Description</th><th>Status</th></tr>{rows or '<tr><td colspan=6>未发现 Finding</td></tr>'}</table></html>"""
    path = artifacts_dir / "report.html"; path.write_text(html_doc, encoding="utf-8"); return path
