"""The smallest run of a method on a task: every outer split fitted, predicted and scored.

``python examples/run_a_task.py [container folder | BeyondArena dataset name]`` (default: the format-2 toy shipped
with the package, which needs no network). A task is the part of a dataset a method works with:

* ``split.train()`` holds the rows a method may learn from. ``X`` holds the features and nothing else; the training
  weight, the groups and the time of the rows come as typed fields next to it.
* ``split.test()`` holds the features of the test rows, without labels.
* ``split.score()`` is the only reader of the test labels. It scores by the task's own metric and returns an error:
  lower is better, 0 at the metric's best value.

``benchmark_task.py`` adds the row budget and the encodings of dates and text, ``task_from_a_frame.py`` makes a task
of your own data with an inner validation split, and ``task_and_release.py`` runs the tasks of a release.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor

from data_foundry.curation_container import CuratedContainer
from data_foundry.examples import load_toy_container
from data_foundry.task import Predictions, Task, TaskInfo


def inputs(x: pd.DataFrame) -> pd.DataFrame:
    """An ordered category by its order, as a number; the other columns as they are."""
    ordinal = [c for c in x.columns if isinstance(x[c].dtype, pd.CategoricalDtype) and x[c].cat.ordered]
    return x.assign(**{c: x[c].cat.codes.where(x[c].notna()) for c in ordinal})


def predict(model, x: pd.DataFrame, info: TaskInfo) -> Predictions:
    """The predictions of ``model`` in the form the task's metric takes (``info.metric.prediction``)."""
    if info.metric.prediction == "proba":  # one column per class, in the order of info.classes
        proba = pd.DataFrame(model.predict_proba(x), columns=model.classes_)
        values = proba.reindex(columns=list(info.classes), fill_value=0.0).to_numpy()
    else:
        values = model.predict(x)
    return Predictions(values, kind=info.metric.prediction, index=x.index)


def load(source: str | None) -> CuratedContainer:
    """The toy, a container folder, or a dataset of the BeyondArena collection by name (downloaded once)."""
    if source is None:
        return load_toy_container(format_version=2)
    if Path(source).is_dir():
        return CuratedContainer.load(source)
    from data_foundry.collections import BEYOND_ARENA  # noqa: PLC0415 - only this branch needs the network

    return BEYOND_ARENA.get_dataset(source)


def main(source: str | None = None, folder: str | None = None) -> list[float]:
    """Fit and score every outer split of the task of ``source``; return the test errors.

    Args:
        source: A container folder or a BeyondArena dataset name; the format-2 toy when ``None``.
        folder: Where the task's files are written; a temporary folder when ``None``.
    """
    with tempfile.TemporaryDirectory() as scratch:
        task = Task.from_container(load(source), path=Path(folder or scratch) / "task")
        info = task.info  # what a method may see: problem type, classes, metric, feature kinds, the outer split
        print(f"{task.name}: {info.problem_type}, scored by {info.metric.name}, {info.outer.kind} outer splits")
        model_class = HistGradientBoostingRegressor if info.classes is None else HistGradientBoostingClassifier
        errors = []
        for facts in task.spec.split_facts:  # the shipped outer splits; never re-split or shuffle them
            split = task.split(facts.repeat, facts.fold)
            train, test = split.train(), split.test()
            model = model_class(categorical_features="from_dtype", random_state=task.seed % 2**31)
            model.fit(inputs(train.X), train.y, sample_weight=train.sample_weight)
            scores = split.score(predict(model, inputs(test.X), info))
            errors.append(scores.test_error)
            print(f"  r{facts.repeat}/f{facts.fold}: {scores.metric} error {scores.test_error:.4f}")
        return errors


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
