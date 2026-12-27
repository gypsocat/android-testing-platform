# Windows GUI 自动探索：WSL API 协议

## 架构边界

WSL 中的 FastAPI 服务只负责 EXE 文件、任务状态、Worker 租约、事件日志、截图与最终结果。
Windows Worker 必须作为独立进程运行在 Windows 交互式桌面会话中，由 Worker 使用
`pywinauto` 的 `uia` backend 启动并探索 EXE。WSL 不执行 EXE，也不操作 Windows GUI。

建议在 `backend/.env` 设置强随机值：

```env
SOFTWARE_WORKER_TOKEN=replace-with-a-long-random-token
```

设置后，所有 `/api/software-worker/*` 请求必须携带：

```http
X-Worker-Token: replace-with-a-long-random-token
```

开发环境未设置该变量时不校验 Token。生产或局域网环境必须设置，并限制 8000 端口的访问来源。

## 用户 API

### 创建任务

```http
POST /api/software-tests
Content-Type: multipart/form-data
```

字段：

| 字段 | 类型 | 默认值 | 限制 |
| --- | --- | --- | --- |
| `exe` | file | 无 | 必填，仅 `.exe`，最大 200 MB |
| `max_actions` | integer | 50 | 1–1000 |
| `timeout_seconds` | integer | 300 | 10–7200 |

示例：

```bash
curl -X POST http://localhost:8000/api/software-tests \
  -F "exe=@sample.exe" \
  -F "max_actions=50" \
  -F "timeout_seconds=300"
```

响应包含 `task_id`、`status=queued`、文件 SHA-256、限制参数与时间戳。

### 查询任务

```http
GET /api/software-tests/{task_id}
```

响应包含任务状态、Worker、事件列表、最终 `result` 和错误信息。状态流转为：

```text
queued -> claimed -> running -> completed
                            \-> failed
```

### 获取截图或其他产物

```http
GET /api/software-tests/{task_id}/artifacts/{artifact_name}
```

## Worker API

Windows Worker 应每 2–5 秒领取一次任务。领取操作使用 SQLite 写锁保证同一任务不会同时分配给两个 Worker。

### 1. 领取任务

```http
POST /api/software-worker/tasks/claim
Content-Type: application/json

{"worker_id":"windows-worker-01"}
```

无任务时返回 JSON `null`。有任务时返回任务信息、`download_url`、`max_actions` 和
`timeout_seconds`。租约为 120 秒；租约过期的任务可被重新领取。

### 2. 下载 EXE

```http
GET /api/software-worker/tasks/{task_id}/exe?worker_id=windows-worker-01
```

Worker 应保存到 Windows 临时目录，下载后验证响应中的任务 `sha256`，测试结束后清理临时文件。

### 3. 心跳

```http
POST /api/software-worker/tasks/{task_id}/heartbeat
Content-Type: application/json

{"worker_id":"windows-worker-01"}
```

应至少每 60 秒调用一次。首次心跳将状态从 `claimed` 改为 `running` 并续租 120 秒。

### 4. 上报 UI State、Action 或日志

```http
POST /api/software-worker/tasks/{task_id}/events?worker_id=windows-worker-01
Content-Type: application/json
```

UI State 示例：

```json
{
  "event_type": "state",
  "message": "Snapshot before action 7",
  "payload": {
    "state_hash": "sha256:...",
    "screenshot": "state-0007-before.png",
    "controls": [
      {
        "control_type": "Button",
        "name": "Next",
        "automation_id": "buttonNext",
        "enabled": true,
        "visible": true,
        "bounding_rectangle": {"left": 10, "top": 20, "right": 110, "bottom": 55}
      }
    ]
  }
}
```

Action 示例：

```json
{
  "event_type": "action",
  "message": "Clicked button",
  "payload": {
    "before_state_hash": "sha256:...",
    "after_state_hash": "sha256:...",
    "action_type": "click",
    "control_identifier": "Button|buttonNext|Next|10,20,110,55",
    "action_key": "sha256(state_hash|action_type|control_identifier)",
    "changed": false,
    "success": true
  }
}
```

Snapshot 的稳定序列化结果应计算 SHA-256，生成 `state_hash`。控件列表排序和字段顺序必须固定，
否则相同界面会产生不同 Hash。每次 Action 前后都上报 Snapshot；界面未变化时也要上报 Action，
并令 `changed=false`。

Worker 的已执行集合必须使用以下唯一键，不能只用控件名称：

```text
state_hash + action_type + control_identifier
```

`control_identifier` 建议由 `control_type + automation_id + name + bounding_rectangle` 组成。
相同 State 下已执行的 Action 必须跳过。为进一步阻止 `A -> B -> A -> B`，Worker 应保留整个
任务生命周期内的 Action Key 集合，并在没有新 Action 的 State 上结束或回退。

### 5. 上传截图

```http
POST /api/software-worker/tasks/{task_id}/artifacts
Content-Type: multipart/form-data

worker_id=windows-worker-01
artifact=@state-0007-before.png
```

响应返回可通过用户 API 访问的 `url`。建议命名为
`state-{sequence:04d}-{before|after}.png`，避免覆盖。

### 6. 完成或失败

```http
POST /api/software-worker/tasks/{task_id}/complete?worker_id=windows-worker-01
Content-Type: application/json
```

成功示例：

```json
{
  "status": "completed",
  "result": {
    "actions_executed": 24,
    "states_discovered": 9,
    "stop_reason": "no_new_actions",
    "duration_seconds": 83.2
  }
}
```

失败示例：

```json
{
  "status": "failed",
  "result": {"actions_executed": 2, "states_discovered": 1},
  "error_message": "Main window did not appear before timeout"
}
```

## Worker 探索约束

第一版 Worker 不使用 AI，也不包含任何软件专属控件名、AutomationId 或步骤。只处理 UIA
可识别、`visible=true` 且 `enabled=true` 的控件：

| Control Type | Action |
| --- | --- |
| `Button` | `click` |
| `Edit` | 依次尝试 `""`、`"test"`、`"123"`、`"test@example.com"`、`"中文测试"` |
| `ComboBox` | 选择可用选项 |
| `CheckBox` | `toggle` |

每次操作后等待 UI 稳定，再抓取 UI Tree 和截图。到达 `max_actions`、`timeout_seconds`、没有新
Action、进程退出或不可恢复错误时结束，并通过完成接口回传明确的 `stop_reason`。

## 网络说明

Windows Worker 不能使用 WSL 内的 `localhost:8000`。在 WSL 中执行 `hostname -I` 获取地址，
Worker 使用 `http://<WSL_IP>:8000`。后端需以 `--host 0.0.0.0` 启动，并确保 Windows 防火墙和
WSL 网络模式允许 Windows 访问该端口。
