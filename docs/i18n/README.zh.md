# 信标 Beacon

把分散在订阅源、论坛和时间线里的内容，收成一份按你的标准筛选过的日报。

Beacon 会采集、去重、打分，再补上背景和讨论，最后生成 Markdown 日报。你可以在本地阅读，也可以发到邮件、微信或 Webhook。

[English](README.en.md) · **简体中文** · [日本語](README.ja.md) · [Français](README.fr.md) · [首页说明](../../README.md)

## 它做什么

- 同时跟踪 RSS、Hacker News、Reddit、Telegram、X、GitHub、财经新闻等来源
- 用处理配置决定什么值得留下、怎么打分、日报里写什么
- 合并重复报道，并限制单个主题挤占整份日报
- 需要时检索过往日报和网页背景
- 输出多语言 Markdown，也可发布到 GitHub Pages

内置配置包括 `tech-news`、`tech-blog`、`finance-news`、`ai-creator` 和 `flightsim-news`。

## 版本

<!-- whats-new:start -->
- **[v1.0.0: 信标首个版本](../../CHANGELOG.md)**
<!-- whats-new:end -->

## 快速开始

```bash
uv sync
uv run beacon-wizard
uv run beacon --hours 24
```

日报保存在 `data/summaries/`。配置说明见 [配置指南](../configuration.md)。

## 文档

- [配置说明](../configuration.md)
- [处理配置](../profiles.md)
- [评分](../scoring.md)
- [采集器](../scrapers.md)
- [MCP](../../src/mcp/README.md)

## 来源与许可

Beacon 在 MIT 许可的开源项目 Horizon 基础上整理而成。原版权声明保留在 [LICENSE](../../LICENSE) 中。

本项目使用 [MIT](../../LICENSE) 许可。
