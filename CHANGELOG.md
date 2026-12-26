# 更新日志

Beacon 的版本记录。

## 1.0.0 - 2026-12-26

信标 Beacon 的首个版本。

### 功能

- 命令行入口：`beacon`、`beacon-wizard`、`beacon-mcp`、`beacon-chatgpt`、`beacon-webhook` 和 `beacon-wechat`
- 环境变量使用 `BEACON_*`
- 安装向导默认使用仓库内的 `data/presets.json`。只有设置 `BEACON_API_URL` 时才请求远程来源目录
- 多来源采集、处理配置、打分、去重、配额和多语言日报
- Markdown、GitHub Pages、邮件、Webhook 和微信送达
- MCP 分步调用，工具名使用 `bc_` 前缀
- 文档、处理说明和助手技能按 Beacon 整理
