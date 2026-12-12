"""Post-hoc integrity checks for a curated bundle (a :class:`CuratedContainer`).

Where the other two check layers sit:

* :mod:`data_foundry.schema` — *coherence of one metadata object*, enforced in
  ``__post_init__`` at creation time (e.g. ``group_labels`` requires ``group_on``).
  Cheap, no DataFrame needed, so a broken combination cannot even be constructed.
* :mod:`data_foundry.checks.tables` — the summary tables of the DataFrame
  (``run_all_checks``) that each dataset's README shows.
* this module — *cross-referential* checks that need the whole bundle at once:
  the DataFrame, the task metadata, the splits, and the dataset metadata together.
  These are the ones that can only run at the end: "does ``time_on`` name a real
  column, is it sorted, do the splits index inside the frame, does every fold's
  train set cover the classes its test set contains, do the ``data_tags`` agree
  with the split regime the task actually declares".

Usage in a curation notebook — build the container, check it, then save::

    report = run_bundle_checks(curated_data)
    report.raise_if_errors()
    save_path = curated_data.save()
    verify_saved_container(save_path, container=curated_data).raise_if_errors()

Every finding carries a stable ``slug``, listed in :mod:`data_foundry.checks.registry`; pass
``ignore=["slug", ...]`` to accept a finding on purpose (the notebook then documents the accepted deviation).

A format-2 container (the v2 definitions) is also judged by the v2 split protocol,
:func:`data_foundry.checks.protocol.protocol_checks` (always 3 folds, and the row budget the container records, if
any). Format 1 (the v1 notebooks, the shipped BeyondArena containers, frozen) has no split-protocol check left: its
containers are pinned and never rebuilt. Every other check is the same for both formats.
"""

from __future__ import annotations

import itertools
import json
import math
import re
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

import numpy as np
import pandas as pd

from data_foundry import time_basis as basis_rules
from data_foundry.checks.groups import CONSTANT_LABEL_SHARE, MIN_TEST_GROUPS
from data_foundry.checks.protocol import protocol_checks
from data_foundry.checks.results import SEVERITY_ORDER, BundleCheckReport, CheckResult, run_guarded
from data_foundry.curation_container import CuratedContainer, non_feature_columns
from data_foundry.row_table import ROWS_FILE, SPLITS_TABLE_TYPE
from data_foundry.schema import TIME_BASIS_TAGS, as_column_list, training_only_weight
from data_foundry.utils.checksum import categorical_details
from data_foundry.utils.dtypes import is_str_dtype, object_columns
from data_foundry.v1 import DatasetMetadata, PredictiveMLTaskMetadata

if TYPE_CHECKING:
    from collections.abc import Callable, Iterable, Iterator

    from data_foundry.schema import (
        DatasetMetadataV2,
        PredictiveMLSplitsMetadata,
        PredictiveMLTaskMetadataV2,
        Source,
        UnitWeight,
    )

DEFAULT_HEAVY_CELL_BUDGET = 50_000_000
"""Cell budget (``n_rows * n_cols``) above which O(rows x cols) checks are skipped.

Skipped checks are reported as ``info`` findings — never silently dropped.
"""


def known_metric_names() -> dict[str, set[str]]:
    """The canonical metric names per problem type (short, lower-case, as TabArena spells them): the registry of
    :mod:`data_foundry.metrics`, the one list of metric names.

    Format 2: a name outside the registry is an error (a custom metric is added to the registry under a general
    name). Format 1 (BeyondArena): an unrecognized name is an info, a known metric spelled another way (an alias in
    :data:`METRIC_ALIASES`, or different casing) an error.
    """
    from data_foundry.metrics import known_metrics  # noqa: PLC0415 - data_foundry.definition imports this module

    return known_metrics()


def __getattr__(name: str) -> object:
    """``KNOWN_METRICS``: :func:`known_metric_names`, computed when first read (the registry imports this module)."""
    if name == "KNOWN_METRICS":
        return known_metric_names()
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


METRIC_ALIASES: dict[str, str] = {
    "root_mean_squared_error": "rmse",
    "mean_absolute_error": "mae",
    "mean_squared_error": "mse",
    "root_mean_squared_logarithmic_error": "rmsle",
    "mean_absolute_percentage_error": "mape",
    "auc": "roc_auc",
    "logloss": "log_loss",
    "cross_entropy": "log_loss",
}
"""Other spellings of canonical metric names, mapped to the canonical one."""

TABARENA_DEFAULT_METRICS: dict[str, str] = {
    "binary_classification": "roc_auc",
    "multiclass_classification": "log_loss",
    "regression": "rmse",
}
"""The default metric per problem type (:meth:`data_foundry.metrics.Metric.fallback`), and the one TabArena
falls back to when it does not accept the task's metric.

Mirrors ``tabarena.benchmark.task.data_foundry.DEFAULT_EVAL_METRICS`` and
:data:`data_foundry.metrics.FALLBACK_METRICS`.
"""


def canonical_metric_name(metric: str) -> str:
    """Map a metric name to its canonical spelling (aliases and casing); unknown names are returned stripped."""
    name = metric.strip()
    lowered = METRIC_ALIASES.get(name.lower(), name.lower())
    if any(lowered in metrics for metrics in known_metric_names().values()):
        return lowered
    return name


MISSING_VALUE_SENTINELS: tuple[float, ...] = (-1.0, -9.0, -99.0, -999.0, -9999.0, -99999.0, 999.0, 9999.0, 99999.0)
"""Numeric values that are commonly a proxy for "missing" rather than a real value.

The curation guidelines require proxy missing values to be converted to explicit
``NA`` whenever the encoding can be inferred, so a suspicious spike is worth a look.
"""

MISSING_VALUE_STRINGS: frozenset[str] = frozenset({"", " ", "?", "na", "n/a", "nan", "null", "missing"})
"""Category/string labels that almost always encode a missing value rather than a class.

Deliberately excludes ambiguous levels (``"none"``, ``"unknown"``, ``"-"``): those are
real, documented categories in many datasets, so flagging them is noise.
"""

DUPLICATE_ROW_WARN_SHARE = 0.01
"""Share of duplicated rows above which duplicates are a warning rather than an info.

A handful of duplicates is normal in real-world tabular data; a large share means the
split protocol will spread copies of the same row across train and test.
"""

PURE_VALUE_MIN_ROWS = 100
"""A feature value needs at least this many rows (and :data:`PURE_VALUE_MIN_SHARE` of the data) to be checked."""

PURE_VALUE_MIN_SHARE = 0.01
"""A feature value needs at least this share of the rows to be checked, so rare levels do not flood the report."""

PURE_VALUE_MAX_OTHER_SHARE = 0.005
"""A value is *pure* when the classes other than its majority class make up at most this share of its rows."""

PURE_VALUE_MIN_EXPECTED_OTHERS = 10
"""The other classes must be expected at least this many times in the value's rows (from their overall share).

Without it, a rare class makes almost every value look pure: with 0.3% positives, a value with 1,000 rows is
expected to hold only 3 of them, so seeing none says nothing.
"""

PURE_VALUE_MAX_NUMERIC_LEVELS = 20
"""Numeric features with more distinct values than this are skipped as continuous.

Leaks of this kind are codes (a derived status, an outcome-dependent category, a missing-value pattern). A quantile
bin of a strong continuous feature is often pure in imbalanced data without being a leak, so bins are not checked.
"""

PURE_VALUE_MAX_LEVELS = 50
"""Per feature, only the most frequent values (or bins) are checked."""


PLACEHOLDER_PATTERNS: tuple[str, ...] = (r"\bTODO\b", r"\bFIXME\b", r"xxx\.csv", r"<unique_name>")
"""Scaffolding markers (regexes) that must not survive into a shipped bundle."""


# --- Shared, precomputed view of the bundle ------------------------------------------
@dataclass
class _Ctx:
    """Everything the individual checks need, resolved once."""

    container: CuratedContainer
    heavy_cell_budget: int
    from_definition: bool = False
    """The container was built from a definition just now, which refused at import what some checks look for."""

    @property
    def df(self) -> pd.DataFrame:
        return self.container.dataset

    @property
    def dataset_metadata(self) -> DatasetMetadata | DatasetMetadataV2:
        return self.container.dataset_metadata

    @property
    def task(self) -> PredictiveMLTaskMetadata | PredictiveMLTaskMetadataV2:
        return self.container.task_metadata

    @property
    def splits_metadata(self) -> PredictiveMLSplitsMetadata:
        return self.container.experiment_metadata

    @property
    def n_rows(self) -> int:
        return len(self.df)

    @property
    def target(self) -> str:
        return self.task.target_column_name

    @property
    def regime(self) -> str:
        return self.task.split_regime

    @property
    def heavy_allowed(self) -> bool:
        return self.df.size <= self.heavy_cell_budget

    @property
    def flat_splits(self) -> list[tuple[int, int, np.ndarray, np.ndarray]]:
        """``[(repeat, fold, train_idx, test_idx), ...]`` with in-bounds integer arrays.

        Out-of-bounds indices are dropped here (reported by
        :func:`_check_splits_index_bounds`) so downstream checks cannot raise.
        """
        if self._flat is None:

            def in_bounds(indices: list[int]) -> np.ndarray:
                array = np.asarray(indices, dtype=np.int64)
                return array[(array >= 0) & (array < self.n_rows)]

            self._flat = [
                (repeat_i, fold_i, in_bounds(train_idx), in_bounds(test_idx))
                for repeat_i, folds in self.splits_metadata.splits.items()
                for fold_i, (train_idx, test_idx) in folds.items()
            ]
        return self._flat

    _flat: list[tuple[int, int, np.ndarray, np.ndarray]] | None = None

    def columns_of(self, value: str | list[str] | None) -> list[str]:
        """Normalize a metadata field that may be a name, a list of names, or None."""
        return as_column_list(value)

    def has_column(self, name: str) -> bool:
        return name in self.df.columns

    def numeric_time(self, column: str) -> np.ndarray | None:
        """Return ``column`` as a sortable float array, or None if it is not time-like.

        Missing values (NaT) come back as NaN, never as the int64 sentinel ``astype("int64")`` gives them.
        """
        series = self.df[column]
        if pd.api.types.is_datetime64_any_dtype(series) or isinstance(series.dtype, pd.PeriodDtype):
            values = series.astype("int64").to_numpy(dtype="float64")
            values[series.isna().to_numpy()] = np.nan
            return values
        if pd.api.types.is_numeric_dtype(series) and not pd.api.types.is_bool_dtype(series):
            return series.to_numpy(dtype="float64", na_value=np.nan)
        return None

    def group_codes(self) -> np.ndarray | None:
        """Return one integer code per row identifying its group, or None if ungrouped (computed once)."""
        if self._group_codes is None:
            group_columns = self.columns_of(self.task.group_on)
            if not group_columns or self.df is None or any(not self.has_column(c) for c in group_columns):
                return None
            frame = self.df[group_columns].astype("string").fillna("<NA>")
            joined = frame.iloc[:, 0] if len(group_columns) == 1 else frame.agg("\x1f".join, axis=1)
            self._group_codes = pd.factorize(joined, use_na_sentinel=False)[0]
        return self._group_codes

    _group_codes: np.ndarray | None = None


_CHECKS: list[Callable[[_Ctx], Iterable[CheckResult]]] = []


def _check(func: Callable[[_Ctx], Iterable[CheckResult]]) -> Callable[[_Ctx], Iterable[CheckResult]]:
    """Register a check function so :func:`run_bundle_checks` runs it."""
    _CHECKS.append(func)
    return func


# --- 1. The DataFrame itself ---------------------------------------------------------
@_check
def _check_dataset_frame(ctx: _Ctx) -> Iterator[CheckResult]:
    """Frame-level invariants: shape, index, column names, dtypes."""
    df = ctx.df
    if df is None:
        yield CheckResult("dataset_missing", "error", "Container has no `dataset` loaded.")
        return
    if ctx.n_rows == 0 or df.shape[1] == 0:
        yield CheckResult("dataset_empty", "error", f"Dataset is empty (shape={df.shape}).")
        return

    expected_index = pd.RangeIndex(start=0, stop=ctx.n_rows)
    if not df.index.equals(expected_index):
        yield CheckResult(
            "dataset_index_range",
            "error",
            f"Dataset index is not a RangeIndex(0, {ctx.n_rows}) — got {df.index.__class__.__name__} "
            f"[{df.index[0]!r} … {df.index[-1]!r}].",
            hint="Split indices are positional. Call `df = df.reset_index(drop=True)` *before* building the "
            "splits, otherwise label-based indices silently point at the wrong rows after save/load.",
        )

    non_str = [c for c in df.columns if not isinstance(c, str)]
    if non_str:
        yield CheckResult(
            "dataset_column_names",
            "error",
            f"{len(non_str)} column name(s) are not strings: {non_str[:5]}.",
            hint="Parquet requires string column names; cast with `df.columns = df.columns.astype(str)`.",
        )
    duplicated_names = df.columns[df.columns.duplicated()].tolist()
    if duplicated_names:
        yield CheckResult(
            "dataset_duplicate_column_names",
            "error",
            f"Duplicate column names: {duplicated_names[:5]}.",
        )

    objects = object_columns(df)
    if objects:
        yield CheckResult(
            "dataset_object_dtype",
            "error",
            f"{len(objects)} column(s) have `object` dtype: {objects[:5]}.",
            hint="Cast to `category` (fixed, finite value set), `string` (free text), a numeric dtype, or datetime. "
            "TabArena rejects object columns.",
        )


@_check
def _check_dataset_columns_quality(ctx: _Ctx) -> Iterator[CheckResult]:  # noqa: C901, PLR0912 - one rule per dtype
    """Per-column quality signals: constant, identifier-like, all-missing, unused categories."""
    df = ctx.df
    if df is None or ctx.n_rows == 0:
        return

    constant, all_missing, id_like, unused_categories, sentinel_hits, string_missing = [], [], [], [], [], []
    sequential = []
    # a special feature's columns are checked by its kind: a SMILES is unique per molecule by nature (an input, not a
    # row id), and a spectrum's intensity of 999 is a reading, not a code for a missing value
    special = {c for f in getattr(ctx.task, "special_features", None) or () for c in f.columns}
    # a time column declared as a label time (`Temporal(..., time_of="label")`) orders the split and is no model
    # input; where that order was rebuilt from the data (SPLIT-22) it is a running id by construction, not a leak
    order_column = ctx.task.time_on if getattr(ctx.task, "time_of", None) == "label" else None
    for column in df.columns:
        series = df[column]
        n_unique = series.nunique(dropna=True)
        if series.isna().all():
            all_missing.append(column)
        elif n_unique <= 1:
            constant.append(column)

        is_labelish = isinstance(series.dtype, pd.CategoricalDtype) or series.dtype == "string"
        unique_per_row = n_unique == ctx.n_rows and ctx.n_rows > 1
        if column != ctx.target and column not in special and is_labelish and unique_per_row:
            id_like.append(column)
        is_integer = pd.api.types.is_integer_dtype(series.dtype) and not pd.api.types.is_bool_dtype(series.dtype)
        if (
            column not in (ctx.target, order_column)
            and is_integer
            and unique_per_row
            and int(series.max()) - int(series.min()) < 2 * ctx.n_rows
        ):
            sequential.append(column)  # a row counter or a running id: it orders the rows by date or by origin

        if isinstance(series.dtype, pd.CategoricalDtype):
            unused = set(series.dtype.categories) - set(series.dropna().unique())
            if unused:
                unused_categories.append((column, len(unused)))
        if is_labelish:
            hits = {str(v) for v in series.dropna().unique()[:1000] if str(v).strip().lower() in MISSING_VALUE_STRINGS}
            if hits:
                string_missing.append((column, sorted(hits)))

        numeric = pd.api.types.is_numeric_dtype(series) and not pd.api.types.is_bool_dtype(series)
        if numeric and n_unique > 2 and column not in special:
            value_counts = series.value_counts(dropna=True)
            if len(value_counts):
                most_common = float(value_counts.index[0])
                share = value_counts.iloc[0] / ctx.n_rows
                if most_common in MISSING_VALUE_SENTINELS and share >= 0.01:
                    sentinel_hits.append((column, most_common, share))

    if all_missing:
        yield CheckResult(
            "dataset_all_missing_column",
            "warning",
            f"{len(all_missing)} column(s) are entirely missing: {all_missing[:5]}.",
            hint="Drop them — they carry no signal.",
        )
    if constant:
        yield CheckResult(
            "dataset_constant_column",
            "warning",
            f"{len(constant)} constant column(s) (1 distinct non-null value): {constant[:5]}.",
            hint="Drop them unless the constant is meaningful for the task.",
        )
    yield from _identifier_findings(ctx, id_like, sequential)
    if unused_categories:
        formatted = ", ".join(f"{c} (+{n})" for c, n in unused_categories[:5])
        yield CheckResult(
            "dataset_unused_categories",
            "warning",
            f"{len(unused_categories)} category column(s) declare categories that never occur: {formatted}.",
            hint="Call `df[col] = df[col].cat.remove_unused_categories()`; unused levels distort class counts and "
            "one-hot widths downstream.",
        )
    if string_missing:
        formatted = ", ".join(f"{c}={vals}" for c, vals in string_missing[:5])
        yield CheckResult(
            "dataset_missing_value_label",
            "warning",  # narrow token list keeps this high-signal (see MISSING_VALUE_STRINGS)
            f"{len(string_missing)} label column(s) contain missing-value-looking levels: {formatted}.",
            hint="Convert proxy missing values to explicit `pd.NA` (curation guidelines).",
        )
    if sentinel_hits:
        formatted = ", ".join(f"{c}={value:g} ({share:.1%})" for c, value, share in sentinel_hits[:5])
        yield CheckResult(
            "dataset_missing_value_sentinel",
            "warning",
            f"{len(sentinel_hits)} numeric column(s) are dominated by a sentinel-looking value: {formatted}.",
            hint="If it encodes 'missing', replace it with `np.nan` (curation guidelines); if it is a real value, "
            "ignore this finding.",
        )


def _identifier_findings(ctx: _Ctx, id_like: list[str], sequential: list[str]) -> Iterator[CheckResult]:
    """One finding for the columns that identify a row: category or string columns with one value per row, integer
    columns numbered densely like a running id, and a group key with one group per row (an error: a grouped split
    needs repeated group values).
    """
    group_columns = ctx.columns_of(ctx.task.group_on)
    codes = ctx.group_codes()
    group_per_row = codes is not None and ctx.n_rows > 0 and int(codes.max()) + 1 == ctx.n_rows
    if not (id_like or sequential or group_per_row):
        return
    parts, hints = [], []
    if group_per_row:
        parts.append(f"`group_on={ctx.task.group_on!r}` has one group per row ({ctx.n_rows} groups)")
        hints.append("A grouped split needs repeated group values: this group key is a sample identifier.")
    id_like = [c for c in id_like if not (group_per_row and c in group_columns)]
    sequential = [c for c in sequential if not (group_per_row and c in group_columns)]
    if id_like:
        parts.append(f"{len(id_like)} column(s) have one distinct value per row: {id_like[:5]}")
        hints.append(
            "Uninformative sample identifiers should be dropped (curation guidelines); keep and process only "
            "informative ones (e.g. a time index)."
        )
    if sequential:
        parts.append(
            f"{len(sequential)} integer column(s) hold one value per row, densely numbered like a running id: "
            f"{sequential[:5]}"
        )
        hints.append(
            "A running id often encodes the order of collection (time) or the origin (a prefix per source), which a "
            "model then learns. Drop it, declare it `NonFeature(column, 'identifier')` in the parent, or, where it is "
            "the rebuilt order the split cuts on, declare it `Temporal(..., time_of='label')`."
        )
    yield CheckResult(
        "dataset_identifier_column",
        "error" if group_per_row else "warning",
        "; ".join(parts) + ".",
        hint=" ".join(hints),
    )


@_check
def _check_dataset_special_features(ctx: _Ctx) -> Iterator[CheckResult]:
    """Every special feature (:class:`~data_foundry.schema.SpecialFeature`) has its columns in the frame, then passes
    its kind's checks: a SMILES column is ``string`` and parses with the pinned RDKit, a spectrum's columns are numeric
    and finite (:mod:`data_foundry.special`).
    """
    df = ctx.df
    features = getattr(ctx.task, "special_features", None) or ()
    if df is None or not features:
        return
    from data_foundry.special import special_feature_kind  # noqa: PLC0415 - v2 builds on this module

    for feature in features:
        absent = [c for c in feature.columns if c not in df.columns]
        if absent:
            yield CheckResult(
                "dataset_special_feature",
                "error",
                f"Special feature `{feature.name}` ({feature.kind}): {len(absent):,} column(s) are not in the frame, "
                f"e.g. {absent[:3]}.",
            )
            continue
        yield from special_feature_kind(feature.kind).check(df, feature)


@_check
def _check_dataset_duplicates(ctx: _Ctx) -> Iterator[CheckResult]:  # noqa: C901 - a flat list of cases
    """Duplicate columns and contradictory duplicate rows (same features, different target)."""
    df = ctx.df
    if df is None or ctx.n_rows == 0 or not ctx.has_column(ctx.target):
        return
    if not ctx.heavy_allowed:
        yield CheckResult(
            "dataset_duplicates_skipped",
            "info",
            f"Skipped duplicate-column/row checks: {df.size:,} cells exceed the budget of {ctx.heavy_cell_budget:,}.",
            hint="Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.",
        )
        return

    hashes: dict[int, str] = {}
    duplicate_pairs: list[tuple[str, str]] = []  # (the first column of a set of copies, a later copy)
    for column in df.columns:
        digest = int(pd.util.hash_pandas_object(df[column].astype("string"), index=False).sum())
        first = hashes.get(digest)
        if first is not None and df[first].astype("string").equals(df[column].astype("string")):
            duplicate_pairs.append((first, column))
        else:
            hashes.setdefault(digest, column)

    # the copies of the target, whichever column of their set comes first: one cause, one finding
    target_set = next((a for a, b in duplicate_pairs if ctx.target in (a, b)), None)
    leaking = [c for a, b in duplicate_pairs if a == target_set for c in (a, b) if c != ctx.target]
    leaking = list(dict.fromkeys(leaking))
    # a scoring column may be a copy of a feature the metric also needs (MET-2): not a duplicate to drop
    scoring = {c.column for c in getattr(ctx.task, "scoring_columns", None) or ()}
    other_duplicates = [(a, b) for a, b in duplicate_pairs if a != target_set and not ({a, b} & scoring)]
    if leaking or other_duplicates:
        parts = [f"Feature column(s) identical to the target {ctx.target!r}: {leaking}"] if leaking else []
        if other_duplicates:
            parts.append(f"{len(other_duplicates)} duplicated column pair(s): {other_duplicates[:5]}")
        hints = ["A copy of the target is target leakage: drop it."] if leaking else []
        hints += ["Keep one column of each pair."] if other_duplicates else []
        yield CheckResult(
            "dataset_duplicate_columns",
            "error" if leaking else "warning",
            "; ".join(parts) + ".",
            hint=" ".join(hints),
        )

    # the model's inputs: a scoring column (a weight, an era) is no feature, so rows that differ only there are copies
    feature_columns = [c for c in df.columns if c != ctx.target and c not in scoring]
    if feature_columns:
        duplicated_features = df.duplicated(subset=feature_columns, keep=False)
        n_dup_feature_rows = int(duplicated_features.sum())
        if n_dup_feature_rows:
            candidates = df.loc[duplicated_features, [*feature_columns, ctx.target]]
            n_exact = int(candidates.duplicated(keep="first").sum())
            n_feature_only = int(candidates.duplicated(subset=feature_columns, keep="first").sum())
            n_conflicting = n_feature_only - n_exact
            if n_exact:
                share = n_exact / ctx.n_rows
                yield CheckResult(
                    "dataset_duplicate_rows",
                    "warning" if share >= DUPLICATE_ROW_WARN_SHARE else "info",
                    f"{n_exact:,} exact duplicate row(s) ({share:.1%} of the data).",
                    hint="Duplicates spread across train and test inflate scores — deduplicate unless the "
                    "repetition is meaningful.",
                )
            if n_conflicting:
                share = n_conflicting / ctx.n_rows
                yield CheckResult(
                    "dataset_conflicting_duplicate_rows",
                    "warning" if share >= DUPLICATE_ROW_WARN_SHARE else "info",
                    f"{n_conflicting:,} row(s) ({share:.1%}) share all features with another row but carry a "
                    "different target.",
                    hint="Either the rows differ in a dropped column, or the label is noisy — this caps the "
                    "achievable score.",
                )


def _pure_value_keys(series: pd.Series) -> pd.Series | None:
    """One string key per row (``<NA>`` for missing), or None for a continuous numeric feature."""
    if (
        pd.api.types.is_numeric_dtype(series)
        and not pd.api.types.is_bool_dtype(series)
        and series.nunique(dropna=True) > PURE_VALUE_MAX_NUMERIC_LEVELS
    ):
        return None
    return series.astype("string").fillna("<NA>")


def _pure_values(
    keys: pd.Series,
    classes: pd.DataFrame,
    overall: pd.Series,
    min_rows: int,
) -> list[tuple[str, int, str, float]]:
    """``[(value, n_rows, majority_class, majority_share), ...]`` for the pure values among ``keys``."""
    counts = keys.value_counts()
    candidates = counts[counts >= min_rows].head(PURE_VALUE_MAX_LEVELS)
    if candidates.empty:
        return []
    rates = classes.groupby(keys.to_numpy()).mean().loc[candidates.index]
    pure = []
    for value, row in rates.iterrows():
        majority = row.idxmax()
        n_value = int(candidates[value])
        expected_others = n_value * (1.0 - overall[majority])
        if 1.0 - row[majority] <= PURE_VALUE_MAX_OTHER_SHARE and expected_others >= PURE_VALUE_MIN_EXPECTED_OTHERS:
            pure.append((str(value), n_value, str(majority), float(row[majority])))
    return pure


@_check
def _check_dataset_pure_feature_values(ctx: _Ctx) -> Iterator[CheckResult]:
    """Feature values that determine the class on their own: a typical leak (classification only).

    A value is flagged when it covers at least :data:`PURE_VALUE_MIN_ROWS` rows and
    :data:`PURE_VALUE_MIN_SHARE` of the data, one class makes up all but :data:`PURE_VALUE_MAX_OTHER_SHARE` of
    its rows, and the other classes would be expected there at least :data:`PURE_VALUE_MIN_EXPECTED_OTHERS` times.
    Missing values count as a value of their own, and so does "has any value" (``<present>``), which catches a
    free-text or continuous column that is only filled for one class. Continuous numeric features (more than
    :data:`PURE_VALUE_MAX_NUMERIC_LEVELS` distinct values) and group columns (a per-group label is pure by design)
    are skipped.
    """
    df = ctx.df
    task = ctx.task
    if df is None or ctx.n_rows == 0 or not task.is_classification or not ctx.has_column(ctx.target):
        return
    if not ctx.heavy_allowed:
        yield CheckResult(
            "dataset_pure_feature_value_skipped",
            "info",
            f"Skipped the pure-feature-value check: {df.size:,} cells exceed the budget of {ctx.heavy_cell_budget:,}.",
            hint="Raise `heavy_cell_budget=` to force it.",
        )
        return

    labelled = df[ctx.target].notna().to_numpy()
    target = df.loc[labelled, ctx.target].astype("string")
    classes = pd.get_dummies(target).astype("float64")
    if classes.shape[1] < 2:
        return
    overall = classes.mean()
    min_rows = max(PURE_VALUE_MIN_ROWS, math.ceil(PURE_VALUE_MIN_SHARE * len(target)))
    time_on = task.time_on if task.time_on and ctx.has_column(task.time_on) else None
    skip = {ctx.target, *ctx.columns_of(task.group_on)}

    findings: list[str] = []
    for column in df.columns:
        if column in skip:
            continue
        values = df.loc[labelled, column]
        keys = _pure_value_keys(values)
        hits = [] if keys is None else [(hit, keys) for hit in _pure_values(keys, classes, overall, min_rows)]
        present = values.notna().to_numpy()
        if 0 < present.sum() < len(present):  # "has a value at all" (e.g. a text only filled after the outcome)
            presence = pd.Series(np.where(present, "<present>", "<NA>"), index=values.index)
            seen = {hit[0] for hit, _ in hits}
            hits += [
                (hit, presence) for hit in _pure_values(presence, classes, overall, min_rows) if hit[0] not in seen
            ]
        for (value, n_value, majority, share), key_series in hits:
            where = ""
            if time_on is not None and column != time_on:
                times = df.loc[labelled, time_on][(key_series == value).to_numpy()]
                where = f", {time_on} {times.min()}-{times.max()}"
            findings.append(
                f"{column} = {value}: {n_value:,} rows, {share:.1%} {ctx.target}={majority} "
                f"(overall {overall[majority]:.1%}{where})"
            )
    if findings:
        shown = "; ".join(findings[:10]) + (f"; ... ({len(findings) - 10} more)" if len(findings) > 10 else "")
        yield CheckResult(
            "dataset_pure_feature_value",
            "warning",
            f"{len(findings)} feature value(s) determine the class on their own: {shown}.",
            hint="Often a leak: a column derived from the outcome or recorded after it. Check the column's "
            "documentation; drop it if so, otherwise accept the warning with the reason.",
        )


@_check
def _check_row_order(ctx: _Ctx) -> Iterator[CheckResult]:
    """Row order must not carry signal for IID/grouped data (guidelines: always shuffle)."""
    if ctx.df is None or ctx.n_rows < 50 or not ctx.has_column(ctx.target):
        return
    if ctx.regime == "temporal_non_iid":
        return

    target = ctx.df[ctx.target]
    if isinstance(target.dtype, pd.CategoricalDtype):
        values = target.cat.codes.to_numpy(dtype="float64")
    elif pd.api.types.is_numeric_dtype(target):
        values = target.to_numpy(dtype="float64", na_value=np.nan)
    else:
        values = pd.factorize(target)[0].astype("float64")

    positions = pd.Series(np.arange(ctx.n_rows, dtype="float64"))
    rho = pd.Series(values).corr(positions, method="spearman")
    if rho is not None and not math.isnan(rho) and abs(rho) > 0.15:
        yield CheckResult(
            "dataset_row_order_leaks_target",
            "warning",
            f"Target correlates with row position (Spearman rho={rho:+.2f}); the data looks ordered, not shuffled.",
            hint="Shuffle IID and grouped data before creating splits (curation guidelines) — ordered rows let "
            "models exploit position and make the recommended splits non-representative.",
        )


# --- 2. Task metadata against the DataFrame -----------------------------------------
@_check
def _check_task_columns_exist(ctx: _Ctx) -> Iterator[CheckResult]:
    """Every column the task metadata names must exist in the dataset."""
    if ctx.df is None:
        return
    task = ctx.task
    referenced = {
        "target_column_name": ctx.columns_of(task.target_column_name),
        "stratify_on": ctx.columns_of(task.stratify_on),
        "time_on": ctx.columns_of(task.time_on),
        "group_on": ctx.columns_of(task.group_on),
        "group_time_on": ctx.columns_of(task.group_time_on),
    }
    for field_name, columns in referenced.items():
        missing = [c for c in columns if not ctx.has_column(c)]
        if missing:
            yield CheckResult(
                f"task_{field_name}_missing_column",
                "error",
                f"`{field_name}` references column(s) not in the dataset: {missing}.",
                hint=f"Available columns (first 10): {list(ctx.df.columns[:10])}",
            )


@_check
def _check_target(ctx: _Ctx) -> Iterator[CheckResult]:
    """Target dtype, class count, and missing values must match ``problem_type``."""
    if ctx.df is None or not ctx.has_column(ctx.target):
        return
    task = ctx.task
    target = ctx.df[ctx.target]

    n_missing = int(target.isna().sum())
    if n_missing:
        yield CheckResult(
            "task_target_missing_values",
            "error",
            f"Target {ctx.target!r} has {n_missing:,} missing value(s) ({n_missing / ctx.n_rows:.1%}).",
            hint="Drop those rows — a sample without a label cannot be trained on or scored.",
        )

    n_classes = int(target.nunique(dropna=True))
    if task.is_classification:
        if not isinstance(target.dtype, pd.CategoricalDtype):
            yield CheckResult(
                "task_target_dtype",
                "error",
                f"Classification target {ctx.target!r} has dtype {target.dtype} — expected `category`.",
                hint="`df[target] = df[target].astype('category')`; TabArena rejects non-categorical "
                "classification targets.",
            )
        if task.problem_type == "binary_classification" and n_classes != 2:
            yield CheckResult(
                "task_target_class_count",
                "error",
                f"`problem_type='binary_classification'` but the target has {n_classes} distinct classes.",
            )
        if task.problem_type == "multiclass_classification" and n_classes < 3:
            yield CheckResult(
                "task_target_class_count",
                "error",
                f"`problem_type='multiclass_classification'` but the target has only {n_classes} distinct classes.",
                hint="Use `binary_classification` for a 2-class target.",
            )
    elif not pd.api.types.is_numeric_dtype(target) or pd.api.types.is_bool_dtype(target):
        yield CheckResult(
            "task_target_dtype",
            "error",
            f"Regression target {ctx.target!r} has dtype {target.dtype} — expected a numeric dtype.",
        )
    elif n_classes <= 10:
        yield CheckResult(
            "task_target_low_cardinality",
            "warning",
            f"Regression target {ctx.target!r} has only {n_classes} distinct values.",
            hint="Confirm this is really a regression task and not a (ordinal) classification one.",
        )


@_check
def _check_metric(ctx: _Ctx) -> Iterator[CheckResult]:
    """The task's metric: format 1's ``objective_metric_name``, or format 2's ``objective_metric`` spec and
    ``scoring_columns``.
    """
    if ctx.container.format_version >= 2:
        yield from _metric_spec_findings(ctx)
        return
    task = ctx.task
    known_names = known_metric_names()
    metric = (task.objective_metric_name or "").strip()
    if not metric:
        yield CheckResult(
            "task_metric_empty",
            "error",
            "`objective_metric_name` is empty.",
            hint="Set the metric of the original task, or the default for the problem type "
            f"({TABARENA_DEFAULT_METRICS[task.problem_type]}).",
        )
        return

    canonical = canonical_metric_name(metric)
    if canonical != metric:
        yield CheckResult(
            "task_metric_not_canonical",
            "error",
            f"Metric {metric!r} is spelled differently from the canonical name {canonical!r}.",
            hint=f"Set `objective_metric_name={canonical!r}`: every dataset uses one spelling per metric.",
        )
    known = known_names[task.problem_type]
    if canonical in known:
        return
    other_problem_types = [p for p, metrics in known_names.items() if canonical in metrics]
    if other_problem_types:
        yield CheckResult(
            "task_metric_problem_type_mismatch",
            "error",
            f"Metric {metric!r} belongs to {other_problem_types} but `problem_type` is {task.problem_type!r}.",
        )
        return
    yield CheckResult(
        "task_metric_unknown",
        "info",
        f"Metric {metric!r} is not one of the standard names for {task.problem_type}.",
        hint="Fine for a custom competition metric, but it has to be registered on the consumer side — TabArena "
        f"otherwise silently falls back to {TABARENA_DEFAULT_METRICS[task.problem_type]!r}.",
    )


METRIC_CHECK_TEST_ROWS = 100_000
"""The computes check scores at most this many test rows of each split (a seeded sample)."""


def _metric_spec_findings(ctx: _Ctx) -> Iterator[CheckResult]:  # noqa: C901, PLR0912 - a flat list of rules
    """Format 2: the spec names a registry metric of the problem type, carries its origin's evidence, finds its
    inputs among the scoring columns, and computes on every split.
    """
    from data_foundry.metrics import METRICS  # noqa: PLC0415 - data_foundry.definition imports this module

    task = ctx.task
    spec = task.objective_metric
    name = (spec.name or "").strip()
    if spec.origin == "fallback" and not (spec.reason or "").strip():
        yield CheckResult(
            "task_metric_undeclared",
            "error",
            f"No metric is declared (the task is scored with the default {name!r}, without a reason).",
            hint="Look for the metric the source defines (the competition's evaluation page, the paper, the task "
            'description) and declare it, e.g. `metric = Metric.source("rmse", original="RMSE", reference=...)`; '
            'when it defines none, `metric = Metric.fallback(reason="...")` with where you looked.',
        )
    if not name:
        yield CheckResult("task_metric_empty", "error", "`objective_metric.name` is empty.")
        return
    if name not in METRICS:
        canonical = canonical_metric_name(name)
        if canonical != name and canonical in METRICS:
            yield CheckResult(
                "task_metric_not_canonical",
                "error",
                f"Metric {name!r} is spelled differently from the canonical name {canonical!r}.",
                hint=f'Declare `Metric.source("{canonical}", ...)`: every dataset uses one spelling per metric.',
            )
        else:
            yield CheckResult(
                "task_metric_unknown",
                "error",
                f"Metric {name!r} is not in the registry of data_foundry.metrics.",
                hint="Use a standard name, or add the custom metric to the registry under a general name.",
            )
        return
    else:
        definition = METRICS[name]
        if task.problem_type not in definition.problem_types:
            yield CheckResult(
                "task_metric_problem_type_mismatch",
                "error",
                f"Metric {name!r} scores {list(definition.problem_types)} but `problem_type` is {task.problem_type!r}.",
            )
            return
        if (spec.kind, spec.prediction, spec.greater_is_better) != (
            definition.kind,
            definition.prediction_for(spec.params),
            definition.greater_is_better,
        ):
            yield CheckResult(
                "task_metric_spec_mismatch",
                "error",
                f"The spec of {name!r} says kind={spec.kind!r}, prediction={spec.prediction!r}, "
                f"greater_is_better={spec.greater_is_better}; the registry says {definition.kind!r}, "
                f"{definition.prediction_for(spec.params)!r}, {definition.greater_is_better}.",
                hint="Rebuild the container with the current data_foundry.",
            )
        unknown_params = sorted(set(spec.params) - set(definition.params))
        if unknown_params:
            yield CheckResult(
                "task_metric_unknown_param",
                "error",
                f"Metric {name!r} takes the params {sorted(definition.params)}, not {unknown_params}.",
            )
        else:
            try:
                definition.validate(spec.params)
            except ValueError as error:
                yield CheckResult(
                    "task_metric_param_invalid",
                    "error",
                    f"The params of {name!r} are invalid: {error}",
                    hint="State the required params in the definition's `Metric` (a Poisson deviance's "
                    "`min_prediction`, MET-13).",
                )
        missing_roles = [role for role in definition.inputs if role not in spec.inputs]
        extra_roles = [
            role for role in spec.inputs if role not in definition.inputs and role not in definition.optional_inputs
        ]
        if missing_roles or extra_roles:
            optional = f" and may take {list(definition.optional_inputs)}" if definition.optional_inputs else ""
            yield CheckResult(
                "task_metric_input_missing",
                "error",
                f"Metric {name!r} needs the input role(s) {list(definition.inputs)}{optional}; the spec maps "
                f"{dict(spec.inputs)}.",
            )
    if spec.origin in ("source", "stand_in") and not (spec.reference or "").strip():
        yield CheckResult(
            "task_metric_reference_missing",
            "error",
            f"The metric is the source's ({spec.origin}) but names no `reference`.",
            hint="Link where the source defines the metric (the evaluation page, the paper's section).",
        )
    if spec.origin == "context" and not (spec.reason or "").strip():
        yield CheckResult(
            "task_metric_context_unexplained",
            "error",
            "A metric taken from the task's context needs the `reason` that makes it the obvious one.",
        )
    if spec.origin == "stand_in" and not ((spec.original or "").strip() and (spec.reason or "").strip()):
        yield CheckResult(
            "task_metric_stand_in_incomplete",
            "error",
            "A stand-in metric needs the `original` it stands in for and the `reason` the original cannot be computed.",
        )

    yield from _target_transform_findings(ctx)
    yield from _scoring_column_findings(ctx)
    yield from _weight_findings(ctx)
    yield from _metric_computes_findings(ctx)


_MEAN_DEVIANCES = ("mean_poisson_deviance", "mean_tweedie_deviance", "rescaled_mean_tweedie_deviance")
"""Metrics minimised by the true mean on the original scale, which a model fit on a transformed target misses."""


def _target_transform_findings(ctx: _Ctx) -> Iterator[CheckResult]:
    """A ``target_transform`` is for a regression target whose inverse is finite on every shipped value; a mean
    deviance warns on one, as a model fit on the transformed scale predicts below the mean.
    """
    from data_foundry.metrics import INVERSE_TRANSFORMS  # noqa: PLC0415 - data_foundry.definition imports this module

    task = ctx.task
    transform = getattr(task.objective_metric, "target_transform", "identity") or "identity"
    if transform == "identity":
        return
    if task.problem_type != "regression":
        yield CheckResult(
            "task_metric_transform_not_regression",
            "error",
            f"`target_transform={transform!r}` is for a regression target; the task is {task.problem_type}.",
        )
        return
    name = task.objective_metric.name
    if name in _MEAN_DEVIANCES:
        yield CheckResult(
            "task_metric_deviance_on_transformed_target",
            "error",
            f"`{name}` scores the predicted mean on the original scale, but the target ships as "
            f"`target_transform={transform!r}`: a model fit on that scale predicts about the mean of the transformed "
            "value, whose inverse falls below the mean (for a log, the geometric mean), so the deviance punishes the "
            "transform, not the model (pricing_game_2017_french_mtpl: deviance skill -5.1 on log1p, +0.05 in euros).",
            hint="Ship the target untransformed: a target scored by a deviance ships on the identity scale "
            "(CLEAN-16 as amended on 2026-11-06).",
        )
    if ctx.df is None or ctx.target not in ctx.df.columns:
        return
    values = pd.to_numeric(ctx.df[ctx.target], errors="coerce").to_numpy(dtype=float)
    with np.errstate(over="ignore", invalid="ignore"):
        inverse = INVERSE_TRANSFORMS[transform](values)
    bad = np.isfinite(values) & ~np.isfinite(inverse)
    if bad.any():
        yield CheckResult(
            "task_metric_transform_overflow",
            "error",
            f"The inverse of `target_transform={transform!r}` overflows on {int(bad.sum())} target value(s) (max "
            f"{np.nanmax(values):g}): the shipped target is not on the {transform} scale.",
            hint="Declare the transform the definition applies to the target (or none when it ships raw).",
        )


def _scoring_column_findings(ctx: _Ctx) -> Iterator[CheckResult]:
    task = ctx.task
    spec = task.objective_metric
    scoring = {c.column: c for c in task.scoring_columns}
    missing = sorted({*scoring, *spec.inputs.values()} - set(ctx.df.columns))
    if missing:
        yield CheckResult(
            "task_scoring_column_missing",
            "error",
            f"Scoring or metric input column(s) {missing} are not in the frame.",
        )
    # The metric reads the task's own group or time column where it is (sat11's instance id, a stay's hour, a test
    # day); any other input is a scoring column, and a feature the metric also needs ships a scoring copy (MET-2).
    task_columns = {
        *ctx.columns_of(task.group_on),
        *ctx.columns_of(task.time_on),
        *ctx.columns_of(task.group_time_on),
    }
    model_inputs = sorted({c for c in spec.inputs.values() if c not in scoring and c in ctx.df.columns})
    own = [c for c in model_inputs if c in task_columns]
    features = [c for c in model_inputs if c not in task_columns]
    if own:
        yield CheckResult(
            "task_metric_input_is_model_input",
            "info",
            f"The metric reads the task's group or time column(s) {own} where they are; they are not scoring columns.",
        )
    if features:
        yield CheckResult(
            "task_metric_input_is_feature",
            "warning",
            f"The metric reads feature column(s) {features}: a metric's extra data is a scoring column (MET-2).",
            hint="Keep the feature and copy it in `_clean` into a scoring column named for its role "
            "(`var11` -> `var11_weight`); map the metric's input to the copy.",
        )
    as_features = sorted(c for c in scoring if c == task.time_on or c in ctx.columns_of(task.stratify_on))
    if as_features:
        yield CheckResult(
            "task_scoring_column_is_feature",
            "error",
            f"Scoring column(s) {as_features} are also the time or stratification column, which models use.",
        )
    undocumented = sorted(
        c.column for c in scoring.values() if not (c.role.strip() and c.description.strip() and c.used_by.strip())
    )
    if undocumented:
        yield CheckResult(
            "task_scoring_column_undocumented",
            "error",
            f"Scoring column(s) {undocumented} lack a role, a description or the metric that uses them.",
        )
    used = {column: role for role, column in spec.inputs.items()}
    alone = training_only_weight(task)
    unused = sorted(
        c.column
        for c in scoring.values()
        if (used.get(c.column) != c.role or c.used_by != spec.name) and c.column != alone
    )
    if unused:
        yield CheckResult(
            "task_scoring_column_unused",
            "error",
            f"Scoring column(s) {unused} are not an input of the metric {spec.name!r} in the role they declare.",
            hint="Give the column the role the metric reads (its `inputs` follow the scoring columns), or drop the "
            'column (or keep it as a feature). A weight for training alone is declared `fit=True, used_by="training"` '
            "(MET-16).",
        )


_EXPOSURE_NAME = re.compile(
    r"(?:^|_)(?:exposure|expo|exposition|earned|swept|area_swept|at_risk|insured_years|vehicle_years|policy_years|"
    r"person_years)(?:_|$)",
    re.IGNORECASE,
)
"""Feature names that look like an amount at risk (time insured, area swept): a realized one leaks (LEAK-41)."""


def _unit_weight_findings(ctx: _Ctx, unit: UnitWeight) -> Iterator[CheckResult]:
    """A unit weight (MET-17) gives each unit one vote: the weights of each unit's rows sum to 1, and a unit's rows
    lie on one side of every split, or a unit's vote would be split between training and test.
    """
    df = ctx.df
    if df is None or unit.column not in df.columns or unit.unit not in df.columns:
        return
    sums = pd.to_numeric(df[unit.column], errors="coerce").groupby(df[unit.unit].to_numpy(), dropna=False).sum()
    off = sums[(sums - 1.0).abs() > 1e-6]
    if len(off):
        yield CheckResult(
            "task_unit_weight_not_one_per_unit",
            "error",
            f"`unit_weight`: the weights of {len(off)} of {len(sums)} units ({unit.unit!r}) do not sum to 1 "
            f"(e.g. {off.index[0]!r}: {off.iloc[0]:.6g}); each unit must count once (MET-17).",
            hint=f'Build it as `1.0 / df.groupby("{unit.unit}")["{unit.unit}"].transform("size")`.',
        )
    units = df[unit.unit].to_numpy()
    split = [
        f"r{repeat}/f{fold}"
        for repeat, fold, train_idx, test_idx in ctx.flat_splits
        if len(set(units[train_idx]) & set(units[test_idx]))
    ]
    if split:
        yield CheckResult(
            "task_unit_weight_unit_split",
            "warning",
            f"`unit_weight`: a unit ({unit.unit!r}) has rows on both sides of {len(split)} split(s) ({split[0]}, ...): "
            "its vote is shared between training and test.",
            hint="Group the splits by the unit (or a coarser group that contains it), or accept with the reason.",
        )


def _weight_findings(ctx: _Ctx) -> Iterator[CheckResult]:
    """The task's training weight (``sample_weight``) is the metric's row weight (MET-15) or declared for training
    alone (MET-16), and each weight holds finite, non-negative values with weight on every split side; a weighted
    Poisson target rebuilds whole counts; a feature named like an amount at risk is explained when the task declares no
    weight (LEAK-41).
    """
    from data_foundry.metrics import row_weight_column  # noqa: PLC0415 - data_foundry.definition imports this module

    task = ctx.task
    spec = task.objective_metric
    sample_weight = getattr(task, "sample_weight", None)
    row_weight = row_weight_column(spec)
    if sample_weight is not None and sample_weight != row_weight and training_only_weight(task) is None:
        yield CheckResult(
            "task_sample_weight_not_metric_weight",
            "error",
            f"`sample_weight={sample_weight!r}` is not the row weight the metric {spec.name!r} reads "
            f"({row_weight!r}): models would train on another weighting than the score uses (MET-15).",
            hint="Declare `fit=True` on the scoring column the metric weights by instead, or, for a weight meant for "
            'training alone, declare its scoring column `used_by="training"` (MET-16).',
        )
    unit = getattr(task, "unit_weight", None)
    if unit is not None:
        yield from _unit_weight_findings(ctx, unit)
    if row_weight is not None and sample_weight != row_weight and (unit is None or unit.column != row_weight):
        trains = "the task declares no `sample_weight`: models train unweighted"
        if sample_weight is not None:
            trains = f"models train with {sample_weight!r}"
        yield CheckResult(
            "task_metric_weight_without_sample_weight",
            "warning",
            f"The metric weights rows by {row_weight!r}, but {trains}. A realized amount at risk (time insured) must "
            "also be the training weight (MET-15).",
            hint=f"Declare the scoring column `{row_weight}` with `fit=True`, or accept the warning when the weight is "
            "a function of the features (a sum insured, an asset's weight).",
        )
    weight_columns = [c for c in dict.fromkeys((sample_weight, row_weight)) if c is not None]
    for column in weight_columns:
        yield from _weight_column_findings(ctx, column, scored=column == row_weight)
    if not weight_columns and ctx.df is not None:
        excluded = {ctx.target, *ctx.columns_of(task.group_on), *(c.column for c in task.scoring_columns)}
        suspects = sorted(
            c
            for c in ctx.df.columns
            if c not in excluded and _EXPOSURE_NAME.search(str(c)) and pd.api.types.is_numeric_dtype(ctx.df[c])
        )
        if suspects:
            yield CheckResult(
                "task_feature_looks_like_exposure",
                "warning",
                f"Feature(s) {suspects} look like an amount at risk (time insured, area swept). A realized one is cut "
                "by the outcome and never a feature; it is the rate's denominator and the weight (LEAK-41, MET-15).",
                hint="Say in the notes what the column is (planned or realized) and accept the warning, or ship the "
                "rate with the column as its weight scoring column, `fit=True`.",
            )


def _weight_column_findings(ctx: _Ctx, column: str, *, scored: bool) -> Iterator[CheckResult]:
    """One weight column (the training weight, the metric's row weight, or both) holds finite values >= 0 with weight
    on every split side; the metric's weight of a mean deviance is positive (a rate's denominator), and under a Poisson
    deviance target x weight rebuilds whole counts. A weight for training alone (``scored=False``) only trains.
    """
    if ctx.df is None or column not in ctx.df.columns:
        return
    spec = ctx.task.objective_metric
    weights = pd.to_numeric(ctx.df[column], errors="coerce").to_numpy(dtype=float)
    problems = []
    bad = ~np.isfinite(weights)
    if bad.any():
        problems.append(f"{int(bad.sum())} missing or non-finite")
    if (weights < 0).any():
        problems.append(f"{int((weights < 0).sum())} negative")
    if scored and spec.name in _MEAN_DEVIANCES and (weights == 0).any():
        problems.append(f"{int((weights == 0).sum())} zero (a rate needs a positive denominator)")
    empty = [
        f"r{repeat}/f{fold} {side}"
        for repeat, fold, train_idx, test_idx in ctx.flat_splits
        for side, idx in (("train", train_idx), ("test", test_idx))
        if len(idx) and not np.nansum(np.clip(weights[idx], 0, None)) > 0
    ]
    if empty:
        problems.append(f"no weight on {', '.join(empty[:3])}")
    if problems:
        yield CheckResult(
            "task_weight_invalid",
            "error",
            f"The weight column {column!r} has {'; '.join(problems)}: a row weight is a finite number >= 0 with "
            "weight on every split side.",
        )
    if scored and spec.name == "mean_poisson_deviance" and ctx.target in ctx.df.columns and not bad.any():
        totals = pd.to_numeric(ctx.df[ctx.target], errors="coerce").to_numpy(dtype=float) * weights
        off = np.abs(totals - np.round(totals)) > 1e-6 * np.maximum(1.0, np.abs(totals))
        if off.any():
            yield CheckResult(
                "task_rate_count_not_whole",
                "warning",
                f"target x {column!r} is not a whole count on {int(off.sum())} row(s): a Poisson rate weighted by "
                "its denominator should rebuild the count it was divided from.",
                hint="Check that the target is the count divided by this weight, or accept with the reason.",
            )


def _metric_computes_findings(ctx: _Ctx) -> Iterator[CheckResult]:
    """The metric computes a finite value on domain-valid test predictions for each split."""
    from data_foundry.metrics import METRICS, dummy_prediction, is_finite, score  # noqa: PLC0415

    spec = ctx.task.objective_metric
    if spec.name not in METRICS:
        return
    if any(c not in ctx.df.columns for c in [ctx.target, *spec.inputs.values()]):
        return
    target = ctx.df[ctx.target]
    labels = list(target.cat.categories) if isinstance(target.dtype, pd.CategoricalDtype) else None
    prediction = spec.prediction
    domain = METRICS[spec.name].prediction_domain
    y = target.to_numpy()
    failures = []
    for repeat, fold, train_idx, test_idx in ctx.flat_splits:
        if not len(test_idx) or not len(train_idx):
            continue
        rows = test_idx
        if len(rows) > METRIC_CHECK_TEST_ROWS:
            rows = np.sort(np.random.default_rng(0).choice(rows, METRIC_CHECK_TEST_ROWS, replace=False))
        try:
            y_pred = dummy_prediction(
                prediction, y[train_idx], len(rows), labels=labels, seed=repeat * 1000 + fold, domain=domain
            )
            inputs = {role: ctx.df[column].to_numpy()[rows] for role, column in spec.inputs.items()}
            with warnings.catch_warnings():  # an undefined score (one class in the test side) is the finding
                warnings.simplefilter("ignore")
                value = score(spec, y[rows], y_pred, labels=labels, **inputs)
        except Exception as error:  # noqa: BLE001 - any failure to compute is the finding
            failures.append(f"r{repeat}/f{fold}: {type(error).__name__}: {error}")
            continue
        if not is_finite(value):
            failures.append(f"r{repeat}/f{fold}: {value}")
    if failures:
        yield CheckResult(
            "task_metric_not_computable",
            "error",
            f"Metric {spec.name!r} gives no finite value on a test prediction of {len(failures)} split(s): "
            f"{'; '.join(failures[:3])}.",
            hint="A test side with a single class, a negative target for rmsle, or a constant group breaks the "
            "metric on that split.",
        )


@_check
def _check_stratify_column(ctx: _Ctx) -> Iterator[CheckResult]:
    """``stratify_on`` must name a discrete, complete column of a classification-style task."""
    task = ctx.task
    columns = ctx.columns_of(task.stratify_on)
    if not columns or ctx.df is None:
        return

    if not task.is_classification:
        yield CheckResult(
            "task_stratify_on_regression",
            "warning",
            f"`stratify_on={task.stratify_on!r}` is set but `problem_type` is {task.problem_type!r}.",
            hint="Stratification needs a discrete column. For regression, either drop `stratify_on` or confirm it "
            "names a discrete feature (not the target) that the splits should be balanced on.",
        )

    for column in columns:
        if not ctx.has_column(column):
            continue
        series = ctx.df[column]
        n_unique = int(series.nunique(dropna=True))
        is_discrete = isinstance(series.dtype, pd.CategoricalDtype) or pd.api.types.is_bool_dtype(series)
        if not is_discrete and (not pd.api.types.is_integer_dtype(series) or n_unique > 50):
            yield CheckResult(
                "task_stratify_dtype",
                "error",
                f"`stratify_on={column!r}` has dtype {series.dtype} with {n_unique} distinct values — "
                "not a discrete column.",
                hint="Stratified splitters need a categorical / low-cardinality integer column.",
            )
            continue
        if int(series.isna().sum()):
            yield CheckResult(
                "task_stratify_missing_values",
                "error",
                f"`stratify_on={column!r}` has {int(series.isna().sum()):,} missing value(s).",
                hint="Stratified splitters cannot handle NaN in the stratification column.",
            )
        if n_unique > 50:
            yield CheckResult(
                "task_stratify_high_cardinality",
                "warning",
                f"`stratify_on={column!r}` has {n_unique} distinct values.",
                hint="High-cardinality stratification produces near-deterministic splits; usually you want the "
                "target column.",
            )


@_check
def _check_time_column(ctx: _Ctx) -> Iterator[CheckResult]:
    """``time_on`` / ``group_time_on`` must be sortable, complete, and (for splits) sorted."""
    task = ctx.task
    for field_name in ("time_on", "group_time_on"):
        column = getattr(task, field_name)
        if column is None or not ctx.has_column(column):
            continue
        series = ctx.df[column]
        values = ctx.numeric_time(column)
        if values is None:
            yield CheckResult(
                f"task_{field_name}_dtype",
                "error",
                f"`{field_name}={column!r}` has dtype {series.dtype} — expected datetime, period, or numeric.",
                hint="Convert dates to datetime (`YYYY-MM-DD`) or reconstruct a numeric time index; consumers "
                "assert this dtype when deriving validation splits.",
            )
            continue
        n_missing = int(np.isnan(values).sum())
        if n_missing:
            yield CheckResult(
                f"task_{field_name}_missing_values",
                "error",
                f"`{field_name}={column!r}` has {n_missing:,} missing value(s).",
                hint="A row without a time stamp cannot be placed in a temporal split; drop or impute it.",
            )
        n_unique = int(series.nunique(dropna=True))
        if n_unique < 2:
            yield CheckResult(
                f"task_{field_name}_constant",
                "error",
                f"`{field_name}={column!r}` has {n_unique} distinct value(s).",
            )
        elif n_unique < 10:
            yield CheckResult(
                f"task_{field_name}_few_unique",
                "warning",
                f"`{field_name}={column!r}` has only {n_unique} distinct time points.",
                hint="Consumers derive inner validation folds by cutting the time axis into intervals; too few "
                "time points makes that degenerate.",
            )

    if task.time_on is not None and ctx.has_column(task.time_on):
        values = ctx.numeric_time(task.time_on)
        if values is not None:
            values = values[~np.isnan(values)]  # missing time stamps are reported above
        if values is not None and not np.all(values[:-1] <= values[1:]):
            yield CheckResult(
                "task_time_on_not_sorted",
                "warning",
                f"Dataset is not sorted ascending by `time_on={task.time_on!r}`.",
                hint="Temporal data should be sorted chronologically (curation guidelines): "
                "`df = df.sort_values(time_on).reset_index(drop=True)` before building the splits. Expected only "
                "when a split step reduced the frame per split afterwards — "
                "the per-fold leakage check is what actually guards the protocol.",
            )


@_check
def _check_group_columns(ctx: _Ctx) -> Iterator[CheckResult]:
    """Group structure sanity: how many groups a test fold holds, missing group keys, and whether the declared
    ``group_labels`` fit the data. A group key with one group per row is an identifier
    (:func:`_identifier_findings`).
    """
    task = ctx.task
    group_columns = ctx.columns_of(task.group_on)
    if not group_columns or ctx.df is None:
        return
    if any(not ctx.has_column(c) for c in group_columns):
        return

    codes = ctx.group_codes()
    if codes is None:
        return
    n_groups = int(codes.max()) + 1 if len(codes) else 0
    yield from _test_group_findings(ctx, codes, n_groups)

    n_missing = int(ctx.df[group_columns].isna().any(axis=1).sum())
    if n_missing:
        yield CheckResult(
            "task_group_on_missing_values",
            "warning",
            f"`group_on={task.group_on!r}` has {n_missing:,} row(s) with a missing group value.",
            hint="The grouped split builder refuses a missing group key: fill the key (from the source) or drop "
            "those rows in the definition.",
        )

    if ctx.has_column(ctx.target):
        yield from _group_label_findings(ctx, codes, n_groups)


MIN_GROUPS = 10
"""Fewer groups in all make a grouped split coarse: every fold holds a handful of them."""

GROUP_FLOOR = 3
"""The fewest groups a grouped split may rest on.

Below three, a held-out score rests on one or two units, so a disagreement between them cannot be read as a
difference between methods rather than as one odd unit, and no number of repeats mends it. The split tree's
enough-groups check sends a dataset with fewer to the random branch beside the grouped one
(``ForcedIIDFromGrouped``), which names the overlap it accepts in the group basis -- but only where a random split
still represents the task. Where the rows of a group inform each other, so that an IID split scores far above the
grouped one, no split represents it and the dataset is retired instead.
"""


def _test_group_findings(ctx: _Ctx, codes: np.ndarray, n_groups: int) -> Iterator[CheckResult]:
    """Few groups: fewer than :data:`MIN_GROUPS` in all, or a test fold of a format-2 grouped split with fewer than
    :data:`~data_foundry.checks.groups.MIN_TEST_GROUPS`. One cause, one finding: few groups in all leave every fold
    few.
    """
    per_fold = (
        [len(np.unique(codes[test])) for _r, _f, _train, test in ctx.flat_splits]
        if ctx.container.grouping is not None
        else []
    )
    low, high = (min(per_fold), max(per_fold)) if per_fold else (None, None)
    # The floor counts the groups a score can rest on: those held out in some fold. Groups that train in every
    # fold (a reference library beside two test specimens) add none.
    held_out = (
        len(np.unique(np.concatenate([codes[test] for _r, _f, _train, test in ctx.flat_splits])))
        if per_fold
        else n_groups
    )
    if held_out < min(GROUP_FLOOR, ctx.n_rows):
        # Below the floor the warning below has nothing useful to add: the split itself is the finding.
        counted = (
            f"yields only {n_groups} groups"
            if held_out == n_groups
            else f"holds out only {held_out} of its {n_groups} groups in any fold"
        )
        yield CheckResult(
            "groups_below_floor",
            "error",
            f"`group_on={ctx.task.group_on!r}` {counted}, below the floor of {GROUP_FLOOR}: a "
            "held-out score rests on one or two units, so a disagreement between them cannot be read as a "
            "difference between methods rather than as one odd unit.",
            hint="Leave the grouped branch for the random one beside it in the split tree "
            "(`ForcedIIDFromGrouped`), naming the overlap it accepts in the group basis; that the data holds no "
            "more groups is the reason to leave the branch, not a reason to stay on it. Check first that a random "
            "split still represents the task (`data-foundry probe group`): where an IID split scores far above the "
            "grouped one, the rows of a group inform each other and the dataset is retired instead.",
        )
        return
    few_in_all = n_groups < min(MIN_GROUPS, ctx.n_rows)  # one group per row is an identifier, reported apart
    few_per_fold = low is not None and low < MIN_TEST_GROUPS
    if not (few_in_all or few_per_fold):
        return
    parts = [f"`group_on={ctx.task.group_on!r}` yields only {n_groups} groups"] if few_in_all else []
    if few_per_fold:
        parts.append(
            f"a test fold holds {low} groups ({low}-{high} per fold, {n_groups} groups in all): a score per group "
            "rests on few independent units, and a score per row on not many more"
        )
    message = "; ".join(parts)
    yield CheckResult(
        "groups_test_groups_few",
        "warning",
        message[:1].upper() + message[1:] + ".",
        hint="Few groups make a grouped split coarse and its scores vary. Keep the dataset only if its signal across "
        "groups is real (`data-foundry probe group`), and accept the warning "
        "with that reason.",
    )


def _group_label_findings(ctx: _Ctx, codes: np.ndarray, n_groups: int) -> Iterator[CheckResult]:
    """The declared ``group_labels`` against the data: ``per_group`` with groups of several labels (an error), or a
    format-2 ``per_sample`` grouping whose groups with two or more rows nearly all hold a single label (a warning).
    """
    labels = ctx.task.group_labels
    grouping = ctx.container.grouping
    per_sample = grouping is not None and grouping.labels == "per_sample"
    if labels != "per_group" and not per_sample:
        return
    target_codes = pd.factorize(ctx.df[ctx.target].astype("string"), use_na_sentinel=False)[0]
    per_group_unique = pd.Series(target_codes).groupby(codes, observed=True).nunique()
    if labels == "per_group":
        n_multi = int((per_group_unique > 1).sum())
        if n_multi:
            yield CheckResult(
                "task_group_labels_mismatch",
                "error",
                f"`group_labels='per_group'` but {n_multi:,} of {n_groups:,} groups carry more than one target value.",
                hint="Either the task has one label per sample (`group_labels='per_sample'`) or the group column "
                "is wrong.",
            )
        return
    # a single-row group has one label by construction: only groups with two or more rows count
    sizes = np.bincount(codes)
    multi_row = per_group_unique[sizes[per_group_unique.index] > 1]
    share = float((multi_row <= 1).mean()) if len(multi_row) else 1.0
    if share >= CONSTANT_LABEL_SHARE:
        yield CheckResult(
            "task_group_labels_mismatch",
            "warning",
            f"`labels='per_sample'`, yet {share:.1%} of the groups with two or more rows have a single label "
            f"({int((multi_row > 1).sum()):,} of {len(multi_row):,} have several).",
            hint="If the label is one per group by construction, declare `labels='per_group'`; otherwise say in the "
            "definition why it may differ within a group.",
        )


# --- 3. Splits against the DataFrame -------------------------------------------------
@_check
def _check_splits_index_bounds(ctx: _Ctx) -> Iterator[CheckResult]:
    """Split indices must be positional indices into the dataset."""
    if ctx.df is None:
        return
    offenders: list[str] = []
    for repeat_i, folds in ctx.splits_metadata.splits.items():
        for fold_i, (train_idx, test_idx) in folds.items():
            for label, indices in (("train", train_idx), ("test", test_idx)):
                array = np.asarray(indices, dtype=np.int64)
                if array.size and (array.min() < 0 or array.max() >= ctx.n_rows):
                    offenders.append(f"r{repeat_i}f{fold_i}/{label} in [{array.min()}, {array.max()}]")
    if offenders:
        yield CheckResult(
            "splits_index_out_of_bounds",
            "error",
            f"{len(offenders)} split(s) index outside [0, {ctx.n_rows - 1}]: {offenders[:5]}.",
            hint="Split indices are positional. Build them from a `reset_index(drop=True)` frame, and never after "
            "filtering rows.",
        )


@_check
def _check_splits_disjointness(ctx: _Ctx) -> Iterator[CheckResult]:
    """Within a fold: train and test disjoint, no repeated indices."""
    overlapping: list[str] = []
    repeated: list[str] = []
    for repeat_i, fold_i, train, test in ctx.flat_splits:
        if np.intersect1d(train, test, assume_unique=False).size:
            overlapping.append(f"r{repeat_i}f{fold_i}")
        for label, array in (("train", train), ("test", test)):
            if np.unique(array).size != array.size:
                repeated.append(f"r{repeat_i}f{fold_i}/{label}")
    if overlapping:
        yield CheckResult(
            "splits_train_test_overlap",
            "error",
            f"{len(overlapping)} fold(s) share rows between train and test: {overlapping[:5]}.",
        )
    if repeated:
        yield CheckResult(
            "splits_duplicate_indices",
            "error",
            f"{len(repeated)} split index list(s) contain repeated indices: {repeated[:5]}.",
        )


@_check
def _check_splits_coverage(ctx: _Ctx) -> Iterator[CheckResult]:
    """Which rows the splits actually use, and how often each row is tested."""
    if ctx.df is None or not ctx.flat_splits:
        return
    used = np.zeros(ctx.n_rows, dtype=bool)
    tested = np.zeros(ctx.n_rows, dtype=bool)
    for _repeat_i, _fold_i, train, test in ctx.flat_splits:
        used[train] = True
        used[test] = True
        tested[test] = True

    n_unused = int((~used).sum())
    if n_unused:
        share = n_unused / ctx.n_rows
        temporal = ctx.regime == "temporal_non_iid"
        yield CheckResult(
            "splits_rows_unused",
            "info" if temporal else "error",
            f"{n_unused:,} row(s) ({share:.1%}) appear in no train and no test set.",
            hint="Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps "
            "out of every training side); say why in `splits_comment`."
            if temporal
            else "An IID or grouped split covers every row: drop the unused rows so the shipped frame matches what "
            "is evaluated, or fix the split.",
        )

    # Only k-fold-shaped splits (>1 fold per repeat) promise to test every row; a single
    # train/test split per repeat deliberately leaves most rows in train only. Splits fitted to a row budget test on
    # a sample of each fold's third by design, and the container records the budget.
    n_folds_per_repeat = {len(folds) for folds in ctx.splits_metadata.splits.values()}
    budgeted = ctx.splits_metadata.row_budget is not None
    if ctx.regime != "temporal_non_iid" and n_folds_per_repeat != {1} and not budgeted:
        n_never_tested = int((~tested).sum())
        if n_never_tested:
            yield CheckResult(
                "splits_rows_never_tested",
                "warning",
                f"{n_never_tested:,} row(s) ({n_never_tested / ctx.n_rows:.1%}) are never in a test set, although "
                "the splits look like cross-validation.",
                hint="In k-fold CV every row is tested exactly once per repeat; check the split construction.",
            )


@_check
def _check_splits_class_coverage(ctx: _Ctx) -> Iterator[CheckResult]:
    """Every fold holds the classes its metric and its model need, and no class is too rare to spread over the
    folds: ``splits_test_single_class`` and ``splits_class_missing``
    (:func:`data_foundry.checks.task.fold_class_findings`).
    """
    from data_foundry.checks.task import fold_class_findings  # noqa: PLC0415 - the metrics registry imports this

    task = ctx.task
    if not task.is_classification or ctx.df is None or not ctx.has_column(ctx.target):
        return
    spec = getattr(task, "objective_metric", None)
    metric = spec.name if spec is not None else getattr(task, "objective_metric_name", None)
    n_folds_max = max((len(folds) for folds in ctx.splits_metadata.splits.values()), default=1)
    folds = [(f"r{repeat}f{fold}", train, test) for repeat, fold, train, test in ctx.flat_splits]
    yield from fold_class_findings(
        ctx.df[ctx.target],
        folds,
        binary=task.problem_type == "binary_classification",
        metric=metric,
        min_rows=max(5, n_folds_max),
    )


@_check
def _check_splits_temporal(ctx: _Ctx) -> Iterator[CheckResult]:
    """Temporal splits: no future leakage, and folds ordered newest-first."""
    task = ctx.task
    if task.time_on is None or ctx.df is None or not ctx.has_column(task.time_on):
        return
    values = ctx.numeric_time(task.time_on)
    if values is None:
        return

    leaking: list[str] = []
    test_end: list[tuple[str, float]] = []
    for repeat_i, fold_i, train, test in ctx.flat_splits:
        if not train.size or not test.size or np.isnan(values[train]).all() or np.isnan(values[test]).all():
            continue  # missing time stamps are reported by _check_time_column
        train_max = np.nanmax(values[train])
        test_min = np.nanmin(values[test])
        if not train_max < test_min:
            leaking.append(f"r{repeat_i}f{fold_i}")
        test_end.append((f"r{repeat_i}f{fold_i}", float(np.nanmax(values[test]))))

    if leaking:
        yield CheckResult(
            "splits_temporal_leakage",
            "error",
            f"{len(leaking)} fold(s) train on rows that are not strictly older than their test rows: {leaking[:5]}.",
            hint="A temporal split must satisfy max(train time) < min(test time); otherwise the benchmark "
            "measures temporal leakage instead of generalization.",
        )

    if len(test_end) > 1:
        ends = [value for _label, value in test_end]
        if not all(a >= b for a, b in itertools.pairwise(ends)):
            newest = max(test_end, key=lambda item: item[1])[0]
            yield CheckResult(
                "splits_temporal_order",
                "warning",
                f"Temporal folds are not ordered by descending test time — the newest test window is {newest}, "
                f"not the first split ({test_end[0][0]}).",
                hint="Convention: the first split holds the most recent test time point (most training data, "
                "most representative); order the rest by descending test time.",
            )

    n_folds_per_repeat = {len(folds) for folds in ctx.splits_metadata.splits.values()}
    if n_folds_per_repeat and n_folds_per_repeat != {1}:
        yield CheckResult(
            "splits_temporal_layout",
            "info",
            f"Temporal splits use {sorted(n_folds_per_repeat)} fold(s) per repeat.",
            hint="Shipped temporal tasks put each time window in its own repeat with a single fold "
            "(`splits[window] = {0: (train_idx, test_idx)}`).",
        )


LABEL_TIME_COPY = 0.99
"""A feature whose rank correlation with a time that dates the label reaches this (in size) carries that time."""


@_check
def _check_label_time(ctx: _Ctx) -> Iterator[CheckResult]:
    """A time that dates the label (``time_of="label"``, the task's time column or the order inside a group): no gap
    for the label's delay, a prediction time that is a present model input and not after the label, and no other
    feature that copies the label time.
    """
    task = ctx.task
    grouping = getattr(task, "grouping", None)
    label_times = []  # (column, its prediction time, where it is declared)
    if getattr(task, "time_of", None) == "label" and task.time_on is not None:
        label_times.append((task.time_on, getattr(task, "prediction_time", None), "time_on"))
    if grouping is not None and getattr(grouping, "time_of", None) == "label" and grouping.time_on is not None:
        label_times.append((grouping.time_on, grouping.prediction_time, "grouping.time_on"))
    if not label_times or ctx.df is None:
        return
    gap = getattr(ctx.splits_metadata, "time_gap", None)
    if gap and getattr(task, "time_of", None) == "label":
        yield CheckResult(
            "task_label_time_gap",
            "warning",
            f"The splits leave a gap ({gap:g} {ctx.splits_metadata.time_gap_unit}) on a time that dates the label "
            f"(`{task.time_on}`).",
            hint="A split on when the label became known trains only on labels known at each window's start, which "
            "is what a gap for the label's delay simulates (SPLIT-10). Drop the gap, or accept this warning with the "
            "planning or refit delay it stands for.",
        )
    excluded = non_feature_columns(task)
    rows = np.arange(ctx.n_rows)
    if len(rows) > FEATURE_SAMPLE_ROWS:
        rows = np.sort(np.random.default_rng(0).choice(rows, FEATURE_SAMPLE_ROWS, replace=False))
    for column, prediction_time, field_name in label_times:
        if not ctx.has_column(column):
            continue
        if prediction_time is not None:
            yield from _check_prediction_time(ctx, column, prediction_time, field_name, excluded)
        copies = _label_time_copies(ctx, column, {*excluded, prediction_time}, rows)
        if copies:
            yield CheckResult(
                "task_label_time_copy_is_feature",
                "warning",
                f"Feature(s) {', '.join(copies[:5])} follow the time that dates the label (`{column}`, "
                f"{field_name}; rank correlation at least {LABEL_TIME_COPY} in size): the model reads that time "
                "through them.",
                hint="Drop the copy (date parts, a row id in the same order); a time the actor holds is the "
                "prediction time (`prediction_time=...`), or accept this warning with the reason the actor holds it.",
            )


def _label_time_copies(ctx: _Ctx, column: str, skip: set, rows: np.ndarray) -> list[str]:
    """The numeric or date features whose rank correlation with the label time ``column`` reaches
    :data:`LABEL_TIME_COPY` in size, as ``name (rho)``, read on ``rows``.
    """
    time = ctx.numeric_time(column)
    if time is None:
        return []
    time_rank = pd.Series(time[rows]).rank()
    copies = []
    for other in ctx.df.columns:
        values = None if other in skip or other == column else ctx.numeric_time(other)
        if values is None:
            continue
        rho = time_rank.corr(pd.Series(values[rows]).rank())  # Pearson on ranks: Spearman, missing pairs left out
        if np.isfinite(rho) and abs(rho) >= LABEL_TIME_COPY:
            copies.append(f"{other} ({rho:+.3f})")
    return copies


def _check_prediction_time(
    ctx: _Ctx, label_time: str, prediction_time: str, field_name: str, excluded: set[str]
) -> Iterator[CheckResult]:
    """The prediction time beside a label time: a column of the frame, a model input, and not after the label."""
    if not ctx.has_column(prediction_time):
        yield CheckResult(
            "task_prediction_time_missing",
            "error",
            f"The prediction time `{prediction_time}` (beside `{field_name}={label_time!r}`) is not a column.",
        )
        return
    if prediction_time in excluded:
        yield CheckResult(
            "task_prediction_time_not_feature",
            "error",
            f"The prediction time `{prediction_time}` is a target, group, scoring or label-time column: the actor "
            "holds it, so it is a model input.",
        )
    series, label = ctx.df[prediction_time], ctx.df[label_time]
    if not (pd.api.types.is_datetime64_any_dtype(series) and pd.api.types.is_datetime64_any_dtype(label)):
        return  # an order (a row number) and a date share no scale to compare
    after = int((series > label).sum())
    if after:
        yield CheckResult(
            "task_prediction_time_after_label",
            "warning",
            f"{after:,} row(s) have the prediction time `{prediction_time}` after the label time `{label_time}`.",
            hint="A prediction point comes before the label it predicts: check the two columns, or the rows.",
        )


FEATURE_GONE = 0.95
"""A feature is gone from a side when at least this share of its rows miss it."""

FEATURE_PRESENT = 0.5
"""... and present on the other side when at most this share miss it."""

FEATURE_SAMPLE_ROWS = 100_000
"""The rows of each side read for the missing shares, drawn with a fixed seed."""


@_check
def _check_splits_feature_missing_in_test(ctx: _Ctx) -> Iterator[CheckResult]:
    """Temporal splits: a feature recorded on one side of a window and missing on the other.

    A column that stops (or starts) being recorded within the history teaches a model a feature its test rows lack
    (delivery_eta_1m: 45 features 99.6% missing from 23 November 2023, in every test window; reviews of
    2026-11-10 and 11). Each side reads up to :data:`FEATURE_SAMPLE_ROWS` rows.
    """
    if ctx.regime != "temporal_non_iid" or ctx.df is None or not ctx.flat_splits:
        return
    from data_foundry.curation_container import feature_columns  # noqa: PLC0415 - it imports the schema this uses

    columns = [c for c in feature_columns(ctx.container) if ctx.has_column(c)]
    if not columns:
        return
    rng = np.random.default_rng(0)

    def missing(rows: np.ndarray) -> pd.Series:
        if len(rows) > FEATURE_SAMPLE_ROWS:
            rows = np.sort(rng.choice(rows, FEATURE_SAMPLE_ROWS, replace=False))
        return ctx.df.iloc[rows][columns].isna().mean()

    found: dict[str, list[str]] = {}
    for repeat_i, fold_i, train, test in ctx.flat_splits:
        if not train.size or not test.size:
            continue
        on_train, on_test = missing(train), missing(test)
        gone = (on_test >= FEATURE_GONE) & (on_train <= FEATURE_PRESENT)
        new = (on_train >= FEATURE_GONE) & (on_test <= FEATURE_PRESENT)
        for column in on_test.index[gone | new]:
            found.setdefault(column, []).append(
                f"r{repeat_i}f{fold_i} {on_train[column]:.0%} missing in train, {on_test[column]:.0%} in test"
            )
    if found:
        listed = "; ".join(f"`{c}` ({found[c][0]})" for c in list(found)[:5])
        yield CheckResult(
            "splits_feature_missing_in_test",
            "warning",
            f"{len(found)} feature(s) recorded on one side of a window and missing on the other: {listed}"
            + (f"; and {len(found) - 5} more" if len(found) > 5 else "")
            + ".",
            hint="A column that stops or starts being recorded within the history: models learn it on one side only. "
            "Name it in `curation_comments` and raise it for the curator (drop it, keep it, or start the data at the "
            "change); accept this warning only with the curator's decision.",
        )


RARE_MODE_SHARE = 0.9
"""A feature is mostly one value when that value holds at least this share of a train side's recorded rows."""

RARE_SHIFT = 0.5
"""... and its other values shift when their share in the test window is under half, or more than one and a half
times, their share on the train side."""

RARE_MIN_ROWS = 20
"""The test window must expect at least this many rows of the other values (their train share times the window's
recorded rows), so that a small window's noise does not warn."""


def _dominant(values: pd.Series) -> tuple[object, float]:
    """The most common value of ``values`` (no missing values) and its share; a number at least half the rows hold is
    their median, so a numeric column needs no count of its values.
    """
    if pd.api.types.is_numeric_dtype(values) and not pd.api.types.is_bool_dtype(values):
        middle = values.median()
        share = float((values == middle).mean())
        if share >= 0.5:
            return middle, share
    counts = values.value_counts()
    return counts.index[0], float(counts.iloc[0] / len(values))


def _rare_shifts(on_train: pd.DataFrame, on_test: pd.DataFrame) -> dict[str, str]:
    """The columns mostly one value on ``on_train`` whose other values are much rarer or more common on ``on_test``,
    each with its two shares.
    """
    shifts = {}
    for column in on_train.columns:
        seen = on_train[column].dropna()
        if seen.empty:
            continue
        value, share = _dominant(seen)
        other_train = 1.0 - share
        tested = on_test[column].dropna()
        if share < RARE_MODE_SHARE or other_train * len(tested) < RARE_MIN_ROWS:
            continue
        other_test = float((tested != value).mean())
        if other_test < other_train * RARE_SHIFT or other_test > other_train * (1 + RARE_SHIFT):
            shifts[column] = (
                f"{other_train:.2%} of the train rows other than {value}, {other_test:.2%} of the test rows"
            )
    return shifts


@_check
def _check_splits_feature_rare_rate_shift(ctx: _Ctx) -> Iterator[CheckResult]:
    """Temporal splits: a feature that is mostly one value whose other values become much rarer or more common in a
    test window.

    A zero-coded column that is recorded less often from some date on has no missing value for
    ``splits_feature_missing_in_test`` and, nine tenths one value, no deciles the window statistics' PSI can tell
    apart: lt_vehicle_loan_default_prediction's seven guarantor-account columns are non-zero on 3.51% of the rows
    before 5 October 2018 and on 1.07% after (review of 2026-11-27; this check, Lennart, 2026-11-29). Each side reads
    up to :data:`FEATURE_SAMPLE_ROWS` rows. An info, not a warning: it also fires on real shifts of the population
    (bank_marketing's `pdays`, 8.7% to 42% of the rows), on most temporal tables.
    """
    if ctx.regime != "temporal_non_iid" or ctx.df is None or not ctx.flat_splits:
        return
    from data_foundry.curation_container import feature_columns  # noqa: PLC0415 - it imports the schema this uses

    columns = [c for c in feature_columns(ctx.container) if ctx.has_column(c)]
    if not columns:
        return
    rng = np.random.default_rng(0)

    def sample(rows: np.ndarray) -> pd.DataFrame:
        if len(rows) > FEATURE_SAMPLE_ROWS:
            rows = np.sort(rng.choice(rows, FEATURE_SAMPLE_ROWS, replace=False))
        return ctx.df.iloc[rows][columns]

    found: dict[str, list[str]] = {}
    for repeat_i, fold_i, train, test in ctx.flat_splits:
        if not train.size or not test.size:
            continue
        for column, shift in _rare_shifts(sample(train), sample(test)).items():
            found.setdefault(column, []).append(f"r{repeat_i}f{fold_i} {shift}")
    if found:
        listed = "; ".join(f"`{c}` ({found[c][0]})" for c in list(found)[:5])
        yield CheckResult(
            "splits_feature_rare_rate_shift",
            "info",
            f"{len(found)} feature(s) mostly one value whose other values become much rarer or more common in a test "
            f"window: {listed}" + (f"; and {len(found) - 5} more" if len(found) > 5 else "") + ".",
            hint="A change of recording (a zero-coded column filled less often from some date on, which the missing "
            "check cannot see) or of the population (a real shift the windows should test). For a change of "
            "recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, "
            "drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).",
        )


@_check
def _check_splits_groups(ctx: _Ctx) -> Iterator[CheckResult]:
    """Grouped splits: no group may appear in both train and test of a fold."""
    if ctx.task.group_on is None:
        return
    codes = ctx.group_codes()
    if codes is None:
        return
    leaking: list[str] = []
    for repeat_i, fold_i, train, test in ctx.flat_splits:
        if np.intersect1d(np.unique(codes[train]), np.unique(codes[test]), assume_unique=True).size:
            leaking.append(f"r{repeat_i}f{fold_i}")
    if leaking:
        yield CheckResult(
            "splits_group_leakage",
            "error",
            f"{len(leaking)} fold(s) share a `group_on` value between train and test: {leaking[:5]}.",
            hint="A grouped split must keep every group entirely in one side of the split.",
        )


@_check
def _check_splits_protocol_v2(ctx: _Ctx) -> Iterator[CheckResult]:
    """Format 2: the v2 split protocol (:func:`data_foundry.checks.protocol.protocol_checks`)."""
    if ctx.container.format_version < 2:
        return
    yield from protocol_checks(ctx.container)


# --- 4. Dataset metadata coherence ---------------------------------------------------
@_check
def _check_temporal_metadata(ctx: _Ctx) -> Iterator[CheckResult]:
    """A temporal task must declare its prediction horizon, and vice versa."""
    task = ctx.task
    splits_metadata = ctx.splits_metadata
    if task.time_on is not None and splits_metadata.time_horizon is None:
        yield CheckResult(
            "meta_time_horizon_missing",
            "error",
            f"`time_on={task.time_on!r}` makes this a temporal task, but `time_horizon` is not set.",
            hint="Record the prediction horizon you chose for the test windows (e.g. `time_horizon=6, "
            "time_horizon_unit='weeks'`) — it is part of the task definition, not an optional note.",
        )
    if task.time_on is None and splits_metadata.time_horizon is not None:
        yield CheckResult(
            "meta_time_horizon_without_time_on",
            "error",
            f"`time_horizon={splits_metadata.time_horizon!r}` is set but the task has no `time_on` column.",
        )
    if task.time_on is None and splits_metadata.time_gap is not None:
        yield CheckResult(
            "meta_time_gap_without_time_on",
            "error",
            f"`time_gap={splits_metadata.time_gap!r}` is set but the task has no `time_on` column.",
        )


_DAYS_PER_UNIT = {
    "minutes": 1 / 1440,
    "hours": 1 / 24,
    "days": 1.0,
    "weeks": 7.0,
    "months": 30.44,
    "quarters": 91.31,
    "years": 365.25,
}
"""Days per calendar unit, for comparing a declared horizon with the span of a test window."""


@_check
def _check_time_horizon_plausible(ctx: _Ctx) -> Iterator[CheckResult]:
    """Cross-check the declared horizon against the observed test window."""
    task, splits_metadata = ctx.task, ctx.splits_metadata
    horizon, unit = splits_metadata.time_horizon, splits_metadata.time_horizon_unit
    if horizon is None or unit is None or task.time_on is None or ctx.df is None:
        return
    if not ctx.has_column(task.time_on) or not ctx.flat_splits:
        return
    try:
        horizon_value = float(horizon)
    except (TypeError, ValueError):
        return

    series = ctx.df[task.time_on]
    _repeat_i, _fold_i, _train, test = ctx.flat_splits[0]
    if not test.size:
        return
    test_values = series.iloc[test]

    time_unit = getattr(task, "time_unit", None)  # format 2: what one step of a numeric time column counts
    if unit == "steps":
        observed = float(test_values.nunique())
        observed_label = f"{observed:,.0f} distinct time points"
    elif pd.api.types.is_datetime64_any_dtype(series):
        if unit not in _DAYS_PER_UNIT:
            return
        observed = (test_values.max() - test_values.min()).total_seconds() / 86400 + 1
        horizon_value *= _DAYS_PER_UNIT[unit]
        observed_label = f"{observed:,.0f} days"
        unit = "days"
    elif time_unit in _DAYS_PER_UNIT and unit in _DAYS_PER_UNIT and pd.api.types.is_numeric_dtype(series):
        steps = float(test_values.max() - test_values.min()) + 1
        observed = steps * _DAYS_PER_UNIT[time_unit]
        horizon_value *= _DAYS_PER_UNIT[unit]
        observed_label = f"{steps:,.0f} {time_unit} (~{observed:,.0f} days)"
        unit = "days"
    else:
        hint = (
            "Declare what one step of the time column counts, `Temporal(..., time_unit=...)`, so the horizon can be "
            "cross-checked."
            if ctx.container.format_version >= 2
            else "Fine when the numeric values themselves are calendar units (e.g. a year column); otherwise use "
            "`time_horizon_unit='steps'` for a plain numeric time index."
        )
        yield CheckResult(
            "meta_time_horizon_unit",
            "info",
            f"`time_horizon_unit={splits_metadata.time_horizon_unit!r}` implies calendar time, but "
            f"`time_on={task.time_on!r}` has dtype {series.dtype}, so the horizon cannot be cross-checked.",
            hint=hint,
        )
        return

    if observed and not 0.5 * horizon_value <= observed <= 2.0 * horizon_value:
        yield CheckResult(
            "meta_time_horizon_mismatch",
            "warning",
            f"Declared horizon is {horizon} {splits_metadata.time_horizon_unit} (~{horizon_value:,.0f} {unit}) but "
            f"the first test window spans {observed_label}.",
            hint="Either the horizon does not describe the test windows, or the windows were built differently "
            "than documented.",
        )


@_check
def _check_data_tags(ctx: _Ctx) -> Iterator[CheckResult]:
    """``data_tags`` must agree with the split regime the task actually declares."""
    tags = set(ctx.dataset_metadata.data_tags)
    regime = ctx.regime
    expected = {
        "iid": "IID",
        "temporal_non_iid": "Temporal",
        "grouped_non_iid": "Grouped",
    }[regime]
    non_iid_tags = {"Temporal", "Grouped", "GroupedTemporal"}

    if regime == "iid":
        if "IID" not in tags and "ForcedIIDFromTemporal" not in tags:
            yield CheckResult(
                "meta_tags_missing_iid",
                "warning",
                f"Task declares no `time_on`/`group_on` (IID split) but `data_tags={sorted(tags)}` has no `IID` tag.",
            )
        wrong = tags & (non_iid_tags | {"Non-IID", "ForcedGroupedFromTemporal"})
        if wrong:
            yield CheckResult(
                "meta_tags_contradict_regime",
                "warning",
                f"`data_tags` claim {sorted(wrong)} but the task defines an IID split.",
                hint="Either set `time_on`/`group_on`, or fix the tags (`ForcedIIDFromTemporal` is the tag for "
                "temporal data shipped without a usable time index, SPLIT-8).",
            )
    else:
        if expected not in tags and "GroupedTemporal" not in tags:
            yield CheckResult(
                "meta_tags_missing_regime",
                "warning",
                f"Task defines a {regime.replace('_non_iid', '')} split but `data_tags={sorted(tags)}` lacks "
                f"`{expected}`.",
            )
        if "Non-IID" not in tags:
            yield CheckResult(
                "meta_tags_missing_non_iid",
                "warning",
                f"Task defines a non-IID split but `data_tags={sorted(tags)}` lacks `Non-IID`.",
            )
        wrong = tags & {"IID", "ForcedIIDFromTemporal"}
        if wrong:
            yield CheckResult(
                "meta_tags_contradict_regime",
                "warning",
                f"`data_tags` claim {sorted(wrong)} but the task defines a {regime.replace('_non_iid', '')} split.",
            )
        extra = (tags & non_iid_tags) - {expected, "GroupedTemporal"}
        if extra:
            yield CheckResult(
                "meta_tags_multiple_regimes",
                "warning",
                f"`data_tags` carry {sorted(tags & non_iid_tags)} — only one split regime applies (here: {expected}).",
                hint="Tag the regime that the split actually uses; describe the other structure in "
                "`curation_comments`.",
            )


_TIME_BASIS_HINTS = {
    "meta_time_basis_missing": "Declare `time_basis = TimeBasis(...)`: a use-case prototype ("
    + ", ".join(t for t in TIME_BASIS_TAGS if t not in basis_rules.HUMAN_SET_TIME_TAGS)
    + ") or a forced tag (`ForcedIIDFromTemporal`, `ForcedGroupedFromTemporal`) with the fact behind it, SPLIT-32.",
    "meta_time_basis_on_temporal": "Drop the time basis: a temporal split needs none.",
    "meta_time_basis_unattributed": "Only a person sets it (SPLIT-32): on the stationary-relation test's flat reading "
    "(`StationaryRelation`) or for a reason from the dataset's domain or use case (`AssumedStationaryRelation`); "
    "otherwise keep the forced tag.",
    "meta_time_basis_field_missing": "Name the reason (time lost, or too few periods) and what a dated release would "
    "change, as `time_basis = TimeBasis(tag, reason)` (SPLIT-8, SPLIT-32).",
    "meta_time_basis_regime": "Make the split what the tag says, or change the tag (SPLIT-8, SPLIT-35).",
    "meta_time_basis_mismatch": "The tag and the stored time basis come from one `time_basis = TimeBasis(...)`.",
    "meta_time_basis_several": "Keep the one time basis that says why the split is not temporal (SPLIT-32).",
    "meta_group_basis_missing": "Declare `group_basis = GroupBasis(reason)`: the group, why the data cannot key it, "
    "and the overlap the random split leaves (SPLIT-35).",
}


@_check
def _check_time_basis(ctx: _Ctx) -> Iterator[CheckResult]:
    """A format-2 split says why it is not temporal: its time basis (``data_foundry.time_basis``) checked as the
    definition checks it, and the date columns of data that is not split by time.

    A container just built from a definition gets the infos only: the definition refuses every error of
    :func:`~data_foundry.time_basis.problems` at import, so they are left to a container read from disk.
    """
    if ctx.container.format_version < 2:
        return
    meta = ctx.dataset_metadata
    tags = list(meta.data_tags)
    time_basis, group_basis = meta.time_basis, meta.group_basis
    task = ctx.container.task_metadata
    temporal = ctx.regime == "temporal_non_iid"
    grouped = task.grouping is not None
    for slug, severity, message in basis_rules.problems(
        tags, time_basis, group_basis, temporal=temporal, grouped=grouped
    ):
        if not (ctx.from_definition and severity == "error"):
            yield CheckResult(slug, severity, message, hint=_TIME_BASIS_HINTS.get(slug))
    if temporal or ctx.df is None:
        return
    prototypes = set(tags) & set(TIME_BASIS_TAGS)
    explained = "RetrospectiveFillIn" in prototypes or (time_basis is not None and not prototypes)
    dated = [c for c in ctx.df.columns if c != ctx.target and pd.api.types.is_datetime64_any_dtype(ctx.df[c])]
    if dated and not explained:
        yield CheckResult(
            "meta_time_present_unused",
            "info",
            f"Date columns {dated} are in the data, and the split is not temporal.",
            hint="Information for the split (SPLIT-32): the data carries dates.",
        )


@_check
def _check_bibtex(ctx: _Ctx) -> Iterator[CheckResult]:
    """Lightweight BibTeX validation of every source that has one (the publication must).

    Each must parse, balance, and define the declared key(s).
    """
    for source in ctx.dataset_metadata.sources:
        if source.role != "publication" and not (source.bibtex or "").strip():
            continue
        yield from _bibtex_findings(source.bibtex or "", source.bibtex_key, _where(ctx, source))


def _where(ctx: _Ctx, source: Source) -> str:
    """How a message names a source: the field of a format-1 container, the source of a v2 one."""
    if isinstance(ctx.dataset_metadata, DatasetMetadata):
        return "`academic_reference_bibtex`"
    return f"the BibTeX of the {source.role} source{f' {source.name!r}' if source.name else ''}"


def _bibtex_findings(bibtex: str, key: str | None, where: str) -> Iterator[CheckResult]:
    """The findings on one BibTeX text and its declared key(s); ``where`` names it in the messages."""
    declared = [k.strip() for k in (key or "").split(",") if k.strip()]

    if not bibtex.strip():
        yield CheckResult("meta_bibtex_empty", "error", f"{where} is empty.")
        return

    n_open, n_close = bibtex.count("{"), bibtex.count("}")
    if n_open != n_close:
        yield CheckResult(
            "meta_bibtex_unbalanced_braces",
            "error",
            f"{where} has {n_open} '{{' but {n_close} '}}' — it will not compile.",
        )

    entries = re.findall(r"@(\w+)\s*\{\s*([^,\s}]+)\s*,", bibtex)
    if not entries:
        yield CheckResult(
            "meta_bibtex_no_entry",
            "error",
            f"{where} contains no `@type{{key, ...}}` entry.",
            hint="Paste a real BibTeX entry (the template ships `@` as a placeholder).",
        )
        return
    entry_keys = [key for _entry_type, key in entries]

    if not declared:
        yield CheckResult(
            "meta_bibtex_key_empty",
            "error",
            f"The citation key of {where} is empty; the BibTeX defines {entry_keys}.",
            hint="Set it to the citation key(s), comma-separated for multiple entries.",
        )
    else:
        unknown = [key for key in declared if key not in entry_keys]
        if unknown:
            yield CheckResult(
                "meta_bibtex_key_not_defined",
                "error",
                f"The citation key of {where} names {unknown} but the BibTeX defines {entry_keys}.",
            )
        if len(entry_keys) != len(declared):
            yield CheckResult(
                "meta_bibtex_key_count",
                "warning",
                f"{where} defines {len(entry_keys)} entry/entries {entry_keys} but its citation key lists "
                f"{len(declared)}: {declared}.",
                hint="List every key, comma-separated, so citing the dataset pulls in all entries.",
            )

    missing_fields = [
        f"{key}: {', '.join(sorted(missing))}"
        for entry_type, key, missing in _bibtex_missing_fields(bibtex, entries)
        if missing
    ]
    if missing_fields:
        yield CheckResult(
            "meta_bibtex_fields_missing",
            "info",
            f"BibTeX entries miss recommended fields — {'; '.join(missing_fields[:5])}.",
        )

    hazards = _latex_hazards(bibtex)
    if hazards:
        yield CheckResult(
            "meta_bibtex_latex_hazard",
            "warning",
            f"{where} contains characters LaTeX treats as markup outside of `\\url{{}}`: {hazards}.",
            hint="Escape them (`\\&`, `\\%`, `\\#`, `\\_`) or wrap the value in `\\url{...}` so the citation compiles.",
        )


def _bibtex_missing_fields(bibtex: str, entries: list[tuple[str, str]]) -> list[tuple[str, str, set[str]]]:
    """Return ``(entry_type, key, missing_recommended_fields)`` per BibTeX entry."""
    recommended = {"title", "year"}
    author_like = {"author", "editor", "howpublished", "organization", "publisher"}
    bodies = re.split(r"@\w+\s*\{", bibtex)[1:]
    out = []
    for (entry_type, key), body in zip(entries, bodies, strict=False):
        present = {m.lower() for m in re.findall(r"(\w+)\s*=", body)}
        missing = recommended - present
        if not (present & author_like):
            missing.add("author")
        out.append((entry_type, key, missing))
    return out


def _latex_hazards(text: str) -> list[str]:
    r"""Return the unescaped LaTeX special characters in the typeset parts of the BibTeX.

    Citation keys and URL-ish values (``\\url{}``, ``\\href{}``, ``doi``, ``url``, ...) are
    never typeset, so special characters there are harmless and are excluded.
    """
    stripped = re.sub(r"@\w+\s*\{[^,]*,", "", text)
    stripped = re.sub(r"\\(?:url|href)\{[^}]*\}", "", stripped)
    stripped = re.sub(r"\b(?:doi|url|eprint|isbn|issn|archiveprefix)\s*=\s*\{[^}]*\}", "", stripped, flags=re.I)
    hazards = []
    for char in ("&", "%", "#"):
        if re.search(rf"(?<!\\){re.escape(char)}", stripped):
            hazards.append(char)
    # `_` is only a hazard in text mode, i.e. outside $...$.
    without_math = re.sub(r"\$[^$]*\$", "", stripped)
    if re.search(r"(?<!\\)_", without_math):
        hazards.append("_")
    return hazards


@_check
def _check_dataset_metadata_completeness(ctx: _Ctx) -> Iterator[CheckResult]:
    """Provenance fields a consumer needs: license, link, year, download recipe, no placeholders."""
    metadata = ctx.dataset_metadata

    unlicensed = [source.label() for source in metadata.sources if source.license is None]
    if unlicensed:
        yield CheckResult(
            "meta_license_unknown",
            "warning",
            f"The license is None (unknown or missing) for {unlicensed}.",
            hint="Record the license if one exists — downstream users need it to redistribute the data.",
        )

    for source in metadata.sources:
        link = (source.url or "").strip()
        if not re.match(r"(https?://|doi:|10\.\d{4})", link):
            yield CheckResult(
                "meta_source_link",
                "warning",
                f"The link of {source.label()} ({link!r}) does not look like a URL or DOI.",
            )
        year = str(source.year or "").strip()
        if (source.role == "publication" or year) and not re.fullmatch(r"(19|20)\d{2}", year):
            yield CheckResult(
                "meta_dataset_year",
                "warning",
                f"The year of {source.label()} ({source.year!r}) is not a plausible 4-digit year.",
            )

    if not (metadata.download_description or "").strip():
        yield CheckResult(
            "meta_download_description_empty",
            "warning",
            "`download_description` is empty — the raw download is not reproducible.",
        )

    if not (metadata.curation_comments or "").strip():
        yield CheckResult(
            "meta_curation_comments_empty",
            "info",
            "`curation_comments` is empty. Fine for a plain CSV read; otherwise document what you changed.",
        )

    if not (ctx.splits_metadata.splits_comment or "").strip():
        yield CheckResult(
            "meta_splits_comment_empty",
            "warning",
            "`splits_comment` is empty — the split protocol is undocumented.",
        )

    fields_to_scan = {
        "unique_name": metadata.unique_name,
        "download_description": metadata.download_description,
        **{
            f"sources[{i}].{name}": getattr(source, name)
            for i, source in enumerate(metadata.sources)
            for name in ("url", "license", "year", "bibtex", "bibtex_key", "name")
        },
        "curation_comments": metadata.curation_comments,
        "derivation": metadata.derivation,
        "target_column_name": ctx.task.target_column_name,
        **_metric_text_fields(ctx.task),
        "splits_comment": ctx.splits_metadata.splits_comment,
    }
    placeholders = {
        name: re.search(pattern, str(value)).group(0)  # type: ignore[union-attr]
        for name, value in fields_to_scan.items()
        if value
        for pattern in PLACEHOLDER_PATTERNS
        if re.search(pattern, str(value))
    }
    if placeholders:
        yield CheckResult(
            "meta_placeholder_left",
            "error",
            f"Scaffolding placeholders left in metadata: {placeholders}.",
            hint="Fill in the template TODOs before exporting; a source's license is the one it states, or None "
            "when it states none.",
        )


def _metric_text_fields(task: PredictiveMLTaskMetadata | PredictiveMLTaskMetadataV2) -> dict[str, str | None]:
    """The metric's text fields that a placeholder may hide in, by name."""
    spec = getattr(task, "objective_metric", None)
    if spec is None:
        return {"objective_metric_name": task.objective_metric_name}
    fields = {f"objective_metric.{k}": getattr(spec, k) for k in ("name", "original", "reference", "definition")}
    fields["objective_metric.reason"] = spec.reason
    for column in task.scoring_columns:
        fields[f"scoring_columns.{column.column}"] = f"{column.role} {column.used_by} {column.description}"
    return fields


# --- 5. Optional test dataset --------------------------------------------------------
@_check
def _check_test_dataset(ctx: _Ctx) -> Iterator[CheckResult]:
    """A shipped ``test_dataset`` must be schema-compatible with the main frame."""
    test_dataset = ctx.container.test_dataset
    if test_dataset is None or ctx.df is None:
        return

    missing = [c for c in ctx.df.columns if c not in test_dataset.columns]
    extra = [c for c in test_dataset.columns if c not in ctx.df.columns]
    if missing and missing != [ctx.target]:
        yield CheckResult(
            "test_dataset_missing_columns",
            "error",
            f"`test_dataset` is missing column(s) present in `dataset`: {missing[:5]}.",
            hint="Only the target column may be absent (unlabeled deployment data).",
        )
    if extra:
        yield CheckResult(
            "test_dataset_extra_columns",
            "error",
            f"`test_dataset` has column(s) absent from `dataset`: {extra[:5]}.",
        )

    mismatched = {
        column: (str(ctx.df[column].dtype), str(test_dataset[column].dtype))
        for column in ctx.df.columns
        if column in test_dataset.columns and str(ctx.df[column].dtype) != str(test_dataset[column].dtype)
    }
    if mismatched:
        yield CheckResult(
            "test_dataset_dtype_mismatch",
            "error",
            f"`test_dataset` dtypes differ from `dataset`: {dict(list(mismatched.items())[:5])}.",
            hint="Cast with `test[col] = test[col].astype(df[col].dtype)` so categories align.",
        )

    if not test_dataset.index.equals(pd.RangeIndex(start=0, stop=len(test_dataset))):
        yield CheckResult(
            "test_dataset_index_range",
            "warning",
            "`test_dataset` index is not a RangeIndex starting at 0.",
            hint="Call `reset_index(drop=True)`; the index is written to the parquet file.",
        )


# --- Runner --------------------------------------------------------------------------
def run_bundle_checks(
    container: CuratedContainer,
    *,
    ignore: Iterable[str] = (),
    heavy_cell_budget: int = DEFAULT_HEAVY_CELL_BUDGET,
    verbose: bool = True,
    from_definition: bool = False,
) -> BundleCheckReport:
    """Run every cross-referential check on a curated bundle.

    Call this after building the :class:`~data_foundry.curation_container.CuratedContainer`
    and before :meth:`~data_foundry.curation_container.CuratedContainer.save`, so a
    broken bundle never reaches the warehouse. See the module docstring for how this
    layer relates to the schema's ``__post_init__`` validation and to
    :func:`data_foundry.checks.tables.run_all_checks`.

    Args:
        container: The bundle to check. Its ``dataset`` must be loaded.
        ignore: Check slugs to accept on purpose. Ignored findings are dropped from
            the report and listed in :attr:`BundleCheckReport.ignored`.
        heavy_cell_budget: Cell budget (``n_rows * n_cols``) above which O(rows x cols)
            checks (duplicate rows/columns) are skipped with an ``info`` finding.
        verbose: Print the report when done.
        from_definition: The container was just built from a v2 definition
            (:func:`~data_foundry.definition.checks.run_definition_checks`): the time basis errors are skipped, since
            the definition refuses them at import; a container read from disk keeps them.

    Returns:
        The :class:`BundleCheckReport`. Call ``.raise_if_errors()`` to fail loudly.
    """
    ignored = tuple(dict.fromkeys(ignore))
    ctx = _Ctx(container=container, heavy_cell_budget=heavy_cell_budget, from_definition=from_definition)
    results: list[CheckResult] = []

    for check in _CHECKS:
        results += run_guarded(check.__name__, lambda check=check: check(ctx))

    results = [r for r in results if r.slug not in ignored]
    results.sort(key=lambda r: SEVERITY_ORDER[r.severity])
    report = BundleCheckReport(
        unique_name=container.dataset_metadata.unique_name,
        results=results,
        ignored=ignored,
        n_checks_run=len(_CHECKS),
    )
    if verbose:
        print(report.summary())
    return report


def _metadata_file(path: Path, container: CuratedContainer | None, name: str, default_type: str) -> str:
    """The ``<name>`` metadata file a saved container must hold: of the container's type, else whichever is there."""
    if container is not None:
        return f"{name}.{getattr(container, name).type_adapter_id}.json"
    found = sorted(f.name for f in path.glob(f"{name}.*.json"))
    return found[0] if found else f"{name}.{default_type}.json"


def _expected_files(path: Path, container: CuratedContainer | None) -> list[str]:
    """The files a saved container must hold.

    The category and test-set files only when the frames need them, the row table when the splits are in it.
    """
    table = (path / f"experiment_metadata.{SPLITS_TABLE_TYPE}.json").is_file()
    files = [
        "dataset.parquet",
        "dtypes.json",
        "container_metadata.json",
        _metadata_file(path, container, "dataset_metadata", "dataset-mold-v1"),
        _metadata_file(path, container, "task_metadata", "predictive-ml-task-mold-v1"),
        *(
            [f"experiment_metadata.{SPLITS_TABLE_TYPE}.json", ROWS_FILE]
            if table
            else ["experiment_metadata.predictive-ml-splits-mold-v1.json"]
        ),
    ]
    if container is not None and categorical_details(container.dataset):
        files.append("categories.json")
    if container is not None and container.test_dataset is not None:
        files += ["test_dataset.parquet", "test_dtypes.json"]
        if categorical_details(container.test_dataset):
            files.append("test_categories.json")
    return files


def _checksum_results(reloaded: CuratedContainer) -> list[CheckResult]:
    """The stored checksums (the container's, and the test set's when it is loaded) against the reloaded data."""
    results: list[CheckResult] = []
    recomputed = reloaded._create_checksum()
    if recomputed != reloaded.checksum:
        results.append(
            CheckResult(
                "export_checksum_mismatch",
                "error",
                f"Checksum recomputed from disk ({recomputed[:16]}…) differs from the stored one "
                f"({(reloaded.checksum or '')[:16]}…).",
                hint="The saved artifact does not match its own metadata — do not ship it. Usually a dtype that "
                "does not survive parquet (see `export_dtype_changed`).",
            ),
        )
    if reloaded.test_dataset is not None and reloaded.test_dataset_checksum is not None:
        recomputed_test = reloaded._create_test_checksum()
        if recomputed_test != reloaded.test_dataset_checksum:
            results.append(
                CheckResult(
                    "export_checksum_mismatch",
                    "error",
                    f"The test set's checksum recomputed from disk ({recomputed_test[:16]}…) differs from the stored "
                    f"one ({reloaded.test_dataset_checksum[:16]}…).",
                ),
            )
    return results


def task_view_results(container: CuratedContainer, path: Path | str) -> list[CheckResult]:
    """A saved format-2 container's ``benchmark_task.json`` against the task view recomputed from it.

    The file is a derived copy outside the checksum (``verify()`` ignores it), so this is the check that it still says
    what ``container.task().to_dict()`` says: a file written by an older Data Foundry whose view has changed since, or
    edited by hand, is flagged. Format 1 writes no such file. ``container`` needs its frame loaded.
    """
    from data_foundry.task import BENCHMARK_TASK_FILE, task_view_mismatch  # noqa: PLC0415 - circular import

    if container.format_version < 2:  # the format that writes the file
        return []
    file = Path(path) / BENCHMARK_TASK_FILE
    if not file.is_file():
        return [
            CheckResult(
                "export_task_view_missing",
                "warning",
                f"The format-2 container has no `{BENCHMARK_TASK_FILE}`.",
                hint="Save the container again (`save()` writes it), or write `container.task().to_dict()` there.",
            )
        ]
    saved = json.loads(file.read_text())
    differing = task_view_mismatch(saved, container.task())
    if not differing:
        return []
    return [
        CheckResult(
            "export_task_view_mismatch",
            "error",
            f"`{BENCHMARK_TASK_FILE}` (written by Data Foundry {saved.get('data_foundry_version', 'unrecorded')}, "
            f"task view version {saved.get('task_view_version')}) differs from the recomputed task view in "
            f"{differing}.",
            hint="Readers without Data Foundry take the features from this file: rewrite it with "
            "`container.task().to_dict()` before shipping.",
        )
    ]


def verify_saved_container(
    path: Path | str,
    *,
    container: CuratedContainer | None = None,
    verbose: bool = True,
) -> BundleCheckReport:
    """Reload a saved bundle from disk and verify it round-tripped byte-for-byte.

    This is the one check that can only run *after* export: it re-reads the container
    directory and compares the reloaded artifact against the in-memory one — the file
    inventory, the recomputed checksum, every column dtype, the frame contents, and
    the three metadata objects.

    Args:
        path: The directory returned by :meth:`CuratedContainer.save`.
        container: The in-memory container that was saved. When omitted, only the
            self-consistency checks (files present, checksum recomputable) run.
        verbose: Print the report when done.

    Returns:
        A :class:`BundleCheckReport` with slugs prefixed ``export_``.
    """
    path = Path(path)
    results: list[CheckResult] = []
    unique_name = container.dataset_metadata.unique_name if container is not None else path.parent.name

    expected_files = _expected_files(path, container)
    missing_files = [name for name in expected_files if not (path / name).is_file()]
    if missing_files:
        results.append(
            CheckResult("export_files_missing", "error", f"Saved container is missing {missing_files}."),
        )
        report = BundleCheckReport(unique_name=unique_name, results=results, n_checks_run=1)
        if verbose:
            print(report.summary())
        return report

    has_test_dataset = container is not None and container.test_dataset is not None
    reloaded = CuratedContainer.load(path, load_dataset=True, load_test_data=has_test_dataset)

    results.extend(_checksum_results(reloaded))
    results.extend(task_view_results(reloaded, path))

    if container is not None:
        if reloaded.uuid != container.uuid:
            results.append(
                CheckResult("export_uuid_mismatch", "error", f"UUID changed: {container.uuid} -> {reloaded.uuid}."),
            )
        if path.name != container.uuid:
            results.append(
                CheckResult(
                    "export_path_layout",
                    "warning",
                    f"Save directory {path.name!r} is not the container UUID {container.uuid!r}.",
                ),
            )
        results.extend(_compare_frames(container.dataset, reloaded.dataset, label="dataset"))
        if container.test_dataset is not None and reloaded.test_dataset is not None:
            results.extend(_compare_frames(container.test_dataset, reloaded.test_dataset, label="test_dataset"))
        for name, before, after in (
            ("dataset_metadata", container.dataset_metadata, reloaded.dataset_metadata),
            ("task_metadata", container.task_metadata, reloaded.task_metadata),
            ("experiment_metadata", container.experiment_metadata, reloaded.experiment_metadata),
        ):
            if before != after:
                results.append(
                    CheckResult(
                        "export_metadata_changed",
                        "error",
                        f"`{name}` differs after the JSON round-trip.",
                        hint="A field type does not survive serialization; check the schema types.",
                    ),
                )

    results.sort(key=lambda r: SEVERITY_ORDER[r.severity])
    report = BundleCheckReport(unique_name=unique_name, results=results, n_checks_run=len(expected_files) + 4)
    if verbose:
        print(report.summary())
    return report


def _dtype_key(dtype: object) -> object:
    """What a dtype has to keep through a save: for a categorical its categories in order, their dtype and
    ``ordered``; for the ``string`` dtype not its storage (``python`` or ``pyarrow``, which pandas versions choose
    differently); pandas 3's ``str`` counts as ``object``.
    """
    if isinstance(dtype, pd.CategoricalDtype):
        categories = dtype.categories
        kind = "object" if is_str_dtype(categories.dtype) else str(categories.dtype)
        return ("category", tuple(categories.tolist()), kind, bool(dtype.ordered))
    return "object" if is_str_dtype(dtype) else str(dtype)


def _storage_free(df: pd.DataFrame) -> pd.DataFrame:
    """``df`` with its ``string`` columns as ``object``, so values compare the same whatever the string storage."""
    text = [c for c, dtype in df.dtypes.items() if isinstance(dtype, pd.StringDtype)]
    return df.astype(dict.fromkeys(text, object)) if text else df


def _compare_frames(before: pd.DataFrame, after: pd.DataFrame, *, label: str) -> list[CheckResult]:
    """Compare an in-memory frame against its reloaded copy (shape, dtypes per column, values)."""
    results: list[CheckResult] = []
    if before.shape != after.shape:
        results.append(
            CheckResult("export_shape_changed", "error", f"`{label}` shape changed: {before.shape} -> {after.shape}."),
        )
        return results

    changed = {
        column: (str(before[column].dtype), str(after[column].dtype))
        for column in before.columns
        if _dtype_key(before[column].dtype) != _dtype_key(after[column].dtype)
    }
    if changed:
        results.append(
            CheckResult(
                "export_dtype_changed",
                "error",
                f"`{label}` dtypes changed on round-trip (for a category: its categories, their order or `ordered`): "
                f"{dict(list(changed.items())[:5])}.",
                hint="Parquet plus `dtypes.json` and `categories.json` could not reproduce the dtype. Use a dtype "
                "that survives (e.g. `datetime64[ns]` instead of a period).",
            ),
        )

    if not _storage_free(before).reset_index(drop=True).equals(_storage_free(after).reset_index(drop=True)):
        results.append(
            CheckResult(
                "export_values_changed",
                "error",
                f"`{label}` values differ after the save/load round-trip.",
                hint="Compare with `before.compare(after)` to find the offending column.",
            ),
        )
    return results
