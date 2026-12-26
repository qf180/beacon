#!/usr/bin/env python3
"""Local smoke check for Beacon MCP integration."""

from __future__ import annotations

import asyncio
import json

from src.mcp.beacon_adapter import resolve_beacon_path
from src.mcp.server import bc_get_metrics
from src.mcp.service import BeaconPipelineService


async def _main() -> None:
    beacon_path = resolve_beacon_path()
    service = BeaconPipelineService()
    validation = await service.validate_config(
        beacon_path=str(beacon_path),
        check_env=False,
    )
    metrics = bc_get_metrics()

    payload = {
        "ok": True,
        "beacon_path": str(beacon_path),
        "config_path": validation["config_path"],
        "enabled_sources": validation["enabled_sources"],
        "languages": validation["ai"]["languages"],
        "metrics_ok": metrics["ok"],
        "metrics_tool": metrics["tool"],
    }
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(_main())
