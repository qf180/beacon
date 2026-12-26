"""Error definitions for Beacon MCP service."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass
class BeaconMcpError(Exception):
    """Structured exception with stable error code."""

    code: str
    message: str
    details: Any = None

    def __str__(self) -> str:  # pragma: no cover - trivial
        return f"{self.code}: {self.message}"
