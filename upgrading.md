---
layout: default
title: 迁移到 Beacon
---

# 迁移到 Beacon 1.0

Beacon 1.0 使用 `collection`、`processing` 和 `digest`。如果配置里还有顶层 `filtering` 或 `version`，先按下面的步骤改完再运行。

已经在使用处理配置、并且没有这些旧字段的配置，可以直接看 [检查安装](#检查安装)。

## 先备份

暂停定时任务。记下当前提交或镜像，并把 `config.json`、`.env` 和数据目录复制到仓库外面。已有的 Markdown 日报不用转换。

## 改旧配置

保留 `ai`、`sources` 和送达设置。下面只展示需要替换的部分。

旧配置示例：

```json
{
  "version": "1.0",
  "filtering": {
    "ai_score_threshold": 6.0,
    "time_window_hours": 24,
    "max_items": null,
    "category_groups": {},
    "default_group": "other",
    "default_group_limit": null
  }
}
```

改成：

```json
{
  "collection": {
    "time_window_hours": 24
  },
  "processing": {
    "default_profile": "tech-news",
    "profile_settings": {
      "tech-news":      { "threshold": 6.0 },
      "tech-blog":      { "threshold": 6.0 },
      "finance-news":   { "threshold": 6.0 },
      "ai-creator":     { "threshold": 6.0 },
      "flightsim-news": { "threshold": 6.0 }
    }
  },
  "digest": {
    "max_items": null,
    "category_groups": {},
    "default_group": "other",
    "default_group_limit": null
  }
}
```

- 删除 `version` 和 `filtering`
- 把 `time_window_hours` 移到 `collection`
- 把配额设置移到 `digest`
- 把原来的分数线写到各个处理配置。某个配置没有阈值，或阈值是 `null` 时，该配置不做分数过滤
- 来源没有写 `profile` 时，由模型选择配置。`default_profile` 只是后备

同时把命令从旧的 `horizon` 换成 `beacon`，环境变量从 `HORIZON_*` 换成 `BEACON_*`。迁移期间，程序仍会读取旧的 `HORIZON_*` 作为后备。

## 检查安装

- Python 需要 3.11.5 或更高版本
- 全文提取已包含在默认安装中，不必再单独加 `trafilatura`
- 如果还留着 `sources.ossinsight`，删掉它
- 定时任务改为调用 `uv run beacon`

## 发送前先检查

```sh
uv run --locked beacon --version
uv run --locked python skills/beacon/scripts/beacon_ops.py validate_config \
  --params '{"config_path":"data/config.json"}'
```

版本应显示 `Beacon 1.0.0`，有效配置应返回 `"ok": true`。这一步不会调用模型，也不会发送消息。正式恢复定时发送前，先关闭邮件、Webhook 和微信，跑一次并阅读生成的日报。

## MCP 和已保存的结果

请用新的运行 ID 重新开始。旧的条目 JSON 不能当作检查点继续。分数、理由、摘要和标签在 `processing.analysis` 中，本地化结果在 `processing.artifacts` 中。
