"""Multi-target tasks: the metrics of a target set, its metadata, its definition, and the task view."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from data_foundry.curation_container import feature_columns
from data_foundry.definition import get_dataset
from data_foundry.multi_target import (
    MULTI_TARGET_METRICS,
    MultiTargetMetric,
    per_target_scores,
    score_multi_target,
)
from data_foundry.schema import MultiTarget, PredictiveMLTaskMetadataV2, TargetColumn
from tests.helpers import DEFINITION, make_spec, write_definition

NUM = ("regression", "regression")


def _energy_reference(y: np.ndarray, x: np.ndarray, beta: float = 1.0) -> float:
    """The energy score by plain loops: mean over rows of E||X-y||^b - 1/2 E||X-X'||^b."""
    total = 0.0
    for i in range(len(y)):
        m = x.shape[1]
        first = np.mean([np.linalg.norm(x[i, k] - y[i]) ** beta for k in range(m)])
        second = np.mean([np.linalg.norm(x[i, k] - x[i, j]) ** beta for k in range(m) for j in range(m)])
        total += first - 0.5 * second
    return total / len(y)


def _spec(name: str, **params) -> dict:
    return MultiTargetMetric.from_context(name, reason="test", params=params).spec()


# --- metrics ------------------------------------------------------------------------------------------------------


def test_the_energy_score_matches_the_loop_definition() -> None:
    rng = np.random.default_rng(0)
    y = rng.normal(size=(7, 2))
    x = rng.normal(size=(7, 5, 2))
    for beta in (0.5, 1.0, 1.5):
        got = score_multi_target(
            _spec("energy_score", beta=beta, standardize=False), y, x, targets=["a", "b"], types=NUM
        )
        assert got == pytest.approx(_energy_reference(y, x, beta))


def test_draws_at_the_truth_score_the_optimum_and_the_right_dependence_wins() -> None:
    rng = np.random.default_rng(1)
    n, m = 400, 60
    z = rng.normal(size=n)
    y = np.column_stack([z, z + 0.1 * rng.normal(size=n)])  # two strongly correlated targets
    exact = np.repeat(y[:, None, :], m, axis=1)
    spec = _spec("energy_score")
    assert score_multi_target(spec, y, exact, targets=["a", "b"], types=NUM) == pytest.approx(0.0, abs=1e-12)
    joint = rng.normal(size=(n, m))
    dependent = np.stack([joint, joint], axis=2)
    independent = np.stack([rng.normal(size=(n, m)), rng.normal(size=(n, m))], axis=2)
    variogram = _spec("variogram_score")
    assert score_multi_target(variogram, y, dependent, targets=["a", "b"], types=NUM) < score_multi_target(
        variogram, y, independent, targets=["a", "b"], types=NUM
    )
    ds = _spec("dawid_sebastiani", ridge=1e-3)
    assert score_multi_target(ds, y, dependent, targets=["a", "b"], types=NUM) < score_multi_target(
        ds, y, independent, targets=["a", "b"], types=NUM
    )


def test_standardizing_makes_the_score_independent_of_units() -> None:
    rng = np.random.default_rng(2)
    y = rng.normal(size=(50, 2))
    x = rng.normal(size=(50, 8, 2))
    spec = _spec("energy_score")
    base = score_multi_target(spec, y, x, targets=["a", "b"], types=NUM)
    scaled = score_multi_target(spec, y * [1.0, 1000.0], x * [1.0, 1000.0], targets=["a", "b"], types=NUM)
    assert scaled == pytest.approx(base)


def test_a_categorical_target_counts_a_wrong_class_as_distance_one() -> None:
    y = pd.DataFrame({"kind": ["a", "b"], "v": [0.0, 0.0]})
    draws = {"kind": np.array([["a", "a"], ["a", "a"]]), "v": np.zeros((2, 2))}
    spec = _spec("energy_score", standardize=False)
    got = score_multi_target(spec, y, draws, targets=["kind", "v"], types=("multiclass_classification", "regression"))
    assert got == pytest.approx(0.5)  # row 1 exact, row 2 one wrong class: distance 1, no spread
    with pytest.raises(ValueError, match="numeric"):
        score_multi_target(
            _spec("variogram_score"), y, draws, targets=["kind", "v"], types=("binary_classification", "regression")
        )


def test_the_point_metrics_average_the_targets() -> None:
    y = np.array([[0.0, 10.0], [2.0, 30.0]])
    pred = np.array([[1.0, 20.0], [1.0, 20.0]])
    assert score_multi_target(_spec("mean_rmse"), y, pred, targets=["a", "b"], types=NUM) == pytest.approx(5.5)
    assert score_multi_target(_spec("mean_nrmse"), y, pred, targets=["a", "b"], types=NUM) == pytest.approx(1.0)
    assert np.isnan(score_multi_target(_spec("mean_nrmse"), np.ones((2, 2)), pred, targets=["a", "b"], types=NUM))
    report = per_target_scores(y, pred, targets=["a", "b"], types=NUM)
    assert report == pytest.approx({"a": 1.0, "b": 10.0})


def test_bad_predictions_are_refused() -> None:
    y = np.zeros((3, 2))
    with pytest.raises(ValueError, match="samples must be"):
        score_multi_target(_spec("energy_score"), y, np.zeros((3, 2)), targets=["a", "b"], types=NUM)
    with pytest.raises(ValueError, match="NaN"):
        score_multi_target(_spec("energy_score"), y, np.full((3, 4, 2), np.nan), targets=["a", "b"], types=NUM)
    with pytest.raises(ValueError, match="beta"):
        MultiTargetMetric.from_context("energy_score", reason="x", params={"beta": 2.0})
    with pytest.raises(ValueError, match="unknown"):
        MultiTargetMetric.from_context("energy", reason="x")


def test_every_registered_metric_is_finite_on_random_draws() -> None:
    rng = np.random.default_rng(3)
    y = rng.normal(size=(30, 3))
    for name, definition in MULTI_TARGET_METRICS.items():
        pred = rng.normal(size=(30, 3)) if definition.prediction == "value" else rng.normal(size=(30, 20, 3))
        got = score_multi_target(_spec(name), y, pred, targets=["a", "b", "c"], types=("regression",) * 3)
        assert np.isfinite(got), name


# --- metadata -----------------------------------------------------------------------------------------------------


def _metadata(**multi) -> PredictiveMLTaskMetadataV2:
    multi_target = MultiTarget(
        targets=[
            TargetColumn(column="y", problem_type="regression"),
            TargetColumn(column="z", problem_type="regression"),
        ],
        objective_metric=MultiTargetMetric.fallback(prediction="samples", reason="test").spec(),
        **multi,
    )
    return PredictiveMLTaskMetadataV2(
        target_column_name="y",
        problem_type="regression",
        objective_metric=make_spec("regression"),
        multi_target=multi_target,
    )


def test_the_metadata_lists_the_set_and_a_single_target_task_stores_nothing_new() -> None:
    task = _metadata(definition="why")
    assert task.target_columns == ["y", "z"]
    assert "multi_target" in task.describe()
    single = PredictiveMLTaskMetadataV2(
        target_column_name="y", problem_type="regression", objective_metric=make_spec("regression")
    )
    assert single.target_columns == ["y"]
    assert single.multi_target is None
    assert "multi_target" in PredictiveMLTaskMetadataV2._OMIT_WHEN_UNSET


def test_the_set_starts_with_the_task_target() -> None:
    with pytest.raises(ValueError, match="targets\\[0\\]"):
        PredictiveMLTaskMetadataV2(
            target_column_name="z",
            problem_type="regression",
            objective_metric=make_spec("regression"),
            multi_target=_metadata().multi_target,
        )
    with pytest.raises(ValueError, match="at least two"):
        MultiTarget(
            targets=[TargetColumn(column="y", problem_type="regression")],
            objective_metric=MultiTargetMetric.fallback(prediction="value", reason="t").spec(),
        )


# --- definition and task view -------------------------------------------------------------------------------------

MULTI = DEFINITION.replace(
    "from data_foundry.definition import AbstractCuratedDataset, FeatureTypes, Metric, Source, TaskSummary,"
    " drop_columns",
    "from data_foundry.definition import (\n    AbstractCuratedDataset, FeatureTypes, Metric, MultiTargetMetric,"
    " Source, Target, TargetSet, TaskSummary, drop_columns,\n)",
).replace(
    """    metric = Metric.fallback(reason="the toy data is generated; it has no source metric")
""",
    """    metric = Metric.fallback(reason="the toy data is generated; it has no source metric")
    multi_target = TargetSet(
        targets=(
            Target("y", "binary_classification"),
            Target("x1", "regression", definition="A generated number."),
        ),
        metric=MultiTargetMetric.{metric},
        definition="A tester predicts the label and the number together.",
    )
""",
)


def test_a_definition_with_a_target_set_builds_both_tasks(tmp_path: Path, warehouse: Path) -> None:
    del warehouse
    body = MULTI.replace("{metric}", 'fallback(prediction="samples", reason="generated")')
    write_definition(tmp_path / "datasets", body=body.format(name="toy_ds", comment="x"))
    result = get_dataset(tmp_path / "datasets", "toy_ds").check(verbose=False)
    container = result.container
    meta = container.task_metadata
    assert meta.multi_target is not None
    assert meta.multi_target.columns == ["y", "x1"]
    assert meta.multi_target.objective_metric.name == "energy_score"
    assert feature_columns(container) == ["colour"]  # x1 is a target, so not a feature of the y task either
    task = container.task()
    assert task.targets == ("y", "x1")
    assert task.target_types == ("binary_classification", "regression")
    fold = next(task.folds())
    truth = task.Y(fold.test)
    assert list(truth.columns) == ["y", "x1"]
    rng = np.random.default_rng(0)
    m = 16
    draws = {
        "y": rng.choice(["no", "yes"], size=(len(fold.test), m)),
        "x1": rng.normal(size=(len(fold.test), m)),
    }
    value = task.score_multi_target(truth, draws)
    assert np.isfinite(value)
    assert task.multi_target_error(value) == pytest.approx(value)
    json.dumps(task.to_dict())
    assert task.to_dict()["multi_target"]["targets"][1]["column"] == "x1"
    saved = container.save(tmp_path / "saved")
    assert saved is not None


def test_a_point_metric_on_a_categorical_target_is_refused(tmp_path: Path) -> None:
    body = MULTI.replace("{metric}", 'fallback(prediction="value", reason="generated")')
    write_definition(tmp_path / "datasets", body=body.format(name="toy_ds", comment="x"))
    with pytest.raises(Exception, match="numeric"):
        get_dataset(tmp_path / "datasets", "toy_ds")


def test_a_single_target_definition_keeps_its_checksum(tmp_path: Path, warehouse: Path) -> None:
    del warehouse
    write_definition(tmp_path / "datasets")
    container = get_dataset(tmp_path / "datasets", "toy_ds").check(verbose=False).container
    assert container.task_metadata.multi_target is None
    assert container.task().targets == ("y",)
    assert "multi_target" not in container.task().to_dict()


def test_the_probes_see_the_other_targets_as_targets_not_features(tmp_path: Path, warehouse: Path) -> None:
    from data_foundry.probes import inputs

    del warehouse
    body = MULTI.replace("{metric}", 'fallback(prediction="samples", reason="generated")')
    write_definition(tmp_path / "datasets", body=body.format(name="toy_ds", comment="x"))
    data = inputs.load("toy_ds", tmp_path / "datasets", built=False)
    assert data.other_targets == ("x1",)
    assert "x1" not in data.features
    assert [t.column for t in data.multi_target.targets] == ["y", "x1"]
