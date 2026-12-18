"""The catalog of a release: tables a reader browses, generated from the manifest and the task specs.

No manifest pins a catalog file and no run reads one, so a catalog is written again whenever its columns change,
without a release. :func:`write_catalog` writes four tables into the ``catalog/`` folder of a store:

* ``datasets.parquet``: one row per dataset, with what the task is, how it is tested and how large it is.
* ``splits.parquet``: one row per dataset and outer split, with the sizes after the row budget, the rows of each
  class and, on a grouped classification, the groups that hold each class.
* ``history.parquet``: one row per released build, with the first release that held it.
* ``release_diff.parquet``: every dataset of this release and of the one before it, with what changed.

Only ``task.json`` and ``about.json`` are read. No data file is fetched, unless the category counts of a task
built before its spec stated them are asked for (``count_categories``).
"""

from __future__ import annotations

import dataclasses
import json
from collections import Counter
from pathlib import Path
from typing import TYPE_CHECKING, Any

import pandas as pd

from data_foundry._parquet import WIDE_FOOTER
from data_foundry.task._spec import category_counts

if TYPE_CHECKING:
    from data_foundry.release._manifest import Manifest
    from data_foundry.release._release import Release
    from data_foundry.task import TaskSpec

CATALOG_FOLDER = "catalog"
"""The folder of a store that holds the catalog."""
CATALOG_FILES = ("datasets.parquet", "splits.parquet", "history.parquet", "release_diff.parquet")
"""The tables of a catalog."""
HISTORY_COLUMNS = ("name", "uuid", "revision", "fit_key", "task_fp", "data_fp", "splits_fp", "fit_fp", "score_fp")
"""What a history row states of a build, before ``first_release``."""
HIGH_CARDINALITY = 50
"""A categorical feature with more distinct values than this is a high-cardinality one: BeyondArena's line."""
CHANGES = ("same", "cosmetic", "rescore", "refit", "added", "retired")
"""How a dataset stands against the release before: ``same`` (every pinned file has the same bytes), ``cosmetic``
(a file changed and no result does), ``rescore`` (stored predictions stay valid and get another score), ``refit``
(a prediction depends on the change), ``added`` and ``retired``."""


def _about(release: Release, name: str) -> dict[str, Any]:
    """The descriptive metadata of a dataset, or nothing when the store holds none."""
    store = release.store
    path = store.about_path(name) if hasattr(store, "about_path") else None
    return {} if path is None else json.loads(path.read_text(encoding="utf-8"))


def _dataset_row(spec: TaskSpec, size: int, about: dict[str, Any]) -> dict[str, Any]:
    info, roles, facts = spec.info, spec.info.column_roles, spec.split_facts
    kinds = Counter(kind for _, kind in info.feature_kinds)
    class_counts = [min(f.class_counts) for f in facts if f.class_counts]
    categories = None if spec.category_counts is None else [count for _, count in spec.category_counts]
    described = about.get("dataset") or {}
    return {
        "name": spec.name,
        "uuid": spec.uuid,
        "revision": spec.revision,
        "problem_type": info.problem_type,
        "n_classes": None if info.classes is None else len(info.classes),
        "metric": info.metric.name,
        "metric_prediction": info.metric.prediction,
        "greater_is_better": info.metric.greater_is_better,
        "prediction_unit": spec.scoring.prediction_unit,
        "split_kind": info.outer.kind,
        "n_repeats": info.outer.n_repeats,
        "n_folds": info.outer.n_folds,
        "n_splits": len(facts),
        "stratified": info.outer.stratified,
        "n_rows": spec.n_rows,
        "n_features": len(info.feature_kinds),
        "feature_kinds": ", ".join(f"{kind}: {count}" for kind, count in sorted(kinds.items())),
        "max_cardinality": None if categories is None else max(categories, default=0),
        "n_high_cardinality": None if categories is None else sum(n > HIGH_CARDINALITY for n in categories),
        "n_train_min": min(f.n_train for f in facts),
        "n_train_max": max(f.n_train for f in facts),
        "n_test_min": min(f.n_test for f in facts),
        "n_test_max": max(f.n_test for f in facts),
        "min_class_count": min(class_counts) if class_counts else None,
        "row_budget_train": None if info.row_budget is None else info.row_budget.train,
        "row_budget_test": None if info.row_budget is None else info.row_budget.test,
        "has_groups": bool(roles.group),
        "grouping_context": info.grouping_context,
        "has_time": roles.time is not None,
        "time_of": roles.time_of,
        "has_sample_weight": roles.sample_weight is not None,
        "has_validation_weight": roles.validation_weight is not None,
        "has_unit": roles.unit is not None,
        "special": ", ".join(sorted({feature.kind for feature in info.special})),
        "domain": described.get("domain"),
        "data_tags": ", ".join(described.get("data_tags") or []),
        "bytes": size,
        "fit_key": spec.fit_key,
        "task_fp": spec.task_fp,
    }


def _counted(release: Release, spec: TaskSpec) -> TaskSpec:
    """A spec with its category counts: the spec itself when it states them, else counted in the data file."""
    if spec.category_counts is not None:
        return spec
    categorical = list(spec.info.columns("categorical"))
    frame = pd.read_parquet(release.task(spec.name).storage.data, columns=categorical, **WIDE_FOOTER)
    return dataclasses.replace(spec, category_counts=category_counts(frame, spec.info))


def datasets_table(release: Release, *, count_categories: bool = False) -> pd.DataFrame:
    """One row per dataset of a release: the default table of the data repository.

    The columns come from the task spec, so a filter over them is a filter over what a run sees: the problem
    type, the metric, how the task is tested, its roles and its sizes after the row budget. ``domain`` and
    ``data_tags`` are from ``about.json`` and are missing where the store holds none. ``max_cardinality`` is the
    most distinct values a categorical feature has (0 without one) and ``n_high_cardinality`` the categorical
    features with more than :data:`HIGH_CARDINALITY`; both are missing for a task whose spec states no category
    counts, which is one built before the spec had them.

    Args:
        release: The release.
        count_categories: Count the categories of a task whose spec states none in its data file, which is
            fetched for it. The counts are the ones a build of today writes into the spec.

    Raises:
        FileNotFoundError: ``count_categories`` on a mirror that lacks the data of such a task.
    """
    sizes = {entry.name: sum(file.size for file in entry.files) for entry in release.manifest.datasets}
    specs = [_counted(release, spec) if count_categories else spec for spec in release.tasks()]
    rows = [_dataset_row(spec, sizes[spec.name], _about(release, spec.name)) for spec in specs]
    table = pd.DataFrame(rows)
    counts = ["n_classes", "min_class_count", "row_budget_train", "row_budget_test"]
    counts += ["max_cardinality", "n_high_cardinality"]
    return table.astype(dict.fromkeys(counts, "Int64")) if len(table) else table


def splits_table(release: Release) -> pd.DataFrame:
    """One row per dataset and outer split: ``name``, then the facts of the split (``SplitFacts``).

    ``n_train`` is what a fit gets by default, after the row budget, and the class counts are over those rows.
    ``class_counts`` and ``class_groups`` are lists in the order of the task's classes.
    """
    frames = [spec.splits.assign(name=spec.name) for spec in release.tasks()]
    if not frames:
        return pd.DataFrame(columns=["name", "repeat", "fold"])
    table = pd.concat(frames, ignore_index=True)
    for column in ("class_counts", "class_groups"):
        table[column] = [None if value is None else list(value) for value in table[column]]
    table["n_groups"] = table["n_groups"].astype("Int64")
    return table[["name", *[c for c in table.columns if c != "name"]]]


def history_table(release: Release, earlier: pd.DataFrame | None = None) -> pd.DataFrame:
    """One row per released build: :data:`HISTORY_COLUMNS` and ``first_release``.

    Args:
        release: The release to add.
        earlier: The history before this release; its builds keep the release they state.

    Returns:
        The earlier rows, then the builds this release holds first, by name. A build is a uuid: a dataset that
        was built again has one row per build, so a result of an old build finds its fingerprints here.
    """
    known = set() if earlier is None else set(earlier.uuid)
    rows = []
    for spec in release.tasks():
        if spec.uuid in known:
            continue
        prints = spec.fingerprints
        build = [spec.name, spec.uuid, spec.revision, spec.fit_key, spec.task_fp]
        rows.append([*build, prints.data, prints.splits, prints.fit, prints.score, release.manifest.release])
    new = pd.DataFrame(rows, columns=[*HISTORY_COLUMNS, "first_release"])
    return new if earlier is None else pd.concat([earlier, new], ignore_index=True)


def release_diff(release: Release, previous: Manifest | None = None) -> pd.DataFrame:
    """Every dataset of a release and of the one before it, with what changed (:data:`CHANGES`).

    Args:
        release: The release.
        previous: The manifest of the release before it; every dataset is ``added`` when ``None``.

    Returns:
        ``name``, ``change``, ``uuid``, ``revision`` and ``previous_uuid``, ``previous_revision``, by name. A
        retired dataset has no ``uuid``, and an added one no ``previous_uuid``.
    """
    now = {entry.name: entry for entry in release.manifest.datasets}
    before = {} if previous is None else {entry.name: entry for entry in previous.datasets}
    rows = []
    for name in sorted(set(now) | set(before)):
        new, old = now.get(name), before.get(name)
        if old is None:
            change = "added"
        elif new is None:
            change = "retired"
        elif new.fit_key != old.fit_key:
            change = "refit"
        elif new.task_fp != old.task_fp:
            change = "rescore"
        else:
            same = {file.name: file.sha256 for file in new.files} == {file.name: file.sha256 for file in old.files}
            change = "same" if same else "cosmetic"
        rows.append(
            {
                "name": name,
                "change": change,
                "uuid": None if new is None else new.uuid,
                "revision": None if new is None else new.revision,
                "previous_uuid": None if old is None else old.uuid,
                "previous_revision": None if old is None else old.revision,
            }
        )
    table = pd.DataFrame(rows, columns=["name", "change", "uuid", "revision", "previous_uuid", "previous_revision"])
    return table.astype({"revision": "Int64", "previous_revision": "Int64"})


def write_catalog(
    release: Release,
    folder: str | Path,
    *,
    previous: Manifest | None = None,
    history: pd.DataFrame | None = None,
    count_categories: bool = False,
) -> dict[str, Path]:
    """Write the catalog of a release into ``<folder>/catalog``, replacing the tables it holds.

    Args:
        release: The release.
        folder: The root of a store's layout: a folder store, or the working copy of the data repository.
        previous: The manifest of the release before this one, for the diff.
        history: The history before this release. ``None`` reads ``catalog/history.parquet`` of ``folder`` when it
            exists, so a catalog written release after release keeps every build.
        count_categories: Count the categories of a task whose spec states none (:func:`datasets_table`).

    Returns:
        The written files by name (:data:`CATALOG_FILES`).
    """
    target = Path(folder) / CATALOG_FOLDER
    target.mkdir(parents=True, exist_ok=True)
    kept = target / "history.parquet"
    if history is None and kept.is_file():
        history = pd.read_parquet(kept)
    tables = {
        "datasets.parquet": datasets_table(release, count_categories=count_categories),
        "splits.parquet": splits_table(release),
        "history.parquet": history_table(release, history),
        "release_diff.parquet": release_diff(release, previous),
    }
    written = {}
    for name, table in tables.items():
        partial = target / f".{name}.partial"
        table.to_parquet(partial, index=False)
        partial.replace(target / name)
        written[name] = target / name
    return written
