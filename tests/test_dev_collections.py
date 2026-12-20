"""The TabArena v0.2 dev collections: pinned entries, per-entry routing, and the hub-layout source."""

from __future__ import annotations

import hashlib
import json
import multiprocessing
import shutil
import sys
import types
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from data_foundry.collections import (
    TABARENA_V0PT2_DEV,
    TABARENA_V0PT2_DEV_TINY,
    TABARENA_V0PT2_ROW_BUDGET,
    CollectionEntry,
    DatasetCollection,
    DataSource,
    EntryRoutedSource,
    HubLayoutSource,
    LocalWarehouseSource,
    _dev,
    get_collection,
    get_dev_collection,
    list_collections,
)
from data_foundry.collections._dev import (
    DEV_REPO_ENV,
    TABARENA_V0PT2_DEV_LOCAL_ONLY,
    TABARENA_V0PT2_DEV_REPO,
    TABARENA_V0PT2_DEV_REVISION,
    TABARENA_V0PT2_DEV_TAG,
    _DevHubSource,
    _EnvWarehouseSource,
    dev_hub_source,
)
from data_foundry.collections._sources import rebuild_hub_layout_folder
from data_foundry.curation_container import CuratedContainer
from data_foundry.row_table import ROWS_FILE
from data_foundry.schema import DATA_FOUNDRY_WAREHOUSE_ENV
from data_foundry.task import BENCHMARK_TASK_FILE
from tests.helpers import make_v2_container

CREDIT_G = "credit_g/01a2727e-0d53-7cca-8bd0-a741625d6c4c"
SHA = "a" * 40
"""The commit the fake hub snapshots are at."""


# --- pinning ---
def test_dev_collections_pin_sixteen_and_one_hundred_eighty_nine_containers():
    assert len(TABARENA_V0PT2_DEV_TINY) == 16
    assert len(TABARENA_V0PT2_DEV) == 193
    assert set(TABARENA_V0PT2_DEV_TINY.relative_paths) <= set(TABARENA_V0PT2_DEV.relative_paths)
    assert len(set(TABARENA_V0PT2_DEV.uuids)) == 193
    assert set(TABARENA_V0PT2_DEV.dataset_names) >= TABARENA_V0PT2_DEV_LOCAL_ONLY
    assert CREDIT_G in [p.as_posix() for p in TABARENA_V0PT2_DEV_TINY.relative_paths]
    for coll in (TABARENA_V0PT2_DEV_TINY, TABARENA_V0PT2_DEV):
        assert coll.row_budget == TABARENA_V0PT2_ROW_BUDGET
        assert all(not e.is_versioned for e in coll)


def test_dev_collections_are_not_official():
    assert list_collections() == ["BeyondArena"]
    with pytest.raises(KeyError):
        get_collection("TabArena-v0.2-dev")
    assert get_dev_collection("TabArena-v0.2-dev-tiny") is TABARENA_V0PT2_DEV_TINY
    assert get_dev_collection("TabArena-v0.2-dev") is TABARENA_V0PT2_DEV
    with pytest.raises(KeyError, match="Unknown dev collection"):
        get_dev_collection("nope")
    with pytest.raises(KeyError, match="Unknown dev collection"):
        get_dev_collection("nope", hub_only=True)


def test_dev_collections_pin_a_commit_and_are_hashable():
    assert len(TABARENA_V0PT2_DEV_REVISION) == 40
    assert TABARENA_V0PT2_DEV_TAG != TABARENA_V0PT2_DEV_REVISION
    for name in ("TabArena-v0.2-dev-tiny", "TabArena-v0.2-dev"):
        for hub_only in (False, True):
            coll = get_dev_collection(name, hub_only=hub_only)
            assert hash(coll) == hash(get_dev_collection(name, hub_only=hub_only))
    assert len({TABARENA_V0PT2_DEV_TINY, TABARENA_V0PT2_DEV}) == 2


def test_hub_only_drops_exactly_the_local_only_entries(monkeypatch):
    assert frozenset() == TABARENA_V0PT2_DEV_LOCAL_ONLY, "every dataset is on the hub while the repo is private"
    for full in (TABARENA_V0PT2_DEV_TINY, TABARENA_V0PT2_DEV):
        hub = get_dev_collection(full.name, hub_only=True)
        assert hub is get_dev_collection(full.name, hub_only=True)
        assert (hub.name, hub.row_budget) == (full.name, full.row_budget)
        assert list(hub) == list(full)
        assert all(isinstance(s, _DevHubSource) for s in hub.source.routes.values())

    monkeypatch.setattr(_dev, "TABARENA_V0PT2_DEV_LOCAL_ONLY", frozenset({"credit_g"}))
    for full in (TABARENA_V0PT2_DEV_TINY, TABARENA_V0PT2_DEV):
        hub = _dev._hub_only(full)
        assert list(hub) == [e for e in full if e.dataset_name != "credit_g"]
        assert len(hub) == len(full) - 1
        routed = _dev._dev_source(tuple(p.as_posix() for p in full.relative_paths)).routes
        assert routed["credit_g"] == _EnvWarehouseSource(DATA_FOUNDRY_WAREHOUSE_ENV)
        assert isinstance(routed["musk"], _DevHubSource)


def test_prefetch_of_the_hub_only_collection_needs_no_warehouse(tmp_path, monkeypatch):
    monkeypatch.delenv(DATA_FOUNDRY_WAREHOUSE_ENV, raising=False)
    fetched = []

    def fetch(self, entry, cache_dir, *, force_download=False):
        fetched.append(entry.dataset_name)
        return cache_dir / entry.relative_path

    monkeypatch.setattr(HubLayoutSource, "fetch", fetch)
    hub = get_dev_collection("TabArena-v0.2-dev", hub_only=True)
    assert len(hub.prefetch(cache_dir=tmp_path)) == len(hub)
    assert fetched == hub.dataset_names
    assert len(TABARENA_V0PT2_DEV.prefetch(cache_dir=tmp_path)) == len(hub), "no dataset is local-only"


# --- routing ---
def test_dev_entries_route_to_the_hub_or_the_local_warehouse():
    for coll in (TABARENA_V0PT2_DEV_TINY, TABARENA_V0PT2_DEV):
        routes = coll.source.routes
        assert set(routes) == set(coll.dataset_names)
        for name, source in routes.items():
            if name in TABARENA_V0PT2_DEV_LOCAL_ONLY:
                assert source == _EnvWarehouseSource(DATA_FOUNDRY_WAREHOUSE_ENV)
            else:
                assert source == _DevHubSource()


def test_the_dev_registry_is_read_from_the_pinned_repo_or_the_mirror_the_environment_names(tmp_path, monkeypatch):
    monkeypatch.delenv(DEV_REPO_ENV, raising=False)
    assert dev_hub_source() == HubLayoutSource(TABARENA_V0PT2_DEV_REPO, TABARENA_V0PT2_DEV_REVISION)
    monkeypatch.setenv(DEV_REPO_ENV, "mirror/TabArena-v0.2-dev")
    assert dev_hub_source() == HubLayoutSource("mirror/TabArena-v0.2-dev", TABARENA_V0PT2_DEV_REVISION)
    monkeypatch.setenv(DEV_REPO_ENV, f"mirror/TabArena-v0.2-dev@{'a' * 40}")
    assert dev_hub_source() == HubLayoutSource("mirror/TabArena-v0.2-dev", "a" * 40)
    for bad in ("TabArena-v0.2-dev", "mirror/TabArena-v0.2-dev@main"):
        monkeypatch.setenv(DEV_REPO_ENV, bad)
        with pytest.raises(ValueError, match=DEV_REPO_ENV):
            dev_hub_source()

    seen = []

    def fetch(self, entry, cache_dir, *, force_download=False):
        seen.append(self.repo_id)
        return cache_dir / entry.relative_path

    monkeypatch.setattr(HubLayoutSource, "fetch", fetch)
    monkeypatch.setenv(DEV_REPO_ENV, "mirror/TabArena-v0.2-dev")  # named after import: read at fetch time
    TABARENA_V0PT2_DEV_TINY.source.fetch(next(iter(TABARENA_V0PT2_DEV_TINY)), tmp_path)
    assert seen == ["mirror/TabArena-v0.2-dev"]


class _Fixed(DataSource):
    def __init__(self, path: Path):
        self.path = path
        self.calls: list[str] = []

    def fetch(self, entry: CollectionEntry, cache_dir: Path, *, force_download: bool = False) -> Path:
        self.calls.append(entry.dataset_name)
        return self.path


def test_entry_routed_source_sends_each_entry_to_its_source(tmp_path):
    a, b = _Fixed(tmp_path / "a"), _Fixed(tmp_path / "b")
    source = EntryRoutedSource({"x": a, "y": b})
    assert source.fetch(CollectionEntry("x", "u1"), tmp_path) == tmp_path / "a"
    assert source.fetch(CollectionEntry("y", "u2"), tmp_path) == tmp_path / "b"
    assert source.fetch_all([CollectionEntry("y", "u2"), CollectionEntry("x", "u1")], tmp_path) == [
        tmp_path / "b",
        tmp_path / "a",
    ]
    assert (a.calls, b.calls) == (["x", "x"], ["y", "y"])
    with pytest.raises(KeyError, match="No source routed for 'z'"):
        source.fetch(CollectionEntry("z", "u3"), tmp_path)


def test_a_local_only_entry_names_the_variable_when_it_is_unset(tmp_path, monkeypatch):
    monkeypatch.delenv(DATA_FOUNDRY_WAREHOUSE_ENV, raising=False)
    with pytest.raises(RuntimeError, match=DATA_FOUNDRY_WAREHOUSE_ENV):
        _EnvWarehouseSource(DATA_FOUNDRY_WAREHOUSE_ENV).fetch(CollectionEntry("toy", "u"), tmp_path)


def test_a_local_only_entry_loads_from_the_warehouse_the_variable_names(tmp_path, monkeypatch):
    saved = Path(_container().save(save_dir=tmp_path / "saved"))
    warehouse = tmp_path / "warehouse"
    shutil.copytree(saved, warehouse / "toy" / "u")
    monkeypatch.setenv(DATA_FOUNDRY_WAREHOUSE_ENV, str(warehouse))
    source = _EnvWarehouseSource(DATA_FOUNDRY_WAREHOUSE_ENV)
    entry = CollectionEntry("toy", "u")
    assert source.fetch(entry, tmp_path) == LocalWarehouseSource(warehouse).fetch(entry, tmp_path)


# --- HubLayoutSource ---
def _container() -> CuratedContainer:
    n = 12
    df = pd.DataFrame(
        {
            "x": np.arange(n, dtype=float),
            "size": pd.Categorical(["s", "l", "m"] * 4, categories=["s", "m", "l"], ordered=True),
            "colour": pd.Categorical(["red", "blue", None] * 4),
            "target": pd.Categorical(["yes", "no"] * (n // 2)),
        },
    )
    rows = np.arange(n)
    splits = {0: {f: (rows[rows % 2 != f].tolist(), rows[rows % 2 == f].tolist()) for f in range(2)}}
    return make_v2_container(df, splits=splits)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _write_container_json(folder: Path, container: dict) -> None:
    container["sha256"] = {name: _sha256(folder / name) for name in ("data.parquet", ROWS_FILE, "task.json")}
    (folder / "container.json").write_text(json.dumps(container))


def _hub_folder(container_dir: Path, dst: Path) -> Path:
    """The hub-layout folder of a saved container: data.parquet, rows.parquet, task.json, container.json."""
    dst.mkdir(parents=True)
    meta = json.loads((container_dir / "container_metadata.json").read_text())
    frame = pd.read_parquet(container_dir / "dataset.parquet")
    frame["target"] = frame["target"].astype(object)  # the hub writes the label as plain text, as the builder does
    frame.to_parquet(dst / "data.parquet", index=False)
    shutil.copyfile(container_dir / ROWS_FILE, dst / ROWS_FILE)
    task = {
        k: json.loads(next(container_dir.glob(f"{k}.*.json")).read_text())
        for k in ("dataset_metadata", "task_metadata", "experiment_metadata")
    }
    task["benchmark_task"] = json.loads((container_dir / BENCHMARK_TASK_FILE).read_text())
    (dst / "task.json").write_text(json.dumps(task))
    categories = container_dir / "categories.json"
    container = {
        **{k: meta[k] for k in ("uuid", "checksum")},
        "format_version": meta.get("format_version", 2),
        "dtypes": json.loads((container_dir / "dtypes.json").read_text()),
        "categories": json.loads(categories.read_text()) if categories.is_file() else {},
        "data_files": ["data.parquet"],
    }
    _write_container_json(dst, container)
    return dst


@pytest.fixture
def fake_hub(tmp_path, monkeypatch):
    """A hub snapshot at :data:`SHA` holding ``data/toy/`` and a ``snapshot_download`` that returns it and counts its
    calls.
    """
    original = _container()
    saved = Path(original.save(save_dir=tmp_path / "saved"))
    snapshot = tmp_path / "snapshots" / SHA
    folder = _hub_folder(saved, snapshot / "data" / "toy")
    calls = []

    def snapshot_download(**kwargs):
        calls.append(kwargs)
        return str(snapshot)

    monkeypatch.setitem(sys.modules, "huggingface_hub", types.SimpleNamespace(snapshot_download=snapshot_download))
    return types.SimpleNamespace(original=original, calls=calls, folder=folder, saved=saved)


def test_hub_layout_source_rebuilds_a_loadable_container(tmp_path, fake_hub):
    original, calls = fake_hub.original, fake_hub.calls
    source = HubLayoutSource("org/repo", SHA)
    path = source.fetch(CollectionEntry("toy", original.uuid), tmp_path / "cache")
    assert path == tmp_path / "cache" / "hub_layout" / SHA / "toy" / original.uuid
    assert calls[0]["revision"] == SHA
    assert calls[0]["allow_patterns"] == ["data/toy/*"]
    rebuilt = CuratedContainer.load(path)
    assert rebuilt.verify()
    assert (rebuilt.uuid, rebuilt.checksum) == (original.uuid, original.checksum)
    pd.testing.assert_frame_equal(rebuilt.dataset, original.dataset)
    assert list(rebuilt.dataset["size"].cat.categories) == ["s", "m", "l"]
    assert rebuilt.dataset["size"].cat.ordered
    assert rebuilt.task().to_dict() == original.task().to_dict()
    saved_task = json.loads((fake_hub.saved / BENCHMARK_TASK_FILE).read_text())
    assert json.loads((path / BENCHMARK_TASK_FILE).read_text()) == saved_task
    assert json.loads((path / "container_metadata.json").read_text()) == json.loads(
        (fake_hub.saved / "container_metadata.json").read_text(),
    )
    assert sorted(p.name for p in path.parent.iterdir()) == [original.uuid]  # no temporary folder left


def test_hub_layout_source_hits_the_cache_without_downloading(tmp_path, fake_hub, monkeypatch):
    source = HubLayoutSource("org/repo", SHA)
    entry = CollectionEntry("toy", fake_hub.original.uuid)
    first = source.fetch(entry, tmp_path)
    monkeypatch.delitem(sys.modules, "huggingface_hub")
    monkeypatch.setattr("builtins.__import__", _refuse_hf_import(__import__))
    assert source.fetch(entry, tmp_path) == first
    assert len(fake_hub.calls) == 1


def _refuse_hf_import(real_import):
    def guarded(name, *args, **kwargs):
        if name.startswith("huggingface_hub"):
            raise AssertionError("a cache hit must not import huggingface_hub")
        return real_import(name, *args, **kwargs)

    return guarded


def test_hub_layout_source_rejects_another_uuid(tmp_path, fake_hub):
    with pytest.raises(ValueError, match="not the pinned other-uuid"):
        HubLayoutSource("org/repo", SHA).fetch(CollectionEntry("toy", "other-uuid"), tmp_path)


def test_hub_layout_source_rejects_a_revision_that_resolves_to_another_commit(tmp_path, fake_hub):
    pinned = "b" * 40  # the snapshot is at SHA: a moved tag or a short sha
    with pytest.raises(ValueError, match=f"resolved to the commit {SHA}"):
        HubLayoutSource("org/repo", pinned).fetch(CollectionEntry("toy", fake_hub.original.uuid), tmp_path)
    assert not (tmp_path / "hub_layout").exists()


def test_hub_layout_source_names_a_dataset_missing_at_the_revision(tmp_path, fake_hub):
    with pytest.raises(FileNotFoundError, match=f"`data/absent/` not in `org/repo@{SHA}`"):
        HubLayoutSource("org/repo", SHA).fetch(CollectionEntry("absent", "u"), tmp_path)


def _tamper(folder: Path, *, fix_sha256: bool) -> None:
    frame = pd.read_parquet(folder / "data.parquet")
    frame.loc[0, "x"] = 99.0
    frame.to_parquet(folder / "data.parquet", index=False)
    if fix_sha256:
        _write_container_json(folder, json.loads((folder / "container.json").read_text()))


@pytest.mark.parametrize(("fix_sha256", "match"), [(False, "sha256"), (True, "does not match its checksum")])
def test_hub_layout_source_rejects_changed_data_and_caches_nothing(tmp_path, fake_hub, fix_sha256, match):
    _tamper(fake_hub.folder, fix_sha256=fix_sha256)
    source = HubLayoutSource("org/repo", SHA)
    entry = CollectionEntry("toy", fake_hub.original.uuid)
    for _ in range(2):  # nothing was cached: the second call downloads and fails again
        with pytest.raises(ValueError, match=match):
            source.fetch(entry, tmp_path)
    assert len(fake_hub.calls) == 2
    target = tmp_path / "hub_layout" / SHA / "toy"
    assert not target.exists() or not any(target.iterdir())


def test_an_interrupted_rebuild_recovers_on_the_next_call(tmp_path, fake_hub, monkeypatch):
    source = HubLayoutSource("org/repo", SHA)
    entry = CollectionEntry("toy", fake_hub.original.uuid)

    def interrupt(*args, **kwargs):
        raise KeyboardInterrupt

    with monkeypatch.context() as m:
        m.setattr(pd.DataFrame, "to_parquet", interrupt)
        with pytest.raises(KeyboardInterrupt):
            source.fetch(entry, tmp_path)
    assert list((tmp_path / "hub_layout" / SHA / "toy").iterdir()) == []
    path = source.fetch(entry, tmp_path)
    assert CuratedContainer.load(path).verify()


def test_force_download_replaces_the_rebuilt_folder(tmp_path, fake_hub):
    source = HubLayoutSource("org/repo", SHA)
    entry = CollectionEntry("toy", fake_hub.original.uuid)
    path = source.fetch(entry, tmp_path)
    (path / "marker").write_text("old")
    assert source.fetch(entry, tmp_path) == path
    assert (path / "marker").is_file()  # a cache hit leaves the folder alone
    assert source.fetch(entry, tmp_path, force_download=True) == path
    assert not (path / "marker").exists()
    assert [c["force_download"] for c in fake_hub.calls] == [False, True]
    assert CuratedContainer.load(path).verify()


def test_a_rebuild_without_replace_keeps_a_finished_folder(tmp_path, fake_hub):
    dst = tmp_path / "out" / fake_hub.original.uuid
    rebuild_hub_layout_folder(fake_hub.folder, dst, expected_uuid=fake_hub.original.uuid)
    (dst / "marker").write_text("a reader's folder")
    assert rebuild_hub_layout_folder(fake_hub.folder, dst, expected_uuid=fake_hub.original.uuid) == dst
    assert (dst / "marker").is_file()
    assert sorted(p.name for p in dst.parent.iterdir()) == [fake_hub.original.uuid]


def _rebuild_after_barrier(barrier, results, src: Path, dst: Path, uuid: str) -> None:
    barrier.wait()
    try:
        rebuild_hub_layout_folder(src, dst, expected_uuid=uuid)
        results.put("ok")
    except Exception as exc:  # noqa: BLE001 - the parent reports what failed
        results.put(repr(exc))


def test_concurrent_rebuilds_of_one_dataset_all_succeed(tmp_path, fake_hub):
    n = 4
    ctx = multiprocessing.get_context("spawn")
    barrier, results = ctx.Barrier(n), ctx.Queue()
    dst = tmp_path / "cache" / fake_hub.original.uuid
    args = (barrier, results, fake_hub.folder, dst, fake_hub.original.uuid)
    processes = [ctx.Process(target=_rebuild_after_barrier, args=args) for _ in range(n)]
    for p in processes:
        p.start()
    outcomes = [results.get(timeout=60) for _ in processes]
    for p in processes:
        p.join(timeout=60)
    assert outcomes == ["ok"] * n
    assert CuratedContainer.load(dst).verify()
    assert sorted(p.name for p in dst.parent.iterdir()) == [fake_hub.original.uuid]


def test_hub_layout_source_serves_a_collection(tmp_path, fake_hub):
    original = fake_hub.original
    coll = DatasetCollection.from_relative_paths(
        "c", "x", [f"toy/{original.uuid}"], source=HubLayoutSource("org/repo", SHA)
    )
    assert coll.get_dataset("toy", cache_dir=tmp_path, verify=True).checksum == original.checksum


# --- network ---
def _has_hub_token() -> bool:
    try:
        from huggingface_hub import get_token
    except ImportError:
        return False
    return get_token() is not None


@pytest.mark.skipif(not _has_hub_token(), reason="needs a Hugging Face token with access to the private dev repo")
def test_credit_g_loads_from_the_hub_at_the_pinned_commit(tmp_path):
    from huggingface_hub import hf_hub_download
    from huggingface_hub.errors import GatedRepoError, RepositoryNotFoundError

    try:
        catalog_path = hf_hub_download(
            TABARENA_V0PT2_DEV_REPO,
            "catalog/datasets.parquet",
            repo_type="dataset",
            revision=TABARENA_V0PT2_DEV_TAG,
            cache_dir=str(tmp_path / "hub"),
        )
    except (GatedRepoError, RepositoryNotFoundError):
        pytest.skip("the Hugging Face token has no access to the private dev repo")
    assert Path(catalog_path).parents[1].name == TABARENA_V0PT2_DEV_REVISION  # the tag still names the pinned commit
    catalog = pd.read_parquet(catalog_path).set_index("name")
    pinned = {e.dataset_name: e.uuid for e in TABARENA_V0PT2_DEV}
    assert pinned == catalog["uuid"].to_dict(), "the catalog of the tag lists the pinned builds"

    container = get_dev_collection("TabArena-v0.2-dev-tiny").get_dataset("credit_g", cache_dir=tmp_path, verify=True)
    assert container.uuid == catalog.loc["credit_g", "uuid"]
    assert (container.loaded_from_path / BENCHMARK_TASK_FILE).is_file()
