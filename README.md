# AI Web 自动化测试平台

单用户、本地运行的 MVP 项目。平台接收网站 URL，使用 Playwright 自动探索网站，收集错误，并生成带 AI 分析的 HTML 测试报告。

## 项目结构

```text
.
├── frontend/   # Next.js + Tailwind 前端
├── backend/    # FastAPI API 和任务编排
├── tester/     # Playwright 自动化测试模块
├── ai/         # LLM 错误分析模块
└── reports/    # 生成的测试报告
```

## 当前阶段

Phase 1 已完成基础目录、前后端入口和本地配置模板。

Phase 2 已完成 URL 输入、SQLite 任务持久化、任务列表、任务详情和启动/重试状态流转。

Phase 3 已完成 Playwright Chromium 集成和有限范围的页面自动探索。

Phase 4 已完成 JavaScript、网络、HTTP 5xx 和页面操作异常收集。

后续阶段按以下顺序推进：

1. Phase 6：已实现远程开源模型 API 集成，需配置有效 API Key 后进行真实模型验证。

Phase 5 已完成 HTML 报告生成和报告访问接口。

## 本地启动

前端和后端分别启动：

```bash
cd frontend
npm install
npm run dev
```

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
python -m playwright install chromium
uvicorn backend.app.main:app --reload
```

默认地址：

- 前端：http://localhost:3000
- 后端：http://localhost:8000
- API 文档：http://localhost:8000/docs

推荐使用真实交互测试站点
`https://the-internet.herokuapp.com/` 验证后续 Playwright 流程。该站点提供登录、表单、复选框、下拉框、动态控件和 JavaScript 错误等测试页面。

## 功能测试

打开 http://localhost:3000，输入获授权的网站 URL，点击「开始自动测试」。
任务会自动执行，网页每 2.5 秒刷新任务状态。完成后自动展示结果，
点击任务列表中的「查看测试报告」打开 HTML 报告和截图。
执行失败的任务可点击「重试测试」。

探索最多包含 5 个同源页面，输入框、下拉框和按钮也有数量上限。
自动填写和点击可能提交表单、修改网站数据，请勿在未获授权的生产网站上测试。
`completed` 表示测试流程完成，不代表网站无错误。报告原因和建议目前基于固定规则，
可启用 Phase 6 的 LLM 分析，配置方法见 `ai/README.md`。
默认远程模型为 `deepseek-chat`；需自行配置供应商的有效 API Key，可能产生调用费用。
未配置或调用失败时自动回退规则分析。测试完成后直接在页面展示结果和操作截图。

若前端提示 `next: not found`，请在 `frontend/` 中重新执行 `npm install`。
若 Chromium 缺少 Linux 系统依赖，执行 `python -m playwright install --with-deps chromium`。
前端默认连接 http://localhost:8000；如需修改，可复制
`frontend/.env.example` 为 `frontend/.env.local`，修改后重启前端。
后端必须从项目根目录运行。

## WSL Ubuntu 22.04

前后端都在 WSL 中启动，Windows 浏览器通常可通过上述 `localhost` 地址访问。
Windows 上的 Clash 系统代理不一定自动应用到 WSL。若 npm 或浏览器无法联网，
先确认 Clash 的实际 HTTP / Mixed 端口，并启用 Allow LAN；WSL NAT 模式下使用
Windows 主机 IP，镜像网络模式下可使用 `127.0.0.1`。仅在当前终端设置
`HTTP_PROXY` 和 `HTTPS_PROXY` 为 `http://主机IP:实际端口`，同时设置
`NO_PROXY=localhost,127.0.0.1,::1`，避免本地前后端请求进入代理。
不要把示例端口当成实际 Clash 端口，也不要为此关闭 Windows 防火墙。

Playwright Chromium 不会仅靠上述 HTTP 环境变量自动使用代理。如果被测网站需要
Clash，请在启动后端的同一终端设置 `TEST_BROWSER_PROXY=http://主机IP:实际端口`，
然后重启后端；不需要代理时不设置该变量。浏览器代理会绕过本地回环地址。

`npm install --registry=https://registry.npmjs.org` 可使用官方依赖源。
`/mnt/d` 下安装大量小文件可能较慢，后续可考虑将项目复制到 WSL 的 Linux 文件系统中开发。
