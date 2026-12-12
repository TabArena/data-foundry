"""The dev registry as releases: the TabArena v0.2 development collections in the layout a release has.

The Hub repo of the dev registry holds each dataset as a container (``task.json`` with the three metadata objects),
at a pinned commit that cannot change. A dev release is therefore built on this machine: each container is read
through :func:`data_foundry.collections.get_dev_collection`, which checks it against the pinned commit, and written as
a task into a folder store. The fingerprints of a dataset are the same on every machine; the sha256 of the files and
of the manifest follow the local Parquet writer, so a run pins the release it built by mirroring that store.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from data_foundry.release._release import Release, build_release
from data_foundry.release._store import FolderStore
from data_foundry.task import TaskSource

if TYPE_CHECKING:
    from collections.abc import Iterator

    from data_foundry.release._manifest import Manifest

DEV_RELEASE_FOLDER = "dev_releases"
"""The folder of the Data Foundry cache that holds the dev releases built on this machine."""


def _dev_releases() -> dict[str, tuple[str, bool]]:
    from data_foundry.collections._dev import TABARENA_V0PT2_DEV_TAG  # noqa: PLC0415 - one source for the tag

    releases = {}
    for collection in ("TabArena-v0.2-dev-tiny", "TabArena-v0.2-dev"):
        releases[f"{collection}@{TABARENA_V0PT2_DEV_TAG}"] = (collection, False)
        releases[f"{collection}-hub@{TABARENA_V0PT2_DEV_TAG}"] = (collection, True)
    return releases


DEV_RELEASES: dict[str, tuple[str, bool]] = _dev_releases()
"""The dev releases: each name with its dev collection and whether the local-only datasets are left out. The lines
ending in ``-hub`` hold the datasets of the Hub repo only, for a machine without the local warehouse; they have their
own names because one release name is one set of datasets."""


def dev_release_name(collection: str = "TabArena-v0.2-dev-tiny", *, hub_only: bool = False) -> str:
    """The name of the dev release of a dev collection.

    Raises:
        KeyError: No dev release is built from ``collection``.
    """
    for release, built_from in DEV_RELEASES.items():
        if built_from == (collection, hub_only):
            return release
    raise KeyError(f"no dev release of {collection!r}; the dev releases are {sorted(DEV_RELEASES)}.")


def build_dev_release(release: str, store: FolderStore | Path | str | None = None) -> Release:
    """Build a dev release into a folder store and return it.

    Args:
        release: A name of :data:`DEV_RELEASES`.
        store: The folder store to write; the default dev store (``<cache>/dev_releases``) when ``None``.

    Raises:
        KeyError: ``release`` is no dev release.
    """
    from data_foundry.collections import get_dev_collection  # noqa: PLC0415 - only when a dev release is built

    if release not in DEV_RELEASES:
        raise KeyError(f"{release!r} is no dev release; the dev releases are {sorted(DEV_RELEASES)}.")
    name, hub_only = DEV_RELEASES[release]
    collection = get_dev_collection(name, hub_only=hub_only)

    def sources() -> Iterator[TaskSource]:
        for entry in collection:
            yield TaskSource.of(collection.get_dataset(entry.dataset_name))

    return build_release(release, sources(), DevStore.default() if store is None else store)


@dataclass(frozen=True)
class DevStore(FolderStore):
    """A folder store that builds a dev release the first time its manifest is read."""

    @classmethod
    def default(cls) -> DevStore:
        """The dev store of this machine: ``<cache>/dev_releases``."""
        from data_foundry.collections import resolve_cache_dir  # noqa: PLC0415 - only for the default dev store

        return cls(resolve_cache_dir(None) / DEV_RELEASE_FOLDER)

    def manifest(self, release: str) -> Manifest:
        """The manifest of ``release``; a dev release that is not in the folder yet is built first."""
        if release in DEV_RELEASES and not self._manifest_file(release).is_file():
            build_dev_release(release, self)
        return super().manifest(release)
