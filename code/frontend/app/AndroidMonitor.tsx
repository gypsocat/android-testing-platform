import { useState } from "react";

type Entry = {
  id: number;
  event_type: string;
  message: string | null;
  created_at: string;
  payload: Record<string, unknown>;
};

const labels: Record<string, string> = {
  click: "点击", input: "输入", long_click: "长按", swipe: "滑动", back: "返回",
  state: "页面状态", error: "异常", log: "日志", action: "操作"
};

function describe(entry: Entry) {
  const action = entry.payload.action as Record<string, unknown> | undefined;
  const selector = action?.selector as Record<string, unknown> | undefined;
  const key = String(action?.kind || entry.event_type);
  const target = selector?.text || selector?.description || selector?.resourceId || selector?.direction;
  return [labels[key] || key, target || entry.message].filter(Boolean).join(" · ");
}

export default function AndroidMonitor({ events, total, live, resolveUrl, onSuppress }: {
  onSuppress: (fingerprint: string, kind: string) => void;
  events: Entry[];
  total: number;
  live: boolean;
  resolveUrl: (url: string) => string;
}) {
  const [selected, select] = useState<number | null>(null);
  const [failedImage, setFailedImage] = useState("");
  const ordered = [...events].sort((a, b) => b.id - a.id);
  const actions = ordered.filter(e => e.event_type === "action");
  const frames = ordered.filter(e => e.payload.screenshot_url);
  const active = ordered.find(e => e.id === selected) ?? frames[0] ?? ordered[0];
  const data = active?.payload ?? {};
  const screenshot = data.screenshot_url ? resolveUrl(String(data.screenshot_url)) : "";
  const action = data.action as Record<string, unknown> | undefined;
  const states = new Set(actions.flatMap(e => [e.payload.before_state_hash, e.payload.after_state_hash]).filter(Boolean));
  const errors = ordered.filter(e => e.event_type === "error");
  return <div className="mt-5">
    <div className="grid grid-cols-2 gap-2 sm:grid-cols-4" role="status">
      {[["执行进度", actions.length + " / " + total], ["页面状态", states.size], ["截图", frames.length], ["异常", errors.length]].map(([label, count]) =>
        <div key={label} className="rounded-lg bg-slate-50 p-3">
          <p className="text-xs text-slate-600">{label}</p>
          <p className="mt-1 text-xl font-semibold tabular-nums">{count}</p>
        </div>)}
    </div>
    <div className="mt-3 h-1 overflow-hidden rounded bg-slate-100">
      <div className="h-full bg-teal-600" style={{width: Math.min(100, actions.length * 100 / total) + "%"}} />
    </div>
    <div className="mt-5 grid gap-5 lg:grid-cols-[1fr_1.2fr_1fr]">
      <div className="min-w-0">
        <h3 className="mb-3 font-semibold">操作记录 <span className="text-xs font-normal text-slate-500">{live ? "每秒刷新" : "最新在前"}</span></h3>
        <ol className="max-h-[530px] overflow-y-auto">
          {ordered.map(e => <li key={e.id}>
            <button type="button" aria-pressed={active.id === e.id} onClick={() => select(e.id)}
              className="w-full border-l-2 border-transparent p-3 text-left hover:bg-slate-50 aria-pressed:border-teal-600 aria-pressed:bg-teal-50">
              <span className="block text-xs text-slate-500">{new Date(e.created_at).toLocaleTimeString()} · {e.payload.event_index != null ? "第 " + e.payload.event_index + " 步" : e.event_type}</span>
              <span className="mt-1 block truncate text-sm font-medium">{describe(e)}</span>
            </button>
          </li>)}
        </ol>
        {!active && <p className="text-sm text-slate-500">等待设备上报初始画面</p>}
      </div>
      <div>
        <div className="mb-3 flex items-center justify-between">
          <h3 className="font-semibold">设备画面</h3>
          <button type="button" onClick={() => select(null)} className="text-xs text-teal-700">{selected === null ? "正在显示最新截图" : "返回最新截图"}</button>
        </div>
        <div className="flex h-[490px] items-center justify-center rounded-lg bg-slate-900 text-sm text-white">
          {screenshot ? <a href={screenshot} target="_blank" rel="noreferrer">
            {failedImage === screenshot ? "截图加载失败，点击查看原图" :
              <img src={screenshot} alt="选中步骤的设备截图" className="max-h-[490px] max-w-full object-contain" onError={() => setFailedImage(screenshot)} />}
          </a> : "此事件暂无截图"}
        </div>
      </div>
      <div className="min-w-0 break-words text-sm">
        <h3 className="mb-3 text-base font-semibold">动作与状态</h3>
        {active && <p className="mb-3 font-medium text-teal-800">{describe(active)}</p>}
        <dl className="space-y-3">
          {Object.entries({"用例": data.case_index, "探索算法": data.algorithm, "操作坐标": action?.coordinates,
            "控件": (action?.selector as Record<string, unknown>)?.resourceId,
            "操作前": data.before_state_hash, "操作后": data.after_state_hash, "选择原因": data.reason,
            "性质检查": data.property_name}).map(([label, value]) => value != null &&
            <div key={label}><dt className="text-xs text-slate-500">{label}</dt><dd className="mt-1 break-all">{String(value)}</dd></div>)}
        </dl>
        {["screenshot_url", "hierarchy_url", "logcat_url"].map((key, i) => data[key] ?
          <a key={key} className="mt-3 block text-teal-700 underline" href={resolveUrl(String(data[key]))} target="_blank" rel="noreferrer">{["查看原图", "页面 XML", "运行日志"][i]}</a> : null)}
        {active && <details className="mt-4"><summary className="cursor-pointer">完整事件数据</summary>
          <pre className="mt-2 max-h-60 overflow-auto whitespace-pre-wrap break-all text-xs">{JSON.stringify(active, null, 2)}</pre></details>}
      </div>
    </div>
    <div className="mt-5 flex gap-3 overflow-x-auto pb-3">
      {frames.map(e => <button type="button" key={e.id} onClick={() => select(e.id)} aria-pressed={active.id === e.id}
        className="shrink-0 rounded border-2 border-transparent p-1 text-xs aria-pressed:border-teal-600">
        <img loading="lazy" className="mb-1 h-24 w-16 object-contain" src={resolveUrl(String(e.payload.screenshot_url))} alt={describe(e)} />
        {String(e.payload.event_index ?? e.id)}
      </button>)}
    </div>
    {errors.map(e => <p className="mt-2 text-sm text-red-700" key={e.id}>{e.message}
      {e.payload.suppressed ? " ? 已标记误报" : typeof e.payload.fingerprint === "string" &&
        <button type="button" className="ml-3 underline" onClick={() => onSuppress(String(e.payload.fingerprint), String(e.payload.type ?? "error"))}>标记为误报</button>}
    </p>)}
  </div>;
}
