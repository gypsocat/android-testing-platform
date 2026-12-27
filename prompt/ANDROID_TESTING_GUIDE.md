# Android APK UI 测试指南

本指南是本项目 Android 功能的介绍与运行参考，结构参考
`android-testing-platform/source_code/RUNNING_GUIDE.md`。与参照项目的单体
教学平台不同，这里将 Android 测试接入已有的 Web URL、Windows EXE 测试平台：

- Next.js 前端创建并查看三类任务；
- FastAPI 后端持久化 APK、任务、事件和产物；
- 独立 Android Worker 在连接设备的 Windows/macOS/Linux 主机上执行 ADB 和
  uiautomator2 操作。

只应测试已获得授权的 APK 和设备。UI 探索会点击控件和填写输入框，可能改变应用数据。

## 已实现功能

- `.apk` 上传校验、500 MB 限制和 SHA-256 完整性校验。
- 设备定向任务、租约领取、心跳、事件上报、产物上传和完成回传。
- APK 安装、应用数据重置、启动、UI XML 解析和动态值规整化状态哈希。
- 可选择随机、DFS 覆盖优先或 BFS 覆盖优先的 UI 探索；每一步保留截图和 UI XML。
- `FATAL EXCEPTION` logcat 崩溃检测与日志产物上传。
- 前端任务列表与详情页，展示动作、截图、UI XML、logcat 和探索摘要。

APK 测试当前是面向真实设备/模拟器的动态测试，不是 APK 反编译或静态漏洞扫描。它覆盖
安装与包名识别、应用重置和权限弹窗、UI 状态探索、点击/长按/输入/滑动/返回动作、
截图与 UI XML 证据、目标应用崩溃（logcat `FATAL EXCEPTION`）以及可选的性质断言。
性质测试支持前置条件、受控动作序列和最终断言；探索算法支持 random、DFS、BFS 及插件。

当前 `algorithm`、性质测试概率和权重字段已由 API 保存；随机策略使用动作权重，DFS/BFS
根据已观察到的状态图优先覆盖较少见的控件。平台已提供算法/性质插件、操作重放、HTML
报告、误报标记、取消控制和设备占用保护。

## 架构与目录

```text
frontend/app/page.tsx       # Web / EXE / APK 三类型任务界面
backend/app/android_tests.py # Android API、SQLite 表与产物访问
android_worker/worker.py     # 远程领取任务并驱动设备
tester/android/              # 设备适配、候选动作、UI 状态哈希
reports/android-tests/<id>/  # APK 原文件与 Worker 上传的产物
```

后端运行在可访问 SQLite 和文件存储的位置；Worker 必须运行在可访问 Android 设备的主机。
两者可以是同一台机器，也可以通过局域网 HTTP 通信。

## 一、环境准备

### 1. Python 和依赖

建议使用 Python 3.10 或更高版本。在仓库根目录创建并激活虚拟环境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend\requirements.txt
pip install -r android_worker\requirements.txt
```

`backend/requirements.txt` 提供 FastAPI 服务依赖；`android_worker/requirements.txt`
提供 `requests`、`uiautomator2` 和 `adbutils`。

### 2. Android SDK 与设备

安装 Android SDK Platform-Tools，并将其 `platform-tools` 目录加入 `PATH`，确保：

```powershell
adb version
adb devices
```

设备必须显示为 `device`。真机需要开启开发者选项和 USB 调试并确认授权；模拟器可从
Android Studio 启动。记录设备 ID，例如 `emulator-5554`。

建议额外安装 Android SDK Build-Tools（含 `aapt`/`aapt2`）或 Android Studio 的
`apkanalyzer`。Worker 依次尝试这些工具解析 APK 包名；若它们都缺失，会比较安装前后的
第三方包列表作为回退。对于覆盖安装、或同时出现多个新包的情况，回退无法可靠识别包名，
因此仍应安装其中一个 APK 分析工具。

## 二、启动平台

在仓库根目录启动后端：

```powershell
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000
```

另开终端启动前端：

```powershell
cd frontend
npm install
npm run dev
```

默认地址：

- 前端：`http://localhost:3000`
- 后端：`http://localhost:8000`
- OpenAPI：`http://localhost:8000/docs`

如 Worker 位于另一台机器，将前端 `NEXT_PUBLIC_API_URL` 和 Worker `--server` 指向
后端可访问的 URL，不能使用该 Worker 自己的 `localhost`。

## 三、启动 Android Worker

先确认 Worker 主机能看见目标设备：

```powershell
adb devices
```

再从仓库根目录启动：

```powershell
python -m android_worker.worker --server http://127.0.0.1:8000 --worker-id android-worker-01 --device-id emulator-5554
```

`--device-id` 是必填项（或设置等价的 `ANDROID_DEVICE_ID`）。后端在任务领取事务中保证同一
设备同时最多执行一个有效租约任务；同设备的其他任务会继续保持 `queued`，直到前一任务完成、
取消或其租约过期。

可选设置服务端与 Worker 共用的令牌；未设置时仅适合可信本地开发环境：

```powershell
$env:ANDROID_WORKER_TOKEN = "replace-with-a-long-random-secret"
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

在 Worker 终端设置相同的 `ANDROID_WORKER_TOKEN` 后再启动 Worker。后端也兼容
`SOFTWARE_WORKER_TOKEN`，便于与 Windows Worker 统一部署。

## 四、创建和查看 APK 测试

1. 打开前端，选择 **Android APK UI 测试**。
2. 选择 `.apk`，填写 `adb devices` 中的设备 ID。
3. 设置测试用例数、每用例事件数和探索算法。可选随机种子用于复现实验；随机算法还可
   配置 click/long_click/input/back/swipe 的非负动作权重（至少一个权重必须大于零），并选择
   上、下、左、右滑动方向。长按和方向信息会保存到事件、产物和重放任务中。
4. 提交任务。
5. Worker 领取任务后，前端详情会显示 `claimed`、`running`、`completed` 或 `failed`。
6. 在详情中查看每次动作的截图、UI XML；若发现崩溃，可下载关联的 logcat。
   当动作跳转到其他应用或系统界面时，Worker 会重新启动目标包，并上传带 `recovery` 标记的
   截图/XML 状态事件。
   若动作触发 Android 授权弹窗，Worker 最多连续允许 5 个弹窗，并记录 `permission_allow`
   系统事件、授权数量及对应截图/XML。
7. 有动作记录的任务详情可选择“按记录动作创建重放任务”。新任务复制原 APK、设备和
   动作序列，以 `replay` 策略按原顺序运行；重放任务仍由匹配设备的 Worker 领取。
8. 已完成任务可在详情打开 HTML 测试报告；报告汇总执行状态、探索统计、发现项和动作产物。
9. 对已知非缺陷的崩溃或性质失败，可在详情中标记为“误报”。规则按 APK SHA-256、发现
   指纹和类型复用，因此同一 APK 版本的新任务会自动抑制相同发现；列表与 HTML 报告保留
   原始证据并显示已抑制状态。
10. 任务详情和 HTML 报告显示 UI 状态覆盖：不同状态哈希数、唯一状态转换数，以及每条
    转换的动作和观察次数。

HTML 报告的“安装环境”部分会记录 Worker 设备的 Android 版本、SDK、设备型号以及
`adb`、`aapt`、`aapt2`、`apkanalyzer` 的可用性，便于复现安装或包名解析问题。

任务状态说明：`queued` 等待合适的 Worker，`claimed` 已领取，`running` 正在执行，
`completed` Worker 已正常结束，`failed` 执行或通信失败。`completed` 不表示 APK 没有缺陷。

已排队任务点击“取消测试”后会立即变为 `cancelled`。已被 Worker 领取或正在运行的任务会
标记为取消请求；Worker 在下一次心跳（最多约 45 秒）或下一次动作前安全结束，并上报
`cancelled`。取消不会删除已经保存的 APK、事件或产物。

已领取或运行中的任务可暂停。Worker 在当前动作完成后进入等待，同时继续心跳保留设备租约；
恢复后继续执行下一动作。暂停任务也可以直接取消。

## 五、API 概览

用户接口：

- `POST /api/android-tests`：multipart 上传字段 `apk`、`device_id`、`test_cases`、`events_per_case`。
- `POST /api/android-tests/{task_id}/replay`：以已记录的动作创建独立重放任务。
- `POST /api/android-tests/{task_id}/false-positives`：标记指定发现指纹为误报并刷新报告。
- `POST /api/android-tests/{task_id}/cancel`：取消排队任务或请求正在执行的 Worker 停止。
- `POST /api/android-tests/{task_id}/pause`、`POST /api/android-tests/{task_id}/resume`：在动作边界暂停或恢复已领取任务。
- `GET /api/android-tests`：列出任务。
- `GET /api/android-tests/{task_id}`：任务详情和已上报事件。
- `GET /api/android-tests/{task_id}/artifacts/{artifact_name}`：读取截图、XML 或 logcat。

Worker 接口（可由 `ANDROID_WORKER_TOKEN` 保护）：

- `POST /api/android-worker/tasks/claim`
- `GET /api/android-worker/tasks/{task_id}/apk?worker_id=...`
- `POST /api/android-worker/tasks/{task_id}/heartbeat`
- `POST /api/android-worker/tasks/{task_id}/events`
- `POST /api/android-worker/tasks/{task_id}/artifacts`
- `POST /api/android-worker/tasks/{task_id}/complete`

完整请求/响应模型可在运行中的 `/docs` 查看。

## 性质检查插件

在创建 APK 任务时启用 UI 性质检查，并设置每次 UI 动作后的抽样概率。Worker 会加载
`tester/android/plugins/properties/*.py` 中的 `test_*` 函数；函数接收一个
`PropertyContext`，可检查动作前后的 XML、状态哈希和目标包可见节点。抛出
`AssertionError` 会作为 `property` finding 上报，`PropertyInconclusive` 表示该次无法判定。

默认包含 `builtin.test_target_ui_visible` 和
`state_observable.test_state_remains_observable`。插件可使用受控的 `tap`、`input` 和
`press_back` 接口；每个性质最多执行 3 个动作，且动作会保存截图/XML、上报事件并进入重放
序列。仅对已授权的测试数据编写会修改应用状态的性质。示例与完整约束见
`tester/android/plugins/properties/README.md`。

## 探索算法插件

Worker 和后端会加载 `tester/android/plugins/algorithms/*.py` 中的 `Explorer` 子类；插件
声明唯一 `name` 并实现 `choose(state, actions, graph, rng)`。可用算法由
`GET /api/android-tests/algorithms` 返回，前端创建表单自动显示。默认示例
`input-first` 优先尝试可编辑控件；完整约束见 `tester/android/plugins/algorithms/README.md`。
插件代码在后端和 Worker 进程中执行，仅安装可信代码。

## 六、自检与排障

```powershell
python -m compileall -q backend\app tester\android android_worker
python -c "from backend.app.main import app; print([route.path for route in app.routes if 'android' in route.path])"
```

常见问题：

- `adb` 找不到：将 Android SDK 的 `platform-tools` 加入 `PATH`，重新打开终端。
- `unauthorized`：在设备上确认 USB 调试授权，然后运行 `adb devices` 重试。
- Worker 一直无任务：确认 `--device-id` 与任务设备 ID 完全一致，并检查后端 URL 和令牌。
- 下载 hash 不匹配：不要修改后端 `reports/android-tests/<id>/` 中的 APK；重新创建任务。
- `uiautomator2` 连接失败：确认设备在线、APK 可安装，并检查设备上的自动化服务是否可启动。
- 任务租约过期：Worker 默认每 45 秒心跳一次；检查 Worker 到后端的网络连接。

## 与参照项目的对应关系

| 参照项目能力 | 本项目位置 | 当前状态 |
| --- | --- | --- |
| FastAPI/SQLite 任务管理 | `backend/app/android_tests.py` | 已实现，支持远程 Worker |
| 设备和 UI 状态适配 | `tester/android/device.py`、`state.py` | 已实现基础版本 |
| 候选 UI 动作 | `tester/android/actions.py` | 已实现基础版本 |
| 截图/XML/崩溃产物 | `android_worker/worker.py` | 已实现 |
| DFS/BFS 与算法插件 | `android-testing-platform/source_code/plugins/algorithms` | 待接入 |
| 性质插件与受控动作 | `tester/android/plugins/properties` | 已实现基础框架 |
| 探索算法插件 | `tester/android/plugins/algorithms` | 已实现基础框架 |
| 操作序列重放 | `POST /api/android-tests/{task_id}/replay`、`android_worker/worker.py` | 已实现 |
| HTML 报告 | `backend/app/android_reports.py` | 已实现基础汇总报告 |
| 崩溃去重与误报标记 | `android_worker/worker.py`、`android_false_positive_rules` | 已实现 |
| 取消与安全停止 | `POST /api/android-tests/{task_id}/cancel`、Worker 心跳 | 已实现 |
| 暂停与恢复 | `POST /api/android-tests/{task_id}/pause`、`resume` | 已实现 |
| 设备占用保护 | Android Worker 领取事务 | 已实现 |
| UI 状态转换与覆盖统计 | `android_test_state_transitions` | 已实现 |
