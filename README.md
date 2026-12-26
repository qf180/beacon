# 信标 Beacon

把分散在订阅源、论坛和时间线里的内容，收成一份按你的标准筛选过的日报。

Beacon 会采集、去重、打分，再补上背景和讨论，最后生成 Markdown 日报。你可以在本地阅读，也可以发到邮件、微信或 Webhook。

[English](docs/i18n/README.en.md) · **简体中文** · [日本語](docs/i18n/README.ja.md) · [Français](docs/i18n/README.fr.md)

## 它做什么

- 同时跟踪 RSS、Hacker News、Reddit、Telegram、X、GitHub、财经新闻等来源
- 用处理配置（Profile）决定什么值得留下、怎么打分、日报里写什么
- 合并重复报道，并限制单个主题挤占整份日报
- 需要时检索过往日报和网页背景
- 输出中文、英文等多语言 Markdown，也可发布到 GitHub Pages

一份处理配置就是一套编辑规则：什么属于这个主题、什么值得保留、正文怎么写。内置配置包括 `tech-news`、`tech-blog`、`finance-news`、`ai-creator` 和 `flightsim-news`。要改标准时，复制一个配置目录并编辑 Markdown 即可，不必改 Python。

## 版本

<!-- whats-new:start -->
- **[v1.0.0: 信标首个版本](CHANGELOG.md)**
<!-- whats-new:end -->

完整记录见 [更新日志](CHANGELOG.md)。

## 工作方式

![Beacon 架构：多类信息源进入按配置驱动的处理流程，再输出到 Markdown、Pages、邮件、微信和 Webhook。](docs/assets/architecture.svg)

`config.json` 保存你的来源和偏好，`profiles/` 保存编辑规则。每条内容进入一个配置，经过打分、过滤、主题去重和配额平衡，再写成对应语言的日报。可以用命令行跑完整流程，也可以通过 [MCP](src/mcp/README.md) 分步调用。

### 支持的来源

| 来源 | 采集内容 | 评论 |
|------|----------|------|
| Hacker News | 按分数排列的热门内容 | 支持 |
| RSS / Atom | 任意订阅源，可选全文提取 | — |
| Reddit | 子版块和用户帖子 | 支持 |
| Telegram | 公开频道消息 | — |
| Twitter / X | 用户时间线；关键词搜索需 Apify | 视接入方式而定 |
| GitHub | 用户动态、仓库发布和 Trending | — |
| OpenBB | 按观察名单获取公司新闻 | — |
| GDELT | 按查询词匹配的新闻 | — |
| Google News | 通过 RSS 搜索新闻 | — |

### 送达方式

| 渠道 | 作用 |
|------|------|
| Markdown 存档 | 把日报写到 `data/summaries/` |
| GitHub Pages | 把日报复制到 `docs/`，方便发布每日站点 |
| 邮件 | 通过 SMTP/IMAP 发送日报，并处理订阅与退订 |
| Webhook | 向飞书、钉钉、Slack、Discord 或自定义地址推送结果 |
| 微信 | 通过 iLink Bot 发送。需要扫码登录，并受微信回复限制 |

## 快速开始

需要 Python 3.11.5 或更高版本。推荐使用 [uv](https://github.com/astral-sh/uv)。

```bash
uv sync
uv run beacon-wizard
uv run beacon --hours 24
```

向导会询问你关心的主题，并生成 `data/config.json`。生成的日报保存在 `data/summaries/`。

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `--hours N` | `24` | 采集最近 N 小时 |
| `-d`, `--data-dir PATH` | `data` | 状态目录 |
| `-c`, `--config PATH` | `<data-dir>/config.json` | 配置文件路径 |
| `-l`, `--log-level LEVEL` | `WARNING` | 日志级别 |

也可以先复制示例，再手动改配置：

```bash
cp .env.example .env
cp data/config.example.json data/config.json
```

`api_key_env` 填的是环境变量名，不是密钥本身。真实密钥放在 `.env`。配置里的字符串可以用 `${VAR_NAME}` 引用环境变量。

默认使用仓库内的 `data/presets.json` 匹配兴趣主题。只有设置了 `BEACON_API_URL` 时，向导才会请求远程来源目录。

### Docker

```bash
docker compose build
docker compose run --rm beacon --hours 24
```

全文提取已包含在默认安装中。Twitter 的 Playwright 方式需要额外安装浏览器依赖。

## 文档

| 文档 | 内容 |
|------|------|
| [配置说明](docs/configuration.md) | 模型、来源、配额、邮件、Webhook、微信和 Pages |
| [处理配置](docs/profiles.md) | 内置配置、自定义提示词和路由规则 |
| [评分](docs/scoring.md) | 0 到 10 分的评判方式 |
| [采集器](docs/scrapers.md) | 各信息源的采集说明 |
| [正文提取](docs/extractors.md) | 全文提取方式 |
| [MCP](src/mcp/README.md) | 给兼容客户端使用的工具 |
| [助手技能](docs/agent-skill.md) | 用 AI 助手安装、配置和运行 Beacon |

本地技能目录是 `skills/beacon`。

## 参与

欢迎提交处理配置、采集器、提取器和问题修复。说明见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 来源与许可

Beacon 在 MIT 许可的开源项目 Horizon 基础上整理而成。原版权声明保留在 [LICENSE](LICENSE) 中。本仓库使用新的项目名、命令、配置入口和文档。

本项目使用 [MIT](LICENSE) 许可。
