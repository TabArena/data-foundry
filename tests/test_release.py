"""A release: one manifest that pins every dataset, read the same from any store, and the mirror a run reads.

Every release here is built from toy containers into a folder of the test; nothing is read from the network.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd
import pytest

import data_foundry
import data_foundry.release._release as release_module
from data_foundry.release import (
    DEV_RELEASES,
    RELEASE_STORE_ENV,
    DevStore,
    FileRef,
    FolderStore,
    HubStore,
    Manifest,
    ReleaseStore,
    as_store,
    build_release,
    dev_release_name,
    get_release,
    split_release,
)
from data_foundry.task import PINNED_FILES, Predictions, Task, TaskRef, open_split
from tests.helpers import TASK_TOYS, grouped_task_container, iid_task_container, toy_prediction

RELEASE = "Toy-v1@2026.12.1"


@pytest.fixture(autouse=True)
def _cache(tmp_path, monkeypatch):
    """The Data Foundry cache is a folder of the test, and no store is named by the environment."""
    monkeypatch.setenv("DATA_FOUNDRY_CACHE", str(tmp_path / "cache"))
    monkeypatch.delenv(RELEASE_STORE_ENV, raising=False)


@pytest.fixture
def store(tmp_path) -> FolderStore:
    """A folder store that holds the release of every toy task."""
    build_release(RELEASE, (make() for make in TASK_TOYS.values()), tmp_path / "store")
    return FolderStore(tmp_path / "store")


@dataclasses.dataclass
class RecordingStore:
    """A store without local files that records what is fetched from it."""

    inner: FolderStore
    fetched: list[str] = dataclasses.field(default_factory=list)

    def manifest(self, release: str) -> Manifest:
        return self.inner.manifest(release)

    def fetch(self, file: FileRef, dest: Path) -> Path:
        self.fetched.append(file.path)
        return self.inner.fetch(file, dest)


# --- the manifest ---------------------------------------------------------------------------------------------------


def test_a_manifest_pins_every_dataset_by_identity_and_file_hashes(store):
    release = get_release(RELEASE, store=store.root)
    manifest = release.manifest
    assert manifest.names == sorted(TASK_TOYS)
    assert manifest.sha256 == hashlib.sha256(manifest.to_bytes()).hexdigest()
    entry = manifest.entry("toy_iid")
    spec = release.task("toy_iid").spec
    assert (entry.uuid, entry.revision, entry.fit_key, entry.task_fp) == ("uuid-toy_iid", 1, spec.fit_key, spec.task_fp)
    assert [file.path for file in entry.files] == [f"data/toy_iid/{name}" for name in PINNED_FILES]
    assert entry.file("task.json").name == "task.json"
    with pytest.raises(KeyError, match="pins no file"):
        entry.file("about.json")  # descriptive metadata is not pinned
    with pytest.raises(KeyError, match="has no dataset"):
        manifest.entry("nope")


def test_a_manifest_has_one_byte_form(store):
    manifest = store.manifest(RELEASE)
    data = manifest.to_bytes()
    assert Manifest.from_bytes(data) == manifest
    reformatted = json.dumps(json.loads(data), indent=2).encode()
    with pytest.raises(ValueError, match="not in its byte form"):
        Manifest.from_bytes(reformatted)
    other_version = json.dumps(json.loads(data) | {"manifest_version": 99}).encode()
    with pytest.raises(ValueError, match="manifest version 99"):
        Manifest.from_bytes(other_version)
    with pytest.raises(ValueError, match="listed twice"):
        Manifest.build(RELEASE, [manifest.datasets[0], manifest.datasets[0]])
    assert split_release("TabArena-v0.2@2026.12.1") == ("TabArena-v0.2", "2026.12.1")
    for malformed in ("TabArena-v0.2", "@1", "a@b@c", ""):
        with pytest.raises(ValueError, match="<line>@<version>"):
            split_release(malformed)


def test_a_release_is_immutable_in_its_store(store, tmp_path):
    with pytest.raises(ValueError, match="a release is immutable"):
        build_release(RELEASE, [iid_task_container()], store)
    build_release(RELEASE, (make() for make in TASK_TOYS.values()), store)  # the same content is no change
    newer = build_release("Toy-v1@2026.12.2", [iid_task_container()], store, revisions={"toy_iid": 2})
    assert newer.task("toy_iid").spec.revision == 2
    assert newer.task("toy_iid").fit_key == get_release(RELEASE, store=store).task("toy_iid").fit_key
    blobs = {path.name for path in (store.root / "blobs").iterdir()}
    assert {file.sha256 for entry in store.manifest(RELEASE).datasets for file in entry.files} <= blobs
    with pytest.raises(FileNotFoundError, match="holds no release"):
        get_release("Toy-v1@1999.1.1", store=tmp_path / "store")


# --- reading ----------------------------------------------------------------------------------------------------------


def test_the_task_specs_are_read_without_a_data_file(store):
    remote = RecordingStore(store)
    release = get_release(RELEASE, store=remote)
    specs = release.tasks()
    assert [spec.name for spec in specs] == sorted(TASK_TOYS)
    assert remote.fetched == [f"data/{name}/task.json" for name in sorted(TASK_TOYS)]
    n_splits = {
        name: sum(len(f) for f in make().experiment_metadata.splits.values()) for name, make in TASK_TOYS.items()
    }
    assert {spec.name: len(spec.splits) for spec in specs} == n_splits
    remote.fetched.clear()
    task = release.task("toy_grouped")
    assert sorted(remote.fetched) == sorted(f"data/toy_grouped/{name}" for name in PINNED_FILES if name != "task.json")
    remote.fetched.clear()
    assert release.task("toy_grouped").spec == task.spec  # the cache holds the files
    assert get_release(RELEASE, store=remote).tasks() == specs
    assert remote.fetched == []
    assert task.ref == TaskRef(name="toy_grouped", release=RELEASE)


@pytest.mark.parametrize("toy", sorted(TASK_TOYS))
def test_a_released_task_is_the_task_of_its_container(store, toy):
    container = TASK_TOYS[toy]()
    built = Task.from_container(container)
    released = Task.load(toy, release=RELEASE, store=store)
    assert released.spec == built.spec
    released.check()
    pd.testing.assert_frame_equal(released.frame(), container.dataset)
    split = released.split(0, 0)
    rows = split.positions("test")
    values, kind = toy_prediction(container, len(rows))
    pred = Predictions(values, kind, rows)
    assert split.score(pred) == built.split(0, 0).score(pred)
    assert released.about == built.about


def test_one_release_reads_the_same_from_two_stores(store, tmp_path):
    release = get_release(RELEASE, store=store)
    release.mirror(tmp_path / "mirror")
    mirrored = get_release(RELEASE, store=tmp_path / "mirror")
    assert mirrored.manifest == release.manifest
    assert mirrored.manifest.sha256 == release.manifest.sha256
    assert mirrored.tasks() == release.tasks()
    for name in release.manifest.names:
        pd.testing.assert_frame_equal(mirrored.task(name).frame(), release.task(name).frame())
    mirrored.verify()
    through_cache = get_release(RELEASE, store=RecordingStore(store))
    assert through_cache.task("toy_units").spec == release.task("toy_units").spec
    through_cache.verify(["toy_units"])


# --- the mirror of a run ----------------------------------------------------------------------------------------------


def test_a_run_mirrors_its_datasets_and_a_worker_opens_a_split_from_the_mirror(store, tmp_path, monkeypatch):
    mirror = tmp_path / "run" / "release"
    get_release(RELEASE, store=store).mirror(mirror, datasets=["toy_budget", "toy_iid"])
    shutil.rmtree(store.root)  # a worker sees the mirror only
    ref = TaskRef(name="toy_budget", release=RELEASE)
    task, split = open_split(ref, 0, 0, store=mirror)
    assert task.ref == ref
    assert task.storage.data.parent == mirror / "blobs"  # read in place: nothing is copied to the cache
    assert not (tmp_path / "cache" / "release_store").exists()
    assert len(split.train().X) == 40
    monkeypatch.setenv(RELEASE_STORE_ENV, str(mirror))
    from_env, _split = open_split(TaskRef(name="toy_iid", release=RELEASE), 0, 2)
    assert from_env.spec == Task.from_container(iid_task_container()).spec
    assert Task.open(ref).fit_key == task.fit_key
    partial = get_release(RELEASE)
    assert partial.manifest.names == sorted(TASK_TOYS)  # the manifest is whole: the mirror is the same release
    assert [spec.name for spec in partial.tasks()] == sorted(TASK_TOYS)  # and so are the task specs
    with pytest.raises(FileNotFoundError, match="a mirror holds the datasets that were copied to it"):
        partial.task("toy_grouped")
    with pytest.raises(KeyError, match="has no dataset"):
        open_split(TaskRef(name="nope", release=RELEASE), 0, 0)

    # a worker mirrors from the mirror of its run: what the mirror holds is passed on
    again = tmp_path / "worker"
    partial.mirror(again, datasets=["toy_iid"])
    of_worker = get_release(RELEASE, store=again)
    assert [spec.name for spec in of_worker.tasks()] == sorted(TASK_TOYS)
    assert of_worker.task("toy_iid").spec == from_env.spec
    with pytest.raises(KeyError, match="has no dataset"):
        partial.mirror(tmp_path / "nothing", datasets=["nope"])
    assert not (tmp_path / "nothing").exists(), "nothing is copied for a dataset the release does not have"
    # a mirror without the spec of a dataset it was not made for, as an earlier Data Foundry wrote it
    (mirror / "blobs" / partial.manifest.entry("toy_grouped").file("task.json").sha256).unlink()
    partial.mirror(tmp_path / "from_earlier", datasets=["toy_iid"])
    assert get_release(RELEASE, store=tmp_path / "from_earlier").task("toy_iid").spec == from_env.spec


def test_a_file_that_is_not_the_pinned_one_is_refused(store, tmp_path, monkeypatch):
    release = get_release(RELEASE, store=store)
    task_file = store.local_path(release.manifest.entry("toy_iid").file("task.json"))
    task_file.write_text(task_file.read_text().replace('"revision": 1', '"revision": 2'))  # the same size
    with pytest.raises(ValueError, match="not the one the manifest pins"):
        release.task("toy_iid")
    with pytest.raises(ValueError, match="not the one the manifest pins"):
        release.tasks()
    release.task("toy_units")

    monkeypatch.setattr(release_module, "HASHED_ON_READ", 0)  # every file counts as a large one
    data = store.local_path(release.manifest.entry("toy_units").file("data.parquet"))
    flipped = bytearray(data.read_bytes())
    flipped[len(flipped) // 2] ^= 0xFF
    data.write_bytes(bytes(flipped))
    release.task("toy_units")  # a large file is not hashed on every read of a folder
    with pytest.raises(ValueError, match="not the pinned bytes: .*toy_units/data.parquet"):
        release.verify(["toy_units"])
    with pytest.raises(ValueError, match="its sha256 is not the one the manifest pins"):
        release.mirror(tmp_path / "mirror", datasets=["toy_units"])
    assert not (tmp_path / "mirror" / "releases").exists()  # no manifest without its files
    data.write_bytes(bytes(flipped) + b"more")
    with pytest.raises(ValueError, match="the manifest states"):
        release.task("toy_units")


def test_a_manifest_names_files_by_a_hash_and_a_plain_path_and_datasets_by_one_segment(store, tmp_path):
    """A blob is ``blobs/<sha256>`` and a dataset's metadata ``about/<name>.json``: neither can leave the store."""
    manifest = store.manifest(RELEASE)
    entry = manifest.entry("toy_iid")
    data = entry.file("data.parquet")
    for sha256 in ("../../secret.bin", data.sha256.upper(), data.sha256[:-1], ""):
        with pytest.raises(ValueError, match="64 lowercase hex characters"):
            dataclasses.replace(data, sha256=sha256)
    for path in ("/etc/passwd", "data/../../x", "data//x", "data/./x", "data\\x", ""):
        with pytest.raises(ValueError, match="relative path of plain segments"):
            dataclasses.replace(data, path=path)
    for size in (-1, 1.5, True, "12"):
        with pytest.raises(ValueError, match="a number of bytes"):
            dataclasses.replace(data, size=size)
    for name in ("../../x", "a/b", ".."):
        with pytest.raises(ValueError, match="named by one path segment"):
            dataclasses.replace(entry, name=name)

    # a manifest file from elsewhere is refused when it is read, before a file of it is looked up
    secret = tmp_path / "secret.bin"
    secret.write_bytes(b"x" * data.size)
    forged = json.loads(manifest.to_bytes())
    forged["release"] = "Toy-v1@forged"
    forged["datasets"][0]["files"][0]["sha256"] = "../../secret.bin"
    path = store.root / "releases" / "Toy-v1" / "forged.json"
    path.write_text(json.dumps(forged, indent=1, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="64 lowercase hex characters"):
        get_release("Toy-v1@forged", store=store)


def test_a_spec_that_is_not_the_pinned_build_is_refused(store, tmp_path):
    other = build_release("Other-v1@1", [iid_task_container()], tmp_path / "other", seeds={"toy_iid": 5})
    manifest = store.manifest(RELEASE)
    swapped = dataclasses.replace(
        manifest.entry("toy_iid"), files=other.manifest.entry("toy_iid").files, store=str(tmp_path / "other")
    )
    entries = [swapped if entry.name == "toy_iid" else entry for entry in manifest.datasets]
    forged = FolderStore(tmp_path / "forged")
    forged.add_manifest(Manifest.build(RELEASE, entries))
    with pytest.raises(ValueError, match="not the build the release"):
        get_release(RELEASE, store=forged).task("toy_iid")  # its files are the other store's: an entry names its store


# --- stores -----------------------------------------------------------------------------------------------------------


def test_a_store_is_named_by_an_object_a_url_or_a_folder(store, tmp_path):
    assert as_store(store) is store
    assert as_store(tmp_path / "store") == store
    assert as_store(str(tmp_path / "store")) == store
    assert as_store("hf://TabArena/TabArena-v0.2") == HubStore("TabArena/TabArena-v0.2")
    assert as_store("hf://TabArena/TabArena-v0.2@abc123") == HubStore("TabArena/TabArena-v0.2", revision="abc123")
    with pytest.raises(NotImplementedError, match="no store for s3://"):
        as_store("s3://bucket/releases")
    assert isinstance(store, ReleaseStore)
    assert isinstance(HubStore("TabArena/TabArena-v0.2"), ReleaseStore)
    with pytest.raises(TypeError, match="cannot be written to"):
        get_release(RELEASE, store=store).mirror(HubStore("TabArena/TabArena-v0.2"))


def test_a_hub_store_reads_the_release_layout_at_the_commit_the_manifest_names(store, tmp_path, monkeypatch):
    import huggingface_hub

    commit = "0123456789abcdef0123456789abcdef01234567"
    local = build_release("TabArena-v9@2026.12.1", [grouped_task_container()], tmp_path / "published", commit=commit)
    hub = tmp_path / "hub"
    for entry in local.manifest.datasets:
        for file in entry.files:
            (hub / file.path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(local.store.local_path(file), hub / file.path)
    (hub / "releases").mkdir()
    (hub / "releases" / "2026.12.1.json").write_bytes(local.manifest.to_bytes())
    calls = []

    def download(*, repo_id, filename, revision, repo_type, cache_dir):
        calls.append((repo_id, filename, revision, repo_type))
        return str(hub / filename)

    monkeypatch.setattr(huggingface_hub, "hf_hub_download", download)
    release = get_release("TabArena-v9@2026.12.1")  # no store named: the repo of the release's line
    assert release.manifest.sha256 == local.manifest.sha256
    assert release.store == HubStore("TabArena/TabArena-v9", revision=commit)
    assert calls == [("TabArena/TabArena-v9", "releases/2026.12.1.json", "main", "dataset")]
    task = release.task("toy_grouped")
    assert {call[2] for call in calls[1:]} == {commit}  # a tag can be moved, a commit cannot
    assert sorted(call[1] for call in calls[1:]) == sorted(f"data/toy_grouped/{name}" for name in PINNED_FILES)
    assert task.storage.data.parent == tmp_path / "cache" / "release_store" / "blobs"
    assert task.spec == local.task("toy_grouped").spec
    with pytest.raises(ValueError, match="holds the manifest of"):
        HubStore("TabArena/TabArena-v9").manifest("Other-v1@2026.12.1")


# --- the dev registry -------------------------------------------------------------------------------------------------


def test_a_dev_release_is_built_once_from_its_dev_collection(tmp_path, monkeypatch):
    from data_foundry import collections

    built = []

    class Entry:
        def __init__(self, name):
            self.dataset_name = name

    class Collection:
        def __iter__(self):
            return iter([Entry("toy_iid"), Entry("toy_grouped")])

        def get_dataset(self, name):
            built.append(name)
            return TASK_TOYS[name]()

    def get_dev_collection(name, *, hub_only=False):
        assert (name, hub_only) == ("TabArena-v0.2-dev-tiny", True)
        return Collection()

    monkeypatch.setattr(collections, "get_dev_collection", get_dev_collection)
    name = dev_release_name(hub_only=True)
    assert name == "TabArena-v0.2-dev-tiny-hub@2026.12.0-rc4"
    assert DEV_RELEASES[name] == ("TabArena-v0.2-dev-tiny", True)
    assert dev_release_name("TabArena-v0.2-dev") == "TabArena-v0.2-dev@2026.12.0-rc4"
    release = get_release(name)
    assert release.store == DevStore(tmp_path / "cache" / "dev_releases")
    assert release.manifest.names == ["toy_grouped", "toy_iid"]
    assert built == ["toy_iid", "toy_grouped"]
    task = Task.load("toy_iid", release=name)
    assert built == ["toy_iid", "toy_grouped"]  # the second read finds the release in the dev store
    assert task.spec == Task.from_container(iid_task_container()).spec
    release.mirror(tmp_path / "mirror")
    monkeypatch.setenv(RELEASE_STORE_ENV, str(tmp_path / "mirror"))
    assert get_release(name).manifest.sha256 == release.manifest.sha256
    with pytest.raises(KeyError, match="no dev release"):
        dev_release_name("TabArena-v0.1")


# --- the package ------------------------------------------------------------------------------------------------------


def test_get_release_is_the_entry_point_of_the_package(store):
    assert data_foundry.get_release is get_release
    with pytest.raises(AttributeError):
        data_foundry.no_such_name  # noqa: B018 - the access is the test


def test_reading_a_release_loads_nothing_of_the_build_side_and_no_hub_client():
    code = (
        "import sys; import data_foundry; data_foundry.get_release; import data_foundry.release, data_foundry.task; "
        "print(' '.join(m for m in sys.modules if m.startswith(('data_foundry', 'huggingface_hub'))))"
    )
    run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True)  # noqa: S603 - fixed code
    loaded = run.stdout.split()
    assert "data_foundry.release" in loaded
    heavy = ("data_foundry.definition", "data_foundry.curation.", "data_foundry.checks", "huggingface_hub")
    assert not [module for module in loaded if module.startswith(heavy)]
