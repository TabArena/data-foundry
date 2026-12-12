"""The labels and role columns of one outer split in one file, without a feature.

Scoring a stored prediction, scoring it with another metric and an error analysis read labels, weights, groups and
times of the rows of a split, and no feature. A :class:`SplitReference` holds these columns for both sides, so
none of that work needs the container. It is written once per split from a release (:meth:`Split.reference
<data_foundry.task.Split.reference>`), and it holds test labels: it belongs next to stored results, never in a run.
"""

from __future__ import annotations

import dataclasses
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Literal

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from data_foundry.curation_container import restore_categories, restore_dtypes, saved_dtypes
from data_foundry.task._data import (
    Predictions,
    RowScorer,
    Scores,
    TestIndex,
    TrainData,
    checked_rows,
    labels_hash,
    read_test_index,
    read_train,
    scorer_for,
)
from data_foundry.task._spec import TaskSpec, plain, scorer_columns
from data_foundry.utils.checksum import categorical_details

if TYPE_CHECKING:
    from data_foundry.task._spec import TaskInfo

REFERENCE_VERSION = 1
ROW_COLUMN, TEST_COLUMN = "__row__", "__test__"
"""The two columns a reference file adds to the task's own: the row position in the frame, and the side."""
META_KEY = b"data_foundry_reference"


def reference_columns(spec: TaskSpec) -> list[str]:
    """The columns a reference holds: the target, every role column and what the scorer reads."""
    named = [spec.info.target, *spec.info.column_roles.columns(), *scorer_columns(spec.info, spec.scoring)]
    return list(dict.fromkeys(named))


def scores_of(info: TaskInfo, score_fp: str, scorer: RowScorer, final: Predictions, raw: Predictions | None) -> Scores:
    """The scores of test predictions on the rows ``scorer`` is bound to."""
    error = scorer(final)
    return Scores(
        metric=info.metric.name,
        score_fp=score_fp,
        test_error=error,
        test_error_raw=error if raw is None else scorer(raw),
        val_error=None,
        n_test_units=scorer.n_units,
        test_labels_hash=labels_hash(scorer.rows[info.target]),
    )


@dataclass(frozen=True, eq=False)
class SplitReference:
    """The target, the role columns and the scorer's columns of one outer split, for both of its sides.

    Attributes:
        spec: The task's spec.
        repeat: The repeat of the split.
        fold: The fold of the split.
        rows: The columns of :func:`reference_columns` for the rows of both sides, indexed by row position in the
            frame, in ascending position. The train side is the side before any sampler.
        test: Per row of ``rows``, whether it is on the test side.
    """

    spec: TaskSpec
    repeat: int
    fold: int
    rows: pd.DataFrame = field(repr=False)
    test: np.ndarray = field(repr=False)

    def __post_init__(self) -> None:
        """One side flag per row, and rows in ascending position, each once."""
        if len(self.test) != len(self.rows) or not self.rows.index.is_monotonic_increasing:
            raise ValueError("a split reference holds its rows in ascending position, with one side flag per row.")
        if not self.rows.index.is_unique:
            raise ValueError("a split reference holds a row once: no row is on both sides.")

    def positions(self, side: Literal["train", "test"]) -> np.ndarray:
        """The rows of one side as ascending row positions in the frame; the train side before any sampler."""
        if side not in ("train", "test"):
            raise ValueError(f"side is train or test, not {side!r}.")
        return self.rows.index.to_numpy()[self.test if side == "test" else ~self.test]

    def labels(self, side: Literal["train", "test"]) -> pd.Series:
        """The labels of one side, indexed by row position."""
        return self.rows.loc[self.positions(side), self.spec.info.target]

    def train_rows(self, positions: np.ndarray | None = None) -> TrainData:
        """Rows of the train side as the data a method learned from, without a feature column.

        Args:
            positions: Row positions in the frame, as the row axis of a stored validation array names them.
                ``None`` takes the whole train side.

        Raises:
            ValueError: A position is not on the train side, or is named twice.
        """
        train = pd.Index(self.positions("train"))
        wanted = train if positions is None else pd.Index(np.sort(np.asarray(positions, dtype=np.int64)))
        if not wanted.is_unique or not wanted.isin(train).all():
            raise ValueError(f"the rows are not rows of the train side of {self!r}, each once.")
        held = self.rows.loc[wanted]
        data = read_train(self.spec.info, self.spec.scoring, lambda columns: held[[c for c in columns if c in held]])
        return dataclasses.replace(data, X=held[[]])

    def test_index(self) -> TestIndex:
        """The role keys of the test side for a sampler of test rows, as ``Split.test_index`` gives them."""
        held = self.rows.loc[self.positions("test")]
        return read_test_index(self.spec.info, self.spec.scoring, lambda columns: held[columns], held.index.to_numpy())

    def test_scorer(self, rows: np.ndarray | None = None) -> RowScorer:
        """The task metric bound to the test rows, or to the positions into the test side that ``rows`` names."""
        test = self.positions("test")
        picked = test if rows is None else test[checked_rows(rows, len(test), None, side="test")]
        return scorer_for(self.spec.info, self.spec.scoring, self.rows.loc[picked])

    def score(self, final: Predictions, *, raw: Predictions | None = None, rows: np.ndarray | None = None) -> Scores:
        """The scores of test predictions, as :meth:`Split.score <data_foundry.task.Split.score>` gives them."""
        return scores_of(self.spec.info, self.spec.fingerprints.score, self.test_scorer(rows), final, raw)

    def __repr__(self) -> str:
        return f"SplitReference({self.spec.name!r}, repeat={self.repeat}, fold={self.fold})"

    def write(self, path: str | Path) -> None:
        """Write the reference as one Parquet file; its metadata holds the spec, the dtypes and the category orders."""
        frame = self.rows.reset_index(drop=True)
        clash = sorted({ROW_COLUMN, TEST_COLUMN} & set(frame.columns))
        if clash:
            raise ValueError(f"{self.spec.name} has columns named {clash}, which a reference file adds itself.")
        meta = {
            "reference_version": REFERENCE_VERSION,
            "repeat": self.repeat,
            "fold": self.fold,
            "task": self.spec.to_dict(),
            "dtypes": saved_dtypes(frame),
            "categories": categorical_details(frame),
        }
        frame.insert(0, TEST_COLUMN, np.asarray(self.test, dtype=bool))
        frame.insert(0, ROW_COLUMN, self.rows.index.to_numpy(dtype=np.int64))
        table = pa.Table.from_pandas(frame, preserve_index=False)
        table = table.replace_schema_metadata({META_KEY: json.dumps(meta, ensure_ascii=False, default=plain).encode()})
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        pq.write_table(table, path, compression="zstd")

    @classmethod
    def read(cls, path: str | Path) -> SplitReference:
        """The reference :meth:`write` wrote.

        Raises:
            ValueError: The file is no reference of this layout version.
        """
        file = pq.ParquetFile(path)
        stored = (file.schema_arrow.metadata or {}).get(META_KEY)
        meta = json.loads(stored) if stored else {}
        if meta.get("reference_version") != REFERENCE_VERSION:
            raise ValueError(f"{path} is no split reference of version {REFERENCE_VERSION}.")
        frame = file.read().to_pandas()
        test = frame.pop(TEST_COLUMN).to_numpy(dtype=bool)
        frame.index = pd.Index(frame.pop(ROW_COLUMN).to_numpy(dtype=np.int64))
        frame = restore_dtypes(frame, meta["dtypes"])
        frame = restore_categories(frame, meta["categories"], Path(path).name)
        return cls(
            spec=TaskSpec.from_dict(meta["task"]), repeat=meta["repeat"], fold=meta["fold"], rows=frame, test=test
        )
