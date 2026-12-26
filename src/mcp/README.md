# Beacon MCP

Beacon ships an MCP server so a compatible client can run the briefing pipeline one stage at a time, or all at once.

The server calls the same fetch, score, filter, enrich, and summarize code as the `beacon` command. Tool names use the `bc_` prefix.

## Tools

| Tool | Description |
| --- | --- |
| `bc_validate_config` | Validate Beacon config and required environment variables |
| `bc_fetch_items` | Fetch and deduplicate content into the `raw` stage |
| `bc_score_items` | Score items from a stage into `scored` |
| `bc_filter_items` | Filter scored items into `filtered` |
| `bc_enrich_items` | Enrich filtered items into `enriched` |
| `bc_generate_summary` | Generate markdown from a stage |
| `bc_run_pipeline` | Run fetch -> score -> filter -> enrich -> summarize |
| `bc_list_runs` | List recent run artifacts |
| `bc_get_run_meta` | Read metadata for a run |
| `bc_get_run_stage` | Read items from a run stage |
| `bc_get_run_summary` | Read a generated summary |
| `bc_get_metrics` | Read in-memory server metrics |

## Resources

- `beacon://server/info`
- `beacon://metrics`
- `beacon://runs`
- `beacon://runs/{run_id}/meta`
- `beacon://runs/{run_id}/items/{stage}`
- `beacon://runs/{run_id}/summary/{language}`
- `beacon://config/effective`

## Install and Start

```bash
uv sync
uv run beacon-mcp
```

| Option | Default | Description |
|--------|---------|-------------|
| `-l`, `--log-level LEVEL` | `INFO` | Logging level (DEBUG/INFO/WARNING/ERROR/CRITICAL) |

The server runs over stdio and is intended to be launched by an MCP client. Stdout is reserved for the MCP protocol; progress, logs, warnings, and errors are written to stderr through one shared Rich console.

### Workspace and application version

The server uses the Beacon version that launched `beacon-mcp`. `beacon_path`
(or `BEACON_PATH`) selects the workspace for configuration, Profiles, and
credentials; it does not switch the running Python modules. An explicitly
selected workspace needs to be an existing directory, but does not need to
contain Python source. A missing explicit path is an error.

The default config is `<workspace>/data/config.json`. Relative Profile paths are
resolved from the workspace. To use another Beacon code revision, launch the
server with that revision's environment.

## Run Artifacts

Each run writes artifacts under `data/mcp-runs/<run_id>/`:

- `meta.json`
- `raw_items.json`
- `scored_items.json`
- `filtered_items.json`
- `enriched_items.json`
- `summary-<lang>.md`

Both `bc_fetch_items` and `bc_run_pipeline` use
`collection.time_window_hours` when `hours` is omitted or null (24 hours by
default in the config). An explicit positive `hours` overrides the setting,
just like the CLI's `--hours`.

When `language` is omitted or null, `bc_generate_summary` and `bc_send_webhook`
use the first entry in `ai.languages` (`en` if empty). `bc_get_run_summary`
reads the most recently generated language for that run (`zh` for legacy runs
without language metadata). Pass `language` explicitly to select another version.

Fetch responses and run metadata include `fetch_status` and `fetch_report`.
Source reports preserve named failures, including partial failures within a
source type (for example, one unavailable RSS feed among several working feeds).
`bc_fetch_items` creates a new run. A supplied `run_id` must be unused; a
collision returns `BC_RUN_ID_EXISTS` and leaves the existing run artifacts
unchanged. Continue a staged run with the `run_id` returned by the fetch step.
Scoring, filtering, enrichment and summary generation reuse the workspace and
config paths recorded at fetch time. The config is reloaded at each stage.
Explicit paths override the defaults for that call only. Switching workspaces
without specifying `config_path` uses the new workspace's `data/config.json`.

Like the CLI, `bc_run_pipeline` stops before scoring if there is no new content.
It returns the fetch report, `null` for skipped stages, and an empty `summaries`
list. If every attempted source failed, it returns `BC_FETCH_FAILED` with the
`run_id` and fetch report instead. `bc_fetch_items` still returns diagnostics
in both cases. If scoring and filtering leave no items, the pipeline generates
an empty digest as usual.

As in the CLI, enriched summaries include only items with an artifact in the
requested language. If every selected item fails enrichment, `bc_enrich_items`
and `bc_run_pipeline` return `BC_ENRICHMENT_FAILED`. The filtered items and
failure details remain available. Retry `bc_enrich_items` before generating a
summary for that run. To skip enrichment intentionally, use `enrich: false`
on a new pipeline run.

`total_fetched` in a summary counts entries before cross-source deduplication
(`raw_before_merge`). `fetched` counts the items saved for scoring after merging.

Rerunning a stage replaces its output and clears later stages, their statistics,
and all saved run summaries. For example, scoring again keeps the raw items but
discards earlier filtering and enrichment results. By default, `bc_generate_summary`
uses the last available stage in `raw → scored → filtered → enriched` order,
even when that stage contains no items.

## Design Principles

1. Keep Beacon as the single source of business logic.
2. Preserve staged re-entry so a run can continue from intermediate artifacts.
3. Default to no extra side effects unless explicitly requested.

## Client Setup

See [integration.md](integration.md).
