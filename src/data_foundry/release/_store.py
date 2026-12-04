"""Where a release is stored: one interface, a folder of blobs and Hugging Face behind it.

A :class:`ReleaseStore` gives a manifest and fetches a pinned file; the reader checks every file against the
manifest, so a release reads the same from any store, or fails. :class:`FolderStore` keeps each file as
``blobs/<sha256>`` and each manifest as ``releases/<line>/<version>.json``: blobs are never overwritten, and a release
only adds blobs. It is the form of a mirror on a shared disk and of the copy a worker stages. :class:`HubStore` reads
a Hugging Face dataset repo at the commit the manifest names.
"""

from __future__ import annotations

import os
import shutil
import tempfile
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Protocol, runtime_checkable

from data_foundry.release._manifest import FileRef, Manifest, split_release
from data_foundry.utils.checksum import sha256_file

RELEASE_STORE_ENV = "DATA_FOUNDRY_RELEASE_STORE"
"""The environment variable that names the store releases are read from when a call names none: on a worker, the
mirror of the run."""

HUB_ORGANISATION = "TabArena"
"""The Hugging Face organisation of the release repos: the line ``TabArena-v0.2`` is the repo
``TabArena/TabArena-v0.2``."""


@runtime_checkable
class ReleaseStore(Protocol):
    """A storage backend of releases: Hugging Face, a folder, an object store."""

    def manifest(self, release: str) -> Manifest:
        """The manifest of ``release``."""
        ...

    def fetch(self, file: FileRef, dest: Path) -> Path:
        """Write the pinned ``file`` to ``dest`` and return ``dest``; the caller checks its sha256."""
        ...


@dataclass(frozen=True)
class FolderStore:
    """A store in a folder: ``blobs/<sha256>`` for the files, ``releases/<line>/<version>.json`` for the manifests.

    Attributes:
        root: The folder.
    """

    root: Path

    def __post_init__(self) -> None:
        object.__setattr__(self, "root", Path(self.root).expanduser())

    def _manifest_file(self, release: str) -> Path:
        line, version = split_release(release)
        return self.root / "releases" / line / f"{version}.json"

    def manifest(self, release: str) -> Manifest:
        """The manifest of ``release``.

        Raises:
            FileNotFoundError: The folder holds no such release.
            ValueError: The manifest file names another release.
        """
        path = self._manifest_file(release)
        if not path.is_file():
            raise FileNotFoundError(f"{self.root} holds no release {release!r} ({path.relative_to(self.root)}).")
        manifest = Manifest.from_bytes(path.read_bytes())
        if manifest.release != release:
            raise ValueError(f"{path} is the manifest of {manifest.release!r}, not of {release!r}.")
        return manifest

    def has(self, file: FileRef) -> bool:
        """Whether the folder holds the blob of ``file``."""
        return (self.root / "blobs" / file.sha256).is_file()

    def local_path(self, file: FileRef) -> Path:
        """The blob of ``file`` where it is, for a reader on the same disk: nothing is copied.

        Raises:
            FileNotFoundError: The folder does not hold the blob.
            ValueError: The blob does not have the size the manifest states.
        """
        blob = self.root / "blobs" / file.sha256
        if not blob.is_file():
            raise FileNotFoundError(
                f"{self.root} does not hold {file.path} (blob {file.sha256[:12]}): a mirror holds the datasets that "
                "were copied to it."
            )
        if blob.stat().st_size != file.size:
            raise ValueError(f"{blob} has {blob.stat().st_size:,} bytes; the manifest states {file.size:,}.")
        return blob

    def fetch(self, file: FileRef, dest: Path) -> Path:
        """Copy the blob of ``file`` to ``dest``."""
        shutil.copyfile(self.local_path(file), dest)
        return dest

    def add(self, file: FileRef, src: Path) -> None:
        """Store ``src`` as the blob of ``file``; a blob that is there stays as it is.

        Raises:
            ValueError: The bytes of ``src`` do not have the sha256 of ``file``.
        """
        if self.has(file):
            return
        blobs = self.root / "blobs"
        blobs.mkdir(parents=True, exist_ok=True)
        handle, name = tempfile.mkstemp(dir=blobs, prefix=f".{file.sha256[:12]}.", suffix=".partial")
        os.close(handle)
        partial = Path(name)
        try:
            shutil.copyfile(src, partial)
            if sha256_file(partial) != file.sha256:
                raise ValueError(f"{src} is not {file.path}: its sha256 is not the one the manifest pins.")
            partial.replace(blobs / file.sha256)
        finally:
            partial.unlink(missing_ok=True)

    def add_manifest(self, manifest: Manifest) -> None:
        """Store the manifest file of a release.

        Raises:
            ValueError: The folder holds another manifest under the same release name; a release is immutable.
        """
        path = self._manifest_file(manifest.release)
        data = manifest.to_bytes()
        if path.is_file():
            if path.read_bytes() != data:
                raise ValueError(
                    f"{self.root} holds another release named {manifest.release!r}; a release is immutable, so new "
                    "content needs a new version."
                )
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        partial = path.with_name(f".{path.name}.{os.getpid()}.partial")
        partial.write_bytes(data)
        partial.replace(path)

    def about_path(self, name: str) -> Path | None:
        """The newest descriptive metadata of the dataset ``name``, or ``None``; no manifest pins it."""
        path = self.root / "about" / f"{name}.json"
        return path if path.is_file() else None

    def add_about(self, name: str, src: Path) -> None:
        """Store ``src`` as the descriptive metadata of ``name``, replacing an older one."""
        path = self.root / "about" / f"{name}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        partial = path.with_name(f".{path.name}.{os.getpid()}.partial")
        shutil.copyfile(src, partial)
        partial.replace(path)


@dataclass(frozen=True)
class HubStore:
    """A store in a Hugging Face dataset repo, in the layout of a release: ``releases/<version>.json`` and
    ``data/<name>/<file>``.

    Attributes:
        repo_id: The repo, ``TabArena/TabArena-v0.2``.
        revision: The revision files are read at. A manifest names a commit, and :meth:`pinned` gives the store that
            reads the pinned files at it: a tag can be moved, a commit cannot.
        repo_type: The repo type.
        cache_dir: The Hub cache to download into; the default of ``huggingface_hub`` when ``None``.
    """

    repo_id: str
    revision: str = "main"
    repo_type: str = "dataset"
    cache_dir: Path | None = None

    def _download(self, path: str) -> Path:
        try:
            from huggingface_hub import hf_hub_download  # noqa: PLC0415 - not imported until a file is fetched
        except ImportError as exc:
            raise ImportError("a Hugging Face store needs `huggingface_hub`: pip install huggingface_hub") from exc
        return Path(
            hf_hub_download(
                repo_id=self.repo_id,
                filename=path,
                revision=self.revision,
                repo_type=self.repo_type,
                cache_dir=None if self.cache_dir is None else str(self.cache_dir),
            )
        )

    def manifest(self, release: str) -> Manifest:
        """The manifest of ``release``, from ``releases/<version>.json`` at :attr:`revision`.

        Raises:
            ValueError: The file is the manifest of another release.
        """
        _line, version = split_release(release)
        manifest = Manifest.from_bytes(self._download(f"releases/{version}.json").read_bytes())
        if manifest.release != release:
            raise ValueError(f"{self.repo_id} holds the manifest of {manifest.release!r} as version {version}.")
        return manifest

    def fetch(self, file: FileRef, dest: Path) -> Path:
        """Download ``file`` at :attr:`revision` and copy it to ``dest``."""
        shutil.copyfile(self._download(file.path), dest)
        return dest

    def pinned(self, commit: str) -> HubStore:
        """This store reading at ``commit``."""
        return replace(self, revision=commit)


def as_store(store: str | Path | ReleaseStore) -> ReleaseStore:
    """A store from what a caller names: a store object, ``hf://<org>/<repo>[@<revision>]``, or a folder.

    Raises:
        NotImplementedError: An object store URL (``s3://``, ``r2://``, ``gs://``); mirror to a folder for now.
    """
    if not isinstance(store, (str, Path)):
        return store
    text = str(store)
    if text.startswith("hf://"):
        repo_id, _, revision = text.removeprefix("hf://").partition("@")
        return HubStore(repo_id=repo_id, revision=revision or "main")
    if "://" in text:
        raise NotImplementedError(
            f"no store for {text.split('://', 1)[0]}:// yet: a release is read from Hugging Face (hf://) or a folder."
        )
    return FolderStore(Path(text))


def default_store(release: str) -> ReleaseStore:
    """The store a release is read from when a call names none: the one :data:`RELEASE_STORE_ENV` names, else the
    builder of a dev release, else the Hugging Face repo of the release's line.
    """
    named = os.environ.get(RELEASE_STORE_ENV)
    if named:
        return as_store(named)
    from data_foundry.release._dev import DEV_RELEASES, DevStore  # noqa: PLC0415 - the dev store imports this module

    if release in DEV_RELEASES:
        return DevStore.default()
    line, _version = split_release(release)
    return HubStore(repo_id=f"{HUB_ORGANISATION}/{line}")
