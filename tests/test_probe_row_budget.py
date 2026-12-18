"""The probes on a dataset with a row budget (a ``_1m`` version): the benchmark's draw of each train side and the
stored test side (``inputs.within_row_budget``), the exact-copy check against the whole train side, and a dataset
without a budget probed as before.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import get_dataset
from data_foundry.probes import (
    inputs,
    leak,
    task as task_probe,
)
from data_foundry.sampling import subsample_train
from data_foundry.schema import PredictiveMLSplitsMetadata, RowBudget, TrainSampling
from tests.helpers import TEMPORAL_BUDGET, make_iid_frame, make_v2_container, temporal_version_body, write_version

TRAIN, TEST = np.arange(150), np.arange(150, 200)
"""One split of the toy frame: 150 train rows, 50 test rows."""


def _container(*, budget: bool, copy_from: int | None = None):
    """The toy IID frame of 200 rows in one split, with a row budget of 40 train rows when ``budget``. ``copy_from``
    puts an exact copy of that train row's features into the last test row.
    """
    df = make_iid_frame(200)
    if copy_from is not None:
        df.loc[199, ["feat_num", "feat_cat"]] = df.loc[copy_from, ["feat_num", "feat_cat"]].to_numpy()
    container = make_v2_container(df, splits={0: {0: (TRAIN.tolist(), TEST.tolist())}})
    if budget:
        container.experiment_metadata = PredictiveMLSplitsMetadata(
            splits_comment="toy",
            splits=container.experiment_metadata.splits,
            row_budget=RowBudget(train=40, test=60),
            train_sampling=TrainSampling(default="random", unit="rows", stratify_on="target"),
        )
    return container


def test_a_budgeted_container_is_probed_on_the_benchmarks_draw_and_the_stored_test_side() -> None:
    container = _container(budget=True)
    data = inputs.from_container(container, "built")
    sample = data.row_sample
    (train, test) = data.splits[0][0]
    drawn = subsample_train(container, 0, 0)

    assert sample is not None
    assert sample.applied
    assert len(drawn) == 40
    assert sample.rows[train].tolist() == drawn  # the rows `subsample_train` gives a benchmark
    assert sample.rows[test].tolist() == TEST.tolist()  # the test side as stored
    assert len(data.df) == 90  # the frame cut to the draw and the test side, in frame order
    assert data.df["feat_num"].tolist() == container.dataset["feat_num"].iloc[sample.rows].tolist()
    assert sample.frame_rows == 200
    assert len(sample.frame) == 200  # the full frame's target for the checks of the whole container
    fields = inputs.row_sample_fields(data)
    assert (fields["train_sampling"], fields["rows_probed"]) == ("row_budget", 90)
    assert "train sides are the benchmark's draw" in fields["row_sample"]["line"]


def test_the_exact_copy_check_sees_a_copy_outside_the_draw() -> None:
    probe = _container(budget=True)
    outside = int(np.setdiff1d(TRAIN, subsample_train(probe, 0, 0))[0])  # a train row the draw leaves out
    container = _container(budget=True, copy_from=outside)
    data = inputs.from_container(container, "built", copy_keys=True)
    assert outside not in data.row_sample.rows

    within = leak.copy_counts(leak.profile_codes(data.df[data.features]), data.df[data.target], data.flat_splits())
    assert within["matched"] == 0  # the draw alone holds no copy of a test row
    full = data.row_sample.full_copies(data.target)
    whole = leak.copy_counts(*full["inputs"])
    assert whole["matched"] == 1 / 50  # against the whole train side the copy is found
    assert leak.copy_counts(*full["all"])["matched"] == 1 / 50

    result = leak.run(
        data.df,
        data.target,
        data.problem_type,
        data.flat_splits(),
        feature_cols=data.features,
        n_jobs=1,
        full_copies=full,
    )
    assert result["exact_copies"]["matched"] == 1 / 50
    assert result["exact_copies_train_sides"] == "full_train_side"


def test_a_check_of_the_frame_reads_every_row_and_says_so() -> None:
    container = _container(budget=True)
    data = inputs.from_container(container, "built", row_budget=False)
    assert len(data.df) == 200
    assert [list(side) for side in data.splits[0][0]] == [TRAIN.tolist(), TEST.tolist()]
    fields = inputs.row_sample_fields(data)
    assert (fields["train_sampling"], fields["rows_probed"]) == ("full_train_side", 200)
    assert "not applied" in fields["row_sample"]["line"]


def test_a_dataset_without_a_budget_is_probed_as_before() -> None:
    container = _container(budget=False)
    data = inputs.from_container(container, "built", copy_keys=True)
    assert data.row_sample is None
    assert inputs.row_sample_fields(data) == {}
    pd.testing.assert_frame_equal(data.df, container.dataset)
    assert data.splits is container.experiment_metadata.splits


def test_the_task_probe_caps_a_budgets_draw_at_random() -> None:
    """A temporal train side that is already the budget's draw (the newest year) is capped at random rows, not the
    newest: one rule, the benchmark's sampler, then the probe's cap.
    """
    n = 300
    rng = np.random.default_rng(0)
    df = pd.DataFrame(
        {
            "x": rng.normal(size=n),
            "t": pd.Timestamp("2024-01-01") + pd.to_timedelta(np.arange(n), unit="D"),
            "y": rng.integers(0, 2, size=n),
        }
    )
    splits = [(np.arange(250), np.arange(250, 300))]
    newest = task_probe.run(df, "y", "binary_classification", splits, time_on="t", max_rows=100, n_jobs=1)
    drawn = task_probe.run(
        df, "y", "binary_classification", splits, time_on="t", max_rows=100, n_jobs=1, random_train_cap=True
    )
    assert newest["rows"] == drawn["rows"] == n
    assert newest["scores"]["lightgbm"] != drawn["scores"]["lightgbm"]  # other training rows


def test_a_budgeted_definition_is_probed_on_the_draw_of_its_container(tmp_path: Path, warehouse: Path) -> None:
    del warehouse  # the 600 toy rows over 30 days; windows train on 300 to 500 earlier rows, a budget of 190
    write_version(tmp_path / "datasets", "toy_ds_0p19k", temporal_version_body(), TEMPORAL_BUDGET)
    ds = get_dataset(tmp_path / "datasets", "toy_ds_0p19k")
    container = ds.to_container()
    data = inputs.from_definition(ds)
    sample = data.row_sample

    assert sample is not None
    assert sample.applied
    for repeat, folds in container.experiment_metadata.splits.items():
        for fold, (_train, test) in folds.items():
            train_drawn, test_drawn = data.splits[repeat][fold]
            assert sample.rows[train_drawn].tolist() == subsample_train(container, repeat, fold)
            assert len(train_drawn) == 190
            assert sample.rows[test_drawn].tolist() == list(test)
    assert len(sample.frame) == len(container.dataset)  # probe 13 reads the full frame's time and target
    assert "t" in sample.frame.columns
