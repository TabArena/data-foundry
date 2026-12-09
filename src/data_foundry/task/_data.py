"""What a split hands out: the rows a method learns from, the rows it predicts, predictions and their score.

Every row identifier here is a row position in the task's frame (``data.parquet``): the index of ``X``, ``y`` and
the role Series, the index of :class:`Predictions`, and the rows a :class:`Scorer` is bound to. Positions *into* a row
set (a sampler's choice among the train side, the folds of an inner split) are plain ``iloc`` positions.
"""

from __future__ import annotations

import dataclasses
from collections.abc import Callable
from dataclasses import dataclass, field
from functools import cached_property
from types import SimpleNamespace
from typing import TYPE_CHECKING, Literal, Protocol, runtime_checkable

import numpy as np
import pandas as pd

from data_foundry.metrics import (
    metric_optimum,
    rank_only as metric_rank_only,
    score as metric_score,
    scorer,
)
from data_foundry.task._spec import Scoring, TaskInfo, group_key, scorer_columns
from data_foundry.utils.checksum import encode_dataset_v2

if TYPE_CHECKING:
    from data_foundry.schema import MetricSpec, RowBudget


@dataclass(frozen=True, eq=False)
class Predictions:
    """The predictions of a set of rows.

    Attributes:
        values: ``(n, n_classes)`` probabilities with the columns in the order of ``TaskInfo.classes``, or ``(n,)``
            labels or values on the scale the target ships on. An array: the columns are read by position, so
            probabilities in a DataFrame are refused (``frame[list(info.classes)].to_numpy()`` orders them).
        kind: ``proba``, ``label`` or ``value``.
        index: The row positions the predictions belong to, one per row of :attr:`values`.
    """

    values: np.ndarray
    kind: Literal["proba", "label", "value"]
    index: pd.Index

    def __post_init__(self) -> None:
        """Arrays of one length, a known kind, and no probabilities with column names."""
        if isinstance(self.values, pd.DataFrame) and self.kind == "proba":
            raise TypeError(
                "probabilities are an array with one column per class, in the order of TaskInfo.classes; the column "
                "names of a DataFrame are not read. Pass frame[list(info.classes)].to_numpy()."
            )
        object.__setattr__(self, "values", np.asarray(self.values))
        object.__setattr__(self, "index", pd.Index(self.index))
        if self.kind not in ("proba", "label", "value"):
            raise ValueError(f"kind is proba, label or value, not {self.kind!r}.")
        if len(self.values) != len(self.index):
            raise ValueError(f"{len(self.values)} predictions for {len(self.index)} rows.")


@dataclass(frozen=True)
class Scores:
    """The scores of one outer split.

    Attributes:
        metric: The metric's name.
        score_fp: The ``score_fp`` of the task the scores were computed on.
        test_error: The error on the test rows, lower is better, of the final predictions (after calibration and a
            decision rule).
        test_error_raw: The error of the model's raw output on the test rows.
        val_error: The error on the validated train rows; the caller fills it in.
        n_test_units: The scored units of the test side: groups for a task scored per group, units under a unit
            weight, rows otherwise.
        test_labels_hash: :func:`labels_hash` of the test labels, so a record can state which labels it was scored
            on without a caller reading them.
    """

    metric: str
    score_fp: str
    test_error: float
    test_error_raw: float
    val_error: float | None
    n_test_units: int
    test_labels_hash: str | None = None


def labels_hash(y: pd.Series) -> str:
    """A hash of labels in ascending row position: 16 hex characters of the version-2 digest of the one column."""
    return encode_dataset_v2(y.sort_index().reset_index(drop=True).to_frame("y")).hex()[:16]


def error_of(metric: MetricSpec, score: float, reference: float | None = None) -> float:
    """A score of ``metric`` as an error, lower is better: the distance to the metric's optimum, 0 at the optimum.

    A metric without a fixed optimum (``net_revenue_at_cost``, ``ordered_lorenz_gini``: their best value changes with
    the scored rows) is held against ``reference``, the best score on the scored rows (:meth:`RowScorer.reference`).
    Without one it gives its score, negated when higher is better.
    """
    optimum = metric_optimum(metric)
    if optimum is None:
        optimum = reference
    if optimum is None:
        return float(-score if metric.greater_is_better else score)
    return float(optimum - score if metric.greater_is_better else score - optimum)


@runtime_checkable
class Scorer(Protocol):
    """The task metric bound to a set of rows: their labels, weights, units and order."""

    def __call__(self, pred: Predictions) -> float:
        """The error of ``pred`` on the bound rows; lower is better."""
        ...

    def on(self, rows: np.ndarray) -> Scorer:
        """The same metric bound to ``rows``, a subset of its rows (row positions in the frame)."""
        ...

    @property
    def rank_only(self) -> bool:
        """Whether the error reads the predictions only through their order over the bound rows, so an increasing
        function of them leaves it as it is.
        """
        ...


@dataclass(frozen=True, eq=False)
class RowScorer:
    """The :class:`Scorer` of Data Foundry: the registry metric of a task on rows it holds a copy of.

    It holds the target and the scoring columns of its rows and nothing else, so it pickles into a worker process
    with a size that follows its rows.

    Attributes:
        info: The task's info: the target, the classes, the metric, the role columns.
        scoring: How row predictions become scored units.
        rows: The target and the columns the scorer reads, for the bound rows; the index is their row positions.
    """

    info: TaskInfo
    scoring: Scoring
    rows: pd.DataFrame = field(repr=False)

    @property
    def index(self) -> pd.Index:
        """The row positions the scorer is bound to."""
        return self.rows.index

    @property
    def n_units(self) -> int:
        """The units the score counts: groups for a task scored per group, units under a unit weight, else rows."""
        roles = self.info.column_roles
        if self.scoring.prediction_unit == "group":
            return int(group_key(self.rows, roles.group).nunique(dropna=False))
        if roles.unit is not None:
            return int(self.rows[roles.unit].nunique(dropna=False))
        return len(self.rows)

    @property
    def rank_only(self) -> bool:
        """Whether the error reads the predictions only through their order: a rank-only metric
        (:func:`data_foundry.metrics.rank_only`) on a task that scores every row.

        An increasing function of the values, or of the positive-class probability of a binary task, then leaves
        the error as it is, so a caller need not fit one. The mean over the rows of a group does not keep the
        order of the groups, so a task scored per group is never rank-only.
        """
        return metric_rank_only(self.info.metric) and self.scoring.prediction_unit == "row"

    def score(self, pred: Predictions) -> float:
        """The metric of ``pred`` on the bound rows, on the metric's own scale (:func:`data_foundry.metrics.score`).

        Raises:
            ValueError: ``pred`` is of another kind than the metric takes, its probabilities do not have one column
                per class, or its index does not name exactly the bound rows.
        """
        info = self.info
        if pred.kind != info.metric.prediction:
            raise ValueError(
                f"metric {info.metric.name!r} takes {info.metric.prediction!r} predictions, not {pred.kind!r}."
            )
        shape = np.shape(pred.values)
        if pred.kind == "proba" and (len(shape) != 2 or shape[1] != len(info.classes)):
            raise ValueError(
                f"probabilities have one column per class, in the order {info.classes}; got the shape {shape}."
            )
        rows = self._aligned(pred.index)
        truth = self._target if rows is self.rows else rows[info.target].to_numpy()
        labels = None if info.classes is None else list(info.classes)
        roles = info.column_roles
        if not info.metric.inputs and not (roles.group and self.scoring.prediction_unit == "group"):
            return metric_score(info.metric, truth, pred.values, labels=labels)  # the metric reads no column
        grouping = None
        if roles.group:
            grouping = SimpleNamespace(
                on=list(roles.group),
                prediction_unit=self.scoring.prediction_unit,
                aggregation=self.scoring.aggregation,
                time_on=roles.group_time,
            )
        container = SimpleNamespace(
            dataset=rows.reset_index(drop=True),
            task_metadata=SimpleNamespace(
                target_column_name=info.target, objective_metric=info.metric, grouping=grouping
            ),
        )
        return scorer(container)(truth, pred.values, np.arange(len(rows)), labels=labels)

    @cached_property
    def _target(self) -> np.ndarray:
        """The target of the bound rows as an array, converted once: a scorer is called many times on its rows."""
        return self.rows[self.info.target].to_numpy()

    @cached_property
    def _truth_score(self) -> float:
        """The score of the true target of the bound rows, handed in as their prediction; computed once."""
        truth = Predictions(self.rows[self.info.target].to_numpy(), self.info.metric.prediction, self.rows.index)
        return self.score(truth)

    def reference(self) -> float | None:
        """The best score on the bound rows for a task whose error is held against the truth
        (:attr:`Scoring.error_reference`); ``None`` for every other task.
        """
        return self._truth_score if self.scoring.error_reference == "truth" else None

    def __call__(self, pred: Predictions) -> float:
        """The error of ``pred`` on the bound rows, lower is better (:func:`error_of` of :meth:`score`, held
        against :meth:`reference` where the task has one).
        """
        return error_of(self.info.metric, self.score(pred), self.reference())

    def on(self, rows: np.ndarray) -> RowScorer:
        """The same metric bound to ``rows``, a subset of the bound rows.

        Raises:
            ValueError: A row is not among the bound rows, or is named twice.
        """
        return dataclasses.replace(self, rows=self._aligned(pd.Index(rows), subset=True))

    def _aligned(self, index: pd.Index, *, subset: bool = False) -> pd.DataFrame:
        """The bound rows in the order of ``index``, which names all of them, or some with ``subset``."""
        if index.equals(self.rows.index):
            return self.rows
        known = index.isin(self.rows.index)
        if not index.is_unique or not known.all() or (not subset and len(index) != len(self.rows)):
            raise ValueError(
                f"the scorer is bound to {len(self.rows):,} rows; the {len(index):,} rows given do not name "
                f"{'some' if subset else 'exactly these'} rows once each ({int((~known).sum()):,} unknown)."
            )
        return self.rows.loc[index]


def scorer_for(info: TaskInfo, scoring: Scoring, frame: pd.DataFrame) -> RowScorer:
    """The scorer of the rows of ``frame``, which holds at least the target and the scorer's columns."""
    return RowScorer(info=info, scoring=scoring, rows=frame[[info.target, *scorer_columns(info, scoring)]])


@dataclass(frozen=True, eq=False)
class TrainIndex:
    """What a row sampler sees of a train side, without its features loaded.

    The Series are indexed by row position in the frame, in ascending order; a sampler returns positions into them.

    Attributes:
        y: The labels.
        groups: Each row's group; one key for several group columns. ``None`` without groups.
        time: The time column of a temporal task, or the order inside a group of a grouped task. ``None`` without.
        units: Each row's scored unit, when the task scores units.
        sampling_unit: Per row, the unit a sampler keeps whole (``info.train_sampling.unit``): the group or the time
            value. ``None`` when single rows may be drawn.
        sample_weight: The training weight.
        default_rows: The positions into the train side that Data Foundry drew for the row budget, ascending; every
            position when the task has no budget. ``Split.train`` takes positions of this kind.
        info: The task's info.
    """

    y: pd.Series
    groups: pd.Series | None
    time: pd.Series | None
    units: pd.Series | None
    sampling_unit: pd.Series | None
    sample_weight: pd.Series | None
    default_rows: np.ndarray
    info: TaskInfo
    read_features: Callable[[list[str]], pd.DataFrame] = field(repr=False)

    def __len__(self) -> int:
        """The rows of the train side."""
        return len(self.y)

    def features(self, columns: list[str]) -> pd.DataFrame:
        """Feature columns of the train side, read on request (a sampler that stratifies on a feature).

        Raises:
            ValueError: A column is no feature of the task.
        """
        unknown = sorted(set(columns) - set(self.info.features))
        if unknown:
            raise ValueError(f"{unknown} are no features of the task.")
        return self.read_features(list(columns))


def _picked(series: pd.Series | None, rows: np.ndarray) -> pd.Series | None:
    return None if series is None else series.iloc[rows]


@dataclass(frozen=True, eq=False)
class TestIndex:
    """What a sampler of a test side sees: the role keys known at prediction time, no label and no feature.

    A benchmark predicts and scores every test row. A study that needs fewer, such as a check of a run path on a
    small sample, draws positions into this index and hands them to ``Split.test`` and ``Split.score``.

    Attributes:
        rows: The row positions of the test side in the frame, ascending; a sampler returns positions into them.
        groups: Each row's group; one key for several group columns. ``None`` without groups.
        units: Each row's scored unit, when the task scores units.
        sampling_unit: Per row, the key a sampler keeps whole: the group, else the scored unit. A prediction
            that reads the other rows of its group then reads the same rows as on the whole side. ``None`` when
            single rows may be drawn.
        info: The task's info.
    """

    __test__ = False

    rows: pd.Index
    groups: pd.Series | None
    units: pd.Series | None
    sampling_unit: pd.Series | None
    info: TaskInfo

    def __len__(self) -> int:
        """The rows of the test side."""
        return len(self.rows)


@dataclass(frozen=True, eq=False)
class TrainData:
    """The rows a method may learn from. Everything is indexed by row position in the frame.

    Attributes:
        X: The feature columns and nothing else. The columns of special features are in it as stored.
        y: The labels, named as the target.
        sample_weight: The training weight, or ``None`` when the task trains unweighted.
        validation_weight: The weight of each row in a validation score (the metric's row weight), or ``None`` when
            every row weighs the same.
        groups: Each row's group; one key for several group columns.
        time: The time column of a temporal task, or the order inside a group of a grouped task, with its dtype.
        units: Each row's scored unit, when the task scores units.
        entities: Each row's entity key, when the outer splits keep test entities out of train.
        info: The task's info.
        scorer: The task metric bound to these rows; it reads train labels and scoring columns only.
        roles: The role columns as stored, by name (:meth:`frame` adds them).
    """

    X: pd.DataFrame
    y: pd.Series
    sample_weight: pd.Series | None
    validation_weight: pd.Series | None
    groups: pd.Series | None
    time: pd.Series | None
    units: pd.Series | None
    entities: pd.Series | None
    info: TaskInfo
    scorer: Scorer
    roles: pd.DataFrame = field(repr=False)

    def __len__(self) -> int:
        """The rows."""
        return len(self.X)

    def frame(self, *, label: bool = False, role_columns: bool = False) -> pd.DataFrame:
        """The features in one frame, for a method that takes a table.

        Args:
            label: Add the label column.
            role_columns: Add the role columns (groups, time, unit, entity, weights) that are no features.
        """
        parts: list[pd.DataFrame | pd.Series] = [self.X]
        if label:
            parts.append(self.y)
        if role_columns:
            parts.append(self.roles[[c for c in self.roles.columns if c not in self.X.columns]])
        return pd.concat(parts, axis=1)

    def take(self, rows: np.ndarray) -> TrainData:
        """These rows of the data, as positions into it, with the scorer bound to them."""
        rows = np.asarray(rows, dtype=np.int64)
        return dataclasses.replace(
            self,
            X=self.X.iloc[rows],
            y=self.y.iloc[rows],
            sample_weight=_picked(self.sample_weight, rows),
            validation_weight=_picked(self.validation_weight, rows),
            groups=_picked(self.groups, rows),
            time=_picked(self.time, rows),
            units=_picked(self.units, rows),
            entities=_picked(self.entities, rows),
            scorer=self.scorer.on(self.y.index[rows].to_numpy()),
            roles=self.roles.iloc[rows],
        )

    def without(self, rows: np.ndarray | None) -> TrainData:
        """The same data without ``rows`` (positions into it); ``None`` or no rows changes nothing."""
        if rows is None or len(rows) == 0:
            return self
        return self.take(np.setdiff1d(np.arange(len(self)), np.asarray(rows, dtype=np.int64)))


@dataclass(frozen=True, eq=False)
class TestData:
    """The rows a method predicts: features and role keys, no labels, no weights and no scoring column.

    Attributes:
        X: The feature columns.
        groups: Each row's group.
        time: The time column, when it dates the features. A time that dates the label is not known when a row is
            predicted, so it is ``None`` here.
        units: Each row's scored unit, when the task scores units.
        info: The task's info.
        roles: The role columns a prediction may read, as stored.
    """

    __test__ = False

    X: pd.DataFrame
    groups: pd.Series | None
    time: pd.Series | None
    units: pd.Series | None
    info: TaskInfo
    roles: pd.DataFrame = field(repr=False)

    def __len__(self) -> int:
        """The rows."""
        return len(self.X)

    def frame(self, *, role_columns: bool = False) -> pd.DataFrame:
        """The features in one frame; ``role_columns`` adds the group, time and unit columns that are no features."""
        if not role_columns:
            return self.X
        return pd.concat([self.X, self.roles[[c for c in self.roles.columns if c not in self.X.columns]]], axis=1)


def role_values(roles: pd.DataFrame, info: TaskInfo, scoring: Scoring) -> dict[str, pd.Series | None]:
    """The role Series of the rows of ``roles`` (a frame of role columns): ``groups``, ``time``, ``units`` and
    ``entities``. A role whose column ``roles`` does not hold is ``None``.
    """
    cols = info.column_roles
    held = set(roles.columns)
    groups = group_key(roles, cols.group) if cols.group and set(cols.group) <= held else None
    time = next((roles[c] for c in (cols.time, cols.group_time) if c is not None and c in held), None)
    units = roles[cols.unit] if cols.unit in held else (groups if scoring.prediction_unit == "group" else None)
    return {
        "groups": groups,
        "time": time,
        "units": units,
        "entities": roles[cols.entity] if cols.entity in held else None,
    }


# --- train and test data from a reader of columns ------------------------------------------------------------------

ReadColumns = Callable[[list[str]], pd.DataFrame]
"""Reads columns of a fixed set of rows, in the rows' order, indexed by row position."""


def _unique(columns: list[str | None]) -> list[str]:
    return list(dict.fromkeys(c for c in columns if c is not None))


def read_train_index(info: TaskInfo, scoring: Scoring, read: ReadColumns, default_rows: np.ndarray) -> TrainIndex:
    """The labels and role columns of a train side, for a row sampler; no feature is read.

    Args:
        info: The task's info.
        scoring: How predictions become a score.
        read: Reads columns of the train side.
        default_rows: The positions into the train side that a sampler takes by default.
    """
    roles = info.column_roles
    frame = read(_unique([info.target, *roles.group, roles.time, roles.group_time, roles.unit, roles.sample_weight]))
    values = role_values(frame, info, scoring)
    sampling = info.train_sampling
    unit = sampling.unit if sampling is not None else ("groups" if roles.group else "rows")
    whole = {"groups": values["groups"], "time_values": None if roles.time is None else frame[roles.time]}
    weight = roles.sample_weight
    return TrainIndex(
        y=frame[info.target],
        groups=values["groups"],
        time=values["time"],
        units=values["units"],
        sampling_unit=whole.get(unit),
        sample_weight=None if weight is None else frame[weight].astype(float),
        default_rows=default_rows,
        info=info,
        read_features=read,
    )


def read_test_index(info: TaskInfo, scoring: Scoring, read: ReadColumns, positions: np.ndarray) -> TestIndex:
    """The role keys of a test side that are known at prediction time, for a sampler; no label or feature is read.

    Args:
        info: The task's info.
        scoring: How predictions become a score.
        read: Reads columns of the test side.
        positions: The row positions of the test side in the frame, ascending.
    """
    roles = info.column_roles
    visible = _unique([*roles.group, roles.unit])
    values = role_values(read(visible), info, scoring) if visible else {"groups": None, "units": None}
    whole = values["groups"] if values["groups"] is not None else values["units"]
    return TestIndex(
        rows=pd.Index(positions), groups=values["groups"], units=values["units"], sampling_unit=whole, info=info
    )


def checked_rows(
    rows: np.ndarray, n_side: int, budget: RowBudget | None, *, side: Literal["train", "test"] = "train"
) -> np.ndarray:
    """The rows a sampler returned as sorted positions into a side of ``n_side`` rows.

    Raises:
        ValueError: ``rows`` names a row twice or outside the side, or holds more train rows than the budget.
    """
    rows = np.asarray(rows)
    if rows.ndim != 1 or not np.issubdtype(rows.dtype, np.integer):
        raise ValueError(f"the rows of a {side} set are a 1-d array of integer positions into the {side} side.")
    picked = np.unique(rows)
    if len(picked) != len(rows) or (len(picked) and (picked[0] < 0 or picked[-1] >= n_side)):
        raise ValueError(f"the rows of a {side} set are unique positions into the {n_side:,} rows of the {side} side.")
    if side == "train" and budget is not None and len(picked) > budget.train:
        raise ValueError(f"{len(picked):,} rows are over the task's train budget of {budget.train:,} rows.")
    return picked


def read_train(info: TaskInfo, scoring: Scoring, read: ReadColumns) -> TrainData:
    """The rows a method may learn from: features, labels, weights, role keys and the scorer of these rows."""
    roles = info.column_roles
    role_columns = roles.columns()
    kept = read(_unique([info.target, *role_columns, *scorer_columns(info, scoring)]))
    role_frame = kept[role_columns]
    weights = {
        name: None if column is None else kept[column].astype(float)
        for name, column in (("sample", roles.sample_weight), ("validation", roles.validation_weight))
    }
    return TrainData(
        X=read(info.features),
        y=kept[info.target],
        sample_weight=weights["sample"],
        validation_weight=weights["validation"],
        **role_values(role_frame, info, scoring),
        info=info,
        scorer=scorer_for(info, scoring, kept),
        roles=role_frame,
    )


def read_test(info: TaskInfo, scoring: Scoring, read: ReadColumns) -> TestData:
    """The rows a method predicts: features and the role keys known at prediction time; no label, weight or scoring
    column is read.
    """
    roles = info.column_roles
    visible = _unique(
        [
            *roles.group,
            roles.time if roles.time_of == "features" else None,
            roles.group_time if roles.group_time_of == "features" else None,
            roles.unit,
        ]
    )
    X = read(info.features)
    role_frame = read(visible) if visible else X[[]]
    values = role_values(role_frame, info, scoring)
    return TestData(
        X=X, groups=values["groups"], time=values["time"], units=values["units"], info=info, roles=role_frame
    )
