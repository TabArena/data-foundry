"""Releases: immutable sets of tasks, read the same from any store.

A release is one manifest (:class:`Manifest`): every dataset with its build id, its fingerprints and the sha256 of
its four pinned files. A :class:`ReleaseStore` holds manifests and files, and the reader checks every file against the
manifest, so a release gives the same bytes from Hugging Face, from a folder on a shared disk or from a worker's
local copy::

    import data_foundry

    release = data_foundry.get_release("TabArena-v0.2-dev-tiny-hub@2026.12.0-rc4")
    specs = release.tasks()                       # every task.json; no data file is read
    task = release.task("credit_g")               # this dataset's files; its rows load when a split asks for them
    release.mirror("/shared/tabarena-mirror")     # the manifest and the files, to a folder store

    mirror = data_foundry.get_release("TabArena-v0.2-dev-tiny-hub@2026.12.0-rc4", store="/shared/tabarena-mirror")

A worker reads the mirror of its run: ``DATA_FOUNDRY_RELEASE_STORE`` names the store a call without ``store`` reads,
and :func:`data_foundry.task.open_split` opens a task from a folder store without copying a file.

:func:`write_catalog` writes the tables a reader browses (datasets, splits, the history of builds and the diff
against the release before) from the task specs. No manifest pins them and no run reads them.
"""

from __future__ import annotations

from data_foundry.release._catalog import (
    CATALOG_FILES,
    CATALOG_FOLDER,
    datasets_table,
    history_table,
    release_diff,
    splits_table,
    write_catalog,
)
from data_foundry.release._dev import DEV_RELEASES, DevStore, build_dev_release, dev_release_name
from data_foundry.release._manifest import MANIFEST_VERSION, FileRef, Manifest, ManifestEntry, split_release
from data_foundry.release._release import Release, build_release, get_release
from data_foundry.release._store import RELEASE_STORE_ENV, FolderStore, HubStore, ReleaseStore, as_store

__all__ = [
    "CATALOG_FILES",
    "CATALOG_FOLDER",
    "DEV_RELEASES",
    "MANIFEST_VERSION",
    "RELEASE_STORE_ENV",
    "DevStore",
    "FileRef",
    "FolderStore",
    "HubStore",
    "Manifest",
    "ManifestEntry",
    "Release",
    "ReleaseStore",
    "as_store",
    "build_dev_release",
    "build_release",
    "datasets_table",
    "dev_release_name",
    "get_release",
    "history_table",
    "release_diff",
    "split_release",
    "splits_table",
    "write_catalog",
]
