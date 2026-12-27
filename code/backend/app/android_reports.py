from __future__ import annotations

import html
from pathlib import Path
from typing import Any


def render_android_report(task: dict[str, Any], events: list[dict[str, Any]], target: Path) -> None:
    result = task.get("result") or {}
    transitions = task.get("state_transitions") or []
    covered_states = {state for transition in transitions for state in (transition["source_state_hash"], transition["target_state_hash"])}
    action_rows = []
    findings = []
    for event in events:
        payload = event.get("payload") or {}
        if event.get("event_type") == "action":
            action = payload.get("action") or {}
            artifacts = _links(payload, ("screenshot_url", "hierarchy_url"))
            action_rows.append(
                "<tr>"
                f"<td>{html.escape(str(payload.get('case_index', '-')))}</td>"
                f"<td>{html.escape(str(payload.get('event_index', '-')))}</td>"
                f"<td>{html.escape(str(action.get('kind', event.get('message', '-'))))}</td>"
                f"<td><code>{html.escape(str(payload.get('before_state_hash', '-')))}</code> → <code>{html.escape(str(payload.get('after_state_hash', '-')))}</code></td>"
                f"<td>{artifacts}</td></tr>"
            )
        if event.get("event_type") == "error":
            suppressed = bool(payload.get("suppressed"))
            findings.append(
                "<li" + (" class='suppressed'" if suppressed else "") + "><strong>"
                + html.escape(str(event.get("message") or payload.get("type") or "Error"))
                + (" (marked false positive)" if suppressed else "")
                + "</strong><pre>"
                + html.escape(_pretty_payload(payload))
                + "</pre>"
                + _links(payload, ("logcat_url", "screenshot_url", "hierarchy_url"))
                + "</li>"
            )

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
        f"<title>Android 测试报告 #{task['task_id']}</title>{_styles()}</head><body>"
        f"<main><h1>Android APK UI 测试报告</h1><p class='muted'>任务 #{task['task_id']} · {html.escape(str(task.get('filename', '')))}</p>"
        "<section class='summary'><div><span>状态</span><strong>"
        + html.escape(str(task.get("status", "-")))
        + "</strong></div><div><span>设备</span><strong>"
        + html.escape(str(task.get("device_id", "-")))
        + "</strong></div><div><span>算法</span><strong>"
        + html.escape(str(result.get("algorithm", task.get("algorithm", "-"))))
        + "</strong></div><div><span>动作 / 状态</span><strong>"
        + html.escape(f"{result.get('actions_executed', 0)} / {result.get('states_discovered', 0)}")
        + "</strong></div></section>"
        + (f"<p class='error'>{html.escape(str(task['error_message']))}</p>" if task.get("error_message") else "")
        + ("<h2>安装环境</h2><pre>" + html.escape(_pretty_payload(result["installation"])) + "</pre>" if isinstance(result.get("installation"), dict) else "")
        + "<h2>状态覆盖</h2><p>已观察 " + str(len(covered_states)) + " 个状态、" + str(len(transitions)) + " 条唯一转换。</p><table><thead><tr><th>起始状态</th><th>目标状态</th><th>动作</th><th>次数</th></tr></thead><tbody>"
        + ("".join("<tr><td><code>" + html.escape(str(transition["source_state_hash"])) + "</code></td><td><code>" + html.escape(str(transition["target_state_hash"])) + "</code></td><td>" + html.escape(str((transition.get("action") or {}).get("kind", "-"))) + "</td><td>" + html.escape(str(transition["observed_count"])) + "</td></tr>" for transition in transitions) or "<tr><td colspan='4'>尚无状态转换。</td></tr>")
        + "</tbody></table>"
        + "<h2>发现项</h2>"
        + ("<ol>" + "".join(findings) + "</ol>" if findings else "<p>未上报崩溃或性质检查失败。</p>")
        + "<h2>动作序列</h2><table><thead><tr><th>用例</th><th>事件</th><th>动作</th><th>状态转换</th><th>产物</th></tr></thead><tbody>"
        + ("".join(action_rows) or "<tr><td colspan='5'>没有记录到动作。</td></tr>")
        + "</tbody></table></main></body></html>",
        encoding="utf-8",
    )


def _links(payload: dict[str, Any], names: tuple[str, ...]) -> str:
    links = []
    for name in names:
        value = payload.get(name)
        if isinstance(value, str) and value:
            links.append(f"<a href='{html.escape(value, quote=True)}' target='_blank'>{html.escape(name)}</a>")
    return " · ".join(links) or "-"


def _pretty_payload(payload: dict[str, Any]) -> str:
    return "\n".join(f"{key}: {value}" for key, value in payload.items())


def _styles() -> str:
    return """<style>body{margin:0;background:#f4f6f8;color:#172033;font:15px Arial,sans-serif}main{max-width:1100px;margin:32px auto;background:#fff;padding:32px;border:1px solid #dce3ea}h1{margin:0}.muted{color:#667085}.summary{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:24px 0}.summary div{border:1px solid #dce3ea;padding:14px}.summary span{display:block;color:#667085;font-size:12px}.summary strong{display:block;margin-top:6px;word-break:break-word}.error{padding:12px;background:#fff1f1;color:#a11}table{border-collapse:collapse;width:100%}th,td{padding:10px;text-align:left;vertical-align:top;border:1px solid #dce3ea}th{background:#f7f9fb}code,pre{white-space:pre-wrap;word-break:break-word}pre{font-size:12px;background:#f7f9fb;padding:8px}a{color:#087f7a}li{margin:12px 0}.suppressed{opacity:.55;text-decoration:line-through}@media(max-width:700px){.summary{grid-template-columns:repeat(2,1fr)}main{margin:0;padding:18px;border:0}}</style>"""
