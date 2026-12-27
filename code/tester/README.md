# Tester

Playwright 自动化测试模块。

`runner.py` 当前执行有限范围的页面探索：

- 打开目标页面并保存截图
- 填写可见输入框
- 勾选可见复选框和单选框
- 操作可见下拉框
- 点击有限数量的可见按钮
- 最多访问 5 个同源页面，并自动发现后续同源链接
- 为每个操作保存截图和 `steps.json`
- 监听 JavaScript 异常、控制台错误、网络请求失败和 HTTP 5xx
- 将错误详情保存为 `errors.json`

错误类型包括：

- `javascript-error`
- `console-error`
- `network-error`
- `http-5xx`
- 控件操作和页面导航异常
