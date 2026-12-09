"""A task, a release and the mirror of a run, without network: the layer a benchmark runs on.

``python examples/task_and_release.py [folder]`` (default: a temporary folder). It writes the two toy containers of
the package as a release into a folder store, copies the release to a second folder as a run does before it starts
its workers, and then does what a worker does for one work item: open the task and one outer split from the mirror,
fit on the rows a method may learn from, predict the test rows and score them.

A task of your own data goes the same way: ``Task.from_frame(df, target=..., metric=..., splits=...)`` gives the same
``Task``, and ``task.ref`` names it in a work item.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor

from data_foundry.examples import load_toy_container
from data_foundry.release import build_release, get_release
from data_foundry.task import Predictions, TaskRef, open_split

RELEASE = "Toys@2026.12.1"


def inputs(x: pd.DataFrame) -> pd.DataFrame:
    """An ordered category by its order, as a number; the other columns as they are."""
    ordinal = [c for c in x.columns if isinstance(x[c].dtype, pd.CategoricalDtype) and x[c].cat.ordered]
    return x.assign(**{c: x[c].cat.codes.where(x[c].notna()) for c in ordinal})


def work_item(ref: TaskRef, repeat: int, fold: int, mirror: Path) -> float:
    """One work item on a worker: the test error of a model on one outer split, read from the run's mirror."""
    task, split = open_split(ref, repeat, fold, store=mirror)
    train, test = split.train(), split.test()  # X holds features only; weights and groups arrive typed
    info = task.info
    model_class = HistGradientBoostingRegressor if info.classes is None else HistGradientBoostingClassifier
    model = model_class(categorical_features="from_dtype", random_state=task.seed % 2**31)
    model.fit(inputs(train.X), train.y, sample_weight=train.sample_weight)
    if info.metric.prediction == "proba":  # one column per class, in the order of info.classes
        proba = pd.DataFrame(model.predict_proba(inputs(test.X)), columns=model.classes_)
        values = proba.reindex(columns=list(info.classes), fill_value=0.0).to_numpy()
    else:
        values = model.predict(inputs(test.X))
    scores = split.score(Predictions(values, kind=info.metric.prediction, index=test.X.index))
    print(f"{task.name} r{repeat}/f{fold}: {scores.metric} error {scores.test_error:.4f}, {scores.n_test_units} units")
    return scores.test_error


def main(folder: str | None = None) -> list[float]:
    """Build the release, mirror it and run every outer split of its tasks; return the test errors."""
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(folder or scratch)
        build_release(RELEASE, [load_toy_container(format_version=v) for v in (1, 2)], root / "store")

        release = get_release(RELEASE, store=root / "store")
        specs = release.tasks()  # every task.json, no data file
        release.mirror(root / "run" / "release", datasets=[spec.name for spec in specs])

        errors = []
        for spec in specs:
            print(f"{spec.name}: {spec.info.problem_type}, {spec.info.outer.kind} splits, fit_key {spec.fit_key}")
            ref = TaskRef(name=spec.name, release=RELEASE)
            for facts in spec.split_facts:
                errors.append(work_item(ref, facts.repeat, facts.fold, root / "run" / "release"))
        return errors


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
