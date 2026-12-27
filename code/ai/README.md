# 远程开源模型 API

不安装、不运行本地模型。默认调用 DeepSeek `deepseek-chat`，也支持其他
托管开源模型的 Chat Completions 兼容接口。供应商需要有效 API Key，可能收费；
项目不提供公共免费 Key。

复制 `backend/.env.example` 为 `backend/.env`，设置：

```dotenv
AI_ENABLED=true
AI_BASE_URL=https://api.deepseek.com
AI_MODEL=deepseek-chat
AI_API_KEY=填写你申请的有效密钥
AI_TIMEOUT_SECONDS=120
AI_JSON_MODE=true
```

从项目根目录启动后端：

```bash
python -m uvicorn backend.app.main:app --reload --env-file backend/.env
```

请求路径为 `AI_BASE_URL/chat/completions`，不要把完整接口路径填入基础地址。
其他供应商使用其实际 HTTPS 基础地址（可能包含 `/v1`）和模型 ID。
密钥只保留在后端，不要放进 `NEXT_PUBLIC_*` 变量或聊天消息。
若供应商不支持 JSON response_format，可设置 `AI_JSON_MODE=false`。
此适配器仅支持文本聊天响应，不支持流式、工具调用和供应商专用协议。

WSL 使用 Windows Clash 时，后端 HTTP 客户端可使用终端 `HTTPS_PROXY`，
同时设置 `NO_PROXY=localhost,127.0.0.1,::1`。这与 Playwright 的
`TEST_BROWSER_PROXY` 是独立配置，不需要下载任何模型。

## 输出与边界

- 测试结束后调用远程模型，保存 `reports/runs/<task_id>/analysis.json`。
- 网页自动展示分析摘要、原因假设、严重度、置信度、证据、验证步骤和修复建议。
- 操作截图直接在网页内展示，可点击查看完整图片，也可打开 HTML 报告。
- 原始日志相同类型、消息和页面地址的事件合并分析，再映射回所有对应错误编号。
- 每次最多分析 20 组错误，限制上下文约 12000 字符；未覆盖的事件仍使用规则分析。
- 无错误不调用模型；未配置密钥、未启用、超时、HTTP 错误、非法 JSON 或错误编号不匹配均回退规则。
- AI 输出严格校验，报告转义 HTML，模型只输出待人工核实的假设，不执行任何网页指令。
- 启用远程服务意味着发送 URL、错误日志和部分步骤给该服务。请求会尝试去除 URL 查询参数、
  Cookie、密码和 Token 等常见敏感字段，但不保证完整匿名化；不要发送敏感网站数据。
- 不上传截图或完整网页，不向前端返回 API Key；本地原始日志仍可能包含敏感信息。
- 历史报告不自动重新分析；启用 AI 后创建新任务。任务在 AI 分析期间保持 `running` 状态。
