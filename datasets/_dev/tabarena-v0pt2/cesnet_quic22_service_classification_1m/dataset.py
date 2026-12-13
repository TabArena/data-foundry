"""Curated dataset definition for `cesnet_quic22_service_classification_1m` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import gzip
import re
import zipfile
from pathlib import Path
from typing import TYPE_CHECKING

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    drop_columns,
)

if TYPE_CHECKING:
    import pandas as pd

ZIP_NAME = "cesnet-quic22.zip"
FLOWS_FILE = "flows_all.parquet"
COUNTS_FILE = "flow_counts.parquet"

CHUNK_BYTES = 256 * 1024 * 1024
"""The size of the blocks of a decompressed daily CSV parsed at a time."""

PPI_LENGTH = 30
"""The packet sequences hold the first 30 packets of a flow (the flow exporter's default)."""

DIRECTIONS = ("client to server", "server to client")
"""The packet directions in words, for the release's +1 and -1."""

HIST_BINS = 8
"""Each packet histogram has 8 logarithmic bins: 0-15, 16-31, 32-63, 64-127, 128-255, 256-511, 512-1024, >1024."""

# The release's columns, in the order of every daily CSV's header.
COLUMNS = (
    "ID",
    "SRC_IP",
    "DST_IP",
    "DST_ASN",
    "SRC_PORT",
    "DST_PORT",
    "PROTOCOL",
    "QUIC_VERSION",
    "QUIC_SNI",
    "QUIC_USERAGENT",
    "TIME_FIRST",
    "TIME_LAST",
    "DURATION",
    "BYTES",
    "BYTES_REV",
    "PACKETS",
    "PACKETS_REV",
    "PPI_LEN",
    "PPI_DURATION",
    "PPI_ROUNDTRIPS",
    "APP",
    "CATEGORY",
    "FLOW_ENDREASON_IDLE",
    "FLOW_ENDREASON_ACTIVE",
    "FLOW_ENDREASON_OTHER",
    "PPI",
    "PHIST_SRC_SIZES",
    "PHIST_DST_SIZES",
    "PHIST_SRC_IPT",
    "PHIST_DST_IPT",
)
# The integer columns and the smallest type that holds every value of the release (a strict cast: a value out of
# range fails the preparation). Ports fit 32 bits, packet counts 32 bits (up to 7.3M), the packet sequence's length
# and round trips 8 bits (up to 30); byte counts reach 9.2 GB.
INT_COLUMNS = {
    "ID": "Int64",
    "DST_ASN": "Int64",
    "SRC_PORT": "Int32",
    "DST_PORT": "Int32",
    "PROTOCOL": "Int16",
    "BYTES": "Int64",
    "BYTES_REV": "Int64",
    "PACKETS": "Int32",
    "PACKETS_REV": "Int32",
    "PPI_LEN": "Int8",
    "PPI_ROUNDTRIPS": "Int8",
}
FLOAT_COLUMNS = ("DURATION", "PPI_DURATION")
BOOL_COLUMNS = ("FLOW_ENDREASON_IDLE", "FLOW_ENDREASON_ACTIVE", "FLOW_ENDREASON_OTHER")
TIME_COLUMNS = ("TIME_FIRST", "TIME_LAST")
# The packet sequence's three lists, in the order the release stores them, and our column prefixes.
PPI_PARTS = (("ipt", "ppi_ipt_"), ("dir", "ppi_dir_"), ("size", "ppi_size_"))
# The four histograms and our column prefixes (the TMA 2023 paper's names, Fig. 3).
HISTOGRAMS = {
    "PHIST_SRC_SIZES": ("psize_bin", ""),
    "PHIST_DST_SIZES": ("psize_bin", "_rev"),
    "PHIST_SRC_IPT": ("ipt_bin", ""),
    "PHIST_DST_IPT": ("ipt_bin", "_rev"),
}

RENAME = {
    "DST_IP": "dst_ip",
    "DST_ASN": "dst_asn",
    "SRC_PORT": "src_port",
    "DST_PORT": "dst_port",
    "QUIC_VERSION": "quic_version",
    "TIME_FIRST": "time_first",
    "DURATION": "duration",
    "BYTES": "bytes",
    "BYTES_REV": "bytes_rev",
    "PACKETS": "packets",
    "PACKETS_REV": "packets_rev",
    "PPI_LEN": "ppi_len",
    "PPI_DURATION": "ppi_duration",
    "PPI_ROUNDTRIPS": "ppi_roundtrips",
    "APP": "service",
}


def ppi_columns() -> list[str]:
    """The 90 columns of the packet sequence: inter-packet times, directions and sizes of packets 1 to 30."""
    return [f"{prefix}{i:02d}" for _, prefix in PPI_PARTS for i in range(1, PPI_LENGTH + 1)]


def direction_columns() -> list[str]:
    """The 29 direction columns of the packet sequence that ship, `ppi_dir_02` to `ppi_dir_30` (the first is constant)."""
    return [f"ppi_dir_{i:02d}" for i in range(2, PPI_LENGTH + 1)]


def histogram_columns() -> list[str]:
    """The 32 columns of the four packet histograms, named as in the TMA 2023 paper (`psize_bin1`, `ipt_bin8_rev`)."""
    return [f"{prefix}{i}{suffix}" for prefix, suffix in HISTOGRAMS.values() for i in range(1, HIST_BINS + 1)]


def _parse_block(data: bytes, *, header: bool):
    """Parse a block of whole CSV lines of one daily file; every field as text."""
    import polars as pl

    return pl.read_csv(
        data,
        has_header=header,
        new_columns=None if header else list(COLUMNS),
        schema=None if header else dict.fromkeys(COLUMNS, pl.String),
        infer_schema=False,
    )


def _type_flows(frame):
    """Type the flows: numbers, times and flags; the packet sequence and the histograms as one column per value.

    The packet values are 32-bit floats (sizes up to 1,500 bytes and times in milliseconds are exact), missing beyond
    the flow's first packets; the histogram counts are 32-bit integers.
    """
    import polars as pl

    frame = frame.with_columns(
        *[pl.col(c).cast(pl.Int64, strict=True).cast(getattr(pl, t), strict=True) for c, t in INT_COLUMNS.items()],
        *[pl.col(c).cast(pl.Float64, strict=True) for c in FLOAT_COLUMNS],
        *[pl.col(c).replace_strict({"True": True, "False": False}, return_dtype=pl.Boolean) for c in BOOL_COLUMNS],
        *[pl.col(c).str.to_datetime("%Y-%m-%dT%H:%M:%S%.f", time_unit="us", strict=True) for c in TIME_COLUMNS],
    )
    # PPI is "[[times], [directions], [sizes]]": one list per part, as long as the flow's first packets (at most 30).
    parts = pl.col("PPI").str.strip_prefix("[[").str.strip_suffix("]]").str.split("], [")
    exprs = []
    for k, (_, prefix) in enumerate(PPI_PARTS):
        values = parts.list.get(k).str.split(", ").list.eval(pl.element().filter(pl.element() != "").cast(pl.Int64))
        exprs += [
            values.list.get(i, null_on_oob=True).cast(pl.Float32).alias(f"{prefix}{i + 1:02d}")
            for i in range(PPI_LENGTH)
        ]
    for name, (prefix, suffix) in HISTOGRAMS.items():
        values = pl.col(name).str.strip_prefix("[").str.strip_suffix("]").str.split(", ").cast(pl.List(pl.Int64))
        exprs += [values.list.get(i).cast(pl.Int32).alias(f"{prefix}{i + 1}{suffix}") for i in range(HIST_BINS)]
    # Guard: each of the three packet lists is as long as the packet count the release gives (PPI_LEN).
    lengths = [parts.list.get(k).str.split(", ").list.len() for k in range(len(PPI_PARTS))]
    mismatched = frame.select(pl.any_horizontal([n != pl.col("PPI_LEN") for n in lengths]).sum()).item()
    if mismatched:
        msg = f"{mismatched} flows have a packet list whose length differs from PPI_LEN"
        raise ValueError(msg)
    return frame.with_columns(exprs).drop(["PPI", *HISTOGRAMS], strict=True)


class CesnetQuic22ServiceClassification1m(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which of 102 web services (Google Search, YouTube, Instagram, a Czech news site, ...) is behind this "
            "encrypted QUIC connection, judged from its traffic without reading its handshake?"
        ),
        use_case=(
            "An internet provider's flow monitoring labels each exported flow record of a QUIC connection on its "
            "backbone with the web service behind it, for traffic reporting, accounting and auditing flows whose "
            "server name it cannot read (Encrypted Client Hello hides it, or it is faked), without decrypting the "
            "connection's first packet; for example with a model refit every night on the flows whose server "
            "name it could still read."
        ),
        row=(
            "One QUIC connection to a server on port 443 (a flow record, exported when idle for 65 s or after 5 "
            "minutes) on the backbone of CESNET2, the Czech research and education network of about half a million "
            "users, 31 October to 27 November 2022; 135.9M of the release's 140.5M flows of the 102 services ship."
        ),
        predicted=(
            "The web service, from the connection's server name mapped by the authors' list of each service's "
            "domains (102 services; flows of other services are left out)."
        ),
        known=(
            "The sizes, directions and gaps of the first 30 packets; the bytes and packets each way, the duration "
            "and why the record ended; histograms of all packet sizes and gaps; the QUIC version; the client port; "
            "the server's address and network (autonomous system); the start time."
        ),
        split=(
            "Each test window is one day, three of them (Thursday 17 November 2022, a public holiday; Tuesday "
            "22 November, a working day; Sunday 27 November), 500,000 flows each; training is every flow up to the "
            "day before the window's previous day (a one-day gap), of which a benchmark fits on a random million."
        ),
        changes=(
            "We leave out the server name and the user agent (both read from the decrypted handshake), the flows of "
            "services outside the 102, and the client's address; the packet lists become one column per packet and "
            "value, and the times are Prague time."
        ),
        fit="approximate",
        fit_reason=(
            "The flow records, features and server-name labels are what such a monitor exports. Gaps: a closed world "
            "(no unknown service is tested, while one QUIC flow in seven on the network belongs to no listed "
            "service); labels and test flows have readable server names, while flows Encrypted Client Hello hides "
            "sit behind shared CDN addresses; the class mix is the release's sampling; one network, four weeks."
        ),
    )

    # Dataset
    unique_name = "cesnet_quic22_service_classification_1m"
    domain = "technology & internet"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.5281/zenodo.7409923",
            license="CC BY 4.0",
            year="2022",
            bibtex="""
                @article{luxemburk2023cesnetquic22,
                  author = {Luxemburk, Jan and Hynek, Karel and {\\v{C}}ejka, Tom{\\'a}{\\v{s}} and Luka{\\v{c}}ovi{\\v{c}}, Andrej and {\\v{S}}i{\\v{s}}ka, Pavel},
                  title = {{CESNET-QUIC22}: A large one-month {QUIC} network traffic dataset from backbone lines},
                  journal = {Data in Brief},
                  volume = {46},
                  pages = {108888},
                  year = {2023},
                  doi = {10.1016/j.dib.2023.108888},
                }
            """,
        ),
    )
    data_tags = ()
    split_leaf = "L-ORDER.windows"
    download_description = """
        We download the release from Zenodo (record 10728760 of 2024-02-29, the latest version of concept 7409923; its zip is the same file as in the first version of 2022-12-07: 20,952,008,298 bytes, md5 2d52ad44ddb22645a3464634fc54bb9c) and `servicemap.csv` (md5 89b5080480db4be0c31bbbbdedd62451). `_prepare_raw_files` reads the 28 daily CSVs from the zip without unpacking it.

        mkdir -p local-data-warehouse/cesnet_quic22_service_classification && cd local-data-warehouse/cesnet_quic22_service_classification && wget -O cesnet-quic22.zip "https://zenodo.org/records/10728760/files/cesnet-quic22.zip?download=1" && wget -O servicemap.csv "https://zenodo.org/records/10728760/files/servicemap.csv?download=1"
    """
    curation_comments = """
        We start with `cesnet-quic22.zip` from Zenodo (10.5281/zenodo.7409923): 28 daily CSVs with 153,226,273 QUIC flows of the CESNET2 backbone, 31 October to 27 November 2022, each labelled with a web service from its SNI domain (Luxemburk et al., Data in Brief 2023).

        - Prediction point: the flow record is exported (the connection idle for 65 s, or 5 minutes of activity), and the monitor labels the record (for reporting, accounting and audit, not inline enforcement) with a service from what it reads without decrypting the handshake: the packet sizes, directions and gaps, the flow's counters and histograms, the QUIC version in the clear header, the ports and the server's address. The labels it trains on come from the server names it can still read; a test flow's own server name is not an input. Potential leak, kept on purpose: the flow's counters (`duration`, bytes and packets each way), `flow_end_reason` and the packet histograms exist only once the flow ends, which the export point allows; at a point right after the first 30 packets, without these whole-flow columns and `time_first`, a LightGBM scores 0.092 / 0.122 / 0.087 log loss against 0.078 / 0.104 / 0.074 with the shipped features (17 / 22 / 27 November; trained on a random 1M flows of each train side, tested on the stored 500k; a gain of 0.013-0.017 per window, about 15% of the score). Kept by the curator's decision (2026-12-12): both points are valid and make slightly different tasks; this one is the visibility on exported flow records, which is what the source's models do (they read the flow's counters, its end reason and the whole-flow histograms), though not the inline use (QoS prioritization, network-usage policies) the source names as its motivation.
        - Download: the whole release (all four weeks are training history for the windows). `_prepare_raw_files` reads the 28 daily files once and writes every flow, typed, into one parquet file (153,226,273 flows, 15.9 GB; no `ID` repeats), plus the count of all flows per hour and service for the window table.
        - The row budget: every flow ships before the split, 140,473,648 of the 102 services after `_clean`. The frame holds 135,926,482 of them: every flow up to 25 November, and 500k of 27 November (26 November, the newest window's gap, is in no split). The train sides (83.8M to 135.4M flows) are above the 1M budget, so the dataset ships as this `_1m` version. Each one-day test window keeps 500k of its 2.47M to 7.89M flows, drawn at random within the window and stratified on the service (v2 split protocol), and each train side holds every flow before its gap. The container records the 1M train budget, and a benchmark sub-samples each train side to 1M flows before a fit (`subsample_train`: a random 1M of the newest year before the window, here all earlier flows). The whole release ships, not a sample of it, for the test side: a 1-in-20 sample would leave 123k to 395k flows per test day, with about 1.4 and 2.6 expected flows of the rarest service on 17 and 27 November (TP-8). Known limit: building the frame takes about 450 GB of memory, which a re-check needs too.
        - Rows: the 102 services of the authors' list. We drop the three background classes (`google-background`, `facebook-background`, `default-background`: 8.3% of the release, sampled 1 in 15), the flows of other services that the data article keeps "for open-world scenarios" (Sect. 3.1); the evaluation paper trains and scores on the 102 services (Table I, 102 outputs in its appendix) and names unknown classes as a limitation (Sect. VI). On the network, one QUIC flow in seven is of no listed service: the release's daily counts before sampling give 84.2% to 85.1% service flows on every day, so a deployed model would force those flows into one of the 102. The labels come from flows whose server name was readable; the flows Encrypted Client Hello hides (rare in November 2022) concentrate on shared CDN fronts, where the address carries far less of the service than here.
        - We drop `QUIC_SNI`, the server name the label is mapped from by `servicemap.csv` (each of the 197,513 names among the service flows maps to one class), and `QUIC_USERAGENT` (0.23% of the flows), read like it from the decrypted first packet, which the use case does not read (LEAK-10). `CATEGORY` is a function of the service and leaves.
        - We drop the flow `ID` and the client's address (`SRC_IP`, anonymised by Crypto-PAn per the data article) (CLEAN-3), and `TIME_LAST`, the start plus `DURATION` (within 30 microseconds).
        - Constant over the task rows (CLEAN-5): `PROTOCOL` (17, UDP), `DST_PORT` (443, the authors' filter), and the first packet's direction (+1, client to server) and gap (0 ms). No column is all missing and no column copies another. The smallest size bin of both histograms (packets under 16 bytes) is not constant and ships: `psize_bin1` is non-zero in 16 flows (1, once 5; 9 services), `psize_bin1_rev` in 79 (1 to 3; all `apple-privaterelay`).
        - The packet sequence ships one column per packet and value (`ppi_ipt_02` to `ppi_ipt_30` in milliseconds, `ppi_dir_02` to `ppi_dir_30` the packet's direction, `ppi_size_01` to `ppi_size_30` in bytes of UDP payload), as the paper's LightGBM reads it ("each packet position in PSTATS as a separate feature", Sect. IV-B); positions past the flow's packet count (`ppi_len`, 2 to 30; 59.3% of the flows have fewer than 30) are missing, where the paper's CNN pads with zeros. We do not scale, clip or zero out any position (the paper's preprocessing and its no-handshake variant are modelling choices). The directions, released as +1 (client to server) and -1 (server to client) and nothing else, are a code of two directions and ship as categories in words, `client to server` and `server to client` (CLEAN-14; the curator's decision, 2026-12-12); the field's sequence models multiply each size by the direction's sign, which a model can rebuild from the category. The library has no special-feature kind for a packet sequence yet, so it is not declared as one; revisit when one lands.
        - The four packet histograms (8 logarithmic bins of sizes and gaps per direction over the whole flow) ship as 32 count columns named as in the paper (`psize_bin1` to `psize_bin8`, `psize_bin1_rev` ..., `ipt_bin1` to `ipt_bin8_rev`); a direction's size bins sum to its packet count.
        - The three exclusive end-reason flags become `flow_end_reason` (idle timeout 99.5%, active timeout 0.46%, other 0.04%) (CLEAN-12). The QUIC version, a 32-bit code written in decimal, is its hex code (`0x1` 90.0%, version 1; `0xfaceb002` 6.6%, `0xfaceb001`, `0xfaceb00e`, the versions of Meta's QUIC stacks (mvfst); `0xff00001d` 3.4%, IETF draft 29; names from the QUIC working group's versions list), categorical; so are the destination address and its autonomous system number (CLEAN-14). The client port stays a number, as in tls_os_fingerprinting_masaryk_1m.
        - Potential shortcut, kept on purpose: the server's address (`dst_ip`, 19,046 addresses among the service flows; 14.2% of them IPv6, with 3.4% of the flows) and its autonomous system (`dst_asn`, 1,250) stay as categories. The monitor sees both in the clear at the prediction point (USE-6), and the paper names a lookup of addresses as a classifier of its own (its "IP baseline", 68.68% accuracy, Table I) and an ensemble with it as future work (Sect. VII); its ML models leave the address out. The address is no label construction (the label comes from the server name; 18.7% of the addresses serve several services, and they carry 64.4% of the flows), but it is the strongest input: on the shipped windows (17 / 22 / 27 November; a random 1M training flows of each train side, the stored 500k test flows) a LightGBM scores log loss 0.078 / 0.104 / 0.074 with every feature (accuracy 97.5% / 96.6% / 97.6%, macro recall 93.6% / 93.0% / 94.8%) and 0.253 / 0.294 / 0.235 without the address and the network. 99.9% or more of a window's flows go to an address seen before its gap (0.004% to 0.10% unseen per one-day window against the whole train side, over the candidate days 16 to 27 November); against a random 1M of the train side, 0.17% to 0.29% of the shipped windows' test flows meet an unseen address. Kept by the curator's decision (2026-12-02): the source left the address out to study the encrypted-traffic features apart, while the operator's use case holds it, so the task is to improve over the lookup.
        - The release's times are UTC: each daily file runs from 23:00 UTC of the day before (local midnight) and flows peak at 9 to 12 UTC. We ship `time_first` in Prague time (UTC+1 for every flow), so the windows are the operator's days.
        - Note: the services were sampled at collection, each at its own rate (the top 5% 1 in 15, the bottom 60% not at all; data article Sect. 3.4), so the class mix is softened against the network's. The score uses the release's mix, unweighted (metric reason); the counts before sampling ship with the release.
        - Anomaly: the first two days (31 October, 1 November) hold about half the flows of the later Mondays and Tuesdays, at every hour of the day (3.3M each, against 7.4M to 7.9M), which the source does not explain; they are training history only.
        - Repairs (CLEAN-11): 1,304 flows (one cell each, in `ppi_ipt_02` to `ppi_ipt_30`) hold a negative inter-packet gap down to -153 ms, impossible (most likely packets reordered at capture), set to missing; `dst_asn` 65535 (a reserved number, most likely a failed lookup; 30 flows) is set to missing.
        - Note: 600,867 flows (0.43%) last longer than the 300 s active timeout, up to 364 s, and 112 have a packet-sequence duration more than a millisecond above the flow's (the packet-sequence duration is rounded to the millisecond); kept as released. Both durations (`duration`, `ppi_duration`) are in seconds.
        - Note: rare services stay (TP-8): every one-day test window holds all 102 services; its stratified 500k keep about 6 to 18 flows of its rarest service (bitdefender-nimbus, 29 of 2.47M flows on 17 November and 51 of 2.78M on 27 November; uber, 287 of 7.89M on 22 November). In the earlier frame (4-day windows of the 1-in-20 sample) the ten rarest services held 0.08% of a test window's flows and 1.5% of a LightGBM's log loss (oldest window, 100k training flows, with the address). No exact copies: over the shipped columns no two of the 140,473,648 service flows are equal, which holds only through the start time to the microsecond: without `time_first` 878 pairs of flows are equal (35 of them with different services), and 20 to 64 test flows per window have such a copy in their train side (at most 0.001%; small, common flows). Forced past the default cell budget, the pure-value check on the earlier frame found six server addresses and one network held by a single service (Instagram's 157.240.30.63, Spotify's 35.186.224.25, Google's public resolvers 8.8.8.8 and 8.8.4.4 for `dns-doh`, ...): dedicated servers (Apple's network 36183, single-service on the earlier frame, holds 7 flows of other services among its 1.6M on the full release, the rest `apple-privaterelay`), the address's signal; 15,484 of the 19,046 addresses serve a single service.
        - Note: the task is not trivial (TP-4) and not solved. On the full release's three windows (the benchmark's 1M draw of each train side, the stored 500k test flows) the task probe (2026-12-12, the packet directions as categories) scores log loss 0.614 for a random forest (macro ROC AUC 0.962) and 3.537 for the class shares; its linear model collapses (24.9), as it did in the probe before the directions became categories (24.5; 0.657 on 2026-12-02), and so does LightGBM with the library's defaults (22.5 in the probe; 29.7 to 31.4 with 9% to 14% accuracy on the 1M draw, and 30.7 to 32.6 without the address and the network, so no column causes it), and a hessian floor and a clamp on the leaf outputs (`min_sum_hessian_in_leaf` 10, `max_delta_step` 2) make it train: 0.078 / 0.104 / 0.074 (17 / 22 / 27 November), with a class-balanced log loss of 0.20 to 0.25; a benchmark's GBM configurations need such a floor here. The probe flags `few_minority`: its random 200k of a window's test flows keep 0 bitdefender-nimbus, 3 pocasidata-cz and 4 livescore flows in the sparest window (the stored 500k keep 6 to 18 flows of each window's rarest service; TP-8 keeps them). The address as a lookup of each server's earlier services scores 0.81 to 0.87 on the shipped windows (built from the 1M draw or the whole train side); on the earlier frame it reached 68.5% to 70.3% accuracy (the paper's IP baseline: 68.68%).
        - Note: the leak probes find no shortcut beyond the address. On the full release's three windows, each feature alone (macro ROC AUC): the address 0.982, the network 0.834, `psize_bin3_rev` 0.729, the first packet's size 0.722; the missing indicators (at most 0.586) and the number format (0.502) only repeat the flow's packet count; no test flow has an exact copy in its train side (1.5M test flows against the whole train sides); the probe's all-features LightGBM collapses like the library defaults above (0.508). With a stable LightGBM on the earlier frame (20k rows per side): all features 0.984, without the address 0.966. The YouTube share rises on every weekend and on the 17 November holiday (6.5% to 7.0% of the flows on weekend days, 6.4% on the holiday, 4.5% to 5.1% on working days from 2 November), the weekly cycle, not censoring: the label is set when the connection starts; the period probe flags 27 November for it (6.7%) and for its 500k rows (the test-side cap).
    """

    # Task
    target = "service"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The evaluation paper (Luxemburk, Hynek, Čejka, 'Encrypted traffic classification: the QUIC case', TMA "
            "2023, Sect. IV and V, Tables I and II) reports accuracy, provider-level accuracy, macro F1 and macro "
            "recall side by side and names none as the criterion (MET-5); all four score hard labels without a "
            "threshold or costs (MET-6), and its footnote 2 says accuracy and F1 depend on the per-service sampling "
            "of the release, while recall does not. The data article (Data in Brief 2023) and the Zenodo page define "
            "no metric. The score is the release's class mix, unweighted (MET-16): the sampling ratios are a design "
            "weight of the collection, and the task is not a population estimate. The class mix comes from the "
            "source's per-service sampling, so it does not carry over to a network (TMA footnote 2)."
        )
    )

    # Splits
    splits_comment = """
        We test three days of November 2022 (Prague days of the flow's first packet), each as its own window, newest first: Sunday 27 November (the newest day, a weekend day), Tuesday 22 November (a plain working day) and Thursday 17 November (the Czech public holiday, Struggle for Freedom and Democracy Day); each trains on every flow up to the day before the window's previous day (a one-day gap). The horizon is one day, a daily refit: the source names no refit cadence (the evaluation paper trains one model on the first week and tests it on each of the next three, TMA 2023, Sect. IV-V; CESNET's DataZoo sets train and test periods without a gap), and its drift builds within days (Google's certificate change in the second week, "substantial data drift can develop within a single week", Sect. VI). The gap: the label is the server name of the connection's own first packet, but the monitor holds a flow's record and label only at export, up to about 6 minutes after its first packet (65 s idle, 5 minutes active); without a gap, 1,783 to 3,915 training flows of the earlier 4-day windows were exported after their window began (SPLIT-10). That delay needs only about six minutes; the one-day gap is a refit lag: the model is trained during the gap day on the flows up to its midnight, every one of whose labels is known before the window starts (261 / 382 / 440 training flows of the 17 / 22 / 27 November windows are exported after the gap day's midnight, none after the window's start), and labels the day after. Why these three: the curator asked for three one-day windows with a one-day gap, on diverse days above the floor (2026-12-02), the count SPLIT-15 aims at for the task's size. A one-day gap leaves 16 to 27 November as candidates (a window on 15 November would train on 49.2% of the 140.47M service flows, below SPLIT-14's half); the three days are five days apart and cover the three kinds of day whose class mix differs (YouTube holds 6.7% of the flows on 27 November, 6.4% on the 17 November holiday, 4.8% on 22 November), and they train on 59.7% (17 November), 71.2% (22 November) and 96.4% (27 November) of the service flows, so each train side is a different, longer history. Two of the three windows are weekend-like days (27 November a Sunday; 17 November a holiday whose class mix is a Sunday's), which hold 15.5% of the release's service flows (Saturdays, Sundays and 17 November), so the mean over the windows gives weekend-like traffic two thirds of its weight. Each window keeps 500k of its flows and each train side every flow before its gap; a benchmark fits on a random 1M of the newest year before the window, here all earlier flows (the row budget, curation notes).

        Notes: 31 October and 1 November are a capture break (half the flows of later days at every hour, a different class mix: Instagram about 10% of the flows against about 4.5% later); they are training history only, and dropping them gained a LightGBM 0.007 to 0.012 log loss on the earlier 4-day windows, near noise, so they stay. The YouTube share follows the weekly cycle (6.5% to 7.0% on weekend days, 4.5% to 5.1% on working days), so the three windows' class mixes differ by kind of day. The release's per-service sampling ratios move over the month (21 of the 102 services change ratio across days, discord from 4.0 to 6.0), and the softened class mix amplifies the network's weekday drift about 1.7 times; both show as drift. The capture ends by export time, at 23:58:53 Prague time on 27 November, so flows of its last minutes still open then are missing: about 3,400 flows (0.12% of the day, about 600 of the stored 500k), mostly long ones; kept as released. At the other end, 1,799 flows start in the last minutes of 30 October (training only). Training on only the last 8 days before a window gained about 0.03 log loss on the earlier windows: the training history is the participant's choice.
    """
    temporal = Temporal(
        on="time_first",
        splits=TemporalSplits(window=1, unit="days", gap=1, cutoffs=("2022-11-27", "2022-11-22", "2022-11-17")),
    )

    prepared_raw_files = (FLOWS_FILE, COUNTS_FILE)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # One pass over the 28 daily CSVs inside the zip (a gzip file each), block by block: every flow, typed and
        # streamed into one parquet file (the release's 153M flows as text would not fit in memory), and the number
        # of all flows per hour of their start and service.
        import polars as pl
        import pyarrow.parquet as pq

        counts = []
        partial = raw_dir / f"{FLOWS_FILE}.partial"
        writer, schema = None, None
        with zipfile.ZipFile(raw_dir / ZIP_NAME) as zf:
            names = sorted(n for n in zf.namelist() if re.search(r"/flows-\d{8}\.csv\.gz$", n))
            for name in names:
                with zf.open(name) as member, gzip.open(member) as handle:
                    header = handle.readline().decode().strip().split(",")
                    if tuple(header) != COLUMNS:
                        msg = f"{name}: unexpected header {header}"
                        raise ValueError(msg)
                    rest = b""
                    while True:
                        buf = handle.read(CHUNK_BYTES)
                        data = rest + buf
                        if buf:
                            cut = data.rfind(b"\n") + 1
                            data, rest = data[:cut], data[cut:]
                        else:
                            rest = b""
                        if not data.strip():
                            if not buf:
                                break
                            continue
                        block = _parse_block(data, header=False)
                        counts.append(
                            block.group_by(
                                [pl.col("TIME_FIRST").str.slice(0, 13).alias("hour"), "APP"], maintain_order=True
                            )
                            .len()
                            .with_columns(pl.col(pl.String).cast(pl.Categorical))
                        )
                        table = _type_flows(block).with_columns(pl.lit(name.split("/")[-1]).alias("file")).to_arrow()
                        if writer is None:
                            schema = table.schema
                            writer = pq.ParquetWriter(partial, schema, compression="zstd")
                        writer.write_table(table.cast(schema))
                        del block, table
                        if not buf:
                            break
        writer.close()
        partial.replace(raw_dir / FLOWS_FILE)
        count = (
            pl.concat(counts)
            .with_columns(pl.col(pl.Categorical).cast(pl.String))
            .group_by(["hour", "APP"], maintain_order=True)
            .agg(pl.col("len").sum())
        )
        count.sort(["hour", "APP"]).write_parquet(raw_dir / COUNTS_FILE)

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        import pyarrow.parquet as pq

        text = ["SRC_IP", "DST_IP", "QUIC_VERSION", "QUIC_SNI", "QUIC_USERAGENT", "APP", "CATEGORY", "file"]
        # 153M flows: the arrow buffers are freed column by column while the frame is built.
        table = pq.read_table(raw_dir / FLOWS_FILE, read_dictionary=text)
        return table.to_pandas(self_destruct=True, split_blocks=True)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        import numpy as np
        import pandas as pd

        df = raw.rename(columns=RENAME)

        # 1. Rows: the flows of the 102 services. The three background classes (Google, Facebook and other services
        #    outside the authors' list) are for open-world studies; the paper's task is the 102 services.
        #    (On the categories: 153M text values would not fit.)
        services = df["service"].cat.categories
        df = df[~df["service"].isin(services[services.str.endswith("-background")])].copy()
        df["service"] = df["service"].cat.remove_unused_categories()

        # 2. The time of the first packet: the release writes UTC (each daily file runs from 23:00 UTC of the day
        #    before, local midnight); we ship Prague time, UTC+1 for every flow (summer time ended on 30 October
        #    2022 at 01:00 UTC, before the first flow), so the days of the windows are the operator's days.
        df["time_first"] = df["time_first"].dt.tz_localize("UTC").dt.tz_convert("Europe/Prague").dt.tz_localize(None)

        # 3. The flow's end reason: three exclusive flags (exactly one is set on every flow) as one category.
        reasons = df[["FLOW_ENDREASON_IDLE", "FLOW_ENDREASON_ACTIVE", "FLOW_ENDREASON_OTHER"]].to_numpy()
        assert (reasons.sum(axis=1) == 1).all()
        df["flow_end_reason"] = np.array(["idle timeout", "active timeout", "other"])[reasons.argmax(axis=1)]

        # 4. The QUIC version, a 32-bit code the release writes in decimal, in hex as the protocol writes it (0x1 is
        #    QUIC version 1, 0xff00001d draft 29, 0xfaceb00x the versions of Meta's QUIC stacks, mvfst).
        # 4b. Repairs: negative inter-packet gaps (1,304 cells, packets reordered at capture) and the reserved network
        #     number 65535 (a failed lookup) become missing (CLEAN-11).
        ipt = [c for c in df.columns if c.startswith("ppi_ipt_")]
        df[ipt] = df[ipt].mask(df[ipt] < 0)
        df["dst_asn"] = df["dst_asn"].astype("Int64").mask(df["dst_asn"] == 65535)
        df["quic_version"] = df["quic_version"].cat.rename_categories(lambda v: hex(int(v)))

        # 4c. The packet directions, +1 (client to server) or -1 (server to client) and missing past the flow's packet
        #     count, a code of two directions: a category in words (CLEAN-14).
        for col in direction_columns():
            values = df[col].to_numpy(dtype="float32", na_value=np.nan)
            known = ~np.isnan(values)
            if not np.isin(values[known], (1.0, -1.0)).all():
                msg = f"{col}: a direction other than +1 or -1"
                raise ValueError(msg)
            codes = np.where(known, np.where(values > 0, 0, 1), -1).astype(np.int8)
            df[col] = pd.Categorical.from_codes(codes, categories=list(DIRECTIONS))

        # 5. Columns that leave:
        #    - the server name (SNI), which the label is mapped from, and the user agent, read like it from the
        #      decrypted first packet; the service category, a function of the label (LEAK-10);
        #    - the flow id and the client's anonymised address (CLEAN-3); the end time, the start plus `duration`;
        #    - the constants: the protocol (UDP), the server port (443, the authors' filter), the first packet's
        #      direction (client to server) and gap (0) (CLEAN-5); the end-reason flags (step 3). The
        #      smallest size bins (`psize_bin1`, `psize_bin1_rev`) are non-zero in 16 and 79 flows and ship.
        return drop_columns(
            df,
            [
                "QUIC_SNI",
                "QUIC_USERAGENT",
                "CATEGORY",
                "ID",
                "SRC_IP",
                "TIME_LAST",
                "PROTOCOL",
                "dst_port",
                "ppi_dir_01",
                "ppi_ipt_01",
                "FLOW_ENDREASON_IDLE",
                "FLOW_ENDREASON_ACTIVE",
                "FLOW_ENDREASON_OTHER",
                "file",
            ],
        )

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=["dst_ip", "dst_asn", "quic_version", "flow_end_reason", *direction_columns()],
            datetime=["time_first"],
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        import pandas as pd

        counts = pd.read_parquet(self.raw_dir / COUNTS_FILE)
        # The hour of the first packet, UTC in the release, as the Prague day (UTC+1 for every flow; `_clean`).
        counts["day"] = (pd.to_datetime(counts["hour"], format="%Y-%m-%dT%H") + pd.Timedelta(hours=1)).dt.floor("D")
        counts["background"] = counts["APP"].str.endswith("-background")
        service = counts[~counts["background"]]
        total = service["len"].sum()

        # The window designs: weekly windows (the paper's test weeks), three 4-day windows without a gap, and the
        # candidate days after a one-day gap, of which three ship.
        designs = []
        newest_days = [f"2022-11-{d}" for d in range(27, 15, -1)]
        shipped = {"2022-11-27", "2022-11-22", "2022-11-17"}
        for design, starts, days, gap in (
            ("weekly, no gap (the paper's test weeks)", ("2022-11-21", "2022-11-14", "2022-11-07"), 7, 0),
            ("4 days, no gap", ("2022-11-24", "2022-11-20", "2022-11-16"), 4, 0),
            ("1 day after a 1-day gap", newest_days, 1, 1),
        ):
            for start in starts:
                begin = pd.Timestamp(start)
                end = begin + pd.Timedelta(days=days)
                last = end - pd.Timedelta(days=1)
                window = f"{begin:%a %d %b}" if days == 1 else f"{begin:%d %b} to {last:%d %b %Y}"
                designs.append(
                    {
                        "design": design + (" (shipped)" if days == 1 and start in shipped else ""),
                        "test window": window,
                        "service flows in the window": int(
                            service.loc[service["day"].between(begin, end, "left"), "len"].sum()
                        ),
                        "train share of all service flows": round(
                            float(service.loc[service["day"] < begin - pd.Timedelta(days=gap), "len"].sum() / total), 3
                        ),
                    }
                )
        windows = pd.DataFrame(designs)

        # The background classes against the 102 services, per week of the flow's start.
        counts["week"] = counts["day"].dt.isocalendar().week.astype(int)
        background = counts.pivot_table(index="week", columns="background", values="len", aggfunc="sum")
        background.columns = ["flows of the 102 services", "background flows (3 classes)"]
        background["background share"] = (background.iloc[:, 1] / background.sum(axis=1)).round(3)
        return [
            Decision(
                "Test windows of one day after a one-day gap",
                "SPLIT-14 asks for at least three windows that each train on at least half of the data; weekly windows "
                "over four weeks leave the second and third newest week below it. Days after a one-day gap give twelve "
                "candidates from 16 November, each with its own train side; three ship, one of each kind of day: "
                "Sunday 27 November, Tuesday 22 November and the 17 November holiday (counts of all 140M service flows "
                "of the release, by the Prague day of the flow's first packet).",
                windows,
            ),
            Decision(
                "Background flows left out",
                "The three background classes hold flows of services outside the authors' 102, for open-world "
                "studies; the paper's classifiers are trained and scored on the 102 services only (counts of the "
                "release by ISO week of the flow's first packet).",
                background,
            ),
        ]
