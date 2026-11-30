"""The v2 split protocol: how every v2 dataset is split.

* IID and grouped data get repeated 3-fold cross-validation on the full frame. The number of repeats follows the
  size of the train side in units: the groups of ``per_group`` labels, else the scored units (the metric's ``group``
  input) when all rows of each are in one group of the split, else the rows
  (:func:`~data_foundry.checks.protocol.recommended_dimensions`): 20, 10, 3 or 1, at any size of the frame, so every
  IID or grouped task has at least 3 splits. A grouped task whose few groups are each a deployment declares leave one
  group out instead (:class:`GroupedSplits`).
* Temporal data gets at least 3 expanding windows (:class:`TemporalSplits`).
* Data Foundry sets no row budget: by default the splits use the full frame and no side is capped. A collection sets
  one (``row_budget = RowBudget(train=..., test=...)`` in a ``collection.py`` next to the dataset folders,
  :class:`~data_foundry.schema.RowBudget`), and a sub-sampled version named after its train budget (``<name>_1m``)
  gets it by that name; the container records it (``experiment_metadata.row_budget``).
  TabArena v0.2 sub-samples its larger datasets to ``RowBudget(train=1_000_000, test=500_000)``.
* A budget applies after the split. The folds or windows are drawn on the full frame, then each test side keeps at
  most ``test`` rows: :func:`fit_splits_to_budget` for IID and grouped data (rows stratified, or whole groups; the
  test rows over the cap train in their fold), :func:`sample_temporal_splits` for temporal data (rows, or whole time
  values with ``TemporalSplits(sample_by="time")``, for data whose rows at one time form a cross-section; the frame
  keeps only the rows some split uses). The train sides keep every row available to them: a benchmark sub-samples
  each to ``train`` rows before a fit (:func:`subsample_train`), as the container's ``train_sampling`` says.

The protocol's numbers (the folds, the repeats by size, the least number of windows) and the checks that hold a
container to them and to its row budget are in :mod:`data_foundry.checks.protocol`, so the bundle checks reach them
without this package.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Literal

import numpy as np
import pandas as pd

from data_foundry.checks.protocol import N_FOLDS
from data_foundry.sampling import (
    SPLIT_RANDOM_STATE,
    STEPS_PER_YEAR,
    _first_in_order,
    _first_values_in_order,
    _sample_positions,
    _sampling_columns,
)
from data_foundry.schema import DatasetDefinitionError, RowBudget, TimeOf, TimeUnit, as_column_list
from data_foundry.utils.optional import import_build_dependency

if TYPE_CHECKING:
    from collections.abc import Callable


Splits = dict[int, dict[int, tuple[list[int], list[int]]]]
"""Outer splits: ``{repeat: {fold: (train_positions, test_positions)}}``."""


TemporalUnit = Literal["days", "weeks", "months", "years", "unique", "rows"]
"""How :class:`TemporalSplits` measures a test window.

* ``"days"`` / ``"weeks"``: calendar days (windows end on day boundaries).
* ``"months"`` / ``"years"``: calendar months / years (windows end on month / year starts).
* ``"unique"``: distinct values of the time column (dates, years, or a numeric time index).
* ``"rows"``: rows in time order (for a time index that is only a row order).
"""

_CALENDAR_UNITS = ("days", "weeks", "months", "years")

GapUnit = Literal["minutes", "hours", "days", "weeks", "months", "years"]
"""The unit of a calendar window's gap when it differs from the window's (``TemporalSplits(gap_unit=...)``)."""

_GAP_UNITS = ("minutes", "hours", *_CALENDAR_UNITS)


LabelKnownBy = Literal["window_start", "train_end"]
"""By when a training row's label must be known (``Temporal(label_known_by=...)``).

* ``"window_start"``: before the test window starts (the default). The gap cuts only the time key: it is the label's
  delay, so the newest training rows are not only the fast ones (SPLIT-10).
* ``"train_end"``: before the end of training, the window's start minus the gap. The gap is a data snapshot taken
  before the window (a nightly refit that is extracted, trained and rolled out), after which nothing is known, neither
  new rows nor new labels.
"""


SampleBy = Literal["rows", "time"]
"""What a temporal version's per-window sampling to its ``row_budget`` draws (``TemporalSplits(sample_by=...)``).

* ``"rows"``: rows, in one random order of the frame (the default).
* ``"time"``: whole values of the time column, in one random order of the values; every row of a drawn value is kept.
"""


def leave_one_group_out_splits(df: pd.DataFrame, group_on: str | list[str]) -> tuple[Splits, list[Any]]:
    """One repeat, one fold per group of ``group_on``: fold i tests on the i-th group and trains on all others.

    ``group_on`` is one column, or a list that holds one. The groups come in the order of the column's categories (a
    categorical or ordinal column: heart_disease's hospitals, online_shoppers' months), else sorted. Returns the
    splits and the groups in fold order.
    """
    columns = as_column_list(group_on)
    if len(columns) != 1:
        msg = f"Leave one group out holds out the groups of one column, not {columns}."
        raise ValueError(msg)
    (column,) = columns
    _require_range_index(df)
    _require_group_keys(df, column)
    values = df[column]
    if isinstance(values.dtype, pd.CategoricalDtype):
        present = set(values.dropna().unique())
        groups = [c for c in values.cat.categories if c in present]
    else:
        groups = sorted(values.dropna().unique())
    keys = values.to_numpy()
    folds = {i: (np.flatnonzero(keys != g).tolist(), np.flatnonzero(keys == g).tolist()) for i, g in enumerate(groups)}
    return {0: folds}, groups


GroupedSplitKind = Literal["leave_one_group_out"]
"""How :class:`GroupedSplits` holds out the groups.

* ``"leave_one_group_out"``: one repeat, fold i tests on the i-th group of ``grouping.on`` and trains on all the
  others (:func:`leave_one_group_out_splits`).
"""


@dataclass(frozen=True)
class GroupedSplits:
    """How a grouped task's splits hold out its groups, when the protocol's repeated 3-fold cross-validation does not
    fit; the grouped counterpart of :class:`TemporalSplits`.

    Declared as ``grouped_splits = GroupedSplits(kind="leave_one_group_out")`` beside ``grouping`` in ``dataset.py``,
    for a task whose few groups are each a deployment (heart_disease's three hospitals, online_shoppers' seven
    months): repeats would draw the same folds again, so the protocol's split checks accept the one repeat.

    Attributes:
        kind: ``"leave_one_group_out"`` (:data:`GroupedSplitKind`): one repeat, one fold per group, in the order of
            the group column's categories, else sorted.
    """

    kind: GroupedSplitKind

    def __post_init__(self) -> None:
        if self.kind != "leave_one_group_out":
            msg = f"GroupedSplits.kind={self.kind!r} is not one of ('leave_one_group_out',)."
            raise ValueError(msg)

    def splits(self, df: pd.DataFrame, group_on: str | list[str]) -> tuple[Splits, list[Any]]:
        """The splits on ``df`` and the groups in fold order."""
        return leave_one_group_out_splits(df, group_on)

    @staticmethod
    def describe(group_on: str | list[str], groups: list[Any]) -> str:
        """The generated description of the splits."""
        (column,) = as_column_list(group_on)
        return (
            f"Leave one group out: one repeat of {len(groups)} folds, fold i testing the i-th group of `{column}` "
            f"({', '.join(str(g) for g in groups)}) and training on all the others."
        )


# --- cross-validation -----------------------------------------------------------------------------------------


def iid_splits(
    df: pd.DataFrame,
    *,
    n_repeats: int,
    n_folds: int = N_FOLDS,
    stratify_on: str | None = None,
    random_state: int = SPLIT_RANDOM_STATE,
) -> Splits:
    """Repeated (stratified) k-fold cross-validation over the rows of ``df``."""
    model_selection = import_build_dependency("sklearn.model_selection")

    _require_range_index(df)
    y = df[stratify_on] if stratify_on is not None else None
    splitter_cls = model_selection.RepeatedStratifiedKFold if y is not None else model_selection.RepeatedKFold
    splitter = splitter_cls(n_splits=n_folds, n_repeats=n_repeats, random_state=random_state)
    splits: Splits = {}
    for i, (train, test) in enumerate(splitter.split(df, y)):
        splits.setdefault(i // n_folds, {})[i % n_folds] = (train.tolist(), test.tolist())
    return splits


def grouped_splits(
    df: pd.DataFrame,
    *,
    n_repeats: int,
    group_on: str | list[str],
    group_labels: str | None,
    n_folds: int = N_FOLDS,
    stratify_on: str | None = None,
    random_state: int = SPLIT_RANDOM_STATE,
) -> Splits:
    """Repeated k-fold cross-validation that keeps every group of ``group_on`` on one side (several columns: every
    combination of their values is a group).

    With ``group_labels="per_group"`` (one label per group) the folds are drawn over the groups, one row per
    group, as :func:`iid_splits` would draw them over rows; group sizes are ignored. Otherwise
    ``(Stratified)GroupKFold`` with ``shuffle=True`` and seed ``random_state + repeat`` (shuffled groups in about equal
    numbers per fold; the folds of the current datasets are within 5% of equal rows).

    Every row needs its group: a missing value in a column of ``group_on`` raises, since such a row would otherwise
    be dropped, break the splitter, or join one group with every other row whose key is missing.
    """
    _require_range_index(df)
    _require_group_keys(df, group_on)
    df, group_on = _sampling_columns(df, group_on, stratify_on)
    if group_labels == "per_group":
        return _per_group_splits(df, n_repeats, n_folds, group_on, stratify_on, random_state)
    return _per_sample_splits(df, n_repeats, n_folds, group_on, stratify_on, random_state)


def _require_group_keys(df: pd.DataFrame, group_on: str | list[str]) -> None:
    """Raise when a column of ``group_on`` has missing values: grouped splits need the group of every row."""
    missing = {column: int(df[column].isna().sum()) for column in as_column_list(group_on)}
    missing = {column: n for column, n in missing.items() if n}
    if missing:
        where = ", ".join(f"`{column}` on {n:,} row(s)" for column, n in missing.items())
        msg = (
            f"Grouped splits need a group key on every row, but it is missing: {where}. Fill the key from the source, "
            "give each such row a group of its own, or drop the rows in the definition."
        )
        raise ValueError(msg)


def _per_group_splits(
    df: pd.DataFrame, n_repeats: int, n_folds: int, group_on: str, stratify_on: str | None, random_state: int
) -> Splits:
    codes, _ = pd.factorize(df[group_on])  # groups in order of first appearance (no key is missing: checked before)
    in_group = np.flatnonzero(codes >= 0)
    order = in_group[np.argsort(codes[in_group], kind="stable")]  # the rows group by group, each group in row order
    group_of = codes[order]
    sizes = np.bincount(group_of)
    starts = np.cumsum(sizes) - sizes  # the first row of each group in `order`
    groups = pd.DataFrame({"group": range(len(starts))})
    if stratify_on is not None:
        values = df[stratify_on].iloc[order].reset_index(drop=True)
        if values.groupby(group_of, sort=False).nunique(dropna=False).max() > 1:
            msg = f"group_labels='per_group', but a group of `{group_on}` has several values of `{stratify_on}`."
            raise ValueError(msg)
        groups["label"] = values.iloc[starts].to_list()
    group_folds = iid_splits(
        groups,
        n_repeats=n_repeats,
        n_folds=n_folds,
        stratify_on="label" if stratify_on is not None else None,
        random_state=random_state,
    )

    def rows_of(group_positions: list[int]) -> list[int]:
        chosen = np.zeros(len(starts), dtype=bool)
        chosen[group_positions] = True
        return order[chosen[group_of]].tolist()  # group by group, as the sorted group positions come

    return {
        repeat: {fold: (rows_of(train), rows_of(test)) for fold, (train, test) in folds.items()}
        for repeat, folds in group_folds.items()
    }


def _per_sample_splits(
    df: pd.DataFrame, n_repeats: int, n_folds: int, group_on: str, stratify_on: str | None, random_state: int
) -> Splits:
    model_selection = import_build_dependency("sklearn.model_selection")
    multiclass = import_build_dependency("sklearn.utils.multiclass")

    y = df[stratify_on] if stratify_on is not None else None
    if y is not None and multiclass.type_of_target(y) not in ("binary", "multiclass"):
        msg = f"Stratified grouped splits need a binary or multiclass `{stratify_on}`; cast it to `category`."
        raise ValueError(msg)
    splitter_cls = model_selection.StratifiedGroupKFold if y is not None else model_selection.GroupKFold
    splits: Splits = {}
    for repeat in range(n_repeats):
        splitter = splitter_cls(n_splits=n_folds, shuffle=True, random_state=random_state + repeat)
        for fold, (train, test) in enumerate(splitter.split(df, y, groups=df[group_on])):
            splits.setdefault(repeat, {})[fold] = (train.tolist(), test.tolist())
    return splits


# --- temporal windows -----------------------------------------------------------------------------------------


@dataclass(frozen=True)
class TemporalSplits:
    """Declarative expanding-window temporal splits (see :func:`temporal_window_splits`).

    Test windows walk back from the newest data, train is every earlier row, and split 0 is the newest
    window. Use at least 3 windows. Examples from the collection::

        TemporalSplits(window=5, unit="days", n_windows=5)                    # the last 5 x 5 days
        TemporalSplits(window=42, unit="days", n_windows=3, gap=1)            # 6-week windows, 1-day gap
        TemporalSplits(window=1, unit="years", cutoffs=(2023, 2024, 2025))     # one calendar year each
        TemporalSplits(window=None, unit="unique", n_windows=9, min_train_fraction=0.5)
        TemporalSplits(window=7, unit="days", n_windows=3)                    # 3 weekly windows
        TemporalSplits(window=91, unit="days", n_windows=3, gap=15, gap_unit="minutes", sample_by="time")
        TemporalSplits(window=None, unit="years", cutoffs=("2019-01-01", "2018-01-01", "2017-01-01"))
        TemporalSplits(window=None, unit="years", cutoffs=(("2019-01-01", None), ("2016-01-01", "2017-01-01")))

    ``window=None`` with ``cutoffs``: windows of unequal length, each running from its start to the next start, the
    newest to the end of the data (sdss_17's calendar years with 2019 and 2020 merged; bank_marketing's starts on a
    file order). With a calendar ``unit`` each cutoff may instead be a ``(start, end)`` pair, a window that ends where
    it says (``None``: the end of the data), so the windows may leave periods between them untested
    (sdss_dr17_star_galaxy_quasar_1m's targeting eras). A window of fixed length is the prediction horizon
    (:attr:`horizon`): ``window`` ``unit`` for a calendar unit, ``window`` steps for ``unit="rows"``.

    ``gap`` counts in ``unit`` unless ``gap_unit`` names another unit: a calendar window can leave a gap of minutes
    or hours (``gap=15, gap_unit="minutes"``, for a label known 16 minutes after its row). ``gap_unit`` needs a
    calendar ``unit`` and a gap.

    ``sample_by`` matters only in a version with a ``row_budget``: its test windows over the budget are sampled
    (:func:`sample_temporal_splits`), and a benchmark sub-samples its train sides (:func:`subsample_train`).
    ``"rows"`` (default) draws rows, ``"time"`` whole values of the time column, so every row of a drawn time value is
    kept or dropped together. Use ``"time"`` when the rows at one time form a cross-section the target or the features
    are relative to (the 14 coins of a minute). It does not stratify.
    """

    window: int | None = 1
    unit: TemporalUnit = "days"
    n_windows: int | None = None
    step: int | None = None
    gap: int = 0
    cutoffs: tuple | None = None
    min_train_fraction: float | None = None
    gap_unit: GapUnit | None = None
    sample_by: SampleBy = "rows"

    def __post_init__(self) -> None:
        problems = []
        if self.unit not in (*_CALENDAR_UNITS, "unique", "rows"):
            problems.append(f"unit={self.unit!r} is not one of {(*_CALENDAR_UNITS, 'unique', 'rows')}")
        for name in ("window", "step", "n_windows"):
            value = getattr(self, name)
            if value is not None and (not isinstance(value, int) or value <= 0):
                problems.append(f"{name}={value!r} must be a positive integer")
        if not isinstance(self.gap, int) or self.gap < 0:
            problems.append(f"gap={self.gap!r} must be a non-negative integer")
        problems += self._gap_unit_and_sampling_problems()
        if self.min_train_fraction is not None and not 0 < self.min_train_fraction < 1:
            problems.append(f"min_train_fraction={self.min_train_fraction!r} must lie between 0 and 1")
        if self.cutoffs is not None and (self.n_windows is not None or self.step is not None):
            problems.append("cutoffs fix the windows, so n_windows and step would be ignored")
        problems += self._cutoff_pair_problems()
        if self.cutoffs is None and self.n_windows is None and self.min_train_fraction is None:
            problems.append(
                "set n_windows, cutoffs or min_train_fraction: otherwise the windows walk back to the start"
            )
        if problems:
            raise ValueError("TemporalSplits: " + "; ".join(problems) + ".")

    def _cutoff_pair_problems(self) -> list[str]:
        pairs = [isinstance(c, tuple) for c in self.cutoffs or ()]
        if not any(pairs):
            return []
        if not all(pairs) or any(len(c) != 2 for c in self.cutoffs):
            return ["cutoffs are all starts or all (start, end) pairs"]
        problems = []
        if self.window is not None:
            problems.append("(start, end) cutoffs set their own lengths, so window must be None")
        if self.unit not in _CALENDAR_UNITS:
            problems.append(f"(start, end) cutoffs need a calendar unit {_CALENDAR_UNITS}, not unit={self.unit!r}")
        return problems

    def _gap_unit_and_sampling_problems(self) -> list[str]:
        problems = []
        if self.gap_unit is not None:
            if self.gap_unit not in _GAP_UNITS:
                problems.append(f"gap_unit={self.gap_unit!r} is not one of {_GAP_UNITS}")
            if self.unit not in _CALENDAR_UNITS:
                problems.append(f"gap_unit needs a calendar unit {_CALENDAR_UNITS}, not unit={self.unit!r}")
            if not self.gap:
                problems.append("gap_unit is set, but there is no gap (gap=0)")
        if self.sample_by not in ("rows", "time"):
            problems.append(f"sample_by={self.sample_by!r} is not one of ('rows', 'time')")
        return problems

    def bounds(self, df: pd.DataFrame, time_on: str) -> list[WindowBounds]:
        """The windows on ``df`` (sorted by ``time_on``) as position ranges, newest first (:func:`window_bounds`)."""
        return window_bounds(
            df,
            time_on=time_on,
            window=self.window,
            unit=self.unit,
            n_windows=self.n_windows,
            step=self.step,
            gap=self.gap,
            gap_unit=self.gap_unit,
            cutoffs=list(self.cutoffs) if self.cutoffs is not None else None,
            min_train_fraction=self.min_train_fraction,
        )

    def splits(self, df: pd.DataFrame, time_on: str) -> Splits:
        """Build the splits for ``df`` (sorted by ``time_on``)."""
        return {
            i: {0: (list(range(b.train_stop)), list(range(b.test_start, b.test_stop)))}
            for i, b in enumerate(self.bounds(df, time_on))
        }

    def describe(self, n_built: int, *, derived_window: int | None = None) -> str:
        """The generated description of these windows (``derived_window``: the length ``window=None`` resolved to)."""
        unit = {"unique": "time values", "rows": "rows"}.get(self.unit, self.unit)
        window = self.window if self.window is not None else derived_window
        if window is not None:
            size = f" of {window} {unit[:-1] if window == 1 else unit}"
        else:
            size = ", each from its start to the next start, the newest to the end of the data"
        if self.cutoffs is not None and isinstance(self.cutoffs[0], tuple):
            size = ""
            where = " (" + ", ".join(_pair_text(c) for c in sorted(self.cutoffs, key=_cutoff_start, reverse=True)) + ")"
        elif self.cutoffs is not None:
            starts = ", ".join(time_text(c) for c in sorted(self.cutoffs, reverse=True))
            where = f", starting at {starts}" if window is not None else f" (starts: {starts})"
        else:
            where = ", walking back from the newest data"
        text = f"Expanding-window temporal splits: {n_built} test window(s){size}{where}, newest first"
        if self.step is not None and self.window is not None and self.step != self.window:
            text += f", moving by {self.step} {unit}"
        text += "; train is all earlier data"
        if self.gap:
            text += f" up to a gap of {self.gap} {self.gap_unit or unit}"
        return text + "."

    @property
    def horizon(self) -> tuple[int, str] | None:
        """``(time_horizon, time_horizon_unit)`` set by a fixed-length window, else None.

        A calendar window gives ``(window, unit)`` and a row window ``(window, "steps")``. ``unit="unique"`` gives
        None: a window of distinct time values has no unit (the values may be days, years or an index), and neither
        has ``window=None`` (windows of their own lengths).
        """
        if self.window is None:
            return None
        if self.unit in _CALENDAR_UNITS:
            return self.window, self.unit
        if self.unit == "rows":
            return self.window, "steps"
        return None

    @property
    def gap_length(self) -> tuple[int, str] | None:
        """``(time_gap, time_gap_unit)`` of a gap in a calendar unit (``gap_unit``, else ``unit``) or in rows, else
        None.

        No gap gives None, and so does ``unit="unique"``: a gap of distinct time values has no unit, so the
        definition declares it on :class:`Temporal`.
        """
        if not self.gap:
            return None
        if self.unit in _CALENDAR_UNITS:
            return self.gap, self.gap_unit or self.unit
        if self.unit == "rows":
            return self.gap, "steps"
        return None


HorizonUnit = Literal["steps", "days", "weeks", "months", "years"]


@dataclass(frozen=True)
class Temporal:
    """The temporal regime of a v2 definition: the time column, the test windows and the prediction horizon.

    Declared as ``temporal = Temporal(...)`` in ``dataset.py``. Examples from the collection::

        Temporal(on="date", splits=TemporalSplits(window=1, unit="months", n_windows=3))      # horizon: 1 month
        Temporal(on="t", splits=TemporalSplits(window=320, unit="rows", n_windows=9))         # horizon: 320 steps
        Temporal(on="Year", splits=TemporalSplits(unit="unique", n_windows=3), horizon=1, horizon_unit="years")
        Temporal(on="arrival_date", horizon=3, horizon_unit="months")                           # `_make_splits`
        Temporal(on="cohort", splits=TemporalSplits(unit="unique", n_windows=9, gap=5), horizon=1,
                 horizon_unit="years", gap=5, gap_unit="years")                               # gap: 5 cohorts
        Temporal(on="era", splits=TemporalSplits(window=52, unit="unique", n_windows=3, gap=4), horizon=52,
                 horizon_unit="weeks", gap=4, gap_unit="weeks", time_unit="weeks")             # an era is a week
        Temporal(on="sale_order", splits=TemporalSplits(window=5000, unit="rows", n_windows=3),
                 time_of="label", prediction_time="listed_on")   # split by sale, predicted at the listing
        Temporal(on="order_purchase_timestamp", splits=TemporalSplits(window=1, unit="months", gap=1,
                 min_train_fraction=0.5), label_known_on="order_delivered_customer_date")  # delivered before
        Temporal(on="accepted_at", splits=TemporalSplits(window=None, unit="days", cutoffs=(...), gap=3,
                 gap_unit="hours"), horizon=1, horizon_unit="days", label_known_on="delivered_at",
                 label_known_by="train_end")   # delivered before a snapshot 3 hours before the window
        Temporal(on="issue_d", splits=TemporalSplits(window=3, unit="months", cutoffs=(...)),
                 exclude_test_entities_on="borrower_key")   # no loan of a borrower the window tests trains

    Attributes:
        on: The time column; the frame is sorted by it and future rows never train a split.
        splits: The declarative expanding windows; None when the definition implements ``_make_splits``.
        horizon: How far ahead the task predicts, for windows that do not fix it (``unit="unique"``, ``window=None``,
            or ``_make_splits``). A fixed-length window is the horizon (:attr:`TemporalSplits.horizon`), and
            declaring it again is an error, so the two cannot disagree.
        horizon_unit: ``steps``, ``days``, ``weeks``, ``months`` or ``years``; set together with ``horizon``.
        gap: The span between the end of training and the start of each test window, for a gap the windows do not
            state in a unit: ``TemporalSplits(unit="unique", gap=...)`` (required then) or a gap built in
            ``_make_splits``. A gap in a calendar unit or in rows is stated by the windows
            (:attr:`TemporalSplits.gap_length`), and declaring it again is an error.
        gap_unit: The unit of ``gap``, as for ``horizon_unit``; set together with ``gap``.
        time_unit: What one step of a time column that is a number counts (``minutes`` to ``years``): numerai's
            ``era`` counts weeks. It gives the column a calendar, which the newest-year rule of the train sampler
            needs (:func:`subsample_train`), so a version with a ``row_budget`` on a numeric time column declares
            it. A date column has its own calendar and declares none; a time that is only an order (a row number)
            has none.
        time_of: What the time column dates. ``prediction`` (the default): the prediction point, the moment the
            actor predicts (a loan's payout, a permit's filing); the actor knows it, so it is a model input, and a
            label that arrives later needs a gap (SPLIT-10). ``label``: the moment the label became known, after the
            prediction point (a house's sale when its price is predicted at the listing, the year a compound entered
            a catalogue, the night of the spectrum that sets a sky object's class); the column orders and splits the
            rows, so every training label was known at a window's start, and ``feature_columns`` leaves it out. A
            time the actor holds at the prediction point stays a feature in its own column (the listing date).
        prediction_time: With ``time_of="label"``, the column of the prediction point, when the data has one
            (california_house_prices_2020's ``Listed On`` beside its sale order): a model input, named so that the
            README and the checks know which input carries the actor's time.
        label_known_on: When each row's label became known, for a label that arrives an uneven time after the
            prediction point (a delivery, a permit's issue): each train side keeps only the rows whose label was known
            before its window starts (a missing time: never known). A column (no model input: the split reads it
            and the frame drops it afterwards) or a function of the frame that returns the times (sf_permit_time
            rebuilds its issue date from the filing date and the target). Needs declared windows.
        label_known_by: By when ``label_known_on`` must say a label is known (:data:`LabelKnownBy`):
            ``"window_start"`` (the default), or ``"train_end"`` for a gap that is a data snapshot, so a label must be
            known by the end of training, the window's start minus the gap. ``"train_end"`` needs ``label_known_on``
            and a gap in the windows.
        exclude_test_entities_on: A column of entity keys (a borrower, a client) whose rows in a test window take
            the entity's rows out of that window's train side: an evaluation stand-in for an as-of filter on label
            dates the data does not have (lending_club, alfa_battle_2_0_task_2). A missing key matches nothing. No
            model input: the frame drops it after the split. Needs declared windows.

    The container stores the column as the task's ``time_on`` (with ``time_unit``), ``time_of="label"`` as its
    ``time_of`` (a prediction time is left unset, as in every container built before the field) and
    ``prediction_time`` as its ``prediction_time``, the horizon as the splits' ``time_horizon`` /
    ``time_horizon_unit`` and the gap as their ``time_gap`` / ``time_gap_unit``.
    """

    on: str
    splits: TemporalSplits | None = None
    horizon: int | None = None
    horizon_unit: HorizonUnit | None = None
    gap: int | None = None
    gap_unit: HorizonUnit | None = None
    time_unit: TimeUnit | None = None
    time_of: TimeOf = "prediction"
    prediction_time: str | None = None
    label_known_on: str | Callable[[pd.DataFrame], pd.Series] | None = None
    label_known_by: LabelKnownBy = "window_start"
    exclude_test_entities_on: str | None = None

    def __post_init__(self) -> None:
        if self.time_unit is not None and self.time_unit not in STEPS_PER_YEAR:
            msg = f"Temporal.time_unit={self.time_unit!r} is not one of {tuple(STEPS_PER_YEAR)}."
            raise ValueError(msg)
        if not isinstance(self.on, str) or not self.on.strip():
            msg = "Temporal.on must name the time column."
            raise ValueError(msg)
        if self.time_of not in ("prediction", "label"):
            msg = f"Temporal.time_of must be 'prediction' or 'label', got {self.time_of!r}."
            raise ValueError(msg)
        if self.prediction_time is not None and (self.time_of != "label" or self.prediction_time == self.on):
            msg = (
                "Temporal.prediction_time names the prediction point beside a label time: set time_of='label' and a "
                "column other than `on`."
            )
            raise ValueError(msg)
        if self.splits is not None and not isinstance(self.splits, TemporalSplits):
            msg = f"Temporal.splits must be a TemporalSplits, got {type(self.splits).__name__}."
            raise ValueError(msg)
        if (self.horizon is None) != (self.horizon_unit is None):
            msg = "Temporal: set `horizon` and `horizon_unit` together."
            raise ValueError(msg)
        if self.horizon is not None and self.horizon <= 0:
            msg = f"Temporal.horizon must be positive, got {self.horizon!r}."
            raise ValueError(msg)
        implied = self.splits.horizon if self.splits is not None else None
        if self.horizon is not None and implied is not None:
            window, unit = implied
            msg = (
                f"Temporal: the windows set the horizon ({window} {unit}); drop `horizon={self.horizon!r}, "
                f"horizon_unit={self.horizon_unit!r}`. Declare a horizon only for windows that do not fix one "
                "(unit='unique', window=None, or `_make_splits`)."
            )
            raise ValueError(msg)
        self._check_gap()
        self._check_train_filters()
        self._check_label_known_by()

    def _check_train_filters(self) -> None:
        known, entities = self.label_known_on, self.exclude_test_entities_on
        if known is None and entities is None:
            return
        if self.splits is None:
            msg = (
                "Temporal: `label_known_on` and `exclude_test_entities_on` filter the train sides of declared windows; "
                "declare `splits=TemporalSplits(...)`."
            )
            raise ValueError(msg)
        if known is not None and not (callable(known) or (isinstance(known, str) and known.strip())):
            msg = "Temporal.label_known_on names a column or is a function of the frame."
            raise ValueError(msg)
        if entities is not None and not (isinstance(entities, str) and entities.strip()):
            msg = "Temporal.exclude_test_entities_on names a column."
            raise ValueError(msg)
        if self.on in (known, entities):
            msg = "Temporal: the time column `on` orders the rows; it cannot also be a train filter's column."
            raise ValueError(msg)

    @property
    def split_columns(self) -> list[str]:
        """The columns only the split reads (``label_known_on``, ``exclude_test_entities_on``): the frame drops them
        after the split, so they are never model inputs.
        """
        columns = [self.label_known_on, self.exclude_test_entities_on]
        return [c for c in columns if isinstance(c, str)]

    def window_splits(self, df: pd.DataFrame) -> Splits:
        """The declared windows on ``df`` (sorted by :attr:`on`), each train side filtered by ``label_known_on`` and
        ``exclude_test_entities_on``. The frame keeps its columns: the caller drops :attr:`split_columns`.
        """
        bounds = self.splits.bounds(df, self.on)
        known = self.label_known_times(df)
        entities = df[self.exclude_test_entities_on] if self.exclude_test_entities_on is not None else None
        times = df[self.on]
        splits: Splits = {}
        for i, b in enumerate(bounds):
            train = np.arange(b.train_stop)
            test = np.arange(b.test_start, b.test_stop)
            if known is not None:
                train = train[(known.iloc[train] < self._label_cut(b, times)).to_numpy()]
            if entities is not None:
                tested = entities.iloc[test].dropna().unique()
                train = train[~entities.iloc[train].isin(tested).to_numpy()]
            splits[i] = {0: (train.tolist(), test.tolist())}
        return splits

    def _label_cut(self, bounds: WindowBounds, times: pd.Series) -> Any:
        """The time by which a training row's label must be known in one window (``label_known_by``).

        A calendar window has its bounds as times: its start, or the end of training (the start minus the gap). A
        window of time values or rows takes the time of its first test row, or of the first row after its train side.
        """
        calendar = self.splits.unit in _CALENDAR_UNITS
        if self.label_known_by == "train_end":
            return bounds.train_end if calendar else times.iloc[bounds.train_stop]
        return bounds.start if calendar else times.iloc[bounds.test_start]

    def _check_label_known_by(self) -> None:
        if self.label_known_by not in ("window_start", "train_end"):
            msg = f"Temporal.label_known_by={self.label_known_by!r} is not one of ('window_start', 'train_end')."
            raise ValueError(msg)
        if self.label_known_by == "train_end" and self.label_known_on is None:
            msg = "Temporal(label_known_by='train_end') says by when `label_known_on` must know a label; set both."
            raise ValueError(msg)
        if self.label_known_by == "train_end" and self.splits is not None and not self.splits.gap:
            msg = (
                "Temporal(label_known_by='train_end') bounds the labels by the end of training, which is the window's "
                "start when the windows have no gap: declare the gap, or keep the default 'window_start'."
            )
            raise ValueError(msg)

    def label_known_times(self, df: pd.DataFrame) -> pd.Series | None:
        """When each row's label became known (``label_known_on``), None without it.

        Raises:
            DatasetDefinitionError: The times and the time column ``on`` are not both dates of one time zone (or both
                not dates), so they cannot be compared.
        """
        known = self.label_known_on
        if known is None:
            return None
        times = known(df) if callable(known) else df[known]
        name = f"`{known}`" if isinstance(known, str) else f"`{getattr(known, '__name__', 'label_known_on')}`"
        on = df[self.on]
        dated = [pd.api.types.is_datetime64_any_dtype(s) for s in (on, times)]
        zones = [getattr(s.dtype, "tz", None) for s in (on, times)]
        if dated[0] != dated[1] or str(zones[0]) != str(zones[1]):
            msg = (
                f"Temporal: `label_known_on` {name} ({times.dtype}) and the time column `{self.on}` ({on.dtype}) "
                "cannot be compared: give both as dates of one time zone (or both without one)."
            )
            raise DatasetDefinitionError(msg)
        return times

    def describe_train_filters(self) -> str:
        """The generated sentence on the train filters, empty without any."""
        parts = []
        if self.label_known_on is not None:
            known = self.label_known_on
            what = f"`{known}`" if isinstance(known, str) else f"`{getattr(known, '__name__', 'label_known_on')}`"
            when = (
                "before the end of training (the window's start minus the gap)"
                if self.label_known_by == "train_end"
                else "before its window starts"
            )
            parts.append(f"only the rows whose label was known (by {what}) {when}")
        if self.exclude_test_entities_on is not None:
            parts.append(f"no row of an entity of `{self.exclude_test_entities_on}` that its window tests")
        if not parts:
            return ""
        return " Each train side keeps " + " and ".join(parts) + "."

    def _check_gap(self) -> None:
        if (self.gap is None) != (self.gap_unit is None):
            msg = "Temporal: set `gap` and `gap_unit` together."
            raise ValueError(msg)
        if self.gap is not None and (not isinstance(self.gap, int) or self.gap <= 0):
            msg = f"Temporal.gap must be a positive integer, got {self.gap!r}."
            raise ValueError(msg)
        if self.splits is None:
            return
        stated = self.splits.gap_length
        if self.gap is not None and stated is not None:
            msg = (
                f"Temporal: the windows state the gap ({stated[0]} {stated[1]}); drop `gap={self.gap!r}, "
                f"gap_unit={self.gap_unit!r}`."
            )
            raise ValueError(msg)
        if self.gap is not None and not self.splits.gap:
            msg = "Temporal: `gap` is declared, but the windows leave none (TemporalSplits(gap=0))."
            raise ValueError(msg)
        if self.gap is None and self.splits.gap and stated is None:
            msg = (
                f"Temporal: the windows leave a gap of {self.splits.gap} distinct time values; state it in a unit "
                "with `gap=..., gap_unit=...` (e.g. 5 cohorts of a yearly column: gap=5, gap_unit='years')."
            )
            raise ValueError(msg)

    @property
    def resolved_horizon(self) -> tuple[int | None, str | None]:
        """``(horizon, horizon_unit)``: set by the windows, else as declared, else ``(None, None)``."""
        if self.horizon is not None:
            return self.horizon, self.horizon_unit
        if self.splits is not None and self.splits.horizon is not None:
            return self.splits.horizon
        return None, None

    @property
    def resolved_gap(self) -> tuple[int | None, str | None]:
        """``(gap, gap_unit)``: stated by the windows, else as declared, else ``(None, None)`` (no gap)."""
        if self.gap is not None:
            return self.gap, self.gap_unit
        if self.splits is not None and self.splits.gap_length is not None:
            return self.splits.gap_length
        return None, None


@dataclass(frozen=True)
class WindowBounds:
    """One temporal window as row positions of a frame sorted by time (:func:`window_bounds`).

    The train side is the positions ``[0, train_stop)``, the test window ``[test_start, test_stop)``. ``start``,
    ``end`` and ``train_end`` are the window's bounds on its axis (a time for a calendar unit, a position among the
    distinct values for ``"unique"``, a row for ``"rows"``; ``end`` None runs to the end of the data).
    """

    start: Any
    end: Any
    train_end: Any
    train_stop: int
    test_start: int
    test_stop: int


def temporal_window_splits(
    df: pd.DataFrame,
    *,
    time_on: str,
    window: int | None = 1,
    unit: TemporalUnit = "days",
    n_windows: int | None = None,
    step: int | None = None,
    gap: int = 0,
    gap_unit: GapUnit | None = None,
    cutoffs: list | tuple | None = None,
    min_train_fraction: float | None = None,
) -> Splits:
    """Expanding-window temporal splits: test windows walking back from the newest data, train = all earlier rows.

    Each test window covers ``window`` units; the next window moves back by ``step`` units (default: ``window``,
    so windows are contiguous; ``step < window`` makes consecutive windows overlap). Train is every row strictly
    before the window start minus ``gap`` units (a planning gap between prediction time and the test period).
    Rows after a window are unused by that split. Split 0 is the newest window (``{window_i: {0: (train, test)}}``),
    the layout the bundle checks expect.

    Windows stop when ``n_windows`` are built, when a window or its train side would be empty, or when the train
    side falls below ``min_train_fraction`` of all rows. Explicit ``cutoffs`` must include the newest window: the
    newest cutoff's window holds the newest row (SPLIT-15).

    Args:
        df: The frame, sorted ascending by ``time_on`` with a RangeIndex (splits are positions).
        time_on: The time column: datetime for calendar units, any sortable type for ``"unique"``/``"rows"``.
        window: Test-window length in ``unit``. With ``cutoffs``, None means "from each cutoff to the next newer
            one, the newest to the end of the data". For ``"unique"``/``"rows"``, None derives the length from
            ``n_windows`` and ``min_train_fraction``: the newest ``1 - min_train_fraction`` of the values (rows) is cut
            into ``n_windows`` equal windows.
        unit: See :data:`TemporalUnit`.
        n_windows: How many windows to build (None: as many as the stop rules allow).
        step: How far each window moves back, in ``unit`` (default ``window``).
        gap: Units between the end of train and the start of the test window.
        gap_unit: The unit of ``gap`` for a calendar ``unit`` when it differs from ``unit`` (``"minutes"``,
            ``"hours"`` or a calendar unit); None counts the gap in ``unit``.
        cutoffs: Explicit test-window starts (for example ``[2023, 2024, 2025]``) instead of walking back from the
            newest data: the curator's choice of windows (SPLIT-15). They are ordered newest first; ``n_windows``
            and ``step`` are ignored. With a calendar ``unit`` and ``window=None`` each may be a ``(start, end)``
            pair, a window ending at ``end`` (``None``: the end of the data).
        min_train_fraction: Stop before a window whose train side has less than this share of the data: of the
            distinct time values for ``"unique"``, of the rows otherwise.

    Returns:
        The outer splits ``{window_i: {0: (train_positions, test_positions)}}``, newest window first.
    """
    bounds = window_bounds(
        df,
        time_on=time_on,
        window=window,
        unit=unit,
        n_windows=n_windows,
        step=step,
        gap=gap,
        gap_unit=gap_unit,
        cutoffs=cutoffs,
        min_train_fraction=min_train_fraction,
    )
    return {i: {0: (list(range(b.train_stop)), list(range(b.test_start, b.test_stop)))} for i, b in enumerate(bounds)}


def time_text(value: Any) -> str:
    """A time value for a generated description: a midnight timestamp as its date, anything else as it is."""
    if isinstance(value, (pd.Timestamp, np.datetime64)):
        value = pd.Timestamp(value)
        return str(value.date()) if value == value.normalize() else str(value)
    if isinstance(value, (float, np.floating)) and float(value).is_integer():
        return str(int(value))  # a year stored as a float
    return str(value)


def _cutoff_start(cutoff: Any) -> pd.Timestamp | Any:
    """The start of a cutoff, a start or a ``(start, end)`` pair, for ordering."""
    return pd.Timestamp(str(cutoff[0])) if isinstance(cutoff, tuple) else cutoff


def _pair_text(cutoff: tuple) -> str:
    """A ``(start, end)`` cutoff for a generated description."""
    start, end = cutoff
    return f"{time_text(start)} to {'the end of the data' if end is None else time_text(end)}"


def window_bounds(  # noqa: C901, PLR0912 - one branch per unit and stop rule
    df: pd.DataFrame,
    *,
    time_on: str,
    window: int | None = 1,
    unit: TemporalUnit = "days",
    n_windows: int | None = None,
    step: int | None = None,
    gap: int = 0,
    gap_unit: GapUnit | None = None,
    cutoffs: list | tuple | None = None,
    min_train_fraction: float | None = None,
) -> list[WindowBounds]:
    """The windows of :func:`temporal_window_splits` as position ranges (:class:`WindowBounds`), newest first.

    The frame is sorted by ``time_on``, so every train side and every test window is a range of positions; a frame of
    tens of millions of rows and hundreds of candidate windows
    (:func:`~data_foundry.definition.windows.candidate_windows`) needs no index lists. The arguments are those of
    :func:`temporal_window_splits`.
    """
    times = df[time_on]
    if not times.is_monotonic_increasing:
        raise ValueError(f"`{time_on}` must be sorted ascending (sort the frame before splitting).")
    _require_range_index(df)
    if unit not in (*_CALENDAR_UNITS, "unique", "rows"):
        raise ValueError(f"Unknown unit {unit!r}.")
    if unit in _CALENDAR_UNITS and not pd.api.types.is_datetime64_any_dtype(times):
        raise ValueError(f"Calendar unit {unit!r} needs a datetime `{time_on}`; use unit='unique' or 'rows'.")
    if gap_unit is not None and (unit not in _CALENDAR_UNITS or gap_unit not in _GAP_UNITS):
        raise ValueError(f"gap_unit={gap_unit!r} needs a calendar unit and one of {_GAP_UNITS}.")
    gap_unit = gap_unit or unit
    n_rows = len(df)

    # Express every window as a half-open interval [start, end) on an ordered "axis": timestamps for
    # calendar units, positions in the sorted unique values for "unique", row positions for "rows".
    if unit == "unique":
        values = pd.Index(times.unique())
        axis = values.get_indexer(times)
        axis_max = len(values)
    elif unit == "rows":
        axis = np.arange(n_rows)
        axis_max = n_rows
    else:
        axis = times

    if window is None and cutoffs is None:
        window = derived_window(times, unit, n_windows, min_train_fraction)
    step = window if step is None else step

    intervals: list[tuple] = []
    if cutoffs is not None:
        newer = None  # the start of the next newer window: the end of a window of `window=None`
        for cutoff in sorted(cutoffs, key=_cutoff_start, reverse=True):
            if unit in _CALENDAR_UNITS:
                pair = isinstance(cutoff, tuple)
                start = pd.Timestamp(str(cutoff[0] if pair else cutoff))
                if times.dt.tz is not None and start.tzinfo is None:  # a plain cutoff means the column's time zone
                    start = start.tz_localize(times.dt.tz)
                if pair:  # a window that ends where it says, None for the end of the data
                    end = None if cutoff[1] is None else pd.Timestamp(str(cutoff[1]))
                    if end is not None and times.dt.tz is not None and end.tzinfo is None:
                        end = end.tz_localize(times.dt.tz)
                else:
                    end = newer if window is None else start + _calendar_offset(unit, window)
                train_end = start - _calendar_offset(gap_unit, gap) if gap else start
            else:
                if unit == "unique" and cutoff not in values:
                    msg = (
                        f"The cutoff {cutoff!r} is not a value of `{time_on}`: with unit='unique' a cutoff is one of "
                        f"its values (from {values[0]!r} to {values[-1]!r})."
                    )
                    raise ValueError(msg)
                start = int(values.get_loc(cutoff)) if unit == "unique" else int(cutoff)
                end = newer if window is None else start + window
                train_end = start - gap
            intervals.append((start, end, train_end))
            newer = start
        _require_newest_window(intervals[0][1], times, None if unit in _CALENDAR_UNITS else axis_max, unit)
    else:
        i = 0
        while n_windows is None or i < n_windows:
            if unit in _CALENDAR_UNITS:
                end = _calendar_end(times.iloc[-1], unit) - _calendar_offset(unit, step * i)
                start = end - _calendar_offset(unit, window)
                train_end = start - _calendar_offset(gap_unit, gap) if gap else start
                if train_end <= times.iloc[0]:
                    break
            else:
                end = axis_max - step * i
                start = end - window
                train_end = start - gap
                if start <= 0:
                    break
            intervals.append((start, end, train_end))
            i += 1
            if n_windows is None and i > 10_000:
                break

    def before(value: Any) -> int:  # how many rows lie before ``value`` on the axis
        if unit in _CALENDAR_UNITS:
            return int(times.searchsorted(value, side="left"))
        return int(np.searchsorted(axis, value, side="left"))

    bounds: list[WindowBounds] = []
    for start, end, train_end in intervals:
        test_start, test_stop = before(start), (n_rows if end is None else before(end))
        train_stop = before(train_end)
        if test_stop <= test_start or not train_stop:
            if cutoffs is not None:
                raise ValueError(f"The window starting at {start} has an empty train or test side.")
            break
        if min_train_fraction is not None:
            # Share of the axis: distinct time values for "unique", rows otherwise.
            share = train_end / axis_max if unit == "unique" else train_stop / n_rows
            if share < min_train_fraction - 1e-9:
                break
        bounds.append(WindowBounds(start, end, train_end, train_stop, test_start, test_stop))
    if not bounds:
        raise ValueError("No temporal window could be built; check window, unit and the data's time range.")
    return bounds


def derived_window(times: pd.Series, unit: str, n_windows: int | None, min_train_fraction: float | None) -> int:
    """The length ``window=None`` resolves to: the newest ``1 - min_train_fraction`` of the distinct values of
    ``times`` (``unit="unique"``) or of its rows (``"rows"``), cut into ``n_windows`` equal windows.
    """
    if unit not in ("unique", "rows") or n_windows is None or min_train_fraction is None:
        raise ValueError("window=None needs unit 'unique'/'rows' with n_windows and min_train_fraction.")
    axis_max = times.nunique(dropna=False) if unit == "unique" else len(times)
    window = int(axis_max * (1 - min_train_fraction) / n_windows)
    if window < 1:
        raise ValueError("Too few time values for that many windows.")
    return window


def _require_newest_window(end: Any, times: pd.Series, axis_max: int | None, unit: str) -> None:
    """Explicit cutoffs include the newest window: the newest cutoff's window holds the newest row (SPLIT-15)."""
    if end is None:
        return
    reaches = times.iloc[-1] < end if unit in _CALENDAR_UNITS else end >= axis_max
    if not reaches:
        msg = (
            f"The newest cutoff's window ends at {end}, before the newest data ({times.iloc[-1]}): the newest window "
            "is always a test window (SPLIT-15). Add a cutoff whose window holds the newest rows."
        )
        raise ValueError(msg)


def _calendar_offset(unit: str, n: int) -> pd.DateOffset:
    return pd.DateOffset(**{unit: n})


def _calendar_end(last: pd.Timestamp, unit: str) -> pd.Timestamp:
    """The exclusive end of the newest window: the unit boundary after ``last``."""
    day = last.normalize()
    if unit in ("days", "weeks"):
        return day + pd.Timedelta(days=1)
    if unit == "months":
        return day.replace(day=1) + pd.DateOffset(months=1)
    return day.replace(month=1, day=1) + pd.DateOffset(years=1)


# --- the row budget -------------------------------------------------------------------------------------------


@dataclass
class SplitPlan:
    """What a custom ``_make_splits`` may return instead of bare splits.

    Attributes:
        splits: The outer splits as positions in ``df`` (or in the input frame if ``df`` is None).
        df: The frame the splits index into, when the split step reduces or reorders it (sub-sampling).
            None keeps the input frame.
        comment: The splits comment, for a comment computed from the data (else ``splits_comment``).
    """

    splits: Splits
    df: pd.DataFrame | None = None
    comment: str | None = None


def fit_splits_to_budget(
    df: pd.DataFrame,
    splits: Splits,
    budget: RowBudget,
    *,
    group_on: str | list[str] | None = None,
    stratify_on: str | None = None,
    random_state: int = SPLIT_RANDOM_STATE,
) -> tuple[Splits, bool]:
    """Fit cross-validation splits to a row budget: each fold tests on at most ``budget.test`` rows of its test side
    and trains on every other row of the frame.

    A test side over ``budget.test`` is sampled (:func:`_sample_positions`: rows stratified on ``stratify_on``, or
    whole groups), and the rows it leaves out train in that fold. The train sides are not capped:
    ``budget.train`` is for a benchmark, which sub-samples each train side before a fit (:func:`subsample_train`).
    Test sides within the budget are left as they are.

    Returns:
        The splits, and whether any test side was sampled.
    """
    keyed, key = _sampling_columns(df, group_on, stratify_on)

    def sample(positions: np.ndarray, cap: int) -> np.ndarray:
        return _sample_positions(
            keyed, positions, cap, group_on=key, stratify_on=stratify_on, random_state=random_state
        )

    sampled = False
    fitted: Splits = {}
    for repeat, folds in splits.items():
        fitted[repeat] = {}
        for fold, (cv_train, cv_test) in folds.items():
            train, test = cv_train, cv_test
            if len(cv_test) > budget.test:
                kept = sample(np.asarray(cv_test), budget.test)
                left_out = np.setdiff1d(cv_test, kept, assume_unique=True)  # untested rows of the fold train in it
                train, test = np.sort(np.concatenate([np.asarray(cv_train), left_out])).tolist(), kept.tolist()
                sampled = True
            fitted[repeat][fold] = (train, test)
    return fitted, sampled


def sample_temporal_splits(
    df: pd.DataFrame,
    splits: Splits,
    budget: RowBudget,
    *,
    stratify_on: str | None = None,
    whole_values_of: str | None = None,
    random_state: int = SPLIT_RANDOM_STATE,
) -> tuple[pd.DataFrame, Splits, bool]:
    """Sample the test windows of temporal splits to a row budget, then reduce the frame to the rows the splits use.

    A test side over ``budget.test`` keeps the rows that come first in one random order of the frame, so the window
    stays covered from its start to its end. The train sides are not capped: each keeps every earlier row (minus the
    gap), and ``budget.train`` is for a benchmark, which sub-samples a train side before a fit
    (:func:`subsample_train`). With ``stratify_on`` each class keeps its share of the cap. Rows no split uses are
    dropped (the newest window's rows its sample leaves out) and the positions follow; the row order is kept, so a
    frame sorted by time stays sorted.

    With ``whole_values_of`` (the time column, ``TemporalSplits(sample_by="time")``) a test side over its cap keeps
    whole values of that column instead of rows: the values come in one random order (the same seed), and a side
    takes them in that order, every row of a value, while the total stays within the cap. The value that would cross
    the cap and all later ones are dropped, so a side keeps at most the cap and at most one value's rows fewer. It
    does not stratify, so ``stratify_on`` must be None.

    Returns:
        The reduced frame, its splits, and whether any test side was over its cap.
    """
    caps = (None, budget.test)
    if whole_values_of is not None:
        if stratify_on is not None:
            msg = "Sampling whole time values does not stratify: pass `stratify_on=None` with `whole_values_of`."
            raise ValueError(msg)
        codes, uniques = pd.factorize(df[whole_values_of].to_numpy())
        value_rank = np.random.default_rng(random_state).permutation(len(uniques))  # one order of the values
    else:
        rank = np.random.default_rng(random_state).permutation(len(df))  # one random order for every split
    labels = pd.factorize(df[stratify_on].to_numpy())[0] if stratify_on is not None else None
    trimmed = False
    sampled: Splits = {}
    for repeat, folds in splits.items():
        sampled[repeat] = {}
        for fold, sides in folds.items():
            new_sides = []
            for side, cap in zip(sides, caps, strict=True):
                positions = np.asarray(side)
                if cap is not None and len(positions) > cap:
                    if whole_values_of is not None:
                        positions = _first_values_in_order(positions, cap, codes, value_rank)
                    else:
                        positions = _first_in_order(positions, cap, rank, labels)
                    trimmed = True
                new_sides.append(positions)
            sampled[repeat][fold] = (new_sides[0], new_sides[1])

    used = np.unique(np.concatenate([side for folds in sampled.values() for sides in folds.values() for side in sides]))
    reduced = df.iloc[used].reset_index(drop=True)
    remapped: Splits = {
        repeat: {
            fold: (np.searchsorted(used, train).tolist(), np.searchsorted(used, test).tolist())
            for fold, (train, test) in folds.items()
        }
        for repeat, folds in sampled.items()
    }
    return reduced, remapped, trimmed


def _require_range_index(df: pd.DataFrame) -> None:
    if not df.index.equals(pd.RangeIndex(len(df))):
        raise ValueError("The frame needs a fresh RangeIndex (splits are positions): call `reset_index(drop=True)`.")
