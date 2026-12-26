# Beacon

Beacon collects the sources you follow, drops repeats, and turns what remains into a daily briefing.

It scores items against your own rules, adds background when that helps, and writes Markdown you can read locally or send by email, WeChat, or webhook.

**English** · [简体中文](../../README.md) · [日本語](README.ja.md) · [Français](README.fr.md)

## What it does

- Follow RSS, Hacker News, Reddit, Telegram, X, GitHub, and financial news in one place
- Use processing profiles to decide what belongs, how to score it, and what the briefing should say
- Merge duplicate coverage and keep one topic from filling the whole digest
- Search earlier briefings and the web when background is useful
- Write multilingual Markdown, and optionally publish it with GitHub Pages

Built-in profiles are `tech-news`, `tech-blog`, `finance-news`, `ai-creator`, and `flightsim-news`. Copy a profile folder and edit its Markdown to change the rules.

## Release

<!-- whats-new:start -->
- **[v1.0.0: First Beacon release](../../CHANGELOG.md)**
<!-- whats-new:end -->

See the [changelog](../../CHANGELOG.md) for details.

## Quick start

Python 3.11.5 or newer is required. [uv](https://github.com/astral-sh/uv) is recommended.

```bash
uv sync
uv run beacon-wizard
uv run beacon --hours 24
```

The wizard writes `data/config.json`. Briefings are saved in `data/summaries/`.

| Option | Default | Meaning |
|--------|---------|---------|
| `--hours N` | `24` | Collect the last N hours |
| `-d`, `--data-dir PATH` | `data` | State directory |
| `-c`, `--config PATH` | `<data-dir>/config.json` | Config file |
| `-l`, `--log-level LEVEL` | `WARNING` | Log level |

`api_key_env` is the name of an environment variable, not the secret itself. Put the secret in `.env`. Strings in the config can reference `${VAR_NAME}`.

The wizard matches interests against the bundled `data/presets.json`. It calls a remote catalog only when `BEACON_API_URL` is set.

## Documentation

| Guide | Contents |
|-------|----------|
| [Configuration](../configuration.md) | Models, sources, quotas, email, webhooks, WeChat, and Pages |
| [Profiles](../profiles.md) | Built-in profiles, prompts, and routing |
| [Scoring](../scoring.md) | The 0–10 scale |
| [Scrapers](../scrapers.md) | How each source is collected |
| [Extractors](../extractors.md) | Full-text extraction |
| [MCP](../../src/mcp/README.md) | Tools for compatible clients |
| [Agent skill](../agent-skill.md) | Install, configure, and run Beacon with an assistant |

## Origin and license

Beacon is adapted from the MIT-licensed Horizon project. The original copyright notice remains in [LICENSE](../../LICENSE). This repository uses a new name, commands, configuration entry points, and documentation.

Licensed under [MIT](../../LICENSE).
