"""From a container, or a frame, to a task: the spec, the row table and the descriptive metadata.

:class:`TaskSource` is what a task is built from: a frame with its format-2 task and split metadata. A built
container gives one (:meth:`TaskSource.of`, which also converts container format 1), and so does a frame with a
target, a metric and splits (:func:`source_from_frame`, behind ``Task.from_frame``). :func:`build_spec` derives the
:class:`~data_foundry.task.TaskSpec` and the row table, with the default train sample of every split within the row
budget stored as a ``budget_r*_f*`` column.
"""

from __future__ import annotations

import dataclasses
import hashlib
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any, ClassVar

import numpy as np
import pandas as pd
from pydantic import TypeAdapter
from uuid6 import uuid7

from data_foundry.curation_container import (
    CuratedContainer,
    non_feature_columns,
    special_features,
    unit_weight,
    validation_weight,
)
from data_foundry.metrics import METRICS, metric_optimum
from data_foundry.row_table import splits_to_row_table
from data_foundry.sampling import train_positions
from data_foundry.schema import (
    TRAINING_ONLY,
    Grouping,
    MetricSpec,
    PredictiveMLSplitsMetadata,
    PredictiveMLTaskMetadataV2,
    RowBudget,
    ScoringColumn,
    TrainSampling,
    UnitWeight,
    as_column_list,
)
from data_foundry.task._spec import (
    METRIC_PROSE,
    PROBLEM_TYPES,
    SPLIT_KINDS,
    ColumnRoles,
    Fingerprints,
    OuterSplit,
    Scoring,
    SpecialFeature,
    TaskInfo,
    TaskSpec,
    budget_column,
    category_counts,
    classes_of,
    data_fingerprint,
    feature_kinds,
    fit_fingerprint,
    score_fingerprint,
    split_facts,
    splits_fingerprint,
)
from data_foundry.task._view import _format_1_spec, data_foundry_version

if TYPE_CHECKING:
    from collections.abc import Sequence

    from data_foundry.schema import SpecialFeature as DeclaredSpecialFeature

_SCHEMA_PROBLEM_TYPES = {short: long for long, short in PROBLEM_TYPES.items()}


@dataclass(frozen=True)
class NoSplits:
    """The split metadata of a source without outer splits: the gap of its time column and nothing else.

    It has the attributes of :class:`~data_foundry.schema.PredictiveMLSplitsMetadata` that the task info reads. The
    schema of a container refuses split metadata without a split, so a frame of train rows states this instead.
    """

    time_gap: float | None = None
    time_gap_unit: str | None = None
    splits: dict[int, dict[int, tuple[list[int], list[int]]]] = field(default_factory=dict)
    time_horizon: float | None = None
    time_horizon_unit: str | None = None
    row_budget: RowBudget | None = None
    train_sampling: TrainSampling | None = None


@dataclass(frozen=True, eq=False)
class TaskSource:
    """What a task is built from: a frame with its format-2 task and split metadata.

    The column helpers of :mod:`data_foundry.curation_container` and the sampler of :mod:`data_foundry.sampling` read
    it as they read a container.

    Attributes:
        name: The dataset's name.
        uuid: The build id.
        dataset: The frame, with a ``RangeIndex``.
        task_metadata: The task metadata, container format 2.
        experiment_metadata: The outer splits and their metadata; :class:`NoSplits` for a frame of train rows.
        about: The descriptive metadata (``about.json``); in no fingerprint.
        entity: The key column of the entities the outer splits keep out of train; a role column, never a feature.
        checksum: The checksum of the container the source was read from, if any.
    """

    name: str
    uuid: str
    dataset: pd.DataFrame = field(repr=False)
    task_metadata: PredictiveMLTaskMetadataV2
    experiment_metadata: PredictiveMLSplitsMetadata | NoSplits = field(repr=False)
    about: dict[str, Any] = field(default_factory=dict, repr=False)
    entity: str | None = None
    checksum: str | None = None

    format_version: ClassVar[int] = 2

    @property
    def grouping(self) -> Grouping | None:
        """The task's grouping, as a container gives it."""
        return self.task_metadata.grouping

    @classmethod
    def of(cls, container: CuratedContainer) -> TaskSource:
        """The source of a built container, format 1 or 2; it needs the loaded frame.

        Raises:
            ValueError: The container has no frame, or its format-1 metadata has no format-2 form.
        """
        if container.dataset is None:
            raise ValueError("a task is built from the frame: load the container with load_dataset=True.")
        task = task_metadata_v2(container.task_metadata)
        return cls(
            name=container.dataset_metadata.unique_name,
            uuid=container.uuid,
            dataset=container.dataset,
            task_metadata=task,
            experiment_metadata=container.experiment_metadata,
            about=_about(container, task),
            checksum=container.checksum,
        )


def task_metadata_v2(task: Any) -> PredictiveMLTaskMetadataV2:
    """Task metadata in container format 2: ``task`` itself, or the conversion of format-1 metadata.

    Format 1 names its metric and its group columns only, so the conversion gives the registry's spec of the metric
    and a grouping that predicts per row, without weights, special features or scoring columns.
    """
    if isinstance(task, PredictiveMLTaskMetadataV2):
        return task
    stratify_on = as_column_list(task.stratify_on)
    grouping = None
    if task.group_on is not None:
        grouping = Grouping(on=task.group_on, labels=task.group_labels or "per_sample", time_on=task.group_time_on)
    return PredictiveMLTaskMetadataV2(
        target_column_name=task.target_column_name,
        problem_type=task.problem_type,
        objective_metric=_format_1_spec(task),
        stratify_on=stratify_on[0] if len(stratify_on) == 1 else None,
        time_on=task.time_on,
        grouping=grouping,
    )


def _about(container: CuratedContainer, task: PredictiveMLTaskMetadataV2) -> dict[str, Any]:
    """The descriptive metadata of a container: what a reader wants and no fit or scorer reads."""
    dataset = container.dataset_metadata
    grouping = task.grouping
    return {
        "name": dataset.unique_name,
        "uuid": container.uuid,
        "dataset": TypeAdapter(type(dataset)).dump_python(dataset, mode="json"),
        "metric": {name: getattr(task.objective_metric, name) for name in METRIC_PROSE},
        "splits_comment": container.experiment_metadata.splits_comment,
        "grouping_definition": None if grouping is None else grouping.definition,
        "special_features": [
            {"name": f.name, "description": f.description, "recommended_encoding": f.recommended_encoding}
            for f in task.special_features
        ],
        "scoring_columns": [dataclasses.asdict(c) for c in task.scoring_columns],
        "data_foundry_version": data_foundry_version(),
    }


def root_seed(name: str) -> int:
    """The root seed of a dataset that has none stored: 31 bits of a hash of its name, the same on every build."""
    return int.from_bytes(hashlib.blake2b(name.encode("utf-8"), digest_size=4).digest(), "big") >> 1


def row_table(source: TaskSource) -> pd.DataFrame:
    """The row table of a task: one ``split_r*_f*`` column per outer split and, for a task with a row budget, one
    ``budget_r*_f*`` column that marks the default sample of the split's train side.

    Raises:
        ValueError: A split has a side out of row order, a repeated row, or a row on both sides.
    """
    meta = source.experiment_metadata
    table = splits_to_row_table(meta.splits, len(source.dataset))
    if table is None:
        raise ValueError(
            f"{source.name}: the row table cannot hold the splits (a side out of row order, a row repeated or out of "
            "range, or a row on both sides of a split)."
        )
    if meta.row_budget is None:
        return table
    budget = {}
    for repeat, folds in meta.splits.items():
        for fold in folds:
            kept = np.zeros(len(table), dtype=bool)
            kept[train_positions(source, repeat, fold)] = True
            budget[budget_column(repeat, fold)] = kept
    return pd.concat([table, pd.DataFrame(budget)], axis=1)


def _time_of(column: str | None, of: str | None) -> str | None:
    return None if column is None else ("label" if of == "label" else "features")


def task_info(source: TaskSource, *, outer: OuterSplit | None = None) -> TaskInfo:
    """The part of a task a method may see, derived from the source's metadata and frame.

    Args:
        source: What the task is built from.
        outer: How the rows are tested, for a source without outer splits (:func:`source_without_splits`); read from
            the splits when ``None``.
    """
    task, meta, frame = source.task_metadata, source.experiment_metadata, source.dataset
    if source.entity is not None and source.entity not in frame.columns:
        raise ValueError(f"{source.name}: the entity column {source.entity!r} is not in the frame.")
    grouping, unit = task.grouping, unit_weight(source)
    group = tuple(as_column_list(task.group_on))
    per_group = grouping is not None and grouping.prediction_unit == "group"
    roles = ColumnRoles(
        group=group,
        group_labels=task.group_labels,
        time=task.time_on,
        time_of=_time_of(task.time_on, task.time_of),
        time_unit=task.time_unit,
        gap=None if meta.time_gap is None else float(meta.time_gap),
        gap_unit=meta.time_gap_unit,
        unit=unit.unit if unit is not None else (group[0] if per_group and len(group) == 1 else None),
        entity=source.entity,
        sample_weight=task.sample_weight,
        validation_weight=validation_weight(source),
        group_time=task.group_time_on,
        group_time_of=_time_of(task.group_time_on, None if grouping is None else grouping.time_of),
    )
    special = tuple(
        SpecialFeature(
            name=f.name,
            kind=f.kind,
            columns=tuple(f.columns),
            technique=None if f.details is None else f.details.technique,
            state=None if f.details is None else f.details.state,
            axis=None if f.details is None else tuple(float(a) for a in f.details.axis),
            axis_unit=None if f.details is None else f.details.axis_unit,
        )
        for f in special_features(source)
    )
    excluded = non_feature_columns(task) | {source.entity}
    features = [str(c) for c in frame.columns if c not in excluded]
    problem_type = PROBLEM_TYPES[task.problem_type]
    if outer is None:
        sides = [split for folds in meta.splits.values() for split in folds.values()]
        shares = [len(test) / (len(train) + len(test)) for train, test in sides]
        outer = OuterSplit(
            kind=SPLIT_KINDS[task.split_regime],
            n_repeats=len(meta.splits),
            n_folds=max((len(folds) for folds in meta.splits.values()), default=0),
            test_fraction=round(float(np.median(shares)), 6) if shares else 0.0,
            stratified=task.stratify_on is not None,
            horizon=None if meta.time_horizon is None else float(meta.time_horizon),
            horizon_unit=meta.time_horizon_unit,
        )
    return TaskInfo(
        problem_type=problem_type,
        classes=None if problem_type == "regression" else classes_of(frame[task.target_column_name]),
        target=task.target_column_name,
        metric=dataclasses.replace(task.objective_metric, **dict.fromkeys(METRIC_PROSE)),  # prose is in about.json
        column_roles=roles,
        special=special,
        outer=outer,
        row_budget=meta.row_budget,
        train_sampling=meta.train_sampling,
        grouping_context="none" if grouping is None else grouping.context,
        feature_kinds=feature_kinds(frame, features, special),
    )


def scoring_of(source: TaskSource) -> Scoring:
    """How predictions become a score: per row, or per group after an aggregation, and what the score is held
    against to become an error (:attr:`Scoring.error_reference`).
    """
    task = source.task_metadata
    grouping = task.grouping
    per_group = grouping is not None and grouping.prediction_unit == "group"
    known = METRICS.get(getattr(task.objective_metric, "name", None))  # a fallback spec names no metric yet
    truth = known is not None and known.optimum is None and known.best_is_truth
    return Scoring(
        prediction_unit="group" if per_group else "row",
        aggregation=grouping.aggregation if per_group else None,
        error_reference="truth" if truth else "optimum",
    )


def build_spec(source: TaskSource, *, revision: int = 1, seed: int | None = None) -> tuple[TaskSpec, pd.DataFrame]:
    """The spec of a task and its row table.

    Args:
        source: What the task is built from.
        revision: The display counter of the task's releases.
        seed: The dataset's root seed. A dataset keeps the seed of its first build; ``None`` is for a dataset
            without one and gives :func:`root_seed` of its name.
    """
    frame = source.dataset
    rows = row_table(source)
    info = task_info(source)
    scoring = scoring_of(source)
    seed = root_seed(source.name) if seed is None else int(seed)
    fingerprints = Fingerprints(
        data=data_fingerprint(info, frame),
        splits=splits_fingerprint(info, rows),
        fit=fit_fingerprint(info, seed, frame),
        score=score_fingerprint(info, scoring, frame),
    )
    spec = TaskSpec(
        name=source.name,
        uuid=source.uuid,
        revision=revision,
        seed=seed,
        n_rows=len(frame),
        info=info,
        scoring=scoring,
        fingerprints=fingerprints,
        split_facts=split_facts(info, frame, rows),
        category_counts=category_counts(frame, info),
    )
    return spec, rows


# --- a task from a frame -------------------------------------------------------------------------------------------


def _problem_type(target: pd.Series, problem_type: str | None) -> str:
    """The schema's problem type: the one given, else read from the target (a numeric target is a regression)."""
    if problem_type is not None:
        if problem_type not in _SCHEMA_PROBLEM_TYPES:
            raise ValueError(f"problem_type is one of {sorted(_SCHEMA_PROBLEM_TYPES)}, not {problem_type!r}.")
        return _SCHEMA_PROBLEM_TYPES[problem_type]
    if pd.api.types.is_numeric_dtype(target.dtype) and not pd.api.types.is_bool_dtype(target.dtype):
        return "regression"
    return "binary_classification" if target.nunique(dropna=True) == 2 else "multiclass_classification"


def _metric_spec(metric: str | MetricSpec, problem_type: str, inputs: dict[str, str]) -> MetricSpec:
    """The spec of a metric named by a caller, from the registry; a spec passes through.

    Raises:
        ValueError: The registry has no such metric, or the metric does not score the problem type or read the
            inputs.
    """
    if isinstance(metric, MetricSpec):
        if inputs.items() - metric.inputs.items():
            raise ValueError(f"validation_weight names {inputs}, the metric spec reads {metric.inputs}.")
        return metric
    metric_optimum({"name": metric})  # raises for a name the registry does not hold
    definition = METRICS[metric]
    if problem_type not in definition.problem_types:
        raise ValueError(f"metric {metric!r} scores {list(definition.problem_types)}, not a {problem_type} task.")
    allowed = [*definition.inputs, *definition.optional_inputs]
    if set(inputs) - set(allowed):
        raise ValueError(f"metric {metric!r} takes the input role(s) {allowed}, not {sorted(inputs)}.")
    return MetricSpec(
        name=metric,
        kind=definition.kind,
        prediction=definition.prediction_for(None),
        greater_is_better=definition.greater_is_better,
        origin="context",
        reason="Named by the caller of Task.from_frame.",
        definition=definition.definition_for(inputs),
        inputs=dict(inputs),
    )


def _splits(splits: Any) -> dict[int, dict[int, tuple[list[int], list[int]]]]:
    """Splits in the schema's form: a list of ``(train, test)`` positions is one repeat, a dict passes through."""

    def side(positions: Any) -> list[int]:
        return np.sort(np.asarray(positions, dtype=np.int64)).tolist()

    if isinstance(splits, dict):
        return {int(r): {int(f): (side(tr), side(te)) for f, (tr, te) in folds.items()} for r, folds in splits.items()}
    return {0: {fold: (side(train), side(test)) for fold, (train, test) in enumerate(splits)}}


def _frame_metadata(
    df: pd.DataFrame,
    *,
    name: str,
    target: str,
    metric: str | MetricSpec,
    problem_type: str | None,
    stratified: bool | None,
    column_roles: dict[str, Any],
    group_context: str = "none",
    special_features: Sequence[DeclaredSpecialFeature] = (),
) -> tuple[ColumnRoles, PredictiveMLTaskMetadataV2]:
    """The column roles and the format-2 task metadata of a frame; ``stratified=None`` stratifies on a class target.

    Raises:
        TypeError: A keyword that is no column role.
        ValueError: Column names that are no unique strings, an unknown metric, a column that is not in the frame,
            a target with missing values, a group context without a group column, or metadata the schema refuses.
    """
    columns = list(df.columns)
    if any(not isinstance(c, str) for c in columns) or len(set(columns)) != len(columns):
        odd = sorted({repr(c) for c in columns if not isinstance(c, str) or columns.count(c) > 1})
        raise ValueError(f"{name}: the columns of a task are named by unique strings; rename {odd[:5]}.")
    known = {f.name for f in dataclasses.fields(ColumnRoles)}
    unknown = sorted(set(column_roles) - known)
    if unknown:
        raise TypeError(f"{unknown} are no column roles; the roles are {sorted(known)}.")
    roles = ColumnRoles(**{**column_roles, "group": tuple(as_column_list(_listed(column_roles.get("group"))))})
    special_columns = [c for feature in special_features for c in feature.columns]
    missing = sorted({c for c in (target, *roles.columns(), *special_columns) if c not in df.columns})
    if missing:
        raise ValueError(f"{name}: the frame has no column(s) {missing}.")
    unlabelled = int(df[target].isna().sum())
    if unlabelled:
        raise ValueError(f"{name}: {unlabelled:,} row(s) have no value of the target {target!r}; drop them first.")
    schema_type = _problem_type(df[target], problem_type)
    if stratified is None:
        stratified = schema_type != "regression"
    weight = roles.validation_weight
    spec = _metric_spec(metric, schema_type, {} if weight is None else {"weight": weight})
    plain_roles = {*roles.group, roles.time, roles.group_time}
    scoring = [
        ScoringColumn(column=column, role=role, used_by=spec.name, description=f"The metric's {role} input.")
        for role, column in spec.inputs.items()
        if column not in plain_roles
    ]
    if roles.sample_weight is not None and roles.sample_weight not in spec.inputs.values():
        scoring.append(
            ScoringColumn(
                column=roles.sample_weight, role="weight", used_by=TRAINING_ONLY, description="The training weight."
            )
        )
    if roles.unit is not None and weight is None:
        raise ValueError(f"{name}: unit={roles.unit!r} needs validation_weight, 1 over the rows of each unit.")
    grouping = None
    if roles.group:
        grouping = Grouping(
            on=list(roles.group) if len(roles.group) > 1 else roles.group[0],
            labels=roles.group_labels or "per_sample",
            time_on=roles.group_time,
            time_of="label" if roles.group_time_of == "label" else None,
            context=group_context,
        )
    elif group_context != "none":
        raise ValueError(f"{name}: group_context={group_context!r} needs a group column (group=...).")
    task = PredictiveMLTaskMetadataV2(
        target_column_name=target,
        problem_type=schema_type,
        objective_metric=spec,
        stratify_on=target if stratified else None,
        time_on=roles.time,
        time_unit=roles.time_unit,
        time_of="label" if roles.time_of == "label" else None,
        grouping=grouping,
        scoring_columns=scoring,
        special_features=list(special_features),
        sample_weight=roles.sample_weight,
        unit_weight=None if roles.unit is None else UnitWeight(column=weight, unit=roles.unit),
    )
    return roles, task


def source_without_splits(
    df: pd.DataFrame,
    *,
    name: str,
    target: str,
    metric: str | MetricSpec,
    problem_type: str | None = None,
    stratified: bool | None = None,
    group_context: str = "none",
    special_features: Sequence[DeclaredSpecialFeature] = (),
    **column_roles: Any,
) -> TaskSource:
    """The source of a frame that has train rows only: the metadata of :func:`source_from_frame` without outer splits.

    Nothing writes such a source: :class:`~data_foundry.task.TrainFrame` reads the task info from it. ``stratified``
    says whether rows are to be split by class; ``None`` means on a classification target. Text categories are
    ``object``, as a container holds them, so the frame gives the rows a container of it would give.
    """
    roles, task = _frame_metadata(
        df,
        name=name,
        target=target,
        metric=metric,
        problem_type=problem_type,
        stratified=stratified,
        column_roles=column_roles,
        group_context=group_context,
        special_features=special_features,
    )
    experiment = NoSplits(time_gap=roles.gap, time_gap_unit=roles.gap_unit)
    about = {"name": name, "built_by": "TrainFrame.of", "data_foundry_version": data_foundry_version()}
    return TaskSource(
        name=name,
        uuid=str(uuid7()),
        dataset=CuratedContainer._text_categories_as_object(df.reset_index(drop=True)),
        task_metadata=task,
        experiment_metadata=experiment,
        about=about,
        entity=roles.entity,
    )


def source_from_frame(  # noqa: PLR0913 - one keyword per part of a task
    df: pd.DataFrame,
    *,
    name: str,
    target: str,
    metric: str | MetricSpec,
    splits: Any,
    problem_type: str | None = None,
    row_budget: RowBudget | None = None,
    train_sampling: TrainSampling | None = None,
    stratified: bool = False,
    horizon: float | None = None,
    horizon_unit: str | None = None,
    group_context: str = "none",
    special_features: Sequence[DeclaredSpecialFeature] = (),
    **column_roles: Any,
) -> TaskSource:
    """The source of a task from a frame: the format-2 metadata a built container would carry.

    Args:
        df: The data, one row per sample. Its index is replaced by the row positions.
        name: The task's name.
        target: The target column.
        metric: A metric name of :data:`data_foundry.metrics.METRICS`, or a full spec.
        splits: The outer splits: a list of ``(train, test)`` row positions (one repeat), or
            ``{repeat: {fold: (train, test)}}``.
        problem_type: ``binary``, ``multiclass`` or ``regression``; read from the target when ``None``.
        row_budget: The most rows a fit and a test side hold.
        train_sampling: How a train side is sampled to the budget; a default by regime when ``None``.
        stratified: Whether the splits are stratified on the target.
        horizon: Temporal tasks: the length of a test window.
        horizon_unit: The unit of ``horizon``.
        group_context: What a model may use about a row's group when it predicts the row: ``none``, ``all_rows``
            or ``past_rows`` (:attr:`~data_foundry.schema.Grouping.context`). ``past_rows`` needs ``group_time``.
        special_features: The columns that need handling beyond their dtype, as a container declares them
            (:class:`~data_foundry.schema.SpecialFeature`): a SMILES column, the columns of a spectrum.
        **column_roles: The fields of :class:`~data_foundry.task.ColumnRoles`. ``validation_weight`` is the metric's
            row weight; a ``sample_weight`` that names another column is a weight for training alone; ``unit`` needs
            the ``validation_weight`` that makes each unit count once.

    Raises:
        TypeError: A keyword that is no column role.
        ValueError: An unknown metric, a column that is not in the frame, or metadata the schema refuses.
    """
    roles, task = _frame_metadata(
        df,
        name=name,
        target=target,
        metric=metric,
        problem_type=problem_type,
        stratified=stratified,
        column_roles=column_roles,
        group_context=group_context,
        special_features=special_features,
    )
    if row_budget is not None and train_sampling is None:
        default = "newest_year" if roles.time is not None else "random"
        train_sampling = TrainSampling(default=default, unit="groups" if roles.group else "rows")
    experiment = PredictiveMLSplitsMetadata(
        splits_comment="The splits passed to Task.from_frame.",
        splits=_splits(splits),
        time_horizon=horizon,
        time_horizon_unit=horizon_unit,
        time_gap=roles.gap,
        time_gap_unit=roles.gap_unit,
        row_budget=row_budget,
        train_sampling=train_sampling,
    )
    about = {"name": name, "built_by": "Task.from_frame", "data_foundry_version": data_foundry_version()}
    return TaskSource(
        name=name,
        uuid=str(uuid7()),
        dataset=CuratedContainer._text_categories_as_object(df.reset_index(drop=True)),
        task_metadata=task,
        experiment_metadata=experiment,
        about=about,
        entity=roles.entity,
    )


def _listed(value: Any) -> Any:
    """A tuple of column names as the list the schema takes; anything else as it is."""
    return list(value) if isinstance(value, tuple) else value
