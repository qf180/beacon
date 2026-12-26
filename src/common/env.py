"""Environment lookup for Beacon settings."""

from __future__ import annotations

import os


def product_env(name: str, default: str | None = None) -> str | None:
    """Return a Beacon environment value."""
    value = os.environ.get(name)
    if value:
        return value
    return default


def product_flag(name: str) -> bool:
    """Return True when a Beacon flag is set to a truthy value."""
    return (product_env(name) or "").strip().lower() in {"1", "true", "yes"}
