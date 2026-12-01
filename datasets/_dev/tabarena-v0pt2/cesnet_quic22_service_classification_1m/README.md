---
report_format: data-foundry-report-v2
unique_name: cesnet_quic22_service_classification_1m
container_format: 2
checksum: v2:9610ef40e334e952667dee11a75cb8f8f72f54e458cf062f018196b1abfe0355
build: null
build_stale: false
data:
  n_rows: 6666145
  n_features: 132
  dtypes:
    category: 5
    datetime64[ns]: 1
    float32: 88
    float64: 2
    int32: 30
    int64: 7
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
  time_horizon: 4
  time_horizon_unit: days
  time_gap: null
  time_gap_unit: null
  reason: 'We use each of the last three 4-day periods (16 to 19, 20 to 23 and 24
    to 27 November 2022, Prague days of the flow''s first packet) as a test window,
    newest first, and all earlier flows as train data; the horizon is 4 days. The
    evaluation paper trains one model on the first week and tests it on each of the
    next three (TMA 2023, Sect. IV-V), which trains on 21% of the service flows and
    scores one model on three periods. SPLIT-14 asks for at least three windows that
    each train on at least half of the data: weekly windows cannot give them (the
    week of 14 November trains on 49.2% of the 140M service flows, the week of 7 November
    on 21.4%), and four days is the widest length that can (the windows train on 59.7%,
    69.4% and 87.8%; five days would leave the oldest at 47.3%). A refit every few
    days is a plausible cadence for a monitor that labels its training flows from
    the server names it can still read, and the paper''s own drift (Google''s certificate
    change in the second week) built up within days. No gap: the label is the server
    name of the connection''s own first packet, known when the flow record is exported.
    Each window keeps at most 500k of its flows and each train side every earlier
    flow of the fixed 1-in-20 sample of the release; a benchmark fits on a random
    1M of the newest year before the window, here all earlier flows (the row budget,
    curation notes).


    Notes: 31 October and 1 November are a capture break (half the flows of later
    days at every hour, a different class mix: Instagram about 10% of the flows against
    about 4.5% later); they are training history only, and dropping them gains a LightGBM
    0.007 to 0.012 log loss, near noise, so they stay. The oldest test window (16
    to 19 November) holds the Czech public holiday of 17 November and the bridge day
    after it, so its class mix leans to a weekend''s. Shifts of the release''s per-service
    sampling rates over the month show as drift. Training on only the last 8 days
    before a window gains about 0.03 log loss: the training history is the participant''s
    choice.'
  n_train:
    min: 4193014
    max: 6166145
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
  warnings:
  - task_stratify_high_cardinality
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted: {}
decisions:
- Test windows of four days
- Background flows left out
---

# cesnet_quic22_service_classification_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `service`, scored with `log_loss` on temporal splits by `time_first`. 6,666,145 rows and 132 features. Source: Other (2022).

Not built yet. The current definition gives checksum `v2:9610ef40e334e952667dee11a75cb8f8f72f54e458cf062f018196b1abfe0355`.

## In brief

**Question.** Which of 102 web services (Google Search, YouTube, Instagram, a Czech news site, ...) is behind this encrypted QUIC connection, judged from its traffic without reading its handshake?

**Use case.** An internet provider's flow monitoring labels each exported flow record of a QUIC connection on its backbone with the web service behind it, for traffic reporting, accounting and auditing flows whose server name it cannot read (Encrypted Client Hello hides it, or it is faked), without decrypting the connection's first packet; for example with a model refit every few days on the flows whose server name it could still read.

**One row.** One QUIC connection to a server on port 443 (a flow record, exported when idle for 65 s or after 5 minutes) on the backbone of CESNET2, the Czech research and education network of about half a million users, 31 October to 27 November 2022; a fixed 1-in-20 sample of the release's 140M service flows (7.0M).

**Predicted.** The web service, from the connection's server name mapped by the authors' list of each service's domains (102 services; flows of other services are left out).

**Known at prediction time.** The sizes, directions and gaps of the first 30 packets; the bytes and packets each way, the duration and why the record ended; histograms of all packet sizes and gaps; the QUIC version; the client port; the server's address and network (autonomous system); the start time.

**What the test data stands for.** Each test window is one of the last three 4-day periods (16 to 27 November 2022), up to 500,000 flows each; training is every earlier flow, of which a benchmark fits on a random million.

**Our changes to the source.** We leave out the server name and the user agent (both read from the decrypted handshake), the flows of services outside the 102, and the client's address; the packet lists become one column per packet and value, and the times are Prague time.

> **Use case fit: approximate (a stand-in with a known gap).** The flow records, features and server-name labels are what such a monitor exports. Gaps: a closed world (flows of services outside the 102 are left out, so no unknown service is tested); the class mix is the release's per-service sampling, not the network's; one network over four weeks.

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

On first use, `_prepare_raw_files` writes `flows_sample.parquet`, `flow_counts.parquet` into the same folder.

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
| rows x columns | 6,666,145 x 133 |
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
<summary>Feature types: 5 categorical, 0 string, 1 datetime</summary>

- categorical (5): `dst_ip`, `dst_asn`, `quic_version`, `flow_end_reason`, `service`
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

The first 5 of 6,666,145 rows of the final frame (the oldest rows: the frame is sorted by `time_first`); 12 of 133 columns, the target first. Cells are cut at 40 characters.

| service | dst_ip | dst_asn | src_port | quic_version | time_first | duration | bytes | bytes_rev | packets | packets_rev | ppi_len |
|---|---|---|---|---|---|---|---|---|---|---|---|
| instagram | 157.240.30.13 | 32934 | 48887 | 0x1 | 2022-10-30 23:55:00.820286 | 300.423 | 3787 | 9049 | 19 | 26 | 30 |
| microsoft-outlook | 40.101.76.162 | 8075 | 64462 | 0x1 | 2022-10-30 23:57:39.066725 | 304.815 | 9359 | 16895 | 48 | 55 | 30 |
| google-services | 142.251.36.110 | 15169 | 52606 | 0x1 | 2022-10-30 23:58:03.049415 | 74.7039 | 11859 | 8042 | 32 | 37 | 30 |
| instagram | 157.240.30.63 | 32934 | 50616 | 0x1 | 2022-10-30 23:58:27.211206 | 0.05043 | 2623 | 2094 | 3 | 6 | 9 |
| dns-doh | 8.8.4.4 | 15169 | 39868 | 0x1 | 2022-10-30 23:58:36.463397 | 65.0118 | 6503 | 11581 | 50 | 54 | 30 |

## Curation notes

We start with `cesnet-quic22.zip` from Zenodo (10.5281/zenodo.7409923): 28 daily CSVs with 153,226,273 QUIC flows of the CESNET2 backbone, 31 October to 27 November 2022, each labelled with a web service from its SNI domain (Luxemburk et al., Data in Brief 2023).

- Prediction point: the flow record is exported (the connection idle for 65 s, or 5 minutes of activity), and the monitor labels the record (for reporting, accounting and audit, not inline enforcement) with a service from what it reads without decrypting the handshake: the packet sizes, directions and gaps, the flow's counters and histograms, the QUIC version in the clear header, the ports and the server's address. The labels it trains on come from the server names it can still read; a test flow's own server name is not an input. Potential leak, kept on purpose: the flow's counters (`duration`, bytes and packets each way), `flow_end_reason` and the packet histograms exist only once the flow ends, which the export point allows; at a point right after the first 30 packets, without these whole-flow columns and `time_first`, a LightGBM scores mean log loss 0.260 against 0.220 with the shipped features (3 windows, review panel's task gamer).
- Download: the whole release (all four weeks are training history for the windows). `_prepare_raw_files` reads the 28 daily files once and keeps a fixed 1-in-20 hash sample of the flows by their unique `ID` (7,663,274 flows; no `ID` repeats in it), plus the count of all flows per hour and service for the window table (the row budget, below).
- The row budget: before the split, `_prepare_raw_files` keeps a fixed 1-in-20 hash sample of the release's 153,226,273 flows (the SplitMix64 hash of each flow's unique `ID`, so the sample is the same on every run and parser block): 7,663,274 flows, 7,026,437 of the 102 services after `_clean`. The train sides (4.19M to 6.17M flows) are above the 1M budget, so the dataset ships as this `_1m` version. Each 4-day window keeps at most 500k of its 684k to 1.29M flows, drawn at random within the window and stratified on the service (v2 split protocol), and each train side holds every earlier flow. The container records the 1M train budget, and a benchmark sub-samples each train side to 1M flows before a fit (`subsample_train`; by default a random 1M of the newest year before the window, here all earlier flows). The 1-in-20 sample changes no expected class share and leaves every window and train side above its budget.
- Departure: the definitions guide asks that a temporal frame is not sampled before the split (a Should); we sample it because the 28 daily files hold 153M flows (89 GB unpacked) that no build can hold. The hash sample keeps every day and every service at the same rate: the class shares of the sample match the release's per window (chi-square over 102 classes, p 0.35 to 0.99 on the test windows and train sides).
- Rows: the 102 services of the authors' list. We drop the three background classes (`google-background`, `facebook-background`, `default-background`: 8.3% of the release, sampled 1 in 15), the flows of other services that the data article keeps "for open-world scenarios" (Sect. 3.1); the evaluation paper trains and scores on the 102 services (Table I, 102 outputs in its appendix) and names unknown classes as a limitation (Sect. VI).
- We drop `QUIC_SNI`, the server name the label is mapped from by `servicemap.csv` (each of the 36,948 names in the sample maps to one class), and `QUIC_USERAGENT` (0.2% of the flows), read like it from the decrypted first packet, which the use case does not read (LEAK-10). `CATEGORY` is a function of the service and leaves.
- We drop the flow `ID` and the client's address (`SRC_IP`, anonymised by Crypto-PAn per the data article) (CLEAN-3), and `TIME_LAST`, the start plus `DURATION` (within 30 microseconds).
- Constant over the task rows (CLEAN-5): `PROTOCOL` (17, UDP), `DST_PORT` (443, the authors' filter), the first packet's direction (+1, client to server) and gap (0 ms), and the smallest size bin of both histograms (no packet under 16 bytes; 6 of the 7.0M sampled server-side counts are 1 to 3, none in the earlier frame of a random 1M per train side).
- The packet sequence ships as published, one numeric column per packet and value (`ppi_ipt_02` to `ppi_ipt_30` in milliseconds, `ppi_dir_02` to `ppi_dir_30` as +1 client to server and -1 server to client, `ppi_size_01` to `ppi_size_30` in bytes of UDP payload), as the paper's LightGBM reads it ("each packet position in PSTATS as a separate feature", Sect. IV-B); positions past the flow's packet count (`ppi_len`, 2 to 30; 59% of the flows have fewer than 30) are missing, where the paper's CNN pads with zeros. We do not scale, clip or zero out any position (the paper's preprocessing and its no-handshake variant are modelling choices). The directions `ppi_dir_02` to `ppi_dir_30` stay numbers (+1 / -1), a named exception to CLEAN-14's rule that a code is a category: the field's sequence models multiply the sizes by the sign, and the numbers are lossless. The library has no special-feature kind for a packet sequence yet, so it is not declared as one; revisit when one lands.
- The four packet histograms (8 logarithmic bins of sizes and gaps per direction over the whole flow) ship as 30 count columns named as in the paper (`psize_bin2` to `psize_bin8`, `psize_bin2_rev` ..., `ipt_bin1` to `ipt_bin8_rev`); a direction's size bins sum to its packet count.
- The three exclusive end-reason flags become `flow_end_reason` (idle timeout 99.5%, active timeout 0.45%, other 0.04%) (CLEAN-12). The QUIC version, a 32-bit code written in decimal, is its hex code (`0x1` 90.0%, version 1; `0xfaceb002`, `0xfaceb001`, `0xfaceb00e`, the versions of Meta's QUIC stacks (mvfst); `0xff00001d`, IETF draft 29; names from the QUIC working group's versions list), categorical; so are the destination address and its autonomous system number (CLEAN-14). The client port stays a number, as in tls_os_fingerprinting_masaryk_1m.
- Potential shortcut, kept on purpose: the server's address (`dst_ip`, 8,255 addresses among the sampled service flows, 3.4% IPv6) and its autonomous system (`dst_asn`, 487) stay as categories. The monitor sees both in the clear at the prediction point (USE-6), and the paper names a lookup of addresses as a classifier of its own (its "IP baseline", 68.68% accuracy, Table I) and an ensemble with it as future work (Sect. VII); its ML models leave the address out. The address is no label construction (the label comes from the server name; 16.7% of the addresses serve several services, and they carry 62.9% of the flows), but it is the strongest input: a LightGBM on 100k sampled training flows scores log loss 0.507 and 0.544 on the newest and oldest windows without either column, 0.497 and 0.534 with the network, and 0.195 and 0.192 with the address and the network (accuracy 86.1% to 94.4%, macro recall 60.0% to 81.5%; one fit per window, 100k test flows). 99.9% of a window's flows go to an address seen before it. Revisit if the benchmark should measure the side-channel task of the paper's models (drop both columns).
- The release's times are UTC: each daily file runs from 23:00 UTC of the day before (local midnight) and flows peak at 9 to 12 UTC. We ship `time_first` in Prague time (UTC+1 for every flow), so the windows are the operator's days.
- Note: the services were sampled at collection, each at its own rate (the top 5% 1 in 15, the bottom 60% not at all; data article Sect. 3.4), so the class mix is softened against the network's. The score uses the release's mix, unweighted (metric reason); the counts before sampling ship with the release.
- Anomaly: the first two days (31 October, 1 November) hold about half the flows of the later Mondays and Tuesdays, at every hour of the day (3.3M each, against 7.4M to 7.9M), which the source does not explain; they are training history only.
- Repairs (CLEAN-11): 57 sampled flows (61 cells of `ppi_ipt_03` to `ppi_ipt_30`) hold negative inter-packet gaps down to -4 ms, impossible (most likely packets reordered at capture), set to missing; `dst_asn` 65535 (a reserved number, most likely a failed lookup; 1 sampled flow) is set to missing.
- Note: 29,987 sampled flows (0.43%) last longer than the 300 s active timeout, up to 360 s, and 8 have a packet-sequence duration a few milliseconds above the flow's; kept as released.
- Note: rare services stay (TP-8): the stratified 500k test windows hold about 15 to 24 flows of their rarest service (livescore in the oldest window, uber in the two newest), and the ten rarest services hold 0.08% of a test window's flows and 1.5% of a LightGBM's log loss (oldest window, 100k training flows, with the address). No exact copies: over all shipped columns no two of the 2.5M rows of the earlier frame (a random 1M per train side) are equal. Forced past the default cell budget, the pure-value check finds six server addresses and one network held by a single service (Instagram's 157.240.30.63, Spotify's 35.186.224.25, Google's public resolvers 8.8.8.8 and 8.8.4.4 for `dns-doh`, Apple's network 36183 for `apple-privaterelay`, ...): dedicated servers, the address's signal.
- Note: the task is not trivial (TP-4) and not solved, though the task probe flags `solved` on its macro ROC AUC (0.998 for LightGBM, an average of 102 one-against-the-rest scores): on the declared log loss LightGBM scores 0.202, a random forest 0.677, a linear model 0.772, the class shares 3.542 (3 shipped windows, 100k rows per side, LightGBM with a minimum child weight of 1: the untuned default diverged to 24.7). The best single feature is the address (1.041), and the address as a lookup of each server's earlier services scores 0.83 to 0.86 (68.5% to 70.3% accuracy, the paper's IP baseline: 68.68%).
- Note: the leak probes find no shortcut beyond the address (stable LightGBM, 20k rows per side, 3 windows): all features macro ROC AUC 0.984, without the address 0.966, the first packets' sizes alone 0.82 to 0.86; the missing indicators (0.582) and the number format (0.649) only repeat the flow's packet count. No test flow has an exact copy in its train side. Probe 13 sees the YouTube share rise on the last weekend (26-27 November), the weekly cycle every earlier weekend shows (6.5% to 7.0% of the flows on weekend days, 4.5% to 5.1% on working days from 2 November), not censoring: the label is set when the connection starts.

## Splits

Expanding-window temporal splits: 3 test window(s) of 4 days, walking back from the newest data, newest first; train is all earlier data. The test windows by `time_first`, as listed: 2022-11-24 to 2022-11-27 (500,000 test, 6,166,145 train rows); 2022-11-20 to 2022-11-23 (500,000 test, 4,877,209 train rows); 2022-11-16 to 2022-11-19 (500,000 test, 4,193,014 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

We use each of the last three 4-day periods (16 to 19, 20 to 23 and 24 to 27 November 2022, Prague days of the flow's first packet) as a test window, newest first, and all earlier flows as train data; the horizon is 4 days. The evaluation paper trains one model on the first week and tests it on each of the next three (TMA 2023, Sect. IV-V), which trains on 21% of the service flows and scores one model on three periods. SPLIT-14 asks for at least three windows that each train on at least half of the data: weekly windows cannot give them (the week of 14 November trains on 49.2% of the 140M service flows, the week of 7 November on 21.4%), and four days is the widest length that can (the windows train on 59.7%, 69.4% and 87.8%; five days would leave the oldest at 47.3%). A refit every few days is a plausible cadence for a monitor that labels its training flows from the server names it can still read, and the paper's own drift (Google's certificate change in the second week) built up within days. No gap: the label is the server name of the connection's own first packet, known when the flow record is exported. Each window keeps at most 500k of its flows and each train side every earlier flow of the fixed 1-in-20 sample of the release; a benchmark fits on a random 1M of the newest year before the window, here all earlier flows (the row budget, curation notes).

Notes: 31 October and 1 November are a capture break (half the flows of later days at every hour, a different class mix: Instagram about 10% of the flows against about 4.5% later); they are training history only, and dropping them gains a LightGBM 0.007 to 0.012 log loss, near noise, so they stay. The oldest test window (16 to 19 November) holds the Czech public holiday of 17 November and the bridge day after it, so its class mix leans to a weekend's. Shifts of the release's per-service sampling rates over the month show as drift. Training on only the last 8 days before a window gains about 0.03 log loss: the training history is the participant's choice.

3 repeat(s) x 1 fold(s) with seed 4267; train 4,193,014 to 6,166,145 rows, test 500,000 rows. Prediction horizon: 4 days. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 6166145 | 500000 | 2022-10-30 23:55:00.820286 | 2022-11-23 23:59:59.156859 | 2022-11-24 00:00:00.320590 | 2022-11-27 23:58:52.043708 |
| 1 | 0 | 4877209 | 500000 | 2022-10-30 23:55:00.820286 | 2022-11-19 23:59:59.537641 | 2022-11-20 00:00:00.093512 | 2022-11-23 23:59:59.156859 |
| 2 | 0 | 4193014 | 500000 | 2022-10-30 23:55:00.820286 | 2022-11-15 23:59:59.961406 | 2022-11-16 00:00:01.214398 | 2022-11-19 23:59:59.537641 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows cesnet_quic22_service_classification_1m`.

| window | period | weekdays | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Nov 2022 | Thu, Fri, Sat, Sun | 500000 | 0.925 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.3%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 0.069 | psize_bin5_rev (0.07), ppi_size_06 (0.06), psize_bin4_rev (0.05) | 0.0006 |
| 1 | Nov 2022 | Mon, Tue, Wed, Sun | 500000 | 0.732 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 0.102 | ppi_size_06 (0.10), psize_bin5_rev (0.10), psize_bin4_rev (0.07) | 0.0014 |
| 2 | Nov 2022 | Wed, Thu, Fri, Sat | 500000 | 0.629 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.3%, alza-www 0.3%, … | 0.147 | psize_bin5_rev (0.15), psize_bin4_rev (0.12), ppi_size_06 (0.09) | 0.001 |

## Decisions

### 1. Test windows of four days

SPLIT-14 asks for three windows that each train on at least half of the data; weekly windows over four weeks leave the second and third newest week below it, four days is the widest length that keeps three windows above it (counts of all 140M service flows of the release, by the Prague day of the flow's first packet).

| design | test window | service flows in the window | train share of all service flows |
|---|---|---|---|
| weekly (the paper's test weeks) | 21 Nov to 27 Nov 2022 | 40463680 | 0.712 |
| weekly (the paper's test weeks) | 14 Nov to 20 Nov 2022 | 30921955 | 0.492 |
| weekly (the paper's test weeks) | 07 Nov to 13 Nov 2022 | 39055358 | 0.214 |
| 4 days (shipped) | 24 Nov to 27 Nov 2022 | 17177657 | 0.878 |
| 4 days (shipped) | 20 Nov to 23 Nov 2022 | 25770937 | 0.694 |
| 4 days (shipped) | 16 Nov to 19 Nov 2022 | 13688513 | 0.597 |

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

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `task_stratify_high_cardinality`: `stratify_on='service'` has 102 distinct values. (hint: High-cardinality stratification produces near-deterministic splits; usually you want the target column.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 886,597,285 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 886,597,285 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (133 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| dst_ip | category | 0 | 0 | 8114 | 157.240.30.18, 157.240.30.27, 142.251.36.138, 142.251.37.106, 157.240.30.63, 14… |
| dst_asn | category | 1 | 0 | 475 | 15169, 32934, 13335, 8075, 3766, 36183, 12634, 5610, 16019, 54113 |
| quic_version | category | 0 | 0 | 5 | 0x1, 0xfaceb002, 0xff00001d, 0xfaceb001, 0xfaceb00e |
| service | category | 0 | 0 | 102 | google-www, google-ads, google-services, google-play, google-gstatic, youtube, … |
| flow_end_reason | category | 0 | 0 | 3 | idle timeout, active timeout, other |
| time_first | datetime64\[ns\] | 0 | 0 | 6.66612e+06 | 2022-11-02 08:51:35.450319, 2022-11-09 11:30:01.137628, 2022-11-22 21:28:21.852… |
| ppi_ipt_30 | float32 | 3.95517e+06 | 59.33 | 21708 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_30 | float32 | 3.95517e+06 | 59.33 | 2 | -1.0, 1.0 |
| ppi_size_30 | float32 | 3.95517e+06 | 59.33 | 1375 | 1250.0, 25.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 1200.0, 31.0, 45.0 |
| ppi_ipt_29 | float32 | 3.85363e+06 | 57.81 | 23595 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_29 | float32 | 3.85362e+06 | 57.81 | 2 | -1.0, 1.0 |
| ppi_size_29 | float32 | 3.85362e+06 | 57.81 | 1375 | 1250.0, 33.0, 25.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 45.0 |
| ppi_ipt_28 | float32 | 3.73398e+06 | 56.01 | 23793 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_28 | float32 | 3.73398e+06 | 56.01 | 2 | -1.0, 1.0 |
| ppi_size_28 | float32 | 3.73398e+06 | 56.01 | 1374 | 1250.0, 25.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 45.0 |
| ppi_ipt_27 | float32 | 3.60233e+06 | 54.04 | 26235 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_27 | float32 | 3.60233e+06 | 54.04 | 2 | -1.0, 1.0 |
| ppi_size_27 | float32 | 3.60233e+06 | 54.04 | 1371 | 25.0, 1250.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_26 | float32 | 3.42357e+06 | 51.36 | 25399 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_26 | float32 | 3.42357e+06 | 51.36 | 2 | -1.0, 1.0 |
| ppi_size_26 | float32 | 3.42357e+06 | 51.36 | 1365 | 25.0, 1250.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_25 | float32 | 3.25786e+06 | 48.87 | 26151 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 26.0 |
| ppi_dir_25 | float32 | 3.25786e+06 | 48.87 | 2 | -1.0, 1.0 |
| ppi_size_25 | float32 | 3.25786e+06 | 48.87 | 1364 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_24 | float32 | 3.07232e+06 | 46.09 | 25116 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_24 | float32 | 3.07232e+06 | 46.09 | 2 | -1.0, 1.0 |
| ppi_size_24 | float32 | 3.07232e+06 | 46.09 | 1354 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_23 | float32 | 2.91406e+06 | 43.71 | 26554 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_23 | float32 | 2.91406e+06 | 43.71 | 2 | -1.0, 1.0 |
| ppi_size_23 | float32 | 2.91406e+06 | 43.71 | 1348 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 1200.0, 34.0, 31.0 |
| ppi_ipt_22 | float32 | 2.72905e+06 | 40.94 | 25773 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 7.0, 31.0, 8.0 |
| ppi_dir_22 | float32 | 2.72904e+06 | 40.94 | 2 | -1.0, 1.0 |
| ppi_size_22 | float32 | 2.72904e+06 | 40.94 | 1348 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_21 | float32 | 2.55653e+06 | 38.35 | 27689 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_21 | float32 | 2.55653e+06 | 38.35 | 2 | -1.0, 1.0 |
| ppi_size_21 | float32 | 2.55653e+06 | 38.35 | 1344 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_20 | float32 | 2.32172e+06 | 34.83 | 27955 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_20 | float32 | 2.32172e+06 | 34.83 | 2 | -1.0, 1.0 |
| ppi_size_20 | float32 | 2.32172e+06 | 34.83 | 1345 | 33.0, 25.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_19 | float32 | 2.05797e+06 | 30.87 | 30103 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 31.0, 8.0 |
| ppi_dir_19 | float32 | 2.05797e+06 | 30.87 | 2 | -1.0, 1.0 |
| ppi_size_19 | float32 | 2.05797e+06 | 30.87 | 1342 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 45.0 |
| ppi_ipt_18 | float32 | 1.69769e+06 | 25.47 | 29533 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 20.0, 8.0 |
| ppi_dir_18 | float32 | 1.69768e+06 | 25.47 | 2 | -1.0, 1.0 |
| ppi_size_18 | float32 | 1.69768e+06 | 25.47 | 1341 | 33.0, 25.0, 35.0, 1250.0, 1232.0, 34.0, 48.0, 27.0, 45.0, 1200.0 |
| ppi_ipt_17 | float32 | 1.24458e+06 | 18.67 | 23266 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 20.0, 7.0, 26.0 |
| ppi_dir_17 | float32 | 1.24458e+06 | 18.67 | 2 | -1.0, 1.0 |
| ppi_size_17 | float32 | 1.24458e+06 | 18.67 | 1341 | 33.0, 25.0, 35.0, 1232.0, 1250.0, 34.0, 48.0, 45.0, 27.0, 1246.0 |
| ppi_ipt_16 | float32 | 1.08452e+06 | 16.27 | 21400 | 0.0, 1.0, 6.0, 5.0, 2.0, 3.0, 4.0, 8.0, 7.0, 9.0 |
| ppi_dir_16 | float32 | 1.08452e+06 | 16.27 | 2 | -1.0, 1.0 |
| ppi_size_16 | float32 | 1.08452e+06 | 16.27 | 1341 | 25.0, 33.0, 35.0, 1232.0, 1250.0, 34.0, 48.0, 45.0, 27.0, 272.0 |
| ppi_ipt_15 | float32 | 923684 | 13.86 | 19745 | 0.0, 1.0, 2.0, 6.0, 3.0, 5.0, 4.0, 8.0, 7.0, 9.0 |
| ppi_dir_15 | float32 | 923682 | 13.86 | 2 | -1.0, 1.0 |
| ppi_size_15 | float32 | 923682 | 13.86 | 1341 | 25.0, 35.0, 33.0, 1232.0, 1250.0, 34.0, 48.0, 27.0, 45.0, 1246.0 |
| ppi_ipt_14 | float32 | 757626 | 11.37 | 17973 | 0.0, 1.0, 2.0, 6.0, 5.0, 3.0, 4.0, 7.0, 8.0, 9.0 |
| ppi_dir_14 | float32 | 757625 | 11.37 | 2 | -1.0, 1.0 |
| ppi_size_14 | float32 | 757625 | 11.37 | 1341 | 25.0, 33.0, 1250.0, 1232.0, 34.0, 35.0, 292.0, 48.0, 121.0, 28.0 |
| ppi_ipt_13 | float32 | 626668 | 9.4 | 14812 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 8.0, 26.0 |
| ppi_dir_13 | float32 | 626667 | 9.4 | 2 | -1.0, 1.0 |
| ppi_size_13 | float32 | 626667 | 9.4 | 1341 | 33.0, 25.0, 1250.0, 1232.0, 48.0, 120.0, 34.0, 29.0, 27.0, 35.0 |

(73 more rows not shown)

</details>

### Target distribution

<details>
<summary>Show the table (102 rows)</summary>

| service | count | pct |
|---|---|---|
| google-www | 500301 | 7.51 |
| google-ads | 472565 | 7.09 |
| google-services | 443661 | 6.66 |
| google-play | 398158 | 5.97 |
| google-gstatic | 361163 | 5.42 |
| youtube | 335942 | 5.04 |
| instagram | 329591 | 4.94 |
| google-fonts | 292733 | 4.39 |
| spotify | 273813 | 4.11 |
| facebook-media | 238191 | 3.57 |
| snapchat | 231314 | 3.47 |
| facebook-graph | 226834 | 3.4 |
| google-safebrowsing | 219400 | 3.29 |
| facebook-web | 204078 | 3.06 |
| dns-doh | 199045 | 2.99 |
| google-usercontent | 187736 | 2.82 |
| discord | 177824 | 2.67 |
| google-authentication | 140978 | 2.11 |
| microsoft-outlook | 87459 | 1.31 |
| google-autofill | 83949 | 1.26 |
| facebook-connect | 79539 | 1.19 |
| apple-privaterelay | 76201 | 1.14 |
| connectad | 74169 | 1.11 |
| google-translate | 69147 | 1.04 |
| openx | 60100 | 0.9 |
| cloudflare-cdnjs | 60014 | 0.9 |
| google-calendar | 59866 | 0.9 |
| jsdelivr | 57006 | 0.86 |
| google-docs | 46468 | 0.7 |
| facebook-messenger | 36201 | 0.54 |
| google-imasdk | 32494 | 0.49 |
| fontawesome | 30111 | 0.45 |
| google-drive | 25151 | 0.38 |
| microsoft-substrate | 22521 | 0.34 |
| google-pay | 22181 | 0.33 |
| joinhoney | 20822 | 0.31 |
| facebook-gamesgraph | 20738 | 0.31 |
| sme-sk | 20307 | 0.3 |
| google-photos | 20002 | 0.3 |
| playradio | 19392 | 0.29 |
| google-recaptcha | 18363 | 0.28 |
| whatsapp | 18291 | 0.27 |
| tiktok | 18107 | 0.27 |
| alza-www | 17735 | 0.27 |
| onesignal | 17296 | 0.26 |
| garmin | 15917 | 0.24 |
| usercentrics | 15869 | 0.24 |
| firebase-crashlytics | 15829 | 0.24 |
| chess-com | 15169 | 0.23 |
| alza-webapi | 15150 | 0.23 |
| chrome-remotedesktop | 14716 | 0.22 |
| csgo-market | 12998 | 0.19 |
| facebook-rupload | 12788 | 0.19 |
| xhamster | 12437 | 0.19 |
| hubspot | 12365 | 0.19 |
| unitygames | 11619 | 0.17 |
| easybrain | 11266 | 0.17 |
| tawkto | 11231 | 0.17 |
| dm-de | 10377 | 0.16 |
| google-colab | 10089 | 0.15 |

(42 more rows not shown)

</details>

### Numeric features

<details>
<summary>Show the table (127 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| src_port | 666614 | 51464.4 | 13099.3 | 1024 | 65535 |
| duration | 666614 | 8.93076 | 28.1818 | 0.000206 | 360.166 |
| bytes | 666614 | 22981 | 1.82727e+06 | 1228 | 7.17567e+08 |
| bytes_rev | 666614 | 160855 | 6.92329e+06 | 59 | 5.13642e+09 |
| packets | 666614 | 49.3613 | 1627.34 | 1 | 568285 |
| packets_rev | 666614 | 144.533 | 5469.02 | 1 | 4.05488e+06 |
| ppi_len | 666614 | 23.1312 | 7.25506 | 2 | 30 |
| ppi_duration | 666614 | 3.1799 | 11.8925 | 0 | 308.749 |
| ppi_roundtrips | 666614 | 4.55431 | 1.86815 | 0 | 15 |
| ppi_ipt_02 | 666614 | 5.26184 | 12.0129 | 0 | 4727 |
| ppi_ipt_03 | 660202 | 8.2196 | 37.2498 | 0 | 3240 |
| ppi_ipt_04 | 659795 | 5.59495 | 31.6852 | 0 | 6096 |
| ppi_ipt_05 | 657916 | 12.5145 | 169.347 | 0 | 61923 |
| ppi_ipt_06 | 657469 | 8.39745 | 222.595 | 0 | 44655 |
| ppi_ipt_07 | 656835 | 9.76079 | 224.911 | 0 | 48001 |
| ppi_ipt_08 | 651330 | 29.4145 | 565.545 | 0 | 50993 |
| ppi_ipt_09 | 649796 | 19.0448 | 467.493 | 0 | 58411 |
| ppi_ipt_10 | 641836 | 37.2356 | 712.618 | 0 | 60012 |
| ppi_ipt_11 | 625024 | 66.8848 | 1003.95 | 0 | 63045 |
| ppi_ipt_12 | 612197 | 55.1986 | 898.908 | 0 | 62130 |
| ppi_ipt_13 | 603900 | 73.1447 | 1054.68 | 0 | 62062 |
| ppi_ipt_14 | 590706 | 117.459 | 1603.85 | 0 | 64972 |
| ppi_ipt_15 | 574220 | 117.565 | 1585.42 | 0 | 63373 |
| ppi_ipt_16 | 558267 | 159.603 | 1887.09 | 0 | 64293 |
| ppi_ipt_17 | 542166 | 170.671 | 1883.4 | 0 | 64117 |
| ppi_ipt_18 | 496684 | 345.065 | 2516.25 | 0 | 64586 |
| ppi_ipt_19 | 460910 | 389.656 | 2680.27 | 0 | 64581 |
| ppi_ipt_20 | 434412 | 331.825 | 2546 | 0 | 64830 |
| ppi_ipt_21 | 411112 | 321.939 | 2508.2 | 0 | 64261 |
| ppi_ipt_22 | 393732 | 306.107 | 2501.63 | 0 | 64727 |
| ppi_ipt_23 | 374971 | 320.894 | 2555.66 | 0 | 64341 |
| ppi_ipt_24 | 359115 | 292.779 | 2437.54 | 0 | 64352 |
| ppi_ipt_25 | 340415 | 338.514 | 2686.2 | 0 | 64992 |
| ppi_ipt_26 | 323638 | 354.837 | 2847.44 | 0 | 64995 |
| ppi_ipt_27 | 305884 | 368.212 | 2818.89 | 0 | 64991 |
| ppi_ipt_28 | 292603 | 340.973 | 2815.68 | 0 | 64997 |
| ppi_ipt_29 | 280689 | 334.844 | 2800.46 | 0 | 64984 |
| ppi_ipt_30 | 270497 | 307.973 | 2653.09 | 0 | 64993 |
| ppi_dir_02 | 666614 | -0.0319915 | 0.999489 | -1 | 1 |
| ppi_dir_03 | 660202 | -0.0480186 | 0.998847 | -1 | 1 |
| ppi_dir_04 | 659795 | -0.652571 | 0.757728 | -1 | 1 |
| ppi_dir_05 | 657916 | -0.398942 | 0.916977 | -1 | 1 |
| ppi_dir_06 | 657470 | -0.258464 | 0.966022 | -1 | 1 |
| ppi_dir_07 | 656835 | -0.238704 | 0.971093 | -1 | 1 |
| ppi_dir_08 | 651330 | -0.00759369 | 0.999972 | -1 | 1 |
| ppi_dir_09 | 649796 | 0.189336 | 0.981913 | -1 | 1 |
| ppi_dir_10 | 641836 | 0.0876579 | 0.996151 | -1 | 1 |
| ppi_dir_11 | 625024 | 0.0601097 | 0.998193 | -1 | 1 |
| ppi_dir_12 | 612197 | 0.0345265 | 0.999405 | -1 | 1 |
| ppi_dir_13 | 603900 | -0.0650969 | 0.99788 | -1 | 1 |
| ppi_dir_14 | 590706 | -0.126235 | 0.992001 | -1 | 1 |
| ppi_dir_15 | 574220 | -0.0324545 | 0.999474 | -1 | 1 |
| ppi_dir_16 | 558267 | -0.0780218 | 0.996953 | -1 | 1 |
| ppi_dir_17 | 542166 | -0.0607637 | 0.998153 | -1 | 1 |
| ppi_dir_18 | 496684 | -0.0088064 | 0.999962 | -1 | 1 |
| ppi_dir_19 | 460910 | -0.073229 | 0.997316 | -1 | 1 |
| ppi_dir_20 | 434412 | -0.127579 | 0.99183 | -1 | 1 |
| ppi_dir_21 | 411112 | -0.161041 | 0.986949 | -1 | 1 |
| ppi_dir_22 | 393733 | -0.145685 | 0.989332 | -1 | 1 |
| ppi_dir_23 | 374971 | -0.120807 | 0.992677 | -1 | 1 |

(67 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (28 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| dst_asn | 1 | 15169 | 457917 | 68.69 |
| dst_asn | 2 | 32934 | 114880 | 17.23 |
| dst_asn | 3 | 13335 | 62717 | 9.41 |
| dst_asn | 4 | 8075 | 10998 | 1.65 |
| dst_asn | 5 | 3766 | 9160 | 1.37 |
| dst_ip | 1 | 157.240.30.18 | 31823 | 4.77 |
| dst_ip | 2 | 157.240.30.27 | 23633 | 3.55 |
| dst_ip | 3 | 142.251.36.138 | 23601 | 3.54 |
| dst_ip | 4 | 142.251.37.106 | 22398 | 3.36 |
| dst_ip | 5 | 157.240.30.63 | 21941 | 3.29 |
| flow_end_reason | 1 | idle timeout | 663258 | 99.5 |
| flow_end_reason | 2 | active timeout | 3048 | 0.46 |
| flow_end_reason | 3 | other | 308 | 0.05 |
| quic_version | 1 | 0x1 | 599719 | 89.96 |
| quic_version | 2 | 0xfaceb002 | 44191 | 6.63 |
| quic_version | 3 | 0xff00001d | 22581 | 3.39 |
| quic_version | 4 | 0xfaceb001 | 123 | 0.02 |
| quic_version | 5 | 0xfaceb00e | 0 | 0 |
| service | 1 | google-www | 49883 | 7.48 |
| service | 2 | google-ads | 47276 | 7.09 |
| service | 3 | google-services | 44629 | 6.69 |
| service | 4 | google-play | 39829 | 5.97 |
| service | 5 | google-gstatic | 35895 | 5.38 |
| time_first | 1 | 2022-11-02 08:51:35.450319 | 1 | 0 |
| time_first | 2 | 2022-11-09 11:30:01.137628 | 1 | 0 |
| time_first | 3 | 2022-11-22 21:28:21.852809 | 1 | 0 |
| time_first | 4 | 2022-11-07 18:07:44.585044 | 1 | 0 |
| time_first | 5 | 2022-11-08 10:14:39.730107 | 1 | 0 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
