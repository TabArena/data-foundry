"""fugaku_hpc_job_failure_1m's declared split: whole mature train sides and capped test windows."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import AbstractCuratedDataset, RowBudget, load_definition
from data_foundry.definition.dataset import effective_row_budget

ROOT = Path(__file__).resolve().parents[1] / "datasets" / "_dev" / "tabarena-v0pt2"


def _jobs() -> pd.DataFrame:
    """Three jobs a month over three years, every 19th one ending 400 days after its submission."""
    days = pd.date_range("2021-01-01", periods=36, freq="MS").repeat(3)
    row = np.arange(len(days))
    frame = pd.DataFrame(
        {
            "adt": days + pd.to_timedelta(np.tile([0, 3, 7], 36), unit="D"),
            "exit state": pd.Categorical(np.where(row % 4 == 0, "failed", "completed")),
        }
    )
    frame["edt"] = frame.adt + pd.to_timedelta(np.where(row % 19 == 0, 400, 2), unit="D")
    return frame


def test_fugaku_1m_declares_its_split_and_keeps_every_mature_train_row(monkeypatch):
    """Every earlier row submitted a day before the window and ended before it trains; each test window is capped."""
    cls = load_definition(ROOT / "fugaku_hpc_job_failure_1m" / "dataset.py")
    module = sys.modules[cls.__module__]
    assert effective_row_budget(cls) is not None
    assert cls._make_splits is AbstractCuratedDataset._make_splits  # declared: main refuses a custom `_1m` split
    monkeypatch.setattr(module, "TABARENA_V0PT2_ROW_BUDGET", RowBudget(train=1_000, test=2))
    frame = _jobs()
    kept, splits, report = module._select_temporal(frame)
    assert report["trimmed"]
    assert any(window["excluded_late_labels"] > 0 for window in report["windows"])
    assert np.all(np.diff(kept) > 0)  # source order kept, each source row at most once
    for repeat, window in enumerate(report["windows"]):
        cutoff = pd.Timestamp(window["cutoff"])
        train, test = (kept[np.asarray(side)] for side in splits[repeat][0])
        mature = frame.adt.lt(cutoff - pd.Timedelta(days=1)) & frame.edt.lt(cutoff)
        assert sorted(train) == np.flatnonzero(mature).tolist()  # every mature earlier row trains
        assert 0 < len(test) <= 2
        assert frame.adt.iloc[test].ge(cutoff).all()
