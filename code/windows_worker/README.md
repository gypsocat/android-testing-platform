# Windows Software Test Worker

此目录是独立的 Windows Worker，必须在 Windows 交互式桌面会话运行，不能在 WSL 或 Windows 服务会话运行。

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r windows_worker\requirements.txt
$env:SOFTWARE_TEST_SERVER = "http://<WSL_IP>:8000"
$env:SOFTWARE_WORKER_TOKEN = "replace-with-the-backend-token"
python -m windows_worker.worker
```

后端应从 WSL 使用 `uvicorn backend.app.main:app --host 0.0.0.0 --port 8000` 启动。可通过 WSL 的
`hostname -I` 查找 `<WSL_IP>`。Worker 每三秒领取任务、每 45 秒续租，在 Windows 临时目录验证并
运行 EXE，任务结束后自动清理。

Worker 使用 `pywinauto` 的 `uia` backend，只探索可见且启用的 Button、Edit、ComboBox 和
CheckBox。它不会使用 AI，也不包含软件专属控件名、AutomationId 或测试步骤。
