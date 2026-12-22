"""Later rows: does a unit's later row in the shipped frame tell a test row's label (LEAK-9)?

A container holds one frame and names its splits as row positions, so a temporal test window inside the history
ships with the rows after it. Where the same unit (a loan, a station, a customer) has a later row, that row is outside
both sides of the split, and a step that reads it (a per-unit row count, a lead feature built over the whole frame)
scores the future. The probe measures it on the frame alone, with no model, for a temporal task with more than one
test window:

* **The unit.** The task's group columns when it declares them; else a key rebuilt from stable fields
  (``rebuild_key``): the columns, at most :data:`MAX_KEY_COLUMNS`, that together are nearly unique within a period
  (at most one row per unit and period, :data:`MIN_UNIQUE`) and recur across periods (:data:`MIN_RECUR` of the rows
  share their key with a row of another period), and that beat the same values shuffled over the rows (an entity holds
  one row per period, or follows itself closely in time; ``against_chance``), unless a column is named as an
  identifier (``ID_NAME``). A station name, a loan's origination
  fields, a store id. A table of one-off events (trips, sales, quotes) has no key, and the probe says so.
* **Does a later row exist?** For each test row, the number of later rows of its unit in the frame (0, 1, 2-3, 4-7,
  8-15, 16 or more) and the time to the next one, each read as a variable: how much of the label it explains
  (``explained``: the share of the label's entropy for a classification, eta squared for a regression) beyond the
  same reading of the unit's earlier rows, within each test window and averaged over the windows that have later
  rows. Where an event ends a unit's rows (a default, a
  churn, a failure), a later row says no event yet (``mortgage``).
* **Does a later row record the label?** For each test row with a later row, every model input of the unit's next row
  read the same way, against the same input of the row itself: a next-row value that explains the label far better
  than any of the row's own inputs records it (``rain_in_australia``: the next day's ``RainToday`` is the label;
  ``bias_correction_r_bias_correction_r_2``: the next day's ``Present_Tmin`` is the target within 0.42 degrees).

``explained`` bins a number into :data:`N_BINS` equal-count bins and a category into its levels; a bin with fewer than
:data:`MIN_BIN_ROWS` rows joins one pooled bin, so a small window is not read as signal. Windows of fewer than
:data:`BLOCK_ROWS` rows are read together with their neighbours, with each row's window in the baseline.

Flags, each with the share of test rows that have a later row of their unit (``affected``):

* ``later_row_exists``: the count or the gap explains at least :data:`EXISTS_FLAG` of the label in the windows with
  later rows beyond the same reading of the earlier rows, or, for a classification, the number of later rows ranks a
  class at ROC AUC :data:`EXISTS_AUC` or more and :data:`EXISTS_AUC_GAIN` above the number of earlier rows (a rare
  event that ends the rows: few test rows carry the label, so its share of the entropy stays small); ``complete`` at
  :data:`COMPLETE` of the label or ROC AUC :data:`COMPLETE_AUC`.
* ``later_row_records_label``: a next-row input explains at least :data:`RECORDS_FLAG` of the label and
  :data:`RECORDS_GAIN` more than the best of the row's own inputs; ``complete`` at :data:`COMPLETE` or more.

A flag is a hazard of the frame, not a leak of the split: a model fit on a split's sides and given each test row
alone cannot read it. Under LEAK-9 the definition's notes say so (the protocol line). The reading is in
``.claude/skills/knowledge-curation/references/leak_checks.md`` (LEAK-9) and ``checks_and_probes.md``.

A version with a row budget (``_1m``) is read whole, every row and the full train sides: a unit's later rows are a
property of the frame, not of the benchmark's draw (``inputs.within_row_budget`` with ``row_budget=False``).
"""

from __future__ import annotations

import argparse
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.probes import inputs

MAX_KEY_COLUMNS = 6
"""A rebuilt key holds at most this many columns."""

KEY_POOL = 40
"""Columns tried as parts of a rebuilt key: those that recur, by their own uniqueness times recurrence."""

KEY_BEAM = 4
"""Keys kept at each step of the search (a beam): a column that is weak alone (a team number repeated across
departments) can still join the best key."""

MIN_UNIQUE = 0.8
"""A key is a unit when its (period, key) pairs are at least this share of the rows (about one row per period)."""

MIN_RECUR = 0.2
"""... and at least this share of the rows share their key with a row of another period."""

MIN_UNIQUE_EXCESS = 0.05
MIN_COHERENCE = 0.3
"""A rebuilt key counts as an entity only when it beats the same values shuffled over the rows
(``against_chance``): at least this much more unique within a period, or at least this coherent in time."""

ID_NAME = re.compile(r"(^|[^a-z])id$|_id(_|$)|^id_|uuid|(^|_)key$", re.IGNORECASE)
"""A key with a column named as an identifier (``customer_id``, ``SK_ID_CURR``) is an entity without the test."""

MAX_KEY_ROWS = 2_000_000
"""Rows read by the key search, at most (a random draw above it)."""

PERIOD_ROWS = 10
"""A time value with fewer rows on median is no period: the rows are cut into runs of :data:`RUN_ROWS` in time
order instead."""

RUN_ROWS = 100
"""Rows per period when the time values are too fine to be periods (timestamps)."""

N_BINS = 20
"""Equal-count bins of a number read by ``explained``."""

MIN_BIN_ROWS = 20
"""A bin with fewer rows joins one pooled bin."""

BLOCK_ROWS = 200
"""Test windows smaller than this are read together with their neighbours (a day of 20 team rows), so a reading
never rests on a handful of rows; the windows without later rows are left out."""

MAX_TEST_ROWS = 300_000
"""Test rows read per window, at most (a random draw above it)."""

EXISTS_FLAG = 0.10
RECORDS_FLAG = 0.50
RECORDS_GAIN = 0.10
COMPLETE = 0.50
"""The flag thresholds of the module docstring (shares of the label explained)."""

EXISTS_AUC = 0.80
EXISTS_AUC_GAIN = 0.15
COMPLETE_AUC = 0.95
"""``later_row_exists`` also flags a classification where the number of later rows ranks a class at this ROC AUC
or more and this much above the number of earlier rows; complete at :data:`COMPLETE_AUC`."""

COMPLETE_RECORDS = 0.90
"""``later_row_records_label`` is complete when a next-row input explains this much of the label."""

COUNT_EDGES = (0, 1, 2, 4, 8, 16)
"""The bins of the number of later rows: 0, 1, 2-3, 4-7, 8-15, 16 or more."""


def time_values(values: pd.Series) -> np.ndarray:
    """A time column as sortable floats: dates as nanoseconds, an ordered category by its codes, text parsed as dates
    when it parses, else by its sorted order.
    """
    if isinstance(values.dtype, pd.CategoricalDtype):
        if values.cat.ordered:
            return values.cat.codes.to_numpy(dtype=float)
        values = values.astype(object)
    if pd.api.types.is_datetime64_any_dtype(values):
        return (
            values.dt.tz_localize(None).astype("int64").to_numpy(dtype=float)
            if values.dt.tz
            else (values.astype("int64").to_numpy(dtype=float))
        )
    if pd.api.types.is_numeric_dtype(values):
        return values.to_numpy(dtype=float)
    parsed = pd.to_datetime(values, errors="coerce", format="mixed")
    if parsed.notna().mean() > 0.99:
        return parsed.astype("int64").to_numpy(dtype=float)
    return pd.factorize(values, sort=True)[0].astype(float)


def periods(t: np.ndarray) -> np.ndarray:
    """The period of each row: its time value when the values hold :data:`PERIOD_ROWS` rows or more on median, else
    runs of :data:`RUN_ROWS` rows in time order.
    """
    codes, counts = np.unique(t, return_inverse=True, return_counts=True)[1:]
    if np.median(counts) >= PERIOD_ROWS:
        return codes
    out = np.empty(len(t), dtype=np.int64)
    out[np.argsort(t, kind="stable")] = np.arange(len(t)) // RUN_ROWS
    return out


def _combine(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """One code per pair of codes, kept below the number of rows."""
    return pd.factorize(a.astype(np.int64) * (int(b.max()) + 2) + b + 1)[0]


def key_stats(key: np.ndarray, period: np.ndarray) -> tuple[float, float]:
    """The share of rows that are distinct (period, key) pairs, and the share of rows whose key is in two periods
    or more.
    """
    pair = _combine(period, key)
    first = np.unique(pair, return_index=True)[1]
    unique = len(first) / len(key)
    periods_per_key = np.bincount(key[first], minlength=int(key.max()) + 1)
    recur = float((periods_per_key[key] >= 2).mean())
    return unique, recur


def rebuild_key(df: pd.DataFrame, columns: list[str], period: np.ndarray) -> dict:
    """The columns that act as a unit (module docstring), found by a beam search, with their uniqueness and recurrence.

    Returns ``{"columns": [...], "unique": u, "recur": r, "found": bool}``; ``found`` is False when no set of
    columns meets :data:`MIN_UNIQUE` and :data:`MIN_RECUR`.
    """
    n = len(df)
    codes, single = {}, {}
    for c in columns:
        code = pd.factorize(df[c], use_na_sentinel=False)[0]
        distinct = int(code.max()) + 1
        if distinct < 2 or distinct >= 0.99 * n:
            continue
        codes[c] = code
        single[c] = key_stats(code, period)
    recurring = [c for c, (_, r) in single.items() if r >= MIN_RECUR]
    pool = sorted(recurring, key=lambda c: -single[c][0] * single[c][1])[:KEY_POOL]
    best: dict = {"columns": [], "unique": 0.0, "recur": 0.0, "score": 0.0}
    beams: list[tuple[tuple[str, ...], np.ndarray | None]] = [((), None)]
    for _ in range(MAX_KEY_COLUMNS):
        tried: dict[frozenset, tuple] = {}
        for columns_so_far, key in beams:
            for c in pool:
                name = frozenset((*columns_so_far, c))
                if c in columns_so_far or name in tried:
                    continue
                trial = codes[c] if key is None else _combine(key, codes[c])
                unique, recur = key_stats(trial, period)
                tried[name] = ((*columns_so_far, c), trial, unique, recur)
        ranked = sorted(tried.values(), key=lambda step: -step[2] * step[3])[:KEY_BEAM]
        if not ranked or ranked[0][2] * ranked[0][3] < best["score"] + 0.01:
            break
        top = ranked[0]
        best = {"columns": list(top[0]), "unique": top[2], "recur": top[3], "score": top[2] * top[3]}
        if top[2] >= 0.999:
            break
        beams = [(step[0], step[1]) for step in ranked]
    best["found"] = best["unique"] >= MIN_UNIQUE and best["recur"] >= MIN_RECUR
    best.pop("score")
    return best


def against_chance(key: np.ndarray, t: np.ndarray, period: np.ndarray, rng: np.random.Generator) -> dict:
    """The key against the same key values shuffled over the rows: ``unique_chance``, the share of distinct
    (period, key) pairs the shuffle gives, and ``coherence``, one minus the median time to a row's next row of the
    same key over the shuffle's median. An entity holds one row per period where a shuffle does not (a station a day),
    or follows itself closely in time (a loan quarter after quarter); a coincidental key (a floor area, a coordinate
    that recurs) does neither.
    """
    shuffled = rng.permutation(key)
    unique_chance = key_stats(shuffled, period)[0]
    real, chance = successors(key, t)["next"], successors(shuffled, t)["next"]
    gap_real = t[real[real >= 0]] - t[real >= 0]
    gap_chance = t[chance[chance >= 0]] - t[chance >= 0]
    coherence = 0.0
    if len(gap_real) and len(gap_chance) and np.median(gap_chance) > 0:
        coherence = float(1 - np.median(gap_real) / np.median(gap_chance))
    return {"unique_chance": unique_chance, "coherence": coherence}


def successors(key: np.ndarray, t: np.ndarray) -> dict[str, np.ndarray]:
    """For each row, its unit's neighbours in time: ``next`` and ``previous``, the position of the first row with a
    later time and of a row at the latest earlier time (-1 when none), and ``later`` and ``earlier``, the number of
    the unit's rows later and earlier than it.
    """
    order = np.lexsort((t, key))
    k, ts = key[order], t[order]
    new_run = np.r_[True, (k[1:] != k[:-1]) | (ts[1:] != ts[:-1])]
    run = np.cumsum(new_run) - 1
    starts = np.flatnonzero(new_run)
    run_key = k[starts]
    same = run_key[1:] == run_key[:-1]
    next_start, prev_start = np.full(len(starts), -1), np.full(len(starts), -1)
    next_start[:-1][same] = starts[1:][same]
    prev_start[1:][same] = starts[:-1][same]
    unit_bounds = np.r_[np.flatnonzero(np.r_[True, k[1:] != k[:-1]]), len(k)]
    sizes = np.diff(unit_bounds)
    unit_begin, unit_end = np.repeat(unit_bounds[:-1], sizes), np.repeat(unit_bounds[1:], sizes)
    out = {}
    for name, neighbour in (("next", next_start[run]), ("previous", prev_start[run])):
        position = np.empty(len(k), dtype=np.int64)
        position[order] = np.where(neighbour >= 0, order[np.maximum(neighbour, 0)], -1)
        out[name] = position
    later = np.where(next_start[run] >= 0, unit_end - next_start[run], 0)
    earlier = starts[run] - unit_begin
    for name, sorted_values in (("later", later), ("earlier", earlier)):
        values = np.empty(len(k), dtype=np.int64)
        values[order] = sorted_values
        out[name] = values
    return out


def bins(values: pd.Series) -> np.ndarray:
    """A column as bin codes: a number in up to :data:`N_BINS` equal-count bins of at least :data:`MIN_BIN_ROWS` rows
    (tied values share a bin), a category by its levels with the levels of fewer than :data:`MIN_BIN_ROWS` rows
    pooled into one bin; missing is a bin of its own.
    """
    if pd.api.types.is_numeric_dtype(values) and not isinstance(values.dtype, pd.CategoricalDtype):
        x = values.to_numpy(dtype=float)
        code = np.full(len(x), -1)
        finite = np.isfinite(x)
        n = int(finite.sum())
        if n:
            share = (pd.Series(x[finite]).rank(method="average").to_numpy() - 0.5) / n
            n_bins = max(1, min(N_BINS, n // MIN_BIN_ROWS))
            code[finite] = np.minimum((share * n_bins).astype(int), n_bins - 1)
        return code
    code = pd.factorize(values.astype(object), use_na_sentinel=False)[0]
    counts = np.bincount(code)
    return np.where(counts[code] < MIN_BIN_ROWS, -2, code)


def association(y: np.ndarray, values: pd.Series, *, regression: bool) -> float:
    """The share of the label one column explains (``explained`` on its bins); for a regression on a number, the
    squared rank correlation when it is higher, which needs no bins and so reads a small window well.
    """
    share = explained(y, bins(values), regression=regression)
    if regression and pd.api.types.is_numeric_dtype(values) and not isinstance(values.dtype, pd.CategoricalDtype):
        x = values.to_numpy(dtype=float)
        ok = np.isfinite(x)
        if ok.sum() >= 2 * MIN_BIN_ROWS and np.ptp(x[ok]) > 0 and np.ptp(y[ok]) > 0:
            rho = np.corrcoef(pd.Series(x[ok]).rank(), pd.Series(y[ok]).rank())[0, 1]
            share = max(share, float(rho**2) * ok.mean())
    return share


def explained(y: np.ndarray, code: np.ndarray, *, regression: bool) -> float:
    """The share of the label a binned variable explains: eta squared for a regression, the share of the label's
    entropy for a classification (``y`` as class codes). Cells of fewer than :data:`MIN_BIN_ROWS` rows are pooled
    into one. 0 when the label does not vary.
    """
    if len(y) < 2 * MIN_BIN_ROWS:
        return 0.0
    group = pd.factorize(code)[0]
    counts = np.bincount(group)
    group = pd.factorize(np.where(counts[group] < MIN_BIN_ROWS, -1, group))[0]  # small cells pooled: no noise read
    if regression:
        total = float(((y - y.mean()) ** 2).sum())
        if total <= 0:
            return 0.0
        sums, counts = np.bincount(group, weights=y), np.bincount(group)
        between = float((sums**2 / counts).sum() - y.sum() ** 2 / len(y))
        return max(0.0, between / total)
    joint = pd.crosstab(group, y).to_numpy(dtype=float)
    p_y = joint.sum(axis=0) / len(y)
    h_y = -float((p_y[p_y > 0] * np.log(p_y[p_y > 0])).sum())
    if h_y <= 0:
        return 0.0
    p = joint / len(y)
    p_g = p.sum(axis=1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        h_cond = -np.nansum(np.where(p > 0, p * np.log(p / p_g), 0.0))
    return max(0.0, 1 - h_cond / h_y)


def _count_bins(counts: np.ndarray) -> np.ndarray:
    return np.searchsorted(np.asarray(COUNT_EDGES), counts, side="right")


def _gap_bins(gap: np.ndarray) -> np.ndarray:
    """The time to the next row in equal-count bins, ``-1`` for a row without one."""
    out = np.full(len(gap), -1)
    has = np.isfinite(gap)
    if has.any():
        out[has] = bins(pd.Series(gap[has]))
    return out


def _weighted(values: list[tuple[float, int]]) -> float:
    total = sum(w for _, w in values)
    return float(sum(v * w for v, w in values) / total) if total else 0.0


def _key_codes(df: pd.DataFrame, columns: list[str]) -> np.ndarray:
    """One code per distinct combination of ``columns``, missing values included."""
    return pd.factorize(pd.MultiIndex.from_frame(df[columns].astype(object)), use_na_sentinel=False)[0]


def find_unit(
    df: pd.DataFrame, skip: tuple[str, ...], unit: list[str] | tuple[str, ...], t: np.ndarray, rng: np.random.Generator
) -> tuple[np.ndarray | None, dict]:
    """The unit of each row as codes (None when there is none) and how it was found: the declared ``unit`` columns,
    else a key rebuilt from the columns not in ``skip`` that beats chance (module docstring).
    """
    period = periods(t)
    if unit:
        key = _key_codes(df, list(unit))
        unique, recur = key_stats(key, period)
        return key, {"columns": list(unit), "declared": True, "found": True, "unique": unique, "recur": recur}
    rows = np.arange(len(df))
    if len(df) > MAX_KEY_ROWS:
        rows = np.sort(rng.choice(len(df), MAX_KEY_ROWS, replace=False))
    info = rebuild_key(df.iloc[rows], [c for c in df.columns if c not in skip], period[rows]) | {"declared": False}
    if not info["found"]:
        return None, info
    key = _key_codes(df, info["columns"])
    info |= against_chance(key, t, period, rng)
    named = any(ID_NAME.search(str(c)) for c in info["columns"])
    entity = info["unique"] - info["unique_chance"] >= MIN_UNIQUE_EXCESS
    if named or entity or info["coherence"] >= MIN_COHERENCE:
        return key, info
    return None, info | {"found": False}


def _auc(score: np.ndarray, positive: np.ndarray) -> float:
    """ROC AUC of ``score`` for ``positive``, read in its better direction (0.5 when one side is empty)."""
    n_pos = int(positive.sum())
    n_neg = len(positive) - n_pos
    if not n_pos or not n_neg:
        return 0.5
    ranks = pd.Series(score).rank().to_numpy()
    auc = (ranks[positive].sum() - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)
    return float(max(auc, 1 - auc))


def _best_class_auc(score: np.ndarray, y: np.ndarray) -> float:
    """The highest one-against-the-rest ROC AUC of ``score`` over the classes with at least 5 rows."""
    classes, counts = np.unique(y, return_counts=True)
    return max((_auc(score, y == c) for c, n in zip(classes, counts, strict=True) if n >= 5), default=0.5)


def _existence(
    y: np.ndarray, rows: np.ndarray, t: np.ndarray, nb: dict, window: np.ndarray, *, regression: bool
) -> dict:
    """What the number of the unit's later rows and the time to its next row add to the same readings of its earlier
    rows (``count``, ``gap``): the earlier rows are history, the baseline a deployed model may read. For a
    classification also the ROC AUC with which the number of later rows ranks one class against the rest (``auc``),
    beside the same for the number of earlier rows (``history_auc``): an event that ends a unit's rows is rare among
    the rows that have a later one. ``window`` (the test window of each row) joins the baseline, so a block of
    several windows does not read the label's shift between them as signal.
    """
    nxt, prv = nb["next"][rows], nb["previous"][rows]
    gap = np.where(nxt >= 0, t[np.maximum(nxt, 0)] - t[rows], np.nan)
    gap_before = np.where(prv >= 0, t[rows] - t[np.maximum(prv, 0)], np.nan)
    history_count = _combine(window, _count_bins(nb["earlier"][rows]))
    history_gap = _combine(window, _gap_bins(gap_before))
    count = explained(y, _combine(history_count, _count_bins(nb["later"][rows])), regression=regression)
    count -= explained(y, history_count, regression=regression)
    gap_share = explained(y, _combine(history_gap, _gap_bins(gap)), regression=regression)
    gap_share -= explained(y, history_gap, regression=regression)
    out = {"count": count, "gap": gap_share}
    if not regression:
        out["auc"] = _best_class_auc(nb["later"][rows].astype(float), y)
        out["history_auc"] = _best_class_auc(nb["earlier"][rows].astype(float), y)
    return out


def _records(own_by: dict, next_by: dict) -> dict | None:
    """The next-row input that explains most of the label, set against the row's own inputs."""
    own = {c: _weighted(v) for c, v in own_by.items()}
    following = {c: _weighted(v) for c, v in next_by.items()}
    if not following:
        return None
    best = max(following, key=following.get)
    return {
        "column": best,
        "next": following[best],
        "own_same_column": own[best],
        "own_best": max(own.values()),
        "own_best_column": max(own, key=own.get),
        "top_next": sorted(((c, round(v, 4)) for c, v in following.items()), key=lambda cv: -cv[1])[:5],
    }


def _block_readings(
    df: pd.DataFrame,
    blocks: list[tuple[np.ndarray, np.ndarray]],
    y_all: np.ndarray,
    t: np.ndarray,
    nb: dict,
    features: list[str],
    regression: bool,  # noqa: FBT001 - one internal caller
) -> dict:
    """The existence and record readings of the module docstring, within each block of test rows (a window, or
    neighbouring small windows joined to :data:`BLOCK_ROWS` rows; each block's rows with their window) and averaged
    over the blocks by their rows.
    """
    exists, gaps, aucs, history_aucs, own_by, next_by = [], [], [], [], {}, {}
    for rows, window in blocks:
        reading = _existence(y_all[rows], rows, t, nb, window, regression=regression)
        exists.append((reading["count"], len(rows)))
        gaps.append((reading["gap"], len(rows)))
        if not regression:
            aucs.append((reading["auc"], len(rows)))
            history_aucs.append((reading["history_auc"], len(rows)))
        has = nb["next"][rows] >= 0
        if has.sum() < 2 * MIN_BIN_ROWS:
            continue
        own_rows, next_rows = rows[has], nb["next"][rows][has]
        y_has = y_all[own_rows]
        for c in features:
            column = df[c]
            own_by.setdefault(c, []).append(
                (association(y_has, column.iloc[own_rows], regression=regression), len(own_rows))
            )
            next_by.setdefault(c, []).append(
                (association(y_has, column.iloc[next_rows], regression=regression), len(own_rows))
            )
    out = {"blocks": len(blocks), "exists_count": _weighted(exists), "exists_gap": _weighted(gaps)}
    if aucs:
        out["exists_auc"], out["history_auc"] = _weighted(aucs), _weighted(history_aucs)
    if (records := _records(own_by, next_by)) is not None:
        out["records"] = records
    return out


def check_frame(
    df: pd.DataFrame,
    target: str,
    problem_type: str,
    time_on: str,
    windows: list[np.ndarray],
    *,
    unit: list[str] | tuple[str, ...] = (),
    feature_cols: list[str] | tuple[str, ...] | None = None,
    seed: int = 0,
) -> dict:
    """Run the probe of the module docstring on one frame and return its numbers.

    Args:
        df: The shipped frame, every row of it (the rows after a window included).
        target: The target column.
        problem_type: ``"regression"``, or a classification type.
        time_on: The column that orders the rows in time.
        windows: The test rows of each window, as positions into ``df``.
        unit: The declared unit columns (the task's group columns); without them a key is rebuilt.
        feature_cols: The model inputs read on the next row; default every column but the target, the time and the
            unit columns.
        seed: The seed of the row draws.
    """
    rng = np.random.default_rng(seed)
    regression = problem_type == "regression"
    t = time_values(df[time_on])
    key, key_info = find_unit(df, (target, time_on), unit, t, rng)
    result: dict = {"rows": len(df), "windows": len(windows), "unit": key_info}
    if key is None:
        return result | {"affected": 0.0, "flags": [], "note": "no unit: no key recurs across periods as an entity"}

    nb = successors(key, t)
    labels = df[target]
    y_all = labels.to_numpy(dtype=float) if regression else pd.factorize(labels, sort=True)[0]
    features = list(feature_cols) if feature_cols is not None else list(df.columns)
    features = [c for c in features if c not in (target, time_on, *key_info["columns"])]

    per_window, blocks = [], [[]]
    totals = np.zeros(3, dtype=np.int64)  # test rows, with a later row, with the next row in the same window
    member = np.zeros(len(df), dtype=bool)
    for w, window in enumerate(windows):
        rows = np.asarray(window)
        member[:] = False
        member[rows] = True
        if len(rows) > MAX_TEST_ROWS:
            rows = np.sort(rng.choice(rows, MAX_TEST_ROWS, replace=False))
        has = nb["next"][rows] >= 0
        same = has & member[np.maximum(nb["next"][rows], 0)]
        totals += [len(rows), int(has.sum()), int(same.sum())]
        per_window.append(
            {"window": w, "rows": len(rows), "affected": float(has.mean()), "same_window": float(same.mean())}
        )
        if has.mean() >= 0.01:  # a window with no later rows (the newest) reads nothing
            blocks[-1].append((rows, np.full(len(rows), w)))
            if sum(len(r) for r, _ in blocks[-1]) >= BLOCK_ROWS:
                blocks.append([])
    joined = [(np.concatenate([r for r, _ in b]), np.concatenate([w for _, w in b])) for b in blocks if b]
    readings = _block_readings(df, joined, y_all, t, nb, features, regression)
    result |= {
        "affected": totals[1] / totals[0] if totals[0] else 0.0,
        "same_window": totals[2] / totals[0] if totals[0] else 0.0,
        "per_window": per_window,
    }
    result |= readings
    result["flags"], result["severity"] = _flags(result)
    return result


def _flags(r: dict) -> tuple[list[str], str]:
    """The flags of the module docstring and the strongest severity: ``complete``, ``partial`` or ``none``."""
    flags, severity = [], "none"
    if r["affected"] < 0.01:
        return flags, severity
    exists = max(r["exists_count"], r["exists_gap"])
    auc, history = r.get("exists_auc", 0.5), r.get("history_auc", 0.5)
    ranks = auc >= EXISTS_AUC and auc - history >= EXISTS_AUC_GAIN
    if exists >= EXISTS_FLAG or ranks:
        flags.append("later_row_exists")
        severity = "complete" if exists >= COMPLETE or (ranks and auc >= COMPLETE_AUC) else "partial"
    rec = r.get("records")
    if rec and rec["next"] >= RECORDS_FLAG and rec["next"] - rec["own_best"] >= RECORDS_GAIN:
        flags.append("later_row_records_label")
        if rec["next"] >= COMPLETE_RECORDS:
            severity = "complete"
        elif severity == "none":
            severity = "partial"
    return flags, severity


# On a dataset: `data-foundry probe later-rows`


def test_windows(splits: dict) -> list[np.ndarray]:
    """The distinct test windows of the shipped splits, as row positions."""
    seen, out = set(), []
    for folds in splits.values():
        for _, test in folds.values():
            rows = np.asarray(test)
            sig = (len(rows), int(rows.min()) if len(rows) else -1, int(rows.max()) if len(rows) else -1)
            if sig not in seen:
                seen.add(sig)
                out.append(rows)
    return out


def probe(name: str, root: Path, args: argparse.Namespace) -> dict:
    """Run ``check_frame`` on one dataset's shipped frame (with ``--built`` the built container); a task that is not
    temporal, or has one test window, is skipped.
    """
    started = time.time()
    # a check of the frame itself (a unit's rows after a window): every row, also of a version with a row budget
    data = inputs.load(name, root, built=args.built, row_budget=False).sample_features(inputs.feature_cap(args))
    result: dict = {"name": name, "origin": data.origin, "regime": data.regime}
    if data.feature_sample is not None:
        result["feature_sample"] = data.feature_sample.as_dict()
    result |= inputs.row_sample_fields(data)
    if data.regime != "temporal_non_iid" or not data.time_on:
        return result | {"skipped": "not a temporal split", "flags": []}
    windows = test_windows(data.splits)
    if len(windows) < 2:
        return result | {"skipped": "one test window", "flags": []}
    result |= check_frame(
        data.df,
        data.target,
        data.problem_type,
        data.time_on,
        windows,
        unit=data.group_cols,
        feature_cols=data.features,
    )
    result["seconds"] = round(time.time() - started)
    return result


def render(r: dict) -> str:
    """One line per dataset."""
    if "skipped" in r:
        return f"{r['name']}: skipped ({r['skipped']})"
    unit = r["unit"]
    kind = "declared" if unit.get("declared") else "rebuilt"
    head = f"{r['name']} ({r['rows']:,} rows, {r['windows']} windows)"
    sample = f"; {inputs.FeatureSample(**r['feature_sample']).line()}" if r.get("feature_sample") else ""
    if not unit["found"]:
        best = f"best key {unit['columns']}, unique {unit['unique']:.2f}, recur {unit['recur']:.2f}"
        return f"{head}: no unit ({best}){sample}"
    parts = [
        f"unit {kind} {unit['columns']} (unique {unit['unique']:.2f}, recur {unit['recur']:.2f})",
        f"test rows with a later row {r['affected']:.1%} (in the same window {r['same_window']:.1%})",
        f"later-row count explains {r['exists_count']:.3f}, gap {r['exists_gap']:.3f}"
        + (
            f", ranks a class at ROC AUC {r['exists_auc']:.3f} (earlier rows {r['history_auc']:.3f})"
            if "exists_auc" in r
            else ""
        ),
    ]
    if rec := r.get("records"):
        parts.append(
            f"next row's {rec['column']} explains {rec['next']:.3f} (own {rec['own_same_column']:.3f}; best own "
            f"{rec['own_best_column']} {rec['own_best']:.3f})"
        )
    return f"{head}: " + "; ".join(parts) + f"; flags {r['flags'] or 'none'} ({r['severity']}){sample}"


def summary(results: list[dict]) -> str:
    """``summary.md``: the flagged datasets first, then the line of each dataset."""
    flagged = [r for r in results if r.get("flags")]
    lines = [f"# Later rows: {len(flagged)} of {len(results)} datasets flagged", ""]
    lines += [f"- {render(r)}" for r in flagged]
    lines += ["", "## Every dataset", ""]
    lines += [f"- {render(r)}" if "error" not in r else f"- {r['name']}: error {r['error']}" for r in results]
    return "\n".join(lines) + "\n"
