# Reports

保存生成的 HTML 测试报告和报告资源。

生成文件默认放在 `reports/runs/<task_id>/report.html`，与对应的
`steps.json`、`errors.json` 和截图放在同一个任务目录中。

Phase 5 报告使用规则化的错误原因和修复建议。Phase 6 已接入 LLM，
配置方法见 `ai/README.md`。`analysis.json` 保存模型分析与覆盖情况；
模型不可用或未覆盖的事件仍使用规则分析，AI 判断需人工核实。
