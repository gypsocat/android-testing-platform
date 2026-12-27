# Frontend

Next.js App Router 前端，使用 Tailwind CSS 构建本地测试平台界面。

## 启动

```bash
npm install
npm run dev
```

默认地址：`http://localhost:3000`

可通过 `NEXT_PUBLIC_API_URL` 配置 FastAPI 地址，默认值为
`http://localhost:8000`。

输入获授权的 URL 后点击「开始自动测试」，完成后自动展示结果，
任务列表仅保留「查看测试报告」入口。前端每 2.5 秒刷新任务列表。
首次安装使用项目 `.npmrc` 指定的官方 npm 源；安装完成后使用 `npm ci` 可复现锁定依赖。
如需修改 API 地址，复制 `.env.example` 为 `.env.local` 并重启前端。
