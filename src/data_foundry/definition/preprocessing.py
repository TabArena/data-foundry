"""The standard steps of every curated frame: drop columns, cast dtypes, fix the row order.

:class:`~data_foundry.definition.dataset.AbstractCuratedDataset` applies ``cast_dtypes`` (from the ``FeatureTypes`` that
``_feature_types`` returns), ``canonical_dtypes`` and ``canonical_nans`` (so pandas 2 and 3 and every platform
build the same container) and ``order_rows`` (the rows in the order of their content, then a stable sort by the
time column, else a shuffle) after ``_clean``. ``drop_columns`` is for ``_clean`` (it fails on a misspelled name),
and ``anonymize_ids`` gives stable anonymous ids. The functions are public so ``_clean`` can also call them mid-way,
for example when a filter needs a parsed date.
"""

from __future__ import annotations

import hashlib
from collections.abc import Callable, Iterable, Mapping, Sequence
from pathlib import Path
from typing import TYPE_CHECKING, Any

import numpy as np
import pandas as pd

from data_foundry.utils.dtypes import is_str_dtype

if TYPE_CHECKING:
    from data_foundry.definition.dataset import NonFeature

SHUFFLE_RANDOM_STATE = 42
"""The seed of the final shuffle of IID and grouped data (the collection has always used 42)."""

PANDAS_3 = int(pd.__version__.split(".", maxsplit=1)[0]) >= 3
"""pandas 3 always copies on write, infers text as the ``str`` dtype and parses dates to ``us`` or ``s``."""


def copy_on_write_enabled() -> bool:
    """Whether pandas copies on write here: always under pandas 3, under pandas 2 when the option is set."""
    return PANDAS_3 or bool(pd.get_option("mode.copy_on_write"))


def _missing(df: pd.DataFrame, columns: Iterable[str]) -> list[str]:
    return [c for c in columns if c not in df.columns]


def drop_columns(df: pd.DataFrame, columns: Iterable[str]) -> pd.DataFrame:
    """Drop ``columns``; a name that is not in the frame is an error (it is usually a typo).

    Raises:
        KeyError: A column is not in the frame.
    """
    columns = list(dict.fromkeys(columns))
    missing = _missing(df, columns)
    if missing:
        raise KeyError(f"Cannot drop columns that are not in the frame: {missing}")
    return df.drop(columns=columns)


def set_missing(df: pd.DataFrame, codes: Mapping[str, Iterable]) -> pd.DataFrame:
    """Set the given codes of each column to missing: the values outside a scale that mean "unknown" (don't know,
    refused, not asked) and proxy missing values (CLEAN-10). A column that is not in the frame is an error.

    Raises:
        KeyError: A column is not in the frame.
    """
    missing = _missing(df, codes)
    if missing:
        raise KeyError(f"Cannot set missing values in columns that are not in the frame: {missing}")
    df = df.copy(deep=not copy_on_write_enabled())
    for col, values in codes.items():
        df[col] = df[col].mask(df[col].isin(list(values)))
    return df


def decode(df: pd.DataFrame, labels: Mapping[str, Mapping]) -> pd.DataFrame:
    """Replace each column's codes by the words its codebook gives them (CLEAN-12), such as 1 by "almost entirely
    fatty". A code matches its label by how it is written (1, 1.0 and "1" are one code). Missing values stay missing;
    run `set_missing` first for the codes that mean unknown. A code without a label, a column that is not in the
    frame, or two keys of a codebook written as one code ("01" and "1") are errors.

    Raises:
        KeyError: A column is not in the frame.
        ValueError: A code of a column has no label, or two keys of its codebook are one code.
    """
    missing = _missing(df, labels)
    if missing:
        raise KeyError(f"Cannot decode columns that are not in the frame: {missing}")
    df = df.copy(deep=not copy_on_write_enabled())
    for col, mapping in labels.items():
        by_code: dict[str, object] = {}
        keys: dict[str, list] = {}
        for key, label in mapping.items():
            by_code[_code(key)] = label
            keys.setdefault(_code(key), []).append(key)
        same = [found for found in keys.values() if len(found) > 1]
        if same:
            raise ValueError(f"Codebook keys of {col!r} that are one code: {same[:10]}; keep one key per code.")
        codes = df[col].astype(object).map(lambda v: None if pd.isna(v) else _code(v))
        unlabelled = sorted({c for c in codes.dropna().unique() if c not in by_code})
        if unlabelled:
            raise ValueError(f"Codes of {col!r} without a label: {unlabelled[:10]}")
        df[col] = codes.map(by_code)
    return df


def _code(value: object) -> str:
    """A code as written: 1, 1.0 and "1" are the same code."""
    text = str(value).strip()
    try:
        number = float(text)
    except ValueError:
        return text
    return str(int(number)) if number.is_integer() else text


def cast_dtypes(
    df: pd.DataFrame,
    *,
    categorical: Iterable[str] = (),
    string: Iterable[str] = (),
    datetime: Iterable[str] | Mapping[str, str | None] = (),
    ordinal: Mapping[str, Sequence] | None = None,
) -> pd.DataFrame:
    """Cast columns by meaning, the same way for every dataset.

    * ``categorical``: ``category`` dtype (unordered), unused categories removed; text categories are stored as
      ``object``, the dtype they come back with from parquet.
    * ``ordinal``: an ordered ``category`` with the given levels, lowest first, unused levels removed; a value that
      is not one of the levels raises, rather than becoming missing.
    * ``string``: pandas ``string`` dtype (free text / high-cardinality text); missing values stay ``<NA>``.
    * ``datetime``: ``pd.to_datetime``; a mapping gives a per-column ``format`` (None = inferred).

    Numeric columns are left alone; every column not listed must already be numeric or boolean.

    Raises:
        KeyError: A listed column is not in the frame.
        ValueError: A column is listed under two dtypes, or holds a value that is not one of its ordinal levels.
    """
    categorical, string, ordinal = list(categorical), list(string), dict(ordinal or {})
    formats = dict(datetime) if isinstance(datetime, Mapping) else dict.fromkeys(datetime)
    listed = categorical + string + list(formats) + list(ordinal)
    duplicated = sorted({c for c in listed if listed.count(c) > 1})
    if duplicated:
        raise ValueError(f"Columns listed under more than one dtype: {duplicated}")
    missing = _missing(df, listed)
    if missing:
        raise KeyError(f"Cannot cast columns that are not in the frame: {missing}")

    # a shallow copy under copy-on-write (the dataset pipeline), else a real one so the caller's frame stays as is
    df = df.copy(deep=not copy_on_write_enabled())
    for col, fmt in formats.items():
        if fmt is None and pd.api.types.is_numeric_dtype(df[col]) and not pd.api.types.is_bool_dtype(df[col]):
            msg = (
                f"`{col}` is numeric, and `pd.to_datetime` reads numbers as nanoseconds since 1970. Give its format "
                f"(`datetime={{'{col}': '%Y%m%d'}}`) or convert it in `_clean` (`pd.to_datetime(..., unit='s')`)."
            )
            raise ValueError(msg)
        df[col] = pd.to_datetime(df[col], format=fmt)
    for col in string:
        df[col] = df[col].where(df[col].notna(), np.nan).astype("string")
    for col in categorical:
        df[col] = df[col].astype("category").cat.remove_unused_categories()
    for col, levels in ordinal.items():
        df[col] = _ordered(df[col], levels)
    for col in [*categorical, *ordinal]:
        categories = df[col].cat.categories
        if isinstance(categories.dtype, pd.StringDtype):  # `string` categories come back as `object` from parquet
            df[col] = df[col].cat.rename_categories(categories.astype(object))
    return df


def _ordered(values: pd.Series, levels: Sequence) -> pd.Series:
    """``values`` as an ordered ``category`` with ``levels``, lowest first, unused levels removed.

    Raises:
        ValueError: A value is not one of the levels (``pd.Categorical`` would make it missing).
    """
    unknown = set(values.dropna().unique()) - set(levels)
    if unknown:
        msg = f"`{values.name}` holds values that are not among its ordinal levels: {sorted(map(str, unknown))[:10]}"
        raise ValueError(msg)
    ordered = pd.Categorical(values, categories=list(levels), ordered=True)
    return pd.Series(ordered, index=values.index, name=values.name).cat.remove_unused_categories()


def canonical_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """Store the dtypes that pandas 2 and pandas 3 choose differently in one way, so both build the same container.

    * datetimes and durations: nanoseconds (pandas 3 parses to ``us`` or ``s``, polars gives ``us``, Excel ``ms``;
      the checksum hashes the integers);
    * text in the pandas 3 ``str`` dtype: ``object``, as pandas 2 reads it (the ``string`` dtype of
      ``cast_dtypes`` stays as it is);
    * Arrow-backed columns, which pandas 3 gives where a cast starts from text in the ``string`` dtype
      (``s.astype("string").str.extract(...).astype(float)`` is ``double[pyarrow]`` there, ``float64`` in pandas 2):
      the dtype pandas 2 gives (:func:`_from_arrow`).

    The values do not change.

    Raises:
        ValueError: A date lies outside the nanosecond range (years 1677 to 2262).
    """
    out = df
    for col in df.columns:
        column = df[col]
        fixed = None
        if isinstance(column.dtype, pd.ArrowDtype) and (converted := _from_arrow(column)) is not None:
            column = fixed = converted
        if _time_unit(column.dtype) not in (None, "ns"):
            try:
                fixed = column.dt.as_unit("ns")
            except (pd.errors.OutOfBoundsDatetime, pd.errors.OutOfBoundsTimedelta) as error:
                msg = f"`{col}` holds dates outside 1677-2262; store them as numbers (a year, days since a date)."
                raise ValueError(msg) from error
        elif is_str_dtype(column.dtype):
            fixed = column.astype(object)
        if fixed is None:
            continue
        out = df.copy(deep=False) if out is df else out
        out[col] = fixed
    return out


_NULLABLE = {"bool": "boolean", **{f"{s}int{b}": f"{s.upper()}Int{b}" for s in ("", "u") for b in (8, 16, 32, 64)}}
"""The pandas nullable dtype of a NumPy integer or boolean dtype (``int64`` -> ``Int64``, ``uint8`` -> ``UInt8``)."""


def _from_arrow(column: pd.Series) -> pd.Series | None:
    """An Arrow-backed column in the dtype pandas 2 gives the same values, or None for an Arrow type left as it is.

    Floats become ``float64`` (a missing value NaN); integers and booleans their NumPy dtype, or the nullable dtype
    (``Int64``, ``boolean``) when a value is missing; text ``object``; timestamps and durations NumPy datetimes and
    timedeltas, a timestamp's time zone kept.
    """
    import pyarrow as pa  # noqa: PLC0415 - only for a column pandas 3 backs with Arrow

    arrow = column.dtype.pyarrow_dtype
    if pa.types.is_floating(arrow):
        return column.astype("float64")
    if pa.types.is_integer(arrow) or pa.types.is_boolean(arrow):
        numpy = column.dtype.numpy_dtype.name
        return column.astype(_NULLABLE[numpy] if column.isna().any() else numpy)
    if pa.types.is_string(arrow) or pa.types.is_large_string(arrow):
        return column.astype(object)
    if pa.types.is_timestamp(arrow):
        return column.astype(pd.DatetimeTZDtype(arrow.unit, arrow.tz) if arrow.tz else f"datetime64[{arrow.unit}]")
    if pa.types.is_duration(arrow):
        return column.astype(f"timedelta64[{arrow.unit}]")
    return None


def _time_unit(dtype: object) -> str | None:
    """The unit of a datetime or timedelta dtype (``ns``, ``us``, ...), else None."""
    if isinstance(dtype, pd.DatetimeTZDtype):
        return dtype.unit
    if isinstance(dtype, np.dtype) and dtype.kind in "mM":
        return np.datetime_data(dtype)[0]
    return None


def canonical_nans(df: pd.DataFrame) -> pd.DataFrame:
    """Write every missing value of a numpy float column as the one standard NaN.

    An invalid operation (``inf - inf``, ``0 / 0``) gives a NaN with the sign bit set on x86, other platforms give
    other bit patterns, and parquet does not keep them all; the checksum hashes the bits, so a frame with such NaNs
    would not verify after a save and load. The values and the column dtypes do not change.
    """
    out = df
    for col in df.columns:
        dtype = df[col].dtype
        if not (isinstance(dtype, np.dtype) and dtype.kind == "f"):
            continue
        values = df[col].to_numpy()
        missing = np.isnan(values)
        if not missing.any():
            continue
        unsigned = f"u{dtype.itemsize}"
        if (values[missing].view(unsigned) != np.array(np.nan, dtype=dtype).view(unsigned)).any():
            fixed = values.copy()
            fixed[missing] = np.nan
            out = df.copy(deep=False) if out is df else out
            out[col] = fixed
    return out


def order_rows(df: pd.DataFrame, *, time_on: str | None, shuffle: bool) -> pd.DataFrame:
    """Fix the row order and reset the index (splits are positions).

    First the rows are put in the order of their content (:func:`content_order`), so the container depends only
    on which rows ``_clean`` returns, not on the order it returns them in (a join, a file listing or a library
    version can change that). Then a temporal task (``time_on`` set) is sorted by time with a stable sort, so ties
    keep the content order; other tasks are shuffled with :data:`SHUFFLE_RANDOM_STATE`, which removes any signal
    the source order carries (sorted by target, by location, by collection batch). With ``shuffle`` False, the
    order ``_clean`` returns is kept (and only a temporal task is sorted by time).
    """
    if not shuffle and time_on is None:
        return df.reset_index(drop=True)
    positions = order_positions(df, time_on=time_on, shuffle=shuffle)
    if np.array_equal(positions, np.arange(len(df))):  # already in order: no copy (a `_1m` frame can be tens of GB)
        return df.reset_index(drop=True)
    return df.iloc[positions].reset_index(drop=True)


def order_positions(df: pd.DataFrame, *, time_on: str | None, shuffle: bool) -> np.ndarray:
    """The positions :func:`order_rows` puts the rows of ``df`` in: ``order_rows(df)`` is ``df.iloc[positions]``."""
    # positions first, then one copy of the frame (a `_1m` source can be tens of GB)
    positions = content_order(df) if shuffle else np.arange(len(df))
    if time_on is not None:
        times = df[time_on].iloc[positions].reset_index(drop=True)
        positions = positions[times.sort_values(kind="stable").index.to_numpy()]
    elif shuffle:  # the same permutation as `df.sample(frac=1, random_state=...)`: it depends only on the length
        positions = pd.Series(positions).sample(frac=1, random_state=SHUFFLE_RANDOM_STATE).to_numpy()
    return positions


def content_order(df: pd.DataFrame) -> np.ndarray:
    """The positions of the rows sorted by a hash of their values (stable: identical rows keep their order).

    The hash covers every column in order and ignores the index; a categorical value hashes by its label, not
    its code, so the order does not depend on the order of the categories either.
    """
    hashes = pd.util.hash_pandas_object(df, index=False).to_numpy()
    return np.argsort(hashes, kind="stable")


def anonymize_ids(values: pd.Series, *, length: int = 12) -> pd.Series:
    """Replace identifiers by stable anonymous codes (a hash of each value), the same on every run.

    Use it instead of random ids (``uuid.uuid4()``): random ids change the data, the checksum and grouped
    splits on every run. A text value is hashed as it is; any other value with its type, so ``1`` and ``"1"`` get
    different codes.
    """
    codes = {
        v: hashlib.blake2b(_id_text(v).encode(), digest_size=16).hexdigest()[:length] for v in values.dropna().unique()
    }
    return values.map(codes)


def _id_text(value: object) -> str:
    """The text :func:`anonymize_ids` hashes: a string itself, anything else prefixed with its type name."""
    return value if isinstance(value, str) else f"{type(value).__name__}:{value}"


PROVENANCE_COLUMNS = ("source_file", "source_row", "source_id")
"""The columns :func:`read_files` adds: the file a row comes from, its row number there, and its id."""


def read_files(
    raw_dir: Path | str,
    pattern: str = "*.csv",
    *,
    read: Callable[..., pd.DataFrame] = pd.read_csv,
    id_column: str | None = None,
    **kwargs: Any,
) -> pd.DataFrame:
    r"""Stack the raw files that match ``pattern`` under ``raw_dir``, and record where each row comes from.

    For a dataset assembled from several files (one per school, one per measurement campaign). The files are read in
    the order of their sorted paths and stacked; three columns say where each row comes from:

    * ``source_file``: the file's path under ``raw_dir`` (the ``path`` of its entry in the raw-file manifest);
    * ``source_row``: the row's number in its file, from 1 (the first data row), for a person opening the file;
    * ``source_id``: the row's id in its file: the values of ``id_column`` when the file has one (as strings), else a
      hash of the row's values, which does not change when the file is re-saved or reordered.

    ``(source_file, source_id)`` identifies a row, since the same id may occur in two files. The three columns are
    no features: declare them with ``non_features = (*provenance_columns(), ...)`` and every task drops them.

    Args:
        raw_dir: The raw folder (``self.raw_dir`` in ``_load_raw``).
        pattern: A glob under ``raw_dir``, such as ``"*.csv"`` or ``"campaigns/*.parquet"``.
        read: Reads one file into a frame, e.g. ``pd.read_parquet`` or ``partial(pd.read_csv, sep="\t")``.
        id_column: A column that identifies a row within its file, if the files have one.
        **kwargs: Passed to ``read``.

    Raises:
        FileNotFoundError: No file matches ``pattern``.
    """
    raw_dir = Path(raw_dir)
    paths = sorted(p for p in raw_dir.glob(pattern) if p.is_file())
    if not paths:
        raise FileNotFoundError(f"No file matches {pattern!r} under {raw_dir}.")
    frames = []
    for path in paths:
        df = read(path, **kwargs)
        if id_column is not None:
            ids = df[id_column].astype(str).to_numpy()
        else:
            ids = [f"{h:016x}" for h in pd.util.hash_pandas_object(df, index=False).to_numpy()]
        frames.append(
            df.assign(
                source_file=path.relative_to(raw_dir).as_posix(), source_row=np.arange(1, len(df) + 1), source_id=ids
            )
        )
    return pd.concat(frames, ignore_index=True)


def provenance_columns() -> tuple[NonFeature, ...]:
    """The non-feature declarations of the columns :func:`read_files` adds, for ``non_features``."""
    from data_foundry.definition.dataset import NonFeature  # noqa: PLC0415 - the dataset module imports this one

    return (
        NonFeature("source_file", "provenance", "The raw file the row comes from."),
        NonFeature("source_row", "provenance", "The row's number in its file, from 1."),
        NonFeature(
            "source_id", "provenance", "The row's id in its file: its own id column, else a hash of its values."
        ),
    )
