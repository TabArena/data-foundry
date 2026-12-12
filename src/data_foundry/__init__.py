"""Data Foundry: curated tabular datasets as containers, tasks and releases."""

from __future__ import annotations

from typing import Any


def __getattr__(name: str) -> Any:
    """``data_foundry.get_release``, loaded on first use so that importing the package stays free of pandas."""
    if name == "get_release":
        from data_foundry.release import get_release  # noqa: PLC0415 - on first use

        return get_release
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
