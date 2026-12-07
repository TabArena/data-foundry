"""A release as a reader sees it: every task spec without a data file, one task with its files, a mirror.

``get_release("TabArena-v0.2@2026.12.1")`` reads the manifest from a store, and everything after that is checked
against it. A store that holds its files on local disk (a folder) is read in place; from any other store a file is
fetched once into the Data Foundry cache, which is itself a folder store, and checked against its sha256 there.
"""

from __future__ import annotations

import json
import tempfile
from collections.abc import Iterable
from pathlib import Path
from typing import TYPE_CHECKING

from data_foundry.release._manifest import FileRef, Manifest, ManifestEntry
from data_foundry.release._store import FolderStore, ReleaseStore, as_store, default_store
from data_foundry.task import ABOUT_FILE, PINNED_FILES, TASK_FILE, Task, TaskRef, TaskSource, TaskSpec, TaskStorage
from data_foundry.task._build import build_spec
from data_foundry.task._layout import write_task_folder
from data_foundry.utils.checksum import sha256_file

if TYPE_CHECKING:
    from data_foundry.curation_container import CuratedContainer

RELEASE_CACHE_FOLDER = "release_store"
"""The folder of the Data Foundry cache that holds the files fetched from a store without local files."""

HASHED_ON_READ = 1 << 20
"""A file a folder store holds is hashed on every read up to this size (``task.json``, ``container.json``). A larger
one is checked by its size on a read and by its sha256 when it is copied and in :meth:`Release.verify`."""


class Release:
    """One release, read through one store.

    Attributes:
        manifest: The manifest: every dataset with its identity and file hashes.
        store: The store the files are read from.
    """

    def __init__(self, manifest: Manifest, store: ReleaseStore, *, cache_dir: Path | str | None = None) -> None:
        """The release of ``manifest`` in ``store``; ``cache_dir`` overrides the Data Foundry cache."""
        self.manifest = manifest
        self.store = store
        self._cache_dir = cache_dir

    def __repr__(self) -> str:
        return f"Release({self.manifest.release!r}, {len(self.manifest.datasets)} datasets, {self.store!r})"

    def _cache(self) -> FolderStore:
        from data_foundry.collections import resolve_cache_dir  # noqa: PLC0415 - only for a store without local files

        return FolderStore(resolve_cache_dir(self._cache_dir) / RELEASE_CACHE_FOLDER)

    def _store_of(self, entry: ManifestEntry) -> ReleaseStore:
        return self.store if entry.store is None else as_store(entry.store)

    def _local(self, entry: ManifestEntry, file: FileRef) -> Path:
        """A local, checked copy of a pinned file: the store's own file, or the copy in the cache."""
        store = self._store_of(entry)
        if hasattr(store, "local_path"):
            path = store.local_path(file)
            if file.size <= HASHED_ON_READ and sha256_file(path) != file.sha256:
                raise ValueError(f"{path} is not {file.path}: its sha256 is not the one the manifest pins.")
            return path
        cache = self._cache()
        if not cache.has(file):
            cache.root.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=cache.root, prefix=".fetch.") as scratch:
                cache.add(file, store.fetch(file, Path(scratch) / file.name))
        return cache.local_path(file)

    def tasks(self) -> list[TaskSpec]:
        """The task spec of every dataset, from the ``task.json`` files; no data file is fetched."""
        specs = []
        for entry in self.manifest.datasets:
            text = self._local(entry, entry.file(TASK_FILE)).read_text(encoding="utf-8")
            specs.append(TaskSpec.from_dict(json.loads(text)))
        return specs

    def task(self, name: str) -> Task:
        """The dataset ``name`` as a task; its pinned files are made local and checked, its rows are read later.

        Raises:
            KeyError: The release has no such dataset.
            ValueError: A file, or the task spec, is not the one the manifest pins.
        """
        entry = self.manifest.entry(name)
        paths = {ref.name: self._local(entry, ref) for ref in entry.files}
        missing = [file for file in PINNED_FILES if file not in paths]
        if missing:
            raise ValueError(f"release {self.manifest.release} pins no {missing} for {name}.")
        store = self._store_of(entry)
        storage = TaskStorage.of(
            data=paths["data.parquet"],
            rows=paths["rows.parquet"],
            task=paths["task.json"],
            container=paths["container.json"],
            about=store.about_path(name) if hasattr(store, "about_path") else None,
        )
        spec = storage.spec()
        if (spec.name, spec.uuid, spec.fit_key, spec.task_fp) != (entry.name, entry.uuid, entry.fit_key, entry.task_fp):
            raise ValueError(f"the task spec of {name} is not the build the release {self.manifest.release} pins.")
        return Task(spec=spec, ref=TaskRef(name=name, release=self.manifest.release), storage=storage)

    def mirror(self, store: str | Path | ReleaseStore, *, datasets: Iterable[str] | None = None) -> None:
        """Copy the release to another store: the manifest and the files it names, each checked as it is written.

        A dataset whose manifest entry names a store of its own stays there.

        Args:
            store: The store to copy to; a path is a folder store.
            datasets: Copy the files of these datasets only (a run copies the datasets it uses). The manifest,
                and the task spec and the descriptive metadata of every dataset, are copied either way, so the
                mirror is the same release and :meth:`tasks` and the catalog describe all of it. A source that
                is itself a mirror without the spec of a dataset passes on what it holds.

        Raises:
            TypeError: ``store`` cannot be written to.
            KeyError: The release has no dataset of ``datasets``.
        """
        target = as_store(store)
        if not (hasattr(target, "add") and hasattr(target, "add_manifest")):
            raise TypeError(f"{target!r} cannot be written to: mirror a release to a folder.")
        whole = None if datasets is None else {self.manifest.entry(name).name for name in datasets}
        for name in self.manifest.names:
            entry = self.manifest.entry(name)
            if entry.store is not None:
                continue
            copied = entry.files
            if whole is not None and name not in whole:
                source, spec = self._store_of(entry), entry.file(TASK_FILE)
                copied = [spec] if not hasattr(source, "has") or source.has(spec) else []
            for file in copied:
                if not target.has(file):
                    target.add(file, self._local(entry, file))
            about = self.store.about_path(name) if hasattr(self.store, "about_path") else None
            if about is not None and hasattr(target, "add_about"):
                target.add_about(name, about)
        target.add_manifest(self.manifest)

    def verify(self, datasets: Iterable[str] | None = None) -> None:
        """Hash every pinned file of ``datasets`` (default all) against the manifest.

        Raises:
            ValueError: A file's sha256 is not the pinned one. The message lists every such file.
        """
        wrong = []
        for name in self.manifest.names if datasets is None else list(datasets):
            entry = self.manifest.entry(name)
            wrong += [file.path for file in entry.files if sha256_file(self._local(entry, file)) != file.sha256]
        if wrong:
            raise ValueError(f"release {self.manifest.release}: not the pinned bytes: {wrong}.")


def get_release(
    release: str, *, store: str | Path | ReleaseStore | None = None, cache_dir: Path | str | None = None
) -> Release:
    """A release, read from a store.

    Args:
        release: The release's name, ``"TabArena-v0.2@2026.12.1"``.
        store: A store object, ``hf://<org>/<repo>``, or a folder (a mirror). ``None`` is the store
            ``DATA_FOUNDRY_RELEASE_STORE`` names, else the Hugging Face repo of the release's line; a dev release
            (:data:`~data_foundry.release.DEV_RELEASES`) is built on first use instead.
        cache_dir: Override the Data Foundry cache, where files from a store without local files are kept.

    Raises:
        ValueError: The store's manifest is the one of another release.
    """
    resolved = default_store(release) if store is None else as_store(store)
    manifest = resolved.manifest(release)
    if manifest.release != release:
        raise ValueError(f"{resolved!r} gave the manifest of {manifest.release!r} for {release!r}.")
    if manifest.commit is not None and hasattr(resolved, "pinned"):
        resolved = resolved.pinned(manifest.commit)
    return Release(manifest, resolved, cache_dir=cache_dir)


def build_release(
    release: str,
    sources: Iterable[TaskSource | CuratedContainer],
    store: FolderStore | Path | str,
    *,
    commit: str | None = None,
    revisions: dict[str, int] | None = None,
    seeds: dict[str, int] | None = None,
) -> Release:
    """Write a release into a folder store: the files of every task as blobs, then the manifest.

    Args:
        release: The release's name, ``<line>@<version>``.
        sources: The datasets: built containers, or task sources. Read one at a time, so a generator keeps one frame
            in memory.
        store: The folder store to write.
        commit: The Hugging Face commit the release's paths are read at, when it is published there.
        revisions: The display counter of a dataset by name; 1 where it names none.
        seeds: The root seed of a dataset by name. A dataset keeps the seed of its first release; one that has none
            gets :func:`~data_foundry.task.root_seed` of its name.

    Raises:
        ValueError: The store holds another release of this name.
    """
    target = store if isinstance(store, FolderStore) else FolderStore(Path(store))
    target.root.mkdir(parents=True, exist_ok=True)
    entries = []
    for item in sources:
        source = item if isinstance(item, TaskSource) else TaskSource.of(item)
        spec, rows = build_spec(
            source, revision=(revisions or {}).get(source.name, 1), seed=(seeds or {}).get(source.name)
        )
        with tempfile.TemporaryDirectory(dir=target.root, prefix=".build.") as scratch:
            folder = Path(scratch)
            write_task_folder(folder, source, spec, rows)
            files = tuple(FileRef.of(f"data/{spec.name}/{name}", folder / name) for name in PINNED_FILES)
            for file in files:
                target.add(file, folder / file.name)
            target.add_about(spec.name, folder / ABOUT_FILE)
        entries.append(
            ManifestEntry(
                name=spec.name,
                uuid=spec.uuid,
                revision=spec.revision,
                fit_key=spec.fit_key,
                task_fp=spec.task_fp,
                files=files,
            )
        )
    manifest = Manifest.build(release, entries, commit=commit)
    target.add_manifest(manifest)
    return Release(manifest, target)
