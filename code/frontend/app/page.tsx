"use client";

import AndroidMonitor from "./AndroidMonitor";
import { FormEvent, useCallback, useEffect, useState, useRef } from "react";

type TaskStatus = "pending" | "running" | "completed" | "failed";

type SoftwareTest = {
  task_id: number; filename: string; sha256: string; file_size: number;
  max_actions: number; timeout_seconds: number;
  status: "queued" | "claimed" | "running" | "completed" | "failed";
  worker_id: string | null; error_message: string | null;
  analysis_status: "pending" | "running" | "completed" | "failed";
  analysis_error: string | null;
  analysis: { static_analysis?: Record<string, unknown>; dependency_scan?: Record<string, unknown>; findings?: Record<string, unknown>[] } | null;
  ai_analysis: { status?: string; model?: string; summary?: string; bugs?: Record<string, unknown>[] } | null;
  result: { actions_executed?: number; states_discovered?: number; stop_reason?: string; duration_seconds?: number } | null;
  events?: { id: number; event_type: string; message: string | null; payload: Record<string, unknown>; created_at: string }[];
  state_transitions?: { id: number; source_state_hash: string; target_state_hash: string; action: Record<string, unknown>; observed_count: number }[];
};

type AndroidTest = {
  task_id: number; filename: string; sha256: string; file_size: number;
  device_id: string | null; test_cases: number; events_per_case: number;
  algorithm: string;
  enable_properties: boolean; property_probability: number;
  replay_of_task_id: number | null;
  report_url: string | null;
  seed: number | null; action_weights: Record<string, number>;
  swipe_directions: string[];
  state_transitions?: { id: number; source_state_hash: string; target_state_hash: string; action: Record<string, unknown>; observed_count: number }[];
  status: "queued" | "claimed" | "running" | "paused" | "completed" | "failed" | "cancelled";
  worker_id: string | null; error_message: string | null; created_at: string;
  result: { package_name?: string; actions_executed?: number; states_discovered?: number; errors?: Record<string, unknown>[] } | null;
  ai_analysis: { status?: string; model?: string; summary?: string; bugs?: Record<string, unknown>[] } | null;
  events?: { id: number; event_type: "log" | "state" | "action" | "error"; message: string | null; payload: Record<string, unknown>; created_at: string }[];
};

type Task = {
  id: number;
  url: string;
  status: TaskStatus;
  error_message: string | null;
  report_path: string | null;
  artifacts_path: string | null;
  errors_path: string | null;
  error_count: number;
  created_at: string;
  updated_at: string;
  test_type: "web" | "software" | "android";
};

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

function resolveArtifactUrl(value: string) {
  return /^https?:\/\//i.test(value) ? value : `${API_URL}${value.startsWith("/") ? "" : "/"}${value}`;
}

type TestResults = {
  task: Task;
  steps: { index: number; action: string; target: string; url: string; screenshot: string }[];
  errors: { index: number; type: string; message: string; url?: string }[];
  analysis: {
    status: string; model: string; summary: string; analyzed_error_count: number;
    bugs: { error_index: number; error_indices: number[]; title: string; severity: string; confidence: string; cause: string; evidence: string; reproduction_steps: string[]; recommendation: string }[];
  } | null;
  software?: {
    static_analysis?: Record<string, unknown>;
    dependency_scan?: Record<string, unknown>;
    dynamic_analysis?: Record<string, unknown>;
    crash_detection?: Record<string, unknown>;
    findings?: { id: string; category: string; severity: string; title: string; description: string; status: string }[];
  } | null;
};

const statusLabels: Record<TaskStatus, string> = {
  pending: "等待执行",
  running: "测试中",
  completed: "已完成",
  failed: "失败"
};

function formatDate(value: string) {
  return new Intl.DateTimeFormat("zh-CN", {
    dateStyle: "short",
    timeStyle: "short"
  }).format(new Date(value));
}

export default function HomePage() {
  const [url, setUrl] = useState("");
  const [testType, setTestType] = useState<"web" | "software" | "android">("web");
  const [softwareFile, setSoftwareFile] = useState<File | null>(null);
  const [androidFile, setAndroidFile] = useState<File | null>(null);
  const [deviceId, setDeviceId] = useState("");
  const [testCases, setTestCases] = useState(3);
  const [eventsPerCase, setEventsPerCase] = useState(50);
  const [androidAlgorithm, setAndroidAlgorithm] = useState("random");
  const [androidAlgorithms, setAndroidAlgorithms] = useState<string[]>(["random", "dfs", "bfs"]);
  const [enableAndroidProperties, setEnableAndroidProperties] = useState(false);
  const [propertyProbability, setPropertyProbability] = useState(0.2);
  const [androidSeed, setAndroidSeed] = useState("");
  const [androidActionWeights, setAndroidActionWeights] = useState({ click: 0.7, long_click: 0, input: 0.15, back: 0.05, swipe: 0.1 });
  const [swipeDirections, setSwipeDirections] = useState<string[]>(["up"]);
  const [maxActions, setMaxActions] = useState(50);
  const [timeoutSeconds, setTimeoutSeconds] = useState(300);
  const [softwareTest, setSoftwareTest] = useState<SoftwareTest | null>(null);
  const [softwareTasks, setSoftwareTasks] = useState<SoftwareTest[]>([]);
  const monitor = useRef<HTMLElement>(null);
  const [androidTest, setAndroidTest] = useState<AndroidTest | null>(null);
  const [androidTasks, setAndroidTasks] = useState<AndroidTest[]>([]);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [runningTaskId, setRunningTaskId] = useState<number | null>(null);
  const [isRefreshing, setIsRefreshing] = useState(false);
  const [message, setMessage] = useState("");
  const [results, setResults] = useState<TestResults | null>(null);
  const [activeTaskId, setActiveTaskId] = useState<number | null>(null);
  const [aiStatus, setAiStatus] = useState<{ configured: boolean; model: string } | null>(null);

  const showResults = useCallback(async (taskId: number) => {
    try {
      const response = await fetch(`${API_URL}/api/tasks/${taskId}/results`, { cache: "no-store" });
      if (!response.ok) throw new Error("无法加载测试结果");
      setResults(await response.json());
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "无法加载测试结果");
    }
  }, []);

  const loadTasks = useCallback(async () => {
    setIsRefreshing(true);
    try {
      const [webResponse, softwareResponse, androidResponse] = await Promise.all([
        fetch(`${API_URL}/api/tasks`, { cache: "no-store" }),
        fetch(`${API_URL}/api/software-tests`, { cache: "no-store" }),
        fetch(`${API_URL}/api/android-tests`, { cache: "no-store" })
      ]);
      if (androidResponse.ok) setAndroidTasks(await androidResponse.json());
      if (webResponse.ok) setTasks(await webResponse.json());
      if (softwareResponse.ok) setSoftwareTasks(await softwareResponse.json());
      if (!androidResponse.ok) throw new Error("Android HTTP " + androidResponse.status);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "无法连接后端服务");
    } finally {
      setIsLoading(false);
      setIsRefreshing(false);
    }
  }, []);

  useEffect(() => {
    void loadTasks();
    void fetch(`${API_URL}/api/ai/status`)
      .then((response) => response.ok ? response.json() : null)
      .then(setAiStatus)
      .catch(() => setAiStatus(null));
  }, [loadTasks]);

  useEffect(() => {
    void fetch(`${API_URL}/api/android-tests/algorithms`, { cache: "no-store" })
      .then((response) => response.ok ? response.json() : [])
      .then((algorithms: unknown) => {
        if (Array.isArray(algorithms) && algorithms.every((algorithm) => typeof algorithm === "string")) {
          setAndroidAlgorithms(algorithms);
        }
      })
      .catch(() => undefined);
  }, []);

  useEffect(() => {
    const task = tasks.find((item) => item.id === activeTaskId);
    if (task && (task.status === "completed" || task.status === "failed")) {
      setActiveTaskId(null);
      setMessage(`任务 #${task.id} ${statusLabels[task.status]}，结果已展示在下方。`);
      void showResults(task.id);
    }
  }, [tasks, activeTaskId, showResults]);

  useEffect(() => {
    const intervalId = window.setInterval(() => {
      void loadTasks();
    }, 2500);

    return () => window.clearInterval(intervalId);
  }, [loadTasks]);

  useEffect(() => {
    if (!softwareTest || (softwareTest.status === "completed" && ["completed", "failed"].includes(softwareTest.analysis_status))) return;
    const intervalId = window.setInterval(async () => {
      try {
        const response = await fetch(`${API_URL}/api/software-tests/${softwareTest.task_id}`, { cache: "no-store" });
        if (!response.ok) throw new Error("无法加载软件测试结果");
        setSoftwareTest(await response.json());
      } catch (error) {
        setMessage(error instanceof Error ? error.message : "无法加载软件测试结果");
      }
    }, 2500);
    return () => window.clearInterval(intervalId);
  }, [softwareTest?.task_id, softwareTest?.status, softwareTest?.analysis_status]);

  useEffect(() => {
    const latest = androidTasks[0];
    if (!latest || androidTest) return;
    const controller = new AbortController();
    fetch(`${API_URL}/api/android-tests/${latest.task_id}`, { cache: "no-store", signal: controller.signal })
      .then(response => {
        if (!response.ok) throw new Error("Android HTTP " + response.status);
        return response.json();
      })
      .then(task => {
        if (!controller.signal.aborted) setAndroidTest(current => current ?? task);
      })
      .catch(error => { if (!controller.signal.aborted) setMessage(String(error)); });
    return () => controller.abort();
  }, [androidTasks[0]?.task_id]);

  useEffect(() => {
    if (!androidTest || ["completed", "failed", "cancelled"].includes(androidTest.status)) return;
    const id = androidTest.task_id;
    let stopped = false;
    let timer: number;
    async function refresh() {
      try {
        const response = await fetch(`${API_URL}/api/android-tests/${id}`, { cache: "no-store" });
        if (!response.ok) throw new Error("Android task request failed");
        const updated: AndroidTest = await response.json();
        if (!stopped) setAndroidTest(current => current?.task_id === id ? updated : current);
      } catch (error) {
        if (!stopped) setMessage(String(error));
      } finally {
        if (!stopped) timer = window.setTimeout(refresh, 1000);
      }
    }
    void refresh();
    return () => {
      stopped = true;
      window.clearTimeout(timer);
    };
  }, [androidTest?.task_id, androidTest?.status]);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setMessage("");
    setIsSubmitting(true);

    try {
      const request = testType === "software"
        ? (() => { const body = new FormData(); if (softwareFile) body.append("exe", softwareFile); body.append("max_actions", String(maxActions)); body.append("timeout_seconds", String(timeoutSeconds)); return fetch(`${API_URL}/api/software-tests`, { method: "POST", body }); })()
        : testType === "android"
          ? (() => { const body = new FormData(); if (androidFile) body.append("apk", androidFile); body.append("device_id", deviceId); body.append("test_cases", String(testCases)); body.append("events_per_case", String(eventsPerCase)); body.append("algorithm", androidAlgorithm); body.append("enable_properties", String(enableAndroidProperties)); body.append("property_probability", String(propertyProbability)); if (androidSeed.trim()) body.append("seed", androidSeed.trim()); body.append("action_weights", JSON.stringify(androidActionWeights)); body.append("swipe_directions", JSON.stringify(swipeDirections)); return fetch(`${API_URL}/api/android-tests`, { method: "POST", body }); })()
          : fetch(`${API_URL}/api/tasks`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ url }) });
      const response = await request;
      const result = await response.json();
      if (!response.ok) {
        const detail = Array.isArray(result.detail)
          ? "请输入有效的 http 或 https URL"
          : result.detail;
        throw new Error(detail || "创建任务失败");
      }
      setUrl("");
      setSoftwareFile(null);
      setAndroidFile(null);
      if (testType === "software") {
        setSoftwareTest(result);
        setSoftwareTasks((current) => [result, ...current]);
        setMessage(`软件测试任务 #${result.task_id} 已创建，静态分析已启动，正在等待 Windows Worker。`);
      } else if (testType === "android") {
        setAndroidTest(result);
        requestAnimationFrame(() => monitor.current?.scrollIntoView());
        setAndroidTasks((current) => [result, ...current]);
        setMessage(`Android APK task #${result.task_id} is queued for device ${result.device_id}.`);
      } else {
        setTasks((current) => [result, ...current]);
        setMessage(`任务 #${result.id} 已创建。`);
        await startTask(result.id);
      }
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "创建任务失败");
    } finally {
      setIsSubmitting(false);
    }
  }

  async function startTask(taskId: number) {
    setRunningTaskId(taskId);
    try {
      const response = await fetch(`${API_URL}/api/tasks/${taskId}/run`, {
        method: "POST"
      });
      const result = await response.json();
      if (!response.ok) {
        throw new Error(result.detail || "无法启动测试");
      }
      const task = result as Task;
      setResults(null);
      setActiveTaskId(task.id);
      setTasks((current) =>
        current.map((item) => (item.id === task.id ? task : item))
      );
      setMessage(`任务 #${taskId} 已开始执行。`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "无法启动测试");
    } finally {
      setRunningTaskId(null);
    }
  }

  async function replayAndroidTask(taskId: number) {
    setMessage("");
    try {
      const response = await fetch(`${API_URL}/api/android-tests/${taskId}/replay`, { method: "POST" });
      const replay = await response.json();
      if (!response.ok) throw new Error(replay.detail || "Unable to create Android replay task");
      setAndroidTest(replay);
      setAndroidTasks((current) => [replay, ...current]);
      setMessage(`Android replay task #${replay.task_id} is queued.`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Unable to create Android replay task");
    }
  }

  async function markAndroidFalsePositive(taskId: number, fingerprint: string, errorType: string) {
    try {
      const response = await fetch(`${API_URL}/api/android-tests/${taskId}/false-positives`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ fingerprint, error_type: errorType })
      });
      const updated = await response.json();
      if (!response.ok) throw new Error(updated.detail || "Unable to mark false positive");
      setAndroidTest(updated);
      setAndroidTasks((current) => current.map((task) => task.task_id === taskId ? updated : task));
      setMessage("Finding marked as a false positive for this APK SHA-256; report refreshed.");
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Unable to mark false positive");
    }
  }

  async function cancelAndroidTask(taskId: number) {
    try {
      const response = await fetch(`${API_URL}/api/android-tests/${taskId}/cancel`, { method: "POST" });
      const updated = await response.json();
      if (!response.ok) throw new Error(updated.detail || "Unable to cancel Android test");
      setAndroidTest(updated);
      setAndroidTasks((current) => current.map((task) => task.task_id === taskId ? updated : task));
      setMessage(updated.status === "cancelled" ? "Android test cancelled." : "Cancellation requested; waiting for the Worker.");
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Unable to cancel Android test");
    }
  }

  async function setAndroidTaskPaused(taskId: number, paused: boolean) {
    try {
      const response = await fetch(`${API_URL}/api/android-tests/${taskId}/${paused ? "pause" : "resume"}`, { method: "POST" });
      const updated = await response.json();
      if (!response.ok) throw new Error(updated.detail || "Unable to update Android test control state");
      setAndroidTest(updated);
      setAndroidTasks((current) => current.map((task) => task.task_id === taskId ? updated : task));
      setMessage(paused ? "Pause requested; the Worker will stop at the next action boundary." : "Android test resumed.");
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "Unable to update Android test control state");
    }
  }

  async function deleteStoredTask(kind: "web" | "software" | "android", taskId: number) {
    if (!window.confirm(`确定删除任务 #${taskId} 及其报告、截图和产物吗？此操作无法恢复。`)) return;
    try {
      const endpoint = kind === "web" ? `/api/tasks/${taskId}` : kind === "software" ? `/api/software-tests/${taskId}` : `/api/android-tests/${taskId}`;
      const response = await fetch(`${API_URL}${endpoint}`, { method: "DELETE" });
      if (!response.ok) {
        const payload = await response.json().catch(() => ({}));
        throw new Error(payload.detail || "无法删除任务");
      }
      if (kind === "web") {
        setTasks((current) => current.filter((task) => task.id !== taskId));
        if (results?.task.id === taskId) setResults(null);
      } else if (kind === "software") {
        setSoftwareTasks((current) => current.filter((task) => task.task_id !== taskId));
        if (softwareTest?.task_id === taskId) setSoftwareTest(null);
      } else {
        setAndroidTasks((current) => current.filter((task) => task.task_id !== taskId));
        if (androidTest?.task_id === taskId) setAndroidTest(null);
      }
      setMessage(`任务 #${taskId} 已删除。`);
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "无法删除任务");
    }
  }

  return (
    <main className="min-h-screen bg-mist text-ink">
      <div className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-6 py-8 lg:px-10">
        <header className="flex items-center justify-between border-b border-slate-200 pb-6">
          <div>
            <p className="text-sm font-semibold uppercase tracking-[0.18em] text-signal">
              Software Safety Lab
            </p>
            <h1 className="mt-2 text-2xl font-semibold tracking-tight">
              软件安全自动化测试
            </h1>
          </div>
          <span className="rounded-full border border-slate-300 bg-white px-3 py-1 text-xs text-slate-600">
            本地运行 · MVP
          </span>
        </header>
        {androidTest && <section ref={monitor} className="mt-6 min-w-0 rounded-xl border border-slate-200 bg-white p-5">
          <div className="flex justify-between gap-4"><div><h2 className="text-xl font-semibold">Android APK UI 测试 #{androidTest.task_id}</h2><p className="mt-2 break-all text-sm text-slate-600">{androidTest.filename}</p></div><button type="button" onClick={() => setAndroidTest(null)} className="text-sm text-slate-500">关闭</button></div>
          <div className="mt-4 grid gap-3 text-sm sm:grid-cols-4"><div className="border p-3"><span className="text-slate-500">状态</span><p className="mt-1 font-medium">{androidTest.status}</p></div><div className="border p-3"><span className="text-slate-500">设备</span><p className="mt-1">{androidTest.device_id ?? "Any device"}</p></div><div className="border p-3"><span className="text-slate-500">探索算法</span><p className="mt-1">{androidTest.algorithm}</p></div><div className="border p-3"><span className="text-slate-500">Android Worker</span><p className="mt-1">{androidTest.worker_id ?? "等待领取"}</p></div></div>
          <AndroidMonitor key={androidTest.task_id} events={androidTest.events ?? []}
            total={androidTest.test_cases * androidTest.events_per_case}
            live={["queued", "claimed", "running", "paused"].includes(androidTest.status)}
            resolveUrl={resolveArtifactUrl}
            onSuppress={(fingerprint, kind) => void markAndroidFalsePositive(androidTest.task_id, fingerprint, kind)} />
          <p className="mt-3 text-xs text-slate-500">种子：{androidTest.seed ?? "未指定"} · 动作权重：{Object.entries(androidTest.action_weights).map(([action, weight]) => `${action}=${weight}`).join(", ")} · 滑动：{androidTest.swipe_directions.join(", ")}</p>
          {androidTest.error_message && <p className="mt-3 text-sm text-red-600">执行失败：{androidTest.error_message}</p>}
          <div className="mt-4 flex gap-4">{["claimed", "running"].includes(androidTest.status) && <button type="button" onClick={() => void setAndroidTaskPaused(androidTest.task_id, true)} className="text-sm font-medium text-amber-700 hover:text-amber-900">暂停测试</button>}{androidTest.status === "paused" && <button type="button" onClick={() => void setAndroidTaskPaused(androidTest.task_id, false)} className="text-sm font-medium text-signal hover:text-teal-800">恢复测试</button>}{["queued", "claimed", "running", "paused"].includes(androidTest.status) && <button type="button" onClick={() => void cancelAndroidTask(androidTest.task_id)} className="text-sm font-medium text-red-700 hover:text-red-900">取消测试</button>}</div>
          {androidTest.result && <div className="mt-6 border border-teal-100 bg-teal-50 p-4 text-sm"><h3 className="font-semibold">探索摘要</h3><p className="mt-2">包名 {androidTest.result.package_name ?? "-"} · 动作 {androidTest.result.actions_executed ?? 0} · 状态 {androidTest.result.states_discovered ?? 0} · 异常 {(androidTest.result.errors ?? []).length}</p></div>}
          {androidTest.ai_analysis && <div className="mt-6 border border-teal-100 bg-teal-50 p-4"><h3 className="font-semibold">DeepSeek Android 报告 · {androidTest.ai_analysis.model ?? "规则分析"}</h3><p className="mt-2 text-sm whitespace-pre-wrap">{androidTest.ai_analysis.summary ?? "暂无分析摘要"}</p><p className="mt-2 text-xs text-slate-500">状态：{androidTest.ai_analysis.status ?? "unknown"}；AI 结论需要人工核实。</p></div>}
          {androidTest.state_transitions && <details className="mt-4 border border-slate-200 p-3 text-sm"><summary className="cursor-pointer font-medium">状态覆盖：{new Set(androidTest.state_transitions.flatMap((transition) => [transition.source_state_hash, transition.target_state_hash])).size} 个状态，{androidTest.state_transitions.length} 条唯一转换</summary><ol className="mt-3 divide-y divide-slate-100">{androidTest.state_transitions.map((transition) => <li key={transition.id} className="py-2 text-xs"><code>{transition.source_state_hash}</code> → <code>{transition.target_state_hash}</code> · {String(transition.action.kind ?? "-")} · {transition.observed_count} 次</li>)}</ol></details>}
          {androidTest.replay_of_task_id && <p className="mt-3 text-sm text-slate-600">重放来源：任务 #{androidTest.replay_of_task_id}</p>}
          {androidTest.report_url && <a href={`${API_URL}${androidTest.report_url}`} target="_blank" rel="noreferrer" className="mt-4 inline-block text-sm font-medium text-signal hover:text-teal-800">打开 HTML 测试报告</a>}
          {!androidTest.replay_of_task_id && (androidTest.events ?? []).some((event) => event.event_type === "action") && <button type="button" onClick={() => void replayAndroidTask(androidTest.task_id)} className="mt-4 text-sm font-medium text-signal hover:text-teal-800">按记录动作创建重放任务</button>}
        </section>}


        <section className="grid flex-1 items-start gap-12 py-16 lg:grid-cols-[1.1fr_0.9fr]">
          <div>
            <p className="mb-4 text-sm font-medium text-slate-500">创建安全测试任务</p>
            <h2 className="max-w-xl text-4xl font-semibold leading-tight tracking-tight">
              让目标自己跑一遍，
              <br />
              自动记录测试结果。
            </h2>
            <p className="mt-6 max-w-lg text-base leading-7 text-slate-600">
              输入网站地址、上传 Windows 程序或 Android APK，平台会自动探索交互、捕获异常，并生成可复现的测试证据。
            </p>
            <p className="mt-3 text-sm text-slate-500">
              Web 测试最多探索 5 个同源页面；未配置或调用失败时使用规则分析。请仅测试已获授权的目标，自动填写和点击可能改变数据。
            </p>
            {aiStatus && <p className="mt-3 text-sm text-slate-600">{aiStatus.configured ? `DeepSeek 报告分析：${aiStatus.model} · 脱敏后的错误和步骤会发送到模型服务` : "DeepSeek 未配置：请在后端设置 AI_API_KEY；测试仍会运行，并使用规则生成报告。"}</p>}

            <form className="mt-10 max-w-xl" onSubmit={handleSubmit}>
              <div className="mb-5 flex flex-wrap gap-2"><button type="button" onClick={() => setTestType("web")} className={`border px-3 py-2 text-sm ${testType === "web" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Web 网站测试</button><button type="button" onClick={() => setTestType("software")} className={`border px-3 py-2 text-sm ${testType === "software" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Windows EXE 综合测试</button><button type="button" onClick={() => setTestType("android")} className={`border px-3 py-2 text-sm ${testType === "android" ? "border-signal bg-teal-50" : "border-slate-300"}`}>Android APK UI 测试</button></div>
              <label
                className="mb-2 block text-sm font-medium text-slate-700"
                htmlFor="target-url"
              >
                {testType === "web" ? "网站 URL" : testType === "software" ? "上传 EXE（自动完成静态分析与 GUI 探索）" : "上传 APK（在指定 Android 设备上进行 UI 探索）"}
              </label>
              <div className="flex flex-col gap-3 sm:flex-row">
                {testType === "web" ? <input
                  id="target-url"
                  name="url"
                  type="url"
                  required
                  value={url}
                  onChange={(event) => setUrl(event.target.value)}
                  placeholder="https://the-internet.herokuapp.com/"
                  className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm outline-none transition focus:border-signal focus:ring-2 focus:ring-teal-100"
                /> : testType === "software" ? <input type="file" accept=".exe" required={!softwareFile} onChange={(event) => setSoftwareFile(event.target.files?.[0] ?? null)} className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm" /> : <input type="file" accept=".apk,application/vnd.android.package-archive" required={!androidFile} onChange={(event) => setAndroidFile(event.target.files?.[0] ?? null)} className="min-w-0 flex-1 border border-slate-300 bg-white px-4 py-3 text-sm" />}
                <button
                  type="submit"
                  disabled={isSubmitting}
                  className="bg-signal px-5 py-3 text-sm font-semibold text-white transition hover:bg-teal-800 disabled:cursor-wait disabled:opacity-60"
                >
                  {isSubmitting ? "启动中..." : "开始自动测试"}
                </button>
              </div>
              {testType === "software" && <div className="mt-3 grid grid-cols-2 gap-3"><label className="text-sm text-slate-600">最大 GUI 操作数<input type="number" min={1} max={1000} value={maxActions} onChange={(event) => setMaxActions(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label><label className="text-sm text-slate-600">GUI 超时秒数<input type="number" min={10} max={7200} value={timeoutSeconds} onChange={(event) => setTimeoutSeconds(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label></div>}
              {testType === "android" && <div className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-4"><label className="text-sm text-slate-600">设备 ID<input required value={deviceId} onChange={(event) => setDeviceId(event.target.value)} placeholder="emulator-5554" className="mt-1 w-full border border-slate-300 px-3 py-2" /></label><label className="text-sm text-slate-600">测试用例<input type="number" min={1} max={100} value={testCases} onChange={(event) => setTestCases(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label><label className="text-sm text-slate-600">每用例事件数<input type="number" min={1} max={2000} value={eventsPerCase} onChange={(event) => setEventsPerCase(Number(event.target.value))} className="mt-1 w-full border border-slate-300 px-3 py-2" /></label><label className="text-sm text-slate-600">探索算法<select value={androidAlgorithm} onChange={(event) => setAndroidAlgorithm(event.target.value)} className="mt-1 w-full border border-slate-300 bg-white px-3 py-2">{androidAlgorithms.map((algorithm) => <option key={algorithm} value={algorithm}>{algorithm}</option>)}</select></label></div>}
              {testType === "android" && <div className="mt-3 flex flex-wrap items-end gap-4 text-sm text-slate-600"><label className="flex items-center gap-2"><input type="checkbox" checked={enableAndroidProperties} onChange={(event) => setEnableAndroidProperties(event.target.checked)} />启用只读 UI 性质检查</label><label>检查概率<input type="number" min={0} max={1} step={0.05} disabled={!enableAndroidProperties} value={propertyProbability} onChange={(event) => setPropertyProbability(Number(event.target.value))} className="ml-2 w-20 border border-slate-300 px-2 py-1 disabled:bg-slate-100" /></label></div>}
              {testType === "android" && <div className="mt-3 grid gap-3 sm:grid-cols-2 lg:grid-cols-5 text-sm text-slate-600"><label>随机种子（可选）<input type="number" value={androidSeed} onChange={(event) => setAndroidSeed(event.target.value)} placeholder="例如 42" className="mt-1 w-full border border-slate-300 px-2 py-1" /></label>{Object.entries(androidActionWeights).map(([action, weight]) => <label key={action}>{action} 权重<input type="number" min={0} step={0.05} disabled={androidAlgorithm !== "random"} value={weight} onChange={(event) => setAndroidActionWeights((current) => ({ ...current, [action]: Number(event.target.value) }))} className="mt-1 w-full border border-slate-300 px-2 py-1 disabled:bg-slate-100" /></label>)}</div>}
              {testType === "android" && <fieldset className="mt-3 flex flex-wrap gap-3 text-sm text-slate-600"><legend className="mb-1">滑动方向</legend>{["up", "down", "left", "right"].map((direction) => <label key={direction} className="flex items-center gap-1"><input type="checkbox" checked={swipeDirections.includes(direction)} onChange={(event) => setSwipeDirections((current) => event.target.checked ? [...current, direction] : current.filter((item) => item !== direction))} />{direction}</label>)}</fieldset>}
              {message && (
                <p className="mt-3 text-sm text-slate-600" role="status">
                  {message}
                </p>
              )}
            </form>
          </div>

          <div className="border border-slate-200 bg-white p-6 shadow-sm">
            <div className="flex items-center justify-between border-b border-slate-100 pb-4">
              <span className="text-sm font-semibold">最近测试任务</span>
              <button
                type="button"
                onClick={() => void loadTasks()}
                disabled={isRefreshing}
                className="text-xs text-signal hover:text-teal-800 disabled:cursor-wait disabled:opacity-50"
              >
                {isRefreshing ? "刷新中..." : "刷新"}
              </button>
            </div>
            {isLoading ? (
              <p className="py-8 text-sm text-slate-400">正在加载...</p>
            ) : tasks.length === 0 && softwareTasks.length === 0 && androidTasks.length === 0 ? (
              <p className="py-8 text-sm text-slate-400">还没有测试任务。</p>
            ) : (
              <ol className="divide-y divide-slate-100">
                {androidTasks.map((task) => (
                  <li key={`android-${task.task_id}`} className="py-5">
                    <div className="flex items-start gap-3"><span className="text-xs font-semibold text-signal">A#{task.task_id}</span><div className="min-w-0 flex-1"><p className="truncate text-sm text-slate-700">{task.filename}</p><p className="mt-1 text-xs text-slate-400">{task.device_id ?? "Any device"} · {task.algorithm} · {task.enable_properties ? "性质检查" : "无性质检查"} · {task.status}</p></div><div className="flex shrink-0 gap-3"><button type="button" onClick={async () => { const response = await fetch(`${API_URL}/api/android-tests/${task.task_id}`, { cache: "no-store" }); if (response.ok) {
                      setAndroidTest(await response.json());
                      requestAnimationFrame(() => monitor.current?.scrollIntoView({ block: "start" }));
                    } else setMessage("Android HTTP " + response.status); }} className="text-xs font-medium text-signal">查看结果</button><button type="button" onClick={() => void deleteStoredTask("android", task.task_id)} className="text-xs font-medium text-red-700">删除</button></div></div>
                    {task.error_message && <p className="mt-2 text-xs text-red-600">{task.error_message}</p>}
                  </li>
                ))}
                {softwareTasks.map((task) => (
                  <li key={`software-${task.task_id}`} className="py-5">
                    <div className="flex items-start gap-3"><span className="text-xs font-semibold text-signal">S#{task.task_id}</span><div className="min-w-0 flex-1"><p className="truncate text-sm text-slate-700">{task.filename}</p><p className="mt-1 text-xs text-slate-400">静态分析 {task.analysis_status} · GUI {task.status}</p></div><div className="flex shrink-0 gap-3"><button type="button" onClick={async () => { const response = await fetch(`${API_URL}/api/software-tests/${task.task_id}`, { cache: "no-store" }); if (response.ok) setSoftwareTest(await response.json()); }} className="text-xs font-medium text-signal">查看结果</button><button type="button" onClick={() => void deleteStoredTask("software", task.task_id)} className="text-xs font-medium text-red-700">删除</button></div></div>
                    {task.error_message && <p className="mt-2 text-xs text-red-600">{task.error_message}</p>}
                  </li>
                ))}
                {tasks.map((task) => (
                  <li key={task.id} className="py-5">
                    <div className="flex items-start gap-3">
                      <span className="text-xs font-semibold text-signal">
                        #{task.id}
                      </span>
                      <div className="min-w-0 flex-1">
                        <p className="truncate text-sm text-slate-700">
                          {task.url}
                        </p>
                        <p className="mt-1 text-xs text-slate-400">
                          {formatDate(task.created_at)}
                        </p>
                      </div>
                      <div className="flex shrink-0 items-center gap-3">
                        <span className="text-xs text-slate-500">{statusLabels[task.status]}</span>
                        {(task.status === "completed" || task.status === "failed") && (
                          <button type="button" onClick={() => void showResults(task.id)} className="text-xs font-medium text-signal hover:text-teal-800">
                            查看结果
                          </button>
                        )}
                        <button type="button" onClick={() => void deleteStoredTask("web", task.id)} className="text-xs font-medium text-red-700">删除</button>
                      </div>
                    </div>
                    {task.status === "completed" && (
                      <p className="mt-2 text-xs text-slate-500">
                        发现 {task.error_count} 个错误
                      </p>
                    )}
                    {task.report_path && (
                      <a
                        href={`${API_URL}/api/tasks/${task.id}/report`}
                        target="_blank"
                        rel="noreferrer"
                        className="mt-3 inline-block text-xs font-medium text-signal hover:text-teal-800"
                      >
                        查看测试报告
                      </a>
                    )}
                    {(task.status === "pending" || task.status === "failed") && (
                      <button
                        type="button"
                        disabled={runningTaskId === task.id}
                        onClick={() => void startTask(task.id)}
                        className="mt-3 text-xs font-medium text-signal hover:text-teal-800 disabled:opacity-50"
                      >
                        {runningTaskId === task.id
                          ? "启动中..."
                          : task.status === "failed"
                            ? "重试测试"
                            : "开始测试"}
                      </button>
                    )}
                    {task.status === "failed" && task.error_message && (
                      <p className="mt-2 text-xs text-red-600">
                        {task.error_message}
                      </p>
                    )}
                  </li>
                ))}
              </ol>
            )}
          </div>
        </section>
        {softwareTest && <section className="mb-12 border border-slate-200 bg-white p-6">
          <div className="flex justify-between gap-4"><div><h2 className="text-xl font-semibold">EXE 综合测试 #{softwareTest.task_id}</h2><p className="mt-2 break-all text-sm text-slate-600">{softwareTest.filename}</p></div><button type="button" onClick={() => setSoftwareTest(null)} className="text-sm text-slate-500">关闭</button></div>
          <div className="mt-4 grid gap-3 text-sm sm:grid-cols-3"><div className="border p-3"><span className="text-slate-500">静态分析</span><p className="mt-1 font-medium">{softwareTest.analysis_status}</p></div><div className="border p-3"><span className="text-slate-500">GUI 探索</span><p className="mt-1 font-medium">{softwareTest.status}</p></div><div className="border p-3"><span className="text-slate-500">Windows Worker</span><p className="mt-1">{softwareTest.worker_id ?? "等待领取"}</p></div></div>
          <p className="mt-3 text-xs text-slate-500">软件测试在 GUI Worker 完成且静态分析完成（或明确失败）后结束；页面每 2.5 秒自动刷新状态和事件。</p>
          {softwareTest.analysis_error && <p className="mt-3 text-sm text-red-600">静态分析失败：{softwareTest.analysis_error}</p>}
          {softwareTest.error_message && <p className="mt-3 text-sm text-red-600">GUI 探索失败：{softwareTest.error_message}</p>}
          {softwareTest.analysis && <div className="mt-6 space-y-3"><h3 className="font-semibold">静态分析与依赖结果</h3><details open className="border p-3"><summary className="cursor-pointer">PE / 静态分析</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.static_analysis ?? {}, null, 2)}</pre></details><details className="border p-3"><summary className="cursor-pointer">依赖与漏洞</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.dependency_scan ?? {}, null, 2)}</pre></details><details className="border p-3"><summary className="cursor-pointer">发现项</summary><pre className="mt-2 max-h-80 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(softwareTest.analysis.findings ?? [], null, 2)}</pre></details></div>}
          {softwareTest.ai_analysis && <div className="mt-6 border border-teal-100 bg-teal-50 p-4"><h3 className="font-semibold">DeepSeek 安全报告 · {softwareTest.ai_analysis.model ?? "规则分析"}</h3><p className="mt-2 text-sm whitespace-pre-wrap">{softwareTest.ai_analysis.summary ?? "暂无分析摘要"}</p><p className="mt-2 text-xs text-slate-500">状态：{softwareTest.ai_analysis.status ?? "unknown"}；AI 结论需要人工核实。</p></div>}
          {softwareTest.result && <div className="mt-6 border border-teal-100 bg-teal-50 p-4 text-sm"><h3 className="font-semibold">GUI 探索汇总</h3><p className="mt-2">动作 {softwareTest.result.actions_executed ?? 0} · 状态 {softwareTest.result.states_discovered ?? 0} · 停止原因 {softwareTest.result.stop_reason ?? "-"} · {softwareTest.result.duration_seconds ?? 0} 秒</p></div>}
          {softwareTest.state_transitions && <details className="mt-4 border border-slate-200 p-3 text-sm"><summary className="cursor-pointer font-medium">状态覆盖：{new Set(softwareTest.state_transitions.flatMap((transition) => [transition.source_state_hash, transition.target_state_hash])).size} 个状态，{softwareTest.state_transitions.length} 条唯一转换</summary><ol className="mt-3 divide-y divide-slate-100">{softwareTest.state_transitions.map((transition) => <li key={transition.id} className="py-2 text-xs"><code>{transition.source_state_hash}</code> → <code>{transition.target_state_hash}</code> · {String(transition.action.kind ?? "-")} · {transition.observed_count} 次</li>)}</ol></details>}
          <h3 className="mt-6 font-semibold">GUI 状态、动作与截图</h3><ol className="mt-2 divide-y divide-slate-100">{(softwareTest.events ?? []).map((event) => { const screenshotUrl = typeof event.payload.screenshot_url === "string" ? event.payload.screenshot_url : null; const imageUrl = screenshotUrl ? resolveArtifactUrl(screenshotUrl) : null; return <li key={event.id} className="py-3 text-sm"><p>{event.event_type} · {event.message ?? "-"}</p>{event.event_type === "action" && <p className="mt-1 text-xs text-slate-500">{String(event.payload.action_type ?? "")} · changed={String(event.payload.changed ?? false)} · success={String(event.payload.success ?? false)}</p>}{imageUrl && <a href={imageUrl} target="_blank" rel="noreferrer" className="mt-2 block"><img src={imageUrl} alt="Windows UI snapshot" className="max-h-96 w-full border object-contain" /></a>}</li>; })}</ol>{(softwareTest.events ?? []).length === 0 && <p className="mt-2 text-sm text-slate-500">等待 Windows Worker 上报。</p>}
        </section>}
        {results && (
          <section className="mb-12 border border-slate-200 bg-white p-6" aria-label="测试结果">
            <div className="flex justify-between gap-4">
              <h2 className="text-xl font-semibold">任务 #{results.task.id} 测试结果</h2>
              <button type="button" onClick={() => setResults(null)} className="text-sm text-slate-500">关闭</button>
            </div>
            <p className="mt-3 break-all text-sm text-slate-600">{results.task.url}</p>
            <p className="mt-2 text-sm">{statusLabels[results.task.status]} · {results.steps.length} 个步骤 · {results.errors.length} 个错误事件</p>
            {results.task.error_message && <p className="mt-3 text-sm text-red-600">{results.task.error_message}</p>}
            {results.task.test_type === "software" && results.software && (
              <div className="mt-6 space-y-4">
                <h3 className="font-semibold">Windows 软件安全分析</h3>
                <div className="grid gap-3 sm:grid-cols-2 text-sm">
                  <div className="border p-3"><span className="text-slate-500">文件</span><p className="break-all">{String(results.software.static_analysis?.file ?? results.task.url)}</p></div>
                  <div className="border p-3"><span className="text-slate-500">SHA256</span><p className="break-all">{String(results.software.static_analysis?.sha256 ?? "-")}</p></div>
                </div>
                <details open className="border p-3"><summary className="cursor-pointer font-medium">静态分析</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.static_analysis ?? {}, null, 2)}</pre></details>
                <details className="border p-3"><summary className="cursor-pointer font-medium">依赖与漏洞</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.dependency_scan ?? {}, null, 2)}</pre></details>
                <details className="border p-3"><summary className="cursor-pointer font-medium">动态行为</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.dynamic_analysis ?? {}, null, 2)}</pre></details>
                <details className="border p-3"><summary className="cursor-pointer font-medium">Crash / 异常</summary><pre className="mt-2 max-h-72 overflow-auto whitespace-pre-wrap text-xs">{JSON.stringify(results.software.crash_detection ?? {}, null, 2)}</pre></details>
                <div><h4 className="font-medium">Security Findings</h4>{(results.software.findings ?? []).map((finding) => <article key={finding.id} className="mt-2 border-l-2 border-amber-400 bg-amber-50 p-3 text-sm"><p className="font-medium">{finding.id} · {finding.category} · {finding.severity}</p><p className="mt-1">{finding.title}</p><p className="mt-1 text-slate-600">{finding.description}</p><p className="mt-1 text-xs text-slate-500">状态：{finding.status}</p></article>)}</div>
              </div>
            )}
            {results.analysis && (
              <div className="mt-6 border border-teal-100 bg-teal-50 p-4">
                <h3 className="font-semibold">AI 分析 · {results.analysis.status === "completed" ? results.analysis.model : "未使用 AI 结果"}</h3>
                <p className="mt-2 whitespace-pre-wrap text-sm">{results.analysis.summary}</p>
                {results.analysis.status === "completed" && <p className="mt-2 text-sm">AI 覆盖 {results.analysis.analyzed_error_count}/{results.errors.length} 个错误事件；其余事件使用规则分析。</p>}
                <p className="mt-2 text-xs text-slate-500">AI 判断需要人工核实，不能据此直接确认网站缺陷。</p>
                {results.analysis.bugs.map((bug) => (
                  <article key={bug.error_index} className="mt-4 border-t border-teal-200 pt-4 text-sm">
                    <h4 className="font-semibold">{bug.title} · 严重度 {bug.severity} · 置信度 {bug.confidence}</h4>
                    <p className="mt-2">关联错误：{bug.error_indices.join("、")}</p>
                    <p className="mt-2 whitespace-pre-wrap">可能原因：{bug.cause}</p>
                    <p className="mt-2 whitespace-pre-wrap">证据：{bug.evidence}</p>
                    <ol className="mt-2 list-inside list-decimal">{bug.reproduction_steps.map((step, index) => <li key={index}>{step}</li>)}</ol>
                    <p className="mt-2 whitespace-pre-wrap">建议：{bug.recommendation}</p>
                  </article>
                ))}
              </div>
            )}
            <h3 className="mt-6 font-semibold">错误记录</h3>
            {results.errors.length === 0 && <p className="mt-2 text-sm text-slate-500">未记录到错误，不代表网站没有缺陷。</p>}
            {results.errors.map((error) => (
              <article key={error.index} className="mt-3 border-l-2 border-red-400 bg-red-50 p-3">
                <p className="text-sm font-medium">#{error.index} · {error.type}</p>
                <p className="mt-2 whitespace-pre-wrap break-all text-sm">{error.message}</p>
                <p className="mt-2 break-all text-xs text-slate-500">{error.url}</p>
              </article>
            ))}
            <h3 className="mt-6 font-semibold">操作步骤</h3>
            <ol className="mt-3 divide-y divide-slate-100">
              {results.steps.map((step) => (
                <li key={step.index} className="py-3 text-sm">
                  <span className="break-all">{step.index}. {step.action} · {step.target}</span>
                  {step.screenshot && (
                    <a href={`${API_URL}/api/tasks/${results.task.id}/artifacts/${encodeURIComponent(step.screenshot)}`} target="_blank" rel="noreferrer" className="mt-3 block text-signal">
                      <img src={`${API_URL}/api/tasks/${results.task.id}/artifacts/${encodeURIComponent(step.screenshot)}`} alt={`步骤 ${step.index}：${step.action} 的网页截图`} loading="lazy" className="max-h-96 w-full rounded border border-slate-200 bg-slate-50 object-contain" />
                      <span className="mt-1 block text-xs">点击查看完整截图</span>
                    </a>
                  )}
                </li>
              ))}
            </ol>
          </section>
        )}
      </div>
    </main>
  );
}
