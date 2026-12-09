"""The contract of the task layer: what a :class:`~data_foundry.task.Task` hands to whom.

``X`` holds features only, weights and role columns arrive, an unknown metric raises, and selective loading equals
full loading. Every task here is a toy container built in the test; nothing is read from the network.
"""

from __future__ import annotations

import dataclasses
import json
import pickle
import warnings

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import pytest

import data_foundry.task._layout as layout
from data_foundry.curation_container import feature_columns
from data_foundry.examples import load_toy_container
from data_foundry.metrics import METRICS, best_is_truth, metric_optimum
from data_foundry.sampling import train_positions
from data_foundry.schema import RowBudget, SpecialFeature, SpectrumDetails
from data_foundry.task import (
    ColumnRoles,
    Predictions,
    Scorer,
    Scoring,
    SplitReference,
    Task,
    TaskRef,
    TaskSource,
    TaskSpec,
    TrainFrame,
    build_spec,
    labels_hash,
    open_split,
    shift_time,
)
from data_foundry.task._reference import reference_columns
from tests.helpers import (
    TASK_TOYS,
    budget_task_container,
    grouped_task_container,
    iid_task_container,
    label_time_task_container,
    make_container,
    make_iid_frame,
    source_spec,
    special_task_container,
    toy_prediction,
    unit_task_container,
)


@pytest.fixture(autouse=True)
def _cache(tmp_path, monkeypatch):
    """Tasks written without a path go to a cache folder of the test."""
    monkeypatch.setenv("DATA_FOUNDRY_CACHE", str(tmp_path / "cache"))


def _splits(container) -> list[tuple[int, int]]:
    return [(r, f) for r, folds in container.experiment_metadata.splits.items() for f in folds]


# --- X holds features only ----------------------------------------------------------------------------------------


@pytest.mark.parametrize("toy", sorted(TASK_TOYS))
def test_x_holds_the_features_and_nothing_else(toy):
    container = TASK_TOYS[toy]()
    task = Task.from_container(container)
    features = feature_columns(container)
    roles = task.info.column_roles
    never = {task.info.target, *roles.group, roles.unit, roles.sample_weight, roles.validation_weight} - {None}
    never |= {c.column for c in container.task_metadata.scoring_columns}
    if roles.time_of == "label":
        never.add(roles.time)
    assert task.info.features == features
    for repeat, fold in _splits(container):
        split = task.split(repeat, fold)
        train, test = split.train(), split.test()
        assert list(train.X.columns) == list(test.X.columns) == features
        assert not never & set(train.X.columns)
        assert list(train.X.index) == list(train.y.index)
        assert list(test.X.index) == list(split.positions("test"))


def test_the_test_side_shows_no_label_no_weight_and_no_label_time():
    container = label_time_task_container()
    test = Task.from_container(container).split(0, 0).test()
    assert test.time is None  # the day a label became known is not known when its row is predicted
    assert list(test.frame(role_columns=True).columns) == ["age"]
    grouped = Task.from_container(grouped_task_container()).split(0, 0).test()
    assert list(grouped.frame(role_columns=True).columns) == ["feat_num", "feat_cat", "molecule"]
    assert grouped.units.equals(grouped.groups)
    assert not hasattr(grouped, "y")


# --- weights and role columns arrive -------------------------------------------------------------------------------


def test_weights_and_role_columns_arrive_with_their_values():
    container = label_time_task_container()
    frame = container.dataset
    task = Task.from_container(container)
    roles = task.info.column_roles
    assert roles == ColumnRoles(
        time="known_on",
        time_of="label",
        gap=2.0,
        gap_unit="days",
        sample_weight="exposure",
        validation_weight="exposure",
    )
    assert (task.info.outer.kind, task.info.outer.n_repeats, task.info.outer.n_folds) == ("temporal", 2, 1)
    assert (task.info.outer.horizon, task.info.outer.horizon_unit) == (3.0, "days")
    split = task.split(1, 0)
    train = split.train()
    rows = split.positions("train")
    assert np.array_equal(train.sample_weight.to_numpy(), frame["exposure"].iloc[rows].to_numpy())
    assert train.validation_weight.equals(train.sample_weight)
    assert train.time.equals(frame["known_on"].iloc[rows])
    assert train.time.dtype == frame["known_on"].dtype
    assert train.groups is train.units is train.entities is None
    assert list(train.frame(label=True, role_columns=True).columns) == ["age", "target", "known_on", "exposure"]
    assert train.y.name == "target"


def test_units_and_groups_arrive_as_one_key_per_row():
    units = Task.from_container(unit_task_container())
    train = units.split(0, 0).train()
    assert units.info.column_roles.unit == "plot"
    assert train.sample_weight is None  # a unit weight never trains
    assert np.allclose(train.validation_weight, 1 / train.units.map(train.units.value_counts()))
    grouped = Task.from_container(grouped_task_container())
    info = grouped.info
    assert (info.column_roles.group, info.column_roles.group_labels) == (("molecule",), "per_group")
    assert (info.grouping_context, info.column_roles.unit) == ("all_rows", "molecule")
    assert (grouped.spec.scoring.prediction_unit, grouped.spec.scoring.aggregation) == ("group", "any")
    train = grouped.split(0, 1).train()
    assert train.groups.name == "molecule"
    assert list(train.groups.index) == list(train.y.index)
    assert set(train.groups) == set(range(15)) - set(range(1, 15, 3))


def test_several_group_columns_give_one_key_and_an_entity_is_a_role():
    df = make_iid_frame(40).assign(site=np.repeat(["a", "b"], 20), ward=np.tile(np.repeat([1, 2], 5), 4))
    df["borrower"] = np.arange(40) % 7
    rows = np.arange(40)
    task = Task.from_frame(
        df,
        target="target",
        metric="roc_auc",
        splits=[(rows[:30], rows[30:])],
        name="wards",
        group=("site", "ward"),
        entity="borrower",
    )
    assert task.info.column_roles.group == ("site", "ward")
    assert task.info.column_roles.entity == "borrower"
    assert task.info.features == ["feat_num", "feat_cat"]
    train, test = task.split(0, 0).train(), task.split(0, 0).test()
    assert train.groups.iloc[0] == "a\x1f1"
    assert set(test.groups) == {"b\x1f1", "b\x1f2"}  # the key of a row is the same in every row set
    assert train.entities.equals(df["borrower"].iloc[:30])
    assert train.groups.index.equals(train.y.index)


def test_the_special_features_and_column_kinds_are_stored():
    task = Task.from_container(special_task_container())
    info = task.info
    peaks = [f"m{i}" for i in range(5)]
    assert info.problem_type == "multiclass"
    assert info.classes == ("high", "low", "mid")  # sorted, whatever the order the target declares
    assert info.columns("smiles") == ["smiles"]
    assert info.columns("spectrum") == peaks
    assert info.columns("text") == ["note"]
    assert info.columns("datetime") == ["measured"]
    assert info.columns("numeric") == ["dose"]
    spectrum = info.special[1]
    assert (spectrum.kind, spectrum.technique, spectrum.state, spectrum.axis_unit) == (
        "spectrum",
        "mass_spectrometry",
        "raw",
        "m/z",
    )
    assert spectrum.axis == (1.0, 2.0, 3.0, 4.0, 5.0)
    assert list(task.split(0, 0).train().X.columns) == ["smiles", *peaks, "note", "measured", "dose"]


# --- an unknown metric raises ----------------------------------------------------------------------------------------


def test_an_unknown_metric_raises_when_the_task_is_built_and_when_its_spec_is_read():
    df = make_iid_frame(30)
    rows = np.arange(30)
    with pytest.raises(ValueError, match="unknown metric 'roc_auk'"):
        Task.from_frame(df, target="target", metric="roc_auk", splits=[(rows[:20], rows[20:])])
    with pytest.raises(ValueError, match="scores"):
        Task.from_frame(df, target="target", metric="rmse", splits=[(rows[:20], rows[20:])])
    stored = Task.from_container(iid_task_container()).spec.to_dict()
    stored["info"]["metric"]["name"] = "made_up"
    with pytest.raises(ValueError, match="unknown metric 'made_up'"):
        TaskSpec.from_dict(stored)
    container = iid_task_container()
    container.task_metadata.objective_metric = source_spec("made_up")
    with pytest.raises(ValueError, match="unknown metric 'made_up'"):
        Task.from_container(container)


# --- selective loading equals full loading ---------------------------------------------------------------------------


def test_selective_loading_equals_full_loading(monkeypatch):
    monkeypatch.setattr(layout, "ROW_GROUP_ROWS", 7)  # every toy frame spans several row groups
    for toy, make in TASK_TOYS.items():
        container = make()
        task = Task.from_container(container)
        assert pq.ParquetFile(task.storage.data).num_row_groups > 1, toy
        full = task.frame()
        pd.testing.assert_frame_equal(full, container.dataset)
        rows = np.random.default_rng(0).permutation(len(full))[: len(full) // 3]
        pd.testing.assert_frame_equal(task.frame(rows), full.iloc[rows])
        for repeat, fold in _splits(container):
            split = task.split(repeat, fold)
            train, test = split.train(), split.test()
            pd.testing.assert_frame_equal(train.X, full[task.info.features].iloc[train.X.index])
            pd.testing.assert_series_equal(train.y, full[task.info.target].iloc[train.y.index])
            pd.testing.assert_frame_equal(test.X, full[task.info.features].iloc[split.positions("test")])


def test_a_read_of_some_rows_touches_only_their_row_groups_and_columns(monkeypatch):
    monkeypatch.setattr(layout, "ROW_GROUP_ROWS", 10)
    task = Task.from_container(budget_task_container())
    read = []
    original = pq.ParquetFile.read_row_groups

    def recording(self, row_groups, columns=None, **kwargs):
        read.append((list(row_groups), columns))
        return original(self, row_groups, columns=columns, **kwargs)

    monkeypatch.setattr(pq.ParquetFile, "read_row_groups", recording)
    index = task.split(0, 0).train_index()
    assert read == [(list(range(9)), ["target"])]  # the train side is rows 0..89; a sampler reads no feature
    read.clear()
    task.frame(np.array([95, 3, 96]))
    assert read[0][0] == [0, 9]
    assert len(index) == 90


def test_the_spec_and_the_split_sizes_load_without_a_parquet_read(monkeypatch):
    container = grouped_task_container()
    ref = Task.from_container(container).ref

    def no_read(*_args, **_kwargs):
        raise AssertionError("a Parquet file was read")

    monkeypatch.setattr(pq, "ParquetFile", no_read)
    monkeypatch.setattr(pd, "read_parquet", no_read)
    opened = Task.open(ref)
    splits = opened.spec.splits
    assert list(splits.columns) == [
        "repeat",
        "fold",
        "n_train",
        "n_test",
        "n_train_side",
        "n_groups",
        "class_counts",
        "class_groups",
    ]
    assert list(splits["n_train"]) == [40, 40, 40]
    assert list(splits["n_test"]) == [20, 20, 20]
    assert list(splits["n_groups"]) == [10, 10, 10]
    train = container.dataset.iloc[container.experiment_metadata.splits[0][0][0]]
    counts = tuple(int((train["target"] == c).sum()) for c in opened.info.classes)
    groups = tuple(int(train.loc[train["target"] == c, "molecule"].nunique()) for c in opened.info.classes)
    assert tuple(splits["class_counts"].iloc[0]) == counts
    assert tuple(splits["class_groups"].iloc[0]) == groups
    assert opened.about["dataset"]["unique_name"] == "toy_grouped"
    with pytest.raises(AssertionError, match="Parquet"):
        opened.split(0, 0).positions("train")


# --- the task spec ----------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("toy", sorted(TASK_TOYS))
def test_the_spec_round_trips_through_task_json_and_checks_against_the_data(toy):
    task = Task.from_container(TASK_TOYS[toy]())
    spec = task.spec
    assert TaskSpec.from_dict(json.loads(json.dumps(spec.to_dict()))) == spec
    assert build_spec(TaskSource.of(TASK_TOYS[toy]()))[0] == spec  # the built spec is the stored one
    assert json.loads(task.storage.task.read_text()) == spec.to_dict()
    assert (spec.fit_key, spec.task_fp) == (spec.fingerprints.fit_key, spec.fingerprints.task_fp)
    task.check()
    assert pickle.loads(pickle.dumps(task)).spec == spec  # noqa: S301 - our own object


def test_the_spec_is_immutable_and_names_no_dataset_in_its_info():
    spec = Task.from_container(iid_task_container()).spec
    with pytest.raises(dataclasses.FrozenInstanceError):
        spec.seed = 1
    with pytest.raises(dataclasses.FrozenInstanceError):
        spec.info.column_roles.time = "t"
    facts = spec.splits
    facts.loc[0, "n_train"] = 0  # a frame of its own: the spec keeps its facts
    assert spec.splits.loc[0, "n_train"] == 40
    assert "toy_iid" not in json.dumps(spec.info.to_dict())
    assert not {"name", "uuid"} & {f.name for f in dataclasses.fields(spec.info)}
    assert (spec.info.problem_type, spec.info.outer.kind, spec.info.outer.stratified) == ("binary", "iid", True)
    assert spec.info.outer.test_fraction == pytest.approx(1 / 3, abs=1e-6)


def test_check_names_what_differs_from_the_data():
    container = iid_task_container()
    task = Task.from_container(container)
    frame, rows = task.frame(), task.storage.row_table()
    task.spec.check(frame, rows)
    changed = frame.assign(feat_num=frame["feat_num"] + 1.0)
    with pytest.raises(ValueError, match=r"data_fp is \w+, the spec states"):
        task.spec.check(changed)
    with pytest.raises(ValueError, match="no column"):
        task.spec.check(frame.drop(columns="feat_cat"))
    moved = rows.assign(split_r0_f0=rows["split_r0_f1"])
    with pytest.raises(ValueError, match="splits_fp"):
        task.spec.check(frame, moved)
    with pytest.raises(ValueError, match="59 rows, the spec states 60"):
        task.spec.check(frame.iloc[:59])


def test_the_four_fingerprints_change_with_what_they_cover_and_with_nothing_else():
    def prints(container=None, **options):
        return build_spec(TaskSource.of(container or label_time_task_container()), **options)[0].fingerprints

    base = prints()
    prose = label_time_task_container()
    prose.dataset_metadata = dataclasses.replace(prose.dataset_metadata, curation_comments="Read the other CSV.")
    prose.task_metadata.objective_metric.reason = "Another sentence about the metric."
    prose.experiment_metadata.splits_comment = "Another sentence about the splits."
    assert prints(prose) == base  # descriptive metadata is in no fingerprint

    features = label_time_task_container()
    features.dataset.loc[0, "age"] += 1
    assert _changed(base, prints(features)) == {"data"}

    weights = label_time_task_container()
    weights.dataset.loc[0, "exposure"] += 0.1  # a training weight and the metric's weight
    assert _changed(base, prints(weights)) == {"fit", "score"}

    params = label_time_task_container()
    params.task_metadata.objective_metric.params = {"min_prediction": 0.01}  # the toy floors at 0.001
    scored = prints(params)
    assert _changed(base, scored) == {"score"}
    assert (scored.fit_key, scored.task_fp != base.task_fp) == (base.fit_key, True)

    splits = label_time_task_container()
    splits.experiment_metadata.splits[0][0][1].pop()
    assert _changed(base, prints(splits)) == {"splits", "fit"}  # the test share is part of what a fit sees

    assert _changed(base, prints(seed=7)) == {"fit"}
    assert _changed(base, prints(revision=4)) == set()


def _changed(a, b) -> set[str]:
    return {f.name for f in dataclasses.fields(a) if getattr(a, f.name) != getattr(b, f.name)}


def test_descriptive_metadata_goes_to_about_json_and_not_to_task_json():
    task = Task.from_container(iid_task_container())
    about = task.about
    assert about["dataset"]["unique_name"] == "toy_iid"
    assert about["metric"]["reason"] == "test data"
    stored = json.loads(task.storage.task.read_text())
    assert "reason" not in stored["info"]["metric"]
    assert "curation_comments" not in json.dumps(stored)
    container = json.loads(task.storage.container.read_text())
    assert container["fingerprints"]["fit_key"] == task.fit_key
    assert set(container["sha256"]) == {"data.parquet", "rows.parquet", "task.json"}


# --- splits and rows --------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("toy", sorted(TASK_TOYS))
def test_a_split_is_read_by_its_address(toy):
    container = TASK_TOYS[toy]()
    task = Task.from_container(container)
    for repeat, fold in _splits(container):
        train, test = container.experiment_metadata.splits[repeat][fold]
        split = task.split(repeat, fold)
        assert list(split.positions("train")) == list(train)
        assert list(split.positions("test")) == list(test)
        assert not split.positions("train").flags.writeable
    with pytest.raises(KeyError, match="no outer split"):
        task.split(7, 0)
    with pytest.raises(ValueError, match="train or test"):
        task.split(0, 0).positions("validation")


def test_the_default_rows_are_the_stored_sample_within_the_row_budget():
    container = budget_task_container()
    task = Task.from_container(container)
    assert task.info.row_budget == RowBudget(train=40, test=60)
    assert "budget_r0_f0" in task.storage.row_table().columns
    split = task.split(0, 0)
    index = split.train_index()
    train_side = split.positions("train")
    assert (len(index), len(index.default_rows)) == (90, 40)
    assert list(train_side[index.default_rows]) == list(train_positions(container, 0, 0))
    assert list(split.train().X.index) == list(train_positions(container, 0, 0))
    assert list(split.train(index.default_rows).X.index) == list(split.train().X.index)
    assert (task.spec.splits.n_train[0], task.spec.splits.n_train_side[0]) == (40, 90)
    own = np.array([5, 1, 89])
    assert list(split.train(own).X.index) == [1, 5, 89]  # ascending row position
    with pytest.raises(ValueError, match="over the task's train budget"):
        split.train(np.arange(41))
    with pytest.raises(ValueError, match="unique positions"):
        split.train(np.array([1, 1]))
    with pytest.raises(ValueError, match="unique positions"):
        split.train(np.array([90]))
    no_budget = Task.from_container(iid_task_container()).split(0, 0).train_index()
    assert list(no_budget.default_rows) == list(range(40))


def test_the_train_index_shows_a_sampler_labels_and_units_without_features():
    index = Task.from_container(grouped_task_container()).split(0, 0).train_index()
    assert index.sampling_unit.equals(index.groups)  # whole groups
    assert index.units.equals(index.groups)
    assert index.time is index.sample_weight is None
    assert list(index.features(["feat_num"]).index) == list(index.y.index)
    with pytest.raises(ValueError, match="no features"):
        index.features(["molecule"])
    assert pickle.loads(pickle.dumps(index)).y.equals(index.y)  # noqa: S301 - our own object
    weighted = Task.from_container(label_time_task_container()).split(0, 0).train_index()
    assert weighted.sample_weight.name == "exposure"
    assert weighted.time.name == "known_on"
    assert weighted.sampling_unit is None


def test_a_study_predicts_and_scores_a_sample_of_the_test_side():
    """Positions into the test side, drawn without a label or a feature, give the rows to predict and their score."""
    for make in (grouped_task_container, iid_task_container):
        container = make()
        split = Task.from_container(container).split(0, 0)
        index, side, reference = split.test_index(), split.positions("test"), split.reference()
        assert list(index.rows) == list(side)
        assert len(index) == len(side)
        assert not hasattr(index, "y")
        assert not hasattr(index, "features")
        if make is grouped_task_container:
            assert index.sampling_unit.equals(index.groups)
            assert list(index.groups.index) == list(side)
        else:
            assert index.groups is index.units is index.sampling_unit is None
        assert reference.test_index().rows.equals(index.rows)
        rows = np.arange(len(side) - 1, -1, -2)  # every second row, given from the last one
        at = np.sort(rows)
        test = split.test(rows)
        assert list(test.X.index) == list(side[at])  # ascending row position
        pd.testing.assert_frame_equal(test.X, split.test().X.loc[side[at]])
        values, kind = toy_prediction(container, len(side))
        part = Predictions(values[at], kind, side[at])
        scores = split.score(part, rows=rows)
        assert scores == reference.score(part, rows=rows)
        assert scores.test_labels_hash == labels_hash(reference.labels("test").loc[side[at]])
        assert scores.test_labels_hash != split.score(Predictions(values, kind, side)).test_labels_hash
        assert split.test_scorer(rows).index.equals(pd.Index(side[at]))
        with pytest.raises(ValueError):  # a prediction for every test row is not one for the sample
            split.score(Predictions(values, kind, side), rows=rows)
        with pytest.raises(ValueError):
            split.score(part)
        for refused in (np.array([0, 0]), np.array([len(side)]), np.array([-1])):
            with pytest.raises(ValueError, match="unique positions into the .* rows of the test side"):
                split.test(refused)
            with pytest.raises(ValueError, match="of the test side"):
                reference.test_scorer(refused)
        with pytest.raises(ValueError, match="1-d array of integer positions into the test side"):
            split.test(np.array([0.5]))


def test_without_and_take_keep_every_part_and_the_scorer_on_the_same_rows():
    train = Task.from_container(label_time_task_container()).split(0, 0).train()
    assert train.without(None) is train
    kept = train.without(np.array([0, 2, 47]))
    assert len(kept) == len(train) - 3
    assert list(kept.X.index) == [i for i in train.X.index if i not in (0, 2, 47)]
    for part in (kept.y, kept.sample_weight, kept.validation_weight, kept.time, kept.roles):
        assert part.index.equals(kept.X.index)
    assert kept.scorer.index.equals(kept.X.index)
    assert list(train.take(np.array([3, 1])).y.index) == [3, 1]


# --- scoring ----------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("toy", sorted(TASK_TOYS))
def test_split_score_is_the_error_of_the_container_metric_on_the_test_rows(toy):
    container = TASK_TOYS[toy]()
    task, view = Task.from_container(container), container.task()
    for repeat, fold in _splits(container):
        split = task.split(repeat, fold)
        rows = split.positions("test")
        values, kind = toy_prediction(container, len(rows))
        scores = split.score(Predictions(values, kind, rows))
        expected = view.error(view.score(view.y(rows), values, rows))
        assert scores.test_error == pytest.approx(expected)
        assert scores.test_error_raw == scores.test_error
        assert (scores.metric, scores.score_fp) == (task.info.metric.name, task.spec.fingerprints.score)
        assert scores.val_error is None
        assert scores.test_labels_hash == labels_hash(view.y(rows))
        assert scores.test_labels_hash != labels_hash(view.y(split.positions("train")))
    units = {"toy_units": 10, "toy_grouped": 5}
    assert scores.n_test_units == units.get(toy, len(rows))


def test_a_raw_and_a_final_prediction_are_scored_on_the_same_rows_in_any_order():
    container = iid_task_container()
    split = Task.from_container(container).split(0, 2)
    rows = split.positions("test")
    raw, _ = toy_prediction(container, len(rows), seed=1)
    final, _ = toy_prediction(container, len(rows), seed=2)
    scores = split.score(Predictions(final, "proba", rows), raw=Predictions(raw, "proba", rows))
    assert scores.test_error != scores.test_error_raw
    order = np.random.default_rng(0).permutation(len(rows))
    shuffled = split.score(Predictions(final[order], "proba", rows[order]))
    assert shuffled.test_error == pytest.approx(scores.test_error)
    scorer = split.train().scorer  # bound to its rows: it converts their target once and scores every call alike
    train_rows = scorer.index.to_numpy()
    oof, _ = toy_prediction(container, len(train_rows), seed=3)
    first = scorer(Predictions(oof, "proba", train_rows))
    assert scorer(Predictions(oof, "proba", train_rows)) == first
    assert scorer(Predictions(oof[::-1], "proba", train_rows[::-1])) == pytest.approx(first)
    half, view = train_rows[::2], container.task()
    expected = view.error(view.score(view.y(half), oof[::2], half))
    assert scorer.on(half)(Predictions(oof[::2], "proba", half)) == pytest.approx(expected)
    assert scorer(Predictions(oof, "proba", train_rows)) == first  # the scorer of the subset is another object
    with pytest.raises(ValueError, match="do not name exactly these rows"):
        split.score(Predictions(final[:-1], "proba", rows[:-1]))
    with pytest.raises(ValueError, match="takes 'proba' predictions"):
        split.score(Predictions(final[:, 1], "value", rows))
    with pytest.raises(ValueError, match="one column per class"):
        split.score(Predictions(final[:, 1], "proba", rows))
    with pytest.raises(ValueError, match="predictions for"):
        Predictions(final, "proba", rows[:-1])


def test_a_scorer_says_when_it_reads_the_order_of_the_predictions_alone():
    container = iid_task_container()
    scorer = Task.from_container(container).split(0, 0).train().scorer
    assert scorer.rank_only  # ROC AUC, every row scored
    rows = scorer.index.to_numpy()
    values, _ = toy_prediction(container, len(rows))
    sharper = values**3 / (values**3).sum(axis=1, keepdims=True)  # increasing in the probability of the positive class
    assert scorer(Predictions(sharper, "proba", rows)) == pytest.approx(scorer(Predictions(values, "proba", rows)))
    per_group = dataclasses.replace(scorer, scoring=Scoring(prediction_unit="group", aggregation="mean"))
    assert not per_group.rank_only  # the mean over a group's rows does not keep the order of the groups
    for other in (special_task_container, unit_task_container):
        assert not Task.from_container(other()).split(0, 0).train().scorer.rank_only


def test_the_train_scorer_scores_any_subset_of_its_rows_and_travels_into_a_worker():
    container = unit_task_container()
    view = container.task()
    train = Task.from_container(container).split(0, 0).train()
    assert isinstance(train.scorer, Scorer)
    part = train.y.index[::2].to_numpy()
    values, kind = toy_prediction(container, len(part))
    scorer = pickle.loads(pickle.dumps(train.scorer)).on(part)  # noqa: S301 - our own object
    expected = view.error(view.score(view.y(part), values, part))
    assert scorer(Predictions(values, kind, part)) == pytest.approx(expected)
    assert scorer.n_units == train.units.loc[part].nunique()
    with pytest.raises(ValueError, match="unknown"):
        train.scorer.on(np.array([10_000]))
    with pytest.raises(ValueError, match="once each"):
        train.scorer.on(np.array([part[0], part[0]]))
    assert set(train.scorer.rows.columns) == {"target", "plot_weight", "plot"}  # labels and scoring columns only


def test_a_metric_without_an_optimum_is_held_against_the_score_of_the_truth():
    rng = np.random.default_rng(0)
    df = make_iid_frame(40).assign(target=rng.gamma(2.0, 8.0, 40) * (rng.random(40) < 0.5))
    rows = np.arange(40)
    spec = source_spec("net_revenue_at_cost", params={"cost": 0.68})
    assert metric_optimum(spec) is None
    assert best_is_truth(spec)
    task = Task.from_frame(df, target="target", metric=spec, splits=[(rows[:30], rows[30:])], name="gifts")
    assert task.spec.scoring.error_reference == "truth"
    assert task.spec.to_dict()["scoring"]["error_reference"] == "truth"
    split = task.split(0, 0)
    scorer = split.test_scorer()
    held_out = df["target"].iloc[30:]
    pred = Predictions(np.full(10, 5.0), "value", split.positions("test"))
    mailed_all = float(held_out.mean() - 0.68)
    mailed_the_givers = float((held_out - 0.68).clip(lower=0).mean())
    assert scorer.score(pred) == pytest.approx(mailed_all)
    assert scorer.reference() == pytest.approx(mailed_the_givers)
    assert split.score(pred).test_error == pytest.approx(mailed_the_givers - mailed_all)
    assert split.score(pred).test_error > 0, "some of the ten gave nothing, so mailing all of them is not the best"
    truth = Predictions(held_out.to_numpy(), "value", split.positions("test"))
    assert split.score(truth).test_error == 0.0
    half = split.positions("test")[:5]
    assert scorer.on(half).reference() == pytest.approx(float((held_out.iloc[:5] - 0.68).clip(lower=0).mean()))


def test_the_truth_reaches_the_best_score_of_the_two_metrics_without_an_optimum():
    """No prediction scores above the true target, on totals and per unit, with ties and with rows of no loss."""
    rng = np.random.default_rng(1)
    for _ in range(20):
        n = int(rng.integers(5, 40))
        loss = np.round(rng.gamma(1.0, 50.0, n), -1) * (rng.random(n) < 0.6)
        if loss.sum() == 0:
            loss[0] = 10.0
        base = rng.uniform(0.5, 3.0, n)
        guesses = [rng.permutation(loss), rng.random(n), loss + rng.normal(0, 20, n), np.ones(n), -loss]
        for params in ({}, {"per_unit": True}):
            lorenz = METRICS["ordered_lorenz_gini"].fn
            best = lorenz(loss, loss, weight=base, params=params)
            assert all(lorenz(loss, guess, weight=base, params=params) <= best + 1e-12 for guess in guesses)
        revenue = METRICS["net_revenue_at_cost"].fn
        best = revenue(loss, loss, params={"cost": 15.0})
        assert all(revenue(loss, guess, params={"cost": 15.0}) <= best + 1e-12 for guess in guesses)


def test_a_task_of_a_metric_with_an_optimum_states_no_error_reference():
    df = make_iid_frame(40)
    rows = np.arange(40)
    task = Task.from_frame(df, target="target", metric="roc_auc", splits=[(rows[:30], rows[30:])], name="plain")
    scoring = task.spec.scoring
    assert scoring.error_reference == "optimum"
    assert "error_reference" not in task.spec.to_dict()["scoring"]
    assert TaskSpec.from_dict(task.spec.to_dict()) == task.spec, "task.json reads back without the field"
    assert task.split(0, 0).test_scorer().reference() is None


# --- the reference of a split: labels and role columns as a file ------------------------------------------------------


@pytest.mark.parametrize("toy", sorted(TASK_TOYS))
def test_a_reference_scores_like_its_split_and_holds_no_other_column(toy, tmp_path):
    container = TASK_TOYS[toy]()
    task = Task.from_container(container)
    info = task.info
    named = set(reference_columns(task.spec))
    for repeat, fold in _splits(container):
        split = task.split(repeat, fold)
        reference = split.reference()
        assert set(reference.rows.columns) <= named
        assert not (set(info.features) - named) & set(reference.rows.columns)
        reference.write(tmp_path / "reference.parquet")
        read = SplitReference.read(tmp_path / "reference.parquet")
        pd.testing.assert_frame_equal(read.rows, reference.rows)
        assert read.spec == task.spec
        assert (read.repeat, read.fold) == (repeat, fold)
        rows = split.positions("test")
        values, kind = toy_prediction(container, len(rows))
        pred = Predictions(values, kind, rows)
        for held in (reference, read):
            assert held.score(pred) == split.score(pred)
            assert np.array_equal(held.positions("test"), rows)
            assert np.array_equal(held.positions("train"), split.positions("train"))
            assert labels_hash(held.labels("test")) == split.score(pred).test_labels_hash


def test_a_reference_gives_the_rows_of_a_stored_fit_with_their_weights_and_scorer():
    container = unit_task_container()
    split = Task.from_container(container).split(0, 0)
    train, reference = split.train(), split.reference()
    held = reference.train_rows(train.y.index.to_numpy()[::-1])
    assert held.X.shape == (len(train), 0)
    pd.testing.assert_series_equal(held.y, train.y)
    pd.testing.assert_series_equal(held.units, train.units)
    pd.testing.assert_series_equal(held.validation_weight, train.validation_weight)
    values, kind = toy_prediction(container, len(train))
    pred = Predictions(values, kind, train.y.index.to_numpy())
    assert held.scorer(pred) == train.scorer(pred)
    assert len(reference.train_rows()) == len(split.positions("train"))
    with pytest.raises(ValueError, match="train side"):
        reference.train_rows(split.positions("test")[:2])


def test_a_reference_refuses_rows_out_of_order_and_a_file_of_another_kind(tmp_path):
    reference = Task.from_container(iid_task_container()).split(0, 0).reference()
    with pytest.raises(ValueError, match="ascending position"):
        dataclasses.replace(reference, rows=reference.rows.iloc[::-1])
    with pytest.raises(ValueError, match="one side flag per row"):
        dataclasses.replace(reference, test=reference.test[:-1])
    pd.DataFrame({"a": [1]}).to_parquet(tmp_path / "other.parquet")
    with pytest.raises(ValueError, match="no split reference"):
        SplitReference.read(tmp_path / "other.parquet")


# --- a task from a frame, a container of format 1, a reference --------------------------------------------------------


def test_from_frame_gives_the_same_task_as_a_container_and_opens_by_its_reference(tmp_path):
    df = make_iid_frame(60).assign(customer=np.repeat(np.arange(20), 3))
    rows = np.arange(60)
    splits = [(rows[rows % 3 != f], rows[rows % 3 == f]) for f in range(3)]
    task = Task.from_frame(df, target="target", metric="roc_auc", splits=splits, group="customer", name="churn")
    assert task.name == "churn"
    assert task.ref == TaskRef(name="churn", path=str(tmp_path / "cache" / "tasks" / "churn" / task.spec.task_fp))
    assert (task.info.problem_type, task.info.classes, task.info.outer.kind) == ("binary", ("no", "yes"), "grouped")
    assert task.info.column_roles.group == ("customer",)
    assert task.info.features == ["feat_num", "feat_cat"]
    assert task.seed == Task.from_frame(df, target="target", metric="roc_auc", splits=splits, name="churn").seed
    again = Task.from_frame(df, target="target", metric="roc_auc", splits=splits, group="customer", name="churn")
    assert again.ref == task.ref  # the same data gives the same folder
    assert again.spec.uuid == task.spec.uuid
    opened, split = open_split(task.ref, 0, 1)
    assert opened.spec == task.spec
    assert list(split.positions("test")) == list(rows[rows % 3 == 1])
    assert pickle.loads(pickle.dumps(task.ref)) == task.ref  # noqa: S301 - our own object
    elsewhere = Task.from_frame(df, target="target", metric="roc_auc", splits=splits, path=tmp_path / "mine")
    assert elsewhere.ref.path == str(tmp_path / "mine")
    with pytest.raises(ValueError, match="holds another task"):
        Task.from_frame(df.iloc[::-1], target="target", metric="roc_auc", splits=splits, path=tmp_path / "mine")
    with pytest.raises(ValueError, match="holds the task"):
        Task.open(TaskRef(name="other", path=task.ref.path))
    with pytest.raises(ValueError, match="a release or a path"):
        TaskRef(name="churn")


def test_from_frame_refuses_what_it_cannot_store_or_score(tmp_path):
    df = make_iid_frame(60)
    rows = np.arange(60)
    splits = [(rows[:40], rows[40:])]
    with pytest.raises(ValueError, match=r"named by unique strings; rename \['0'\]"):
        Task.from_frame(df.rename(columns={"feat_num": 0}), target="target", metric="roc_auc", splits=splits)
    twice = pd.concat([df, df[["feat_num"]]], axis=1)
    with pytest.raises(ValueError, match=r"named by unique strings; rename \[\"'feat_num'\"\]"):
        Task.from_frame(twice, target="target", metric="roc_auc", splits=splits)
    unlabelled = df.assign(target=df["target"].where(rows != 7))
    with pytest.raises(ValueError, match="1 row\\(s\\) have no value of the target 'target'"):
        Task.from_frame(unlabelled, target="target", metric="roc_auc", splits=splits)
    for name in ("../escape", "a/b", "a\\b", "..", ""):
        with pytest.raises(ValueError, match="named by one path segment"):
            Task.from_frame(df, target="target", metric="roc_auc", splits=splits, name=name)
    assert not (tmp_path / "cache" / "escape").exists()
    assert not (tmp_path / "cache" / "tasks").exists()  # a refused task writes nothing
    spaced = Task.from_frame(df, target="target", metric="roc_auc", splits=splits, name="My task v1.2")
    assert spaced.name == "My task v1.2"


def test_probabilities_in_a_dataframe_are_refused_and_an_array_is_read_by_position():
    """A DataFrame in the order of the target's categories would be scored as if it were in the sorted order."""
    df = make_iid_frame(60)
    grade = pd.Categorical(np.tile(["low", "mid", "high"], 20), categories=["low", "mid", "high"], ordered=True)
    rows = np.arange(60)
    task = Task.from_frame(
        df.assign(target=grade), target="target", metric="log_loss", splits=[(rows[:40], rows[40:])], name="grades"
    )
    assert task.info.classes == ("high", "low", "mid")
    split = task.split(0, 0)
    test = split.positions("test")
    truth = pd.get_dummies(pd.Series(grade[test], index=test).astype(str)).astype(float) * 0.8 + 0.1 / 1.5
    by_category = truth[["low", "mid", "high"]]
    with pytest.raises(TypeError, match=r"Pass frame\[list\(info.classes\)\].to_numpy\(\)"):
        Predictions(by_category, "proba", test)
    ordered = split.score(Predictions(by_category[list(task.info.classes)].to_numpy(), "proba", test)).test_error
    misread = split.score(Predictions(by_category.to_numpy(), "proba", test)).test_error
    assert ordered < 0.3 < misread
    Predictions(pd.Series(np.zeros(len(test)), index=test), "value", test)  # a Series of values has no column order


def test_a_fingerprint_names_a_value_that_is_no_json_data():
    from data_foundry.task._spec import fingerprint

    assert fingerprint({"n": np.int64(3)}) == fingerprint({"n": 3})
    with pytest.raises(TypeError, match="a Timestamp is no JSON data"):
        fingerprint({"when": pd.Timestamp("2026-01-01")})


def test_from_frame_takes_the_column_roles_by_name():
    rng = np.random.default_rng(1)
    df = pd.DataFrame(
        {
            "week": np.repeat(np.arange(10), 4),
            "x": rng.normal(size=40),
            "years": rng.uniform(0.5, 1.5, size=40),
            "target": rng.gamma(2.0, 1.0, size=40),
        }
    )
    rows = np.arange(40)
    task = Task.from_frame(
        df,
        target="target",
        metric="rmse",
        splits={0: {0: (rows[:28], rows[32:])}},
        name="weekly",
        time="week",
        time_unit="weeks",
        gap=1,
        gap_unit="steps",
        sample_weight="years",
        validation_weight="years",
        horizon=2,
        horizon_unit="steps",
    )
    roles = task.info.column_roles
    assert (roles.time, roles.time_of, roles.time_unit) == ("week", "features", "weeks")
    assert (roles.gap, roles.gap_unit, roles.sample_weight, roles.validation_weight) == (1.0, "steps", "years", "years")
    assert task.info.problem_type == "regression"
    assert task.info.classes is None
    assert task.info.features == ["week", "x"]  # a time of the prediction point is a model input too
    assert task.split(0, 0).test().time.name == "week"
    assert task.info.metric.inputs == {"weight": "years"}
    training_only = Task.from_frame(
        df, target="target", metric="rmse", splits=[(rows[:28], rows[32:])], name="trained", sample_weight="years"
    )
    assert training_only.info.column_roles.validation_weight is None
    assert training_only.info.features == ["week", "x"]
    with pytest.raises(TypeError, match="no column roles"):
        Task.from_frame(df, target="target", metric="rmse", splits=[(rows[:28], rows[32:])], weights="years")
    with pytest.raises(ValueError, match="no column"):
        Task.from_frame(df, target="target", metric="rmse", splits=[(rows[:28], rows[32:])], group="customer")
    with pytest.raises(ValueError, match="row table cannot hold the splits"):
        Task.from_frame(df, target="target", metric="rmse", splits=[(rows[:28], rows[20:])])


def test_a_format_1_container_is_converted_and_the_shipped_toys_open():
    task = Task.from_container(make_container())
    assert task.info.metric.name == "roc_auc"
    assert task.info.outer.stratified
    assert task.info.column_roles == ColumnRoles()
    shipped = Task.from_container(load_toy_container(format_version=1))
    assert shipped.info.features == ["feat_num", "feat_int", "feat_cat"]
    v2 = Task.from_container(load_toy_container(format_version=2))
    roles = v2.info.column_roles
    assert (roles.group, roles.sample_weight, roles.validation_weight) == (("customer",), "exposure", "exposure")
    assert v2.info.features == ["driver_age", "vehicle_size", "region"]
    v2.check()


# --- the arithmetic of a gap ------------------------------------------------------------------------------------------


def test_shift_time_moves_along_the_column_in_steps_and_calendar_units():
    steps = pd.Series(np.repeat([1, 2, 4, 8, 16], 2))
    assert shift_time(steps, 8, -2, "steps") == 2
    assert shift_time(steps, 4, 2, "steps") == 16
    assert shift_time(steps, 2, -5, "steps") == 1  # stops at the oldest value
    assert shift_time(steps, 8, 3, "steps") == 16  # and at the newest
    assert shift_time(steps, 5, -1, "steps") == 4  # a value between two steps
    assert shift_time(steps, 5, 1, "steps") == 8
    assert shift_time(steps, 4, 0, "steps") == 4
    days = pd.Series(pd.date_range("2020-01-29", periods=10, freq="D"))
    assert shift_time(days, days[5], -3, "days") == pd.Timestamp("2020-01-31")
    assert shift_time(days, pd.Timestamp("2020-01-31"), 1, "months") == pd.Timestamp("2020-02-29")
    assert shift_time(days, pd.Timestamp("2020-02-29"), -1, "years") == pd.Timestamp("2019-02-28")
    assert shift_time(days, pd.Timestamp("2020-01-31"), 2, "weeks") == pd.Timestamp("2020-02-14")
    with warnings.catch_warnings():  # half a month is a span of days, built without numpy's generic time unit
        warnings.simplefilter("error")
        assert shift_time(days, pd.Timestamp("2020-01-01"), 1.5, "months") == pd.Timestamp("2020-02-15 15:45")
    assert shift_time(days, days[5], -1, "steps") == days[4]
    numeric = pd.Series(np.arange(20))
    assert shift_time(numeric, 10, -1, "weeks", time_unit="days") == pytest.approx(10 - 365 / 52)
    assert shift_time(numeric, 10, 2, "years", time_unit="quarters") == 18
    with pytest.raises(ValueError, match="calendar"):
        shift_time(numeric, 10, -1, "weeks")


def test_a_gap_on_both_sides_of_a_block_keeps_the_same_distance():
    times = pd.Series(np.repeat(np.arange(12), 3))
    start, end, gap = 5, 7, 2
    before = times < shift_time(times, start, -gap, "steps")
    after = times > shift_time(times, end, gap, "steps")
    assert set(times[before]) == {0, 1, 2}  # 3 and 4 are the gap before the block
    assert set(times[after]) == {10, 11}  # 8 and 9 are the gap after it


def test_a_train_frame_gives_the_train_and_test_data_of_a_split():
    df = make_iid_frame(60).assign(customer=np.repeat(np.arange(20), 3), w=np.linspace(1.0, 2.0, 60))
    rows = np.arange(60)
    splits = [(rows[rows % 3 != f], rows[rows % 3 == f]) for f in range(3)]
    roles = {"group": "customer", "sample_weight": "w"}
    task = Task.from_frame(df, target="target", metric="roc_auc", splits=splits, name="churn", **roles)
    split = task.split(0, 1)
    train, test = split.train(), split.test()
    frame = TrainFrame.of(
        df.iloc[split.positions("train")], target="target", metric="roc_auc", outer=task.info.outer, **roles
    )
    assert frame.info == task.info
    mine = frame.train()
    assert mine.X.index.equals(pd.RangeIndex(len(train)))  # a frame of its own: positions start at zero
    pd.testing.assert_frame_equal(mine.X, train.X.reset_index(drop=True))
    for name in ("y", "groups", "sample_weight"):
        pd.testing.assert_series_equal(getattr(mine, name), getattr(train, name).reset_index(drop=True))
    assert mine.validation_weight is None
    assert mine.time is None
    values = np.linspace(0.1, 0.9, len(train))
    proba = np.column_stack([1 - values, values])
    theirs = train.scorer(Predictions(proba, kind="proba", index=train.X.index))
    assert mine.scorer(Predictions(proba, kind="proba", index=mine.X.index)) == theirs
    new = frame.test(df.iloc[split.positions("test")].drop(columns=["target", "w"]))
    pd.testing.assert_frame_equal(new.X, test.X.reset_index(drop=True))
    pd.testing.assert_series_equal(new.groups, test.groups.reset_index(drop=True))
    assert list(new.roles.columns) == ["customer"]
    with pytest.raises(ValueError, match=r"no column\(s\) \['customer', 'feat_cat'\]"):
        frame.test(df[["feat_num"]])


def test_a_frame_declares_special_features_and_the_group_context():
    rng = np.random.default_rng(2)
    n, peaks = 24, [f"m{i}" for i in range(4)]
    df = pd.DataFrame(
        {
            "molecule": np.repeat(np.arange(8), 3),
            "step": np.tile(np.arange(3), 8),
            "smiles": pd.array(["CCO", "CCN", "CCC"] * 8, dtype="string"),
            **{c: rng.random(n) for c in peaks},
            "x": rng.normal(size=n),
            "target": rng.normal(size=n),
        }
    )
    smiles = SpecialFeature(
        name="smiles",
        kind="smiles",
        layout="column",
        columns=["smiles"],
        description="a molecule",
        encoding_required=True,
    )
    spectrum = SpecialFeature(
        name="ms",
        kind="spectrum",
        layout="group",
        columns=peaks,
        description="a spectrum",
        encoding_required=False,
        details=SpectrumDetails(axis=[1.0, 2.0, 3.0, 4.0], axis_unit="m/z", technique="mass_spectrometry", state="raw"),
    )
    roles = {"group": "molecule", "group_time": "step", "group_context": "past_rows"}
    rows = np.arange(n)
    task = Task.from_frame(
        df,
        target="target",
        metric="rmse",
        splits=[(rows[:18], rows[18:])],
        name="special_frame",
        special_features=[smiles, spectrum],
        **roles,
    )
    info = task.info
    assert info.grouping_context == "past_rows"
    assert info.columns("smiles") == ["smiles"]
    assert info.columns("spectrum") == peaks
    assert (info.special[1].technique, info.special[1].state, info.special[1].axis) == (
        "mass_spectrometry",
        "raw",
        (1.0, 2.0, 3.0, 4.0),
    )
    train = task.split(0, 0).train()
    assert {"smiles", *peaks, "x"} <= set(train.X.columns)
    assert "molecule" not in train.X.columns
    assert train.groups is not None

    frame = TrainFrame.of(df, target="target", metric="rmse", special_features=[smiles, spectrum], **roles)
    assert frame.info.grouping_context == "past_rows"
    assert frame.info.special == info.special
    assert frame.info.feature_kinds == info.feature_kinds
    plain_frame = TrainFrame.of(df, target="target", metric="rmse", group="molecule")
    assert plain_frame.info.grouping_context == "none"
    assert plain_frame.info.special == ()
    assert plain_frame.info.columns("text") == ["smiles"]  # without the declaration a SMILES is read as text

    with pytest.raises(ValueError, match="needs a group column"):
        TrainFrame.of(df, target="target", metric="rmse", group_context="all_rows")
    with pytest.raises(ValueError, match="past_rows"):
        TrainFrame.of(df, target="target", metric="rmse", group="molecule", group_context="past_rows")
    with pytest.raises(ValueError, match="no column"):
        TrainFrame.of(df.drop(columns="smiles"), target="target", metric="rmse", special_features=[smiles])
    grouped = dataclasses.replace(smiles, name="molecule", columns=["molecule"])
    with pytest.raises(ValueError, match="special feature is a feature"):
        TrainFrame.of(df, target="target", metric="rmse", group="molecule", special_features=[grouped])


def test_a_train_frame_has_no_outer_split_and_takes_classes_and_roles():
    df = make_iid_frame(40).assign(week=np.repeat(np.arange(10), 4))
    frame = TrainFrame.of(df, target="target", metric="log_loss", time="week", gap=1, gap_unit="steps")
    outer = frame.info.outer
    assert (outer.kind, outer.n_repeats, outer.n_folds, outer.test_fraction, outer.stratified) == (
        "temporal",
        0,
        0,
        0.0,
        True,
    )
    assert (frame.info.column_roles.gap, frame.info.column_roles.gap_unit) == (1.0, "steps")
    assert frame.info.classes == ("no", "yes")
    assert len(frame) == 40
    index = frame.train_index()
    assert list(index.default_rows) == list(range(40))
    assert index.time.name == "week"
    assert pickle.loads(pickle.dumps(index)).features(["feat_num"]).equals(df[["feat_num"]])  # noqa: S301 - ours
    assert list(frame.train(np.array([7, 2, 5])).X.index) == [2, 5, 7]
    with pytest.raises(ValueError, match="unique positions"):
        frame.train(np.array([1, 1]))
    wider = TrainFrame.of(
        df, target="target", metric="log_loss", problem_type="multiclass", classes=["maybe", "no", "yes"]
    )
    assert wider.info.classes == ("maybe", "no", "yes")
    assert wider.info.outer.kind == "iid"
    numbers = TrainFrame.of(df.assign(target=np.arange(40.0)), target="target", metric="rmse")
    assert (numbers.info.problem_type, numbers.info.classes, numbers.info.outer.stratified) == (
        "regression",
        None,
        False,
    )
    with pytest.raises(ValueError, match="not among the classes"):
        TrainFrame.of(df, target="target", metric="log_loss", classes=["no"])
    with pytest.raises(ValueError, match="a binary task has two classes"):
        TrainFrame.of(df, target="target", metric="log_loss", classes=["maybe", "no", "yes"])
    with pytest.raises(TypeError, match="no column roles"):
        TrainFrame.of(df, target="target", metric="log_loss", weights="week")
