"""Train rows of a frame of your own, without an outer split.

A :class:`~data_foundry.task.Task` says who gets which rows. A :class:`TrainFrame` has train rows only: it gives the
same :class:`~data_foundry.task.TrainData` a split gives, and the rows to predict arrive later
(:meth:`TrainFrame.test`). An estimator fits on one.
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

import numpy as np

from data_foundry.curation_container import CuratedContainer
from data_foundry.task._build import scoring_of, source_without_splits, task_info
from data_foundry.task._data import checked_rows, read_test, read_train, read_train_index
from data_foundry.task._spec import OuterSplit, Scoring, TaskInfo, plain

if TYPE_CHECKING:
    from collections.abc import Sequence

    import pandas as pd

    from data_foundry.schema import MetricSpec, SpecialFeature
    from data_foundry.task._data import TestData, TrainData, TrainIndex


@dataclass(frozen=True, eq=False)
class _FrameRows:
    """Reads columns of a frame; an object, so that what holds it can be pickled."""

    frame: pd.DataFrame = field(repr=False)

    def __call__(self, columns: list[str]) -> pd.DataFrame:
        return self.frame[list(columns)]


@dataclass(frozen=True, eq=False)
class TrainFrame:
    """A frame of train rows with its target, metric and column roles.

    Attributes:
        info: What a method may see of the task: features, roles, metric, classes.
        scoring: How predictions become a score.
        frame: The rows, indexed by row position.
    """

    info: TaskInfo
    scoring: Scoring
    frame: pd.DataFrame = field(repr=False)

    @classmethod
    def of(
        cls,
        df: pd.DataFrame,
        *,
        target: str,
        metric: str | MetricSpec,
        problem_type: str | None = None,
        classes: Sequence[Any] | None = None,
        outer: OuterSplit | None = None,
        name: str = "frame",
        group_context: str = "none",
        special_features: Sequence[SpecialFeature] = (),
        **column_roles: Any,
    ) -> TrainFrame:
        """The train rows ``df`` with their roles.

        Args:
            df: The rows, one per sample. Its index is replaced by the row positions.
            target: The target column.
            metric: A metric name of :data:`data_foundry.metrics.METRICS`, or a full spec.
            problem_type: ``binary``, ``multiclass`` or ``regression``; read from the target when ``None``.
            classes: The classes of a classification target, in order, when the rows may miss one; the sorted
                values of the target when ``None``.
            outer: How predictions for new rows will be tested, which a default inner split repeats. ``None`` says
                there is no outer split: zero repeats and folds, of the kind the roles give, stratified on a
                classification target.
            name: A name for error messages.
            group_context: What a model may use about a row's group when it predicts the row: ``none``,
                ``all_rows`` or ``past_rows``, which needs ``group_time``.
            special_features: The columns that need handling beyond their dtype, as a container declares them
                (:class:`~data_foundry.schema.SpecialFeature`).
            **column_roles: The fields of :class:`~data_foundry.task.ColumnRoles`, such as ``group="customer_id"``,
                ``time="date"`` or ``sample_weight="exposure"``.

        Raises:
            TypeError: A keyword that is no column role.
            ValueError: An unknown metric, a column that is not in the frame, a target value outside ``classes``, or
                more than two classes on a binary task.
        """
        source = source_without_splits(
            df,
            name=name,
            target=target,
            metric=metric,
            problem_type=problem_type,
            group_context=group_context,
            special_features=special_features,
            **column_roles,
        )
        info = task_info(source, outer=outer)
        if classes is not None and info.problem_type != "regression":
            listed = tuple(plain(c) for c in classes)
            unknown = sorted(set(info.classes) - set(listed), key=str)
            if unknown:
                raise ValueError(f"{name}: the target holds {unknown}, which are not among the classes {list(listed)}.")
            if info.problem_type == "binary" and len(listed) != 2:
                raise ValueError(f"{name}: a binary task has two classes, not {list(listed)}; state problem_type.")
            info = dataclasses.replace(info, classes=listed)
        return cls(info=info, scoring=scoring_of(source), frame=source.dataset)

    def __len__(self) -> int:
        """The rows."""
        return len(self.frame)

    def train_index(self) -> TrainIndex:
        """The labels and role columns of the rows, for a row sampler; every row is in its default sample."""
        return read_train_index(self.info, self.scoring, _FrameRows(self.frame), np.arange(len(self.frame)))

    def train(self, rows: np.ndarray | None = None) -> TrainData:
        """The rows a method learns from.

        Args:
            rows: Positions into the frame, as a sampler returns them; every row when ``None``.

        Raises:
            ValueError: ``rows`` names a row twice or outside the frame.
        """
        if rows is None:
            return read_train(self.info, self.scoring, _FrameRows(self.frame))
        picked = checked_rows(rows, len(self.frame), self.info.row_budget)
        return read_train(self.info, self.scoring, _FrameRows(self.frame.iloc[picked]))

    def test_columns(self) -> list[str]:
        """The columns of rows to predict: the features, and the role keys known at prediction time."""
        roles = self.info.column_roles
        columns = [*self.info.features, *roles.group, roles.unit]
        columns += [roles.time] if roles.time_of == "features" else []
        columns += [roles.group_time] if roles.group_time_of == "features" else []
        return list(dict.fromkeys(c for c in columns if c is not None))

    def test(self, df: pd.DataFrame) -> TestData:
        """New rows to predict: the features of the train rows and the role keys known at prediction time.

        Args:
            df: The rows, with the columns of :meth:`test_columns`. Its index is replaced by the row positions.

        Raises:
            ValueError: A column the prediction reads is missing.
        """
        df = CuratedContainer._text_categories_as_object(df.reset_index(drop=True))
        missing = sorted(set(self.test_columns()) - set(df.columns))
        if missing:
            raise ValueError(f"the rows to predict have no column(s) {missing}.")
        return read_test(self.info, self.scoring, _FrameRows(df))
