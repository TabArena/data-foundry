---
report_format: data-foundry-report-v2
unique_name: cesnet_quic22_service_classification_1m
container_format: 2
checksum: v2:a2f98f1ff5ec8b6531a252822e18e3b3620a115594bbe5767796c3543c102f0f
build: null
build_stale: false
data:
  n_rows: 135926482
  n_features: 134
  dtypes:
    category: 34
    datetime64[ns]: 1
    float32: 59
    float64: 2
    int32: 35
    int64: 2
    int8: 2
  n_test_dataset_rows: null
task:
  target: service
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: service
  time_on: time_first
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: days
  time_gap: 1
  time_gap_unit: days
  reason: 'We test three days of November 2022 (Prague days of the flow''s first packet),
    each as its own window, newest first: Sunday 27 November (the newest day, a weekend
    day), Tuesday 22 November (a plain working day) and Thursday 17 November (the
    Czech public holiday, Struggle for Freedom and Democracy Day); each trains on
    every flow up to the day before the window''s previous day (a one-day gap). The
    horizon is one day, a daily refit: the source names no refit cadence (the evaluation
    paper trains one model on the first week and tests it on each of the next three,
    TMA 2023, Sect. IV-V; CESNET''s DataZoo sets train and test periods without a
    gap), and its drift builds within days (Google''s certificate change in the second
    week, "substantial data drift can develop within a single week", Sect. VI). The
    gap: the label is the server name of the connection''s own first packet, but the
    monitor holds a flow''s record and label only at export, up to about 6 minutes
    after its first packet (65 s idle, 5 minutes active); without a gap, 1,783 to
    3,915 training flows of the earlier 4-day windows were exported after their window
    began (SPLIT-10). That delay needs only about six minutes; the one-day gap is
    a refit lag: the model is trained during the gap day on the flows up to its midnight,
    every one of whose labels is known before the window starts (3,387 / 3,318 / 2,012
    training flows of the 17 / 22 / 27 November windows leave the monitor after the
    gap day''s midnight, counting the 65 s idle flush that follows the last packet,
    none after the window''s start, the latest at 00:05:27, 00:04:49 and 00:05:41
    of the gap day), and labels the day after. Why these three: the curator asked
    for three one-day windows with a one-day gap, on diverse days above the floor
    (2026-12-02), the count SPLIT-15 aims at for the task''s size. A one-day gap leaves
    16 to 27 November as candidates (a window on 15 November would train on 49.2%
    of the 140.47M service flows, below SPLIT-14''s half); the three days are five
    days apart and cover the three kinds of day whose class mix differs (YouTube holds
    6.7% of the flows on 27 November, 6.4% on the 17 November holiday, 4.8% on 22
    November), and they train on 59.7% (17 November), 71.2% (22 November) and 96.4%
    (27 November) of the service flows, so each train side is a different, longer
    history. Two of the three windows are weekend-like days (27 November a Sunday;
    17 November a holiday whose class mix is a Sunday''s), which hold 15.5% of the
    release''s service flows (Saturdays, Sundays and 17 November), so the mean over
    the windows gives weekend-like traffic two thirds of its weight. Each window keeps
    500k of its flows and each train side every flow before its gap; a benchmark fits
    on a random 1M of the newest year before the window, here all earlier flows (the
    row budget, curation notes).


    Notes: 31 October and 1 November are a capture break (half the flows of later
    days at every hour, a different class mix: Instagram about 10% of the flows against
    about 4.5% later); they are training history only, and dropping them gained a
    LightGBM 0.007 to 0.012 log loss on the earlier 4-day windows, near noise, so
    they stay. The YouTube share follows the weekly cycle (6.5% to 7.0% on weekend
    days, 4.5% to 5.1% on working days), so the three windows'' class mixes differ
    by kind of day. The three fold scores are therefore not three independent refits
    and their spread is largely a spread across kinds of day: one model scored 0.504
    on 27 November, 0.604 on 22 November and 0.527 on 17 November, in the same order
    as the weekday effect measured from a single fixed cut-off (weekend 0.554 against
    working day 0.612), and the same data split at random over the month scores 0.562.
    The training sides nest by design, and the benchmark''s three 1M draws share 62%
    to 84% of their rows as well, because the sampler permutes the frame once with
    one fixed seed for every fold (with a per-fold seed they would share 0.7% to 1.2%);
    they still differ in the days they cover, 38.0% of the newest draw coming from
    days the oldest pool does not hold. The release''s per-service sampling ratios
    move over the month (22 of the 102 services change ratio across days when the
    ratios are read to one decimal, 16 to the nearest whole number and 26 to two decimals,
    discord from 4.0 to 6.0), and the softened class mix amplifies the network''s
    weekday drift: between the weekend and working-day class mixes the distance grows
    1.2 times in total variation and 1.4 to 1.5 times in chi-square, Kullback-Leibler
    and Jensen-Shannon distance, while in L2 it falls a tenth; both show as drift.
    The capture ends by export time at midnight on 27 November Prague time, so the
    newest flow starts at 23:58:53 and the last record leaves the monitor at 23:59:58
    (the 65 s idle flush), and flows of the last minutes still open then are missing:
    about 3,400 flows (0.12% of the day, about 600 of the stored 500k), mostly long
    ones; kept as released. At the other end, 1,799 flows start in the last minutes
    of 30 October (training only). Training on only the last 8 days before a window
    gained about 0.03 log loss on the earlier windows: the training history is the
    participant''s choice.'
  n_train:
    min: 83836541
    max: 135426482
  n_test:
    min: 500000
    max: 500000
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: service
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    dataset_duplicates_skipped: '18,350,075,070 cells against the checks'' budget
      of 50,000,000, so the duplicate-column and duplicate- row checks do not run
      inside the bundle. Both were run outside it on the whole shipped frame, 135,926,482
      rows by 135 columns, every cell, hashed row by row and column by column with
      a second, independently salted hash as a collision guard and every candidate
      pair then read value by value. Duplicate columns: none, and no column is all
      missing. A sample would have answered this wrongly: on the first 2,097,152 rows
      `psize_bin1` and `psize_bin1_rev` read as an exact copy pair, because their
      16 and 79 non-zero flows are spread over the month. Duplicate rows: none over
      all 135 columns and none over the 134 features; without `time_first` 635 pairs
      are equal, nine rows in a million, and at most 6 of a window''s 500,000 test
      flows have such a copy anywhere in its train side (the curation notes give the
      counts and the frames they are on).'
    dataset_pure_feature_value_skipped: 'The same cell budget stops the pure-value
      check. It was run outside the bundle on the whole shipped frame and wider than
      the bundle''s version: every categorical column at full cardinality (`dst_ip`''s
      18,859 levels included) and every numeric column with at most 2,000 distinct
      values, 82 of the 134 features, against the bundle''s 50 levels for a categorical
      and 20 for a numeric, which would have found none of them. At the bundle''s
      own threshold there are eight pure values: six server addresses, Apple''s network
      36183 and `ppi_size_03` = 114 bytes (`apple-privaterelay` on 1,403,074 flows).
      At a 100-row threshold 1,864 values of the same three shapes, and no column
      outside the address, the network and the packet sizes holds a pure value at
      any threshold; no column''s being missing is pure for a service either. Each
      has a mechanism the monitor reads off the wire at the prediction point (the
      curation notes).'
decisions:
- Test windows of one day after a one-day gap
- Background flows left out
---

# cesnet_quic22_service_classification_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `service`, scored with `log_loss` on temporal splits by `time_first`. 135,926,482 rows and 134 features. Source: Other (2022).

Not built yet. The current definition gives checksum `v2:a2f98f1ff5ec8b6531a252822e18e3b3620a115594bbe5767796c3543c102f0f`.

## In brief

**Question.** Which of 102 web services (Google Search, YouTube, Instagram, a Czech news site, ...) is behind this encrypted QUIC connection, judged from its traffic without reading its handshake?

**Use case.** An internet provider's flow monitoring labels each exported flow record of a QUIC connection on its backbone with the web service behind it, for traffic reporting, accounting and auditing flows whose server name it cannot read (Encrypted Client Hello hides it, or it is faked), without decrypting the connection's first packet; for example with a model refit every night on the flows whose server name it could still read.

**One row.** One QUIC connection to a server on port 443 (a flow record, exported when idle for 65 s or after 5 minutes) on the backbone of CESNET2, the Czech research and education network of about half a million users, 31 October to 27 November 2022; 135.9M of the release's 140.5M flows of the 102 services ship.

**Predicted.** The web service, from the connection's server name mapped by the authors' list of each service's domains (102 services; flows of other services are left out).

**Known at prediction time.** The sizes, directions and gaps of the first 30 packets; the bytes and packets each way, the duration and why the record ended; histograms of all packet sizes and gaps; the QUIC version; the client port; the server's address and network (autonomous system); the start time.

**What the test data stands for.** Each test window is one day, three of them (Thursday 17 November 2022, a public holiday; Tuesday 22 November, a working day; Sunday 27 November), 500,000 flows each; training is every flow up to the day before the window's previous day (a one-day gap), of which a benchmark fits on a random million.

**Our changes to the source.** We leave out the server name and the user agent (both read from the decrypted handshake), the flows of services outside the 102, and the client's address; the packet lists become one column per packet and value, and the times are Prague time.

> **Use case fit: approximate (a stand-in with a known gap).** The flow records, features and server-name labels are what such a monitor exports. Gaps: a closed world (no unknown service is tested, while one QUIC flow in seven on the network belongs to no listed service); labels and test flows have readable server names, while flows Encrypted Client Hello hides sit behind shared CDN addresses; the class mix is the release's sampling; one network, four weeks.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/cesnet_quic22_service_classification.md`](../../../../curation/records/cesnet_quic22_service_classification.md)
- The original source: <https://doi.org/10.5281/zenodo.7409923>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/cesnet_quic22_service_classification/`. To get them:

```text
We download the release from Zenodo (record 10728760 of 2024-02-29, the latest version of concept 7409923; its zip is the same file as in the first version of 2022-12-07: 20,952,008,298 bytes, md5 2d52ad44ddb22645a3464634fc54bb9c) and `servicemap.csv` (md5 89b5080480db4be0c31bbbbdedd62451). `_prepare_raw_files` reads the 28 daily CSVs from the zip without unpacking it.

mkdir -p local-data-warehouse/cesnet_quic22_service_classification && cd local-data-warehouse/cesnet_quic22_service_classification && wget -O cesnet-quic22.zip "https://zenodo.org/records/10728760/files/cesnet-quic22.zip?download=1" && wget -O servicemap.csv "https://zenodo.org/records/10728760/files/servicemap.csv?download=1"
```

On first use, `_prepare_raw_files` writes `flows_all.parquet`, `flow_counts.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/cesnet_quic22_service_classification_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/cesnet_quic22_service_classification_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.7409923 |
| year | 2022 |
| domain | technology & internet |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | luxemburk2023cesnetquic22 |
| rows x columns | 135,926,482 x 135 |
| task.target | service |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | service |
| task.time_on | time_first |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The evaluation paper (Luxemburk, Hynek, Čejka, 'Encrypted traffic classification: the QUIC case', TMA 2023, Sect. IV and V, Tables I and II) reports accuracy, provider-level accuracy, macro F1 and macro recall side by side and names none as the criterion (MET-5); all four score hard labels without a threshold or costs (MET-6), and its footnote 2 says accuracy and F1 depend on the per-service sampling of the release, while recall does not. The data article (Data in Brief 2023) and the Zenodo page define no metric. The score is the release's class mix, unweighted (MET-16): the sampling ratios are a design weight of the collection, and the task is not a population estimate. The class mix comes from the source's per-service sampling, so it does not carry over to a network (TMA footnote 2). |

<details>
<summary>Feature types: 34 categorical, 0 string, 1 datetime</summary>

- categorical (34): `dst_ip`, `dst_asn`, `quic_version`, `flow_end_reason`, `ppi_dir_02`, `ppi_dir_03`, `ppi_dir_04`, `ppi_dir_05`, `ppi_dir_06`, `ppi_dir_07`, `ppi_dir_08`, `ppi_dir_09`, `ppi_dir_10`, `ppi_dir_11`, `ppi_dir_12`, `ppi_dir_13`, `ppi_dir_14`, `ppi_dir_15`, `ppi_dir_16`, `ppi_dir_17`, `ppi_dir_18`, `ppi_dir_19`, `ppi_dir_20`, `ppi_dir_21`, `ppi_dir_22`, `ppi_dir_23`, `ppi_dir_24`, `ppi_dir_25`, `ppi_dir_26`, `ppi_dir_27`, `ppi_dir_28`, `ppi_dir_29`, `ppi_dir_30`, `service`
- string (0): none
- datetime (1): `time_first`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{luxemburk2023cesnetquic22,
  author = {Luxemburk, Jan and Hynek, Karel and {\v{C}}ejka, Tom{\'a}{\v{s}} and Luka{\v{c}}ovi{\v{c}}, Andrej and {\v{S}}i{\v{s}}ka, Pavel},
  title = {{CESNET-QUIC22}: A large one-month {QUIC} network traffic dataset from backbone lines},
  journal = {Data in Brief},
  volume = {46},
  pages = {108888},
  year = {2023},
  doi = {10.1016/j.dib.2023.108888},
}
```

</details>

## Sample rows

The first 5 of 135,926,482 rows of the final frame (the oldest rows: the frame is sorted by `time_first`); 12 of 135 columns, the target first. Cells are cut at 40 characters.

| service | dst_ip | dst_asn | src_port | quic_version | time_first | duration | bytes | bytes_rev | packets | packets_rev | ppi_len |
|---|---|---|---|---|---|---|---|---|---|---|---|
| instagram | 157.240.30.63 | 32934 | 33030 | 0xfaceb002 | 2022-10-30 23:54:23.084845 | 277.233 | 388825 | 52679040 | 4503 | 42703 | 30 |
| instagram | 157.240.30.13 | 32934 | 48887 | 0x1 | 2022-10-30 23:55:00.820286 | 300.423 | 3787 | 9049 | 19 | 26 | 30 |
| instagram | 157.240.30.63 | 32934 | 40067 | 0x1 | 2022-10-30 23:55:01.879722 | 316.629 | 45610 | 153931 | 105 | 195 | 30 |
| instagram | 157.240.30.13 | 32934 | 1516 | 0x1 | 2022-10-30 23:55:15.414237 | 242.514 | 3445 | 6451 | 14 | 23 | 30 |
| instagram | 157.240.30.13 | 32934 | 45747 | 0x1 | 2022-10-30 23:55:22.128653 | 322.267 | 3743 | 9164 | 19 | 27 | 30 |

## Curation notes

We start with `cesnet-quic22.zip` from Zenodo (10.5281/zenodo.7409923): 28 daily CSVs with 153,226,273 QUIC flows of the CESNET2 backbone, 31 October to 27 November 2022, each labelled with a web service from its SNI domain (Luxemburk et al., Data in Brief 2023).

- Prediction point: the flow record is exported (the connection idle for 65 s, or 5 minutes of activity), and the monitor labels the record (for reporting, accounting and audit, not inline enforcement) with a service from what it reads without decrypting the handshake: the packet sizes, directions and gaps, the flow's counters and histograms, the QUIC version in the clear header, the ports and the server's address. The labels it trains on come from the server names it can still read; a test flow's own server name is not an input. Potential leak, kept on purpose: the flow's counters (`duration`, bytes and packets each way), `flow_end_reason` and the packet histograms exist only once the flow ends, which the export point allows; at a point right after the first 30 packets, without these whole-flow columns and `time_first`, a LightGBM scores 0.092 / 0.122 / 0.087 log loss against 0.078 / 0.104 / 0.074 with the shipped features (17 / 22 / 27 November; trained on a random 1M flows of each train side, tested on the stored 500k; a gain of 0.013 to 0.018 per window, about 15% of the score; a fresh 200-tree fit of the same two arms gives 0.018 to 0.020, so the size depends on settings the figures above do not state). That arm is a lower bound on the cost of a prediction point before the flow closes rather than the cost itself: it still carries the flow's packet total, since `ppi_len` is min(`packets` + `packets_rev`, 30) on every one of the 1.5M test flows and the missing pattern of the 88 per-packet columns repeats it (on the 62.0% of test flows with at most 30 packets the direction columns alone reproduce `packets` and `packets_rev` exactly), so such a frame cannot be built by dropping columns at all. Kept by the curator's decision (2026-12-12): both points are valid and make slightly different tasks; this one is the visibility on exported flow records, which is what the source's models do (they read the flow's counters, its end reason and the whole-flow histograms), though not the inline use (QoS prioritization, network-usage policies) the source names as its motivation. The nearest opposite case in the collection is `online_shoppers_purchasing_intention_dataset`, retired because every row sums up the finished visit and its release allowed no earlier prediction point to be rebuilt; here the point is the export of the record the use case acts on, and the earlier point exists in the data and is measured above.
- Download: the whole release (all four weeks are training history for the windows). `_prepare_raw_files` reads the 28 daily files once and writes every flow, typed, into one parquet file (153,226,273 flows, 15.9 GB; no `ID` repeats), plus the count of all flows per hour and service for the window table.
- The row budget: every flow ships before the split, 140,473,648 of the 102 services after `_clean`. The frame holds 135,926,482 of them: every flow up to 25 November, and 500k of 27 November (26 November, the newest window's gap, is in no split). The train sides (83.8M to 135.4M flows) are above the 1M budget, so the dataset ships as this `_1m` version. Each one-day test window keeps 500k of its 2.47M to 7.89M flows, drawn at random within the window and stratified on the service (v2 split protocol), and each train side holds every flow before its gap. The container records the 1M train budget, and a benchmark sub-samples each train side to 1M flows before a fit (`subsample_train`: a random 1M of the newest year before the window, here all earlier flows). The whole release ships, not a sample of it. On the train side that is the row budget's own rule, that every train side keeps every row available to it while a benchmark draws its million at fit time; on the test side a 1-in-20 sample would leave 123k to 395k flows per test day, with about 1.4 and 2.6 expected flows of the rarest service on 17 and 27 November (TP-8). What a model gains from the history above the 1M draw is not measured (the curator's decision of 2026-12-02 was taken with that named). Known limit: building the frame takes about 450 GB of memory, which a re-check needs too, and the bundle's duplicate and pure-value checks exceed their cell budget, so they were run outside it (`accepted_check_warnings`).
- Rows: the 102 services of the authors' list. We drop the three background classes (`google-background`, `facebook-background`, `default-background`: 8.3% of the release, sampled 1 in 15), the flows of other services that the data article keeps "for open-world scenarios" (Sect. 3.1); the evaluation paper trains and scores on the 102 services (Table I, 102 outputs in its appendix) and names unknown classes as a limitation (Sect. VI). On the network, one QUIC flow in seven is of no listed service: the release's daily counts before sampling give 84.2% to 85.1% service flows on every day, so a deployed model would force those flows into one of the 102. Where they would land is measured on the release: 63.7% of the 12,752,625 background flows go to a server address that also serves a listed service (`default-background` 27.5%, `google-background` 96.0%, `facebook-background` 99.9%), so the misattribution is concentrated, not spread. Giving each such flow the dominant listed service of its address and scaling to the network by the published sampling ratios raises the reported byte volume of `google-services` by 150% and of `google-play` by 44%, against +5.0% over all 102 and at most +1.8% for `instagram`, `facebook-media` and `youtube`, which carry two thirds of the bytes; that is the address lookup's behaviour, not a model's, and the flows that meet no listed address (72.5% of `default-background`) would go wherever the packet features point. The frame holds no rows on which a "none of the above" threshold could be set, since the background classes are dropped. The labels come from flows whose server name was readable; the flows Encrypted Client Hello hides (rare in November 2022) concentrate on shared CDN fronts, where the address carries far less of the service than here. The flows left out have no class in the 102-service label space, which is why no `Selection Bias` marker is set here, unlike the two malware releases that drop files whose true class is one the model predicts; the per-service sampling of the listed services changes only the class shares.
- We drop `QUIC_SNI`, the server name the label is mapped from by `servicemap.csv` (each of the 197,513 names among the service flows maps to one class), and `QUIC_USERAGENT` (0.23% of the flows), read like it from the decrypted first packet, which the use case does not read (LEAK-10). `CATEGORY` is a function of the service and leaves.
- We drop the flow `ID` and the client's address (`SRC_IP`, anonymised by Crypto-PAn per the data article) (CLEAN-3), and `TIME_LAST`, the start plus `DURATION` (within 30 microseconds).
- Constant over the task rows (CLEAN-5): `PROTOCOL` (17, UDP), `DST_PORT` (443, the authors' filter), and the first packet's direction (+1, client to server) and gap (0 ms). No column is all missing and no column copies another. The smallest size bin of both histograms (packets under 16 bytes) is not constant and ships: `psize_bin1` is non-zero in 16 flows (1, once 5; 9 services), `psize_bin1_rev` in 79 (1 to 3; all `apple-privaterelay`).
- The packet sequence ships one column per packet and value (`ppi_ipt_02` to `ppi_ipt_30` in milliseconds, `ppi_dir_02` to `ppi_dir_30` the packet's direction, `ppi_size_01` to `ppi_size_30` in bytes of UDP payload), as the paper's LightGBM reads it ("each packet position in PSTATS as a separate feature", Sect. IV-B); positions past the flow's packet count (`ppi_len`, 2 to 30; 59.3% of the flows have fewer than 30) are missing, where the paper's CNN pads with zeros. We do not scale, clip or zero out any position (the paper's preprocessing and its no-handshake variant are modelling choices). The directions, released as +1 (client to server) and -1 (server to client) and nothing else, are a code of two directions and ship as categories in words, `client to server` and `server to client` (CLEAN-14; the curator's decision, 2026-12-12); the field's sequence models multiply each size by the direction's sign, which a model can rebuild from the category. The library has no special-feature kind for a packet sequence yet, so it is not declared as one; revisit when one lands.
- The four packet histograms (8 logarithmic bins of sizes and gaps per direction over the whole flow) ship as 32 count columns named as in the paper (`psize_bin1` to `psize_bin8`, `psize_bin1_rev` ..., `ipt_bin1` to `ipt_bin8_rev`); a direction's size bins sum to its packet count.
- The three exclusive end-reason flags become `flow_end_reason` (idle timeout 99.5%, active timeout 0.46%, other 0.04%) (CLEAN-12). The QUIC version, a 32-bit code written in decimal, is its hex code (`0x1` 90.0%, version 1; `0xfaceb002` 6.6%, `0xfaceb001`, `0xfaceb00e`, the versions of Meta's QUIC stacks (mvfst); `0xff00001d` 3.4%, IETF draft 29; names from the QUIC working group's versions list), categorical; so are the destination address and its autonomous system number (CLEAN-14). The client port stays a number, as in tls_os_fingerprinting_masaryk_1m.
- Potential shortcut, kept on purpose: the server's address (`dst_ip`, 19,046 addresses among the release's service flows and 18,859 in the shipped frame; 14.2% of them IPv6, with 3.4% of the flows) and its autonomous system (`dst_asn`, 1,250 on the release and 1,230 in the frame) stay as categories. The monitor sees both in the clear at the prediction point (USE-6), and the paper names a lookup of addresses as a classifier of its own (its "IP baseline", 68.68% accuracy, Table I) and an ensemble with it as future work (Sect. VII); its ML models leave the address out. The address is no label construction (the label comes from the server name; 18.7% of the addresses serve several services, and they carry 64.4% of the flows), but it is the strongest input: on the shipped windows (17 / 22 / 27 November; a random 1M training flows of each train side, the stored 500k test flows) a LightGBM scores log loss 0.078 / 0.104 / 0.074 with every feature (accuracy 97.5% / 96.6% / 97.6%, macro recall 93.6% / 93.0% / 94.8%) and 0.253 / 0.294 / 0.235 without the address and the network. 99.9% or more of a window's flows go to an address seen before its gap (0.004% to 0.10% unseen per one-day window against the whole train side, over the candidate days 16 to 27 November); against a random 1M of the train side, 0.17% to 0.29% of the shipped windows' test flows meet an unseen address, so the score is almost entirely a score on known servers: the new-server case, where a lookup fails and the packet features carry the flow, is too small a share of a window to move the mean. The address decides less of the traffic than of the addresses: 15,484 of 19,046 addresses serve a single service, but only 38% of the flows and 40% of the bytes go to one. Against the field (TP-11): the evaluation paper's own best model reaches 80.87% accuracy, with 98.26% provider-level accuracy, 80.65% macro F1 and 78.05% macro recall (TMA 2023, Table I, the three-week evaluation of Sect. V), against 97.5% / 96.6% / 97.6% here. The difference is the four identity columns the paper leaves out (the address, the network, the port and the version) and the horizon, not a better model: on the same rows and the same model, dropping those four costs 95.3% accuracy down to 88.2% (log loss 0.148 to 0.397, one window), and the paper trains once on the first week and tests the next three, where every window here trains on 16 to 26 days and tests the next day. Kept by the curator's decision (2026-12-02): the source left the address out to study the encrypted-traffic features apart, while the operator's use case holds it, so the task is to improve over the lookup.
- The release's times are UTC: each daily file runs from 23:00 UTC of the day before (local midnight) and flows peak at 9 to 12 UTC. We ship `time_first` in Prague time (UTC+1 for every flow), so the windows are the operator's days. It is also a model input, since the monitor holds the flow's start time at export (USE-6), and what to do with it is the participant's choice: handed to a tree as a raw epoch second it costs 0.0006 to 0.0024 log loss on the three windows (0.0835 to 0.0829, 0.1100 to 0.1076, 0.0806 to 0.0795), because under a temporal split every test value lies beyond the training range and a split on it sends the whole window down one extrapolated branch, while an encoding into hour and weekday reads the daily and weekly cycle these notes describe.
- Note: the services were sampled at collection, each at its own rate (the top 5% 1 in 15, the bottom 60% not at all; data article Sect. 3.4), so the class mix is softened against the network's. The score uses the release's mix, unweighted (metric reason); the counts before sampling ship with the release. The score is also a mean over flows, while the traffic report the use case names is a sum over bytes, and flows are very unequal in bytes: on the shipped test folds the top 1% of flows carry 72% of them, `instagram`, `facebook-media`, `youtube` and `google-usercontent` hold 17.0% of the score's weight and 65.6% of the bytes, and `google-www`, `-ads`, `-services`, `-play`, `-gstatic`, `-fonts` and `spotify` hold 42.3% of the score's weight and 7.7% of the bytes. The field calls the volume-weighted score byte accuracy (Moore and Zuev 2005 Sect. 5.1; Nguyen and Armitage 2008 Sect. II-B-2, which puts flow accuracy with QoS and byte accuracy with an operator's load analysis); no source of this task reports one, and the byte counters are themselves features, so the unweighted per-flow score has the same best prediction for every flow and is kept (MET-15, MET-17).
- Anomaly: the first two days (31 October, 1 November) hold about half the flows of the later Mondays and Tuesdays, at every hour of the day (3.3M each, against 7.4M to 7.9M), which the source does not explain; they are training history only.
- Repairs (CLEAN-11): 1,304 flows (one cell each, in `ppi_ipt_02` to `ppi_ipt_30`) hold a negative inter-packet gap down to -153 ms, impossible (most likely packets reordered at capture), set to missing; `dst_asn` 65535 (a reserved number, most likely a failed lookup; 30 flows) is set to missing.
- Note: 600,867 flows (0.43%) last longer than the 300 s active timeout, up to 364 s, and 133 of the 140,473,648 service flows (131 of the shipped frame) have a packet-sequence duration more than a millisecond above the flow's, by up to 1.0 s; both are kept as released. The packet-sequence duration is rounded to the millisecond, which explains the 30.5% of service flows that exceed `duration` by at most a millisecond, not these 133. Both durations (`duration`, `ppi_duration`) are in seconds.
- Note: rare services stay (TP-8): every one-day test window holds all 102 services; its stratified 500k keep about 6 to 18 flows of its rarest service (bitdefender-nimbus, 29 of 2.47M flows on 17 November and 51 of 2.78M on 27 November; uber, 287 of 7.89M on 22 November). In the earlier frame (4-day windows of the 1-in-20 sample) the ten rarest services held 0.08% of a test window's flows and 1.5% of a LightGBM's log loss (oldest window, 100k training flows, with the address). No exact copies: over the shipped columns no two of the release's 140,473,648 service flows are equal, and no two rows of the shipped 135,926,482-row frame, which holds only through the start time to the microsecond. Without `time_first`, 635 pairs of the frame's rows are equal (23 of them with different services), nine rows in a million; the same comparison on the release gives 785 pairs (31 with different services). Both counts compare the stored values bit for bit and every pair was then read value by value; a hash that treats a stored -0.0 in `duration` or `ppi_duration` as 0.0, which no model can tell apart, puts the frame's count at 826 pairs (31). At most 6 of a window's 500,000 test flows have such a copy anywhere in its train side, about one in 100,000, and none once `time_first` is counted; 1,170 of the 1,270 rows are two-packet flows of a few milliseconds, mostly `microsoft-outlook` and `gmail`, whose feature vector has few possible values. The range of 20 to 64 that stood here counts the whole test day before the stratified draw. Run on the shipped frame at the check's own threshold (a value on at least 1% of the rows, at least 99.5% of it one service), the pure-value check finds eight values: six server addresses (Instagram's 157.240.30.63, Spotify's 35.186.224.25, Snapchat's 35.190.43.134, Google's public resolvers 8.8.8.8 and 8.8.4.4 for `dns-doh`, and 157.240.30.35 for `facebook-web`), one network (Apple's 36183, which holds 7 flows of other services among its 1.6M on the full release, the rest `apple-privaterelay`) and one packet size: `ppi_size_03` = 114 bytes is `apple-privaterelay` on 1,403,074 flows, 99.6% of them, largely the same traffic as that network. Dedicated servers and the protocol a client speaks, both read off the wire at the prediction point, and neither is the label in another shape; at a 100-row threshold the same shapes repeat (1,723 addresses, 116 networks, 25 packet sizes) and no other column holds a pure value at any threshold, nor is any column's being missing pure for a service. 15,484 of the release's 19,046 addresses serve a single service, 15,312 of the frame's 18,859.
- Note: the task is not trivial (TP-4) and not solved, and the probe's families do not rank methods here. On the full release's three windows (the benchmark's 1M draw of each train side, the stored 500k test flows) the task probe (2026-12-12, the packet directions as categories) scores log loss 0.614 for a random forest (macro ROC AUC 0.962) and 3.537 for the class shares, while its linear model (24.9) and LightGBM with the library's defaults (22.5 in the probe; 29.7 to 31.4 with 9% to 14% accuracy on the 1M draw, and 30.7 to 32.6 without the address and the network, so no column causes it) are saturated rather than weak: with 102 classes the multiclass hessian is about 0.02 a row, an unbounded leaf runs the margins away within a few rounds, and the default fit reaches 19% accuracy on its own training rows. On 50,000 rows a side the same model and tree count give macro ROC AUC 0.504 as released and 0.9957 with a hessian floor and a clamp on the leaf outputs (`min_sum_hessian_in_leaf` 10, `max_delta_step` 2), which make it train: 0.078 / 0.104 / 0.074 (17 / 22 / 27 November), with a class-balanced log loss of 0.20 to 0.25; a benchmark's GBM configurations need such a floor here. The probe's linear pipeline refits far better under another recipe (0.455 on a random 200k of a train side at 200 solver iterations, against the probe's newest 200k at 2,000; the run that would separate the solver budget from the training window did not finish), so its 24.9 prices that recipe, not the family. Reference points, so that a diverged run can be told from a bad one: the class shares 3.537, a lookup of the server address 0.81 to 0.87, a random forest 0.46 to 0.61 depending on the training rows and the leaf size, a stabilised LightGBM 0.074 to 0.104, and a participant who multiplies the address posterior into a sharpened forest about 0.15. The probe flags `few_minority`: its test-side cap draws a random, unstratified 200k of a window's 500k stored flows, which keeps 0 bitdefender-nimbus, 3 pocasidata-cz and 4 livescore flows in the sparest window, while the stratified 500k that ship hold all 102 services in every window and 6 to 18 flows of each window's rarest (9, 18 and 6; no class under 5 in any window; TP-8 keeps them, and 6 of 500,000 is 0.0012% of the score's weight). The address as a lookup of each server's earlier services scores 0.81 to 0.87 on the shipped windows (built from the 1M draw or the whole train side), with 68.7% to 71.4% accuracy; on the earlier frame it reached 68.5% to 70.3% (the paper's IP baseline: 68.68%).
- Note: the leak probes find no shortcut beyond the address. On the full release's three windows, each feature alone (macro ROC AUC): the address 0.982, the network 0.834, `psize_bin3_rev` 0.729, the first packet's size 0.722; the missing indicators (at most 0.586) and the number format (0.502) only repeat the flow's packet count; no test flow has an exact copy in its train side (1.5M test flows against the whole train sides); the probe's all-features LightGBM collapses like the library defaults above (0.508). With a stable LightGBM on the earlier frame (20k rows per side): all features 0.984, without the address 0.966. The YouTube share rises on every weekend and on the 17 November holiday (6.5% to 7.0% of the flows on weekend days, 6.4% on the holiday, 4.5% to 5.1% on working days from 2 November), the weekly cycle, not censoring: the label is set when the connection starts; the period probe flags 27 November for it (6.7%) and for its 500k rows (the test-side cap).

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 day, starting at 2022-11-27, 2022-11-22, 2022-11-17, newest first; train is all earlier data up to a gap of 1 days. The test windows by `time_first`, as listed: 2022-11-27 00:00:00.182286 to 2022-11-27 23:58:52.735417 (500,000 test, 135,426,482 train rows); 2022-11-22 00:00:00.116170 to 2022-11-22 23:59:59.892356 (500,000 test, 100,009,968 train rows); 2022-11-17 00:00:00.449793 to 2022-11-17 23:59:59.634055 (500,000 test, 83,836,541 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

We test three days of November 2022 (Prague days of the flow's first packet), each as its own window, newest first: Sunday 27 November (the newest day, a weekend day), Tuesday 22 November (a plain working day) and Thursday 17 November (the Czech public holiday, Struggle for Freedom and Democracy Day); each trains on every flow up to the day before the window's previous day (a one-day gap). The horizon is one day, a daily refit: the source names no refit cadence (the evaluation paper trains one model on the first week and tests it on each of the next three, TMA 2023, Sect. IV-V; CESNET's DataZoo sets train and test periods without a gap), and its drift builds within days (Google's certificate change in the second week, "substantial data drift can develop within a single week", Sect. VI). The gap: the label is the server name of the connection's own first packet, but the monitor holds a flow's record and label only at export, up to about 6 minutes after its first packet (65 s idle, 5 minutes active); without a gap, 1,783 to 3,915 training flows of the earlier 4-day windows were exported after their window began (SPLIT-10). That delay needs only about six minutes; the one-day gap is a refit lag: the model is trained during the gap day on the flows up to its midnight, every one of whose labels is known before the window starts (3,387 / 3,318 / 2,012 training flows of the 17 / 22 / 27 November windows leave the monitor after the gap day's midnight, counting the 65 s idle flush that follows the last packet, none after the window's start, the latest at 00:05:27, 00:04:49 and 00:05:41 of the gap day), and labels the day after. Why these three: the curator asked for three one-day windows with a one-day gap, on diverse days above the floor (2026-12-02), the count SPLIT-15 aims at for the task's size. A one-day gap leaves 16 to 27 November as candidates (a window on 15 November would train on 49.2% of the 140.47M service flows, below SPLIT-14's half); the three days are five days apart and cover the three kinds of day whose class mix differs (YouTube holds 6.7% of the flows on 27 November, 6.4% on the 17 November holiday, 4.8% on 22 November), and they train on 59.7% (17 November), 71.2% (22 November) and 96.4% (27 November) of the service flows, so each train side is a different, longer history. Two of the three windows are weekend-like days (27 November a Sunday; 17 November a holiday whose class mix is a Sunday's), which hold 15.5% of the release's service flows (Saturdays, Sundays and 17 November), so the mean over the windows gives weekend-like traffic two thirds of its weight. Each window keeps 500k of its flows and each train side every flow before its gap; a benchmark fits on a random 1M of the newest year before the window, here all earlier flows (the row budget, curation notes).

Notes: 31 October and 1 November are a capture break (half the flows of later days at every hour, a different class mix: Instagram about 10% of the flows against about 4.5% later); they are training history only, and dropping them gained a LightGBM 0.007 to 0.012 log loss on the earlier 4-day windows, near noise, so they stay. The YouTube share follows the weekly cycle (6.5% to 7.0% on weekend days, 4.5% to 5.1% on working days), so the three windows' class mixes differ by kind of day. The three fold scores are therefore not three independent refits and their spread is largely a spread across kinds of day: one model scored 0.504 on 27 November, 0.604 on 22 November and 0.527 on 17 November, in the same order as the weekday effect measured from a single fixed cut-off (weekend 0.554 against working day 0.612), and the same data split at random over the month scores 0.562. The training sides nest by design, and the benchmark's three 1M draws share 62% to 84% of their rows as well, because the sampler permutes the frame once with one fixed seed for every fold (with a per-fold seed they would share 0.7% to 1.2%); they still differ in the days they cover, 38.0% of the newest draw coming from days the oldest pool does not hold. The release's per-service sampling ratios move over the month (22 of the 102 services change ratio across days when the ratios are read to one decimal, 16 to the nearest whole number and 26 to two decimals, discord from 4.0 to 6.0), and the softened class mix amplifies the network's weekday drift: between the weekend and working-day class mixes the distance grows 1.2 times in total variation and 1.4 to 1.5 times in chi-square, Kullback-Leibler and Jensen-Shannon distance, while in L2 it falls a tenth; both show as drift. The capture ends by export time at midnight on 27 November Prague time, so the newest flow starts at 23:58:53 and the last record leaves the monitor at 23:59:58 (the 65 s idle flush), and flows of the last minutes still open then are missing: about 3,400 flows (0.12% of the day, about 600 of the stored 500k), mostly long ones; kept as released. At the other end, 1,799 flows start in the last minutes of 30 October (training only). Training on only the last 8 days before a window gained about 0.03 log loss on the earlier windows: the training history is the participant's choice.

3 repeat(s) x 1 fold(s) with seed 4267; train 83,836,541 to 135,426,482 rows, test 500,000 rows. Prediction horizon: 1 days. Gap between train and test: 1 days. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 135426482 | 500000 | 2022-10-30 23:54:23.084845 | 2022-11-25 23:59:59.979065 | 2022-11-27 00:00:00.182286 | 2022-11-27 23:58:52.735417 |
| 1 | 0 | 100009968 | 500000 | 2022-10-30 23:54:23.084845 | 2022-11-20 23:59:59.972639 | 2022-11-22 00:00:00.116170 | 2022-11-22 23:59:59.892356 |
| 2 | 0 | 83836541 | 500000 | 2022-10-30 23:54:23.084845 | 2022-11-15 23:59:59.961406 | 2022-11-17 00:00:00.449793 | 2022-11-17 23:59:59.634055 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows cesnet_quic22_service_classification_1m`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | Nov 2022 | Sun | 500000 | 0.996 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.3%, alza-www 0.2%, … | 0.075 | ppi_size_06 (0.08), psize_bin5_rev (0.07), dst_ip (0.06) | 2: psize_bin1, psize_bin1_rev | 0.0001 |
| 1 | Nov 2022 | Tue | 500000 | 0.736 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.2%, … | 0.097 | psize_bin5_rev (0.10), ppi_size_06 (0.07), psize_bin4_rev (0.07) | 2: psize_bin1, psize_bin1_rev | 0.0002 |
| 2 | Nov 2022 | Thu | 500000 | 0.617 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.2%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 0.152 | psize_bin5_rev (0.15), ppi_size_06 (0.11), psize_bin4_rev (0.10) | 2: psize_bin1, psize_bin1_rev | 0.0009 |

## Decisions

### 1. Test windows of one day after a one-day gap

SPLIT-14 asks for at least three windows that each train on at least half of the data; weekly windows over four weeks leave the second and third newest week below it. Days after a one-day gap give twelve candidates from 16 November, each with its own train side; three ship, one of each kind of day: Sunday 27 November, Tuesday 22 November and the 17 November holiday (counts of all 140M service flows of the release, by the Prague day of the flow's first packet).

| design | test window | service flows in the window | train share of all service flows |
|---|---|---|---|
| weekly, no gap (the paper's test weeks) | 21 Nov to 27 Nov 2022 | 40463680 | 0.712 |
| weekly, no gap (the paper's test weeks) | 14 Nov to 20 Nov 2022 | 30921955 | 0.492 |
| weekly, no gap (the paper's test weeks) | 07 Nov to 13 Nov 2022 | 39055358 | 0.214 |
| 4 days, no gap | 24 Nov to 27 Nov 2022 | 17177657 | 0.878 |
| 4 days, no gap | 20 Nov to 23 Nov 2022 | 25770937 | 0.694 |
| 4 days, no gap | 16 Nov to 19 Nov 2022 | 13688513 | 0.597 |
| 1 day after a 1-day gap (shipped) | Sun 27 Nov | 2781856 | 0.964 |
| 1 day after a 1-day gap | Sat 26 Nov | 2265310 | 0.928 |
| 1 day after a 1-day gap | Fri 25 Nov | 5084318 | 0.878 |
| 1 day after a 1-day gap | Thu 24 Nov | 7046173 | 0.822 |
| 1 day after a 1-day gap | Wed 23 Nov | 7814122 | 0.766 |
| 1 day after a 1-day gap (shipped) | Tue 22 Nov | 7893883 | 0.712 |
| 1 day after a 1-day gap | Mon 21 Nov | 7578018 | 0.694 |
| 1 day after a 1-day gap | Sun 20 Nov | 2484914 | 0.681 |
| 1 day after a 1-day gap | Sat 19 Nov | 1871852 | 0.657 |
| 1 day after a 1-day gap | Fri 18 Nov | 3307281 | 0.64 |
| 1 day after a 1-day gap (shipped) | Thu 17 Nov | 2468405 | 0.597 |
| 1 day after a 1-day gap | Wed 16 Nov | 6040975 | 0.544 |

### 2. Background flows left out

The three background classes hold flows of services outside the authors' 102, for open-world studies; the paper's classifiers are trained and scored on the 102 services only (counts of the release by ISO week of the flow's first packet).

| week | flows of the 102 services | background flows (3 classes) | background share |
|---|---|---|---|
| 43 | 1799 | 160 | 0.082 |
| 44 | 30030856 | 2644099 | 0.081 |
| 45 | 39055358 | 3544169 | 0.083 |
| 46 | 30921955 | 2844131 | 0.084 |
| 47 | 40463680 | 3720066 | 0.084 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `dataset_duplicates_skipped`: 18,350,075,070 cells against the checks' budget of 50,000,000, so the duplicate-column and duplicate- row checks do not run inside the bundle. Both were run outside it on the whole shipped frame, 135,926,482 rows by 135 columns, every cell, hashed row by row and column by column with a second, independently salted hash as a collision guard and every candidate pair then read value by value. Duplicate columns: none, and no column is all missing. A sample would have answered this wrongly: on the first 2,097,152 rows `psize_bin1` and `psize_bin1_rev` read as an exact copy pair, because their 16 and 79 non-zero flows are spread over the month. Duplicate rows: none over all 135 columns and none over the 134 features; without `time_first` 635 pairs are equal, nine rows in a million, and at most 6 of a window's 500,000 test flows have such a copy anywhere in its train side (the curation notes give the counts and the frames they are on).
- `dataset_pure_feature_value_skipped`: The same cell budget stops the pure-value check. It was run outside the bundle on the whole shipped frame and wider than the bundle's version: every categorical column at full cardinality (`dst_ip`'s 18,859 levels included) and every numeric column with at most 2,000 distinct values, 82 of the 134 features, against the bundle's 50 levels for a categorical and 20 for a numeric, which would have found none of them. At the bundle's own threshold there are eight pure values: six server addresses, Apple's network 36183 and `ppi_size_03` = 114 bytes (`apple-privaterelay` on 1,403,074 flows). At a 100-row threshold 1,864 values of the same three shapes, and no column outside the address, the network and the packet sizes holds a pure value at any threshold; no column's being missing is pure for a service either. Each has a mechanism the monitor reads off the wire at the prediction point (the curation notes).

## Data checks

### Feature summary

<details>
<summary>Show the table (135 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| ppi_dir_30 | category | 8.05991e+07 | 59.3 | 2 | server to client, client to server |
| ppi_dir_29 | category | 7.85292e+07 | 57.77 | 2 | server to client, client to server |
| ppi_dir_28 | category | 7.61006e+07 | 55.99 | 2 | server to client, client to server |
| ppi_dir_27 | category | 7.34125e+07 | 54.01 | 2 | server to client, client to server |
| ppi_dir_26 | category | 6.97676e+07 | 51.33 | 2 | server to client, client to server |
| ppi_dir_25 | category | 6.63896e+07 | 48.84 | 2 | server to client, client to server |
| ppi_dir_24 | category | 6.2605e+07 | 46.06 | 2 | server to client, client to server |
| ppi_dir_23 | category | 5.93784e+07 | 43.68 | 2 | server to client, client to server |
| ppi_dir_22 | category | 5.56071e+07 | 40.91 | 2 | server to client, client to server |
| ppi_dir_21 | category | 5.20932e+07 | 38.32 | 2 | server to client, client to server |
| ppi_dir_20 | category | 4.7316e+07 | 34.81 | 2 | server to client, client to server |
| ppi_dir_19 | category | 4.19406e+07 | 30.86 | 2 | server to client, client to server |
| ppi_dir_18 | category | 3.4591e+07 | 25.45 | 2 | server to client, client to server |
| ppi_dir_17 | category | 2.53787e+07 | 18.67 | 2 | server to client, client to server |
| ppi_dir_16 | category | 2.21284e+07 | 16.28 | 2 | server to client, client to server |
| ppi_dir_15 | category | 1.88597e+07 | 13.87 | 2 | server to client, client to server |
| ppi_dir_14 | category | 1.54756e+07 | 11.39 | 2 | server to client, client to server |
| ppi_dir_13 | category | 1.28154e+07 | 9.43 | 2 | server to client, client to server |
| ppi_dir_12 | category | 1.11202e+07 | 8.18 | 2 | client to server, server to client |
| ppi_dir_11 | category | 8.50643e+06 | 6.26 | 2 | client to server, server to client |
| ppi_dir_10 | category | 5.0669e+06 | 3.73 | 2 | client to server, server to client |
| ppi_dir_09 | category | 3.44378e+06 | 2.53 | 2 | client to server, server to client |
| ppi_dir_08 | category | 3.12487e+06 | 2.3 | 2 | server to client, client to server |
| ppi_dir_07 | category | 1.99474e+06 | 1.47 | 2 | server to client, client to server |
| ppi_dir_06 | category | 1.86853e+06 | 1.37 | 2 | server to client, client to server |
| ppi_dir_05 | category | 1.77598e+06 | 1.31 | 2 | server to client, client to server |
| ppi_dir_04 | category | 1.39028e+06 | 1.02 | 2 | server to client, client to server |
| ppi_dir_03 | category | 1.30586e+06 | 0.96 | 2 | server to client, client to server |
| dst_ip | category | 0 | 0 | 18859 | 157.240.30.18, 157.240.30.27, 142.251.36.138, 142.251.37.106, 142.251.36.106, 1… |
| dst_asn | category | 28 | 0 | 1230 | 15169, 32934, 13335, 8075, 3766, 36183, 12634, 5610, 16019, 16509 |
| quic_version | category | 0 | 0 | 5 | 0x1, 0xfaceb002, 0xff00001d, 0xfaceb001, 0xfaceb00e |
| service | category | 0 | 0 | 102 | google-www, google-ads, google-services, google-play, google-gstatic, youtube, … |
| ppi_dir_02 | category | 0 | 0 | 2 | server to client, client to server |
| flow_end_reason | category | 0 | 0 | 3 | idle timeout, active timeout, other |
| time_first | datetime64\[ns\] | 0 | 0 | 1.35918e+08 | 2022-11-15 11:14:44.497769, 2022-11-15 11:58:24.963187, 2022-11-14 12:08:56.054… |
| ppi_ipt_30 | float32 | 8.05992e+07 | 59.3 | 49867 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_30 | float32 | 8.05991e+07 | 59.3 | 1407 | 1250.0, 25.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 1200.0, 31.0, 45.0 |
| ppi_ipt_29 | float32 | 7.85292e+07 | 57.77 | 51267 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_29 | float32 | 7.85292e+07 | 57.77 | 1407 | 1250.0, 33.0, 25.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 45.0 |
| ppi_ipt_28 | float32 | 7.61006e+07 | 55.99 | 52045 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_28 | float32 | 7.61006e+07 | 55.99 | 1406 | 1250.0, 25.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 45.0 |
| ppi_ipt_27 | float32 | 7.34125e+07 | 54.01 | 51924 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_27 | float32 | 7.34125e+07 | 54.01 | 1407 | 25.0, 1250.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_26 | float32 | 6.97676e+07 | 51.33 | 52377 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_26 | float32 | 6.97676e+07 | 51.33 | 1407 | 25.0, 1250.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_25 | float32 | 6.63896e+07 | 48.84 | 50343 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 26.0 |
| ppi_size_25 | float32 | 6.63896e+07 | 48.84 | 1406 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_24 | float32 | 6.26051e+07 | 46.06 | 48856 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_24 | float32 | 6.2605e+07 | 46.06 | 1405 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_23 | float32 | 5.93785e+07 | 43.68 | 50182 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_23 | float32 | 5.93784e+07 | 43.68 | 1403 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 1200.0, 34.0, 31.0 |
| ppi_ipt_22 | float32 | 5.56071e+07 | 40.91 | 49891 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 7.0, 31.0, 8.0 |
| ppi_size_22 | float32 | 5.56071e+07 | 40.91 | 1397 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_21 | float32 | 5.20933e+07 | 38.32 | 50579 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_21 | float32 | 5.20932e+07 | 38.32 | 1389 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_20 | float32 | 4.7316e+07 | 34.81 | 52060 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_size_20 | float32 | 4.7316e+07 | 34.81 | 1364 | 33.0, 25.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_19 | float32 | 4.19406e+07 | 30.86 | 50378 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 31.0, 8.0 |
| ppi_size_19 | float32 | 4.19406e+07 | 30.86 | 1344 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 45.0 |
| ppi_ipt_18 | float32 | 3.4591e+07 | 25.45 | 52072 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 20.0, 8.0 |

(75 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (102 rows)</summary>

| service | count | pct |
|---|---|---|
| google-www | 10220110 | 7.52 |
| google-ads | 9707927 | 7.14 |
| google-services | 9030299 | 6.64 |
| google-play | 8095897 | 5.96 |
| google-gstatic | 7384743 | 5.43 |
| youtube | 6805066 | 5.01 |
| instagram | 6687442 | 4.92 |
| google-fonts | 6008744 | 4.42 |
| spotify | 5535211 | 4.07 |
| facebook-media | 4844025 | 3.56 |
| snapchat | 4780236 | 3.52 |
| facebook-graph | 4605611 | 3.39 |
| google-safebrowsing | 4475014 | 3.29 |
| facebook-web | 4160308 | 3.06 |
| dns-doh | 4090465 | 3.01 |
| google-usercontent | 3840701 | 2.83 |
| discord | 3556569 | 2.62 |
| google-authentication | 2886691 | 2.12 |
| microsoft-outlook | 1783714 | 1.31 |
| google-autofill | 1731425 | 1.27 |
| facebook-connect | 1628958 | 1.2 |
| apple-privaterelay | 1544156 | 1.14 |
| connectad | 1524610 | 1.12 |
| google-translate | 1403392 | 1.03 |
| openx | 1236737 | 0.91 |
| cloudflare-cdnjs | 1224677 | 0.9 |
| google-calendar | 1215865 | 0.89 |
| jsdelivr | 1151034 | 0.85 |
| google-docs | 937966 | 0.69 |
| facebook-messenger | 729856 | 0.54 |
| google-imasdk | 671378 | 0.49 |
| fontawesome | 608965 | 0.45 |
| google-drive | 511794 | 0.38 |
| microsoft-substrate | 462259 | 0.34 |
| google-pay | 451302 | 0.33 |
| facebook-gamesgraph | 438980 | 0.32 |
| joinhoney | 423999 | 0.31 |
| sme-sk | 416982 | 0.31 |
| google-photos | 408760 | 0.3 |
| playradio | 390149 | 0.29 |
| google-recaptcha | 373456 | 0.27 |
| whatsapp | 368053 | 0.27 |
| tiktok | 366780 | 0.27 |
| alza-www | 364634 | 0.27 |
| onesignal | 351598 | 0.26 |
| garmin | 324598 | 0.24 |
| firebase-crashlytics | 321508 | 0.24 |
| usercentrics | 320878 | 0.24 |
| alza-webapi | 313357 | 0.23 |
| chess-com | 307758 | 0.23 |
| chrome-remotedesktop | 294218 | 0.22 |
| csgo-market | 257057 | 0.19 |
| facebook-rupload | 256338 | 0.19 |
| xhamster | 252886 | 0.19 |
| hubspot | 251997 | 0.19 |
| unitygames | 240027 | 0.18 |
| tawkto | 228524 | 0.17 |
| easybrain | 227267 | 0.17 |
| dm-de | 214340 | 0.16 |
| google-colab | 203993 | 0.15 |

(42 more rows not shown)

</details>

### Numeric features

<details>
<summary>Show the table (100 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| src_port | 1.35926e+07 | 51489.3 | 13066.2 | 7 | 65535 |
| duration | 1.35926e+07 | 8.92985 | 28.1235 | 0 | 360.862 |
| bytes | 1.35926e+07 | 24907.9 | 3.4554e+06 | 1228 | 4.70045e+09 |
| bytes_rev | 1.35926e+07 | 157477 | 6.0591e+06 | 40 | 1.14281e+10 |
| packets | 1.35926e+07 | 50.1104 | 2763.12 | 1 | 3.68327e+06 |
| packets_rev | 1.35926e+07 | 142.128 | 4629.53 | 1 | 8.34455e+06 |
| ppi_len | 1.35926e+07 | 23.1401 | 7.25935 | 2 | 30 |
| ppi_duration | 1.35926e+07 | 3.1803 | 11.8976 | 0 | 356.647 |
| ppi_roundtrips | 1.35926e+07 | 4.55628 | 1.87265 | 0 | 15 |
| ppi_ipt_02 | 1.35926e+07 | 5.29708 | 27.0747 | 0 | 50667 |
| ppi_ipt_03 | 1.3462e+07 | 8.21391 | 49.9379 | 0 | 60230 |
| ppi_ipt_04 | 1.34535e+07 | 5.57989 | 39.2279 | 0 | 59984 |
| ppi_ipt_05 | 1.34146e+07 | 12.6012 | 167.862 | 0 | 63821 |
| ppi_ipt_06 | 1.34054e+07 | 8.89965 | 260.44 | 0 | 63710 |
| ppi_ipt_07 | 1.33928e+07 | 9.64322 | 207.245 | 0 | 60242 |
| ppi_ipt_08 | 1.32803e+07 | 28.5725 | 563.493 | 0 | 64428 |
| ppi_ipt_09 | 1.32483e+07 | 17.7867 | 424.171 | 0 | 64607 |
| ppi_ipt_10 | 1.30864e+07 | 38.3049 | 731.819 | 0 | 64667 |
| ppi_ipt_11 | 1.27434e+07 | 66.0775 | 995.169 | 0 | 64814 |
| ppi_ipt_12 | 1.24818e+07 | 58.4681 | 932.123 | 0 | 64616 |
| ppi_ipt_13 | 1.23122e+07 | 70.1057 | 1024.41 | 0 | 64612 |
| ppi_ipt_14 | 1.20465e+07 | 118.003 | 1619.28 | 0 | 64850 |
| ppi_ipt_15 | 1.17079e+07 | 118.279 | 1596 | 0 | 64745 |
| ppi_ipt_16 | 1.13811e+07 | 156.765 | 1876.82 | 0 | 64926 |
| ppi_ipt_17 | 1.10558e+07 | 168.984 | 1883.43 | 0 | 64754 |
| ppi_ipt_18 | 1.01353e+07 | 351.118 | 2548.79 | 0 | 64846 |
| ppi_ipt_19 | 9.40014e+06 | 391.506 | 2683.64 | 0 | 64987 |
| ppi_ipt_20 | 8.86236e+06 | 332.487 | 2558.72 | 0 | 64832 |
| ppi_ipt_21 | 8.3836e+06 | 328.097 | 2528.99 | 0 | 64978 |
| ppi_ipt_22 | 8.03208e+06 | 304.49 | 2487.74 | 0 | 64992 |
| ppi_ipt_23 | 7.65478e+06 | 325.249 | 2579.63 | 0 | 64985 |
| ppi_ipt_24 | 7.3324e+06 | 291.186 | 2425.5 | 0 | 64991 |
| ppi_ipt_25 | 6.95455e+06 | 334.362 | 2640.22 | 0 | 64999 |
| ppi_ipt_26 | 6.61616e+06 | 351.565 | 2802 | 0 | 64998 |
| ppi_ipt_27 | 6.25148e+06 | 366.895 | 2819.66 | 0 | 64996 |
| ppi_ipt_28 | 5.98222e+06 | 338.868 | 2804.69 | 0 | 64997 |
| ppi_ipt_29 | 5.73986e+06 | 326.399 | 2727.72 | 0 | 64998 |
| ppi_ipt_30 | 5.53238e+06 | 305.68 | 2657.85 | 0 | 64996 |
| ppi_size_01 | 1.35926e+07 | 1257.01 | 39.9456 | 1200 | 1357 |
| ppi_size_02 | 1.35926e+07 | 701.618 | 579.524 | 12 | 1357 |
| ppi_size_03 | 1.3462e+07 | 916.33 | 428.357 | 12 | 1357 |
| ppi_size_04 | 1.34535e+07 | 872.567 | 456.424 | 12 | 1452 |
| ppi_size_05 | 1.34146e+07 | 654.502 | 504.468 | 21 | 1452 |
| ppi_size_06 | 1.34054e+07 | 465.471 | 513.214 | 12 | 1452 |
| ppi_size_07 | 1.33928e+07 | 381.525 | 490.117 | 21 | 1452 |
| ppi_size_08 | 1.32803e+07 | 332.726 | 471.21 | 21 | 1452 |
| ppi_size_09 | 1.32483e+07 | 321.336 | 450.759 | 21 | 1472 |
| ppi_size_10 | 1.30864e+07 | 319.993 | 443.755 | 21 | 1472 |
| ppi_size_11 | 1.27434e+07 | 296.626 | 439.57 | 21 | 1472 |
| ppi_size_12 | 1.24818e+07 | 311.423 | 437.012 | 21 | 1472 |
| ppi_size_13 | 1.23122e+07 | 326.216 | 435.798 | 21 | 1472 |
| ppi_size_14 | 1.20465e+07 | 306.101 | 434.877 | 21 | 1472 |
| ppi_size_15 | 1.17079e+07 | 302.815 | 442.156 | 21 | 1472 |
| ppi_size_16 | 1.13811e+07 | 309.183 | 446.1 | 21 | 1472 |
| ppi_size_17 | 1.10558e+07 | 311.545 | 453.97 | 21 | 1472 |
| ppi_size_18 | 1.01353e+07 | 335.658 | 468.829 | 21 | 1472 |
| ppi_size_19 | 9.40014e+06 | 360.086 | 486.863 | 21 | 1472 |
| ppi_size_20 | 8.86237e+06 | 370.323 | 492.925 | 21 | 1472 |
| ppi_size_21 | 8.3836e+06 | 381.81 | 499.929 | 21 | 1472 |
| ppi_size_22 | 8.03209e+06 | 400.218 | 510.588 | 22 | 1472 |

(40 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (114 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| dst_asn | 1 | 15169 | 9348219 | 68.77 |
| dst_asn | 2 | 32934 | 2338024 | 17.2 |
| dst_asn | 3 | 13335 | 1273105 | 9.37 |
| dst_asn | 4 | 8075 | 224608 | 1.65 |
| dst_asn | 5 | 3766 | 188113 | 1.38 |
| dst_ip | 1 | 157.240.30.18 | 648963 | 4.77 |
| dst_ip | 2 | 157.240.30.27 | 483931 | 3.56 |
| dst_ip | 3 | 142.251.36.138 | 475430 | 3.5 |
| dst_ip | 4 | 142.251.37.106 | 455268 | 3.35 |
| dst_ip | 5 | 142.251.36.106 | 447226 | 3.29 |
| flow_end_reason | 1 | idle timeout | 13524985 | 99.5 |
| flow_end_reason | 2 | active timeout | 61465 | 0.45 |
| flow_end_reason | 3 | other | 6198 | 0.05 |
| ppi_dir_02 | 1 | server to client | 7019825 | 51.64 |
| ppi_dir_02 | 2 | client to server | 6572823 | 48.36 |
| ppi_dir_03 | 1 | server to client | 7055411 | 51.91 |
| ppi_dir_03 | 2 | client to server | 6406596 | 47.13 |
| ppi_dir_03 | 3 | &lt;NA> | 130641 | 0.96 |
| ppi_dir_04 | 1 | server to client | 11118138 | 81.8 |
| ppi_dir_04 | 2 | client to server | 2335353 | 17.18 |
| ppi_dir_04 | 3 | &lt;NA> | 139157 | 1.02 |
| ppi_dir_05 | 1 | server to client | 9384733 | 69.04 |
| ppi_dir_05 | 2 | client to server | 4029870 | 29.65 |
| ppi_dir_05 | 3 | &lt;NA> | 178045 | 1.31 |
| ppi_dir_06 | 1 | server to client | 8440973 | 62.1 |
| ppi_dir_06 | 2 | client to server | 4964384 | 36.52 |
| ppi_dir_06 | 3 | &lt;NA> | 187291 | 1.38 |
| ppi_dir_07 | 1 | server to client | 8287746 | 60.97 |
| ppi_dir_07 | 2 | client to server | 5105055 | 37.56 |
| ppi_dir_07 | 3 | &lt;NA> | 199847 | 1.47 |
| ppi_dir_08 | 1 | server to client | 6690676 | 49.22 |
| ppi_dir_08 | 2 | client to server | 6589646 | 48.48 |
| ppi_dir_08 | 3 | &lt;NA> | 312326 | 2.3 |
| ppi_dir_09 | 1 | client to server | 7878263 | 57.96 |
| ppi_dir_09 | 2 | server to client | 5370044 | 39.51 |
| ppi_dir_09 | 3 | &lt;NA> | 344341 | 2.53 |
| ppi_dir_10 | 1 | client to server | 7118596 | 52.37 |
| ppi_dir_10 | 2 | server to client | 5967781 | 43.9 |
| ppi_dir_10 | 3 | &lt;NA> | 506271 | 3.72 |
| ppi_dir_11 | 1 | client to server | 6745052 | 49.62 |
| ppi_dir_11 | 2 | server to client | 5998320 | 44.13 |
| ppi_dir_11 | 3 | &lt;NA> | 849276 | 6.25 |
| ppi_dir_12 | 1 | client to server | 6452854 | 47.47 |
| ppi_dir_12 | 2 | server to client | 6028929 | 44.35 |
| ppi_dir_12 | 3 | &lt;NA> | 1110865 | 8.17 |
| ppi_dir_13 | 1 | server to client | 6557590 | 48.24 |
| ppi_dir_13 | 2 | client to server | 5754651 | 42.34 |
| ppi_dir_13 | 3 | &lt;NA> | 1280407 | 9.42 |
| ppi_dir_14 | 1 | server to client | 6790790 | 49.96 |
| ppi_dir_14 | 2 | client to server | 5255732 | 38.67 |
| ppi_dir_14 | 3 | &lt;NA> | 1546126 | 11.37 |
| ppi_dir_15 | 1 | server to client | 6043813 | 44.46 |
| ppi_dir_15 | 2 | client to server | 5664089 | 41.67 |
| ppi_dir_15 | 3 | &lt;NA> | 1884746 | 13.87 |
| ppi_dir_16 | 1 | server to client | 6128265 | 45.09 |
| ppi_dir_16 | 2 | client to server | 5252796 | 38.64 |
| ppi_dir_16 | 3 | &lt;NA> | 2211587 | 16.27 |
| ppi_dir_17 | 1 | server to client | 5870932 | 43.19 |
| ppi_dir_17 | 2 | client to server | 5184913 | 38.14 |
| ppi_dir_17 | 3 | &lt;NA> | 2536803 | 18.66 |

(54 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
