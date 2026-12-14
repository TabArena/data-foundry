"""A curated container: the frame, its metadata and its splits, saved and loaded as files; and the helpers that
say which columns are model inputs (``feature_columns``), split columns, weights and special features.
"""

from __future__ import annotations

import dataclasses
import hashlib
import json
import logging
import os
import shutil
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any, ClassVar

import pandas as pd
from pandas.api.types import is_datetime64_any_dtype
from pydantic import TypeAdapter
from uuid6 import uuid7

from data_foundry._parquet import WIDE_FOOTER
from data_foundry.row_table import (
    ROWS_FILE,
    SPLITS_TABLE_TYPE,
    inline_metadata,
    row_table_length,
    splits_to_row_table,
    table_metadata,
)
from data_foundry.schema import (
    DatasetMetadataV2,
    Grouping,
    MultilineStr,
    PredictiveMLSplitsMetadata,
    PredictiveMLTaskMetadataV2,
    SpecialFeature,
    UnitWeight,
    as_column_list,
    resolve_warehouse_dir,
)
from data_foundry.utils.checksum import (
    CHECKSUM_VERSION,
    categorical_details,
    checksum_version,
    encode_dataset,
    encode_dataset_v2,
    encode_pydantic_metadata,
    omit_unset_fields,
)
from data_foundry.utils.dtypes import is_str_dtype
from data_foundry.v1 import DatasetMetadata, PredictiveMLTaskMetadata

if TYPE_CHECKING:
    from data_foundry.task import BenchmarkTask

logger = logging.getLogger(__name__)

MetadataRegistry = {
    DatasetMetadata.type_adapter_id: DatasetMetadata,
    DatasetMetadataV2.type_adapter_id: DatasetMetadataV2,
    PredictiveMLTaskMetadata.type_adapter_id: PredictiveMLTaskMetadata,
    PredictiveMLTaskMetadataV2.type_adapter_id: PredictiveMLTaskMetadataV2,
    PredictiveMLSplitsMetadata.type_adapter_id: PredictiveMLSplitsMetadata,
}
FORMAT_VERSIONS = {
    PredictiveMLTaskMetadata.type_adapter_id: 1,
    PredictiveMLTaskMetadataV2.type_adapter_id: 2,
}
"""The container format of each task metadata class: 1 for the v1 notebooks (and the shipped BeyondArena
containers), 2 for the v2 definitions (:mod:`data_foundry.definition`)."""
NoIndentMetadata = [
    PredictiveMLSplitsMetadata.type_adapter_id,
]


def non_feature_columns(task: Any) -> set[str]:
    """The columns of a task that are never model inputs: the target, the group column(s) and, in format 2, the
    scoring columns (:class:`~data_foundry.schema.ScoringColumn`: metric inputs, the training weight among them), the
    unit of a unit weight (:class:`~data_foundry.schema.UnitWeight`) and a time that dates the label, the task's
    ``time_on`` or the order inside a group (``time_of="label"``: the actor does not hold it at the prediction point).

    The one place that decides what a model may read: :func:`feature_columns` and the probes call it.
    """
    excluded = {task.target_column_name, *as_column_list(task.group_on)}
    excluded.update(c.column for c in getattr(task, "scoring_columns", None) or ())
    excluded.update(as_column_list(getattr(task, "sample_weight", None)))
    unit = getattr(task, "unit_weight", None)
    if unit is not None:
        excluded.add(unit.unit)
    if task.time_on is not None and getattr(task, "time_of", None) == "label":
        excluded.add(task.time_on)
    grouping = getattr(task, "grouping", None)
    if grouping is not None and grouping.time_on is not None and getattr(grouping, "time_of", None) == "label":
        excluded.add(grouping.time_on)
    return excluded


def feature_columns(container: CuratedContainer) -> list[str]:
    """The model's input columns, in frame order: every column but the :func:`non_feature_columns` (the target, the
    group, scoring and unit columns, and a time column that dates the label).

    ``X = container.dataset[feature_columns(container)]``. A model that picks its settings on an inner validation
    split cuts that split on the :func:`split_columns`, read from the same rows, before it fits on these.
    """
    excluded = non_feature_columns(container.task_metadata)
    return [c for c in container.dataset.columns if c not in excluded]


def split_columns(container: CuratedContainer) -> list[str]:
    """The columns an inner validation split reads, in frame order: the group column(s) of a grouped task (whole
    groups on one side), the time column of a temporal task (the newest training rows held out), the order inside a
    group and its prediction point (``grouping.time_on``, ``grouping.prediction_time``) when set, and the unit of a
    unit weight (``unit_weight.unit``: a unit's rows stay on one side, as the score counts each unit once).

    Read them to cut the folds, never as inputs unless :func:`feature_columns` lists them too (a time column of the
    prediction point is both; a group column or a time column that dates the label is only this)::

        X, S = container.dataset[feature_columns(container)], container.dataset[split_columns(container)]
        # folds from S.iloc[train_idx]; the model fits on X.iloc[train_idx] only
    """
    task = container.task_metadata
    wanted = {*as_column_list(task.group_on), *as_column_list(task.time_on)}
    grouping = getattr(task, "grouping", None)
    if grouping is not None:
        wanted.update(c for c in (grouping.time_on, grouping.prediction_time) if c is not None)
    unit = getattr(task, "unit_weight", None)
    if unit is not None:
        wanted.add(unit.unit)
    return [c for c in container.dataset.columns if c in wanted]


def sample_weight(container: CuratedContainer) -> str | None:
    """The task's training weight column, or ``None``: fit every model with it as each row's weight, never as a
    feature (it is a scoring column, so :func:`feature_columns` leaves it out). Usually it is also the metric's row
    weight, so the scorer weights the test rows alike; a weight for training alone (MET-16), its scoring column used
    by ``"training"``, is read by the fit only.

    ``model.fit(X, y, sample_weight=container.dataset[col].iloc[train_idx])`` with
    ``col = sample_weight(container)``; a format-1 container has none.
    """
    return getattr(container.task_metadata, "sample_weight", None)


def unit_weight(container: CuratedContainer) -> UnitWeight | None:
    """The task's unit weight, or ``None``: a score that counts each unit once (MET-17), its weight column 1 over the
    unit's rows (``unit_weight(container).column``) and the column of the unit (``.unit``). For scoring and validation
    only, never a training weight; see :func:`validation_weight`. A format-1 container has none.
    """
    return getattr(container.task_metadata, "unit_weight", None)


def validation_weight(container: CuratedContainer) -> str | None:
    """The column to weight a validation loss by, or ``None`` (every row weighs 1): the metric's row weight, so that
    model selection, early stopping and tuning on a validation split optimise what the test score counts.

    It is the training weight when the task declares one (:func:`sample_weight`), a unit weight that counts each unit
    once (:func:`unit_weight`; keep a unit's rows on one side of the validation split), or a row weight that is a
    function of the features. ``w_val = container.dataset[col].iloc[val_idx]``.
    """
    if getattr(container, "format_version", 1) != 2:
        return None
    from data_foundry.metrics import row_weight_column  # noqa: PLC0415 - data_foundry.definition imports this module

    return row_weight_column(container.task_metadata.objective_metric)


def special_features(container: CuratedContainer, kind: str | None = None) -> list[SpecialFeature]:
    """The model inputs that need handling beyond their dtype (:class:`~data_foundry.schema.SpecialFeature`): every
    one, or those of ``kind`` (``smiles``, ``spectrum``). Each is one column (a SMILES, ``layout == "column"``) or a
    group of columns encoded together (a spectrum, ``layout == "group"``); its columns are in ``feature.columns``.
    Encode one with ``data_foundry.special.encode_special_feature(container.dataset, feature)``; where
    ``feature.encoding_required`` the raw values are no model input. A format-1 container has none.
    """
    features = getattr(container.task_metadata, "special_features", None) or ()
    return [f for f in features if kind in (None, f.kind)]


def restore_categories(df: pd.DataFrame, details: dict[str, dict], source: str = "categories") -> pd.DataFrame:
    """Give the categorical columns of ``df`` the categories, their order and ``ordered`` that ``details`` records
    (:func:`~data_foundry.utils.checksum.categorical_details`, as ``categories.json`` holds them).

    Parquet alone can return integer categories with missing values as floats, and re-sort a custom order. ``source``
    names the file in messages.
    """
    for col, detail in details.items():
        if col not in df.columns:
            logger.warning("Column '%s' from %s not found in DataFrame — skipping.", col, source)
            continue
        categories = pd.Index(detail["categories"], dtype=detail["categories_dtype"])
        dtype = pd.CategoricalDtype(categories, ordered=detail["ordered"])
        if df[col].dtype != dtype or list(df[col].cat.categories) != list(categories):
            restored = df[col].astype(dtype)
            if restored.isna().sum() > df[col].isna().sum():
                raise ValueError(
                    f"{source}: restoring the categories of column '{col}' would turn values into missing "
                    f"values (dtype {df[col].dtype} read, categories of dtype {detail['categories_dtype']}).",
                )
            df[col] = restored
    return df


def restore_dtypes(df: pd.DataFrame, dtypes: dict[str, str]) -> pd.DataFrame:
    """Cast the columns of ``df`` to the dtypes ``dtypes`` records (as ``dtypes.json`` holds them).

    If a column cast fails, logs a warning for that column and skips it. Text categories come back as ``object``, as
    pandas 2 reads them (pandas 3 reads them as ``str``), so both load the same frame. A column saved as ``str``
    (pandas 3's text dtype, in a file written before the save wrote ``object`` for it) keeps the dtype parquet gives
    it: ``astype("str")`` would turn its missing values into the text ``"None"`` under pandas 2.
    """
    for col, dtype_str in dtypes.items():
        if col not in df.columns:
            logger.warning("Column '%s' from dtype file not found in DataFrame — skipping.", col)
            continue
        if str(df[col].dtype) == dtype_str or dtype_str == "str":  # "str": text, which parquet reads as such
            continue
        try:
            df[col] = df[col].astype(dtype_str)
        except (ValueError, TypeError) as e:
            logger.warning("Failed to cast column '%s' to %s: %s — skipping.", col, dtype_str, e)
    return CuratedContainer._text_categories_as_object(df)


def saved_dtypes(df: pd.DataFrame) -> dict[str, str]:
    """The dtype name of each column as a container saves it; pandas 3's ``str`` dtype is written as ``object``, as
    pandas 2 reads it (and as the checksum counts it).
    """
    return {str(col): "object" if is_str_dtype(dtype) else str(dtype) for col, dtype in df.dtypes.items()}


@dataclass
class CuratedContainer:
    """Schema for a collection of curated items, ready to be used by others."""

    _RESERVED_EXTRA_FILENAMES: ClassVar[frozenset[str]] = frozenset(
        {
            "dataset.parquet",
            "dtypes.json",
            "categories.json",
            "test_dataset.parquet",
            "test_dtypes.json",
            "test_categories.json",
            "container_metadata.json",
            "benchmark_task.json",
            ROWS_FILE,
        }
    )
    _REQUIRED_METADATA: ClassVar[tuple[str, ...]] = ("dataset_metadata", "task_metadata", "experiment_metadata")

    dataset: pd.DataFrame
    """The curated dataset as a pandas DataFrame."""
    dataset_metadata: DatasetMetadata | DatasetMetadataV2
    """Metadata about the dataset: :class:`DatasetMetadataV2` from a v2 definition, :class:`DatasetMetadata` in the
    containers of the v1 notebooks. Both read the same through ``domain``, ``publication``, ``sources``,
    ``derived_from`` and ``derivation``."""
    task_metadata: PredictiveMLTaskMetadata | PredictiveMLTaskMetadataV2
    """Metadata about the task for the dataset; its class sets the container format (:attr:`format_version`)."""
    experiment_metadata: PredictiveMLSplitsMetadata
    """Metadata about the experiments for the task."""

    # Special cases
    test_dataset: pd.DataFrame | None = None
    """An optional test dataset. Used for inference/deployment evaluation."""

    # Container Metadata
    version_comment: MultilineStr | None = None
    """A comment about the version of the curated data collection. If no changes
    compared to the first version, set to None."""
    uuid: str | None = None
    """A unique identifier for the curated data collection."""
    checksum: str | None = None
    """A checksum for the curated data collection to verify integrity (see :data:`CHECKSUM_VERSION`): the frame,
    the metadata and, from version 2 on, the test set's checksum. Check it with :meth:`verify`."""
    test_dataset_checksum: str | None = None
    """The checksum of :attr:`test_dataset` (version 2 on, when there is a test set). The container checksum
    includes it, so a container verifies without loading its test set."""

    # Cache meta-data
    loaded_from_path: Path | None = None
    """The path from which the curated container was loaded, if applicable. Used for caching purposes."""

    def __post_init__(self):
        """Text categories as ``object`` under any pandas version, then the UUID and, for a new container, the frame
        checks and the checksums.

        Raises:
            ValueError: A new container's frame has a column name that is not a string, an index other than
                ``0..n-1`` (the files keep neither, so the checksum would not verify after a save) or a categorical
                column with datetime categories; or a format-2 container has a ``version_comment``.
        """
        if self.version_comment is not None and self.format_version >= 2:
            raise ValueError(
                "A format-2 container keeps no version_comment (container_metadata.json does not write it); say how "
                "the version differs in its dataset metadata (`derivation`).",
            )
        if self.dataset is not None:
            self.dataset = self._text_categories_as_object(self.dataset)
        if self.test_dataset is not None:
            self.test_dataset = self._text_categories_as_object(self.test_dataset)
        if self.uuid is None:
            self.uuid = self._create_uuid()
        if self.checksum is None:
            for label, frame in (("dataset", self.dataset), ("test_dataset", self.test_dataset)):
                if frame is not None:
                    self._check_new_frame(frame, label)
            if self.test_dataset is not None:
                self.test_dataset_checksum = self._create_test_checksum()
            self.checksum = self._create_checksum(CHECKSUM_VERSION)

    @staticmethod
    def _check_new_frame(df: pd.DataFrame, label: str) -> None:
        """Refuse what a save would not keep: non-string column names, an index other than ``0..n-1`` and
        categorical columns with datetime categories (parquet stores them as plain datetimes, and a time zone is lost).
        """
        not_str = [c for c in df.columns if not isinstance(c, str)]
        if not_str:
            raise ValueError(f"`{label}` has column names that are not strings: {not_str[:5]}.")
        datetime_categoricals = [
            c
            for c, dtype in df.dtypes.items()
            if isinstance(dtype, pd.CategoricalDtype) and is_datetime64_any_dtype(dtype.categories.dtype)
        ]
        if datetime_categoricals:
            raise ValueError(
                f"`{label}` has categorical columns with datetime categories, which a save does not keep: "
                f"{datetime_categoricals[:5]}. Store each as a datetime column (`df[col].astype(df[col].cat.categories"
                ".dtype)`).",
            )
        index = df.index
        if not (isinstance(index, pd.RangeIndex) and index.start == 0 and index.step == 1):
            raise ValueError(
                f"`{label}` needs the index 0..n-1 (a RangeIndex); the files do not keep the index. "
                "Call `df.reset_index(drop=True)` first.",
            )

    @property
    def unique_name(self) -> str:
        """Return a unique name for the container."""
        return f"{self.dataset_metadata.unique_name}/{self.uuid}"

    @property
    def format_version(self) -> int:
        """The container format: 1 for a v1 notebook (every shipped BeyondArena container), 2 for a v2 definition.

        Set by the class of :attr:`task_metadata`; a format-2 container also writes it to ``container_metadata.json``.
        """
        return FORMAT_VERSIONS[self.task_metadata.type_adapter_id]

    @property
    def grouping(self) -> Grouping | None:
        """How a grouped task is used (:class:`~data_foundry.schema.Grouping`), or None for an IID or temporal task.

        A format-1 container records just ``group_on`` / ``group_labels`` / ``group_time_on``, not the prediction
        unit, the aggregation or the context, so it returns None, as the other format-2 helpers do; its group column
        is ``task_metadata.group_on``, or ``task().split_roles.group`` in the task view.
        """
        return getattr(self.task_metadata, "grouping", None)

    def task(self) -> BenchmarkTask:
        """The benchmark's view of this container (:class:`~data_foundry.task.BenchmarkTask`): the model inputs, the
        folds within the row budget, the weights, the metric with its optimum and the scorer, for both formats.
        """
        from data_foundry.task import BenchmarkTask  # noqa: PLC0415 - data_foundry.task imports this module

        return BenchmarkTask.from_container(self)

    @property
    def container_metadata(self) -> dict[str, str | int | None]:
        """Return a dictionary of the container's metadata."""
        assert self.uuid is not None, "UUID must be set."
        assert self.checksum is not None, "Checksum must be set."

        metadata: dict[str, str | int | None] = {"uuid": self.uuid, "checksum": self.checksum}
        if self.format_version >= 2:  # format 1 keeps the file its readers know
            metadata["format_version"] = self.format_version
        else:  # a format-2 version says how it differs in its dataset metadata (`derivation`)
            metadata["version_comment"] = self.version_comment
        if self.test_dataset_checksum is not None:
            metadata["test_dataset_checksum"] = self.test_dataset_checksum
        return metadata

    @staticmethod
    def _create_uuid() -> str:
        """Create a new unique identifier for the curated data collection."""
        return str(uuid7())

    def _create_checksum(self, version: int | None = None) -> str:
        """The checksum of the frame and the metadata, by ``version`` (default: the version of :attr:`checksum`, or
        :data:`CHECKSUM_VERSION` for a container without one). Version 2 also covers the categories and, through
        :attr:`test_dataset_checksum`, the test set.
        """
        # Ensure container is fully loaded before calculating checksum
        if self.dataset is None:
            raise ValueError("Dataset must be loaded to calculate checksum.")
        if version is None:
            version = checksum_version(self.checksum) if self.checksum else CHECKSUM_VERSION

        logger.debug("Calculating the checksum of %s.", self.dataset_metadata.unique_name)
        h = hashlib.blake2b(digest_size=32)
        h.update(b"\0")
        h.update(b"dataset\0")
        h.update(encode_dataset(self.dataset) if version == 1 else encode_dataset_v2(self.dataset))
        h.update(b"dataset_metadata\0")
        h.update(encode_pydantic_metadata(self.dataset_metadata))
        h.update(b"task_metadata\0")
        h.update(encode_pydantic_metadata(self.task_metadata))
        h.update(b"experiment_metadata\0")
        h.update(encode_pydantic_metadata(self.experiment_metadata))
        if version == 1:
            return h.hexdigest()
        if version != 2:
            raise ValueError(f"Unknown checksum version {version}.")
        if self.test_dataset_checksum is not None:
            h.update(b"test_dataset\0")
            h.update(self.test_dataset_checksum.encode())
        return f"v{version}:{h.hexdigest()}"

    def _create_test_checksum(self) -> str:
        """The version-2 checksum of :attr:`test_dataset` (its frame alone)."""
        if self.test_dataset is None:
            raise ValueError("The test dataset must be loaded to calculate its checksum.")
        return f"v2:{hashlib.blake2b(encode_dataset_v2(self.test_dataset), digest_size=32).hexdigest()}"

    def verify(self) -> bool:
        """Whether the stored checksums match the data: the container's, and the test set's when it is loaded.

        Works for every checksum version; a container whose test set is not loaded is checked against the stored
        test-set checksum.
        """
        if self.checksum != self._create_checksum():
            return False
        if self.test_dataset is not None and self.test_dataset_checksum is not None:
            return self.test_dataset_checksum == self._create_test_checksum()
        return True

    def _feature_dtype_counts(self) -> dict[str, int]:
        """Count feature-column dtypes.

        Counts the :func:`feature_columns` (no target, group or scoring column, no time that dates the label).
        Binary columns (exactly two distinct non-null values, regardless of dtype)
        are counted only in the ``binary`` bucket — the ``numeric``,
        ``categorical``, ``datetime``, and ``text`` buckets all exclude
        binary columns, so the four buckets plus ``binary`` partition
        ``n_features``.
        """
        feature_df = self.dataset[feature_columns(self)]
        binary_cols = {c for c in feature_df.columns if feature_df[c].nunique(dropna=True) == 2}
        numeric_cols = feature_df.select_dtypes(include=["number"], exclude=["bool"]).columns
        categorical_cols = feature_df.select_dtypes(include=["category", "bool"]).columns
        datetime_cols = list(feature_df.select_dtypes(include=["datetime", "datetimetz"]).columns)
        datetime_cols += [c for c in feature_df.columns if isinstance(feature_df[c].dtype, pd.PeriodDtype)]
        text_cols = feature_df.select_dtypes(include=["string"]).columns

        return {
            "numeric": sum(c not in binary_cols for c in numeric_cols),
            "categorical": sum(c not in binary_cols for c in categorical_cols),
            "datetime": sum(c not in binary_cols for c in datetime_cols),
            "text": sum(c not in binary_cols for c in text_cols),
            "binary": len(binary_cols),
            "n_features": feature_df.shape[1],
        }

    def describe_container(self) -> str:
        """Return the container-level identity: ``unique_name``, ``uuid``, ``checksum``.

        These are *container* attributes (not dataset/task/experiment
        metadata). UUID and checksum are truncated so the summary stays on
        one line each.
        """
        uuid_short = (self.uuid or "")[:18] + "…" if self.uuid and len(self.uuid) > 18 else self.uuid
        checksum_short = (
            (self.checksum or "")[:16] + "…" if self.checksum and len(self.checksum) > 16 else self.checksum
        )
        return "\n".join(
            [
                "CuratedContainer:",
                f"  unique_name:   {self.dataset_metadata.unique_name}",
                f"  uuid:          {uuid_short}",
                f"  checksum:      {checksum_short}",
            ]
        )

    def describe_dataset(self) -> str:
        """Return the DataFrame summary: shape and feature-dtype counts.

        Covers only the loaded :attr:`dataset` — see
        :meth:`describe_container` for the container's identity and
        :meth:`DatasetMetadata.describe` for the dataset-level metadata.
        """
        if self.dataset is None:
            raise ValueError("Dataset must be loaded before calling describe_dataset().")

        counts = self._feature_dtype_counts()
        target = self.task_metadata.target_column_name
        return "\n".join(
            [
                "Dataset:",
                f"  shape:         {self.dataset.shape}",
                f"  feature dtypes ({counts['n_features']} features, excluding target `{target}`):",
                f"    numeric:     {counts['numeric']}",
                f"    categorical: {counts['categorical']}",
                f"    datetime:    {counts['datetime']}",
                f"    text:        {counts['text']}",
                f"    binary:      {counts['binary']}",
            ]
        )

    def describe(self) -> str:
        """Return a high-level summary of the container.

        Composes :meth:`describe_container` (identity), :meth:`describe_dataset`
        (shape + dtype counts), and the per-section :meth:`describe` outputs
        of the dataset, task, and experiment metadata objects.
        """
        return "\n".join(
            [
                self.describe_container(),
                "",
                self.describe_dataset(),
                "",
                self.dataset_metadata.describe(),
                "",
                self.task_metadata.describe(),
                "",
                self.experiment_metadata.describe(),
            ]
        )

    @staticmethod
    def _save_dtypes(df: pd.DataFrame, path: Path) -> None:
        """Save DataFrame column dtypes to a JSON file; pandas 3's ``str`` dtype is written as ``object``, as pandas 2
        reads it (and as the checksum counts it).
        """
        with path.open("w") as f:
            json.dump(saved_dtypes(df), f, indent=2)

    @staticmethod
    def _save_categories(df: pd.DataFrame, path: Path) -> None:
        """Save each categorical column's categories (in order), their dtype and ``ordered``; ``dtypes.json`` only
        says ``category``. Not written when the frame has no categorical column.
        """
        details = categorical_details(df)
        if details:
            with path.open("w") as f:
                json.dump(details, f, indent=1, default=str)

    @staticmethod
    def _restore_categories(df: pd.DataFrame, path: Path) -> pd.DataFrame:
        """Give the categorical columns the categories, order and ``ordered`` that :meth:`_save_categories` wrote
        (:func:`restore_categories`). Containers saved before the file existed are left as they load.
        """
        if not path.exists():
            return df
        with path.open("r") as f:
            details = json.load(f)
        return restore_categories(df, details, path.name)

    @staticmethod
    def _restore_dtypes(df: pd.DataFrame, path: Path) -> pd.DataFrame:
        """Restore DataFrame column dtypes from a JSON file (:func:`restore_dtypes`).

        If the file does not exist, logs a warning and returns the DataFrame with only its text categories fixed.
        """
        if not path.exists():
            logger.warning("dtype file %s not found — skipping dtype restoration (backward compatibility).", path)
            return CuratedContainer._text_categories_as_object(df)

        with path.open("r") as f:
            dtypes = json.load(f)
        return restore_dtypes(df, dtypes)

    @staticmethod
    def _text_categories_as_object(df: pd.DataFrame) -> pd.DataFrame:
        """Give categorical columns with pandas 3 ``str`` categories ``object`` categories, as pandas 2 makes them.

        Returns ``df`` itself when there is nothing to change, else a shallow copy. The checksum hashes both alike.
        """
        out = df
        for col in df.columns:
            dtype = df[col].dtype
            if isinstance(dtype, pd.CategoricalDtype) and is_str_dtype(dtype.categories.dtype):
                out = df.copy(deep=False) if out is df else out
                out[col] = df[col].cat.rename_categories(dtype.categories.astype(object))
        return out

    def _save_path(self, save_dir: Path) -> Path:
        """Resolve the on-disk save directory for this container under ``save_dir``."""
        meta = self.dataset_metadata
        version_of = getattr(meta, "version_from_unique_name", None)  # format 1 only
        if version_of is not None:
            return save_dir / version_of / "versions" / self.uuid
        return save_dir / meta.unique_name / self.uuid

    def save(self, save_dir: Path | str | None = None) -> Path:
        """Save the curated data collection under ``save_dir`` (default: the warehouse,
        ``$DATA_FOUNDRY_WAREHOUSE`` or ``local-data-warehouse/``).

        The container is written to ``<save_dir>/<unique_name>/<uuid>/`` (a format-1 version of another dataset:
        ``<save_dir>/<version_from_unique_name>/versions/<uuid>/``). A format-2 container also writes its task view
        (:meth:`task`, ``to_dict()``) as ``benchmark_task.json``: derived from the metadata, outside the checksum.
        """
        save_dir = resolve_warehouse_dir() if save_dir is None else Path(save_dir)
        final_path = self._save_path(save_dir)
        final_path.parent.mkdir(parents=True, exist_ok=True)
        warehouse_path = final_path.relative_to(save_dir)
        logger.info("Saving curated container to %s", warehouse_path)
        # write into a temporary folder next to the target and rename it at the end, so an interrupted save never
        # leaves a half-written container under the UUID; a write that fails removes the temporary folder
        save_path = final_path.parent / f".{final_path.name}.saving-{os.getpid()}"
        if save_path.exists():
            shutil.rmtree(save_path)
        save_path.mkdir()
        try:
            self._write_files(save_path)
            if final_path.exists():  # saving the same UUID again replaces it
                shutil.rmtree(final_path)
            save_path.rename(final_path)
        except BaseException:
            shutil.rmtree(save_path, ignore_errors=True)
            raise
        return final_path

    def _write_files(self, save_path: Path) -> None:
        """Write the container's files into the folder ``save_path`` (:meth:`save`)."""
        # Save dataset
        dataset_path = save_path / "dataset.parquet"
        self.dataset.to_parquet(dataset_path, index=False)
        self._save_dtypes(self.dataset, save_path / "dtypes.json")
        self._save_categories(self.dataset, save_path / "categories.json")

        if self.test_dataset is not None:
            test_dataset_path = save_path / "test_dataset.parquet"
            self.test_dataset.to_parquet(test_dataset_path, index=False)
            self._save_dtypes(self.test_dataset, save_path / "test_dtypes.json")
            self._save_categories(self.test_dataset, save_path / "test_categories.json")

        # Save metadata
        for meta_name, meta_obj in [
            ("dataset_metadata", self.dataset_metadata),
            ("task_metadata", self.task_metadata),
            ("experiment_metadata", self.experiment_metadata),
        ]:
            assert "." not in meta_name, "Meta names cannot contain dots!"
            adapter = TypeAdapter(MetadataRegistry[meta_obj.type_adapter_id])
            type_id, indent = meta_obj.type_adapter_id, None if meta_obj.type_adapter_id in NoIndentMetadata else 2
            dumped = omit_unset_fields(meta_obj, adapter.dump_python(meta_obj, mode="json"))
            table = self._row_table() if meta_name == "experiment_metadata" else None
            if table is not None:  # the splits go to the row table; the metadata file stays small and readable
                table.to_parquet(save_path / ROWS_FILE, index=False)
                dumped, type_id, indent = table_metadata(dumped, table), SPLITS_TABLE_TYPE, 2
            with (save_path / f"{meta_name}.{type_id}.json").open("w") as f:
                json.dump(dumped, f, indent=indent)

        with (save_path / "container_metadata.json").open("w") as f:
            json.dump(self.container_metadata, f, indent=2)

        if self.format_version >= 2:  # derived from the metadata for readers without Data Foundry; not checksummed
            from data_foundry.task import BENCHMARK_TASK_FILE  # noqa: PLC0415 - data_foundry.task imports this module

            with (save_path / BENCHMARK_TASK_FILE).open("w") as f:
                json.dump(self.task().to_dict(), f, indent=2)

    def _row_table(self) -> pd.DataFrame | None:
        """The row table a format-2 container saves its splits in (:mod:`data_foundry.row_table`).

        None for format 1 and for splits a table cannot hold exactly, which stay inline.
        """
        if self.format_version < 2:  # the format that introduced the row table
            return None
        return splits_to_row_table(self.experiment_metadata.splits, len(self.dataset))

    def load_test_dataset(self, path: Path | str | None = None) -> pd.DataFrame:
        """Load the test dataset if it exists."""
        if self.test_dataset is not None:
            return self.test_dataset

        if path is None:
            if self.loaded_from_path is not None:
                path = self.loaded_from_path
            else:
                raise ValueError("Path must be provided to load test dataset if not already loaded.")

        self.test_dataset = self._load_test_dataset(path=path)

        if self.test_dataset is None:
            raise ValueError("Curation container path does not include a test dataset!")

        return self.test_dataset

    @staticmethod
    def _load_test_dataset(path: Path) -> pd.DataFrame | None:
        """Load the test dataset if it exists."""
        test_dataset_path = path / "test_dataset.parquet"
        if test_dataset_path.exists():
            df = pd.read_parquet(test_dataset_path, **WIDE_FOOTER)
            df = CuratedContainer._restore_dtypes(df, path / "test_dtypes.json")
            return CuratedContainer._restore_categories(df, path / "test_categories.json")
        return None

    @staticmethod
    def _load_metadata(path: Path) -> dict:
        """The dataset, task and experiment metadata of a saved container; other ``a.b.json`` files are skipped."""
        metadata_objs = {}
        for meta_file in sorted(path.glob("*.*.json")):
            meta_name, type_adapter_id = meta_file.name.rsplit(".", 2)[:2]
            if meta_name not in CuratedContainer._REQUIRED_METADATA:
                logger.warning("%s: not a metadata file of the container — skipping.", meta_file.name)
                continue
            if type_adapter_id == SPLITS_TABLE_TYPE:  # the splits are in the row table
                with meta_file.open("r") as f:
                    meta_data = inline_metadata(json.load(f), path, PredictiveMLSplitsMetadata.type_adapter_id)
                CuratedContainer._refuse_unknown_fields(meta_file, meta_data, PredictiveMLSplitsMetadata)
                metadata_objs[meta_name] = TypeAdapter(PredictiveMLSplitsMetadata).validate_python(meta_data)
                continue
            if type_adapter_id not in MetadataRegistry:
                raise ValueError(
                    f"{meta_file.name}: unknown metadata type {type_adapter_id!r}; the container was probably written "
                    "by a newer data_foundry (a newer container format). Upgrade data_foundry to read it.",
                )
            adapter = TypeAdapter(MetadataRegistry[type_adapter_id])
            with meta_file.open("r") as f:
                meta_data = json.load(f)

            if type_adapter_id == PredictiveMLTaskMetadataV2.type_adapter_id and "objective_metric" not in meta_data:
                raise ValueError(
                    f"{path / meta_file.name}: written by an older data_foundry (format 2 with "
                    "`objective_metric_name`, before the `objective_metric` spec); rebuild the container with the "
                    "current version.",
                )

            # backward compatibility for typo (FIXME: remove in the future)
            if "licence" in meta_data:
                meta_data["license"] = meta_data.pop("licence")

            # backward compatibility
            meta_data.pop("local_data_directory_base", None)

            # forward compatibility: a container saved by a newer version may carry fields this version lacks. The
            # dataset metadata is descriptive, so those are dropped with a warning; a task or split field can change
            # what a model reads or how it is scored (a dropped `time_of` makes a label time a feature), so it refuses
            meta_class = MetadataRegistry[type_adapter_id]
            if meta_name == "dataset_metadata":
                known = {f.name for f in dataclasses.fields(meta_class)}
                unknown = sorted(set(meta_data) - known)
                if unknown:
                    logger.warning("%s: ignoring fields this version does not know: %s.", meta_file.name, unknown)
                    meta_data = {k: v for k, v in meta_data.items() if k in known}
            else:
                CuratedContainer._refuse_unknown_fields(meta_file, meta_data, meta_class)

            metadata_objs[meta_name] = adapter.validate_python(meta_data)

        return metadata_objs

    @staticmethod
    def _refuse_unknown_fields(meta_file: Path, meta_data: dict, meta_class: type) -> None:
        """Raise when a task or split metadata file holds a field ``meta_class`` does not know."""
        unknown = sorted(set(meta_data) - {f.name for f in dataclasses.fields(meta_class)})
        if unknown:
            raise ValueError(
                f"{meta_file.name}: fields this version does not know: {unknown}; the container was probably written "
                "by a newer data_foundry. Upgrade data_foundry to read it.",
            )

    @staticmethod
    def load(path: Path | str, *, load_dataset: bool = True, load_test_data: bool = False) -> CuratedContainer:
        """Load a curated data collection from a path directory."""
        if isinstance(path, str):
            path = Path(path)

        # Load dataset
        if load_dataset:
            dataset_path = path / "dataset.parquet"
            dataset = pd.read_parquet(dataset_path, **WIDE_FOOTER)
            dataset = CuratedContainer._restore_dtypes(dataset, path / "dtypes.json")
            dataset = CuratedContainer._restore_categories(dataset, path / "categories.json")
        else:
            dataset = None
        test_dataset = CuratedContainer._load_test_dataset(path=path) if load_test_data else None

        metadata_objs = CuratedContainer._load_metadata(path)

        # Load container metadata
        container_metadata_path = path / "container_metadata.json"
        with container_metadata_path.open("r") as f:
            container_metadata = json.load(f)
        stated_format = container_metadata.pop("format_version", 1)
        known = {"uuid", "checksum", "version_comment", "test_dataset_checksum"}
        unknown = sorted(set(container_metadata) - known)
        if unknown:
            logger.warning("%s: ignoring fields this version does not know: %s.", container_metadata_path.name, unknown)
            container_metadata = {k: v for k, v in container_metadata.items() if k in known}
        missing = [m for m in CuratedContainer._REQUIRED_METADATA if m not in metadata_objs]
        if missing:
            raise ValueError(f"{path}: no metadata file for {missing}.")
        actual_format = FORMAT_VERSIONS[metadata_objs["task_metadata"].type_adapter_id]
        if stated_format != actual_format:
            raise ValueError(
                f"{container_metadata_path} states format {stated_format}, but its task metadata is format "
                f"{actual_format} ({metadata_objs['task_metadata'].type_adapter_id}).",
            )
        n_table_rows = row_table_length(path)
        if dataset is not None and n_table_rows is not None and n_table_rows != len(dataset):
            raise ValueError(
                f"{path / ROWS_FILE} has {n_table_rows:,} rows but dataset.parquet {len(dataset):,}; the row table "
                "holds one row per row of the data.",
            )

        return CuratedContainer(
            dataset=dataset,
            test_dataset=test_dataset,
            dataset_metadata=metadata_objs["dataset_metadata"],
            task_metadata=metadata_objs["task_metadata"],
            experiment_metadata=metadata_objs["experiment_metadata"],
            loaded_from_path=path,
            **container_metadata,
        )

    # --- Extra (non-core) artifacts ---------------------------------------------------
    def _resolve_extras_dir(self, path: Path | str | None) -> Path:
        """Return the directory to look for extra artifacts in.

        Falls back to ``loaded_from_path`` if ``path`` is omitted.
        """
        if path is not None:
            return Path(path)
        if self.loaded_from_path is not None:
            return self.loaded_from_path
        raise ValueError(
            "Container has no `loaded_from_path` — pass `path=...` to locate extra files.",
        )

    def extra_file_path(self, filename: str, *, path: Path | str | None = None) -> Path:
        """Resolve the path of an extra artifact alongside the container.

        Extra artifacts are any files a producer ships in the container directory beyond
        the core files (``dataset.parquet``, ``dtypes.json``, ``categories.json``, ``container_metadata.json``,
        the three ``*.{type_id}.json`` metadata files and a format-2 container's ``rows.parquet``) and the optional
        test-dataset files.
        Data Foundry does not interpret their contents — it only resolves the path so callers
        can load them however they need (e.g. ``pd.read_parquet``, ``json.load``, ``np.load``).

        The returned path is not guaranteed to exist — use :meth:`has_extra_file` first.
        ``filename`` must be a bare file name (no directory separators).
        """
        if not filename or "/" in filename or "\\" in filename or filename in {".", ".."}:
            raise ValueError(f"Extra filename must be a bare file name, got {filename!r}.")
        if filename in self._RESERVED_EXTRA_FILENAMES:
            raise ValueError(
                f"{filename!r} is a core container file; use the dedicated load API instead "
                "(e.g. `CuratedContainer.load(...)` or `load_test_dataset()`).",
            )
        return self._resolve_extras_dir(path) / filename

    def has_extra_file(self, filename: str, *, path: Path | str | None = None) -> bool:
        """Return whether an extra artifact named ``filename`` exists next to the container."""
        try:
            return self.extra_file_path(filename, path=path).is_file()
        except ValueError:
            return False

    def list_extra_files(self, *, path: Path | str | None = None) -> list[str]:
        """Return the sorted list of extra-artifact file names present next to the container.

        Excludes the core files and the optional test-dataset files. Metadata JSON files
        (``<name>.<type_id>.json`` — two dots before ``.json``) are also excluded.
        Returns ``[]`` if the directory does not exist or holds no extras.
        """
        try:
            base = self._resolve_extras_dir(path)
        except ValueError:
            return []
        if not base.is_dir():
            return []
        extras: list[str] = []
        for entry in sorted(base.iterdir()):
            if not entry.is_file():
                continue
            name = entry.name
            if name in self._RESERVED_EXTRA_FILENAMES:
                continue
            if name.endswith(".json") and name.count(".") >= 2:
                continue
            extras.append(name)
        return extras
