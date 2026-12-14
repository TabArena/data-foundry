"""Reading data files whose parquet footer is larger than pyarrow's default limit."""

from __future__ import annotations

WIDE_FOOTER = {"thrift_string_size_limit": 1 << 30}
"""Keyword arguments for ``pd.read_parquet`` and ``pq.ParquetFile`` that open a data file of any width.

pyarrow stores the Arrow schema as one string in the footer and refuses strings above 100 MB by default. The schema
grows with the columns: a frame of 473,035 float columns (``gse40279_methylation_age``) stores 109 MB.
"""
