"""The files of one task and how its rows are read: only the columns and the rows a caller asks for.

A task is five files, the layout of a dataset folder ``data/<name>/`` of a release:

* ``data.parquet``: the frame, in row groups of :data:`ROW_GROUP_ROWS` rows;
* ``rows.parquet``: the row table, with one ``split_r*_f*`` column per outer split and, for a task with a row budget,
  one ``budget_r*_f*`` column per split that marks the default sample of its train side;
* ``task.json``: the task spec (:class:`~data_foundry.task.TaskSpec`), what a fit and the scorer read;
* ``container.json``: the build id, the fingerprints, the dtypes and category order that Parquet does not keep, and
  the sha256 of the three files above;
* ``about.json``: the descriptive metadata. No release pins it and no run reads it.

:class:`TaskStorage` names the files (a store of blobs names them by hash, so they need not share a folder) and reads
them. A read of some rows touches the row groups that hold them and decodes the columns asked for.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Any

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

from data_foundry._parquet import WIDE_FOOTER
from data_foundry.curation_container import restore_categories, restore_dtypes, saved_dtypes
from data_foundry.row_table import ROWS_FILE
from data_foundry.task._spec import TaskSpec, plain
from data_foundry.task._view import data_foundry_version
from data_foundry.utils.checksum import categorical_details, sha256_file

if TYPE_CHECKING:
    from data_foundry.task._build import TaskSource

DATA_FILE = "data.parquet"
TASK_FILE = "task.json"
CONTAINER_FILE = "container.json"
ABOUT_FILE = "about.json"

PINNED_FILES = (DATA_FILE, ROWS_FILE, TASK_FILE, CONTAINER_FILE)
"""The files of a task that a release manifest pins by sha256; ``about.json`` is not among them."""

ROW_GROUP_ROWS = 65_536
"""The rows of one row group of ``data.parquet``: small enough that a read of some rows skips most of a large file."""


def write_task_folder(folder: Path, source: TaskSource, spec: TaskSpec, rows: pd.DataFrame) -> None:
    """Write the five files of a task into the existing folder ``folder``.

    Args:
        folder: Where the files go.
        source: The frame and the descriptive metadata.
        spec: The task's spec (:func:`~data_foundry.task._build.build_spec` of ``source``).
        rows: The row table that came with ``spec``.
    """
    frame = source.dataset
    frame.to_parquet(folder / DATA_FILE, index=False, row_group_size=ROW_GROUP_ROWS)
    rows.to_parquet(folder / ROWS_FILE, index=False)
    _write_json(folder / TASK_FILE, spec.to_dict())
    container = {
        "uuid": spec.uuid,
        "name": spec.name,
        "format_version": source.format_version,
        "checksum": source.checksum,
        "n_rows": len(frame),
        "fingerprints": {**vars(spec.fingerprints), "fit_key": spec.fit_key, "task_fp": spec.task_fp},
        "dtypes": saved_dtypes(frame),
        "categories": categorical_details(frame),
        "data_files": [DATA_FILE],
        "sha256": {name: sha256_file(folder / name) for name in (DATA_FILE, ROWS_FILE, TASK_FILE)},
        "data_foundry_version": data_foundry_version(),
    }
    _write_json(folder / CONTAINER_FILE, container)
    _write_json(folder / ABOUT_FILE, source.about)


def _write_json(path: Path, data: dict[str, Any]) -> None:
    def default(value: Any) -> Any:
        converted = plain(value)
        return str(value) if converted is value else converted

    path.write_text(json.dumps(data, indent=1, ensure_ascii=False, default=default) + "\n", encoding="utf-8")


@dataclass(frozen=True)
class TaskStorage:
    """Where the files of one task are, and how they are read.

    Attributes:
        data: ``data.parquet``.
        rows: ``rows.parquet``.
        task: ``task.json``.
        container: ``container.json``.
        about: ``about.json``, or ``None`` when the task was opened without it.
        dtypes: The dtype of each column, from ``container.json``.
        categories: The categories of each categorical column, their order and ``ordered``, from ``container.json``.
    """

    data: Path
    rows: Path
    task: Path
    container: Path
    about: Path | None = None
    dtypes: dict[str, str] = field(default_factory=dict, repr=False)
    categories: dict[str, dict] = field(default_factory=dict, repr=False)

    @classmethod
    def of(cls, *, data: Path, rows: Path, task: Path, container: Path, about: Path | None = None) -> TaskStorage:
        """The storage of the named files; reads the dtypes and categories of ``container.json`` once."""
        stored = json.loads(Path(container).read_text(encoding="utf-8"))
        return cls(
            data=Path(data),
            rows=Path(rows),
            task=Path(task),
            container=Path(container),
            about=None if about is None else Path(about),
            dtypes=stored["dtypes"],
            categories=stored.get("categories") or {},
        )

    @classmethod
    def in_folder(cls, folder: Path | str) -> TaskStorage:
        """The storage of a task folder (:func:`write_task_folder`).

        Raises:
            FileNotFoundError: A pinned file is missing.
        """
        folder = Path(folder)
        missing = [name for name in PINNED_FILES if not (folder / name).is_file()]
        if missing:
            raise FileNotFoundError(f"{folder} is no task folder: it has no {missing}.")
        about = folder / ABOUT_FILE
        return cls.of(
            data=folder / DATA_FILE,
            rows=folder / ROWS_FILE,
            task=folder / TASK_FILE,
            container=folder / CONTAINER_FILE,
            about=about if about.is_file() else None,
        )

    def spec(self) -> TaskSpec:
        """The task spec, from ``task.json`` alone."""
        return TaskSpec.from_dict(json.loads(self.task.read_text(encoding="utf-8")))

    def read_about(self) -> dict[str, Any]:
        """The descriptive metadata; empty without an ``about.json``."""
        return {} if self.about is None else json.loads(self.about.read_text(encoding="utf-8"))

    def row_table(self, columns: list[str] | None = None) -> pd.DataFrame:
        """The row table, or some of its columns."""
        # read as one file: pandas 2 scans it as a dataset on threads that pyarrow 24 can abort on at exit
        return pq.ParquetFile(self.rows).read(columns=columns).to_pandas()

    def frame(self, columns: list[str] | None = None, rows: np.ndarray | None = None) -> pd.DataFrame:
        """Rows of the frame with the dtypes and categories the task was built with.

        Args:
            columns: The columns to read, in this order; every column when ``None``.
            rows: The row positions to read, in this order; every row when ``None``. Only the row groups that hold
                them are read.

        Returns:
            The frame, indexed by row position.

        Raises:
            IndexError: A position is outside the frame.
        """
        file = pq.ParquetFile(self.data, **WIDE_FOOTER)
        n_rows = file.metadata.num_rows
        if rows is None:
            table, index = file.read(columns=columns), pd.RangeIndex(n_rows)
        else:
            rows = np.asarray(rows, dtype=np.int64)
            if len(rows) and (rows.min() < 0 or rows.max() >= n_rows):
                raise IndexError(f"row positions outside the {n_rows:,} rows of {self.data.name}.")
            sizes = np.array([file.metadata.row_group(i).num_rows for i in range(file.num_row_groups)], dtype=np.int64)
            ends = np.cumsum(sizes)
            group_of = np.searchsorted(ends, rows, side="right")
            wanted = np.unique(group_of)
            start_in_table = np.zeros(len(sizes), dtype=np.int64)
            start_in_table[wanted] = np.cumsum(sizes[wanted]) - sizes[wanted]
            table = file.read_row_groups(wanted.tolist(), columns=columns)
            table = table.take(rows - (ends - sizes)[group_of] + start_in_table[group_of])
            index = pd.Index(rows)
        frame = table.to_pandas()
        if columns is not None:
            frame = frame[list(columns)]
        frame.index = index
        frame = restore_dtypes(frame, {c: d for c, d in self.dtypes.items() if c in frame.columns})
        return restore_categories(
            frame, {c: d for c, d in self.categories.items() if c in frame.columns}, CONTAINER_FILE
        )
