"""Sources that resolve a :class:`CollectionEntry` to a local directory of files.

A :class:`DataSource` is the place a collection's containers actually live —
e.g. a Hugging Face dataset repo, an S3 bucket, or a directory you already
have on disk. The collection asks the source to ``fetch`` an entry; the source
returns a local path that :meth:`CuratedContainer.load` can read.

Two sources ship with the package: :class:`HuggingFaceSource` (download from
a Hub dataset repo) and :class:`LocalWarehouseSource` (point at a directory
that already mirrors the warehouse layout). The abstraction is designed so
additional sources (URL/S3/etc.) can slot in without touching the rest of
the package.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import tempfile
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from data_foundry.row_table import ROWS_FILE, SPLITS_TABLE_TYPE

if TYPE_CHECKING:
    from data_foundry.collections._core import CollectionEntry

DATA_FOUNDRY_CACHE_ENV = "DATA_FOUNDRY_CACHE"
"""Environment variable users can set to override the default cache directory."""

DEFAULT_CACHE_DIR = Path.home() / ".cache" / "data_foundry"
"""Default cache directory (used when no env var or explicit ``cache_dir`` is given)."""

CORE_FILES = ("dataset.parquet", "dtypes.json", "container_metadata.json")
CORE_METADATA = ("dataset_metadata", "task_metadata", "experiment_metadata")


def has_core_files(path: Path) -> bool:
    """Whether ``path`` holds a complete container: the frame, its dtypes, the container metadata and the three
    ``<name>.<type>.json`` metadata files (an interrupted download leaves some out).
    """
    if not path.is_dir() or not all((path / name).is_file() for name in CORE_FILES):
        return False
    if (path / f"experiment_metadata.{SPLITS_TABLE_TYPE}.json").is_file() and not (path / ROWS_FILE).is_file():
        return False  # the splits are in the row table
    return all(any(path.glob(f"{name}.*.json")) for name in CORE_METADATA)


def _resolve_base_cache_dir(cache_dir: Path | str | None) -> Path:
    """Resolve the cache root without creating it (no per-collection suffix)."""
    if cache_dir is None:
        env_value = os.environ.get(DATA_FOUNDRY_CACHE_ENV)
        cache_dir = Path(env_value) if env_value else DEFAULT_CACHE_DIR
    return Path(cache_dir).expanduser()


def resolve_cache_dir(
    cache_dir: Path | str | None,
    *,
    collection_name: str | None = None,
) -> Path:
    """Resolve the cache directory for a fetch.

    Precedence: explicit ``cache_dir`` argument > ``$DATA_FOUNDRY_CACHE``
    > :data:`DEFAULT_CACHE_DIR`. When ``collection_name`` is given, a
    per-collection subdirectory is appended so different collections don't
    share an HF snapshot cache.
    """
    cache_dir = _resolve_base_cache_dir(cache_dir)
    if collection_name is not None:
        cache_dir = cache_dir / collection_name
    cache_dir.mkdir(parents=True, exist_ok=True)
    return cache_dir


def clear_cache(
    cache_dir: Path | str | None = None,
    *,
    collection_name: str | None = None,
) -> Path:
    """Delete the data_foundry cache directory.

    Resolves the cache root the same way as :func:`resolve_cache_dir`. When
    ``collection_name`` is given, only that collection's subdirectory is
    removed; otherwise the entire cache root is removed. Missing paths are a
    no-op (the path is still returned so callers can log it).
    """
    base = _resolve_base_cache_dir(cache_dir)
    target = base / collection_name if collection_name is not None else base
    if target.exists():
        shutil.rmtree(target)
    return target


class DataSource:
    """Base class for collection data sources.

    A source knows where a collection's containers physically live and how to
    materialize one of them on the local filesystem (downloading on first
    access, returning the cached copy on subsequent calls).

    Subclasses must implement :meth:`fetch`.
    """

    def fetch(
        self,
        entry: CollectionEntry,
        cache_dir: Path,
        *,
        force_download: bool = False,
    ) -> Path:
        """Return a local directory holding the curated container files for ``entry``.

        Implementations are expected to be idempotent — repeated calls with the
        same ``entry`` and ``cache_dir`` should reuse cached files. When
        ``force_download`` is ``True``, cached files must be bypassed and the
        source re-fetched from its origin.
        """
        raise NotImplementedError

    def fetch_all(
        self,
        entries: Sequence[CollectionEntry],
        cache_dir: Path,
        *,
        force_download: bool = False,
    ) -> list[Path]:
        """Materialize many entries and return their paths in input order.

        Default implementation loops :meth:`fetch`. Subclasses can override to
        batch the underlying transport (e.g. a single ``snapshot_download``
        call covering every entry) when their backend supports it.
        """
        return [self.fetch(e, cache_dir, force_download=force_download) for e in entries]


@dataclass(frozen=True)
class LocalWarehouseSource(DataSource):
    """Source backed by a pre-populated local warehouse directory.

    Use this when the curated containers already live on disk in the standard
    warehouse layout (``<base_dir>/<unique_name>/[versions/]<uuid>/``) and no
    download is required — e.g. a shared filesystem on a compute cluster, or a
    locally-curated set of containers that has not been published to the Hub.

    ``fetch`` is a no-op pointer lookup: it returns the entry's path under
    ``base_dir`` (and validates that the directory exists). ``cache_dir`` and
    ``force_download`` are ignored because nothing is cached or downloaded.
    """

    base_dir: Path
    """Root of the local warehouse — the directory that contains
    ``<unique_name>/`` subfolders."""

    def fetch(
        self,
        entry: CollectionEntry,
        cache_dir: Path,  # noqa: ARG002 — kept to match DataSource interface
        *,
        force_download: bool = False,  # noqa: ARG002 — same reason
    ) -> Path:
        """Return the on-disk path for ``entry`` under :attr:`base_dir`.

        Raises ``FileNotFoundError`` if the container directory is missing.
        ``cache_dir`` and ``force_download`` are ignored.
        """
        path = entry.local_path(self.base_dir)
        if not has_core_files(path):
            raise FileNotFoundError(
                f"No complete curated container at {path}. Expected a directory "
                f"matching entry {entry.relative_path.as_posix()!r} under the "
                f"local warehouse {self.base_dir!s}, with {', '.join(CORE_FILES)} and the three metadata files.",
            )
        return path


@dataclass(frozen=True)
class HuggingFaceSource(DataSource):
    """Source backed by a Hugging Face Hub dataset repository.

    The repo is expected to mirror the on-disk warehouse layout, i.e. each
    container lives at ``<unique_name>/<uuid>/`` or
    ``<unique_name>/versions/<uuid>/`` from the repo root.

    Requires the optional :mod:`huggingface_hub` dependency.
    """

    repo_id: str
    """Hub repository ID, e.g. ``"TabArena/BeyondArena"``."""
    revision: str | None = None
    """Optional pinned revision (branch, tag, or commit) of the dataset repo."""
    repo_type: str = "dataset"
    """The HF repo type; almost always ``"dataset"``."""

    def fetch(
        self,
        entry: CollectionEntry,
        cache_dir: Path,
        *,
        force_download: bool = False,
    ) -> Path:
        """Download only the files for ``entry`` (if not already cached) and return its directory.

        Checks the local HF cache first and returns the existing path without
        importing :mod:`huggingface_hub` when the files are already present.
        The dependency is only required on a cache miss. Pass
        ``force_download=True`` to skip the cache and re-fetch from the Hub.
        """
        relative = entry.relative_path.as_posix()

        if not force_download:
            cached = self._find_cached(cache_dir, relative)
            if cached is not None:
                return cached

        try:
            from huggingface_hub import snapshot_download  # noqa: PLC0415 - not imported on a warm cache
        except ImportError as exc:
            raise ImportError(
                "HuggingFaceSource requires the `huggingface_hub` package. Install with: pip install huggingface_hub",
            ) from exc

        snapshot_path = snapshot_download(
            repo_id=self.repo_id,
            repo_type=self.repo_type,
            revision=self.revision,
            cache_dir=str(cache_dir),
            allow_patterns=[f"{relative}/*"],
            force_download=force_download,
        )
        return Path(snapshot_path) / relative

    def fetch_all(
        self,
        entries: Sequence[CollectionEntry],
        cache_dir: Path,
        *,
        force_download: bool = False,
    ) -> list[Path]:
        """Batch-download every entry with a single ``snapshot_download`` call.

        Short-circuits without importing :mod:`huggingface_hub` when every
        entry is already cached and ``force_download`` is ``False``. On any
        miss, issues one HF call with ``allow_patterns`` covering each entry —
        much faster than per-entry calls because the Hub indices are fetched
        only once.
        """
        relatives = [e.relative_path.as_posix() for e in entries]

        if not force_download:
            cached = [self._find_cached(cache_dir, r) for r in relatives]
            if all(c is not None for c in cached):
                return [c for c in cached if c is not None]

        try:
            from huggingface_hub import snapshot_download  # noqa: PLC0415 - not imported on a warm cache
        except ImportError as exc:
            raise ImportError(
                "HuggingFaceSource requires the `huggingface_hub` package. Install with: pip install huggingface_hub",
            ) from exc

        snapshot_path = snapshot_download(
            repo_id=self.repo_id,
            repo_type=self.repo_type,
            revision=self.revision,
            cache_dir=str(cache_dir),
            allow_patterns=[f"{r}/*" for r in relatives],
            force_download=force_download,
        )
        return [Path(snapshot_path) / r for r in relatives]

    def _find_cached(self, cache_dir: Path, relative: str) -> Path | None:  # noqa: PLR0911
        """Return the cached container directory if present, else ``None``.

        Mirrors the on-disk layout used by ``huggingface_hub``:
        ``<cache_dir>/<repo_type>s--<org>--<name>/snapshots/<sha>/<relative>``,
        with branch/tag names resolved via the sibling ``refs/`` directory. Without a pinned revision it reads the
        snapshot ``refs/main`` points at; only a cache without that ref falls back to the first snapshot that holds
        the entry.
        """
        repo_folder = f"{self.repo_type}s--{self.repo_id.replace('/', '--')}"
        repo_root = Path(cache_dir) / repo_folder
        snapshots_dir = repo_root / "snapshots"
        if not snapshots_dir.is_dir():
            return None

        if self.revision is not None:
            direct = snapshots_dir / self.revision / relative
            if has_core_files(direct):
                return direct
            ref_file = repo_root / "refs" / self.revision
            if ref_file.is_file():
                sha = ref_file.read_text().strip()
                candidate = snapshots_dir / sha / relative
                if has_core_files(candidate):
                    return candidate
            return None

        main_ref = repo_root / "refs" / "main"  # no pinned revision: what a download would fetch
        if main_ref.is_file():
            candidate = snapshots_dir / main_ref.read_text().strip() / relative
            return candidate if has_core_files(candidate) else None
        for snapshot in sorted(snapshots_dir.iterdir()):  # a cache without the ref
            candidate = snapshot / relative
            if has_core_files(candidate):
                return candidate
        return None


@dataclass(frozen=True)
class HubLayoutSource(DataSource):
    """Source backed by a Hub dataset repo in the TabArena-v0.2 layout: one folder ``data/<name>/`` per dataset.

    The folder holds ``data.parquet`` (or shards ``data-00000-of-0000N.parquet``), ``rows.parquet``, ``task.json``
    (the three metadata objects and the benchmark task) and ``container.json`` (uuid, checksum, format version, dtypes,
    category order, the data files and their sha256). :meth:`fetch` downloads the folder at the commit
    :attr:`revision` and rebuilds a checked container folder that :meth:`CuratedContainer.load` reads, under
    ``<cache_dir>/hub_layout/<revision>/<name>/<uuid>/``. A later call finds the rebuilt folder and returns it without
    importing :mod:`huggingface_hub`.
    """

    repo_id: str
    """Hub repository ID, e.g. ``"TabArena/TabArena-v0.2-dev"``."""
    revision: str
    """The full commit sha the files are read from; a download that resolves to another commit is an error."""
    repo_type: str = "dataset"
    """The HF repo type; almost always ``"dataset"``."""

    def fetch(
        self,
        entry: CollectionEntry,
        cache_dir: Path,
        *,
        force_download: bool = False,
    ) -> Path:
        """Return the rebuilt container folder of ``entry``, downloading and rebuilding it on a cache miss.

        ``force_download`` downloads the files again and replaces the rebuilt folder.

        Raises:
            FileNotFoundError: The repo has no ``data/<name>/`` at :attr:`revision`.
            ValueError: The download resolved to another commit than :attr:`revision`, or the folder fails a check of
                :func:`rebuild_hub_layout_folder`.
        """
        target = Path(cache_dir) / "hub_layout" / self.revision / entry.relative_path
        if not force_download and has_core_files(target):
            return target
        try:
            from huggingface_hub import snapshot_download  # noqa: PLC0415 - not imported on a warm cache
        except ImportError as exc:
            raise ImportError(
                "HubLayoutSource requires the `huggingface_hub` package. Install with: pip install huggingface_hub",
            ) from exc
        folder = f"data/{entry.dataset_name}"
        snapshot = Path(
            snapshot_download(
                repo_id=self.repo_id,
                repo_type=self.repo_type,
                revision=self.revision,
                cache_dir=str(Path(cache_dir) / "hub"),
                allow_patterns=[f"{folder}/*"],
                force_download=force_download,
            ),
        )
        if snapshot.name != self.revision:  # the Hub cache names a snapshot folder by its commit
            msg = f"`{self.repo_id}@{self.revision}` resolved to the commit {snapshot.name}; pin the full commit sha."
            raise ValueError(msg)
        if not (snapshot / folder).is_dir():
            msg = f"`{folder}/` not in `{self.repo_id}@{self.revision}`."
            raise FileNotFoundError(msg)
        return rebuild_hub_layout_folder(snapshot / folder, target, expected_uuid=entry.uuid, replace=force_download)


def _sha256(path: Path) -> str:
    """The hex sha256 of the file at ``path``, read in 1 MiB chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


_CONTAINER_METADATA_KEYS = ("uuid", "checksum", "version_comment", "test_dataset_checksum", "format_version")
"""The ``container_metadata.json`` keys :meth:`CuratedContainer.load` reads, copied from ``container.json``."""


def rebuild_hub_layout_folder(src: Path, dst: Path, *, expected_uuid: str, replace: bool = False) -> Path:
    """Write a container folder at ``dst`` from a hub-layout dataset folder ``src`` and return ``dst``.

    Each file listed in the ``sha256`` map of ``container.json`` must match its hash. The folder is written to a
    temporary folder next to ``dst`` (:func:`_write_container_folder`), loaded and verified against its checksum, then
    renamed into place, so readers never see a partial container. When several processes rebuild the same ``dst`` at
    once, the first rename wins and the others return its folder. An existing ``dst`` is only removed when ``replace``
    is true.

    Raises:
        ValueError: The uuid in ``container.json`` is not ``expected_uuid``, a file's sha256 differs from
            ``container.json``, or the rebuilt container does not verify.
    """
    from data_foundry.curation_container import CuratedContainer  # noqa: PLC0415 - only on a cache miss

    container = json.loads((src / "container.json").read_text())
    if container["uuid"] != expected_uuid:
        msg = f"{src}: holds the container {container['uuid']}, not the pinned {expected_uuid}."
        raise ValueError(msg)
    for name, expected in container.get("sha256", {}).items():
        if _sha256(src / name) != expected:
            msg = f"{src / name}: its sha256 is not the one container.json records."
            raise ValueError(msg)
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(dir=dst.parent, prefix=f".{dst.name}.", suffix=".partial"))
    try:
        _write_container_folder(src, tmp, container)
        if not CuratedContainer.load(tmp).verify():
            msg = f"{src}: the rebuilt container does not match its checksum {container['checksum']}."
            raise ValueError(msg)
        if replace:
            shutil.rmtree(dst, ignore_errors=True)
        try:
            tmp.rename(dst)
        except OSError:
            if not has_core_files(dst):  # not another process's finished rebuild
                raise
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return dst


def _write_container_folder(src: Path, folder: Path, container: dict) -> None:
    """Write the container files of the hub-layout folder ``src`` into the empty ``folder``.

    The frame gets its dtypes and category order back from ``container`` (the parsed ``container.json``); the three
    metadata files and ``benchmark_task.json`` come from ``task.json``; ``rows.parquet`` is copied; the
    ``container_metadata.json`` keys :meth:`CuratedContainer.load` reads are copied from ``container``.
    """
    import pandas as pd  # noqa: PLC0415 - only on a cache miss

    from data_foundry.curation_container import CuratedContainer  # noqa: PLC0415 - only on a cache miss
    from data_foundry.task import BENCHMARK_TASK_FILE  # noqa: PLC0415 - only on a cache miss

    (folder / "dtypes.json").write_text(json.dumps(container["dtypes"]))
    if container["categories"]:
        (folder / "categories.json").write_text(json.dumps(container["categories"]))
    frames = [pd.read_parquet(src / name) for name in container["data_files"]]
    df = pd.concat(frames, ignore_index=True) if len(frames) > 1 else frames[0]
    df = CuratedContainer._restore_dtypes(df, folder / "dtypes.json")
    df = CuratedContainer._restore_categories(df, folder / "categories.json")
    df.to_parquet(folder / "dataset.parquet", index=False)
    task = json.loads((src / "task.json").read_text())
    for key in CORE_METADATA:
        meta = task[key]
        (folder / f"{key}.{meta['type_adapter_id']}.json").write_text(json.dumps(meta, indent=2))
    if "benchmark_task" in task:
        (folder / BENCHMARK_TASK_FILE).write_text(json.dumps(task["benchmark_task"], indent=2))
    shutil.copyfile(src / ROWS_FILE, folder / ROWS_FILE)
    metadata = {k: container[k] for k in _CONTAINER_METADATA_KEYS if k in container}
    (folder / "container_metadata.json").write_text(json.dumps(metadata, indent=2))


@dataclass(frozen=True)
class EntryRoutedSource(DataSource):
    """Source that sends each entry to the source named for it, by the entry's own dataset name."""

    routes: Mapping[str, DataSource]
    """Dataset name (:attr:`CollectionEntry.dataset_name`) -> the source that fetches it."""

    def __hash__(self) -> int:
        """Hash the routes as a set of pairs, so a collection holding this source is hashable."""
        return hash(frozenset(self.routes.items()))

    def fetch(
        self,
        entry: CollectionEntry,
        cache_dir: Path,
        *,
        force_download: bool = False,
    ) -> Path:
        """Fetch ``entry`` through its route.

        Raises:
            KeyError: No route for the entry's dataset name.
        """
        try:
            source = self.routes[entry.dataset_name]
        except KeyError:
            msg = f"No source routed for {entry.dataset_name!r}."
            raise KeyError(msg) from None
        return source.fetch(entry, cache_dir, force_download=force_download)
