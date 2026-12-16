"""Curated dataset definition for `sorel_malicious_pe_1m` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import json
import mmap
import sqlite3
import struct
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    decode,
    drop_columns,
)

# The release's split times (config.py of github.com/sophos/SOREL-20M, in seconds since 1970, UTC): training up to
# 2018-11-30 01:49:30, validation up to 2019-01-12 07:54:00, test after it.
TRAIN_VALIDATION_SPLIT = 1543542570.0
VALIDATION_TEST_SPLIT = 1547279640.0
# The fixed sample `_prepare_raw_files` keeps: the files whose sha256 (the hash of the file's bytes, uniform over its
# range whatever the file is) begins with one of these hex digits, 4 in 16 of the release. Prefixes 3, 8 and a are in
# band with the release in every month (3 and a: the two whose monthly benign and malicious counts stay closest to the
# median prefix); prefix 1 is not taken, as it shares prefix 0's benign batches of 2017 and 2018.
SAMPLE_PREFIXES = ("0", "3", "8", "a")
VECTOR_FILES = tuple(f"ember_v2_vectors_sha256_{prefix}.parquet" for prefix in SAMPLE_PREFIXES)
COUNTS_FILE = "release_counts.json"
N_VALUES = 2381  # the EMBER feature version 2 vector
TAGS = ("adware", "flooder", "ransomware", "dropper", "spyware", "packed", "crypto_miner", "file_infector",
        "installer", "worm", "downloader")  # fmt: skip

# The EMBER feature version 2 layout (ember/features.py of github.com/elastic/ember, PEFeatureExtractor with
# feature_version=2: byte histogram, byte-entropy histogram, strings, general, header, section, imports, exports,
# data directories). The data directories are read by position, in the PE format's order.
DATA_DIRECTORIES = (
    "EXPORT", "IMPORT", "RESOURCE", "EXCEPTION", "SECURITY", "BASERELOC", "DEBUG", "COPYRIGHT", "GLOBALPTR", "TLS",
    "LOAD_CONFIG", "BOUND_IMPORT", "IAT", "DELAY_IMPORT", "COM_DESCRIPTOR",
)  # fmt: skip
HEADER_OPTIONAL = (
    "major_image_version", "minor_image_version", "major_linker_version", "minor_linker_version",
    "major_operating_system_version", "minor_operating_system_version", "major_subsystem_version",
    "minor_subsystem_version", "sizeof_code", "sizeof_headers", "sizeof_heap_commit",
)  # fmt: skip
# The names EMBER v2 hashes for the three one-name header fields, `str(<lief enum>).split(".")[-1]`: exactly the names
# LIEF 0.9.0 gives them (`to_string` in src/PE/EnumToString.cpp; ember's version 2 names that LIEF version), and "???"
# for a code LIEF does not name (pybind11's "???" and LIEF's "Out of range" hash to the same bin and sign). ARM64 is
# not among them (0.9.0 leaves it unnamed, 0.10.0 names it), RISCV128 is. A file LIEF cannot parse gets the empty
# string in all three.
HASHED_NAMES = {
    "machine": (
        "UNKNOWN", "AM33", "AMD64", "ARM", "ARMNT", "EBC", "I386", "IA64", "M32R", "MIPS16", "MIPSFPU",
        "MIPSFPU16", "POWERPC", "POWERPCFP", "R4000", "RISCV32", "RISCV64", "RISCV128", "SH3", "SH3DSP", "SH4", "SH5",
        "THUMB", "WCEMIPSV2", "INVALID", "???",
    ),
    "subsystem": (
        "UNKNOWN", "NATIVE", "WINDOWS_GUI", "WINDOWS_CUI", "OS2_CUI", "POSIX_CUI", "NATIVE_WINDOWS", "WINDOWS_CE_GUI",
        "EFI_APPLICATION", "EFI_BOOT_SERVICE_DRIVER", "EFI_RUNTIME_DRIVER", "EFI_ROM", "XBOX",
        "WINDOWS_BOOT_APPLICATION", "???",
    ),
    "magic": ("PE32", "PE32_PLUS", "???"),
}  # fmt: skip
HASHED_HEADER_COLUMNS = {
    "machine": "header_coff_machine",
    "subsystem": "header_optional_subsystem",
    "magic": "header_optional_magic",
}
# The hashed bins no name of the sampled files falls into: 0 in every file (checked on the prepared files of the four prefixes, 2026-12-13).
CONSTANT_COLUMNS = (
    "header_characteristics_hash_1", *(f"header_dll_characteristics_hash_{i}" for i in (2, 6, 9)),
    *(f"section_entry_name_hash_{i:02d}" for i in (6, 16, 19, 24, 40, 48)),
    *(f"section_entry_props_hash_{i:02d}" for i in (1, 3, 5, 6, 7, 11, 12, 15, 16, 17, 19, 24, 26, 27, 29, 30, 31, 33,
                                                    38, 39, 41, 43, 44)),
)  # fmt: skip
FLAGS = ("general_has_debug", "general_has_relocations", "general_has_resources", "general_has_signature",
         "general_has_tls")  # fmt: skip
# The hashed bins that hold one flag name each, so the column is that flag and nothing else (CLEAN-12, CLEAN-14):
# five of the fifteen COFF characteristics and five of the eleven DLL characteristics of LIEF 0.9.0's lists. The flag
# is set where the value is not 0 (the sign is the hasher's, -1 for eight of them and +1 for two).
SINGLE_FLAGS = {
    "header_characteristics_hash_0": "header_characteristic_dll",
    "header_characteristics_hash_2": "header_characteristic_32bit_machine",
    "header_characteristics_hash_5": "header_characteristic_line_nums_stripped",
    "header_characteristics_hash_7": "header_characteristic_bytes_reversed_hi",
    "header_characteristics_hash_9": "header_characteristic_removable_run_from_swap",
    "header_dll_characteristics_hash_0": "header_dll_characteristic_guard_cf",
    "header_dll_characteristics_hash_4": "header_dll_characteristic_force_integrity",
    "header_dll_characteristics_hash_5": "header_dll_characteristic_no_bind",
    "header_dll_characteristics_hash_7": "header_dll_characteristic_appcontainer",
    "header_dll_characteristics_hash_8": "header_dll_characteristic_no_seh",
}


def vector_columns() -> list[str]:
    """The names of the 2,381 values of the EMBER feature version 2 vector, in the order of the release."""
    cols = [f"byte_histogram_{i:03d}" for i in range(256)]
    cols += [f"byte_entropy_histogram_e{h:02d}_b{b:02d}" for h in range(16) for b in range(16)]
    cols += ["strings_count", "strings_mean_length", "strings_printables"]
    cols += [f"strings_char_share_{0x20 + i:02x}" for i in range(96)]
    cols += ["strings_char_entropy", "strings_n_paths", "strings_n_urls", "strings_n_registry", "strings_n_mz"]
    cols += ["general_size", "general_vsize", "general_has_debug", "general_n_exports", "general_n_imports",
             "general_has_relocations", "general_has_resources", "general_has_signature", "general_has_tls",
             "general_n_symbols"]  # fmt: skip
    cols += ["header_coff_timestamp"] + [f"header_coff_machine_hash_{i}" for i in range(10)]
    cols += [f"header_characteristics_hash_{i}" for i in range(10)]
    cols += [f"header_optional_subsystem_hash_{i}" for i in range(10)]
    cols += [f"header_dll_characteristics_hash_{i}" for i in range(10)]
    cols += [f"header_optional_magic_hash_{i}" for i in range(10)]
    cols += [f"header_optional_{c}" for c in HEADER_OPTIONAL]
    cols += ["section_count", "section_n_zero_size", "section_n_empty_name", "section_n_read_execute",
             "section_n_write"]  # fmt: skip
    for block in ("size", "entropy", "vsize", "entry_name", "entry_props"):
        cols += [f"section_{block}_hash_{i:02d}" for i in range(50)]
    cols += [f"imports_library_hash_{i:03d}" for i in range(256)]
    cols += [f"imports_function_hash_{i:04d}" for i in range(1024)]
    cols += [f"exports_hash_{i:03d}" for i in range(128)]
    for name in DATA_DIRECTORIES:
        cols += [f"datadir_{name.lower()}_size", f"datadir_{name.lower()}_virtual_address"]
    if len(cols) != N_VALUES or len(set(cols)) != N_VALUES:
        raise ValueError(f"the EMBER v2 vector has {N_VALUES:,} distinct values, not {len(cols)}")
    return cols


# A reader of the LMDB file's main database, written out so the build needs no lmdb or msgpack package (the LMDB
# format of lmdb.h: 4,096-byte pages, a B+tree of branch and leaf pages, a value too large for its leaf page on
# overflow pages). Each value is a feature vector, serialised with msgpack as {0: [2,381 float64]} and compressed with
# zlib (the release's README).
LMDB_PAGE = 4096
MSGPACK_HEADER = b"\x81\x00\xdc" + N_VALUES.to_bytes(2, "big")
MSGPACK_VALUES = np.dtype([("marker", "u1"), ("value", ">f8")])
HEX = "0123456789abcdef"


def _lmdb_root(m: mmap.mmap) -> int:
    """The root page of the main database, from the newer of the two meta pages."""
    metas = []
    for i in range(2):
        base = i * LMDB_PAGE + 16
        if struct.unpack_from("<I", m, base)[0] != 0xBEEFC0DE:
            raise ValueError("not an LMDB file")
        txnid = struct.unpack_from("<Q", m, base + 128)[0]
        root = struct.unpack_from("<Q", m, base + 24 + 48 + 40)[0]
        metas.append((txnid, root))
    return max(metas)[1]


def lmdb_locate(m: mmap.mmap, lo: bytes, hi: bytes) -> list[tuple[bytes, int, int]]:
    """(key, byte offset of the value, its size) of every entry with ``lo <= key < hi``, in key order."""
    out: list[tuple[bytes, int, int]] = []
    stack = [_lmdb_root(m)]
    while stack:
        base = stack.pop() * LMDB_PAGE
        flags, lower = struct.unpack_from("<HH", m, base + 10)
        offsets = struct.unpack_from(f"<{(lower - 16) // 2}H", m, base + 16)
        nodes = []
        for off in offsets:
            lo16, hi16, node_flags, key_size = struct.unpack_from("<HHHH", m, base + off)
            nodes.append((bytes(m[base + off + 8 : base + off + 8 + key_size]), lo16, hi16, node_flags, base + off))
        if flags & 0x01:  # a branch page: child i holds the keys from its key (the first: from the start) to the next
            children = []
            for i, (key, lo16, hi16, node_flags, _) in enumerate(nodes):
                start = key if i else b""
                end = nodes[i + 1][0] if i + 1 < len(nodes) else None
                if start < hi and (end is None or end > lo):
                    children.append(lo16 | (hi16 << 16) | (node_flags << 32))
            stack.extend(reversed(children))
        elif flags & 0x02:  # a leaf page: the value inline, or on overflow pages (node flag F_BIGDATA)
            for key, lo16, hi16, node_flags, at in nodes:
                if lo <= key < hi:
                    data_at = at + 8 + len(key)
                    if node_flags & 0x01:
                        data_at = struct.unpack_from("<Q", m, data_at)[0] * LMDB_PAGE + 16
                    out.append((key, data_at, lo16 | (hi16 << 16)))
        else:
            raise ValueError(f"unexpected LMDB page flags {flags:#x}")
    return out


def decode_vector(m: mmap.mmap, offset: int, size: int) -> np.ndarray:
    """One feature vector as float32 (the values were float32 before msgpack wrote them as float64)."""
    raw = zlib.decompress(m[offset : offset + size])
    if raw[:5] != MSGPACK_HEADER or len(raw) != 5 + 9 * N_VALUES:
        raise ValueError("a feature vector that is not a msgpack array of 2,381 values")
    values = np.frombuffer(raw, dtype=MSGPACK_VALUES, offset=5)
    if not (values["marker"] == 0xCB).all():
        raise ValueError("a feature value that is not a float64")
    out = values["value"].astype(np.float32)
    if not (out.astype(np.float64) == values["value"]).all():
        raise ValueError("a feature value that is not a float32")
    return out


def _next(prefix: str) -> str:
    """The smallest key after every key that begins with the hex ``prefix`` (below f...f)."""
    return format(int(prefix, 16) + 1, "x").zfill(len(prefix))


def extract_vectors(lmdb_path: Path, out_path: Path, prefix: str, threads: int = 4) -> int:
    """Write the vectors of the keys that begin with ``prefix`` to a parquet file (sha256 and 2,381 float32 values).

    The key range is cut into 16 parts by the next hex digit; each part is read in the order of the file (its values
    lie anywhere in the 77 GB file) and written in key order, so the file is the same on every run. Returns the count.
    """
    import pyarrow as pa
    import pyarrow.parquet as pq

    schema = pa.schema([("sha256", pa.string())] + [(f"v{i:04d}", pa.float32()) for i in range(N_VALUES)])
    with open(lmdb_path, "rb") as handle, mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ) as m:

        def part(digit: str) -> tuple[list[str], np.ndarray]:
            end = prefix + HEX[HEX.index(digit) + 1] if digit != "f" else _next(prefix)
            located = lmdb_locate(m, (prefix + digit).encode(), end.encode())
            values = np.empty((len(located), N_VALUES), dtype=np.float32)
            for i in sorted(range(len(located)), key=lambda i: located[i][1]):
                values[i] = decode_vector(m, located[i][1], located[i][2])
            return [key.decode("ascii") for key, _, _ in located], values

        rows = 0
        tmp = out_path.with_suffix(".tmp")
        with pq.ParquetWriter(tmp, schema, compression="zstd") as writer, ThreadPoolExecutor(threads) as pool:
            for first in range(0, len(HEX), threads):
                for keys, values in pool.map(part, HEX[first : first + threads]):
                    arrays = [pa.array(keys, pa.string())] + [pa.array(values[:, j]) for j in range(N_VALUES)]
                    writer.write_table(pa.Table.from_arrays(arrays, schema=schema))
                    rows += len(keys)
    tmp.rename(out_path)
    return rows


def release_counts(meta_db: Path, prefixes: tuple[str, ...], n_vectors: int) -> dict:
    """Counts over the whole release for the decisions: the detection counts by label, the release's split sizes, and
    the sampled files with and without a feature vector.
    """
    con = sqlite3.connect(f"file:{meta_db}?mode=ro", uri=True)
    try:
        meta = pd.read_sql_query("select substr(sha256, 1, 1) as first, is_malware, rl_fs_t, rl_ls_const_positives "
                                 "from meta", con)  # fmt: skip
    finally:
        con.close()
    period = np.where(
        meta["rl_fs_t"] <= TRAIN_VALIDATION_SPLIT,
        "train",
        np.where(meta["rl_fs_t"] < VALIDATION_TEST_SPLIT, "validation", "test"),
    )
    detections = meta.groupby(["is_malware", "rl_ls_const_positives"]).size()
    splits = meta.groupby([period, meta["is_malware"]]).size()
    sample = meta[meta["first"].isin(prefixes)].groupby("is_malware").size()
    return {
        "detections_by_label": [[int(a), int(b), int(n)] for (a, b), n in detections.items()],
        "release_splits_by_label": [[str(a), int(b), int(n)] for (a, b), n in splits.items()],
        "sample_files_by_label": [[int(a), int(n)] for a, n in sample.items()],
        "sample_vectors": n_vectors,
        "first_seen_min_max_count": [float(meta["rl_fs_t"].min()), float(meta["rl_fs_t"].max()), len(meta)],
    }


def _hashed_pattern(name: str) -> tuple[int, int]:
    """The bin and sign scikit-learn's FeatureHasher(10, input_type="string") gives one name, as ember hashes it."""
    from sklearn.feature_extraction import FeatureHasher

    hashed = FeatureHasher(10, input_type="string").transform([[name]]).toarray()[0]
    (j,) = np.flatnonzero(hashed)
    return int(j), int(hashed[j])


def _block_patterns(block: np.ndarray) -> list[tuple[int, int]]:
    """The bin and sign of each row of a one-name block (exactly one entry of +1 or -1 per row)."""
    nonzero = block != 0
    if not (nonzero.sum(axis=1) == 1).all() or not np.isin(block[nonzero], (-1.0, 1.0)).all():
        raise ValueError("a one-name header block without exactly one entry of +1 or -1")
    j = nonzero.argmax(axis=1)
    sign = np.sign(block[np.arange(len(block)), j]).astype(int)
    return list(zip(j.tolist(), sign.tolist(), strict=True))


def decode_hashed_name(block: np.ndarray, names: tuple[str, ...]) -> list[str]:
    """A one-name field hashed into 10 signed bins turned back into the names that hash to the row's bin and sign,
    joined by " / " where several names share one ("R4000 / RISCV128"); "???" reads "unnamed". A level is a hash
    bucket's name list, not a parsed name: every name it holds is a possible reading of the file's field.
    """
    levels: dict[tuple[int, int], list[str]] = {}
    for name in names:
        levels.setdefault(_hashed_pattern(name), []).append(name.replace("???", "unnamed"))
    patterns = _block_patterns(block)
    unknown = sorted(set(patterns) - set(levels))
    if unknown:
        raise ValueError(f"hashed header patterns that no name gives: {unknown}")
    return [" / ".join(levels[p]) for p in patterns]


class SorelMaliciousPe1m(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Is a Windows program file malicious, judged from its contents alone when a security vendor's telemetry "
            "first sees it?"
        ),
        use_case=(
            "A security vendor's static detector scores each Windows program the first time it meets it, without "
            "running it, and blocks or quarantines the ones it calls malicious at a low false-alarm rate; the model is "
            "refit on newer files as malware changes (SOREL-20M, Sec. 1), for example every month."
        ),
        row=(
            "One Windows program file (PE) first seen in ReversingLabs' telemetry between 1 January 2017 and 11 April "
            "2019, from the SOREL-20M release of Sophos and ReversingLabs: four fixed sixteenths of its files, those "
            "whose SHA-256 begins with 0, 3, 8 or a (4,876,749 files prepared, of which 4,465,222 are rows)."
        ),
        predicted=(
            "Whether Sophos labels the file malicious. In the release every malicious file has five or more antivirus "
            "detections and every benign one at most one, so files with two to four were left out; the labels were "
            "final at the release in December 2020, about 20 months after the newest file was first seen and longer "
            "for every other file."
        ),
        known=(
            "The EMBER (version 2) features computed from the file's bytes: byte and byte-entropy histograms, string "
            "statistics, file and header fields, sections, imported and exported names folded into hashed bins, data "
            "directories; and the time it was first seen."
        ),
        split=(
            "Each test window is 30 days of the release's test period (12 January to 11 April 2019), and each trains "
            "on the files first seen 90 days or more before the window starts, whose labels a detector refit then "
            "would hold (2,598,196 to 3,413,037 files, 53% to 70%); a benchmark fits on a million of each, drawn "
            "at random from the newest year before the window."
        ),
        changes=(
            "We use four fixed sixteenths of the files and test on three 30-day windows that together are the release's "
            "test set, each training on the files first seen 90 days or more before it (the release's split has no "
            "gap); the hashed machine, subsystem and PE type are turned back into their names."
        ),
        fit="approximate",
        fit_reason=(
            "The features come from the file alone and exist when it is first seen; its hour and weekday carry "
            "ReversingLabs' feed rhythm. But the labels leave out files with two to four detections (`Selection "
            "Bias`): malicious test files are clear cases, while benign files at low false positive rates are mostly "
            "files one vendor flags; the malicious share follows the release's sampling."
        ),
    )

    # Dataset
    unique_name = "sorel_malicious_pe_1m"
    domain = "technology & internet"
    sources = (
        Source(
            role="publication",
            platform="Other",  # Sophos's public S3 bucket, listed in the AWS Open Data registry; code and README on GitHub
            url="https://registry.opendata.aws/sorel-20m/",
            license=(
                "SOREL-20M Terms and Conditions of Use (Sophos): for security research on malware detection; no "
                "redistribution of the content or of works derived from it. Code: Apache-2.0"
            ),
            year="2020",
            bibtex="""
                @misc{harang2020sorel20m,
                  title={{SOREL-20M}: A Large Scale Benchmark Dataset for Malicious {PE} Detection},
                  author={Richard Harang and Ethan M. Rudd},
                  year={2020},
                  eprint={2012.07634},
                  archivePrefix={arXiv},
                  primaryClass={cs.CR},
                }
            """,
        ),
    )
    data_tags = ()
    split_leaf = "L-ORDER.windows"
    download_description = """
        We download the release's index `meta.db` (3.8 GB) and the EMBER feature LMDB `ember_features/data.mdb` (76.9 GB) from Sophos's public S3 bucket; no credentials are needed. The LMDB is downloaded whole: its pages lie in the order the entries were written, so the vectors of a sample are spread over the whole file. Not needed: the 515 GB `pe_metadata` LMDB (nested per-file pefile dumps with name lists of varying length, which no detector reads as columns; the EMBER vector is the release's tabular form of the same headers), the 8 TB of malware binaries, the 172 GB `lightGBM-features` arrays (the same values without the SHA-256 or the time) and `baselines/`, the authors' model checkpoints and result files, which the build does not read (one of its checkpoints reproduces their published score in the notes below). `_prepare_raw_files` then reads the sampled vectors of the four prefixes (about 45 minutes from a network disk).

        D=local-data-warehouse/sorel_malicious_pe && mkdir -p $D/ember_features && cd $D
        aws s3 cp --no-sign-request s3://sorel-20m/09-DEC-2020/processed-data/meta.db .
        aws s3 cp --no-sign-request s3://sorel-20m/09-DEC-2020/processed-data/ember_features/data.mdb ember_features/
        # or over https: https://sorel-20m.s3.amazonaws.com/09-DEC-2020/processed-data/meta.db (and .../ember_features/data.mdb)
        # S3 ETags (MD5 of the 8 MiB parts): meta.db f1a8b94f82855126f1fc75491abb7d79-452, data.mdb d85369833ea82488bc98c1daa8fefc56-9164
    """
    curation_comments = """
        We start with `meta.db` (per file: the SHA-256, the label `is_malware`, the first-seen time `rl_fs_t`, the detection count and 11 behaviour tags) and the LMDB `ember_features/data.mdb` (one EMBER version 2 vector per file) of the SOREL-20M release (Sophos and ReversingLabs, 9 December 2020). `_prepare_raw_files` reads the vectors of the sampled files with an LMDB reader written out in `dataset.py` (no lmdb or msgpack package). The authors' LightGBM baseline (seed 0, from the release) scores our vectors of the 8,199 test files of an exploration sample exactly as its published results do (largest difference 1e-16; ROC AUC 0.982, Fig. 5: 0.981 over five seeds), and 0.71 with the values shifted by one column.

        - The prediction point is the file's first sighting in ReversingLabs' telemetry (`rl_fs_t`, UTC, to the minute), standing for the moment a detector first meets the file. Every feature is computed from the file's bytes, which exist then; the label comes from antivirus detections and Sophos's rules later.
        - Rows: four fixed sixteenths of the release, the files whose SHA-256 begins with 0, 3, 8 or a (the sample, below). Files without a feature vector (335,120 of the release's 19,724,997, 3.0% of the benign and 0.4% of the malicious files; EMBER could not process them, the repository's `shas_missing_ember_features.json`) are not in the LMDB and not rows: no task row without the input (USE-7), as in the authors' splits, whose Table 1 counts (12,699,013 / 2,495,801 / 4,195,063 files) we match exactly. The paper's text gives 2,495,822 and 4,195,042, 21 files apart; its table adds up to our counts.
        - The sample: before the split, `_prepare_raw_files` keeps four fixed sixteenths of the release: the files whose SHA-256 (the hash of the file's bytes) begins with 0, 3, 8 or a, 4,876,749 of the 19,389,877 files with a feature vector (1,251,351, 1,211,395, 1,208,707 and 1,205,296), of which 4,465,222 are rows. The size is the curator's (2026-12-13, replacing the two sixteenths of 2026-12-12): the largest sample whose build, checks and probes fit in the memory available. Known limit: preparing the vectors peaks at 94 GiB, the dataset check at 180 GiB and the leak and task probes at 611 GiB, which a re-check needs too; the whole release (four times these rows) would not fit with the probes. A sample before the windows is an exception to the row-budget protocol, which would keep every train row. What the sample costs is the test windows' resolution, not training rows: about 214 to 254 false positives bound the scored region in each window (214,198 to 253,863 benign test files); on the sixteenth of prefix 0 (54 to 65) the bootstrap SE of the partial ROC AUC was 0.0024 to 0.0063 per tree family and on 5/16 of the release 0.0010 to 0.0029, while on the three windows that ship it is 0.0012 to 0.0024 per tree family, whether single files or near-copy groups are resampled (metric reason, 2026-12-16). The hash is independent of the file, but the release's benign files of July-August 2017 and June-July 2018 came in batches favouring low SHA-256 values, so prefix 0 holds about 40,000 more benign training files than the average prefix (up to 4.2 times the median prefix's benign files in a month); prefixes 3, 8 and a stay in band with the release every month (benign and malicious files a month 0.93 to 1.14 times the median prefix's; 3 and a are the two closest to it, prefix 8 was taken first), and prefix 1, which shares prefix 0's batches (up to 1.40 times), is not taken. The sampled files are 50.83% malicious (prefix 0 49.46%, 3 51.18%, 8 51.33%, a 51.38%) against 51.16% for the release's files with a vector; the shipped table is 51.72% malicious (2,309,301 of 4,465,222), as the gap months that fall out of every split are the benign-heavy ones. The test windows are unaffected (benign ratio of prefix 0 to the other prefixes 1.00 to 1.08). The 2,381 float32 values per file take 46 GB in memory. With the 90-day gap (splits comment) every train side (2,598,196 to 3,413,037 files) is over the 1M row budget, so the dataset ships as this `_1m` version: each train side keeps every file and a benchmark sub-samples it to 1M before a fit, drawn at random from the newest year before the window; every test window (305,132 to 396,553 files) is under the 500k test budget and kept whole. The files first seen from 13 December 2018 to 12 January 2019 (411,527) fall in the gap of every window: they are in no split and in no table.
        - Out, as known only after the first sighting or taken from the label (LEAK-10): `rl_ls_const_positives`, the number of antivirus vendors detecting the file in ReversingLabs' telemetry ("at the time of collection", abstract), and the 11 behaviour tags (token counts parsed from the vendors' detection names). The count splits the labels without overlap: benign 0 or 1, malicious 5 or more, no file with 2 to 4 (decision below). Out too: `sha256` (an identifier, CLEAN-3) and `rl_fs_t` (now the date `first_seen`).
        - Repair (CLEAN-12): EMBER v2 hashes the machine, the subsystem and the PE type (magic) into 10 bins each, one entry of +1 or -1 per file. We turn each back into the names that hash to the file's bin and sign: exactly the names LIEF 0.9.0 gives these fields (LIEF is the parser of EMBER v2; ARM64 is not among them, RISCV128 is), with "unnamed" for a code LIEF does not name, joined by " / " where names share one ("R4000 / RISCV128", "WINDOWS_GUI / XBOX"); missing for the 489 files LIEF could not parse (142 benign, 347 malicious, 0.01% of the rows; all three fields hashed the empty string). A level is a hash bucket's name list, not a parsed name: every name it holds is a possible reading of the file's field. These files hold 0 in every other header, section and import value, EMBER's value for a file it cannot parse: a proxy for missing (CLEAN-10), kept as the authors' vector holds it; the five yes/no flags are categories, so there they read "No" for the same reason, where EMBER simply wrote 0 into all 1,701 parse-dependent values of those rows. The zeros stay as the authors' vector holds them, as `ember2024_malware_detection` keeps its 910. The 30 hashed columns leave.
        - Note: the two characteristics blocks are hashed name lists, not one-name fields, so they are read bin by bin. Ten bins hold exactly one name of LIEF 0.9.0's lists and therefore read one to one: five of the fifteen COFF characteristics (`DLL`, `CHARA_32BIT_MACHINE`, `LINE_NUMS_STRIPPED`, `BYTES_REVERSED_HI`, `REMOVABLE_RUN_FROM_SWAP`) and five of the eleven DLL characteristics (`GUARD_CF`, `FORCE_INTEGRITY`, `NO_BIND`, `APPCONTAINER`, `NO_SEH`); they ship as named yes/no categories, as the sibling `ember2024_malware_detection` ships the same flags, and the file's share with each set is 0.16% to 88.4% (Andrej, 2026-12-16, review issue 12). The remaining bins hold two or more names and stay numeric. Four of them hold names of opposite sign, which cancel, so a file with both looks like a file with neither: `RELOCS_STRIPPED` against `EXECUTABLE_IMAGE`, `LARGE_ADDRESS_AWARE` and `BYTES_REVERSED_LO` (COFF bin 3), `AGGRESSIVE_WS_TRIM` against `DEBUG_STRIPPED` (bin 6), `NET_RUN_FROM_SWAP` against `SYSTEM` (bin 8), and in the DLL block `HIGH_ENTROPY_VA` and `DYNAMIC_BASE` against `NO_ISOLATION` (bin 1) and `TERMINAL_SERVER_AWARE` against `NX_COMPAT` and `WDM_DRIVER` (bin 3); `LOCAL_SYMS_STRIPPED` and `UP_SYSTEM_ONLY` share COFF bin 4 at one sign, so there the two add. The other hashed blocks (the section sizes, entropies and virtual sizes by section name, the entry section's name and properties, the imported libraries and functions, the exports) and the byte, byte-entropy and character histograms ship as plain numeric columns, as the authors vectorise them. Only the malicious binaries are released ("Benign files are excluded due to potential intellectual property concerns", Sec. 5, footnote 3), so this vector is the only representation of every file, and the field's detectors (the authors' LightGBM and neural network) read it as columns. They are no spectrum (CLEAN-26): no axis of a physical measurement and no field default to process them by. ember2024_malware_detection ships its version 3 vector the same way. Two data-directory names do not say what they hold: `datadir_security_*` is the certificate table (the Authenticode signature) and `datadir_copyright_*` the reserved Architecture directory.
        - Dtypes (CLEAN-14): categorical for the decoded machine, subsystem and PE type and for the five yes/no flags (`general_has_debug`, `_relocations`, `_resources`, `_signature`, `_tls`; 0 or 1 only); the first sighting a date; numbers for the rest, float32 as the authors' vector (integers above 2^24, such as sizes, are rounded there). `header_coff_timestamp` stays a number: the compile time the file states, which a file can fake. Its 0 (1.90% of the files) and its dates after the first sighting (2.64%) are what the file states and stay as they are.
        - We drop 33 hashed bins that are 0 in every sampled file (CLEAN-5): no name of these files hashes into them (one of the header characteristics, three of the DLL characteristics, six of the entry section's name and 23 of its properties).
        - Note: `first_seen` stays a feature, as in ember2024_malware_detection: the time of arrival is known when the file arrives. Its hour and weekday alone separate the classes at ROC AUC 0.57 to 0.63 out of time (0.605 to 0.629 for the hour on the shipped sample; malicious and benign files reach the telemetry at different hours). With the vector it is worth more than the sixteenth's figures said: dropping the first sighting costs 0.0068, 0.0042 and 0.0176 partial ROC AUC (oldest window first; 200,000 training rows a window, untuned LightGBM, one seed) and 0.0051, 0.0034 and 0.0059 in a second setup whose refit noise spans 0.0041, while the plain ROC AUC moves by 0.0002, so the whole effect sits in the scored region.
        - Exact copies of the vector are kept: 1,110 files (0.025%) share 411 vectors, none with both labels, and 6, 15 and 4 test files of the three windows (newest first; 25 of 1,052,185 test rows) have a copy in their train side. They are distinct files the vector cannot tell apart (LEAK-19, as hiva_agnostic and ember2024_malware_detection), too few to matter.
        - Near copies across the windows are natural look-alikes and kept (LEAK-42, SPLIT-13; the shares are the shipped windows', the with/without scores below were measured on the sixteenth of prefix 0, 2026-12-04): malware comes in families of near-identical variants the release does not label, and a detector refit on earlier files meets new variants of families it was trained on, which the temporal split tests. A near copy is a test file whose nearest file in the window's training side lies within distance 0.5 (standardised vector, the 8 categoricals one-hot, the first sighting left out; below 0.5 the nearest file's label agrees in 99.6% of cases or more in every window, beyond that less, against a median nearest distance of 5.5 to 6.3 against the whole train side and 7.0 to 7.4 against the million a benchmark fits on). On the shipped windows, 14.2%, 15.0% and 13.6% of the test files (newest first, 10,000 sampled a window) have one in the million a benchmark fits on: 13.3%, 13.1% and 11.5% of the benign and 16.7%, 19.4% and 17.0% of the malicious files, with the same label in 99.8 to 99.9% of cases. Against the whole train side the shares are 17.6%, 18.7% and 16.3% (17.3%, 17.6% and 15.0% of the benign, 18.3%, 21.4% and 18.3% of the malicious files, same label in 99.6 to 99.8% of cases), so the share grows with the training pool: a benchmark that fits on the million sees about a fifth fewer look-alikes than one that trains on the whole side. Untuned LightGBM scores 0.9968, 0.9971 and 0.9974 ROC AUC on all test files and 0.9961, 0.9966 and 0.9968 without them; the partial ROC AUC up to 0.1% moves from 0.933, 0.942 and 0.950 to 0.934, 0.938 and 0.943. The other families lose 0.0003 to 0.0015 ROC AUC and 0.005 to 0.018 partial ROC AUC, and the order of five families is the same with and without them in every window under both metrics. At a looser distance of 3 (agreement 98.8 to 99.4%) the share is 31 to 33% of the million and 35 to 39% of the whole train side. The share counts look-alikes in the training pool only; the near-copy distance is ours, as the release has no family label or similarity hash. Cf. ember2024_malware_detection (near copies kept with their share) and naticusdroid_android_permissions_dataset (retired: siblings on both sides of a random split).
        - Anomaly: the share of malicious files follows the release's collection, not what a detector meets. On the shipped sample 74-93% of the files a month from March 2017 to May 2018 are malicious (22-29% in January and February 2017), 55% in June and July 2018 and 26-40% from September 2018 on, when the weekly count of the release rose from about 80,000 to 400,000 files (61,793 to 98,317 a week in August 2018, 346,028 to 431,176 in January 2019; the shipped sample peaks at 119,141). The paper does not say how the files were selected. January and February 2017 look like a different intake (0.7% of the files, 22-29% malicious, median 8 and 13 detections), too few to move a score, and mostly .NET assemblies: 61% and 67% of those files carry a COM descriptor directory, against 4-22% in every later month.
        - Anomaly: how the labels were set is not published ("a combination of non-public, internal information as well as a number of static rules and analyses", README FAQ). On the data they agree with a threshold on the detection count, and the files of two to four detections are missing, as in EMBER and EMBER2024 (USE-5: kept, fit approximate): `Selection Bias` (the curator, 2026-12-12, with ember2024_malware_detection). The excluded files have a true class and reach a deployed detector, unlike rows that have no outcome (adware, potentially unwanted programs, fresh droppers). The malicious test files are clear cases (5 or more detections), but the benign side keeps the files one vendor flags, and they are most of the benign files the low false positive rates read: 77-97% of the benign files above the threshold at a 0.1% false positive rate have one detection for the tree families (59-66% for an MLP), against 43-46% of all benign test files; leaving them out raises the partial ROC AUC by 0.003 to 0.016 (trees) and 0.03 to 0.07 (MLP) and changes no family's place (five families, 3 windows, one seed, measured on the sixteenth of prefix 0). The two malware datasets' low-false-positive scores are not interchangeable for this reason: SOREL counts a file one vendor flags as benign, while `ember2024_malware_detection` requires zero detections after a rescan at least 30 days out, so the two regions are measured on differently grey clean populations.
        - Note: `ember2024_malware_detection` is the same task (static detection of Windows PE files) from another source, and no duplicate (PROV-4, PROV-7): VirusTotal files of 2023-2024 labelled by public engine counts, balanced per week, with the EMBER version 3 vector (2,568 values); here Sophos and ReversingLabs telemetry files of 2017-2019, labelled by Sophos, with the version 2 vector (2,381 values). The task's conventions are shared: the target `is_malicious` (No/Yes), the first sighting as the prediction point and the time column, and three monthly test windows after a gap of about the label delay (13 weeks there, the authors' 90-day label pull; 90 days here). They differ where the curator chose for EMBER2024 (2026-12-02): its windows are spread over August to December 2024 and it is scored by the partial ROC AUC up to a 0.5% false positive rate; here the windows are the release's test set and the metric the partial ROC AUC up to a 0.1% false positive rate, the end of the range the SOREL-20M paper names. Both enter (principles.md, Tensions: same task, another source; Lennart, 2026-11-08).
    """

    # Task
    target = "is_malicious"
    problem_type = "binary_classification"
    metric = Metric.from_context(
        "partial_roc_auc",
        params={"max_fpr": 0.001},
        reason=(
            "A detector is judged where it operates, at very low false positive rates: the paper names the dataset's "
            "purpose as performance 'at lower false positive rates (1 in 1000 or below)', which its size 'now allows "
            "us to evaluate with confidence' (arXiv 2012.07634, Sec. 1), so the score is the ROC AUC up to a 0.1% "
            "false positive rate, the end of that range (MET-7: a range of thresholds is scored threshold-free), in "
            "McClish's standardised form (a random ranking 0.5, a perfect one 1; `roc_auc_score(max_fpr=1e-3)`). The "
            "paper shows ROC curves of its baselines (Figs. 4 to 6; the release's plot.py labels each with its mean "
            "ROC AUC and reads the true positive rate at false positive rates of 1e-5 to 1e-1), several criteria side "
            "by side, none named as the one that decides (MET-5), so the metric is declared from context. Under the "
            "full ROC AUC four non-linear families score 0.997 to 0.999 and are ranked on the third decimal; up to "
            "0.1% they spread from 0.942 to 0.979 (linear 0.571; mean of the 3 windows, 2026-12-01, measured on the "
            "sixteenth of prefix 0). On the shipped windows the same holds more strongly: LightGBM 0.923, random "
            "forest 0.897 and a linear model 0.563, where their ROC AUC is 0.996, 0.993 and 0.974. The "
            "low-rate region is scored by no other metric of the collection at this bound (MET-10). The paper ties "
            "that confidence to its size ('validation sizes on the order of 3 to 4 million examples'), which a "
            "window here does not have: about 214 to 254 false positives bound the region in each window; on the "
            "sixteenth of prefix 0 (54 to 65) the bootstrap SE was about 0.003 per family and pairs within about "
            "0.006 were not reliably ordered (curator's choice, 2026-12-04; four sixteenths since 2026-12-13). On the "
            "three windows that ship, 500 resamples of the benign test files give a bootstrap SE per family of 0.0012 "
            "to 0.0015 (random forest), 0.0019 to 0.0022 (LightGBM) and 0.0061 to 0.0079 (a linear model), so the two "
            "tree families are ordered from about 0.004 apart and any pair holding the linear model from about 0.015. "
            "The release labels no malware family, so near-copies are grouped by our own key (equal `general_size`, "
            "`general_vsize`, `header_coff_timestamp`, `section_count` and `strings_count`): 234,366, 197,397 and "
            "228,746 groups over the benign test files of the three windows, 19,693 to 25,229 files of which sit in a "
            "group of more than one. Resampling those groups in place of single files leaves the resolution where it "
            "is (0.0012 to 0.0024 per family, the tree pair 0.0038 to 0.0046), so the near-copies do not widen it "
            "(2026-12-16). "
            "77-97% of the benign files above the threshold at 0.1% have one vendor detection (tree families)."
        ),
    )

    temporal = Temporal(
        on="first_seen",
        splits=TemporalSplits(
            window=30,
            unit="days",
            cutoffs=("2019-01-12 07:54:00", "2019-02-11 07:54:00", "2019-03-13 07:54:00"),
            gap=90,
        ),
    )
    splits_comment = """
        We test on three 30-day windows that together are the release's test set (files first seen from 12 January 2019, 07:54 UTC, the split time of the release's config.py, to 11 April 2019), newest first: from 13 March, 11 February and 12 January, each training on every file first seen 90 days or more before the window starts (to 13 December, 13 November and 14 October 2018). The length: the release has one test set of 88 days after a validation set of 43 days and names no refit cadence; 30-day windows are a monthly refit of the detector, and three windows are the fewest the protocol takes. Measured, 30 days is also the longest length that gives three windows above the training floor (45-day windows leave 64.8%, 53.0% and 41.2%) and the shortest that keeps a few hundred false positives in each window's scored region (14-day windows halve them). The gap: a file's label rests on antivirus detections that come in over weeks to months after its first sighting, so a detector refit at a window's start does not yet hold the labels of the newest files. The release gives no label date and no delay (meta.db holds only the first-seen time; the paper and README say only that the labels combine internal information with static rules, and the detection count is "at the time of collection"), so the delay is inferred: a vendor study cited by Miller et al. (2016) found 66% of malware detected within a day, 72% within a week and 93% within a month, so 7% of it is still undetected after 30 days; many studies wait four weeks for VirusTotal labels to settle (Zhu et al., 2020, who find flips beyond that); here a malicious label needs five or more vendors, which takes longer than the first detection; and EMBER2024, the same task with the same five-engine rule, labels a file from detections pulled 90 days or more after its first submission (ember2024_malware_detection uses a 13-week gap for it). Berlin and Saxe (2016), the paper the release cites for its recommended time split, proposes a delay of the same order and turns the inference into the source's own cited convention: it isolates the detector "for several months (e.g. 100 days)" before the test files are collected, for two reasons that are ours, that the vendors used to generate the labels may not have caught up with the new samples and that large vendors see new malware long before it appears publicly. With 90 days every window still trains on more than half of the files: the train sides hold 2,598,196, 2,994,046 and 3,413,037 files (53.3%, 61.4% and 70.0% of 4,876,749); a 120-day gap would leave the oldest 43.9%, and so would any earlier 30-day window at a 90-day gap. The three windows do not walk back further because they are the release's own test set (SPLIT-19): a fourth window would test files the release puts in its validation and training periods, which is the reason that does not depend on how much of the release we sample. At this sample size the training floor no longer bounds what a model is fitted on in any case: every candidate down to 37.4% of the files still holds more than the 1,000,000 rows a benchmark fits on (Andrej, 2026-12-16, review issue 10). The gap is the task's largest lever under the declared metric, measured at the shipped size with every fit on exactly 1,000,000 rows (LightGBM, 300 trees, one seed; newest window first): no gap scores +0.0215, +0.0254 and +0.0374 partial ROC AUC above the 90-day gap, and a 30-day gap +0.0152, +0.0197 and +0.0230, against the 0.026 between this round's best and second-best model family (LightGBM 0.9226, random forest 0.8970). On 200,000 training rows a window the same comparison gives +0.0179, +0.0168 and +0.0168 (oldest window first) for no gap but +0.0190, +0.0038 and -0.0043 for the 30-day gap, so the 30-day figure depends on the training size. At the shipped size every fit sees the same 1,000,000 rows, so what the gap costs is the age of the training data, not a loss of rows. It stays 90 days because the gap is set by the label's delay, not by its cost (the curator, 2026-12-04 and 2026-12-12). Every label is final in the release (December 2020), which does not make it known at a window's start. The files of the 90 days before each window (1,113,212 to 1,227,071) are in no train side of that window; the oldest window's are the autumn months of the fivefold rise in volume, so its train side is 65.9% malicious against 55.9% without the gap (the newest 57.7%). Protocol: each test row is predicted from the training rows of its own fold and its own features only; no feature or model step may read rows outside the split's two sides, such as the files first seen in the window's 90-day gap or after it, which are other folds' rows. That is the strongest channel measured here: at equal training size, training on the gap rows is worth +0.0315, +0.0165 and +0.0147 partial ROC AUC (newest window first) and the rows after the window another +0.0171 and +0.0236 in the two windows that have them (600,000, 526,280 and 456,775 training rows, scored on the full test windows), against a refit-noise range of 0.0041 and the 0.026 between this round's best and second-best model family. Each test window keeps all of its 305,132 to 396,553 sampled files (under the 500k test budget); each train side keeps all of its files and is above the 1M train budget, so the dataset ships as a `_1m` version and a benchmark sub-samples each train side to 1M before a fit, drawn at random from the newest year before the window. The pool matters here: the oldest window's newest year holds about 1.95M files at about 62% malicious, against 65.9% for the whole side.
    """
    accepted_check_warnings = {
        "dataset_missing_value_sentinel": (
            "the -1 values are signed counts of EMBER's hashing trick (FeatureHasher alternate_sign: user32.dll hashes "
            "to imports_library_hash_030 with sign -1), not a missing code; the same holds for LOCAL_SYMS_STRIPPED in "
            'header_characteristics_hash_4, the "." opening most section names in section_entry_name_hash_03 and '
            "MEM_EXECUTE in section_entry_props_hash_13 (Andrej, 2026-12-04)"
        ),
    }
    prepared_raw_files = (*VECTOR_FILES, COUNTS_FILE)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # The feature vectors of the sampled files, one parquet file per prefix, read from the 77 GB LMDB with 4
        # threads (4 minutes a prefix when the file is in the page cache, about 40 from a network disk), and counts
        # over the whole release for the decisions.
        lmdb = raw_dir / "ember_features" / "data.mdb"
        n = sum(extract_vectors(lmdb, raw_dir / name, p) for p, name in zip(SAMPLE_PREFIXES, VECTOR_FILES, strict=True))
        counts = release_counts(raw_dir / "meta.db", SAMPLE_PREFIXES, n)
        (raw_dir / COUNTS_FILE).write_text(json.dumps(counts, indent=1))

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # The sampled vectors of every prefix, named by the EMBER v2 layout and read batch by batch into one float32
        # array, and the release's metadata of the same files from meta.db (joined on the sha256).
        import pyarrow.parquet as pq

        sources = [pq.ParquetFile(raw_dir / name) for name in VECTOR_FILES]
        values = np.empty((sum(s.metadata.num_rows for s in sources), N_VALUES), dtype=np.float32)
        keys: list[str] = []
        start = 0
        for source in sources:
            for batch in source.iter_batches(batch_size=20_000):
                keys += batch.column(0).to_pylist()
                values[start : start + batch.num_rows] = np.column_stack(
                    [batch.column(j).to_numpy() for j in range(1, N_VALUES + 1)]
                )
                start += batch.num_rows
        where = " or ".join(["(sha256 >= ? and sha256 < ?)"] * len(SAMPLE_PREFIXES))
        bounds = [bound for prefix in SAMPLE_PREFIXES for bound in (prefix, _next(prefix))]
        con = sqlite3.connect(f"file:{raw_dir / 'meta.db'}?mode=ro", uri=True)
        try:
            meta = pd.read_sql_query(f"select * from meta where {where}", con, params=bounds)  # noqa: S608
        finally:
            con.close()
        meta = meta.set_index("sha256").loc[keys].reset_index()
        return pd.concat([meta, pd.DataFrame(values, columns=vector_columns(), copy=False)], axis=1)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. The target in words, the first-seen time as a date (UTC, to the minute).
        df = decode(df, {"is_malware": {0: "No", 1: "Yes"}}).rename(columns={"is_malware": self.target})
        df["first_seen"] = pd.to_datetime(df["rl_fs_t"], unit="s")
        # 2. The three one-name header fields EMBER hashes into 10 bins each (machine, subsystem, magic) turned back
        #    into their names (CLEAN-12); missing when lief could not parse the file (the magic is then the hash of
        #    the empty string).
        magic = [f"header_optional_magic_hash_{i}" for i in range(10)]
        parsed = np.array([p != _hashed_pattern("") for p in _block_patterns(df[magic].to_numpy())])
        decoded, hashed = {}, []
        for field, column in HASHED_HEADER_COLUMNS.items():
            block = [f"{column}_hash_{i}" for i in range(10)]
            names = pd.Series(pd.NA, index=df.index, dtype=object)
            names[parsed] = decode_hashed_name(df.loc[parsed, block].to_numpy(), HASHED_NAMES[field])
            decoded[column] = names
            hashed += block
        # 3. The ten hashed bins that hold one flag name each become that flag, a yes/no category under the name the
        #    sibling ember2024_malware_detection ships it under (CLEAN-12, CLEAN-14); no value changes.
        for column, name in SINGLE_FLAGS.items():
            decoded[name] = np.where(df[column].to_numpy() != 0, "Yes", "No")
        hashed += list(SINGLE_FLAGS)
        # 4. Out: the detection count at the last scan and the 11 behaviour tags (from the vendors' detections, known
        #    only after the first sighting, and the count defines the label: LEAK-10), the first-seen time in seconds
        #    (now `first_seen`), the sha256 (an identifier, CLEAN-3) and the hashed header blocks decoded above. One
        #    drop and one concat, so the 46 GB of values are copied once. With them go the 33 hashed bins that are 0
        #    in every sampled file (CLEAN-5).
        df = drop_columns(df, ["sha256", "rl_fs_t", "rl_ls_const_positives", *TAGS, *hashed, *CONSTANT_COLUMNS])
        return pd.concat([df, pd.DataFrame(decoded, index=df.index)], axis=1)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # Categorical: the decoded machine, subsystem and PE type, the five yes/no flags of the general block (0 or
        # 1 only) and the ten single-flag bins of the two characteristics blocks. A date: the first sighting. Every other value is a number, as the authors' vector holds it.
        return FeatureTypes(
            categorical=[*HASHED_HEADER_COLUMNS.values(), *FLAGS, *SINGLE_FLAGS.values()],
            datetime={"first_seen": None},
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        counts = json.loads((self.raw_dir / COUNTS_FILE).read_text())
        detections = pd.DataFrame(counts["detections_by_label"], columns=["is_malware", "detections", "files"])
        bands = pd.cut(detections["detections"], [-1, 0, 1, 4, 9, 19, 28], labels=["0", "1", "2-4", "5-9", "10-19",
                                                                                   "20-28"])  # fmt: skip
        table = (
            detections.assign(detections=bands, label=detections["is_malware"].map({0: "benign", 1: "malicious"}))
            .pivot_table(index="detections", columns="label", values="files", aggfunc="sum", observed=False)
            .fillna(0)
            .astype(int)
        )
        levels = pd.concat(
            {
                column: df[column].astype(object).fillna("(no PE header parsed)").value_counts()
                for column in HASHED_HEADER_COLUMNS.values()
            },
            names=["column", "name"],
        ).rename("files")
        return [
            Decision(
                title="The label is a threshold on the vendor detections, which leave",
                why=(
                    "`rl_ls_const_positives`, the number of antivirus vendors detecting a file in ReversingLabs' "
                    "telemetry 'at the time of collection' (abstract), splits the labels without overlap in all "
                    "19,724,997 files of `meta.db`: benign files have 0 or 1 detections, malicious ones 5 to 28, and no "
                    "file has 2 to 4. The count and the 11 behaviour tags parsed from the detection names are set "
                    "after the file's first sighting and define its label, so they leave (LEAK-10); the left-out grey "
                    "zone (`Selection Bias`) leaves clear cases on the malicious side, while the benign side keeps the "
                    "files one vendor flags."
                ),
                evidence=table,
            ),
            Decision(
                title="The hashed machine, subsystem and PE type decoded into names",
                why=(
                    "EMBER v2 hashes each of the three one-name header fields into 10 bins with one entry of +1 or -1 "
                    "per file; the names that give the file's bin and sign (LIEF 0.9.0's, with 'unnamed' for a code "
                    "it does not name) replace the 30 columns, joined by ' / ' where names share one. A level is a "
                    "hash bucket's name list, not a parsed name. Counts in the shipped frame."
                ),
                evidence=levels.to_frame(),
            ),
        ]
