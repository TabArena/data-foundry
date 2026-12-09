"""The task spec: what a dataset is to a benchmark, as immutable data that round-trips through ``task.json``.

:class:`TaskSpec` loads from ``task.json`` alone, without the frame. It holds the part a method may see
(:class:`TaskInfo`), what only the scorer reads (:class:`Scoring`), the identity of the task (:class:`Fingerprints`)
and the size of every outer split (:class:`SplitFacts`). The vocabulary is the benchmark's: ``binary``, ``multiclass``
and ``regression``; ``iid``, ``grouped`` and ``temporal``.

The four fingerprints are functions of the spec and the released files, so :meth:`TaskSpec.check` recomputes them
from a frame and a row table without the definition a dataset was built from.
"""

from __future__ import annotations

import copy
import dataclasses
import hashlib
import json
import re
from dataclasses import dataclass
from typing import Any, Literal

import numpy as np
import pandas as pd

from data_foundry.metrics import METRICS, metric_fn
from data_foundry.row_table import SPLIT_ROLES, split_column
from data_foundry.schema import MetricSpec, RowBudget, TrainSampling
from data_foundry.utils.checksum import encode_dataset_v2
from data_foundry.utils.dtypes import is_str_dtype

TASK_SPEC_VERSION = 1
"""The version of the layout of ``task.json`` (:meth:`TaskSpec.to_dict`); raised when a key changes meaning."""

SCORER_VERSION = 1
"""The version of the scorer, part of ``score_fp``; raised when a metric or an aggregation changes its values."""

ProblemType = Literal["binary", "multiclass", "regression"]
SplitKind = Literal["iid", "grouped", "temporal"]
TimeOf = Literal["features", "label"]
GroupContext = Literal["none", "all_rows", "past_rows"]

PROBLEM_TYPES: dict[str, ProblemType] = {
    "binary_classification": "binary",
    "multiclass_classification": "multiclass",
    "regression": "regression",
}
"""The benchmark's name of each problem type of the container schema."""

SPLIT_KINDS: dict[str, SplitKind] = {"iid": "iid", "grouped_non_iid": "grouped", "temporal_non_iid": "temporal"}
"""The benchmark's name of each split regime of the container schema."""

GROUP_KEY_SEPARATOR = "\x1f"
"""What joins the values of several group columns into one key (:func:`group_key`)."""

_BUDGET_COLUMN = re.compile(r"budget_r(\d+)_f(\d+)")
_SPLIT_COLUMN = re.compile(r"split_r(\d+)_f(\d+)")
_METRIC_FIELDS = ("name", "kind", "prediction", "greater_is_better", "origin", "params", "inputs", "target_transform")
METRIC_PROSE = ("original", "reference", "definition", "reason")
"""The fields of a metric spec that describe it for a reader. They go to ``about.json``, and ``task.json`` keeps the
fields a fit or the scorer reads."""


def budget_column(repeat: int, fold: int) -> str:
    """The row table's column of the default train sample of one outer split: ``budget_r<repeat>_f<fold>``."""
    return f"budget_r{repeat}_f{fold}"


def plain(value: Any) -> Any:
    """A value as JSON data: a numpy scalar as its Python value."""
    return value.item() if isinstance(value, np.generic) else value


def _json_default(value: Any) -> Any:
    """:func:`plain` for ``json.dumps``: a value that is no JSON data after it raises with its type."""
    converted = plain(value)
    if converted is value:
        raise TypeError(f"a {type(value).__name__} is no JSON data: {value!r}.")
    return converted


def checked_name(name: Any) -> str:
    """``name`` as the name of a dataset or task: one path segment, as it names a folder and a file.

    Raises:
        ValueError: The name is empty, ``.`` or ``..``, or holds a path separator or a control character.
    """
    bad = not isinstance(name, str) or name in ("", ".", "..") or any(c in "/\\" or ord(c) < 32 for c in name)
    if bad:
        raise ValueError(f"a task is named by one path segment (no '/' or '\\', not '.' or '..'), not {name!r}.")
    return name


def classes_of(target: pd.Series) -> tuple[Any, ...]:
    """The sorted classes of a classification target: its categories, or its values when it is not categorical."""
    if isinstance(target.dtype, pd.CategoricalDtype):
        return tuple(plain(c) for c in sorted(target.cat.categories))
    return tuple(plain(c) for c in sorted(target.dropna().unique()))


def group_key(frame: pd.DataFrame, columns: tuple[str, ...] | list[str]) -> pd.Series | None:
    """One Series that names each row's group: the group column, or for several columns their values joined.

    The key of a row depends on that row alone, so the keys of two row sets of one frame agree.
    """
    columns = list(columns)
    if not columns:
        return None
    if len(columns) == 1:
        return frame[columns[0]]
    return frame[columns].astype(str).agg(GROUP_KEY_SEPARATOR.join, axis=1).rename(GROUP_KEY_SEPARATOR.join(columns))


def column_kind(dtype: Any) -> str:
    """The kind of a feature column by its dtype: ``categorical``, ``datetime``, ``numeric``, ``text`` or ``other``."""
    if isinstance(dtype, pd.CategoricalDtype) or pd.api.types.is_bool_dtype(dtype):
        return "categorical"
    if pd.api.types.is_datetime64_any_dtype(dtype) or isinstance(dtype, pd.PeriodDtype):
        return "datetime"
    if pd.api.types.is_numeric_dtype(dtype):
        return "numeric"
    if is_str_dtype(dtype) or pd.api.types.is_string_dtype(dtype) or pd.api.types.is_object_dtype(dtype):
        return "text"
    return "other"


def fingerprint(*parts: Any) -> str:
    """One fingerprint of ``parts``: 32 hex characters of BLAKE2b over their canonical JSON."""
    encoded = json.dumps(parts, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=_json_default)
    return hashlib.blake2b(encoded.encode("utf-8"), digest_size=16).hexdigest()


def _from_dict(cls: type, data: dict[str, Any], *, tuples: tuple[str, ...] = ()) -> Any:
    """``cls(**data)`` with the fields in ``tuples`` as tuples; a key ``cls`` does not have is an error."""
    known = {f.name for f in dataclasses.fields(cls)}
    unknown = sorted(set(data) - known)
    if unknown:
        raise ValueError(f"{cls.__name__} has no field(s) {unknown}: written by a newer Data Foundry?")
    values = {k: (tuple(v) if k in tuples and v is not None else v) for k, v in data.items()}
    return cls(**values)


@dataclass(frozen=True)
class ColumnRoles:
    """The columns of a task that have a job besides, or instead of, being a feature.

    A column named here is no feature, with one exception: a time column that dates the features (``time_of`` or
    ``group_time_of`` is ``features``) is a model input too, as the prediction point is known when a row is predicted.
    :class:`~data_foundry.task.TrainData` holds the values under the same names.

    Attributes:
        group: The group column(s) of a grouped task: a group's rows stay on one side of every split.
        group_labels: ``per_group`` (one label per group) or ``per_sample``; ``None`` without groups.
        time: The time column of a temporal task: the outer splits test on the newest rows.
        time_of: What :attr:`time` dates: ``features`` (the prediction point, a model input) or ``label`` (the moment
            the label became known, never a model input).
        time_unit: The calendar of a numeric :attr:`time` column: what one step counts (``weeks``, ``years``).
        gap: The distance the outer splits keep between a train side and its test window, in :attr:`gap_unit`.
        gap_unit: ``steps`` (distinct time values) or a calendar unit; :func:`~data_foundry.task.shift_time` reads it.
        unit: The column whose values count once in the score: the unit of a unit weight, or the group column of a
            task that predicts per group. A unit's rows stay on one side of an inner split.
        entity: The key of the entities the outer splits keep out of train when they occur in a test window.
        sample_weight: The training weight column.
        validation_weight: The column a validation score is weighted by (the metric's row weight).
        group_time: The order of the rows inside a group of a grouped task; never used for splitting.
        group_time_of: What :attr:`group_time` dates, as :attr:`time_of`.
    """

    group: tuple[str, ...] = ()
    group_labels: Literal["per_sample", "per_group"] | None = None
    time: str | None = None
    time_of: TimeOf | None = None
    time_unit: str | None = None
    gap: float | None = None
    gap_unit: str | None = None
    unit: str | None = None
    entity: str | None = None
    sample_weight: str | None = None
    validation_weight: str | None = None
    group_time: str | None = None
    group_time_of: TimeOf | None = None

    def columns(self) -> list[str]:
        """Every column with a role, each once."""
        named = [
            *self.group,
            self.time,
            self.group_time,
            self.unit,
            self.entity,
            self.sample_weight,
            self.validation_weight,
        ]
        return list(dict.fromkeys(c for c in named if c is not None))


@dataclass(frozen=True)
class SpecialFeature:
    """A feature that needs an encoding by its kind: a SMILES column, or the columns of one spectrum.

    Attributes:
        name: The feature's name.
        kind: ``smiles`` or ``spectrum``.
        columns: Its columns, among the features.
        technique: Spectra: ``mass_spectrometry``, ``infrared``, ``near_infrared`` or ``raman``.
        state: Spectra: ``raw``, ``processed`` or ``peaks``.
        axis: Spectra: the position of each column on the spectral axis, in the order of :attr:`columns`.
        axis_unit: Spectra: the unit of :attr:`axis`.
    """

    name: str
    kind: Literal["smiles", "spectrum"]
    columns: tuple[str, ...]
    technique: str | None = None
    state: str | None = None
    axis: tuple[float, ...] | None = None
    axis_unit: str | None = None


@dataclass(frozen=True)
class OuterSplit:
    """How a task is tested; a default inner split reads it to validate the same way.

    Attributes:
        kind: ``iid``, ``grouped`` or ``temporal``.
        n_repeats: The repeats of the outer splits; a temporal task has one window per repeat.
        n_folds: The folds of a repeat.
        test_fraction: The share of a split's rows on its test side (the median over the splits).
        stratified: Whether the outer splits are stratified.
        horizon: Temporal tasks: the length of a test window, in :attr:`horizon_unit`.
        horizon_unit: ``steps`` or a calendar unit.
    """

    kind: SplitKind
    n_repeats: int
    n_folds: int
    test_fraction: float
    stratified: bool
    horizon: float | None = None
    horizon_unit: str | None = None


@dataclass(frozen=True)
class TaskInfo:
    """The part of a task a method may see. It names no dataset and no build, so a wrapper cannot branch on them.

    Attributes:
        problem_type: ``binary``, ``multiclass`` or ``regression``.
        classes: The classes in sorted order, the column order of class probabilities; ``None`` for regression. A
            binary task's positive class is ``classes[1]``.
        target: The target column.
        metric: The metric spec; :attr:`~data_foundry.task.TrainData.scorer` is the metric bound to rows.
        column_roles: The role columns (:class:`ColumnRoles`).
        special: The features that need an encoding by kind.
        outer: How the task is tested (:class:`OuterSplit`).
        row_budget: The most rows a fit and a test side hold, or ``None``.
        train_sampling: How a train side is sub-sampled to the budget, and the unit a sampler keeps whole.
        grouping_context: What a model may use about a row's group when it predicts: ``none`` (the row), ``all_rows``
            or ``past_rows``.
        feature_kinds: Every feature column with its kind, in frame order (:meth:`columns` reads it).
    """

    problem_type: ProblemType
    classes: tuple | None
    target: str
    metric: MetricSpec
    column_roles: ColumnRoles
    special: tuple[SpecialFeature, ...]
    outer: OuterSplit
    row_budget: RowBudget | None
    train_sampling: TrainSampling | None
    grouping_context: GroupContext
    feature_kinds: tuple[tuple[str, str], ...] = ()

    def __post_init__(self) -> None:
        """A known problem type, a metric of the registry with params that fit it, and classes exactly for a
        classification task.
        """
        if self.problem_type not in ("binary", "multiclass", "regression"):
            raise ValueError(f"problem_type is binary, multiclass or regression, not {self.problem_type!r}.")
        if (self.classes is None) != (self.problem_type == "regression"):
            raise ValueError(f"a {self.problem_type} task has classes={self.classes!r}: set them for a classification.")
        metric_fn(self.metric)  # raises for a name the metric registry does not hold
        METRICS[self.metric.name].validate(self.metric.params)

    @property
    def features(self) -> list[str]:
        """Every feature column, in frame order."""
        return [name for name, _kind in self.feature_kinds]

    def columns(self, kind: str) -> list[str]:
        """The feature columns of one kind, in frame order.

        Args:
            kind: ``numeric``, ``categorical``, ``text``, ``datetime`` or ``other`` (by dtype), or ``smiles`` or
                ``spectrum`` (the columns of the special features of that kind).
        """
        return [name for name, column_kind_ in self.feature_kinds if column_kind_ == kind]

    def to_dict(self) -> dict[str, Any]:
        """The info as JSON data (the ``info`` object of ``task.json``)."""
        return {
            "problem_type": self.problem_type,
            "classes": None if self.classes is None else [plain(c) for c in self.classes],
            "target": self.target,
            "metric": {name: copy.deepcopy(getattr(self.metric, name)) for name in _METRIC_FIELDS},
            "column_roles": _dump(self.column_roles),
            "special": [_dump(f) for f in self.special],
            "outer": _dump(self.outer),
            "row_budget": None if self.row_budget is None else _dump(self.row_budget),
            "train_sampling": None if self.train_sampling is None else _dump(self.train_sampling),
            "grouping_context": self.grouping_context,
            "feature_kinds": [list(pair) for pair in self.feature_kinds],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> TaskInfo:
        """The inverse of :meth:`to_dict`."""
        data = dict(data)
        budget, sampling = data.pop("row_budget"), data.pop("train_sampling")
        return _from_dict(
            cls,
            {
                **data,
                "metric": MetricSpec(**data["metric"]),
                "column_roles": _from_dict(ColumnRoles, data["column_roles"], tuples=("group",)),
                "special": [_from_dict(SpecialFeature, f, tuples=("columns", "axis")) for f in data["special"]],
                "outer": _from_dict(OuterSplit, data["outer"]),
                "row_budget": None if budget is None else RowBudget(**budget),
                "train_sampling": None if sampling is None else TrainSampling(**sampling),
                "feature_kinds": [tuple(pair) for pair in data["feature_kinds"]],
            },
            tuples=("classes", "special", "feature_kinds"),
        )


@dataclass(frozen=True)
class Scoring:
    """What only the scorer reads about a task, besides the metric: how row predictions become scored units.

    Attributes:
        prediction_unit: ``row`` (every row is one prediction) or ``group`` (one prediction per group).
        aggregation: How a group's row predictions become one (``mean``, ``any``, ``last``, ``select_min``,
            ``select_max``); set exactly when :attr:`prediction_unit` is ``group``.
        scorer_version: The :data:`SCORER_VERSION` the task was built with.
        error_reference: What a score is held against to become an error. ``optimum`` is the fixed optimum of the
            metric, and the negated score for a metric without one. ``truth`` is the score of the true target on
            the scored rows, for a metric without a fixed optimum whose best score the truth reaches
            (``net_revenue_at_cost``, ``ordered_lorenz_gini``). ``task.json`` and the score fingerprint state it
            only when it is ``truth``, so a task built before the field existed keeps its fingerprint and its
            errors.
    """

    prediction_unit: Literal["row", "group"] = "row"
    aggregation: str | None = None
    scorer_version: int = SCORER_VERSION
    error_reference: Literal["optimum", "truth"] = "optimum"

    def to_dict(self) -> dict[str, Any]:
        """The scoring as JSON data, without an :attr:`error_reference` that is the default."""
        data = _dump(self)
        if self.error_reference == "optimum":
            del data["error_reference"]
        return data


@dataclass(frozen=True)
class Fingerprints:
    """The identity of a task in four parts; descriptive metadata is in none of them.

    Attributes:
        data: The feature and target columns and their dtypes. A change means a refit.
        splits: The row table (outer splits and default train samples), the row budget and its sampling. A refit.
        fit: What a fit sees besides the features: the metric's name, the role columns and their values, the grouping
            context, the special features, the outer split and the root seed. A refit.
        score: What only the scorer reads: the metric's parameters and inputs, the scoring columns, the aggregation
            and the scorer version. A change means stored predictions are scored again.
    """

    data: str
    splits: str
    fit: str
    score: str

    @property
    def fit_key(self) -> str:
        """The identity of everything a prediction depends on; records and prediction files are keyed by it."""
        return fingerprint(self.data, self.splits, self.fit)

    @property
    def task_fp(self) -> str:
        """:attr:`fit_key` plus what only the scorer reads; a leaderboard cell is keyed by it."""
        return fingerprint(self.fit_key, self.score)


@dataclass(frozen=True)
class SplitFacts:
    """The size of one outer split.

    Attributes:
        repeat: The repeat of the split.
        fold: The fold of the split within its repeat.
        n_train: The rows a fit gets by default: the train side, or its default sample within the row budget.
        n_test: The rows of the test side.
        n_train_side: The rows of the whole train side, before any sampler.
        n_groups: The groups among the :attr:`n_train` rows; ``None`` for a task without groups.
        class_counts: The rows of each class among the :attr:`n_train` rows, in the order of ``TaskInfo.classes``;
            ``None`` for regression.
        class_groups: The groups that hold each class among the :attr:`n_train` rows; ``None`` unless the task is a
            classification with groups.
    """

    repeat: int
    fold: int
    n_train: int
    n_test: int
    n_train_side: int
    n_groups: int | None = None
    class_counts: tuple[int, ...] | None = None
    class_groups: tuple[int, ...] | None = None


@dataclass(frozen=True)
class TaskRef:
    """How a work item names a task: a dataset of a release, or a local task folder.

    Attributes:
        name: The dataset's name.
        release: The release that holds it (``"TabArena-v0.2@2026.12.1"``), or ``None``.
        path: The folder :meth:`~data_foundry.task.Task.from_frame` wrote, or ``None``.
    """

    name: str
    release: str | None = None
    path: str | None = None

    def __post_init__(self) -> None:
        """Exactly one of a release and a path."""
        if (self.release is None) == (self.path is None):
            raise ValueError(f"a TaskRef names a release or a path, not both and not neither ({self.name!r}).")


@dataclass(frozen=True)
class TaskSpec:
    """``task.json`` as a type: everything about a task but its rows.

    Attributes:
        name: The dataset's name.
        uuid: The build id of the container the task was written from.
        revision: A display counter of the task's releases (``credit_g r3``).
        seed: The dataset's root seed; a benchmark derives every split, config and child seed from it.
        n_rows: The rows of the frame.
        info: The part a method may see.
        scoring: What only the scorer reads.
        fingerprints: The four fingerprints; :attr:`fit_key` and :attr:`task_fp` follow from them.
        split_facts: The size of every outer split; :attr:`splits` gives them as a frame.
        category_counts: Every categorical feature with the number of distinct values it has in the frame, in
            frame order (:func:`category_counts`). ``None`` in a spec that was written before the field
            existed; ``task.json`` states it only when it is set. It is a fact for a catalog and a filter, and
            in no fingerprint.
    """

    name: str
    uuid: str
    revision: int
    seed: int
    n_rows: int
    info: TaskInfo
    scoring: Scoring
    fingerprints: Fingerprints
    split_facts: tuple[SplitFacts, ...]
    category_counts: tuple[tuple[str, int], ...] | None = None

    def __post_init__(self) -> None:
        """A name that is one path segment (:func:`checked_name`): it names the task's folder."""
        checked_name(self.name)

    @property
    def fit_key(self) -> str:
        """The identity of everything a prediction depends on (:attr:`Fingerprints.fit_key`)."""
        return self.fingerprints.fit_key

    @property
    def task_fp(self) -> str:
        """:attr:`fit_key` plus what only the scorer reads (:attr:`Fingerprints.task_fp`)."""
        return self.fingerprints.task_fp

    @property
    def splits(self) -> pd.DataFrame:
        """One row per outer split: ``repeat``, ``fold``, ``n_train``, ``n_test``, ``n_train_side``, ``n_groups``,
        ``class_counts`` and ``class_groups`` (:class:`SplitFacts`). A new frame on every read.
        """
        columns = [f.name for f in dataclasses.fields(SplitFacts)]
        return pd.DataFrame([[getattr(facts, c) for c in columns] for facts in self.split_facts], columns=columns)

    def split_address(self, repeat: int, fold: int) -> SplitFacts:
        """The facts of the outer split ``(repeat, fold)``.

        Raises:
            KeyError: The task has no such split.
        """
        for facts in self.split_facts:
            if (facts.repeat, facts.fold) == (repeat, fold):
                return facts
        known = [(f.repeat, f.fold) for f in self.split_facts]
        raise KeyError(f"{self.name} has no outer split (repeat={repeat}, fold={fold}); it has {known}.")

    def to_dict(self) -> dict[str, Any]:
        """The spec as JSON data: what ``task.json`` holds."""
        return {
            "task_spec_version": TASK_SPEC_VERSION,
            "name": self.name,
            "uuid": self.uuid,
            "revision": self.revision,
            "seed": self.seed,
            "n_rows": self.n_rows,
            "fit_key": self.fit_key,
            "task_fp": self.task_fp,
            "fingerprints": _dump(self.fingerprints),
            "info": self.info.to_dict(),
            "scoring": self.scoring.to_dict(),
            "splits": [_dump(facts) for facts in self.split_facts],
            **({} if self.category_counts is None else {"category_counts": [list(c) for c in self.category_counts]}),
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> TaskSpec:
        """The inverse of :meth:`to_dict`.

        Raises:
            ValueError: The data has another layout version, an unknown key or metric, or keys that do not follow
                from its fingerprints.
        """
        data = dict(d)
        version = data.pop("task_spec_version", None)
        if version != TASK_SPEC_VERSION:
            raise ValueError(f"task spec version {version!r}; this Data Foundry reads version {TASK_SPEC_VERSION}.")
        fit_key, task_fp = data.pop("fit_key"), data.pop("task_fp")
        facts = [_from_dict(SplitFacts, s, tuples=("class_counts", "class_groups")) for s in data.pop("splits")]
        counts = data.pop("category_counts", None)
        spec = _from_dict(
            cls,
            {
                **data,
                "category_counts": None if counts is None else tuple((name, int(n)) for name, n in counts),
                "info": TaskInfo.from_dict(data["info"]),
                "scoring": _from_dict(Scoring, data["scoring"]),
                "fingerprints": _from_dict(Fingerprints, data["fingerprints"]),
                "split_facts": tuple(facts),
            },
        )
        if (spec.fit_key, spec.task_fp) != (fit_key, task_fp):
            raise ValueError(f"task spec of {spec.name}: fit_key or task_fp does not follow from its fingerprints.")
        return spec

    def _column_differences(self, frame: pd.DataFrame) -> list[str]:
        """What the classes, the feature kinds and the category counts of ``frame`` differ in from the spec."""
        info, problems = self.info, []
        if info.classes is not None and classes_of(frame[info.target]) != info.classes:
            problems.append(f"the classes are {classes_of(frame[info.target])}, the spec states {info.classes}")
        if feature_kinds(frame, info.features, info.special) != info.feature_kinds:
            problems.append("the feature kinds differ")
        if self.category_counts is not None and category_counts(frame, info) != self.category_counts:
            problems.append("the category counts differ")
        return problems

    def check(self, frame: pd.DataFrame, rows: pd.DataFrame | None = None) -> None:
        """Hold the stored facts against the data.

        Args:
            frame: The task's frame (``data.parquet`` with its dtypes).
            rows: The row table (``rows.parquet``). With it the outer splits are checked too.

        Raises:
            ValueError: A column is missing, or the row count, the classes, the feature kinds, a fingerprint or a
                split size differs from the spec. The message lists every difference.
        """
        info = self.info
        wanted = [info.target, *info.features, *info.column_roles.columns(), *scorer_columns(info, self.scoring)]
        missing = sorted({c for c in wanted if c not in frame.columns})
        if missing:
            raise ValueError(f"task spec of {self.name}: the frame has no column(s) {missing}.")
        problems = []
        if len(frame) != self.n_rows:
            problems.append(f"{len(frame):,} rows, the spec states {self.n_rows:,}")
        problems += self._column_differences(frame)
        found = {
            "data": data_fingerprint(info, frame),
            "fit": fit_fingerprint(info, self.seed, frame),
            "score": score_fingerprint(info, self.scoring, frame),
        }
        if rows is not None:
            found["splits"] = splits_fingerprint(info, rows)
            if split_facts(info, frame, rows) != self.split_facts:
                problems.append("the split sizes differ")
        for key, value in found.items():
            stated = getattr(self.fingerprints, key)
            if value != stated:
                problems.append(f"{key}_fp is {value}, the spec states {stated}")
        if problems:
            raise ValueError(f"task spec of {self.name} does not match the data: " + "; ".join(problems) + ".")


def _dump(obj: Any) -> dict[str, Any]:
    """A dataclass as JSON data: tuples as lists, numpy scalars as Python values."""
    return json.loads(json.dumps(dataclasses.asdict(obj), default=_json_default))


# --- derived from the data -----------------------------------------------------------------------------------------


def feature_kinds(
    frame: pd.DataFrame, features: list[str], special: tuple[SpecialFeature, ...]
) -> tuple[tuple[str, str], ...]:
    """Each of ``features`` with its kind: the kind of its special feature, else :func:`column_kind` of its dtype."""
    by_special = {column: f.kind for f in special for column in f.columns}
    return tuple((c, by_special.get(c) or column_kind(frame[c].dtype)) for c in features)


def category_counts(frame: pd.DataFrame, info: TaskInfo) -> tuple[tuple[str, int], ...]:
    """Every categorical feature with the number of distinct values it has in ``frame``; a missing value is none."""
    return tuple((c, int(frame[c].nunique(dropna=True))) for c in info.columns("categorical"))


def scorer_columns(info: TaskInfo, scoring: Scoring) -> list[str]:
    """The columns the scorer reads besides the target: the metric's inputs, the groups of a task scored per group
    with their order, and the unit.
    """
    roles = info.column_roles
    wanted = list(info.metric.inputs.values())
    if scoring.prediction_unit == "group":
        wanted += [*roles.group, roles.group_time]
    wanted.append(roles.unit)
    return list(dict.fromkeys(c for c in wanted if c is not None))


def split_addresses(rows: pd.DataFrame) -> list[tuple[int, int]]:
    """The ``(repeat, fold)`` of every outer split a row table holds, sorted."""
    found = (_SPLIT_COLUMN.fullmatch(str(c)) for c in rows.columns)
    return sorted((int(m.group(1)), int(m.group(2))) for m in found if m is not None)


def split_positions(rows: pd.DataFrame, repeat: int, fold: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The rows of one outer split, as sorted positions: the train side, the test side, and the default sample of the
    train side within the row budget as positions into the train side.
    """
    column = split_column(repeat, fold)
    if column not in rows.columns:
        raise KeyError(f"the row table has no outer split (repeat={repeat}, fold={fold}).")
    side = rows[column]
    train = np.flatnonzero(side.eq("train").to_numpy(dtype=bool))
    test = np.flatnonzero(side.eq("test").to_numpy(dtype=bool))
    budget = budget_column(repeat, fold)
    if budget not in rows.columns:
        return train, test, np.arange(len(train))
    return train, test, np.flatnonzero(rows[budget].to_numpy(dtype=bool)[train])


def split_facts(info: TaskInfo, frame: pd.DataFrame, rows: pd.DataFrame) -> tuple[SplitFacts, ...]:
    """The size of every outer split of ``rows``, counted on ``frame``."""
    n_classes = 0 if info.classes is None else len(info.classes)
    classes = pd.Categorical(frame[info.target], categories=list(info.classes)).codes if n_classes else None
    key = group_key(frame, info.column_roles.group)
    groups = None if key is None else pd.factorize(key, use_na_sentinel=False)[0]
    facts = []
    for repeat, fold in split_addresses(rows):
        train, test, default = split_positions(rows, repeat, fold)
        kept = train[default]
        counts = class_groups = None
        if classes is not None:
            labelled = kept[classes[kept] >= 0]
            counts = tuple(int(n) for n in np.bincount(classes[labelled], minlength=n_classes))
            if groups is not None:
                pairs = np.unique(np.stack([classes[labelled], groups[labelled]]), axis=1)
                class_groups = tuple(int(n) for n in np.bincount(pairs[0], minlength=n_classes))
        facts.append(
            SplitFacts(
                repeat=repeat,
                fold=fold,
                n_train=len(kept),
                n_test=len(test),
                n_train_side=len(train),
                n_groups=None if groups is None else len(np.unique(groups[kept])),
                class_counts=counts,
                class_groups=class_groups,
            )
        )
    return tuple(facts)


def _frame_digest(frame: pd.DataFrame, columns: list[str]) -> str:
    """The digest of ``columns`` of ``frame``: names, dtypes, categories and values, in row order. Empty for no
    column.
    """
    return encode_dataset_v2(frame[columns]).hex() if columns else ""


def data_fingerprint(info: TaskInfo, frame: pd.DataFrame) -> str:
    """``data_fp``: the feature columns and the target column, hashed as two column groups."""
    return fingerprint(_frame_digest(frame, info.features), _frame_digest(frame, [info.target]))


def splits_fingerprint(info: TaskInfo, rows: pd.DataFrame) -> str:
    """``splits_fp``: the split and budget columns of the row table, the row budget and its sampling."""
    digest = hashlib.blake2b(digest_size=16)
    for column in sorted(str(c) for c in rows.columns):
        if _SPLIT_COLUMN.fullmatch(column):
            codes = pd.Categorical(rows[column], categories=list(SPLIT_ROLES)).codes.astype(np.int8)
        elif _BUDGET_COLUMN.fullmatch(column):
            codes = rows[column].to_numpy(dtype=bool).astype(np.int8)
        else:
            continue
        digest.update(column.encode("utf-8"))
        digest.update(codes.tobytes())
    budget = None if info.row_budget is None else _dump(info.row_budget)
    sampling = None if info.train_sampling is None else _dump(info.train_sampling)
    return fingerprint(digest.hexdigest(), budget, sampling)


def fit_fingerprint(info: TaskInfo, seed: int, frame: pd.DataFrame) -> str:
    """``fit_fp``: what a fit sees besides the features, and the root seed."""
    seen = {
        "problem_type": info.problem_type,
        "metric": {"name": info.metric.name, "prediction": info.metric.prediction},
        "column_roles": _dump(info.column_roles),
        "special": [_dump(f) for f in info.special],
        "outer": _dump(info.outer),
        "grouping_context": info.grouping_context,
    }
    return fingerprint(seen, _frame_digest(frame, info.column_roles.columns()), seed)


def score_fingerprint(info: TaskInfo, scoring: Scoring, frame: pd.DataFrame) -> str:
    """``score_fp``: what only the scorer reads."""
    metric = info.metric
    read = {
        "metric": {
            "name": metric.name,
            "params": metric.params,
            "inputs": metric.inputs,
            "target_transform": metric.target_transform,
            "greater_is_better": metric.greater_is_better,
        },
        "scoring": scoring.to_dict(),
    }
    return fingerprint(read, _frame_digest(frame, scorer_columns(info, scoring)))
