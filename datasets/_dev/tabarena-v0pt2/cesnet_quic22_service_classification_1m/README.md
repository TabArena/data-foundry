---
report_format: data-foundry-report-v2
unique_name: cesnet_quic22_service_classification_1m
container_format: 2
checksum: v2:1c4cdc9d56da4eac325d16f56235ce589443ca64c8a46f480f19b404760afc18
build: null
build_stale: false
data:
  n_rows: 135926482
  n_features: 134
  dtypes:
    category: 5
    datetime64[ns]: 1
    float32: 88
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
    began (SPLIT-10). The one-day gap covers that and stands for the snapshot of a
    nightly refit: the flows up to midnight are labelled and trained on during the
    next day, and the model labels the day after. Why these three: the curator asked
    for three one-day windows with a one-day gap, on diverse days above the floor
    (2026-12-02), the count SPLIT-15 aims at for the task''s size. A one-day gap leaves
    16 to 27 November as candidates (a window on 15 November would train on 49.2%
    of the 140.47M service flows, below SPLIT-14''s half); the three days are five
    days apart and cover the three kinds of day whose class mix differs (YouTube holds
    6.7% of the flows on 27 November, 6.4% on the 17 November holiday, 4.8% on 22
    November), and they train on 59.7% (17 November), 71.2% (22 November) and 96.4%
    (27 November) of the service flows, so each train side is a different, longer
    history. Each window keeps 500k of its flows and each train side every flow before
    its gap; a benchmark fits on a random 1M of the newest year before the window,
    here all earlier flows (the row budget, curation notes).


    Notes: 31 October and 1 November are a capture break (half the flows of later
    days at every hour, a different class mix: Instagram about 10% of the flows against
    about 4.5% later); they are training history only, and dropping them gained a
    LightGBM 0.007 to 0.012 log loss on the earlier 4-day windows, near noise, so
    they stay. The YouTube share follows the weekly cycle (6.5% to 7.0% on weekend
    days, 4.5% to 5.1% on working days), so the three windows'' class mixes differ
    by kind of day. Shifts of the release''s per-service sampling rates over the month
    show as drift. Training on only the last 8 days before a window gained about 0.03
    log loss on the earlier windows: the training history is the participant''s choice.'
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
  warnings:
  - task_stratify_high_cardinality
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  accepted: {}
decisions:
- Test windows of one day after a one-day gap
- Background flows left out
---

# cesnet_quic22_service_classification_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `service`, scored with `log_loss` on temporal splits by `time_first`. 135,926,482 rows and 134 features. Source: Other (2022).

Not built yet. The current definition gives checksum `v2:1c4cdc9d56da4eac325d16f56235ce589443ca64c8a46f480f19b404760afc18`.

## In brief

**Question.** Which of 102 web services (Google Search, YouTube, Instagram, a Czech news site, ...) is behind this encrypted QUIC connection, judged from its traffic without reading its handshake?

**Use case.** An internet provider's flow monitoring labels each exported flow record of a QUIC connection on its backbone with the web service behind it, for traffic reporting, accounting and auditing flows whose server name it cannot read (Encrypted Client Hello hides it, or it is faked), without decrypting the connection's first packet; for example with a model refit every night on the flows whose server name it could still read.

**One row.** One QUIC connection to a server on port 443 (a flow record, exported when idle for 65 s or after 5 minutes) on the backbone of CESNET2, the Czech research and education network of about half a million users, 31 October to 27 November 2022; all 140.5M flows of the release's 102 services.

**Predicted.** The web service, from the connection's server name mapped by the authors' list of each service's domains (102 services; flows of other services are left out).

**Known at prediction time.** The sizes, directions and gaps of the first 30 packets; the bytes and packets each way, the duration and why the record ended; histograms of all packet sizes and gaps; the QUIC version; the client port; the server's address and network (autonomous system); the start time.

**What the test data stands for.** Each test window is one day, three of them (Thursday 17 November 2022, a public holiday; Tuesday 22 November, a working day; Sunday 27 November), 500,000 flows each; training is every flow up to the day before the window's previous day (a one-day gap), of which a benchmark fits on a random million.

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

- Prediction point: the flow record is exported (the connection idle for 65 s, or 5 minutes of activity), and the monitor labels the record (for reporting, accounting and audit, not inline enforcement) with a service from what it reads without decrypting the handshake: the packet sizes, directions and gaps, the flow's counters and histograms, the QUIC version in the clear header, the ports and the server's address. The labels it trains on come from the server names it can still read; a test flow's own server name is not an input. Potential leak, kept on purpose: the flow's counters (`duration`, bytes and packets each way), `flow_end_reason` and the packet histograms exist only once the flow ends, which the export point allows; at a point right after the first 30 packets, without these whole-flow columns and `time_first`, a LightGBM scores mean log loss 0.260 against 0.220 with the shipped features (3 windows, review panel's task gamer).
- Download: the whole release (all four weeks are training history for the windows). `_prepare_raw_files` reads the 28 daily files once and writes every flow, typed, into one parquet file (153,226,273 flows, 15.9 GB; no `ID` repeats), plus the count of all flows per hour and service for the window table.
- The row budget: every flow ships before the split, 140,473,648 of the 102 services after `_clean`. The train sides (83.8M to 135.4M flows) are above the 1M budget, so the dataset ships as this `_1m` version. Each one-day test window keeps 500k of its 2.47M to 7.89M flows, drawn at random within the window and stratified on the service (v2 split protocol), and each train side holds every flow before its gap. The container records the 1M train budget, and a benchmark sub-samples each train side to 1M flows before a fit (`subsample_train`: a random 1M of the newest year before the window, here all earlier flows).
- Rows: the 102 services of the authors' list. We drop the three background classes (`google-background`, `facebook-background`, `default-background`: 8.3% of the release, sampled 1 in 15), the flows of other services that the data article keeps "for open-world scenarios" (Sect. 3.1); the evaluation paper trains and scores on the 102 services (Table I, 102 outputs in its appendix) and names unknown classes as a limitation (Sect. VI).
- We drop `QUIC_SNI`, the server name the label is mapped from by `servicemap.csv` (each of the 197,513 names among the service flows maps to one class), and `QUIC_USERAGENT` (0.23% of the flows), read like it from the decrypted first packet, which the use case does not read (LEAK-10). `CATEGORY` is a function of the service and leaves.
- We drop the flow `ID` and the client's address (`SRC_IP`, anonymised by Crypto-PAn per the data article) (CLEAN-3), and `TIME_LAST`, the start plus `DURATION` (within 30 microseconds).
- Constant over the task rows (CLEAN-5): `PROTOCOL` (17, UDP), `DST_PORT` (443, the authors' filter), and the first packet's direction (+1, client to server) and gap (0 ms). No column is all missing and no column copies another. The smallest size bin of both histograms (packets under 16 bytes) is not constant and ships: `psize_bin1` is non-zero in 16 flows (1, once 5; 11 services), `psize_bin1_rev` in 79 (1 to 3; all `apple-privaterelay`).
- The packet sequence ships as published, one numeric column per packet and value (`ppi_ipt_02` to `ppi_ipt_30` in milliseconds, `ppi_dir_02` to `ppi_dir_30` as +1 client to server and -1 server to client, `ppi_size_01` to `ppi_size_30` in bytes of UDP payload), as the paper's LightGBM reads it ("each packet position in PSTATS as a separate feature", Sect. IV-B); positions past the flow's packet count (`ppi_len`, 2 to 30; 59.3% of the flows have fewer than 30) are missing, where the paper's CNN pads with zeros. We do not scale, clip or zero out any position (the paper's preprocessing and its no-handshake variant are modelling choices). The directions `ppi_dir_02` to `ppi_dir_30` stay numbers (+1 / -1), a named exception to CLEAN-14's rule that a code is a category: the field's sequence models multiply the sizes by the sign, and the numbers are lossless. The library has no special-feature kind for a packet sequence yet, so it is not declared as one; revisit when one lands.
- The four packet histograms (8 logarithmic bins of sizes and gaps per direction over the whole flow) ship as 32 count columns named as in the paper (`psize_bin1` to `psize_bin8`, `psize_bin1_rev` ..., `ipt_bin1` to `ipt_bin8_rev`); a direction's size bins sum to its packet count.
- The three exclusive end-reason flags become `flow_end_reason` (idle timeout 99.5%, active timeout 0.46%, other 0.04%) (CLEAN-12). The QUIC version, a 32-bit code written in decimal, is its hex code (`0x1` 90.0%, version 1; `0xfaceb002` 6.6%, `0xfaceb001`, `0xfaceb00e`, the versions of Meta's QUIC stacks (mvfst); `0xff00001d` 3.4%, IETF draft 29; names from the QUIC working group's versions list), categorical; so are the destination address and its autonomous system number (CLEAN-14). The client port stays a number, as in tls_os_fingerprinting_masaryk_1m.
- Potential shortcut, kept on purpose: the server's address (`dst_ip`, 19,046 addresses among the service flows; 14.2% of them IPv6, with 3.4% of the flows) and its autonomous system (`dst_asn`, 1,250) stay as categories. The monitor sees both in the clear at the prediction point (USE-6), and the paper names a lookup of addresses as a classifier of its own (its "IP baseline", 68.68% accuracy, Table I) and an ensemble with it as future work (Sect. VII); its ML models leave the address out. The address is no label construction (the label comes from the server name; 18.7% of the addresses serve several services, and they carry 64.4% of the flows), but it is the strongest input: a LightGBM on 100k training flows of the earlier 1-in-20 sample scores log loss 0.507 and 0.544 on the newest and oldest of its 4-day windows without either column, 0.497 and 0.534 with the network, and 0.195 and 0.192 with the address and the network (accuracy 86.1% to 94.4%, macro recall 60.0% to 81.5%; one fit per window, 100k test flows). 99.9% or more of a window's flows go to an address seen before its gap (0.004% to 0.10% unseen per one-day window, over the candidate days 16 to 27 November). Kept by the curator's decision (2026-12-02): the source left the address out to study the encrypted-traffic features apart, while the operator's use case holds it, so the task is to improve over the lookup.
- The release's times are UTC: each daily file runs from 23:00 UTC of the day before (local midnight) and flows peak at 9 to 12 UTC. We ship `time_first` in Prague time (UTC+1 for every flow), so the windows are the operator's days.
- Note: the services were sampled at collection, each at its own rate (the top 5% 1 in 15, the bottom 60% not at all; data article Sect. 3.4), so the class mix is softened against the network's. The score uses the release's mix, unweighted (metric reason); the counts before sampling ship with the release.
- Anomaly: the first two days (31 October, 1 November) hold about half the flows of the later Mondays and Tuesdays, at every hour of the day (3.3M each, against 7.4M to 7.9M), which the source does not explain; they are training history only.
- Repairs (CLEAN-11): 1,304 flows (one cell each, in `ppi_ipt_02` to `ppi_ipt_30`) hold a negative inter-packet gap down to -153 ms, impossible (most likely packets reordered at capture), set to missing; `dst_asn` 65535 (a reserved number, most likely a failed lookup; 30 flows) is set to missing.
- Note: 600,867 flows (0.43%) last longer than the 300 s active timeout, up to 364 s, and 133 have a packet-sequence duration more than a millisecond above the flow's (the packet-sequence duration is rounded to the millisecond); kept as released.
- Note: rare services stay (TP-8): every one-day test window holds all 102 services; its stratified 500k keep about 6 to 18 flows of its rarest service (bitdefender-nimbus, 29 of 2.47M flows on 17 November and 51 of 2.78M on 27 November; uber, 287 of 7.89M on 22 November). In the earlier frame (4-day windows of the 1-in-20 sample) the ten rarest services held 0.08% of a test window's flows and 1.5% of a LightGBM's log loss (oldest window, 100k training flows, with the address). No exact copies: over the shipped columns no two of the 140,473,648 service flows are equal. Forced past the default cell budget, the pure-value check on the earlier frame found six server addresses and one network held by a single service (Instagram's 157.240.30.63, Spotify's 35.186.224.25, Google's public resolvers 8.8.8.8 and 8.8.4.4 for `dns-doh`, Apple's network 36183 for `apple-privaterelay`, ...): dedicated servers, the address's signal; 15,484 of the 19,046 addresses serve a single service.
- Note: the task is not trivial (TP-4) and not solved. On the full release's three windows (the benchmark's 1M draw of each train side, the stored 500k test flows) the task probe scores log loss 0.588 for a random forest (macro ROC AUC 0.984), 0.657 for a linear model (0.987) and 3.536 for the class shares; the untuned LightGBM diverges (23.5), as on every frame so far. The probe flags `few_minority`: its random 200k of a window's test flows keep 1 livescore and 2 bitdefender-nimbus flows (about 8 and 6 in the stored 500k of 17 November; TP-8 keeps them). On the earlier frame's 3 windows (100k rows per side) a LightGBM with a minimum child weight of 1 scored 0.202, a random forest 0.677, a linear model 0.772, the class shares 3.542. The best single feature is the address (1.041), and the address as a lookup of each server's earlier services scores 0.83 to 0.86 (68.5% to 70.3% accuracy, the paper's IP baseline: 68.68%).
- Note: the leak probes find no shortcut beyond the address. On the full release's three windows, each feature alone (macro ROC AUC): the address 0.982, the network 0.834, `psize_bin3_rev` 0.729, the first packet's size 0.722; the missing indicators (at most 0.586) and the number format (0.502) only repeat the flow's packet count; no test flow has an exact copy in its train side (1.5M test flows against the whole train sides); the all-features fit diverges like the untuned LightGBM (0.508). With a stable LightGBM on the earlier frame (20k rows per side): all features 0.984, without the address 0.966. The YouTube share rises on every weekend and on the 17 November holiday (6.5% to 7.0% of the flows on weekend days, 6.4% on the holiday, 4.5% to 5.1% on working days from 2 November), the weekly cycle, not censoring: the label is set when the connection starts; the period probe flags 27 November for it (6.7%) and for its 500k rows (the test-side cap).

## Splits

Expanding-window temporal splits: 3 test window(s) of 1 day, starting at 2022-11-27, 2022-11-22, 2022-11-17, newest first; train is all earlier data up to a gap of 1 days. The test windows by `time_first`, as listed: 2022-11-27 00:00:00.182286 to 2022-11-27 23:58:52.735417 (500,000 test, 135,426,482 train rows); 2022-11-22 00:00:00.116170 to 2022-11-22 23:59:59.892356 (500,000 test, 100,009,968 train rows); 2022-11-17 00:00:00.449793 to 2022-11-17 23:59:59.634055 (500,000 test, 83,836,541 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

We test three days of November 2022 (Prague days of the flow's first packet), each as its own window, newest first: Sunday 27 November (the newest day, a weekend day), Tuesday 22 November (a plain working day) and Thursday 17 November (the Czech public holiday, Struggle for Freedom and Democracy Day); each trains on every flow up to the day before the window's previous day (a one-day gap). The horizon is one day, a daily refit: the source names no refit cadence (the evaluation paper trains one model on the first week and tests it on each of the next three, TMA 2023, Sect. IV-V; CESNET's DataZoo sets train and test periods without a gap), and its drift builds within days (Google's certificate change in the second week, "substantial data drift can develop within a single week", Sect. VI). The gap: the label is the server name of the connection's own first packet, but the monitor holds a flow's record and label only at export, up to about 6 minutes after its first packet (65 s idle, 5 minutes active); without a gap, 1,783 to 3,915 training flows of the earlier 4-day windows were exported after their window began (SPLIT-10). The one-day gap covers that and stands for the snapshot of a nightly refit: the flows up to midnight are labelled and trained on during the next day, and the model labels the day after. Why these three: the curator asked for three one-day windows with a one-day gap, on diverse days above the floor (2026-12-02), the count SPLIT-15 aims at for the task's size. A one-day gap leaves 16 to 27 November as candidates (a window on 15 November would train on 49.2% of the 140.47M service flows, below SPLIT-14's half); the three days are five days apart and cover the three kinds of day whose class mix differs (YouTube holds 6.7% of the flows on 27 November, 6.4% on the 17 November holiday, 4.8% on 22 November), and they train on 59.7% (17 November), 71.2% (22 November) and 96.4% (27 November) of the service flows, so each train side is a different, longer history. Each window keeps 500k of its flows and each train side every flow before its gap; a benchmark fits on a random 1M of the newest year before the window, here all earlier flows (the row budget, curation notes).

Notes: 31 October and 1 November are a capture break (half the flows of later days at every hour, a different class mix: Instagram about 10% of the flows against about 4.5% later); they are training history only, and dropping them gained a LightGBM 0.007 to 0.012 log loss on the earlier 4-day windows, near noise, so they stay. The YouTube share follows the weekly cycle (6.5% to 7.0% on weekend days, 4.5% to 5.1% on working days), so the three windows' class mixes differ by kind of day. Shifts of the release's per-service sampling rates over the month show as drift. Training on only the last 8 days before a window gained about 0.03 log loss on the earlier windows: the training history is the participant's choice.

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
| 0 | Nov 2022 | Sun | 500000 | 0.996 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.2%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.3%, alza-www 0.2%, … | 0.08 | ppi_size_06 (0.08), psize_bin5_rev (0.08), dst_ip (0.05) | 2: psize_bin1, psize_bin1_rev | 0.0001 |
| 1 | Nov 2022 | Tue | 500000 | 0.736 | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.2%, … | 0.104 | psize_bin5_rev (0.10), ppi_size_06 (0.08), psize_bin4_rev (0.08) | 2: psize_bin1, psize_bin1_rev | 0.0003 |
| 2 | Nov 2022 | Thu | 500000 | 0.617 | 4chan 0.1%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 4chan 0.0%, adavoid 0.0%, alza-identity 0.0%, alza-webapi 0.2%, alza-www 0.3%, … | 0.155 | psize_bin5_rev (0.16), ppi_size_06 (0.11), psize_bin4_rev (0.11) | 2: psize_bin1, psize_bin1_rev | 0.0008 |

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

0 error(s), 1 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `task_stratify_high_cardinality`: `stratify_on='service'` has 102 distinct values. (hint: High-cardinality stratification produces near-deterministic splits; usually you want the target column.)
- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 18,350,075,070 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 18,350,075,070 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)

## Data checks

### Feature summary

<details>
<summary>Show the table (135 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| dst_ip | category | 0 | 0 | 18859 | 157.240.30.18, 157.240.30.27, 142.251.36.138, 142.251.37.106, 142.251.36.106, 1… |
| dst_asn | category | 28 | 0 | 1230 | 15169, 32934, 13335, 8075, 3766, 36183, 12634, 5610, 16019, 16509 |
| quic_version | category | 0 | 0 | 5 | 0x1, 0xfaceb002, 0xff00001d, 0xfaceb001, 0xfaceb00e |
| service | category | 0 | 0 | 102 | google-www, google-ads, google-services, google-play, google-gstatic, youtube, … |
| flow_end_reason | category | 0 | 0 | 3 | idle timeout, active timeout, other |
| time_first | datetime64\[ns\] | 0 | 0 | 1.35918e+08 | 2022-11-15 11:14:44.497769, 2022-11-15 11:58:24.963187, 2022-11-14 12:08:56.054… |
| ppi_ipt_30 | float32 | 8.05992e+07 | 59.3 | 49867 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_30 | float32 | 8.05991e+07 | 59.3 | 2 | -1.0, 1.0 |
| ppi_size_30 | float32 | 8.05991e+07 | 59.3 | 1407 | 1250.0, 25.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 1200.0, 31.0, 45.0 |
| ppi_ipt_29 | float32 | 7.85292e+07 | 57.77 | 51267 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_29 | float32 | 7.85292e+07 | 57.77 | 2 | -1.0, 1.0 |
| ppi_size_29 | float32 | 7.85292e+07 | 57.77 | 1407 | 1250.0, 33.0, 25.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 45.0 |
| ppi_ipt_28 | float32 | 7.61006e+07 | 55.99 | 52045 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_28 | float32 | 7.61006e+07 | 55.99 | 2 | -1.0, 1.0 |
| ppi_size_28 | float32 | 7.61006e+07 | 55.99 | 1406 | 1250.0, 25.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 45.0 |
| ppi_ipt_27 | float32 | 7.34125e+07 | 54.01 | 51924 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_27 | float32 | 7.34125e+07 | 54.01 | 2 | -1.0, 1.0 |
| ppi_size_27 | float32 | 7.34125e+07 | 54.01 | 1407 | 25.0, 1250.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_26 | float32 | 6.97676e+07 | 51.33 | 52377 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_26 | float32 | 6.97676e+07 | 51.33 | 2 | -1.0, 1.0 |
| ppi_size_26 | float32 | 6.97676e+07 | 51.33 | 1407 | 25.0, 1250.0, 33.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_25 | float32 | 6.63896e+07 | 48.84 | 50343 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 26.0 |
| ppi_dir_25 | float32 | 6.63896e+07 | 48.84 | 2 | -1.0, 1.0 |
| ppi_size_25 | float32 | 6.63896e+07 | 48.84 | 1406 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_24 | float32 | 6.26051e+07 | 46.06 | 48856 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_24 | float32 | 6.2605e+07 | 46.06 | 2 | -1.0, 1.0 |
| ppi_size_24 | float32 | 6.2605e+07 | 46.06 | 1405 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 31.0, 1200.0, 34.0 |
| ppi_ipt_23 | float32 | 5.93785e+07 | 43.68 | 50182 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_23 | float32 | 5.93784e+07 | 43.68 | 2 | -1.0, 1.0 |
| ppi_size_23 | float32 | 5.93784e+07 | 43.68 | 1403 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 1200.0, 34.0, 31.0 |
| ppi_ipt_22 | float32 | 5.56071e+07 | 40.91 | 49891 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 7.0, 31.0, 8.0 |
| ppi_dir_22 | float32 | 5.56071e+07 | 40.91 | 2 | -1.0, 1.0 |
| ppi_size_22 | float32 | 5.56071e+07 | 40.91 | 1397 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_21 | float32 | 5.20933e+07 | 38.32 | 50579 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_21 | float32 | 5.20932e+07 | 38.32 | 2 | -1.0, 1.0 |
| ppi_size_21 | float32 | 5.20932e+07 | 38.32 | 1389 | 25.0, 33.0, 1250.0, 1232.0, 48.0, 35.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_20 | float32 | 4.7316e+07 | 34.81 | 52060 | 0.0, 1.0, 6.0, 2.0, 3.0, 5.0, 4.0, 31.0, 7.0, 8.0 |
| ppi_dir_20 | float32 | 4.7316e+07 | 34.81 | 2 | -1.0, 1.0 |
| ppi_size_20 | float32 | 4.7316e+07 | 34.81 | 1364 | 33.0, 25.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 1246.0 |
| ppi_ipt_19 | float32 | 4.19406e+07 | 30.86 | 50378 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 31.0, 8.0 |
| ppi_dir_19 | float32 | 4.19406e+07 | 30.86 | 2 | -1.0, 1.0 |
| ppi_size_19 | float32 | 4.19406e+07 | 30.86 | 1344 | 25.0, 33.0, 1250.0, 1232.0, 35.0, 48.0, 27.0, 34.0, 1200.0, 45.0 |
| ppi_ipt_18 | float32 | 3.4591e+07 | 25.45 | 52072 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 20.0, 8.0 |
| ppi_dir_18 | float32 | 3.4591e+07 | 25.45 | 2 | -1.0, 1.0 |
| ppi_size_18 | float32 | 3.4591e+07 | 25.45 | 1344 | 33.0, 25.0, 35.0, 1250.0, 1232.0, 34.0, 48.0, 27.0, 45.0, 1200.0 |
| ppi_ipt_17 | float32 | 2.53787e+07 | 18.67 | 52986 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 20.0, 7.0, 26.0 |
| ppi_dir_17 | float32 | 2.53787e+07 | 18.67 | 2 | -1.0, 1.0 |
| ppi_size_17 | float32 | 2.53787e+07 | 18.67 | 1341 | 33.0, 25.0, 35.0, 1232.0, 1250.0, 34.0, 48.0, 45.0, 27.0, 1246.0 |
| ppi_ipt_16 | float32 | 2.21284e+07 | 16.28 | 54688 | 0.0, 1.0, 6.0, 5.0, 2.0, 3.0, 4.0, 8.0, 7.0, 9.0 |
| ppi_dir_16 | float32 | 2.21284e+07 | 16.28 | 2 | -1.0, 1.0 |
| ppi_size_16 | float32 | 2.21284e+07 | 16.28 | 1341 | 25.0, 33.0, 35.0, 1232.0, 1250.0, 34.0, 48.0, 45.0, 27.0, 272.0 |
| ppi_ipt_15 | float32 | 1.88598e+07 | 13.87 | 52617 | 0.0, 1.0, 2.0, 6.0, 3.0, 5.0, 4.0, 8.0, 7.0, 9.0 |
| ppi_dir_15 | float32 | 1.88597e+07 | 13.87 | 2 | -1.0, 1.0 |
| ppi_size_15 | float32 | 1.88597e+07 | 13.87 | 1341 | 25.0, 35.0, 33.0, 1250.0, 1232.0, 48.0, 34.0, 27.0, 45.0, 1246.0 |
| ppi_ipt_14 | float32 | 1.54756e+07 | 11.39 | 52821 | 0.0, 1.0, 2.0, 6.0, 5.0, 3.0, 4.0, 7.0, 8.0, 9.0 |
| ppi_dir_14 | float32 | 1.54756e+07 | 11.39 | 2 | -1.0, 1.0 |
| ppi_size_14 | float32 | 1.54756e+07 | 11.39 | 1341 | 25.0, 33.0, 1250.0, 1232.0, 34.0, 35.0, 292.0, 48.0, 121.0, 28.0 |
| ppi_ipt_13 | float32 | 1.28154e+07 | 9.43 | 34890 | 0.0, 1.0, 6.0, 2.0, 5.0, 3.0, 4.0, 7.0, 8.0, 26.0 |
| ppi_dir_13 | float32 | 1.28154e+07 | 9.43 | 2 | -1.0, 1.0 |
| ppi_size_13 | float32 | 1.28154e+07 | 9.43 | 1341 | 33.0, 25.0, 1250.0, 1232.0, 48.0, 120.0, 34.0, 29.0, 27.0, 35.0 |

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
<summary>Show the table (129 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| src_port | 1.35926e+07 | 51489.2 | 13066.7 | 7 | 65535 |
| duration | 1.35926e+07 | 8.93007 | 28.1229 | 0 | 360.862 |
| bytes | 1.35926e+07 | 24867.3 | 3.45444e+06 | 1228 | 4.70045e+09 |
| bytes_rev | 1.35926e+07 | 157498 | 6.05923e+06 | 40 | 1.14281e+10 |
| packets | 1.35926e+07 | 50.0801 | 2762.37 | 1 | 3.68327e+06 |
| packets_rev | 1.35926e+07 | 142.144 | 4629.63 | 1 | 8.34455e+06 |
| ppi_len | 1.35926e+07 | 23.1403 | 7.25924 | 2 | 30 |
| ppi_duration | 1.35926e+07 | 3.18026 | 11.8971 | 0 | 356.647 |
| ppi_roundtrips | 1.35926e+07 | 4.55628 | 1.87268 | 0 | 15 |
| ppi_ipt_02 | 1.35926e+07 | 5.29664 | 27.0676 | 0 | 50667 |
| ppi_ipt_03 | 1.3462e+07 | 8.2136 | 49.9294 | 0 | 60230 |
| ppi_ipt_04 | 1.34535e+07 | 5.57994 | 39.2113 | 0 | 59984 |
| ppi_ipt_05 | 1.34146e+07 | 12.6034 | 167.901 | 0 | 63821 |
| ppi_ipt_06 | 1.34054e+07 | 8.89928 | 260.44 | 0 | 63710 |
| ppi_ipt_07 | 1.33928e+07 | 9.64379 | 207.276 | 0 | 60242 |
| ppi_ipt_08 | 1.32803e+07 | 28.5784 | 563.647 | 0 | 64428 |
| ppi_ipt_09 | 1.32483e+07 | 17.7927 | 424.389 | 0 | 64607 |
| ppi_ipt_10 | 1.30864e+07 | 38.3002 | 731.676 | 0 | 64667 |
| ppi_ipt_11 | 1.27433e+07 | 66.0891 | 995.465 | 0 | 64814 |
| ppi_ipt_12 | 1.24819e+07 | 58.4827 | 932.43 | 0 | 64616 |
| ppi_ipt_13 | 1.23123e+07 | 70.177 | 1025.37 | 0 | 64612 |
| ppi_ipt_14 | 1.20466e+07 | 117.94 | 1618.77 | 0 | 64850 |
| ppi_ipt_15 | 1.1708e+07 | 118.33 | 1596.81 | 0 | 64745 |
| ppi_ipt_16 | 1.13812e+07 | 156.708 | 1876.45 | 0 | 64926 |
| ppi_ipt_17 | 1.1056e+07 | 169.023 | 1883.71 | 0 | 64754 |
| ppi_ipt_18 | 1.01355e+07 | 350.996 | 2548.25 | 0 | 64846 |
| ppi_ipt_19 | 9.40036e+06 | 391.526 | 2683.84 | 0 | 64987 |
| ppi_ipt_20 | 8.86254e+06 | 332.575 | 2559.11 | 0 | 64832 |
| ppi_ipt_21 | 8.38383e+06 | 328.216 | 2529.74 | 0 | 64978 |
| ppi_ipt_22 | 8.0322e+06 | 304.491 | 2487.63 | 0 | 64992 |
| ppi_ipt_23 | 7.65493e+06 | 325.214 | 2579.29 | 0 | 64985 |
| ppi_ipt_24 | 7.33253e+06 | 291.151 | 2425.54 | 0 | 64991 |
| ppi_ipt_25 | 6.95472e+06 | 334.288 | 2639.88 | 0 | 64999 |
| ppi_ipt_26 | 6.61629e+06 | 351.532 | 2801.48 | 0 | 64998 |
| ppi_ipt_27 | 6.25162e+06 | 366.997 | 2819.97 | 0 | 64996 |
| ppi_ipt_28 | 5.98229e+06 | 338.686 | 2803.4 | 0 | 64997 |
| ppi_ipt_29 | 5.73992e+06 | 326.318 | 2726.99 | 0 | 64998 |
| ppi_ipt_30 | 5.53241e+06 | 305.556 | 2657.54 | 0 | 64996 |
| ppi_dir_02 | 1.35926e+07 | -0.0328794 | 0.999459 | -1 | 1 |
| ppi_dir_03 | 1.3462e+07 | -0.0482041 | 0.998838 | -1 | 1 |
| ppi_dir_04 | 1.34535e+07 | -0.652826 | 0.757508 | -1 | 1 |
| ppi_dir_05 | 1.34146e+07 | -0.399191 | 0.916868 | -1 | 1 |
| ppi_dir_06 | 1.34054e+07 | -0.259356 | 0.965782 | -1 | 1 |
| ppi_dir_07 | 1.33928e+07 | -0.237624 | 0.971357 | -1 | 1 |
| ppi_dir_08 | 1.32803e+07 | -0.00763278 | 0.999971 | -1 | 1 |
| ppi_dir_09 | 1.32483e+07 | 0.189304 | 0.981919 | -1 | 1 |
| ppi_dir_10 | 1.30864e+07 | 0.0879774 | 0.996122 | -1 | 1 |
| ppi_dir_11 | 1.27433e+07 | 0.0586078 | 0.998281 | -1 | 1 |
| ppi_dir_12 | 1.24819e+07 | 0.0339482 | 0.999424 | -1 | 1 |
| ppi_dir_13 | 1.23123e+07 | -0.065207 | 0.997872 | -1 | 1 |
| ppi_dir_14 | 1.20466e+07 | -0.127433 | 0.991847 | -1 | 1 |
| ppi_dir_15 | 1.1708e+07 | -0.032401 | 0.999475 | -1 | 1 |
| ppi_dir_16 | 1.13812e+07 | -0.0769216 | 0.997037 | -1 | 1 |
| ppi_dir_17 | 1.1056e+07 | -0.0620529 | 0.998073 | -1 | 1 |
| ppi_dir_18 | 1.01355e+07 | -0.00762273 | 0.999971 | -1 | 1 |
| ppi_dir_19 | 9.40036e+06 | -0.0713736 | 0.99745 | -1 | 1 |
| ppi_dir_20 | 8.86254e+06 | -0.127507 | 0.991838 | -1 | 1 |
| ppi_dir_21 | 8.38383e+06 | -0.163289 | 0.986578 | -1 | 1 |
| ppi_dir_22 | 8.0322e+06 | -0.147328 | 0.989088 | -1 | 1 |
| ppi_dir_23 | 7.65494e+06 | -0.121864 | 0.992547 | -1 | 1 |

(69 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (28 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| dst_asn | 1 | 15169 | 9348314 | 68.77 |
| dst_asn | 2 | 32934 | 2337937 | 17.2 |
| dst_asn | 3 | 13335 | 1273064 | 9.37 |
| dst_asn | 4 | 8075 | 224577 | 1.65 |
| dst_asn | 5 | 3766 | 188148 | 1.38 |
| dst_ip | 1 | 157.240.30.18 | 648963 | 4.77 |
| dst_ip | 2 | 157.240.30.27 | 483872 | 3.56 |
| dst_ip | 3 | 142.251.36.138 | 475434 | 3.5 |
| dst_ip | 4 | 142.251.37.106 | 455282 | 3.35 |
| dst_ip | 5 | 142.251.36.106 | 447180 | 3.29 |
| flow_end_reason | 1 | idle timeout | 13524995 | 99.5 |
| flow_end_reason | 2 | active timeout | 61456 | 0.45 |
| flow_end_reason | 3 | other | 6197 | 0.05 |
| quic_version | 1 | 0x1 | 12240027 | 90.05 |
| quic_version | 2 | 0xfaceb002 | 894779 | 6.58 |
| quic_version | 3 | 0xff00001d | 455352 | 3.35 |
| quic_version | 4 | 0xfaceb001 | 2477 | 0.02 |
| quic_version | 5 | 0xfaceb00e | 13 | 0 |
| service | 1 | google-www | 1022236 | 7.52 |
| service | 2 | google-ads | 971716 | 7.15 |
| service | 3 | google-services | 904502 | 6.65 |
| service | 4 | google-play | 808831 | 5.95 |
| service | 5 | google-gstatic | 737163 | 5.42 |
| time_first | 1 | 2022-11-15 11:14:44.497769 | 2 | 0 |
| time_first | 2 | 2022-11-15 11:58:24.963187 | 2 | 0 |
| time_first | 3 | 2022-11-14 12:08:56.054215 | 2 | 0 |
| time_first | 4 | 2022-11-21 11:34:21.206089 | 2 | 0 |
| time_first | 5 | 2022-11-15 11:40:14.717383 | 2 | 0 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
