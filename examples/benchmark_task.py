"""Benchmark a model on a task: every feature kind encoded, the fit within the row budget, scored by the task's metric.

``run_a_task.py`` is this loop at its smallest. This script adds what a benchmark of real datasets meets:

* the row budget. A task with one (``info.row_budget``) keeps every train row, and ``split.train_index()`` hands out
  ``default_rows``, the sample of at most ``row_budget.train`` rows a fit uses. The index holds the labels and role
  columns of the train side and no feature, so a method that draws its own sample can do so before any feature is
  read;
* the feature kinds, ``info.columns(kind)``: numeric, categorical (an ordered one is an ordinal), ``datetime``,
  ``text``, and the special features (a molecule's ``smiles`` column, the columns of a ``spectrum``);
* the training weight, ``train.sample_weight`` (``None`` for most tasks): the model is fitted with it as each row's
  weight, and the metric weights the test rows the same way.

Each kind enters the model in the encoding the package recommends (``data_foundry.encodings``): a date by skrub's
``DatetimeEncoder`` (seconds since 1970 when skrub is not installed), text by TF-IDF and a truncated SVD fitted on
the train rows of each split, an ordinal by its order. A SMILES column is left out here: it needs an encoding by
kind (``data_foundry.special``) and never reaches a model as text. The model is scikit-learn's histogram gradient
boosting, which takes the unordered categoricals as they are. Swap in your own model and encodings; keep the splits,
``X`` and ``split.score``.

Run::

    python examples/benchmark_task.py                       # the format-2 toy shipped with the package
    python examples/benchmark_task.py <container folder>
    python examples/benchmark_task.py airfoil_self_noise    # a dataset of the BeyondArena collection, by name

Requires ``scikit-learn>=1.4``; skrub (the ``encodings`` extra) for the recommended date encoding.
"""

from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor

from data_foundry.curation_container import CuratedContainer
from data_foundry.encodings import encode_text_tfidf
from data_foundry.examples import load_toy_container
from data_foundry.task import Predictions, Task, TaskInfo

MAX_CATEGORIES = 255
"""Histogram gradient boosting takes at most this many levels in a categorical; a wider one enters as its codes."""


def main(source: str | None = None, folder: str | None = None) -> list[float]:
    """Benchmark the task of ``source``; return the test error of every outer split.

    Args:
        source: A container folder or a BeyondArena dataset name; the format-2 toy when ``None``.
        folder: Where the task's files are written; a temporary folder when ``None``.
    """
    with tempfile.TemporaryDirectory() as scratch:
        return benchmark(Task.from_container(_load(source), path=Path(folder or scratch) / "task"))


def benchmark(task: Task) -> list[float]:
    """Every outer split of ``task``: fit on its train rows, predict its test rows, score them by the task's metric."""
    info = task.info
    metric = info.metric
    print(f"{task.name}: {info.problem_type}, {info.outer.kind} outer splits")
    print(f"Metric: {metric.name} (takes {metric.prediction}; ", end="")
    print(f"{'higher' if metric.greater_is_better else 'lower'} is better); errors below: lower is better, 0 at best")
    kinds = pd.Series([kind for _name, kind in info.feature_kinds]).value_counts()
    print(f"{len(info.features)} features: " + ", ".join(f"{count} {kind}" for kind, count in kinds.items()))
    if info.column_roles.sample_weight:
        print(f"Every model is fitted with `{info.column_roles.sample_weight}` as the row weight")
    if info.row_budget is not None:
        sampling = info.train_sampling
        print(f"Train budget: at most {info.row_budget.train:,} rows per fit, ", end="")
        print(f"sampled by `{sampling.default}` in units of {sampling.unit}")

    errors: list[float] = []
    for facts in task.spec.split_facts:  # the shipped outer splits; never re-split or shuffle them
        split = task.split(facts.repeat, facts.fold)
        index = split.train_index()  # labels and role columns of the train side, no feature
        train = split.train(index.default_rows)  # the sample within the row budget; every row without one
        test = split.test()
        x_train, x_test = encode(train.X, test.X, info)
        if info.classes is None:
            model = HistGradientBoostingRegressor(categorical_features="from_dtype", random_state=42)
        else:
            model = HistGradientBoostingClassifier(categorical_features="from_dtype", random_state=42)
        # the training weight is the metric's row weight: a model fitted without it targets another quantity
        model.fit(x_train, train.y, sample_weight=train.sample_weight)
        scores = split.score(_predict(model, x_test, info))
        errors.append(scores.test_error)
        print(f"  repeat {facts.repeat}  fold {facts.fold}:  {len(train):,} train rows,  error {scores.test_error:.4f}")
    print(f"Mean {metric.name} error over {len(errors)} splits: {np.mean(errors):.4f}  (std {np.std(errors):.4f})")
    return errors


def encode(x_train: pd.DataFrame, x_test: pd.DataFrame, info: TaskInfo) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The features of both sides in a form the model takes.

    The encodings that need no fit read one value at a time, so both sides go through them together
    (:func:`encode_rows`). Text is fitted on the train rows and applied to the test rows.
    """
    rows = encode_rows(pd.concat([x_train, x_test]), info)
    x_train, x_test = rows.loc[x_train.index], rows.loc[x_test.index]
    for column in info.columns("text"):
        train, test = encode_text_tfidf(x_train[column], x_test[column], prefix=f"{column}_tfidf_")
        x_train = pd.concat([x_train.drop(columns=column), train], axis=1)
        x_test = pd.concat([x_test.drop(columns=column), test], axis=1)
    return x_train, x_test


def encode_rows(x: pd.DataFrame, info: TaskInfo) -> pd.DataFrame:
    """``x`` with every encoding that needs no fit: ordinals, wide categoricals, dates and booleans. Text stays."""
    out: dict[str, pd.Series] = {}
    for column in x.columns:
        values = x[column]
        if column in info.columns("smiles"):
            print(f"left out `{column}`: a SMILES needs an encoding by kind (data_foundry.special)")
        elif isinstance(values.dtype, pd.CategoricalDtype) and (values.cat.ordered or _wide(values)):
            # an ordinal by its order; a categorical too wide for the model by its codes (missing stays missing)
            out[column] = values.cat.codes.astype(float).where(values.notna())
        elif pd.api.types.is_datetime64_any_dtype(values) or isinstance(values.dtype, pd.PeriodDtype):
            encoded = _encode_datetime(values)
            out.update({name: encoded[name] for name in encoded.columns})
        elif pd.api.types.is_bool_dtype(values):
            out[column] = values.astype(float)
        elif (
            pd.api.types.is_numeric_dtype(values)
            or isinstance(values.dtype, pd.CategoricalDtype)
            or column in info.columns("text")
        ):
            out[column] = values
        else:
            print(f"left out `{column}`: dtype {values.dtype} has no encoding here")
    return pd.DataFrame(out, index=x.index)


def _encode_datetime(values: pd.Series) -> pd.DataFrame:
    """Skrub's encoding of a date (the recommended one), or seconds since 1970 without skrub."""
    if isinstance(values.dtype, pd.PeriodDtype):
        values = values.dt.to_timestamp()
    try:
        from data_foundry.encodings import encode_datetime  # noqa: PLC0415 - skrub is optional

        return encode_datetime(values, prefix=f"{values.name}_")
    except ImportError:
        if values.dt.tz is not None:
            values = values.dt.tz_convert("UTC").dt.tz_localize(None)
        seconds = (values - pd.Timestamp("1970-01-01")) / pd.Timedelta(seconds=1)
        return seconds.rename(f"{values.name}_seconds").to_frame()


def _predict(model, x: pd.DataFrame, info: TaskInfo) -> Predictions:
    """The predictions of ``model`` in the form the task's metric takes."""
    if info.metric.prediction == "proba":
        # One column per class in the order of info.classes (sorted, scikit-learn's `classes_`), also for an ordered
        # target. A split whose train rows lack a class gets 0 for it.
        proba = pd.DataFrame(model.predict_proba(x), columns=model.classes_)
        values = proba.reindex(columns=list(info.classes), fill_value=0.0).to_numpy()
    else:
        values = model.predict(x)
    return Predictions(values, kind=info.metric.prediction, index=x.index)


def _load(source: str | None) -> CuratedContainer:
    """The toy, a container folder, or a dataset of the BeyondArena collection by name (downloaded once)."""
    if source is None:
        return load_toy_container(format_version=2)
    if Path(source).is_dir():
        return CuratedContainer.load(source)
    from data_foundry.collections import BEYOND_ARENA  # noqa: PLC0415 - only this branch needs the network

    return BEYOND_ARENA.get_dataset(source)


def _wide(values: pd.Series) -> bool:
    return len(values.cat.categories) > MAX_CATEGORIES


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "source", nargs="?", help="A container folder or a BeyondArena dataset name (default: the format-2 toy)."
    )
    main(parser.parse_args().source)
