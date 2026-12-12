"""The catalog of a release: the tables of its datasets, splits, builds and changes, from the task specs alone."""

from __future__ import annotations

import dataclasses

import pandas as pd
import pytest

from data_foundry.release import (
    CATALOG_FILES,
    RELEASE_STORE_ENV,
    FolderStore,
    Manifest,
    build_release,
    datasets_table,
    get_release,
    history_table,
    release_diff,
    splits_table,
    write_catalog,
)
from tests.helpers import TASK_TOYS

RELEASE = "Toy-v1@2026.12.1"
NEXT = "Toy-v1@2026.12.2"


@pytest.fixture(autouse=True)
def _cache(tmp_path, monkeypatch):
    """The Data Foundry cache is a folder of the test, and no store is named by the environment."""
    monkeypatch.setenv("DATA_FOUNDRY_CACHE", str(tmp_path / "cache"))
    monkeypatch.delenv(RELEASE_STORE_ENV, raising=False)


@pytest.fixture
def store(tmp_path) -> FolderStore:
    build_release(RELEASE, (make() for make in TASK_TOYS.values()), tmp_path / "store")
    return FolderStore(tmp_path / "store")


def test_the_datasets_table_states_each_task_as_a_run_sees_it(store, tmp_path):
    release = get_release(RELEASE, store=store.root)
    table = datasets_table(release).set_index("name")
    release.mirror(tmp_path / "mirror", datasets=["toy_iid"])
    of_mirror = datasets_table(get_release(RELEASE, store=tmp_path / "mirror"))
    pd.testing.assert_frame_equal(of_mirror, datasets_table(release))  # a mirror of one dataset describes all

    assert sorted(table.index) == sorted(TASK_TOYS)
    specs = {spec.name: spec for spec in release.tasks()}
    for name, row in table.iterrows():
        spec, entry = specs[name], release.manifest.entry(name)
        assert (row.uuid, row.revision, row.fit_key, row.task_fp) == (spec.uuid, 1, spec.fit_key, spec.task_fp)
        assert (row.problem_type, row.metric, row.n_rows) == (
            spec.info.problem_type,
            spec.info.metric.name,
            spec.n_rows,
        )
        assert row.n_splits == len(spec.split_facts)
        assert row.bytes == sum(file.size for file in entry.files)
    grouped, budget, special = table.loc["toy_grouped"], table.loc["toy_budget"], table.loc["toy_special"]
    assert (grouped.split_kind, grouped.has_groups, grouped.grouping_context) == ("grouped", True, "all_rows")
    assert (grouped.prediction_unit, grouped.n_classes, grouped.min_class_count) == ("group", 2, 16)
    assert (budget.row_budget_train, budget.row_budget_test, budget.n_train_max) == (40, 60, 40), "after the budget"
    assert (special.special, special.n_classes) == ("smiles, spectrum", 3)
    time = table.loc["toy_label_time"]
    assert (time.split_kind, time.has_time, time.time_of, time.has_sample_weight) == ("temporal", True, "label", True)
    assert pd.isna(time.n_classes)
    assert pd.isna(time.min_class_count)
    assert pd.isna(time.row_budget_train)
    assert table.loc["toy_iid", "feature_kinds"] == "categorical: 1, numeric: 1"
    iid = table.loc["toy_iid"]
    assert (iid.max_cardinality, iid.n_high_cardinality) == (3, 0), "one categorical feature with three values"
    assert {str(table[name].dtype) for name in ("max_cardinality", "n_high_cardinality")} == {"Int64"}


def test_a_task_states_the_distinct_values_of_its_categorical_features(store, monkeypatch):
    from data_foundry.release import _catalog
    from data_foundry.task import TaskSpec

    release = get_release(RELEASE, store=store.root)
    task = release.task("toy_iid")
    assert task.spec.category_counts == (("feat_cat", 3),)
    saved = task.spec.to_dict()
    assert saved["category_counts"] == [["feat_cat", 3]]
    assert TaskSpec.from_dict(saved) == task.spec

    before = {key: value for key, value in saved.items() if key != "category_counts"}
    earlier = TaskSpec.from_dict(before)  # a spec written before the field existed
    assert earlier.category_counts is None
    assert "category_counts" not in earlier.to_dict()
    assert (earlier.fit_key, earlier.task_fp) == (task.spec.fit_key, task.spec.task_fp), "it is in no fingerprint"
    row = _catalog._dataset_row(earlier, 0, {})
    assert row["max_cardinality"] is None
    assert row["n_high_cardinality"] is None

    # a release built before the field: its catalog counts the categories in the data when asked to
    monkeypatch.setattr(type(release), "tasks", lambda self: [earlier])
    assert datasets_table(release).max_cardinality.isna().all()
    counted = datasets_table(release, count_categories=True).iloc[0]
    assert (counted["name"], counted.max_cardinality, counted.n_high_cardinality) == ("toy_iid", 3, 0)

    monkeypatch.setattr(_catalog, "HIGH_CARDINALITY", 2)
    assert _catalog._dataset_row(task.spec, 0, {})["n_high_cardinality"] == 1
    wrong = dataclasses.replace(task.spec, category_counts=(("feat_cat", 4),))
    frame = pd.read_parquet(task.storage.data)
    with pytest.raises(ValueError, match="the category counts differ"):
        wrong.check(frame)
    earlier.check(frame)


def test_the_splits_table_has_the_sizes_and_class_counts_of_every_outer_split(store):
    release = get_release(RELEASE, store=store.root)
    table = splits_table(release)

    assert len(table) == sum(len(spec.split_facts) for spec in release.tasks())
    assert list(table.columns[:5]) == ["name", "repeat", "fold", "n_train", "n_test"]
    budget = table[table.name == "toy_budget"].iloc[0]
    assert (budget.n_train, budget.n_train_side, budget.n_test) == (40, 90, 30), "40 of the 90 train rows are fitted"
    assert sum(budget.class_counts) == budget.n_train, "the classes are counted among the rows a fit gets"
    grouped = table[table.name == "toy_grouped"]
    assert grouped.n_groups.tolist() == [10, 10, 10]
    assert [sum(groups) for groups in grouped.class_groups] == [10, 10, 10]
    regression = table[table.name == "toy_units"]
    assert regression.class_counts.isna().all()
    assert regression.n_groups.isna().all()


def _next_release(release, **changed) -> Manifest:
    """The manifest of a later release: the same datasets, with other values for the entries named."""
    entries = [dataclasses.replace(entry, **changed.get(entry.name, {})) for entry in release.manifest.datasets]
    return Manifest.build(NEXT, [entry for entry in entries if entry.name != "toy_units"])


def test_the_diff_names_what_a_change_means_for_stored_results(store):
    release = get_release(RELEASE, store=store.root)
    assert set(release_diff(release).change) == {"added"}

    entry = release.manifest.entry("toy_iid")
    about = dataclasses.replace(entry.files[0], sha256="0" * 64)
    later = _next_release(
        release,
        toy_grouped={"fit_key": "f" * 32, "task_fp": "e" * 32, "uuid": "uuid-rebuilt", "revision": 2},
        toy_budget={"task_fp": "d" * 32, "revision": 2},
        toy_iid={"files": (about, *entry.files[1:])},
    )
    back = release_diff(release, later).set_index("name")  # read the other way: the toy release against the later one
    assert back.change.to_dict() == {
        "toy_budget": "rescore",
        "toy_grouped": "refit",
        "toy_iid": "cosmetic",
        "toy_label_time": "same",
        "toy_special": "same",
        "toy_units": "added",
    }
    assert back.loc["toy_grouped", ["uuid", "previous_uuid", "previous_revision"]].tolist() == [
        "uuid-toy_grouped",
        "uuid-rebuilt",
        2,
    ]
    assert pd.isna(back.loc["toy_units", "previous_revision"])
    assert pd.isna(back.loc["toy_units", "previous_uuid"])  # None under pandas 2, a missing text value under 3


def test_a_retired_dataset_stays_in_the_diff_and_every_build_in_the_history(store, tmp_path):
    release = get_release(RELEASE, store=store.root)
    first = history_table(release)
    assert sorted(first.name) == sorted(TASK_TOYS)
    assert set(first.first_release) == {RELEASE}
    spec = next(spec for spec in release.tasks() if spec.name == "toy_iid")
    row = first.set_index("name").loc["toy_iid"]
    prints = spec.fingerprints
    assert (row.data_fp, row.splits_fp, row.fit_fp, row.score_fp) == (
        prints.data,
        prints.splits,
        prints.fit,
        prints.score,
    )

    build_release(NEXT, [TASK_TOYS["toy_iid"](), TASK_TOYS["toy_grouped"]()], tmp_path / "next")
    later = get_release(NEXT, store=tmp_path / "next")
    assert len(history_table(later, first)) == len(first), "the same builds are no new rows"
    diff = release_diff(later, release.manifest).set_index("name").change
    assert diff["toy_iid"] == "same"
    assert diff["toy_units"] == "retired"
    assert len(diff) == len(TASK_TOYS)

    known = first[first.name != "toy_iid"]
    grown = history_table(later, known)
    assert grown.iloc[-1][["name", "first_release"]].tolist() == ["toy_iid", NEXT]
    assert len(grown) == len(first)


def test_write_catalog_writes_the_four_tables_and_keeps_the_history_of_the_folder(store, tmp_path):
    release = get_release(RELEASE, store=store.root)
    written = write_catalog(release, store.root)

    assert tuple(written) == CATALOG_FILES
    assert sorted(path.name for path in (store.root / "catalog").iterdir()) == sorted(CATALOG_FILES)
    pd.testing.assert_frame_equal(pd.read_parquet(written["datasets.parquet"]), datasets_table(release))
    splits = pd.read_parquet(written["splits.parquet"])
    assert [list(counts) for counts in splits.class_counts[:1]] == [splits_table(release).class_counts[0]]
    assert get_release(RELEASE, store=store.root).manifest == release.manifest, "a catalog is no part of a release"

    build_release(NEXT, [TASK_TOYS["toy_iid"]()], tmp_path / "next")
    later = get_release(NEXT, store=tmp_path / "next")
    again = write_catalog(later, store.root, previous=release.manifest)
    history = pd.read_parquet(again["history.parquet"])
    assert len(history) == len(TASK_TOYS), "read from the folder and kept"
    assert set(history.first_release) == {RELEASE}
    assert pd.read_parquet(again["datasets.parquet"]).name.tolist() == ["toy_iid"]
    changes = pd.read_parquet(again["release_diff.parquet"]).change.value_counts().to_dict()
    assert changes == {"retired": len(TASK_TOYS) - 1, "same": 1}
