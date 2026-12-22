"""A dataset as the probes take it: one loader from a v2 definition or a built container.

The probes take a pandas frame, its target and problem type, the group and time columns and the splits; this module
reads them from a v2 definition under a root folder: from the definition's own frame and split plan (rebuilt from the
raw files, ``from_definition``), or from a container (``load``: the built one recorded in the definition's
``README.md`` or a registered collection's copy with ``built=True``, else one rebuilt from the definition).

The model inputs are decided in one place, ``data_foundry.curation_container.non_feature_columns``: never the target,
the group, scoring or unit columns, nor a time column that dates the label. ``ProbeInput.feature_cols`` lists them
(``ProbeInput.features`` also for an input built by hand), and every probe reads its X from them only. The scoring
columns (``task.scoring_columns``: the inputs of the metric, such as Numerai's ``era``) are dropped from the frame the
probes see, unless one is also the target, a group column or the time column, which the probes take by name.
``ProbeInput.scoring_cols`` lists the ones dropped.

The task's training weight (``sample_weight``: a scoring column of role ``weight``, such as the years insured of a
claims-per-year target) leaves ``df`` with them; ``ProbeInput.weights`` holds its values, row by row of ``df``, so the
probes fit every model with it, and ``ProbeInput.weight_column`` names it. ``ProbeInput.metric`` is the declared
metric (the spec), and ``ProbeInput.scoring`` the values of every scoring column, row by row of ``df``:
``metric_inputs(rows)`` gives the metric's inputs by role (``data_foundry.metrics.score(spec, y, p, **inputs)``),
and ``declared_metric()`` the metric as the probes take it (``data_foundry.probes.scoring``), scored as the
benchmark scores it.

A special feature (``task.special_features``) enters the probes in its recommended encoding
(``data_foundry.special.encode_special_feature``), as a benchmark would give it to a model: a SMILES column as its
descriptor and fingerprint columns (``<column>__rdkit_<name>``, ``<column>__maccs_<i>``, ``<column>__ecfp4_<i>``),
never as text; a spectrum's columns with the encoded values. ``encode_special=False`` keeps the values as shipped (the
blind reviewer's clean room). ``ProbeInput.special_features`` lists them by name.

With ``raw=True``, ``from_definition`` also gives the raw state: ``ProbeInput.raw``, the table ``_load_raw`` returns
(in source order, before ``_clean``), and ``ProbeInput.raw_rows``, the raw position of each row of ``df`` (the lineage
of ``process(lineage=True)``), or None when the rows cannot be traced (``ProbeInput.raw_note`` says why). The probes of
the raw state (``data-foundry probe leak --raw``) read row order, the rows ``_clean`` removed, the columns it dropped
and the copies before deduplication from them.

Rows without a target are dropped from every input (``df``, the splits, the weights, the scoring values and the raw
positions), since no probe can fit or score them; ``ProbeInput.target_note`` says how many, and the loader prints it
to stderr.

A very wide table is probed on a column budget: every probe (``data-foundry probe ...``) takes ``--max-features``
(default :data:`MAX_FEATURES`, 10,000; 0 for every column; ``feature_cap`` reads it) and calls
:meth:`ProbeInput.sample_features` (``dtypes``, on a bare frame, ``sampled_columns``), which draws that many
feature columns at random with a fixed seed and keeps every non-feature column (the target, the group, time and
scoring columns) whatever the cap. The draw never looks at the target, so it is no supervised selection; a frame at or
under the cap is returned unchanged, so an ordinary dataset probes exactly as before. ``ProbeInput.feature_sample``
records the cap, how many columns were drawn, how many there are and the seed, and every probe prints that line and
writes it to its JSON, so a sampled result is never read as a full one.

A dataset whose container records a row budget (``experiment_metadata.row_budget``: a ``_1m`` version) is probed on
the rows the benchmark scores (:func:`within_row_budget`): each split's train side is the draw of the benchmark's
default sampler (:func:`data_foundry.sampling.train_positions`, the draw ``subsample_train`` gives: the newest year and
a random sample of it for a temporal task, whole groups for a grouped one, stratified rows for an IID one, with the
sampler's seed), and its test side is the stored one (the container caps it at the budget's test rows). The frame is cut
to the rows of those sides before anything else reads it (the scoring columns, the special-feature encoding, the
probes' own encodings), so time and memory follow the budget rather than the frame; each probe then applies its own
smaller caps to these sides. Two kinds of check keep the full train sides, and say so:

* the exact-copy check between a test side and its train side: a model that reads past the draw can use a copy
  anywhere in the train side, so the loader keeps, for every row of the full frame, a key of its model inputs
  (``copy_keys=True``; a 64-bit hash of the shipped values, compared as a join), and the probe counts copies against
  the whole train side;
* checks of the frame itself (the target by period, the time order of the rows, a unit's later rows, the column
  types): they read the full frame, or (the target by period) only the target, time and group columns of it, which
  the loader keeps beside the draw (``RowBudgetSample.frame``); a probe that reads all of it loads with
  ``row_budget=False``.

``ProbeInput.row_sample`` (:class:`RowBudgetSample`) records the draw, and every probe prints its line and writes it to
its JSON (``train_sampling``: ``row_budget`` or ``full_train_side``; ``rows_probed``). A dataset without a budget is
loaded and probed exactly as before.
"""

from __future__ import annotations

import dataclasses
import sys
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace
from typing import TYPE_CHECKING, Any

import numpy as np
import pandas as pd

from data_foundry.curation_container import CuratedContainer, non_feature_columns
from data_foundry.definition import discover_datasets, load_definition, read_report
from data_foundry.metrics import row_weight_column, scorer
from data_foundry.sampling import train_positions
from data_foundry.schema import as_column_list, resolve_warehouse_dir

if TYPE_CHECKING:
    from data_foundry.definition import AbstractCuratedDataset
    from data_foundry.schema import Grouping


MAX_FEATURES = 10_000
"""The probes' default column budget (``--max-features``): above it the feature columns are sampled."""

FEATURE_SAMPLE_SEED = 0
"""The seed of the column sample: fixed, so the same cap on the same frame draws the same columns."""


@dataclass(frozen=True)
class FeatureSample:
    """The column sample a probe ran on, when the frame held more feature columns than the cap.

    Attributes:
        cap: The budget asked for (``--max-features``).
        drawn: The feature columns kept.
        total: The feature columns the frame held.
        seed: The seed the columns were drawn with.
    """

    cap: int
    drawn: int
    total: int
    seed: int

    def line(self) -> str:
        """The one line a probe prints, so no reader takes a sampled result for a full one."""
        return (
            f"feature sample: {self.drawn:,} of {self.total:,} feature columns, drawn at random without looking at "
            f"the target (cap {self.cap:,}, seed {self.seed}); every number below is from this sample, not from the "
            "whole table"
        )

    def as_dict(self) -> dict:
        """The sample as the JSON output carries it."""
        return dataclasses.asdict(self)


@dataclass(frozen=True, eq=False)
class RowBudgetSample:
    """The rows a probe ran on, for a dataset whose container records a row budget (a ``_1m`` version).

    Attributes:
        train: The budget's train rows (``row_budget.train``): a benchmark fits each split on at most this many.
        test: The budget's test rows (``row_budget.test``): the container stores at most this many per split.
        sampler: How the benchmark's default sampler draws a train side, in words.
        frame_rows: The rows of the full frame (with a target).
        applied: Whether the train sides are the draw (``True``), or the probe reads the full frame (``False``: a
            check of the frame itself).
        rows: With ``applied``: the position in the full frame of each row of ``ProbeInput.df``.
        full_splits: With ``applied``: every split with its whole train side and its stored test side, as positions in
            the full frame (rows with a target only), for the checks that ask about the whole container.
        frame: With ``applied``: the target, time and group columns of the full frame (rows with a target), for the
            checks of the frame itself.
        copy_keys: With ``applied`` and ``copy_keys=True``: one key per row of ``frame``, equal for rows whose cells
            are equal: ``"inputs"`` over the model inputs LightGBM reads (no string or date column; a special feature
            by its shipped values, of which its encoding is a function), ``"all"`` over every feature column. None
            when the probe sampled the feature columns after loading (the keys hold every column).
    """

    train: int
    test: int
    sampler: str
    frame_rows: int
    applied: bool
    rows: np.ndarray | None = None
    full_splits: dict | None = None
    frame: pd.DataFrame | None = None
    copy_keys: dict[str, np.ndarray] | None = None

    @property
    def rows_probed(self) -> int:
        """The rows the probe reads: the draws and the test sides, or every row of the frame."""
        return len(self.rows) if self.applied and self.rows is not None else self.frame_rows

    def line(self) -> str:
        """The one line a probe prints, so no reader takes a result on the draw for one on the whole frame."""
        budget = f"row budget {_rows(self.train)} train / {_rows(self.test)} test rows"
        if not self.applied:
            return (
                f"{budget}: not applied, this probe checks the frame itself (full train sides, every one of the "
                f"{self.frame_rows:,} rows)"
            )
        return (
            f"{budget}: train sides are the benchmark's draw ({self.sampler}), test sides as stored; "
            f"{self.rows_probed:,} of {self.frame_rows:,} rows probed"
        )

    def as_dict(self) -> dict:
        """The fields every probe writes to its JSON."""
        return {
            "train_sampling": "row_budget" if self.applied else "full_train_side",
            "rows_probed": self.rows_probed,
            "row_sample": {
                "row_budget": {"train": self.train, "test": self.test},
                "sampler": self.sampler,
                "frame_rows": self.frame_rows,
                "rows_probed": self.rows_probed,
                "applied": self.applied,
                "line": self.line(),
            },
        }

    def full_copies(self, target: str) -> dict[str, tuple] | None:
        """The exact-copy check's inputs against the whole train sides: per key, ``(profiles, labels, splits)`` as
        ``leak.copy_counts`` takes them (positions in the full frame); None without keys.
        """
        if not self.applied or self.copy_keys is None or self.frame is None or self.full_splits is None:
            return None
        labels = self.frame[target]
        flat = [(tr, te) for folds in self.full_splits.values() for tr, te in folds.values()]
        return {kind: (pd.factorize(keys)[0].astype(np.int64), labels, flat) for kind, keys in self.copy_keys.items()}


def _rows(n: int) -> str:
    return f"{n / 1e6:g}M" if n >= 1_000_000 else f"{n:,}"


def row_sample_fields(data: ProbeInput) -> dict:
    """The JSON fields of ``data.row_sample`` (empty for a dataset without a row budget, or an input built by hand)."""
    sample = getattr(data, "row_sample", None)
    return sample.as_dict() if sample is not None else {}


def sampled_columns(
    columns: list[str], keep: set[str], max_features: int | None, seed: int
) -> tuple[list[str], FeatureSample | None]:
    """The columns to probe and the sample that was drawn, or ``(columns, None)`` when none was.

    Everything in ``keep`` stays whatever the cap is; the rest are the feature columns, of which at most
    ``max_features`` are drawn at random (the frame's own column order is kept, so the output reads as before). The
    draw reads no values, so it cannot select on the target.

    Args:
        columns: The frame's columns, in its own order.
        keep: The columns that are no model input and are never dropped.
        max_features: The budget; None or 0 (or a frame at or under it) keeps every column.
        seed: The seed of the draw.

    Returns:
        The columns to keep, and the :class:`FeatureSample` when one was drawn.
    """
    features = [c for c in columns if c not in keep]
    if not max_features or max_features <= 0 or len(features) <= max_features:
        return list(columns), None
    rng = np.random.default_rng(seed)
    drawn = {features[i] for i in rng.choice(len(features), size=max_features, replace=False)}
    sample = FeatureSample(cap=int(max_features), drawn=len(drawn), total=len(features), seed=int(seed))
    return [c for c in columns if c in keep or c in drawn], sample


@dataclass
class ProbeInput:
    """One dataset as the probes take it.

    Attributes:
        df: The rows, with the target, group and time columns.
        target: The target column.
        problem_type: ``regression``, ``binary_classification`` or ``multiclass_classification``.
        regime: The task's split regime (``iid``, ``grouped_non_iid`` or ``temporal_non_iid``).
        splits: The shipped splits, ``{repeat: {fold: (train_idx, test_idx)}}``.
        grouping: The task's grouping, or None for an IID or temporal task.
        time_on: The time column of a temporal task.
        time_of: What ``time_on`` dates: ``label`` for a time that is no model input (it still orders the rows),
            else None (the prediction point).
        prediction_time: With ``time_of="label"``, the column of the prediction point (a model input), or None.
        origin: ``built`` (the container of the README build record), ``rebuilt`` (a container rebuilt from the
            definition) or ``definition`` (the definition's frame and split plan, no container).
        scoring_cols: The scoring columns dropped from ``df`` (metric inputs, never features).
        special_features: The task's special features by name, encoded in ``df`` unless loaded with
            ``encode_special=False``.
        feature_cols: The exact model inputs (after special-feature encoding): no target, group or scoring
            column, even when a scoring column stays in ``df`` as the time key.
            None for an input built by hand (``features`` then gives the inputs).
        raw: With ``from_definition(..., raw=True)``: the raw table in source order (``_load_raw``), or None when the
            raw data is not one table.
        raw_rows: The raw position of each row of ``df``, or None when the rows cannot be traced.
        raw_note: How the rows were traced, or why not.
        weights: The task's training weight, one value per row of ``df``, or None: every model is fitted with it as
            the row weight. Its column is a scoring column, never in ``df``.
        weight_column: The training weight's column, or None.
        metric: The declared metric (the ``objective_metric`` spec), or None (a format-1 container).
        scoring: The values of every scoring column, row by row of ``df`` (index 0 to n - 1), or None.
        target_note: How many rows without a target were dropped, or empty when none.
        feature_sample: The column sample ``sample_features`` drew, or None when every feature column is here.
        row_sample: For a dataset with a row budget, the rows probed (:class:`RowBudgetSample`), else None.
    """

    df: pd.DataFrame
    target: str
    problem_type: str
    regime: str
    splits: dict[Any, dict[Any, tuple]]
    grouping: Grouping | None
    time_on: str | None
    origin: str
    time_of: str | None = None
    prediction_time: str | None = None
    scoring_cols: tuple[str, ...] = ()
    special_features: tuple[str, ...] = ()
    feature_cols: tuple[str, ...] | None = None
    raw: pd.DataFrame | None = None
    raw_rows: np.ndarray | None = None
    raw_note: str = ""
    weights: np.ndarray | None = None
    weight_column: str | None = None
    metric: Any = None
    scoring: pd.DataFrame | None = None
    feature_sample: FeatureSample | None = None
    target_note: str = ""
    row_sample: RowBudgetSample | None = None

    @property
    def features(self) -> list[str]:
        """The model inputs: ``feature_cols``, or for an input built by hand without them every column but the
        target, the group and the scoring columns.
        """
        if self.feature_cols is not None:
            return list(self.feature_cols)
        skip = {self.target, *self.group_cols, *self.scoring_cols}
        return [c for c in self.df.columns if c not in skip]

    @property
    def group_cols(self) -> list[str]:
        """The group columns (none for an IID or temporal task)."""
        return as_column_list(self.grouping.on) if self.grouping is not None else []

    def non_feature_cols(self) -> set[str]:
        """The columns of ``df`` that are no model input: the ones ``feature_cols`` leaves out, or, without it, the
        target, the group columns and the time columns.
        """
        if self.feature_cols is not None:
            features = set(self.feature_cols)  # built once: in the condition it would be rebuilt per column
            return {c for c in self.df.columns if c not in features}
        named = {self.target, *self.group_cols, self.time_on, self.prediction_time}
        return {c for c in self.df.columns if c in named}

    def sample_features(
        self, max_features: int | None = MAX_FEATURES, *, seed: int = FEATURE_SAMPLE_SEED
    ) -> ProbeInput:
        """This input with at most ``max_features`` feature columns, so a very wide table can be probed at all.

        Above the cap, that many feature columns are drawn at random with ``seed`` and ``feature_sample`` records the
        draw; the target, the group, time and scoring columns stay whatever the cap is, and the frame's column order
        is kept. The draw reads no values and so never selects on the target. At or under the cap (and with
        ``max_features`` 0 or None) the input is returned unchanged, so an ordinary dataset probes exactly as before.
        The copy keys of a row budget's full frame hold every feature column, so a column sample drops them: the
        exact-copy check then runs on the draw and says so.
        """
        keep, sample = sampled_columns(list(self.df.columns), self.non_feature_cols(), max_features, seed)
        if sample is None:
            return self
        kept = set(keep)
        rows = self.row_sample
        return dataclasses.replace(
            self,
            df=self.df[keep],
            feature_cols=None if self.feature_cols is None else tuple(c for c in self.feature_cols if c in kept),
            feature_sample=sample,
            row_sample=rows if rows is None or rows.copy_keys is None else dataclasses.replace(rows, copy_keys=None),
        )

    def flat_splits(self) -> list[tuple]:
        """Every split as ``(train_idx, test_idx)``, repeat by repeat."""
        return [(tr, te) for folds in self.splits.values() for tr, te in folds.values()]

    def repeats(self) -> list[list[tuple]]:
        """The ``(train_idx, test_idx)`` folds of each repeat, by repeat number."""
        return [list(self.splits[r].values()) for r in sorted(self.splits)]

    def metric_inputs(self, rows: Any) -> dict[str, np.ndarray]:
        """The declared metric's input values on ``rows`` (positions into ``df``), by role:
        ``data_foundry.metrics.score(data.metric, y, p, **data.metric_inputs(rows))``.
        """
        rows = np.asarray(rows)
        out = {}
        for role, column in (_spec_fields(self.metric).get("inputs") or {}).items():
            source = self.scoring if self.scoring is not None and column in self.scoring.columns else self.df
            out[role] = source[column].to_numpy()[rows]
        return out

    def declared_metric(self) -> dict | None:
        """The declared metric as the probes take it (``data_foundry.probes.scoring``), scored as the benchmark
        scores it (``data_foundry.metrics.scorer``: a group's rows aggregated, the input columns read by row), or
        None: a format-1 container, or a metric whose code only the definition holds (``kind="local"``).
        """
        fields = _spec_fields(self.metric)
        if not fields or fields.get("kind") == "local":
            return None
        # the columns the scorer reads: the target, the metric's inputs and the grouping's (not a copy of every feature)
        read = {self.target, *(fields.get("inputs") or {}).values(), *self.group_cols}
        if self.grouping is not None and getattr(self.grouping, "time_on", None):
            read.add(self.grouping.time_on)
        frame = self.df[[c for c in self.df.columns if c in read]].reset_index(drop=True)
        if self.scoring is not None:
            frame = frame.join(self.scoring[[c for c in self.scoring.columns if c not in frame.columns]])
        task = SimpleNamespace(target_column_name=self.target, objective_metric=self.metric, grouping=self.grouping)
        score_rows = scorer(SimpleNamespace(dataset=frame, task_metadata=task))

        def score(y_true: Any, y_pred: Any, rows: Any) -> float:
            # probabilities come as a table named by the classes: matched by name, in the sorted order of the classes
            labels = sorted(y_pred.columns) if isinstance(y_pred, pd.DataFrame) else None
            return score_rows(y_true, y_pred, rows, labels=labels)

        floor = (fields.get("params") or {}).get("min_prediction")
        if floor is not None:  # on the scale the target ships on, where the probes predict
            floor = float(_TO_SHIPPED[fields.get("target_transform") or "identity"](float(floor)))
        return {
            "name": fields["name"],
            "greater_is_better": bool(fields["greater_is_better"]),
            "prediction": fields["prediction"],
            "score": score,
            "floor": floor,
            "gini": "gini" in fields["name"],
            "row_weight": row_weight_column(self.metric),
            "params": dict(fields.get("params") or {}),
            "transform": fields.get("target_transform") or "identity",
        }


_TO_SHIPPED = {"identity": float, "log": np.log, "log1p": np.log1p, "log10": np.log10}
"""Each ``target_transform`` a spec may declare: a value on the original scale moved to the scale the target ships."""


def _spec_fields(spec: Any) -> dict:
    """A metric spec (a ``MetricSpec``, or the dict of the JSON file) as a dict; empty for None."""
    if spec is None:
        return {}
    return dataclasses.asdict(spec) if dataclasses.is_dataclass(spec) else dict(spec)


def feature_cap(args: Any) -> int:
    """The column budget ``args`` asks for (``--max-features``; 0 for every column), :data:`MAX_FEATURES` when it
    names none (a namespace built by hand, or the option left at its default).
    """
    cap = getattr(args, "max_features", None)
    return MAX_FEATURES if cap is None else int(cap)


def without_missing_target(data: ProbeInput) -> ProbeInput:
    """``data`` without the rows whose target is missing, the splits' row positions moved to the rows kept; the
    same object when every row has a target.
    """
    missing = data.df[data.target].isna().to_numpy()
    if not missing.any():
        return data
    kept = np.flatnonzero(~missing)
    position = np.full(len(missing), -1)
    position[kept] = np.arange(len(kept))

    def remap(idx: Any) -> np.ndarray:
        moved = position[np.asarray(idx, dtype=int)]
        return moved[moved >= 0]

    splits = {r: {f: (remap(tr), remap(te)) for f, (tr, te) in folds.items()} for r, folds in data.splits.items()}
    note = f"{int(missing.sum()):,} of {len(missing):,} rows without a target dropped"
    print(f"{data.target}: {note}", file=sys.stderr)
    rows = data.row_sample
    if rows is not None and rows.rows is not None:
        rows = dataclasses.replace(rows, rows=rows.rows[kept])
    return dataclasses.replace(
        data,
        row_sample=rows,
        df=data.df.iloc[kept].reset_index(drop=True),
        splits=splits,
        raw_rows=None if data.raw_rows is None else np.asarray(data.raw_rows)[kept],
        weights=None if data.weights is None else np.asarray(data.weights)[kept],
        scoring=None if data.scoring is None else data.scoring.iloc[kept].reset_index(drop=True),
        target_note=note,
    )


def dataset_names(root: Path | str) -> list[str]:
    """The unique names of the definitions under ``root``, sorted (``--all``)."""
    return sorted(discover_datasets(root, strict=False))


def definition(name: str, root: Path | str) -> AbstractCuratedDataset:
    """The v2 definition of ``name`` under ``root``."""
    return load_definition(Path(root) / name / "dataset.py")()  # this folder only


def _without_scoring_columns(df: pd.DataFrame, task: Any) -> tuple[pd.DataFrame, tuple[str, ...]]:
    """``df`` without the task's scoring columns (metric inputs) and the unit of a unit weight, keeping the target,
    group and time columns; the names of the scoring columns dropped. The unit is no model input (``feature_columns``
    leaves it out), so no probe reads it.
    """
    keep = {task.target_column_name, *as_column_list(task.group_on), task.time_on}
    drop = tuple(
        c.column
        for c in getattr(task, "scoring_columns", None) or ()
        if c.column in df.columns and c.column not in keep
    )
    unit = getattr(task, "unit_weight", None)
    unit_col = [unit.unit] if unit is not None and unit.unit in df.columns and unit.unit not in keep else []
    columns = [*drop, *unit_col]
    return (df.drop(columns=columns) if columns else df), drop


def _weight_and_metric(frame: pd.DataFrame, task: Any) -> dict[str, Any]:
    """The ``ProbeInput`` fields of the training weight, the declared metric and the scoring columns' values, from
    ``frame`` before the scoring columns are dropped.
    """
    column = getattr(task, "sample_weight", None)
    scoring = [c.column for c in getattr(task, "scoring_columns", None) or () if c.column in frame.columns]
    return {
        "weights": frame[column].to_numpy(dtype=float) if column else None,
        "weight_column": column,
        "metric": getattr(task, "objective_metric", None),
        "scoring": frame[scoring].reset_index(drop=True) if scoring else None,
    }


def _with_encoded_special_features(
    df: pd.DataFrame, task: Any, *, encode: bool
) -> tuple[pd.DataFrame, tuple[str, ...]]:
    """``df`` with each special feature in its recommended encoding (in place of its columns), and their names."""
    features = [f for f in getattr(task, "special_features", None) or () if all(c in df.columns for c in f.columns)]
    names = tuple(f.name for f in features)
    if not encode or not features:
        return df, names
    from data_foundry.special import encode_special_feature  # noqa: PLC0415 - RDKit only for SMILES datasets

    for feature in features:
        df = encode_special_feature(df, feature)
    return df, names


def _sampler_text(sampling: Any, task: Any, budget: Any) -> str:
    """How the benchmark's default sampler draws a train side (``experiment_metadata.train_sampling``), in words."""
    default = sampling.default if sampling is not None else ("newest_year" if task.time_on else "random")
    unit = sampling.unit if sampling is not None else ("groups" if task.group_on is not None else "rows")
    stratum = sampling.stratify_on if sampling is not None else task.stratify_on
    cap = _rows(budget.train)
    text = f"the newest year, then a random {cap}" if default == "newest_year" else f"a random {cap}"
    text += {"groups": " of whole groups", "time_values": " of whole time values"}.get(unit, " rows")
    return text + (f", stratified on `{stratum}`" if stratum else "") + ", the sampler's seed"


def within_row_budget(
    container: Any, *, apply: bool = True, copy_keys: bool = False
) -> tuple[pd.DataFrame, dict, RowBudgetSample | None]:
    """The frame and splits a probe reads, and the rows it ran on (None for a container without a row budget).

    ``container``: a :class:`CuratedContainer`, or anything with its ``dataset``, ``task_metadata`` and
    ``experiment_metadata`` (``splits``, ``row_budget``, ``train_sampling``). Without a budget, or with ``apply=False``
    (a check of the frame itself), the frame and splits are returned as they are. With one, each split's train side
    is the benchmark's draw (:func:`data_foundry.sampling.train_positions`, as ``subsample_train`` draws it) and its
    test side the stored one; the frame is cut to the rows of those sides (in frame order) and the splits are moved to
    them. The full frame's target, time and group columns, its whole train sides and, with ``copy_keys``, a key per row
    of the model inputs stay in the :class:`RowBudgetSample` for the checks that ask about the whole container.
    """
    meta = container.experiment_metadata
    budget = getattr(meta, "row_budget", None)
    df = container.dataset
    if budget is None:
        return df, meta.splits, None
    task = container.task_metadata
    target = task.target_column_name
    has_target = df[target].notna().to_numpy()
    described = _sampler_text(getattr(meta, "train_sampling", None), task, budget)
    common = {"train": budget.train, "test": budget.test, "sampler": described, "frame_rows": int(has_target.sum())}
    if not apply:
        return df, meta.splits, RowBudgetSample(applied=False, **common)
    drawn = {
        r: {f: (train_positions(container, r, f), np.asarray(te, dtype=np.int64)) for f, (_tr, te) in folds.items()}
        for r, folds in meta.splits.items()
    }
    sides = [side for folds in drawn.values() for pair in folds.values() for side in pair]
    rows = np.unique(np.concatenate(sides)) if sides else np.empty(0, dtype=np.int64)
    at = np.full(len(df), -1, dtype=np.int64)
    at[rows] = np.arange(len(rows))
    splits = {r: {f: (at[tr], at[te]) for f, (tr, te) in folds.items()} for r, folds in drawn.items()}
    # the full frame, rows with a target only (the probes drop the others), for the checks of the whole container
    kept = np.flatnonzero(has_target)
    full_at = np.full(len(df), -1, dtype=np.int64)
    full_at[kept] = np.arange(len(kept))

    def whole(side: Any) -> np.ndarray:
        moved = full_at[np.asarray(side, dtype=np.int64)]
        return moved[moved >= 0]

    full_splits = {r: {f: (whole(tr), whole(te)) for f, (tr, te) in folds.items()} for r, folds in meta.splits.items()}
    named = [target, task.time_on, getattr(task, "prediction_time", None), *as_column_list(task.group_on)]
    columns = [c for c in dict.fromkeys(named) if c is not None and c in df.columns]
    frame = df[columns].iloc[kept].reset_index(drop=True)
    keys = None
    if copy_keys:  # hashed column by column on the full frame, then the rows with a target taken (no frame copy)
        keys = {kind: key[kept] for kind, key in _copy_keys(df, task).items()}
    sample = RowBudgetSample(applied=True, rows=rows, full_splits=full_splits, frame=frame, copy_keys=keys, **common)
    return df.iloc[rows].reset_index(drop=True), splits, sample


_HASH_MULTIPLIER = np.uint64(0x100000001B3)


def _column_keys(values: pd.Series) -> np.ndarray:
    """A 64-bit hash of each cell, equal for equal cells: -0.0 equals 0.0, and a missing value of any kind equals
    another missing value of its column (as ``leak.profile_codes`` compares them).
    """
    if isinstance(values.dtype, pd.CategoricalDtype):
        return pd.util.hash_array(values.cat.codes.to_numpy(dtype=np.int64))
    if pd.api.types.is_float_dtype(values.dtype):
        cells = values.to_numpy(dtype=float, na_value=np.nan) + 0.0  # -0.0 + 0.0 is 0.0
        cells[np.isnan(cells)] = np.nan  # one NaN, whatever its bits
        return pd.util.hash_array(cells)
    return pd.util.hash_pandas_object(values, index=False).to_numpy()


def _copy_keys(df: pd.DataFrame, task: Any) -> dict[str, np.ndarray]:
    """One key per row of ``df`` over its model inputs, for the exact-copy check against the whole train sides
    (:attr:`RowBudgetSample.copy_keys`): ``"inputs"`` over the columns LightGBM reads (``encode.native``: no string,
    object or date column) and the special features' shipped columns, ``"all"`` over every feature column. Equal rows
    get equal keys; unequal rows collide with odds of about 2**-64 per pair.
    """
    shown, _scoring = _without_scoring_columns(df.iloc[:0], task)
    excluded = non_feature_columns(task)
    features = [c for c in shown.columns if c not in excluded]
    special = {c for f in getattr(task, "special_features", None) or () for c in f.columns}
    native = set(shown[features].select_dtypes(exclude=["string", "object", "datetime", "datetimetz"]).columns)
    inputs_key = np.zeros(len(df), dtype=np.uint64)
    all_key = np.zeros(len(df), dtype=np.uint64)
    for column in features:
        cells = _column_keys(df[column])
        all_key = (all_key * _HASH_MULTIPLIER) ^ cells
        if column in native or column in special:
            inputs_key = (inputs_key * _HASH_MULTIPLIER) ^ cells
    return {"inputs": inputs_key, "all": all_key}


def from_definition(
    ds: AbstractCuratedDataset,
    plan: Any = None,
    *,
    encode_special: bool = True,
    raw: bool = False,
    row_budget: bool = True,
    copy_keys: bool = False,
) -> ProbeInput:
    """The definition's frame and split plan, rebuilt from the raw files (no container); ``plan``: one already made.

    ``raw`` adds the raw state (``ProbeInput.raw``, ``raw_rows``, ``raw_note``; see the module docstring). The
    training weight is the definition's ``sample_weight``, read from the task metadata it builds. A version with a row
    budget is cut to the benchmark's draw (:func:`within_row_budget`) unless ``row_budget=False``; ``copy_keys`` keeps
    the full frame's keys for the exact-copy check.
    """
    from data_foundry.definition.dataset import effective_row_budget  # noqa: PLC0415 - the definition side

    plan = plan if plan is not None else ds.make_splits()
    task = ds.task_metadata_for(plan.df)
    budget = effective_row_budget(type(ds))
    container = SimpleNamespace(
        dataset=plan.df,
        task_metadata=task,
        experiment_metadata=SimpleNamespace(
            splits=plan.splits,
            row_budget=budget,
            train_sampling=ds.train_sampling(plan.df) if budget is not None else None,
        ),
    )
    frame, splits, sample = within_row_budget(container, apply=row_budget, copy_keys=copy_keys)
    df, scoring = _without_scoring_columns(frame, task)
    df, special = _with_encoded_special_features(df, task, encode=encode_special)
    excluded = non_feature_columns(task)
    table, rows, note = _raw_state(ds, plan.df) if raw else (None, None, "")
    if rows is not None and sample is not None and sample.rows is not None:
        rows = rows[sample.rows]
    data = ProbeInput(
        df=df,
        target=task.target_column_name,
        problem_type=task.problem_type,
        regime=task.split_regime,
        splits=splits,
        grouping=task.grouping,
        time_on=task.time_on,
        time_of=getattr(task, "time_of", None),
        prediction_time=getattr(task, "prediction_time", None),
        origin="definition",
        scoring_cols=scoring,
        special_features=special,
        feature_cols=tuple(c for c in df.columns if c not in excluded),
        raw=table,
        raw_rows=rows,
        raw_note=note,
        row_sample=sample,
        **_weight_and_metric(frame, task),
    )
    return without_missing_target(data)


def _raw_state(ds: AbstractCuratedDataset, frame: pd.DataFrame) -> tuple[pd.DataFrame | None, np.ndarray | None, str]:
    """The raw table, the raw position of each row of ``frame`` (the split plan's frame) and how it was traced."""
    table = ds.raw
    if not isinstance(table, pd.DataFrame):
        return None, None, "the raw data is not one table"
    processed, _test, lineage = ds.process(lineage=True)
    if lineage.rows is None:
        return table, None, lineage.note
    at = _row_positions(frame, processed)
    if at is None:
        return table, None, f"{lineage.note}, but the split step reorders the rows it keeps"
    return table, lineage.rows[at], lineage.note


def _row_positions(frame: pd.DataFrame, processed: pd.DataFrame) -> np.ndarray | None:
    """The position in ``processed`` of each row of ``frame``: the same frame, or one the split step reduced keeping
    the row order (a temporal version's ``sample_temporal_splits`` drops the rows no split uses); None when the rows
    of ``frame`` are not in ``processed``'s order.
    """
    if len(frame) == len(processed) and frame.equals(processed):
        return np.arange(len(processed))
    want = pd.util.hash_pandas_object(frame, index=False).to_numpy()
    have = pd.util.hash_pandas_object(processed[frame.columns], index=False).to_numpy()
    out, j = np.empty(len(want), dtype=np.int64), 0
    for i, value in enumerate(want):  # both in the same order: a two-pointer merge
        while j < len(have) and have[j] != value:
            j += 1
        if j == len(have):
            return None
        out[i], j = j, j + 1
    return out


def from_container(
    container: CuratedContainer,
    origin: str,
    *,
    encode_special: bool = True,
    row_budget: bool = True,
    copy_keys: bool = False,
) -> ProbeInput:
    """A container's frame, task and shipped splits; the training weight is its ``task_metadata.sample_weight``.

    A container with a row budget is cut to the benchmark's draw (:func:`within_row_budget`) unless
    ``row_budget=False``; ``copy_keys`` keeps the full frame's keys for the exact-copy check.
    """
    task = container.task_metadata
    frame, splits, sample = within_row_budget(container, apply=row_budget, copy_keys=copy_keys)
    df, scoring = _without_scoring_columns(frame, task)
    df, special = _with_encoded_special_features(df, task, encode=encode_special)
    data = ProbeInput(
        df=df,
        target=task.target_column_name,
        problem_type=task.problem_type,
        regime=task.split_regime,
        splits=splits,
        grouping=container.grouping,  # raises for a format-1 container
        time_on=task.time_on,
        time_of=getattr(task, "time_of", None),
        prediction_time=getattr(task, "prediction_time", None),
        origin=origin,
        scoring_cols=scoring,
        special_features=special,
        feature_cols=tuple(c for c in df.columns if c not in non_feature_columns(task)),
        row_sample=sample,
        **_weight_and_metric(frame, task),
    )
    return without_missing_target(data)


def built_container(name: str, root: Path | str) -> tuple[CuratedContainer, str]:
    """The built container of ``name`` and where it came from: the build of its ``README.md``'s build record in the
    local warehouse, else the copy of a registered collection (read from the cache, downloaded into it if missing).
    Raises ``FileNotFoundError`` when neither holds it.
    """
    build = (read_report(Path(root) / name / "README.md") or {}).get("build") or {}
    if build.get("path") and (resolve_warehouse_dir() / build["path"] / "dataset.parquet").is_file():
        return CuratedContainer.load(resolve_warehouse_dir() / build["path"]), "built"
    from data_foundry.collections import get_collection, list_collections  # noqa: PLC0415 - only for this fallback

    for collection_name in list_collections():
        collection = get_collection(collection_name)
        try:
            collection.find_entry(name)
        except KeyError:
            continue
        return collection.get_dataset(name), f"built ({collection_name})"
    raise FileNotFoundError(f"{name}: no build in the local warehouse and no registered collection holds it")


def from_built(
    container: CuratedContainer,
    origin: str,
    *,
    encode_special: bool = True,
    row_budget: bool = True,
    copy_keys: bool = False,
) -> ProbeInput:
    """A built container of either format as the probes take it: a format-1 (BeyondArena) container has no grouping
    block, so its ``group_on`` stands in for one.
    """
    if container.format_version >= 2:
        return from_container(
            container, origin, encode_special=encode_special, row_budget=row_budget, copy_keys=copy_keys
        )
    task = container.task_metadata
    grouping = SimpleNamespace(on=task.group_on, labels=task.group_labels, time_on=None) if task.group_on else None
    frame, splits, sample = within_row_budget(container, apply=row_budget, copy_keys=copy_keys)
    return without_missing_target(
        ProbeInput(
            df=frame,
            target=task.target_column_name,
            problem_type=task.problem_type,
            regime=task.split_regime,
            splits=splits,
            grouping=grouping,
            time_on=task.time_on,
            origin=origin,
            feature_cols=tuple(c for c in frame.columns if c not in non_feature_columns(task)),
            row_sample=sample,
        )
    )


def load(
    name: str,
    root: Path | str,
    *,
    built: bool,
    encode_special: bool = True,
    row_budget: bool = True,
    copy_keys: bool = False,
) -> ProbeInput:
    """The container of ``name``: with ``built``, the built one (:func:`built_container`: the local build, else a
    registered collection's copy) when there is one, else rebuilt from the definition. A container with a row budget is
    cut to the benchmark's draw unless ``row_budget=False`` (:func:`within_row_budget`).
    """
    options = {"encode_special": encode_special, "row_budget": row_budget, "copy_keys": copy_keys}
    if built:
        try:
            container, origin = built_container(name, root)
        except FileNotFoundError:
            pass
        else:
            return from_built(container, origin, **options)
    return from_container(definition(name, root).to_container(), "rebuilt", **options)
