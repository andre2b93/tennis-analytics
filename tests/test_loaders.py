"""Tests for src.loaders. Stable-API only — no real-data dependencies."""

from __future__ import annotations

import pytest

from src.loaders import load_matches


def test_inverted_year_range_raises() -> None:
    with pytest.raises(ValueError, match="year_start"):
        load_matches(2024, 2020)


def test_missing_year_csv_raises(tmp_path, monkeypatch) -> None:
    """Pointing the loader at an empty dir surfaces FileNotFoundError, not a silent skip."""
    import src.loaders as loaders

    monkeypatch.setattr(loaders, "DATA_DIR", tmp_path)
    with pytest.raises(FileNotFoundError):
        load_matches(2020, 2020)
