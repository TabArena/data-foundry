"""What a dataset is to a benchmark, and who gets which part of it.

A :class:`Task` is a :class:`TaskSpec` (``task.json``: identity, the part a method may see, the size of every outer
split) plus lazy access to the rows. It comes from a release, from a built container or from a frame of your own, and
all three go through one code path::

    from data_foundry.task import Predictions, Task

    task = Task.load("fremtpl2", release="TabArena-v0.2-dev-tiny@2026.12.0-rc5")
    task = Task.from_frame(df, target="churned", metric="roc_auc", splits=splits, group="customer_id")

    split = task.split(repeat=0, fold=0)
    index = split.train_index()                 # labels and role columns of the train side, for a row sampler
    train = split.train(index.default_rows)     # X holds features only; weights, groups and the scorer come typed
    test = split.test()                         # features and role keys of the test rows, no labels
    model.fit(train.X, train.y, sample_weight=train.sample_weight)
    pred = Predictions(model.predict_proba(test.X), kind="proba", index=test.X.index)
    scores = split.score(pred)                  # the only reader of test labels; an error, lower is better

A work item names a task by a :class:`TaskRef`, and a worker turns it back into the task and one split with
:func:`open_split`. :func:`shift_time` is the arithmetic of a gap on a time column, for an inner split that repeats
the gap of the outer splits. A :class:`SplitReference` (``split.reference()``) is the labels and role columns of one
split as a file: stored predictions are scored against it without the container.

:class:`BenchmarkTask` (``container.task()``) is the view of a loaded container that predates :class:`Task`; it reads
both container formats and stays until its callers have moved. Like the other consumer modules, this package loads
nothing of the build side.
"""

from __future__ import annotations

from data_foundry.task._build import TaskSource, build_spec, root_seed, source_from_frame, task_metadata_v2
from data_foundry.task._data import (
    Predictions,
    RowScorer,
    Scorer,
    Scores,
    TestData,
    TestIndex,
    TrainData,
    TrainIndex,
    error_of,
    labels_hash,
)
from data_foundry.task._frame import TrainFrame
from data_foundry.task._layout import (
    ABOUT_FILE,
    CONTAINER_FILE,
    DATA_FILE,
    PINNED_FILES,
    ROW_GROUP_ROWS,
    TASK_FILE,
    TaskStorage,
    write_task_folder,
)
from data_foundry.task._reference import REFERENCE_VERSION, SplitReference
from data_foundry.task._spec import (
    SCORER_VERSION,
    TASK_SPEC_VERSION,
    ColumnRoles,
    Fingerprints,
    OuterSplit,
    Scoring,
    SpecialFeature,
    SplitFacts,
    TaskInfo,
    TaskRef,
    TaskSpec,
    budget_column,
    fingerprint,
    group_key,
)
from data_foundry.task._task import Split, Task, open_split
from data_foundry.task._time import shift_time
from data_foundry.task._view import (
    BENCHMARK_TASK_FILE,
    FORMAT_1_METRICS,
    TASK_VIEW_VERSION,
    BenchmarkTask,
    Fold,
    Regime,
    SpecialMode,
    SplitRoles,
    _format_1_spec,  # noqa: F401 - the shipped-collection tests read it from here
    data_foundry_version,
    task_view_mismatch,
)

__all__ = [
    "ABOUT_FILE",
    "BENCHMARK_TASK_FILE",
    "CONTAINER_FILE",
    "DATA_FILE",
    "FORMAT_1_METRICS",
    "PINNED_FILES",
    "REFERENCE_VERSION",
    "ROW_GROUP_ROWS",
    "SCORER_VERSION",
    "TASK_FILE",
    "TASK_SPEC_VERSION",
    "TASK_VIEW_VERSION",
    "BenchmarkTask",
    "ColumnRoles",
    "Fingerprints",
    "Fold",
    "OuterSplit",
    "Predictions",
    "Regime",
    "RowScorer",
    "Scorer",
    "Scores",
    "Scoring",
    "SpecialFeature",
    "SpecialMode",
    "Split",
    "SplitFacts",
    "SplitReference",
    "SplitRoles",
    "Task",
    "TaskInfo",
    "TaskRef",
    "TaskSource",
    "TaskSpec",
    "TaskStorage",
    "TestData",
    "TestIndex",
    "TrainData",
    "TrainFrame",
    "TrainIndex",
    "budget_column",
    "build_spec",
    "data_foundry_version",
    "error_of",
    "fingerprint",
    "group_key",
    "labels_hash",
    "open_split",
    "root_seed",
    "shift_time",
    "source_from_frame",
    "task_metadata_v2",
    "task_view_mismatch",
    "write_task_folder",
]
