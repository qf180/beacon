# Beacon

フォローしている情報源を集め、重複を除き、残った内容を日次ブリーフにまとめます。

独自の基準で採点し、必要なときだけ背景を補い、Markdown の日報を作ります。ローカルで読むことも、メール、WeChat、Webhook で受け取ることもできます。

[English](README.en.md) · [简体中文](../../README.md) · **日本語** · [Français](README.fr.md)

## できること

- RSS、Hacker News、Reddit、Telegram、X、GitHub、金融ニュースをまとめて追う
- プロファイルで、残す内容、採点、日報の書き方を決める
- 同じ話題の重複をまとめ、一つのテーマが日報を占めないようにする
- 必要なときに過去の日報と Web の背景を参照する
- 多言語の Markdown を出力し、GitHub Pages にも公開できる

組み込みプロファイルは `tech-news`、`tech-blog`、`finance-news`、`ai-creator`、`flightsim-news` です。

## リリース

<!-- whats-new:start -->
- **[v1.0.0: Beacon の最初のリリース](../../CHANGELOG.md)**
<!-- whats-new:end -->

## はじめ方

Python 3.11.5 以降が必要です。

```bash
uv sync
uv run beacon-wizard
uv run beacon --hours 24
```

日報は `data/summaries/` に保存されます。設定の詳細は [設定ガイド](../configuration.md) を見てください。

ウィザードは同梱の `data/presets.json` を使います。`BEACON_API_URL` を設定したときだけ、外部のソース一覧を参照します。

## 文書

- [設定](../configuration.md)
- [プロファイル](../profiles.md)
- [採点](../scoring.md)
- [スクレイパー](../scrapers.md)
- [MCP](../../src/mcp/README.md)

## 由来とライセンス

Beacon は MIT ライセンスの Horizon をもとに整えたプロジェクトです。元の著作権表示は [LICENSE](../../LICENSE) に残しています。名称、コマンド、設定の入口、文書は Beacon 向けに更新しています。

ライセンスは [MIT](../../LICENSE) です。
