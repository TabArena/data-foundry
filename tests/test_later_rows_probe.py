"""Tests for the later-rows probe (``data_foundry.probes.later_rows``): a unit's later row in the shipped frame."""

from __future__ import annotations

import argparse

import numpy as np
import pandas as pd

from data_foundry.probes import later_rows


def _windows(df: pd.DataFrame, time_on: str, starts: list[int], length: int) -> list[np.ndarray]:
    t = df[time_on].to_numpy()
    return [np.flatnonzero((t >= s) & (t < s + length)) for s in starts]


def _loan_panel(n_loans: int = 3000, periods: int = 40, seed: int = 0) -> pd.DataFrame:
    """Loans observed each period until an event (default or payoff) ends their rows; no loan id in the frame, only
    the origination fields that rebuild it.
    """
    rng = np.random.default_rng(seed)
    rows = []
    for _ in range(n_loans):
        start = int(rng.integers(0, periods - 5))
        balance, fico = float(rng.integers(50_000, 900_000)), int(rng.integers(500, 850))
        for t in range(start, periods):
            event = rng.random() < 0.06
            status = ("default" if rng.random() < 0.4 else "payoff") if event else "active"
            rows.append({"time": t, "balance_orig": balance, "fico_orig": fico, "x": rng.normal(), "status": status})
            if event:
                break
    return pd.DataFrame(rows)


def test_an_event_that_ends_the_rows_is_found_through_a_rebuilt_key():
    """A survivorship-shaped target is found without an id: the key rebuilds from the static fields, and the inner
    windows read the label from whether a later row exists; the newest window has no later rows.
    """
    df = _loan_panel()
    windows = _windows(df, "time", [39, 30, 20], 1)
    result = later_rows.check_frame(df, "status", "multiclass_classification", "time", windows)
    assert set(result["unit"]["columns"]) <= {"balance_orig", "fico_orig"}
    assert result["unit"]["found"]
    assert result["per_window"][0]["affected"] == 0.0
    assert result["exists_count"] > 0.5
    assert result["exists_auc"] > 0.9 > result["history_auc"]
    assert "later_row_exists" in result["flags"]
    assert result["severity"] == "complete"


def _stations(n_stations: int = 30, days: int = 400, seed: int = 1) -> pd.DataFrame:
    """Daily rows per station; the label is whether the next day's row records rain (its ``rain_today``)."""
    rng = np.random.default_rng(seed)
    frames = []
    for s in range(n_stations):
        rain = rng.random(days + 1) < 0.25
        frames.append(
            pd.DataFrame(
                {
                    "day": np.arange(days),
                    "station": f"s{s}",
                    "rain_today": rain[:-1].astype(int),
                    "humidity": rng.normal(size=days) + rain[1:],
                    "rain_tomorrow": rain[1:].astype(int),
                }
            )
        )
    return pd.concat(frames, ignore_index=True)


def test_a_next_row_that_records_the_label_is_found():
    """The next day's ``rain_today`` is the label: found inside the window, far above the row's own inputs."""
    df = _stations()
    windows = _windows(df, "day", [380, 340, 300], 14)
    result = later_rows.check_frame(df, "rain_tomorrow", "binary_classification", "day", windows)
    assert result["unit"]["columns"] == ["station"]
    assert result["records"]["column"] == "rain_today"
    assert result["records"]["next"] > 0.9
    assert result["same_window"] > 0.9
    assert result["flags"] == ["later_row_records_label"]
    assert result["severity"] == "complete"


def test_a_next_row_value_close_to_a_regression_target_is_found_on_small_windows():
    """A regression target that the next row's value gives within noise is found on windows of a few hundred rows."""
    rng = np.random.default_rng(2)
    days, stations = 300, 25
    frames = []
    for s in range(stations):
        temp = rng.normal(size=days + 1) + s / 10
        frames.append(
            pd.DataFrame(
                {
                    "day": np.arange(days),
                    "station": s,
                    "present_tmin": temp[:-1] + rng.normal(scale=0.2, size=days),
                    "next_tmin": temp[1:],
                }
            )
        )
    df = pd.concat(frames, ignore_index=True)
    windows = _windows(df, "day", [290, 280, 270], 7)
    result = later_rows.check_frame(df, "next_tmin", "regression", "day", windows, unit=["station"])
    assert result["unit"]["declared"]
    assert result["records"]["column"] == "present_tmin"
    assert "later_row_records_label" in result["flags"]


def test_one_off_events_have_no_unit():
    """Rows of one-off events (a trip, a sale) have no key that recurs: no unit, no flag."""
    rng = np.random.default_rng(3)
    n = 20_000
    df = pd.DataFrame(
        {
            "t": np.sort(rng.integers(0, 10**7, n)),
            "vendor": rng.choice(["a", "b"], n),
            "lon": rng.normal(size=n),
            "lat": rng.normal(size=n),
            "y": rng.normal(size=n),
        }
    )
    t = df["t"].to_numpy()
    windows = [np.flatnonzero(t >= q) for q in np.quantile(t, [0.95, 0.9])]
    result = later_rows.check_frame(df, "y", "regression", "t", windows)
    assert not result["unit"]["found"]
    assert result["flags"] == []


def test_a_recurring_unit_without_a_channel_raises_no_flag():
    """Stations whose later rows are noise, unrelated to the label, raise no flag."""
    df = _stations()
    df["rain_today"] = np.random.default_rng(4).integers(0, 2, len(df))
    windows = _windows(df, "day", [380, 340, 300], 14)
    result = later_rows.check_frame(df, "rain_tomorrow", "binary_classification", "day", windows)
    assert result["unit"]["found"]
    assert result["flags"] == []


def test_successors_skip_rows_at_the_same_time():
    """The next row is the unit's first row with a later time, the previous one a row at the latest earlier time, and
    the counts are of the rows strictly later and earlier.
    """
    key = np.array([0, 0, 0, 0, 1, 1])
    t = np.array([1.0, 1.0, 2.0, 3.0, 5.0, 4.0])
    found = later_rows.successors(key, t)
    assert found["next"].tolist() == [2, 2, 3, -1, -1, 4]
    assert found["later"].tolist() == [2, 2, 1, 0, 0, 1]
    assert found["previous"][2] in (0, 1)
    assert found["previous"].tolist()[3:] == [2, 5, -1]
    assert found["earlier"].tolist() == [0, 0, 2, 3, 1, 0]


def test_time_values_read_text_dates_and_ordered_categories():
    """Text dates parse to their order, an ordered category reads by its codes."""
    text = pd.Series(["2016-01-02 00:00:01", "2016-01-01 23:59:59"])
    assert later_rows.time_values(text)[0] > later_rows.time_values(text)[1]
    ordered = pd.Series(pd.Categorical(["b", "a"], categories=["b", "a"], ordered=True))
    assert later_rows.time_values(ordered).tolist() == [0.0, 1.0]


def test_the_probe_skips_a_task_that_is_not_temporal(monkeypatch):
    """A task that is not temporal is skipped before anything is measured."""
    from data_foundry.probes import inputs

    data = inputs.ProbeInput(
        df=pd.DataFrame({"x": [1, 2], "y": [0, 1]}),
        target="y",
        problem_type="binary_classification",
        regime="iid",
        splits={0: {0: (np.array([0]), np.array([1]))}},
        grouping=None,
        time_on=None,
        origin="definition",
    )
    monkeypatch.setattr(inputs, "load", lambda *_a, **_k: data)
    result = later_rows.probe("toy", None, argparse.Namespace(built=True, max_features=None))
    assert result["skipped"] == "not a temporal split"
    assert later_rows.render(result) == "toy: skipped (not a temporal split)"
