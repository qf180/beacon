"""Environment lookup for Beacon settings, with legacy names as fallback."""

from __future__ import annotations

import os


def product_env(name: str, default: str | None = None) -> str | None:
    """Return a Beacon environment value.

    `BEACON_*` is preferred. If it is unset or empty, the matching `HORIZON_*`
    name is accepted so an older local setup can keep working during migration.
    """
    value = os.environ.get(name)
    if value:
        return value
    if name.startswith("BEACON_"):
        legacy = os.environ.get("HORIZON_" + name.removeprefix("BEACON_"))
        if legacy:
            return legacy
    return default


def product_flag(name: str) -> bool:
    """Return True when a Beacon flag is set to a truthy value."""
    return (product_env(name) or "").strip().lower() in {"1", "true", "yes"}
