"""A task and its outer splits: a spec plus lazy access to the rows.

:class:`Task` opens from ``task.json`` and ``container.json`` alone. Rows are read when a :class:`Split` asks for
them, and only the columns each caller may see: a sampler gets labels and role columns
(:meth:`Split.train_index`), a method the rows it learns from (:meth:`Split.train`) and the features of the test rows
(:meth:`Split.test`), and :meth:`Split.score` is the only reader of test labels.
"""

from __future__ import annotations

import shutil
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any, Literal

import numpy as np

from data_foundry.row_table import split_column
from data_foundry.task._build import TaskSource, build_spec, source_from_frame
from data_foundry.task._data import (
    Predictions,
    RowScorer,
    Scores,
    TestData,
    TrainData,
    TrainIndex,
    labels_hash,
    role_values,
    scorer_for,
)
from data_foundry.task._layout import PINNED_FILES, TaskStorage, write_task_folder
from data_foundry.task._spec import TaskInfo, TaskRef, TaskSpec, budget_column, scorer_columns, split_positions

if TYPE_CHECKING:
    import pandas as pd

    from data_foundry.curation_container import CuratedContainer
    from data_foundry.release import ReleaseStore
    from data_foundry.schema import MetricSpec

TASK_CACHE_FOLDER = "tasks"
"""The folder of the Data Foundry cache that holds the tasks written without a path, as ``<name>/<task_fp>/``."""


def _unique(columns: list[str | None]) -> list[str]:
    return list(dict.fromkeys(c for c in columns if c is not None))


def _read_only(array: np.ndarray) -> np.ndarray:
    view = array.view()
    view.flags.writeable = False
    return view


@dataclass(frozen=True, eq=False)
class Task:
    """A dataset as a benchmark uses it: its :class:`~data_foundry.task.TaskSpec` plus lazy access to the rows.

    Attributes:
        spec: The task spec: identity, the part a method may see, the sizes of the outer splits.
        ref: How a work item names this task; :meth:`open` turns it back into the task.
        storage: Where the task's files are.
    """

    spec: TaskSpec
    ref: TaskRef
    storage: TaskStorage = field(repr=False)

    @property
    def name(self) -> str:
        """The dataset's name."""
        return self.spec.name

    @property
    def seed(self) -> int:
        """The dataset's root seed."""
        return self.spec.seed

    @property
    def fit_key(self) -> str:
        """The identity of everything a prediction depends on."""
        return self.spec.fit_key

    @property
    def info(self) -> TaskInfo:
        """The part of the task a method may see."""
        return self.spec.info

    @property
    def about(self) -> dict[str, Any]:
        """The descriptive metadata (``about.json``), read on request; no run reads it."""
        return self.storage.read_about()

    @classmethod
    def load(cls, name: str, *, release: str, store: str | ReleaseStore | None = None) -> Task:
        """The dataset ``name`` of ``release``; its pinned files are fetched and checked on first use.

        Args:
            name: The dataset's name.
            release: The release, as ``"<line>@<version>"``.
            store: Where the release is read from (:func:`data_foundry.release.get_release`).
        """
        from data_foundry.release import get_release  # noqa: PLC0415 - the release package imports this module

        return get_release(release, store=store).task(name)

    @classmethod
    def open(cls, ref: TaskRef, *, store: str | ReleaseStore | None = None) -> Task:
        """The task a :class:`~data_foundry.task.TaskRef` names: a dataset of a release, or a local task folder.

        Raises:
            ValueError: The folder of ``ref.path`` holds a task of another name.
        """
        if ref.path is None:
            return cls.load(ref.name, release=ref.release, store=store)
        storage = TaskStorage.in_folder(ref.path)
        spec = storage.spec()
        if spec.name != ref.name:
            raise ValueError(f"{ref.path} holds the task {spec.name!r}, not {ref.name!r}.")
        return cls(spec=spec, ref=ref, storage=storage)

    @classmethod
    def from_frame(
        cls,
        df: pd.DataFrame,
        *,
        target: str,
        metric: str | MetricSpec,
        splits: Any,
        name: str = "task",
        path: str | Path | None = None,
        seed: int | None = None,
        **options: Any,
    ) -> Task:
        """A task of your own data: written as a local task folder and opened like a released one.

        Args:
            df: The data, one row per sample.
            target: The target column.
            metric: A metric name of :data:`data_foundry.metrics.METRICS`, or a full spec. An unknown name raises.
            splits: The outer splits: a list of ``(train, test)`` row positions, or
                ``{repeat: {fold: (train, test)}}``.
            name: The task's name.
            path: The folder to write. ``None`` writes ``<cache>/tasks/<name>/<task_fp>/`` and reuses a folder that
                is there, so the same data gives the same folder.
            seed: The task's root seed; from the name when ``None``.
            **options: The column roles (the fields of :class:`~data_foundry.task.ColumnRoles`, such as
                ``group="customer_id"`` or ``time="date"``), and ``problem_type``, ``row_budget``, ``train_sampling``,
                ``stratified``, ``horizon`` and ``horizon_unit``
                (:func:`~data_foundry.task._build.source_from_frame`).
        """
        source = source_from_frame(df, name=name, target=target, metric=metric, splits=splits, **options)
        return cls.open(TaskRef(name=name, path=str(_write(source, path, seed=seed))))

    @classmethod
    def from_container(
        cls, container: CuratedContainer, *, path: str | Path | None = None, revision: int = 1, seed: int | None = None
    ) -> Task:
        """The task of a built container (format 1 or 2), written as a local task folder.

        Args:
            container: The container, with its frame loaded.
            path: The folder to write; ``None`` as in :meth:`from_frame`.
            revision: The display counter of the task's releases.
            seed: The dataset's root seed; from the name when ``None``.
        """
        source = TaskSource.of(container)
        return cls.open(TaskRef(name=source.name, path=str(_write(source, path, revision=revision, seed=seed))))

    def split(self, repeat: int, fold: int) -> Split:
        """One outer split, by address.

        Raises:
            KeyError: The task has no such split.
        """
        return Split(self, repeat, fold)

    def frame(self, rows: np.ndarray | None = None) -> pd.DataFrame:
        """Every column of ``rows`` (row positions; default every row), for analysis. No run calls it."""
        return self.storage.frame(None, rows)

    def check(self) -> None:
        """Hold the spec against the task's files (:meth:`~data_foundry.task.TaskSpec.check`); reads every row."""
        self.spec.check(self.frame(), self.storage.row_table())


def _write(source: TaskSource, path: str | Path | None, *, revision: int = 1, seed: int | None = None) -> Path:
    """Write the task of ``source`` and return its folder: ``path``, or the cache folder of its ``task_fp``."""
    from data_foundry.collections import resolve_cache_dir  # noqa: PLC0415 - only when a task is written

    spec, rows = build_spec(source, revision=revision, seed=seed)
    folder = resolve_cache_dir(None) / TASK_CACHE_FOLDER / spec.name / spec.task_fp if path is None else Path(path)
    if all((folder / name).is_file() for name in PINNED_FILES):
        stored = TaskStorage.in_folder(folder).spec()
        if stored.task_fp != spec.task_fp:
            raise ValueError(f"{folder} holds another task ({stored.name}, task_fp {stored.task_fp}).")
        return folder
    folder.parent.mkdir(parents=True, exist_ok=True)
    partial = Path(tempfile.mkdtemp(dir=folder.parent, prefix=f".{folder.name}.", suffix=".partial"))
    try:
        write_task_folder(partial, source, spec, rows)
        if folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
        try:
            partial.rename(folder)
        except OSError:
            if not all((folder / name).is_file() for name in PINNED_FILES):  # not another process's finished write
                raise
    finally:
        shutil.rmtree(partial, ignore_errors=True)
    return folder


class Split:
    """One outer split of a task: who gets which rows.

    The split reads its two columns of the row table on first use, and after that only the rows and columns each
    method names.
    """

    def __init__(self, task: Task, repeat: int, fold: int) -> None:
        """The split ``(repeat, fold)`` of ``task``.

        Raises:
            KeyError: The task has no such split.
        """
        self.task = task
        self.repeat = repeat
        self.fold = fold
        self.facts = task.spec.split_address(repeat, fold)
        self._sides: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None

    def __repr__(self) -> str:
        return f"Split({self.task.name!r}, repeat={self.repeat}, fold={self.fold})"

    def _rows(self) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """The train side, the test side and the default train sample (positions into the train side)."""
        if self._sides is None:
            columns = [split_column(self.repeat, self.fold)]
            if self.task.info.row_budget is not None:
                columns.append(budget_column(self.repeat, self.fold))
            table = self.task.storage.row_table(columns)
            self._sides = tuple(_read_only(side) for side in split_positions(table, self.repeat, self.fold))
        return self._sides

    def positions(self, side: Literal["train", "test"]) -> np.ndarray:
        """The rows of one side as ascending row positions in the frame; the train side before any sampler."""
        if side not in ("train", "test"):
            raise ValueError(f"side is train or test, not {side!r}.")
        return self._rows()[0 if side == "train" else 1]

    def train_index(self) -> TrainIndex:
        """The labels and role columns of the train side, for a row sampler; no feature is read."""
        info, storage = self.task.info, self.task.storage
        roles = info.column_roles
        train, _test, default = self._rows()
        columns = _unique([info.target, *roles.group, roles.time, roles.group_time, roles.unit, roles.sample_weight])
        frame = storage.frame(columns, train)
        values = role_values(frame, info, self.task.spec.scoring)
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
            default_rows=default,
            info=info,
            read_features=self._train_features,
        )

    def _train_features(self, columns: list[str]) -> pd.DataFrame:
        return self.task.storage.frame(columns, self._rows()[0])

    def train(self, rows: np.ndarray | None = None) -> TrainData:
        """The rows a method may learn from.

        Args:
            rows: Positions into the train side, as a sampler returns them: unique, and within the row budget.
                ``None`` takes ``TrainIndex.default_rows``, the sample Data Foundry drew.

        Returns:
            The data of these rows, in ascending row position whatever the order of ``rows``.

        Raises:
            ValueError: ``rows`` names a row twice or outside the train side, or holds more rows than the budget.
        """
        info, storage, scoring = self.task.info, self.task.storage, self.task.spec.scoring
        train, _test, default = self._rows()
        positions = train[default if rows is None else self._checked(rows, len(train))]
        roles = info.column_roles
        role_columns = roles.columns()
        kept = storage.frame(_unique([info.target, *role_columns, *scorer_columns(info, scoring)]), positions)
        role_frame = kept[role_columns]
        weights = {
            name: None if column is None else kept[column].astype(float)
            for name, column in (("sample", roles.sample_weight), ("validation", roles.validation_weight))
        }
        return TrainData(
            X=storage.frame(info.features, positions),
            y=kept[info.target],
            sample_weight=weights["sample"],
            validation_weight=weights["validation"],
            **role_values(role_frame, info, scoring),
            info=info,
            scorer=scorer_for(info, scoring, kept),
            roles=role_frame,
        )

    def _checked(self, rows: np.ndarray, n_train: int) -> np.ndarray:
        """``rows`` as sorted positions into the train side."""
        rows = np.asarray(rows)
        if rows.ndim != 1 or not np.issubdtype(rows.dtype, np.integer):
            raise ValueError("the rows of a train set are a 1-d array of integer positions into the train side.")
        picked = np.unique(rows)
        if len(picked) != len(rows) or (len(picked) and (picked[0] < 0 or picked[-1] >= n_train)):
            raise ValueError(
                f"the rows of a train set are unique positions into the {n_train:,} rows of the train side."
            )
        budget = self.task.info.row_budget
        if budget is not None and len(picked) > budget.train:
            raise ValueError(f"{len(picked):,} rows are over the task's train budget of {budget.train:,} rows.")
        return picked

    def test(self) -> TestData:
        """The features and role keys of the test rows; no label, weight or scoring column is read."""
        info, storage = self.task.info, self.task.storage
        roles = info.column_roles
        test = self._rows()[1]
        visible = _unique(
            [
                *roles.group,
                roles.time if roles.time_of == "features" else None,
                roles.group_time if roles.group_time_of == "features" else None,
                roles.unit,
            ]
        )
        X = storage.frame(info.features, test)
        role_frame = storage.frame(visible, test) if visible else X[[]]
        values = role_values(role_frame, info, self.task.spec.scoring)
        return TestData(
            X=X, groups=values["groups"], time=values["time"], units=values["units"], info=info, roles=role_frame
        )

    def test_scorer(self) -> RowScorer:
        """The task metric bound to the test rows. It holds the test labels: :meth:`score` is its caller."""
        info, scoring = self.task.info, self.task.spec.scoring
        columns = _unique([info.target, *scorer_columns(info, scoring)])
        return scorer_for(info, scoring, self.task.storage.frame(columns, self._rows()[1]))

    def score(self, final: Predictions, *, raw: Predictions | None = None) -> Scores:
        """The scores of test predictions; the only reader of test labels.

        Args:
            final: The predictions that count, one per test row: after calibration and a decision rule.
            raw: The model's raw output on the same rows; ``final`` when ``None``.

        Raises:
            ValueError: A prediction does not name exactly the test rows, or is of another kind than the metric takes.
        """
        scorer = self.test_scorer()
        error = scorer(final)
        return Scores(
            metric=self.task.info.metric.name,
            score_fp=self.task.spec.fingerprints.score,
            test_error=error,
            test_error_raw=error if raw is None else scorer(raw),
            val_error=None,
            n_test_units=scorer.n_units,
            test_labels_hash=labels_hash(scorer.rows[self.task.info.target]),
        )


def open_split(ref: TaskRef, repeat: int, fold: int, *, store: str | ReleaseStore | None = None) -> tuple[Task, Split]:
    """The task a work item names and one of its outer splits.

    With a store that holds its files on local disk (a folder: the run mirror, or the copy of it that a worker
    staged) nothing is downloaded and nothing is copied: the task reads the store's files where they are.

    Args:
        ref: The task of the work item.
        repeat: The repeat of the split.
        fold: The fold of the split.
        store: The store a released task is read from; ``None`` is the store ``DATA_FOUNDRY_RELEASE_STORE`` names,
            else the release's default.
    """
    task = Task.open(ref, store=store)
    return task, task.split(repeat, fold)
