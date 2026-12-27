# Android Testing Platform 架构与能力对比分析

## 结论摘要

`android-testing-platform` 是一个面向 Android APK 的本地自动化探索与教学原型；当前根目录项目（下称“本项目”）是面向 Web URL 和 Windows EXE 的软件安全测试平台。两者的目标对象、运行环境、设备控制方式和结果模型均不同。

Android 平台的功能必须作为本项目的**一级测试类型（`android`）**纳入：复用本项目的统一任务、前端、报告、AI 分析和 Worker 调度基础设施，但不能复用 Windows GUI Explorer 或 Playwright 测试引擎。应新增 Android Worker、Android 设备适配层、状态图探索、性质插件、误报规则及重放服务。

## 1. 两个项目的定位

| 维度 | 本项目 | `android-testing-platform` |
| --- | --- | --- |
| 主要目标 | Web 页面质量测试、Windows EXE 静态安全分析和 GUI 动态探索 | Android APK 的 UI 状态化探索测试与教学 |
| 被测对象 | `http/https` URL、Windows `.exe` | 本地 `.apk`、USB 真机或 Android 模拟器 |
| 动态自动化技术 | Playwright（Web）；pywinauto/UI Automation（Windows） | adb + uiautomator2/openatx |
| 架构形态 | Next.js 前端 + FastAPI API + SQLite + 本地/远端 Windows Worker | FastAPI + Jinja2 + SQLite 的单机一体化应用 |
| 测试策略 | 有限控件遍历；Windows 侧顺序选取候选控件 | 随机、DFS、BFS 状态空间探索；可插拔算法和性质 |
| 主要问题发现 | Web JS/控制台/网络/HTTP 5xx；EXE 静态风险和运行观察 | 目标 App `FATAL EXCEPTION` 崩溃、性质断言违反 |
| 可复现性 | Web 保存步骤；Windows Worker 保存运行事件 | 为每个事件保存 selector、坐标、状态、截图与 XML，并提供错误重放 |

## 2. `android-testing-platform` 的架构与实现

### 2.1 分层结构

```text
浏览器（Jinja2 页面，任务配置/实时详情/报告）
                    │ 表单与轮询
FastAPI 路由层（任务、暂停/恢复/停止、误报、重放）
                    │ 后台任务
Android 测试编排器（runner）
   ├── 设备适配层：adb + uiautomator2
   ├── 状态层：UI XML 解析、规范化、状态哈希、状态图
   ├── 动作层：候选控件与 click/input/swipe/back 等动作
   ├── 算法层：random / DFS / BFS / 外部算法插件
   ├── 性质层：外部性质插件与断言执行协议
   └── 报告/重放层：HTML、截图/XML、错误序列、误报规则
                    │
SQLite（tasks / events / errors / replays / diagnostics）+ 文件产物
                    │
Android 真机或模拟器（adb / uiautomator2）
```

核心实现在 `android-testing-platform/source_code/platform_code/`：

- `main.py`：HTML 页面、任务创建、实时状态接口、暂停/恢复/停止、误报标记与重放入口；测试本身通过 FastAPI `BackgroundTasks` 在同一进程执行。
- `runner.py`：单个测试任务的主循环；安装 APK、按测试用例重置环境、选择普通探索或性质执行、记录事件和错误。
- `device.py`：设备边界。使用 adb 安装 APK、清数据、清 logcat、启动/停止 App；使用 uiautomator2 读取 XML、截图、执行 UI 动作、等待页面稳定、检测目标包崩溃。
- `state.py`：将 UI XML 转为树，保留控件语义和层级、忽略坐标等易变字段，替换时间/数字/UUID/URL 等动态文本，再以 SHA-256 前缀计算状态哈希。
- `actions.py`：从可见 UI 节点生成动作，保存 selector、bounds 和坐标；过滤系统栏和缺少语义的噪声节点。
- `algorithms.py`：维护状态图和动作覆盖计数，内置 random/DFS/BFS，并从 `plugins/algorithms/*.py` 动态加载 `Explorer` 子类。
- `properties.py`：从 `plugins/properties/*.py` 动态加载 `test_*` 函数；通过受控 `PropertyContext` 提供 `tap`、`set_text`、`require_*`、`final_assert_*` 等操作。
- `reports.py`、`replay.py`、`false_positives.py`：生成任务/错误 HTML，按事件序列重放，并以规则抑制已确认误报。

### 2.2 任务运行流程

1. 用户输入设备序列号、APK 路径、用例数、每例事件上限、算法、随机种子、动作权重及性质概率。
2. 平台通过 adb 安装 APK，并借助 `aapt`、`aapt2` 或 `apkanalyzer` 解析包名。
3. 每个用例先强制停止 App、清除应用数据和 logcat、启动 App、自动允许权限，再等待 UI 状态连续稳定。
4. 平台读取 UI XML，计算规范化状态哈希，生成可执行候选动作；按配置选择普通探索或性质插件。
5. 每个动作后至少间隔一秒、等待稳定、保存截图/XML/前后状态哈希和事件元数据，并更新状态图。
6. 从 logcat 识别目标包的 `FATAL EXCEPTION`；性质最终断言失败则记录非崩溃错误。错误按特征去重。
7. 未被误报规则抑制的崩溃/性质错误会终止当前用例；结束后生成总报告与每个错误的独立报告。

### 2.3 已具备的功能

1. **Android 环境与 APK 管理**：指定设备，校验/安装 APK，解析包名，应用重置与权限自动允许。
2. **真实设备 UI 自动化**：支持 click、long click、输入、滑动、返回和系统恢复动作。
3. **稳定性控制**：操作最小时间间隔与“连续多个相同状态哈希”的 UI 稳定等待。
4. **状态空间探索**：随机、DFS、BFS；状态图、访问次数、动作覆盖计数以及探索决策诊断。
5. **可扩展教学机制**：学生可在插件目录添加探索算法和性质函数，插件无法直接绕过平台的事件记录接口。
6. **性质测试**：前置条件不满足和中间步骤不完整不记为错误；只有最后 `final_assert_*` 失败才是性质违反。
7. **错误检测与去重**：检测目标 App 崩溃和性质违反，以异常首栈帧或性质/页面特征形成指纹。
8. **证据与报告**：逐步截图、原始 UI XML、事件日志、状态哈希、决策日志、任务总报告和错误报告。
9. **误报与重放**：可创建匹配指纹或错误类型的误报规则；重放优先使用 selector，坐标作为降级策略。
10. **任务控制**：本地运行中的任务可暂停、恢复或停止；同一设备的并发约束在规格中定义。

## 3. 本项目的现有架构与功能

```text
Next.js + Tailwind 前端
          │ REST API / 轮询
FastAPI 后端 + SQLite
   ├── Web 测试：后台任务 → Playwright runner
   ├── Windows 软件任务：上传 EXE → 静态分析 + Worker 租约队列
   ├── 报告服务：HTML / JSON / 截图产物
   └── 可选 AI 分析
          │
  Windows Worker（独立交互式桌面）→ pywinauto/UIA → 事件和截图回传
```

现有实现的关键能力如下：

- Web 测试任务可创建、启动、重试、查询、查看报告和下载产物。Playwright 对同源页面进行有限探索，填写输入框、操作复选框/下拉框/按钮，并收集 JavaScript、控制台、网络、HTTP 5xx 与操作异常。
- Windows 软件测试支持 EXE 上传、SHA-256、200 MB 上限、后台静态分析、任务租约、心跳、事件/截图上传及完成回传。Windows Worker 在交互式桌面用 pywinauto 探索安装器和应用控件。
- 静态分析由 `tester/software/` 协调依赖扫描、capa/DIE 等工具适配结果；运行时行为和崩溃观察由 Windows Worker 产生。
- 统一报告在 `reports/generator.py` 生成；可选 LLM 分析位于 `ai/analyzer.py`。

## 4. 功能差异与覆盖关系

| 能力 | 本项目当前状态 | Android 参照项目状态 | 最终本项目要求 |
| --- | --- | --- | --- |
| Android 设备发现/选择 | 缺失 | 输入 adb 设备序列号 | 必须新增，最好提供 `adb devices` 列表和刷新 |
| APK 上传或路径管理 | 缺失 | 输入本地 APK 路径 | 必须新增；建议支持受控上传，并保留可信本地路径模式 |
| APK 安装、包名解析、清数据 | 缺失 | 已实现 | 必须新增 |
| adb/uiautomator2 设备控制 | 缺失 | 已实现 | 必须新增独立 Android adapter/worker |
| Android UI 状态规范化 | 缺失 | XML 树、动态值处理、哈希 | 必须新增 |
| Android 动作与探索算法 | 缺失 | random/DFS/BFS、插件 | 必须新增并保留插件接口 |
| 性质测试 | 缺失 | 受控 `PropertyContext`、插件 | 必须新增 |
| Android 崩溃检测 | 缺失 | 解析目标包 logcat | 必须新增；宜增加 ANR/Native crash 扩展 |
| Android 错误去重 | Web/Windows 各有结果但无 Android 指纹模型 | 崩溃和性质指纹 | 必须新增 Android 特有指纹 |
| 事件截图与 UI XML | Web/Windows 已保存截图/事件 | 截图、XML、状态/坐标均保存 | 必须新增 XML 与 Android 事件字段 |
| 错误重放 | 当前没有统一的错误重放闭环 | 已实现基础重放 | 必须新增，且作为跨测试类型的公共能力演进 |
| 误报管理 | 缺失 | 规则抑制 | 必须新增，优先设计为通用 findings 规则 |
| 暂停/恢复/停止 | Web 只有启动/重试；Worker 由租约处理 | 已实现进程内控制 | Android 必须支持；建议抽象为任务取消/控制机制 |
| 分布式执行 | Windows 有 Worker 租约模型 | 单机 BackgroundTasks | 本项目应采用既有 Worker 模型，以便同机多设备和隔离 |
| 前端与 API | React API 前端，适合扩展 | Jinja2 单页原型 | 复用本项目 Next.js，不迁移 Jinja2 页面 |
| HTML 报告与 AI 分析 | 已有统一报告和可选 AI | 具备 Android 专用报告 | 复用报告框架，增加 Android 证据渲染和 AI 输入适配 |

## 5. 各自优劣

### 本项目的优势

- 已有多测试类型的 FastAPI API、Next.js 前端、任务状态、产物访问及统一报告基础，产品化边界比单机原型更清晰。
- Windows 软件测试已经实现上传校验、Worker 领取、租约、心跳和产物回传，可直接作为 Android 远程执行的可靠调度范式。
- Web 和 Windows 安全检测能力更广，且具备静态分析与可选 AI 分析，不局限于功能测试。
- API/前端分离使 Android 能力可被网页、自动化脚本或未来 CI 调用。

### 本项目的不足

- 当前没有 Android 测试域模型、设备生命周期、APK 管理、XML 状态模型、Android 崩溃采集或重放机制，不能执行 Android 测试。
- 动态探索偏顺序控件遍历，尚没有可配置算法、状态图、覆盖策略或教学型插件机制。
- 误报规则、跨类型 finding 指纹、任务暂停/取消与错误重放尚未沉淀为平台公共能力。
- 当前任务表的 `url` 为中心，无法自然表达 Android 的设备、APK、算法和用例配置，直接硬塞字段会使领域模型混乱。

### `android-testing-platform` 的优势

- Android 测试闭环完整，且细节贴近真实设备：安装、重置、权限、稳定等待、目标包保护、logcat 崩溃、证据保存和重放均有实现。
- 状态哈希避免 UI 的坐标、时间、计数等易变信息导致状态爆炸；DFS/BFS 同时结合历史覆盖计数，优于简单按界面顺序点击。
- 性质插件的“前置条件/不完整/最终断言”语义清晰，适合作为教学和扩展机制。
- 错误报告和误报规则将“发现—人工确认—抑制—继续探索”串成闭环。

### `android-testing-platform` 的局限

- 任务依赖 FastAPI 进程内 `BackgroundTasks` 与内存控制对象；服务重启会丢失运行控制，无法横向扩展，也不适合长时间/多设备调度。
- SQLite 虽设置 WAL，但没有实际的设备锁/租约实现；同设备单任务是规格要求，代码层仍需强制保障。
- UI 动作实现较粗：滑动固定坐标、输入固定文本、权限按钮依赖中英文正则、崩溃只识别 `FATAL EXCEPTION`，设备/系统/应用差异下脆弱。
- 动态加载本地 Python 插件等同执行本机代码，仅适用于受信任的教学环境；不适用于多租户或不可信用户。
- 重放对 selector 的“优先定位”在当前 `DeviceAdapter.perform` 中没有完整落实，实际主要按记录坐标执行；性质违反的最终一致性也没有完整验证。
- 简单 HTML/Jinja2 前端与 form 路由易于教学，但不利于本项目已有 SPA 的统一体验、细粒度 API 和异步 Worker 观察。

## 6. 推荐的目标架构

不要将 `android-testing-platform/source_code` 原样嵌入本项目。建议以其领域能力为蓝本，以本项目的 API、前端、报告和 Worker 协议为骨架：

```text
Next.js 前端
  ├── Web 测试
  ├── Windows 软件测试
  └── Android 测试：设备、APK、算法、用例、动作权重、性质配置
                         │
FastAPI 平台 API
  ├── 通用：任务、产物、报告、Finding、误报规则、重放、取消
  ├── Web domain：现有 Playwright runner
  ├── Software domain：现有 Windows Worker 租约队列
  └── Android domain：APK/设备/测试配置/Android Worker 租约队列
                         │
Android Worker（Windows 或 Linux；每个 Worker 管理其可见 adb 设备）
  ├── ADB / aapt(aapt2/apkanalyzer)
  ├── uiautomator2
  ├── Android explorer：状态图、算法、性质、崩溃检测
  └── 上传事件、截图、XML、logcat、重放结果
                         │
Android 真机 / 模拟器
```

### 6.1 应复用的现有模块

- **任务调度协议**：沿用 `backend/app/software_tests.py` 的 claim、租约、heartbeat、事件、产物上传和 complete 设计，为 Android 建立同构接口。
- **前端外壳**：在 `frontend/app/page.tsx` 增加 Android 任务创建和详情视图，保持现有轮询/报告跳转体验。
- **报告和 AI**：扩展 `reports/generator.py` 与 `ai/analyzer.py`，把 Android 事件、截图、XML、logcat、状态图与 replay 结果纳入统一结果。
- **安全边界**：沿用文件大小、文件名规范化、路径边界校验、Worker Token；APK 不应在 API 服务上直接执行。

### 6.2 应新增而非复用的模块

建议新增以下边界清晰的目录/模块：

```text
backend/app/android_tests.py           # Android 任务 API、数据库、Worker 协议
tester/android/device.py               # adb/uiautomator2 适配层
tester/android/state.py                # XML 规范化、状态哈希
tester/android/actions.py              # Android 动作与定位/回退
tester/android/algorithms.py           # random/DFS/BFS 与插件契约
tester/android/properties.py           # 受控性质执行上下文
tester/android/explorer.py             # 测试用例主循环、状态图、错误发现
tester/android/replay.py               # Android 错误重放和一致性判断
android_worker/worker.py               # 领取 Android 任务的独立 Worker
```

数据库不应强行改写当前 Web `tasks` 表。可新增 `android_test_jobs`、`android_test_events`、`android_findings`、`android_replays`、`false_positive_rules` 等表；若后续确需统一视图，再抽象一个通用 `test_jobs`/`findings` 聚合层。

## 7. 最终实现必须包含的 Android 功能清单

以下清单以 `android-testing-platform` 的第一版能力为最低基线；标记“增强”的条目是在保留原能力基础上，因纳入本项目而应补足的工程化要求。

### P0：可用的 Android 测试闭环

- [ ] 创建 Android 任务：设备序列号、APK、用例数、单用例事件上限、随机种子、算法、动作权重、性质开关/概率、稳定等待参数。
- [ ] 发现并校验 adb 设备状态；同一设备有且仅有一个运行任务。
- [ ] 校验 APK，解析包名，安装/覆盖安装；每个用例执行停止、清数据、清 logcat、启动和权限处理。
- [ ] 使用 uiautomator2 获取 UI XML、截图、前台包名并执行 click、long click、input、swipe、back、restart。
- [ ] UI 稳定等待、最小动作间隔、离开目标包后的恢复。
- [ ] XML 规范化状态哈希及状态图；支持 random、DFS、BFS。
- [ ] 在每一步持久化动作、selector、bounds/坐标、前后状态哈希、截图、原始 XML、时间戳和系统恢复动作。
- [ ] 检测目标包 `FATAL EXCEPTION`，记录完整相关 logcat、异常特征和首个应用栈帧。
- [ ] 生成任务总报告和每个错误的独立报告，报告可查看截图、动作序列、状态统计和崩溃详情。

### P1：教学与质量闭环

- [ ] 算法插件：受控 `Explorer` 契约、插件发现、错误隔离和版本/来源记录。
- [ ] 性质插件：`require_*`、受控动作、`final_assert_*`、执行次数统计；明确“不适用/不完整/失败”的语义。
- [ ] 误报规则：标记、规则匹配、`suppressed` 状态、继续探索行为和审计记录。
- [ ] 重放：从完整事件序列重新准备应用，优先用 selector 定位，坐标降级，判断并显示“可复现/不可复现/环境失败”。
- [ ] 实时任务进度、最近事件、错误、算法决策日志；支持取消、暂停和恢复。
- [ ] Android finding 去重：崩溃以异常类型+首应用栈帧，性质以性质 ID+最终断言+状态哈希；跨任务保留发生次数。

### P2：纳入本项目后必须补强的工程能力

- [ ] Android Worker 租约、心跳、设备能力注册和断线恢复，避免依赖 API 进程内后台任务。
- [ ] Worker 与设备锁：任务领取时原子绑定 `worker_id + device_id`，超时后安全释放并清理应用状态。
- [ ] API 鉴权和产物权限校验；APK 上传大小/哈希/路径控制，禁止任意服务器路径作为不可信输入。
- [ ] Android 任务失败分类：设备离线、adb 失败、安装失败、包名解析失败、UI 自动化失败、App 崩溃、超时、取消。
- [ ] 报告将 XML、logcat 和截图按产物权限暴露；对日志和 AI 输入进行脱敏。
- [ ] 明确插件信任模型：教学单机可本地加载；多用户场景需禁用、签名审核或在隔离环境执行。
- [ ] 增强崩溃和稳定性检测：ANR、native tombstone（可选）、权限/系统弹窗多语言处理、可配置滑动方向和输入数据集。

## 8. 建议实施顺序

1. **先建 Android 任务域和 Worker 协议**：数据库、APK 存储、设备注册/锁、claim/heartbeat/事件/产物 API；这是避免后续单机实现返工的关键。
2. **实现最小 Android Worker**：adb 安装与重置、uiautomator2 截图/XML、随机 click/input/back、状态持久化、崩溃采集和报告。
3. **接入前端与统一结果**：新增 Android 任务表单、详情实时视图、报告链接和产物预览。
4. **加入状态图和 BFS/DFS**：保持 `random` 为回归基线，增加算法配置、诊断和覆盖统计。
5. **加入性质插件、误报与重放**：先在受信任本地插件条件下完成教学闭环，再评估隔离执行。
6. **完成可靠性与安全加固**：设备锁、取消恢复、Worker 断线、APK/产物访问控制、自动化测试和真实设备回归。

## 9. 验收标准

最终实现完成时，应能在本项目的前端中选择一台 adb 可见的真机或模拟器，提交 APK 和测试配置；Android Worker 成功领取任务并安装/重置 App；平台在多用例中执行 random/DFS/BFS 探索并保存 XML、截图和完整事件；检测到目标 App 崩溃或性质违反时生成可访问报告；用户可以将错误标为误报或发起重放；同一设备不会被两个任务同时操作；Web 和 Windows EXE 的既有能力不受影响。

## 10. 主要依据

- Android 功能规格、边界与验收语义：`android-testing-platform/source_code/SPEC.md`。
- Android Web 路由与任务控制：`android-testing-platform/source_code/platform_code/main.py`、`control.py`、`database.py`。
- Android 设备、状态、动作、算法和性质实现：`android-testing-platform/source_code/platform_code/device.py`、`state.py`、`actions.py`、`algorithms.py`、`properties.py`。
- 本项目 API、软件 Worker 及报告实现：`backend/app/main.py`、`backend/app/software_tests.py`、`windows_worker/worker.py`、`tester/runner.py`、`reports/generator.py`。
