# Backend

FastAPI API 层，使用 SQLite 保存本地测试任务。

请从项目根目录启动：

```bash
uvicorn backend.app.main:app --reload
```

可选代理配置通过启动终端的 `TEST_BROWSER_PROXY` 环境变量读取。
若使用 `backend/.env` 文件配置，请显式添加 `--env-file backend/.env`；
默认启动命令不会自动读取该文件。SQLite 路径目前固定，`DATABASE_PATH` 仅为预留模板。

当前接口：

- `GET /health`
- `POST /api/tasks`：创建 `pending` 任务，校验 `http`/`https` URL
- `GET /api/tasks`
- `GET /api/tasks/{task_id}`
- `POST /api/tasks/{task_id}/run`：启动或重试任务
- `GET /api/tasks/{task_id}/report`：查看 HTML 测试报告
- `GET /api/tasks/{task_id}/results`：获取任务、错误事件和操作步骤
- `GET /api/tasks/{task_id}/artifacts/{filename}`：访问报告截图和 JSON 产物
- `POST /api/software-tests`：上传 EXE 并创建 Windows GUI 自动探索任务
- `GET /api/software-tests/{task_id}`：查询 GUI 探索状态、事件与结果

软件任务在 Windows Worker GUI 探索结束，并且静态分析完成（或失败）后视为结束；
前端会轮询任务详情并展示状态、事件、截图和 DeepSeek/规则分析摘要。Web、EXE、APK
完成回调都会生成 AI 分析结果；未配置 `AI_API_KEY` 或调用失败时自动使用规则分析。

Windows Worker 通信协议见 `backend/SOFTWARE_WORKER_API.md`。WSL 后端仅管理文件、
任务、日志和结果，不会在 WSL 内启动或操作 Windows EXE。

任务完成后，运行产物保存在 `reports/runs/<task_id>/`：

- `steps.json`：自动化操作步骤
- `errors.json`：错误事件详情
- `*.png`：操作过程截图

任务状态：

- `pending`：已创建，等待启动
- `running`：后台执行中
- `completed`：执行完成
- `failed`：执行失败，可从前端重试

数据库文件默认生成在 `backend/data/app.sqlite3`。

已集成 `tester/`、HTML 报告生成和可选 LLM 分析，配置见 `ai/README.md`。
