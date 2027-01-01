"""Which run folders are back-fills: pages of an earlier run coded again, no new search."""

from __future__ import annotations

from typing import Any

BACKFILL_RUN_KIND = "backfill"


def is_backfill_run(manifest: Any) -> bool:
    """True when the folder's manifest declares ``run_kind: "backfill"``."""
    return isinstance(manifest, dict) and manifest.get("run_kind") == BACKFILL_RUN_KIND


__all__ = ["BACKFILL_RUN_KIND", "is_backfill_run"]
