"""The manifest of a release: one JSON file that pins every dataset by uuid, fingerprints and file hashes.

A manifest has one byte form (:meth:`Manifest.to_bytes`), and its sha256 is the identity of the release on every
storage backend. A reader refuses a manifest file in another form, so a mirror can only ever hold the same bytes.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from data_foundry.task._spec import checked_name
from data_foundry.utils.checksum import sha256_file

MANIFEST_VERSION = 1
"""The version of the manifest's layout; raised when a key changes meaning."""

_RELEASE = re.compile(r"(?P<line>[A-Za-z0-9][A-Za-z0-9._-]*)@(?P<version>[A-Za-z0-9][A-Za-z0-9._-]*)")
_SHA256 = re.compile(r"[0-9a-f]{64}")


def split_release(release: str) -> tuple[str, str]:
    """The protocol line and the version of a release name: ``"TabArena-v0.2@2026.12.1"`` gives
    ``("TabArena-v0.2", "2026.12.1")``.

    Raises:
        ValueError: The name is not ``<line>@<version>``.
    """
    match = _RELEASE.fullmatch(release or "")
    if match is None:
        raise ValueError(f"a release is named <line>@<version> (TabArena-v0.2@2026.12.1), not {release!r}.")
    return match.group("line"), match.group("version")


@dataclass(frozen=True)
class FileRef:
    """One pinned file of a release.

    Attributes:
        path: Its path in the layout of a release, ``data/<name>/data.parquet``.
        sha256: The sha256 of its bytes; a blob store names the file by it.
        size: Its size in bytes.
    """

    path: str
    sha256: str
    size: int

    def __post_init__(self) -> None:
        """A relative path of plain segments, a sha256 in hex and a size.

        A store names a blob by the sha256 and a file by the path, so a manifest from elsewhere cannot point a
        reader at another file of the machine.
        """
        segments = self.path.split("/") if isinstance(self.path, str) else [""]
        if any(s in ("", ".", "..") or "\\" in s for s in segments):
            raise ValueError(f"a pinned file has a relative path of plain segments, not {self.path!r}.")
        if not isinstance(self.sha256, str) or _SHA256.fullmatch(self.sha256) is None:
            raise ValueError(f"{self.path}: a sha256 is 64 lowercase hex characters, not {self.sha256!r}.")
        if not isinstance(self.size, int) or isinstance(self.size, bool) or self.size < 0:
            raise ValueError(f"{self.path}: a size is a number of bytes, not {self.size!r}.")

    @classmethod
    def of(cls, path: str, file: Path) -> FileRef:
        """The reference of the local ``file``, to be released under ``path``."""
        return cls(path=path, sha256=sha256_file(file), size=file.stat().st_size)

    @property
    def name(self) -> str:
        """The file's name without its folder: ``data.parquet``."""
        return self.path.rsplit("/", 1)[-1]


@dataclass(frozen=True)
class ManifestEntry:
    """One dataset of a release.

    Attributes:
        name: The dataset's name.
        uuid: The build id of the dataset.
        revision: The display counter of the dataset's releases.
        fit_key: The identity of everything a prediction depends on.
        task_fp: ``fit_key`` plus what only the scorer reads.
        files: The pinned files: the frame, the row table, ``task.json`` and ``container.json``.
        store: The store that holds the files, when it is not the release's own.
    """

    name: str
    uuid: str
    revision: int
    fit_key: str
    task_fp: str
    files: tuple[FileRef, ...]
    store: str | None = None

    def __post_init__(self) -> None:
        """A name that is one path segment (:func:`~data_foundry.task._spec.checked_name`)."""
        checked_name(self.name)

    def file(self, name: str) -> FileRef:
        """The pinned file called ``name`` (``task.json``).

        Raises:
            KeyError: The entry pins no such file.
        """
        for ref in self.files:
            if ref.name == name:
                return ref
        raise KeyError(f"{self.name} pins no file {name!r}; it pins {[f.name for f in self.files]}.")


@dataclass(frozen=True)
class Manifest:
    """An immutable release: every dataset with its identity and the hashes of its files.

    Attributes:
        release: The release's name, ``<line>@<version>``.
        datasets: The datasets, sorted by name.
        sha256: The sha256 of the manifest file (:meth:`to_bytes`): the identity of the release on every backend.
        commit: On Hugging Face, the commit at which the paths are read.
    """

    release: str
    datasets: tuple[ManifestEntry, ...]
    sha256: str
    commit: str | None = None

    @classmethod
    def build(cls, release: str, datasets: list[ManifestEntry], *, commit: str | None = None) -> Manifest:
        """The manifest of ``datasets`` under the name ``release``.

        Raises:
            ValueError: The release name is malformed, or a dataset is listed twice.
        """
        split_release(release)
        ordered = tuple(sorted(datasets, key=lambda entry: entry.name))
        names = [entry.name for entry in ordered]
        if len(set(names)) != len(names):
            raise ValueError(f"release {release}: a dataset is listed twice ({names}).")
        draft = cls(release=release, datasets=ordered, sha256="", commit=commit)
        return dataclasses.replace(draft, sha256=hashlib.sha256(draft.to_bytes()).hexdigest())

    def to_bytes(self) -> bytes:
        """The manifest file: the one byte form of this manifest."""
        data = {
            "manifest_version": MANIFEST_VERSION,
            "release": self.release,
            "commit": self.commit,
            "datasets": [dataclasses.asdict(entry) for entry in self.datasets],
        }
        return (json.dumps(data, indent=1, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")

    @classmethod
    def from_bytes(cls, data: bytes) -> Manifest:
        """The manifest of a manifest file.

        Raises:
            ValueError: The file has another layout version, is not in the byte form of :meth:`to_bytes`, or names
                a dataset, a path or a sha256 that is none.
        """
        parsed: dict[str, Any] = json.loads(data)
        if parsed.get("manifest_version") != MANIFEST_VERSION:
            raise ValueError(
                f"manifest version {parsed.get('manifest_version')!r}; this Data Foundry reads {MANIFEST_VERSION}."
            )
        entries = [
            ManifestEntry(**{**entry, "files": tuple(FileRef(**ref) for ref in entry["files"])})
            for entry in parsed["datasets"]
        ]
        manifest = cls.build(parsed["release"], entries, commit=parsed.get("commit"))
        if manifest.to_bytes() != data:
            raise ValueError(f"the manifest of {manifest.release} is not in its byte form: written by another tool?")
        return manifest

    @property
    def names(self) -> list[str]:
        """The names of the datasets, sorted."""
        return [entry.name for entry in self.datasets]

    def entry(self, name: str) -> ManifestEntry:
        """The dataset called ``name``.

        Raises:
            KeyError: The release has no such dataset.
        """
        for entry in self.datasets:
            if entry.name == name:
                return entry
        raise KeyError(f"release {self.release} has no dataset {name!r}; it has {self.names}.")
