# 参与 Beacon

欢迎改进代码、文档、处理配置和信息源。

## 可以做什么

- 用 Issue 报告问题或提出改进
- 通过合并请求修改代码、文档或示例
- 为新的内容领域贡献处理配置
- 补充可靠的信息源

## 报告问题

写清楚你做了什么、期望看到什么、实际发生了什么。给出能复现问题的最短步骤。如果用了模拟数据，说明这些输入在正常使用中如何出现。

请区分亲眼看到的现象和自己的推断。

## 修改代码

1. 从当前主分支拉出修改
2. 保持一次修改只处理一件事
3. 行为变化要补测试，并更新相关文档
4. 运行：

```bash
uv sync --extra dev
uv run pytest -q
```

提交说明使用 `type(scope): description`，例如 `fix(rss): resolve relative article links`。破坏性变更写成 `type(scope)!: description`。

如果改了 README 里的版本亮点，保留 `<!-- whats-new:start -->` 和 `<!-- whats-new:end -->` 标记。

## 处理配置

新配置应说明适用内容、评分方式和输出结构，并避免和已有配置重复。个人阈值和去重偏好放在运行配置里，不要写进共享配置。格式见 [处理配置](docs/profiles.md)。

## 信息源

欢迎补充小众 RSS、有价值的 Hacker News 或 Reddit 来源、值得跟踪的 GitHub 仓库，以及高信号的 Telegram 频道。请在 Issue 里写明来源地址和推荐理由。

## 提交前

确认改动和 Beacon 的使用方式相关，描述清楚，并遵守版权和平台规则。
