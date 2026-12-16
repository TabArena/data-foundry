---
report_format: data-foundry-report-v2
unique_name: sorel_malicious_pe_1m
container_format: 2
checksum: v2:c980c786b1346a190920a992b6f3da2244e3c4f2300cba6400eefc3ad3732a07
build:
  uuid: 01a27e6d-04ab-7a95-8284-ae72c4854931
  checksum: v2:c980c786b1346a190920a992b6f3da2244e3c4f2300cba6400eefc3ad3732a07
  built_at: '2026-12-16T10:46:03+00:00'
  path: sorel_malicious_pe_1m/01a27e6d-04ab-7a95-8284-ae72c4854931
  data_foundry_version: 0.0.5
  git_sha: b646d5b9bf018570046122e6ffba031be29608fa
  libraries:
    python: 3.13.15
    pandas: 2.3.3
    numpy: 2.5.5
    pyarrow: 24.0.0
    scikit-learn: 1.7.2
    polars: 2.2.0
build_stale: false
data:
  n_rows: 4465222
  n_features: 2322
  dtypes:
    category: 19
    datetime64[ns]: 1
    float32: 2303
  n_test_dataset_rows: null
task:
  target: is_malicious
  problem_type: binary_classification
  metric: partial_roc_auc
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: is_malicious
  time_on: first_seen
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 30
  time_horizon_unit: days
  time_gap: 90
  time_gap_unit: days
  reason: 'We test on three 30-day windows that together are the release''s test set
    (files first seen from 12 January 2019, 07:54 UTC, the split time of the release''s
    config.py, to 11 April 2019), newest first: from 13 March, 11 February and 12
    January, each training on every file first seen 90 days or more before the window
    starts (to 13 December, 13 November and 14 October 2018). The length: the release
    has one test set of 88 days after a validation set of 43 days and names no refit
    cadence; 30-day windows are a monthly refit of the detector, and three windows
    are the fewest the protocol takes. Measured, 30 days is also the longest length
    that gives three windows above the training floor (45-day windows leave 64.8%,
    53.0% and 41.2%) and the shortest that keeps a few hundred false positives in
    each window''s scored region (14-day windows halve them). The gap: a file''s label
    rests on antivirus detections that come in over weeks to months after its first
    sighting, so a detector refit at a window''s start does not yet hold the labels
    of the newest files. The release gives no label date and no delay (meta.db holds
    only the first-seen time; the paper and README say only that the labels combine
    internal information with static rules, and the detection count is "at the time
    of collection"), so the delay is inferred: a vendor study cited by Miller et al.
    (2016) found 66% of malware detected within a day, 72% within a week and 93% within
    a month, so 7% of it is still undetected after 30 days; many studies wait four
    weeks for VirusTotal labels to settle (Zhu et al., 2020, who find flips beyond
    that); here a malicious label needs five or more vendors, which takes longer than
    the first detection; and EMBER2024, the same task with the same five-engine rule,
    labels a file from detections pulled 90 days or more after its first submission
    (ember2024_malware_detection uses a 13-week gap for it). Berlin and Saxe (2016),
    the paper the release cites for its recommended time split, proposes a delay of
    the same order and turns the inference into the source''s own cited convention:
    it isolates the detector "for several months (e.g. 100 days)" before the test
    files are collected, for two reasons that are ours, that the vendors used to generate
    the labels may not have caught up with the new samples and that large vendors
    see new malware long before it appears publicly. With 90 days every window still
    trains on more than half of the files: the train sides hold 2,598,196, 2,994,046
    and 3,413,037 files (53.3%, 61.4% and 70.0% of 4,876,749); a 120-day gap would
    leave the oldest 43.9%, and so would any earlier 30-day window at a 90-day gap.
    The three windows do not walk back further because they are the release''s own
    test set (SPLIT-19): a fourth window would test files the release puts in its
    validation and training periods, which is the reason that does not depend on how
    much of the release we sample. At this sample size the training floor no longer
    bounds what a model is fitted on in any case: every candidate down to 37.4% of
    the files still holds more than the 1,000,000 rows a benchmark fits on (Andrej,
    2026-12-16, review issue 10). The gap is the task''s largest lever under the declared
    metric, measured at the shipped size with every fit on exactly 1,000,000 rows
    (LightGBM, 300 trees, one seed; newest window first): no gap scores +0.0215, +0.0254
    and +0.0374 partial ROC AUC above the 90-day gap, and a 30-day gap +0.0152, +0.0197
    and +0.0230, against the 0.026 between this round''s best and second-best model
    family (LightGBM 0.9226, random forest 0.8970). On 200,000 training rows a window
    the same comparison gives +0.0179, +0.0168 and +0.0168 (oldest window first) for
    no gap but +0.0190, +0.0038 and -0.0043 for the 30-day gap, so the 30-day figure
    depends on the training size. At the shipped size every fit sees the same 1,000,000
    rows, so what the gap costs is the age of the training data, not a loss of rows.
    It stays 90 days because the gap is set by the label''s delay, not by its cost
    (the curator, 2026-12-04 and 2026-12-12). Every label is final in the release
    (December 2020), which does not make it known at a window''s start. The files
    of the 90 days before each window (1,113,212 to 1,227,071) are in no train side
    of that window; the oldest window''s are the autumn months of the fivefold rise
    in volume, so its train side is 65.9% malicious against 55.9% without the gap
    (the newest 57.7%). Protocol: each test row is predicted from the training rows
    of its own fold and its own features only; no feature or model step may read rows
    outside the split''s two sides, such as the files first seen in the window''s
    90-day gap or after it, which are other folds'' rows. That is the strongest channel
    measured here: at equal training size, training on the gap rows is worth +0.0315,
    +0.0165 and +0.0147 partial ROC AUC (newest window first) and the rows after the
    window another +0.0171 and +0.0236 in the two windows that have them (600,000,
    526,280 and 456,775 training rows, scored on the full test windows), against a
    refit-noise range of 0.0041 and the 0.026 between this round''s best and second-best
    model family. Each test window keeps all of its 305,132 to 396,553 sampled files
    (under the 500k test budget); each train side keeps all of its files and is above
    the 1M train budget, so the dataset ships as a `_1m` version and a benchmark sub-samples
    each train side to 1M before a fit, drawn at random from the newest year before
    the window. The pool matters here: the oldest window''s newest year holds about
    1.95M files at about 62% malicious, against 65.9% for the whole side.'
  n_train:
    min: 2598196
    max: 3413037
  n_test:
    min: 305132
    max: 396553
  row_budget:
    train: 1000000
    test: 500000
  train_sampling:
    default: newest_year
    unit: rows
    stratify_on: is_malicious
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_feature_rare_rate_shift
  accepted:
    dataset_missing_value_sentinel: 'the -1 values are signed counts of EMBER''s hashing
      trick (FeatureHasher alternate_sign: user32.dll hashes to imports_library_hash_030
      with sign -1), not a missing code; the same holds for LOCAL_SYMS_STRIPPED in
      header_characteristics_hash_4, the "." opening most section names in section_entry_name_hash_03
      and MEM_EXECUTE in section_entry_props_hash_13 (Andrej, 2026-12-04)'
decisions:
- The label is a threshold on the vendor detections, which leave
- The hashed machine, subsystem and PE type decoded into names
---

# sorel_malicious_pe_1m

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `is_malicious`, scored with `partial_roc_auc` on temporal splits by `first_seen`. 4,465,222 rows and 2,322 features. Source: Other (2020).

Built as `01a27e6d-04ab-7a95-8284-ae72c4854931` on 2026-12-16. See [Build](#build).

## In brief

**Question.** Is a Windows program file malicious, judged from its contents alone when a security vendor's telemetry first sees it?

**Use case.** A security vendor's static detector scores each Windows program the first time it meets it, without running it, and blocks or quarantines the ones it calls malicious at a low false-alarm rate; the model is refit on newer files as malware changes (SOREL-20M, Sec. 1), for example every month.

**One row.** One Windows program file (PE) first seen in ReversingLabs' telemetry between 1 January 2017 and 11 April 2019, from the SOREL-20M release of Sophos and ReversingLabs: four fixed sixteenths of its files, those whose SHA-256 begins with 0, 3, 8 or a (4,876,749 files prepared, of which 4,465,222 are rows).

**Predicted.** Whether Sophos labels the file malicious. In the release every malicious file has five or more antivirus detections and every benign one at most one, so files with two to four were left out; the labels were final at the release in December 2020, about 20 months after the newest file was first seen and longer for every other file.

**Known at prediction time.** The EMBER (version 2) features computed from the file's bytes: byte and byte-entropy histograms, string statistics, file and header fields, sections, imported and exported names folded into hashed bins, data directories; and the time it was first seen.

**What the test data stands for.** Each test window is 30 days of the release's test period (12 January to 11 April 2019), and each trains on the files first seen 90 days or more before the window starts, whose labels a detector refit then would hold (2,598,196 to 3,413,037 files, 53% to 70%); a benchmark fits on a million of each, drawn at random from the newest year before the window.

**Our changes to the source.** We use four fixed sixteenths of the files and test on three 30-day windows that together are the release's test set, each training on the files first seen 90 days or more before it (the release's split has no gap); the hashed machine, subsystem and PE type are turned back into their names.

> **Use case fit: approximate (a stand-in with a known gap).** The features come from the file alone and exist when it is first seen; its hour and weekday carry ReversingLabs' feed rhythm. But the labels leave out files with two to four detections (`Selection Bias`): malicious test files are clear cases, while benign files at low false positive rates are mostly files one vendor flags; the malicious share follows the release's sampling.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/sorel_malicious_pe.md`](../../../../curation/records/sorel_malicious_pe.md)
- The original source: <https://registry.opendata.aws/sorel-20m/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/sorel_malicious_pe/`. To get them:

```text
We download the release's index `meta.db` (3.8 GB) and the EMBER feature LMDB `ember_features/data.mdb` (76.9 GB) from Sophos's public S3 bucket; no credentials are needed. The LMDB is downloaded whole: its pages lie in the order the entries were written, so the vectors of a sample are spread over the whole file. Not needed: the 515 GB `pe_metadata` LMDB (nested per-file pefile dumps with name lists of varying length, which no detector reads as columns; the EMBER vector is the release's tabular form of the same headers), the 8 TB of malware binaries, the 172 GB `lightGBM-features` arrays (the same values without the SHA-256 or the time) and `baselines/`, the authors' model checkpoints and result files, which the build does not read (one of its checkpoints reproduces their published score in the notes below). `_prepare_raw_files` then reads the sampled vectors of the four prefixes (about 45 minutes from a network disk).

D=local-data-warehouse/sorel_malicious_pe && mkdir -p $D/ember_features && cd $D
aws s3 cp --no-sign-request s3://sorel-20m/09-DEC-2020/processed-data/meta.db .
aws s3 cp --no-sign-request s3://sorel-20m/09-DEC-2020/processed-data/ember_features/data.mdb ember_features/
# or over https: https://sorel-20m.s3.amazonaws.com/09-DEC-2020/processed-data/meta.db (and .../ember_features/data.mdb)
# S3 ETags (MD5 of the 8 MiB parts): meta.db f1a8b94f82855126f1fc75491abb7d79-452, data.mdb d85369833ea82488bc98c1daa8fefc56-9164
```

On first use, `_prepare_raw_files` writes `ember_v2_vectors_sha256_0.parquet`, `ember_v2_vectors_sha256_3.parquet`, `ember_v2_vectors_sha256_8.parquet`, `ember_v2_vectors_sha256_a.parquet`, `release_counts.json` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/sorel_malicious_pe_1m   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/sorel_malicious_pe_1m   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://registry.opendata.aws/sorel-20m/ |
| year | 2020 |
| domain | technology & internet |
| license | SOREL-20M Terms and Conditions of Use (Sophos): for security research on malware detection; no redistribution of the content or of works derived from it. Code: Apache-2.0 |
| data_tags | Non-IID, Temporal |
| reference | harang2020sorel20m |
| rows x columns | 4,465,222 x 2,323 |
| task.target | is_malicious |
| task.problem_type | binary_classification |
| task.metric | partial_roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | is_malicious |
| task.time_on | first_seen |

**Metric**

| field | value |
|---|---|
| name | `partial_roc_auc` (standard; takes proba; higher is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | area under the ROC curve up to the false positive rate max_fpr, standardised by McClish (1989): 0.5 * (1 + (A - A_min) / (A_max - A_min)), A the partial area, A_min = max_fpr^2 / 2 (the diagonal) and A_max = max_fpr (a perfect ranking) |
| reason | A detector is judged where it operates, at very low false positive rates: the paper names the dataset's purpose as performance 'at lower false positive rates (1 in 1000 or below)', which its size 'now allows us to evaluate with confidence' (arXiv 2012.07634, Sec. 1), so the score is the ROC AUC up to a 0.1% false positive rate, the end of that range (MET-7: a range of thresholds is scored threshold-free), in McClish's standardised form (a random ranking 0.5, a perfect one 1; `roc_auc_score(max_fpr=1e-3)`). The paper shows ROC curves of its baselines (Figs. 4 to 6; the release's plot.py labels each with its mean ROC AUC and reads the true positive rate at false positive rates of 1e-5 to 1e-1), several criteria side by side, none named as the one that decides (MET-5), so the metric is declared from context. Under the full ROC AUC four non-linear families score 0.997 to 0.999 and are ranked on the third decimal; up to 0.1% they spread from 0.942 to 0.979 (linear 0.571; mean of the 3 windows, 2026-12-01, measured on the sixteenth of prefix 0). On the shipped windows the same holds more strongly: LightGBM 0.923, random forest 0.897 and a linear model 0.563, where their ROC AUC is 0.996, 0.993 and 0.974. The low-rate region is scored by no other metric of the collection at this bound (MET-10). The paper ties that confidence to its size ('validation sizes on the order of 3 to 4 million examples'), which a window here does not have: about 214 to 254 false positives bound the region in each window; on the sixteenth of prefix 0 (54 to 65) the bootstrap SE was about 0.003 per family and pairs within about 0.006 were not reliably ordered (curator's choice, 2026-12-04; four sixteenths since 2026-12-13). On the three windows that ship, 500 resamples of the benign test files give a bootstrap SE per family of 0.0012 to 0.0015 (random forest), 0.0019 to 0.0022 (LightGBM) and 0.0061 to 0.0079 (a linear model), so the two tree families are ordered from about 0.004 apart and any pair holding the linear model from about 0.015. The release labels no malware family, so near-copies are grouped by our own key (equal `general_size`, `general_vsize`, `header_coff_timestamp`, `section_count` and `strings_count`): 234,366, 197,397 and 228,746 groups over the benign test files of the three windows, 19,693 to 25,229 files of which sit in a group of more than one. Resampling those groups in place of single files leaves the resolution where it is (0.0012 to 0.0024 per family, the tree pair 0.0038 to 0.0046), so the near-copies do not widen it (2026-12-16). 77-97% of the benign files above the threshold at 0.1% have one vendor detection (tree families). |
| params | {'max_fpr': 0.001} |

<details>
<summary>Feature types: 19 categorical, 0 string, 1 datetime</summary>

- categorical (19): `header_coff_machine`, `header_optional_subsystem`, `header_optional_magic`, `general_has_debug`, `general_has_relocations`, `general_has_resources`, `general_has_signature`, `general_has_tls`, `header_characteristic_dll`, `header_characteristic_32bit_machine`, `header_characteristic_line_nums_stripped`, `header_characteristic_bytes_reversed_hi`, `header_characteristic_removable_run_from_swap`, `header_dll_characteristic_guard_cf`, `header_dll_characteristic_force_integrity`, `header_dll_characteristic_no_bind`, `header_dll_characteristic_appcontainer`, `header_dll_characteristic_no_seh`, `is_malicious`
- string (0): none
- datetime (1): `first_seen`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{harang2020sorel20m,
  title={{SOREL-20M}: A Large Scale Benchmark Dataset for Malicious {PE} Detection},
  author={Richard Harang and Ethan M. Rudd},
  year={2020},
  eprint={2012.07634},
  archivePrefix={arXiv},
  primaryClass={cs.CR},
}
```

</details>

## Sample rows

The first 5 of 4,465,222 rows of the final frame (the oldest rows: the frame is sorted by `first_seen`); 12 of 2,323 columns, the target first. Cells are cut at 40 characters.

| is_malicious | byte_histogram_000 | byte_histogram_001 | byte_histogram_002 | byte_histogram_003 | byte_histogram_004 | byte_histogram_005 | byte_histogram_006 | byte_histogram_007 | byte_histogram_008 | byte_histogram_009 | byte_histogram_010 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yes | 0.400825 | 0.0174696 | 0.023112 | 0.00759549 | 0.0105252 | 0.00705295 | 0.00824653 | 0.00542535 | 0.00792101 | 0.00509983 | 0.0193142 |
| No | 0.25378 | 0.0444573 | 0.0332981 | 0.0105152 | 0.0189823 | 0.00642948 | 0.0200486 | 0.00619721 | 0.00794975 | 0.00605997 | 0.0196685 |
| No | 0.433485 | 0.0198568 | 0.0214844 | 0.0061849 | 0.0109592 | 0.00770399 | 0.00922309 | 0.00596788 | 0.00553385 | 0.00509983 | 0.0187717 |
| No | 0.425564 | 0.0194227 | 0.0224609 | 0.00694444 | 0.0109592 | 0.00759549 | 0.00922309 | 0.00542535 | 0.00575087 | 0.00553385 | 0.0207248 |
| Yes | 0.400825 | 0.0174696 | 0.023112 | 0.00759549 | 0.0106337 | 0.00705295 | 0.00824653 | 0.00542535 | 0.00792101 | 0.00509983 | 0.0193142 |

## Curation notes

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

## Splits

Expanding-window temporal splits: 3 test window(s) of 30 days, starting at 2019-03-13 07:54:00, 2019-02-11 07:54:00, 2019-01-12 07:54:00, newest first; train is all earlier data up to a gap of 90 days. The test windows by `first_seen`, as listed: 2019-03-13 to 2019-04-11 (350,500 test, 3,413,037 train rows); 2019-02-11 to 2019-03-13 (305,132 test, 2,994,046 train rows); 2019-01-12 to 2019-02-11 (396,553 test, 2,598,196 train rows). Each test window keeps at most 500k of its rows, drawn at random; each train side holds every earlier row, and a benchmark sub-samples it to 1M rows (by default rows drawn at random from the newest year before each window, extended back in time until it holds that many rows, `subsample_train`).

We test on three 30-day windows that together are the release's test set (files first seen from 12 January 2019, 07:54 UTC, the split time of the release's config.py, to 11 April 2019), newest first: from 13 March, 11 February and 12 January, each training on every file first seen 90 days or more before the window starts (to 13 December, 13 November and 14 October 2018). The length: the release has one test set of 88 days after a validation set of 43 days and names no refit cadence; 30-day windows are a monthly refit of the detector, and three windows are the fewest the protocol takes. Measured, 30 days is also the longest length that gives three windows above the training floor (45-day windows leave 64.8%, 53.0% and 41.2%) and the shortest that keeps a few hundred false positives in each window's scored region (14-day windows halve them). The gap: a file's label rests on antivirus detections that come in over weeks to months after its first sighting, so a detector refit at a window's start does not yet hold the labels of the newest files. The release gives no label date and no delay (meta.db holds only the first-seen time; the paper and README say only that the labels combine internal information with static rules, and the detection count is "at the time of collection"), so the delay is inferred: a vendor study cited by Miller et al. (2016) found 66% of malware detected within a day, 72% within a week and 93% within a month, so 7% of it is still undetected after 30 days; many studies wait four weeks for VirusTotal labels to settle (Zhu et al., 2020, who find flips beyond that); here a malicious label needs five or more vendors, which takes longer than the first detection; and EMBER2024, the same task with the same five-engine rule, labels a file from detections pulled 90 days or more after its first submission (ember2024_malware_detection uses a 13-week gap for it). Berlin and Saxe (2016), the paper the release cites for its recommended time split, proposes a delay of the same order and turns the inference into the source's own cited convention: it isolates the detector "for several months (e.g. 100 days)" before the test files are collected, for two reasons that are ours, that the vendors used to generate the labels may not have caught up with the new samples and that large vendors see new malware long before it appears publicly. With 90 days every window still trains on more than half of the files: the train sides hold 2,598,196, 2,994,046 and 3,413,037 files (53.3%, 61.4% and 70.0% of 4,876,749); a 120-day gap would leave the oldest 43.9%, and so would any earlier 30-day window at a 90-day gap. The three windows do not walk back further because they are the release's own test set (SPLIT-19): a fourth window would test files the release puts in its validation and training periods, which is the reason that does not depend on how much of the release we sample. At this sample size the training floor no longer bounds what a model is fitted on in any case: every candidate down to 37.4% of the files still holds more than the 1,000,000 rows a benchmark fits on (Andrej, 2026-12-16, review issue 10). The gap is the task's largest lever under the declared metric, measured at the shipped size with every fit on exactly 1,000,000 rows (LightGBM, 300 trees, one seed; newest window first): no gap scores +0.0215, +0.0254 and +0.0374 partial ROC AUC above the 90-day gap, and a 30-day gap +0.0152, +0.0197 and +0.0230, against the 0.026 between this round's best and second-best model family (LightGBM 0.9226, random forest 0.8970). On 200,000 training rows a window the same comparison gives +0.0179, +0.0168 and +0.0168 (oldest window first) for no gap but +0.0190, +0.0038 and -0.0043 for the 30-day gap, so the 30-day figure depends on the training size. At the shipped size every fit sees the same 1,000,000 rows, so what the gap costs is the age of the training data, not a loss of rows. It stays 90 days because the gap is set by the label's delay, not by its cost (the curator, 2026-12-04 and 2026-12-12). Every label is final in the release (December 2020), which does not make it known at a window's start. The files of the 90 days before each window (1,113,212 to 1,227,071) are in no train side of that window; the oldest window's are the autumn months of the fivefold rise in volume, so its train side is 65.9% malicious against 55.9% without the gap (the newest 57.7%). Protocol: each test row is predicted from the training rows of its own fold and its own features only; no feature or model step may read rows outside the split's two sides, such as the files first seen in the window's 90-day gap or after it, which are other folds' rows. That is the strongest channel measured here: at equal training size, training on the gap rows is worth +0.0315, +0.0165 and +0.0147 partial ROC AUC (newest window first) and the rows after the window another +0.0171 and +0.0236 in the two windows that have them (600,000, 526,280 and 456,775 training rows, scored on the full test windows), against a refit-noise range of 0.0041 and the 0.026 between this round's best and second-best model family. Each test window keeps all of its 305,132 to 396,553 sampled files (under the 500k test budget); each train side keeps all of its files and is above the 1M train budget, so the dataset ships as a `_1m` version and a benchmark sub-samples each train side to 1M before a fit, drawn at random from the newest year before the window. The pool matters here: the oldest window's newest year holds about 1.95M files at about 62% malicious, against 65.9% for the whole side.

3 repeat(s) x 1 fold(s) with seed 4267; train 2,598,196 to 3,413,037 rows, test 305,132 to 396,553 rows. Prediction horizon: 30 days. Gap between train and test: 90 days. Row budget: at most 500k test rows per split; a benchmark trains on at most 1M. The train sides keep every row available to them; `subsample_train` draws the 1M rows a benchmark fits on from the newest year before each window, extended back in time until it holds that many rows, at random, as rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 3413037 | 350500 | 2017-01-01 00:01:00 | 2018-12-13 07:53:00 | 2019-03-13 07:54:00 | 2019-04-11 03:59:00 |
| 1 | 0 | 2994046 | 305132 | 2017-01-01 00:01:00 | 2018-11-13 07:53:00 | 2019-02-11 07:55:00 | 2019-03-13 07:53:00 |
| 2 | 0 | 2598196 | 396553 | 2017-01-01 00:01:00 | 2018-10-14 07:53:00 | 2019-01-12 07:54:00 | 2019-02-11 07:53:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows sorel_malicious_pe_1m`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Mar 2019 - Apr 2019 | 350500 | 0.764 | Yes 27.5% (about 96,388) | Yes 57.3% (about 1,956,353) | 0.621 | header_coff_timestamp (0.62), header_optional_major_linker_version (0.20), head… | 1353: general_n_symbols, header_characteristics_hash_6, header_characteristics_… | 0 |
| 1 | Feb 2019 - Mar 2019 | 305132 | 0.671 | Yes 30.3% (about 92,440) | Yes 60.8% (about 1,820,230) | 0.566 | header_coff_timestamp (0.57), header_optional_major_linker_version (0.16), gene… | 1349: general_n_symbols, header_characteristics_hash_6, header_characteristics_… | 0 |
| 2 | Jan 2019 - Feb 2019 | 396553 | 0.582 | Yes 38.7% (about 153,407) | Yes 65.6% (about 1,703,247) | 0.493 | header_coff_timestamp (0.49), header_optional_major_linker_version (0.20), data… | 1345: general_n_symbols, header_characteristics_hash_6, header_characteristics_… | 0 |

## Decisions

### 1. The label is a threshold on the vendor detections, which leave

`rl_ls_const_positives`, the number of antivirus vendors detecting a file in ReversingLabs' telemetry 'at the time of collection' (abstract), splits the labels without overlap in all 19,724,997 files of `meta.db`: benign files have 0 or 1 detections, malicious ones 5 to 28, and no file has 2 to 4. The count and the 11 behaviour tags parsed from the detection names are set after the file's first sighting and define its label, so they leave (LEAK-10); the left-out grey zone (`Selection Bias`) leaves clear cases on the malicious side, while the benign side keeps the files one vendor flags.

| detections | benign | malicious |
|---|---|---|
| 0 | 5318591 | 0 |
| 1 | 4443586 | 0 |
| 2-4 | 0 | 0 |
| 5-9 | 0 | 470997 |
| 10-19 | 0 | 1169580 |
| 20-28 | 0 | 8322243 |

### 2. The hashed machine, subsystem and PE type decoded into names

EMBER v2 hashes each of the three one-name header fields into 10 bins with one entry of +1 or -1 per file; the names that give the file's bin and sign (LIEF 0.9.0's, with 'unnamed' for a code it does not name) replace the 30 columns, joined by ' / ' where names share one. A level is a hash bucket's name list, not a parsed name. Counts in the shipped frame.

| column | name | files |
|---|---|---|
| header_coff_machine | I386 | 4133586 |
| header_coff_machine | AMD64 | 321885 |
| header_coff_machine | ARMNT | 3754 |
| header_coff_machine | ARM / unnamed | 1947 |
| header_coff_machine | IA64 | 1870 |
| header_coff_machine | M32R / RISCV32 / THUMB | 1257 |
| header_coff_machine | (no PE header parsed) | 489 |
| header_coff_machine | R4000 / RISCV128 | 243 |
| header_coff_machine | MIPSFPU16 / SH3 | 117 |
| header_coff_machine | UNKNOWN / POWERPC | 46 |
| header_coff_machine | MIPSFPU / SH4 / SH5 | 27 |
| header_coff_machine | AM33 / EBC / MIPS16 | 1 |
| header_optional_subsystem | WINDOWS_GUI / XBOX | 3690022 |
| header_optional_subsystem | WINDOWS_CUI | 707825 |
| header_optional_subsystem | NATIVE | 29198 |
| header_optional_subsystem | EFI_BOOT_SERVICE_DRIVER | 21441 |
| header_optional_subsystem | UNKNOWN | 10655 |
| header_optional_subsystem | POSIX_CUI / WINDOWS_CE_GUI | 3026 |
| header_optional_subsystem | NATIVE_WINDOWS / EFI_RUNTIME_DRIVER | 1552 |
| header_optional_subsystem | EFI_APPLICATION | 776 |
| header_optional_subsystem | (no PE header parsed) | 489 |
| header_optional_subsystem | WINDOWS_BOOT_APPLICATION | 195 |
| header_optional_subsystem | unnamed | 43 |
| header_optional_magic | PE32 | 4140357 |
| header_optional_magic | PE32_PLUS | 324374 |
| header_optional_magic | (no PE header parsed) | 489 |
| header_optional_magic | unnamed | 2 |

## Bundle checks

0 error(s), 0 warning(s), 3 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 10,372,710,706 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 10,372,710,706 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_feature_rare_rate_shift`: 665 feature(s) mostly one value whose other values become much rarer or more common in a test window: `header_characteristics_hash_8` (r0f0 0.49% of the train rows other than 0.0, 0.78% of the test rows); `section_size_hash_02` (r0f0 5.32% of the train rows other than 0.0, 8.49% of the test rows); `section_size_hash_03` (r0f0 1.38% of the train rows other than 0.0, 0.64% of the test rows); `section_size_hash_07` (r0f0 0.64% of the train rows other than 0.0, 1.02% of the test rows); `section_size_hash_08` (r0f0 2.28% of the train rows other than 0.0, 3.76% of the test rows); and 660 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `dataset_missing_value_sentinel`: the -1 values are signed counts of EMBER's hashing trick (FeatureHasher alternate_sign: user32.dll hashes to imports_library_hash_030 with sign -1), not a missing code; the same holds for LOCAL_SYMS_STRIPPED in header_characteristics_hash_4, the "." opening most section names in section_entry_name_hash_03 and MEM_EXECUTE in section_entry_props_hash_13 (Andrej, 2026-12-04)

## Data checks

### Feature summary

<details>
<summary>Show the table (2,323 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| header_coff_machine | category | 489 | 0.01 | 11 | I386, AMD64, ARMNT, ARM / unnamed, IA64, M32R / RISCV32 / THUMB, R4000 / RISCV1… |
| header_optional_subsystem | category | 489 | 0.01 | 10 | WINDOWS_GUI / XBOX, WINDOWS_CUI, NATIVE, EFI_BOOT_SERVICE_DRIVER, UNKNOWN, POSI… |
| header_optional_magic | category | 489 | 0.01 | 3 | PE32, PE32_PLUS, unnamed |
| is_malicious | category | 0 | 0 | 2 | Yes, No |
| general_has_debug | category | 0 | 0 | 2 | 0.0, 1.0 |
| general_has_relocations | category | 0 | 0 | 2 | 0.0, 1.0 |
| general_has_resources | category | 0 | 0 | 2 | 1.0, 0.0 |
| general_has_signature | category | 0 | 0 | 2 | 0.0, 1.0 |
| general_has_tls | category | 0 | 0 | 2 | 0.0, 1.0 |
| header_characteristic_dll | category | 0 | 0 | 2 | No, Yes |
| header_characteristic_32bit_machine | category | 0 | 0 | 2 | Yes, No |
| header_characteristic_line_nums_stripped | category | 0 | 0 | 2 | Yes, No |
| header_characteristic_bytes_reversed_hi | category | 0 | 0 | 2 | No, Yes |
| header_characteristic_removable_run_from_swap | category | 0 | 0 | 2 | No, Yes |
| header_dll_characteristic_guard_cf | category | 0 | 0 | 2 | No, Yes |
| header_dll_characteristic_force_integrity | category | 0 | 0 | 2 | No, Yes |
| header_dll_characteristic_no_bind | category | 0 | 0 | 2 | No, Yes |
| header_dll_characteristic_appcontainer | category | 0 | 0 | 2 | No, Yes |
| header_dll_characteristic_no_seh | category | 0 | 0 | 2 | No, Yes |
| first_seen | datetime64\[ns\] | 0 | 0 | 757997 | 2018-08-18 23:59:00, 2018-05-18 10:26:00, 2018-05-18 10:33:00, 2018-10-05 14:17… |
| byte_histogram_000 | float32 | 0 | 0 | 3.08573e+06 | 0.404, 0.4636, 0.1885, 0.3137, 0.4321, 0.3126, 0.4509, 0.4647, 0.1798, 0.134 |
| byte_histogram_001 | float32 | 0 | 0 | 2.72455e+06 | 0.0054, 0.0228, 0.0161, 0.0128, 0.0166, 0.0128, 0.0048, 0.0164, 0.0307, 0.0043 |
| byte_histogram_002 | float32 | 0 | 0 | 2.63684e+06 | 0.0055, 0.0146, 0.0112, 0.0039, 0.0085, 0.0039, 0.0195, 0.0085, 0.0041, 0.0114 |
| byte_histogram_003 | float32 | 0 | 0 | 2.55184e+06 | 0.0036, 0.0128, 0.002, 0.0078, 0.0056, 0.0039, 0.0055, 0.0055, 0.001, 0.0036 |
| byte_histogram_004 | float32 | 0 | 0 | 2.64721e+06 | 0.0032, 0.0102, 0.011, 0.0081, 0.0117, 0.0039, 0.0042, 0.0063, 0.0078, 0.0105 |
| byte_histogram_005 | float32 | 0 | 0 | 2.48546e+06 | 0.002, 0.0029, 0.002, 0.0039, 0.003, 0.0036, 0.0018, 0.0087, 0.0047, 0.001 |
| byte_histogram_006 | float32 | 0 | 0 | 2.55626e+06 | 0.0015, 0.0059, 0.002, 0.0031, 0.0087, 0.0039, 0.0092, 0.0013, 0.0095, 0.0087 |
| byte_histogram_007 | float32 | 0 | 0 | 2.47348e+06 | 0.0, 0.002, 0.0012, 0.001, 0.0025, 0.0051, 0.005, 0.0058, 0.0011, 0.0056 |
| byte_histogram_008 | float32 | 0 | 0 | 2.58921e+06 | 0.0039, 0.005, 0.0033, 0.0039, 0.002, 0.0092, 0.0077, 0.0042, 0.004, 0.0064 |
| byte_histogram_009 | float32 | 0 | 0 | 2.46352e+06 | 0.002, 0.0008, 0.0037, 0.001, 0.0015, 0.002, 0.0029, 0.0011, 0.0013, 0.0029 |
| byte_histogram_010 | float32 | 0 | 0 | 2.56459e+06 | 0.0017, 0.0065, 0.001, 0.002, 0.0023, 0.0134, 0.004, 0.0023, 0.0135, 0.004 |
| byte_histogram_011 | float32 | 0 | 0 | 2.44858e+06 | 0.001, 0.002, 0.0009, 0.0006, 0.0011, 0.0013, 0.0018, 0.0012, 0.0007, 0.0014 |
| byte_histogram_012 | float32 | 0 | 0 | 2.47745e+06 | 0.002, 0.0033, 0.0015, 0.0012, 0.0039, 0.0134, 0.0011, 0.0032, 0.001, 0.0033 |
| byte_histogram_013 | float32 | 0 | 0 | 2.44384e+06 | 0.002, 0.0026, 0.0011, 0.0022, 0.0024, 0.0023, 0.001, 0.0023, 0.0021, 0.0011 |
| byte_histogram_014 | float32 | 0 | 0 | 2.45146e+06 | 0.0007, 0.002, 0.003, 0.001, 0.0046, 0.0011, 0.0013, 0.0026, 0.0015, 0.0014 |
| byte_histogram_015 | float32 | 0 | 0 | 2.53368e+06 | 0.0, 0.0021, 0.0005, 0.0003, 0.0007, 0.001, 0.0115, 0.002, 0.0011, 0.0008 |
| byte_histogram_016 | float32 | 0 | 0 | 2.58036e+06 | 0.0264, 0.0041, 0.0029, 0.0039, 0.0146, 0.002, 0.0048, 0.0032, 0.0036, 0.0041 |
| byte_histogram_017 | float32 | 0 | 0 | 2.50345e+06 | 0.0, 0.008, 0.001, 0.0027, 0.0012, 0.0032, 0.004, 0.002, 0.0033, 0.0003 |
| byte_histogram_018 | float32 | 0 | 0 | 2.49141e+06 | 0.0, 0.0005, 0.001, 0.0056, 0.0071, 0.001, 0.0036, 0.0068, 0.002, 0.0019 |
| byte_histogram_019 | float32 | 0 | 0 | 2.48192e+06 | 0.0, 0.002, 0.0005, 0.0026, 0.0017, 0.0005, 0.001, 0.0007, 0.0013, 0.0015 |
| byte_histogram_020 | float32 | 0 | 0 | 2.43376e+06 | 0.0024, 0.0012, 0.0, 0.002, 0.0005, 0.001, 0.0017, 0.0037, 0.004, 0.0016 |
| byte_histogram_021 | float32 | 0 | 0 | 2.49054e+06 | 0.0, 0.0079, 0.001, 0.0012, 0.002, 0.004, 0.0017, 0.0038, 0.002, 0.0038 |
| byte_histogram_022 | float32 | 0 | 0 | 2.45473e+06 | 0.0, 0.0005, 0.002, 0.001, 0.0017, 0.0007, 0.0006, 0.0011, 0.0015, 0.0057 |
| byte_histogram_023 | float32 | 0 | 0 | 2.43812e+06 | 0.0, 0.001, 0.002, 0.0011, 0.0007, 0.0005, 0.001, 0.0014, 0.0018, 0.0003 |
| byte_histogram_024 | float32 | 0 | 0 | 2.41437e+06 | 0.002, 0.0021, 0.0015, 0.0013, 0.0017, 0.001, 0.0, 0.0016, 0.0007, 0.0026 |
| byte_histogram_025 | float32 | 0 | 0 | 2.4206e+06 | 0.0, 0.001, 0.0012, 0.0009, 0.0005, 0.0007, 0.0006, 0.002, 0.0011, 0.0003 |
| byte_histogram_026 | float32 | 0 | 0 | 2.41045e+06 | 0.0, 0.0007, 0.001, 0.0005, 0.0007, 0.0003, 0.0004, 0.0003, 0.0032, 0.0009 |
| byte_histogram_027 | float32 | 0 | 0 | 2.40796e+06 | 0.0, 0.001, 0.0005, 0.0005, 0.0003, 0.0007, 0.002, 0.0003, 0.0009, 0.0015 |
| byte_histogram_028 | float32 | 0 | 0 | 2.42566e+06 | 0.0, 0.0011, 0.002, 0.001, 0.0017, 0.003, 0.0022, 0.0013, 0.0016, 0.0005 |
| byte_histogram_029 | float32 | 0 | 0 | 2.42092e+06 | 0.0, 0.001, 0.0007, 0.0012, 0.0026, 0.0005, 0.0009, 0.0007, 0.0003, 0.0007 |
| byte_histogram_030 | float32 | 0 | 0 | 2.41629e+06 | 0.0, 0.0005, 0.0005, 0.0009, 0.0011, 0.0007, 0.001, 0.0008, 0.002, 0.0003 |
| byte_histogram_031 | float32 | 0 | 0 | 2.45416e+06 | 0.0005, 0.0004, 0.0006, 0.001, 0.002, 0.0007, 0.0004, 0.0, 0.0003, 0.0003 |
| byte_histogram_032 | float32 | 0 | 0 | 2.6454e+06 | 0.0041, 0.0087, 0.007, 0.0117, 0.0085, 0.0071, 0.0045, 0.0073, 0.0072, 0.0073 |
| byte_histogram_033 | float32 | 0 | 0 | 2.43897e+06 | 0.002, 0.001, 0.0009, 0.003, 0.0005, 0.0018, 0.0007, 0.0009, 0.0007, 0.0017 |
| byte_histogram_034 | float32 | 0 | 0 | 2.44496e+06 | 0.0, 0.001, 0.0003, 0.0005, 0.0003, 0.0007, 0.0028, 0.002, 0.0009, 0.0032 |
| byte_histogram_035 | float32 | 0 | 0 | 2.43285e+06 | 0.0, 0.001, 0.0003, 0.0014, 0.002, 0.0013, 0.0005, 0.0027, 0.0007, 0.0004 |
| byte_histogram_036 | float32 | 0 | 0 | 2.58992e+06 | 0.0051, 0.0006, 0.0008, 0.001, 0.0013, 0.0007, 0.0005, 0.002, 0.0023, 0.0046 |
| byte_histogram_037 | float32 | 0 | 0 | 2.4384e+06 | 0.0, 0.0021, 0.0007, 0.0011, 0.002, 0.001, 0.0006, 0.0039, 0.0005, 0.0034 |
| byte_histogram_038 | float32 | 0 | 0 | 2.40893e+06 | 0.0, 0.0005, 0.0005, 0.0009, 0.001, 0.0012, 0.0004, 0.0007, 0.0003, 0.002 |
| byte_histogram_039 | float32 | 0 | 0 | 2.39672e+06 | 0.0, 0.0004, 0.001, 0.0005, 0.0004, 0.0003, 0.0007, 0.0004, 0.0002, 0.0003 |

(2,263 more rows not shown)

</details>

### Target distribution

| is_malicious | count | pct |
|---|---|---|
| Yes | 2309301 | 51.72 |
| No | 2155921 | 48.28 |

### Numeric features

<details>
<summary>Show the table (2,303 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| byte_histogram_000 | 446522 | 0.219711 | 0.175432 | 8.36449e-06 | 0.999892 |
| byte_histogram_001 | 446522 | 0.0119878 | 0.0116552 | 6.67382e-07 | 0.775475 |
| byte_histogram_002 | 446522 | 0.0076586 | 0.00795567 | 3.31343e-07 | 0.68446 |
| byte_histogram_003 | 446522 | 0.0060227 | 0.00722867 | 0 | 0.409397 |
| byte_histogram_004 | 446522 | 0.00809639 | 0.00728942 | 0 | 0.565845 |
| byte_histogram_005 | 446522 | 0.00419161 | 0.00402068 | 0 | 0.725959 |
| byte_histogram_006 | 446522 | 0.00488742 | 0.00544803 | 0 | 0.354218 |
| byte_histogram_007 | 446522 | 0.00360303 | 0.00363508 | 0 | 0.497307 |
| byte_histogram_008 | 446522 | 0.00674827 | 0.00504853 | 0 | 0.486058 |
| byte_histogram_009 | 446522 | 0.00298758 | 0.00330778 | 0 | 0.55899 |
| byte_histogram_010 | 446522 | 0.00493212 | 0.00637907 | 0 | 0.280149 |
| byte_histogram_011 | 446522 | 0.00265792 | 0.00262996 | 1.96735e-07 | 0.453307 |
| byte_histogram_012 | 446522 | 0.0043639 | 0.00302939 | 0 | 0.463109 |
| byte_histogram_013 | 446522 | 0.00300134 | 0.00407246 | 0 | 0.977844 |
| byte_histogram_014 | 446522 | 0.00249 | 0.00315601 | 0 | 0.517382 |
| byte_histogram_015 | 446522 | 0.00485412 | 0.00580477 | 0 | 0.966276 |
| byte_histogram_016 | 446522 | 0.00618252 | 0.00653249 | 4.43297e-07 | 0.446927 |
| byte_histogram_017 | 446522 | 0.00303436 | 0.00340538 | 0 | 0.35977 |
| byte_histogram_018 | 446522 | 0.00254726 | 0.00288531 | 0 | 0.552867 |
| byte_histogram_019 | 446522 | 0.00242267 | 0.0038747 | 0 | 0.921088 |
| byte_histogram_020 | 446522 | 0.00312432 | 0.00312196 | 0 | 0.268234 |
| byte_histogram_021 | 446522 | 0.00336155 | 0.00347205 | 0 | 0.492166 |
| byte_histogram_022 | 446522 | 0.00225427 | 0.00288189 | 0 | 0.992658 |
| byte_histogram_023 | 446522 | 0.00206206 | 0.00234331 | 0 | 0.3025 |
| byte_histogram_024 | 446522 | 0.00286891 | 0.00223177 | 0 | 0.30824 |
| byte_histogram_025 | 446522 | 0.00193512 | 0.00216351 | 0 | 0.382803 |
| byte_histogram_026 | 446522 | 0.00181285 | 0.00254184 | 0 | 0.261249 |
| byte_histogram_027 | 446522 | 0.00193717 | 0.00251637 | 0 | 0.502672 |
| byte_histogram_028 | 446522 | 0.00247935 | 0.00211656 | 0 | 0.27549 |
| byte_histogram_029 | 446522 | 0.0018962 | 0.00200639 | 0 | 0.241118 |
| byte_histogram_030 | 446522 | 0.00187307 | 0.00245057 | 0 | 0.446227 |
| byte_histogram_031 | 446522 | 0.00207641 | 0.00228759 | 0 | 0.298361 |
| byte_histogram_032 | 446522 | 0.00894815 | 0.0164668 | 0 | 0.720245 |
| byte_histogram_033 | 446522 | 0.00199978 | 0.0024981 | 0 | 0.212859 |
| byte_histogram_034 | 446522 | 0.00222916 | 0.00328184 | 0 | 0.380229 |
| byte_histogram_035 | 446522 | 0.00198429 | 0.00284281 | 0 | 0.367707 |
| byte_histogram_036 | 446522 | 0.00607677 | 0.00780798 | 0 | 0.868717 |
| byte_histogram_037 | 446522 | 0.00228513 | 0.00240127 | 0 | 0.53803 |
| byte_histogram_038 | 446522 | 0.00178942 | 0.00214672 | 0 | 0.329748 |
| byte_histogram_039 | 446522 | 0.00173077 | 0.00234944 | 0 | 0.278065 |
| byte_histogram_040 | 446522 | 0.00327769 | 0.00343044 | 0 | 0.297014 |
| byte_histogram_041 | 446522 | 0.00182198 | 0.00228318 | 0 | 0.61888 |
| byte_histogram_042 | 446522 | 0.00210708 | 0.00243378 | 0 | 0.495963 |
| byte_histogram_043 | 446522 | 0.00238738 | 0.00259744 | 0 | 0.420264 |
| byte_histogram_044 | 446522 | 0.00243918 | 0.00253674 | 0 | 0.14449 |
| byte_histogram_045 | 446522 | 0.0021732 | 0.00268948 | 0 | 0.999476 |
| byte_histogram_046 | 446522 | 0.00390766 | 0.0243303 | 0 | 0.996989 |
| byte_histogram_047 | 446522 | 0.00208284 | 0.00391334 | 0 | 0.380115 |
| byte_histogram_048 | 446522 | 0.00577118 | 0.0124461 | 0 | 0.704106 |
| byte_histogram_049 | 446522 | 0.00333197 | 0.0038523 | 0 | 0.476166 |
| byte_histogram_050 | 446522 | 0.00314796 | 0.00520438 | 0 | 0.483909 |
| byte_histogram_051 | 446522 | 0.00452935 | 0.00453793 | 0 | 0.665889 |
| byte_histogram_052 | 446522 | 0.00319826 | 0.00488818 | 0 | 0.347188 |
| byte_histogram_053 | 446522 | 0.00277044 | 0.00332204 | 0 | 0.527386 |
| byte_histogram_054 | 446522 | 0.00272486 | 0.00502502 | 0 | 0.560616 |
| byte_histogram_055 | 446522 | 0.00246821 | 0.00332788 | 0 | 0.468074 |
| byte_histogram_056 | 446522 | 0.00336638 | 0.00516471 | 0 | 0.247381 |
| byte_histogram_057 | 446522 | 0.00293042 | 0.00299949 | 0 | 0.276657 |
| byte_histogram_058 | 446522 | 0.00238575 | 0.00269821 | 0 | 0.932049 |
| byte_histogram_059 | 446522 | 0.00287553 | 0.00257582 | 0 | 0.457879 |

(2,243 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (51 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| first_seen | 1 | 2018-08-18 23:59:00 | 49 | 0.01 |
| first_seen | 2 | 2018-05-18 10:26:00 | 48 | 0.01 |
| first_seen | 3 | 2018-05-18 10:33:00 | 41 | 0.01 |
| first_seen | 4 | 2018-10-05 14:17:00 | 40 | 0.01 |
| first_seen | 5 | 2018-08-18 23:58:00 | 38 | 0.01 |
| general_has_debug | 1 | 0.0 | 294599 | 65.98 |
| general_has_debug | 2 | 1.0 | 151923 | 34.02 |
| general_has_relocations | 1 | 0.0 | 226646 | 50.76 |
| general_has_relocations | 2 | 1.0 | 219876 | 49.24 |
| general_has_resources | 1 | 1.0 | 378447 | 84.75 |
| general_has_resources | 2 | 0.0 | 68075 | 15.25 |
| general_has_signature | 1 | 0.0 | 362128 | 81.1 |
| general_has_signature | 2 | 1.0 | 84394 | 18.9 |
| general_has_tls | 1 | 0.0 | 368731 | 82.58 |
| general_has_tls | 2 | 1.0 | 77791 | 17.42 |
| header_characteristic_32bit_machine | 1 | Yes | 394422 | 88.33 |
| header_characteristic_32bit_machine | 2 | No | 52100 | 11.67 |
| header_characteristic_bytes_reversed_hi | 1 | No | 401002 | 89.81 |
| header_characteristic_bytes_reversed_hi | 2 | Yes | 45520 | 10.19 |
| header_characteristic_dll | 1 | No | 347618 | 77.85 |
| header_characteristic_dll | 2 | Yes | 98904 | 22.15 |
| header_characteristic_line_nums_stripped | 1 | Yes | 247520 | 55.43 |
| header_characteristic_line_nums_stripped | 2 | No | 199002 | 44.57 |
| header_characteristic_removable_run_from_swap | 1 | No | 443957 | 99.43 |
| header_characteristic_removable_run_from_swap | 2 | Yes | 2565 | 0.57 |
| header_coff_machine | 1 | I386 | 413426 | 92.59 |
| header_coff_machine | 2 | AMD64 | 32169 | 7.2 |
| header_coff_machine | 3 | ARMNT | 361 | 0.08 |
| header_coff_machine | 4 | ARM / unnamed | 205 | 0.05 |
| header_coff_machine | 5 | IA64 | 173 | 0.04 |
| header_dll_characteristic_appcontainer | 1 | No | 445738 | 99.82 |
| header_dll_characteristic_appcontainer | 2 | Yes | 784 | 0.18 |
| header_dll_characteristic_force_integrity | 1 | No | 445781 | 99.83 |
| header_dll_characteristic_force_integrity | 2 | Yes | 741 | 0.17 |
| header_dll_characteristic_guard_cf | 1 | No | 438154 | 98.13 |
| header_dll_characteristic_guard_cf | 2 | Yes | 8368 | 1.87 |
| header_dll_characteristic_no_bind | 1 | No | 443578 | 99.34 |
| header_dll_characteristic_no_bind | 2 | Yes | 2944 | 0.66 |
| header_dll_characteristic_no_seh | 1 | No | 362183 | 81.11 |
| header_dll_characteristic_no_seh | 2 | Yes | 84339 | 18.89 |
| header_optional_magic | 1 | PE32 | 414081 | 92.73 |
| header_optional_magic | 2 | PE32_PLUS | 32402 | 7.26 |
| header_optional_magic | 3 | &lt;NA> | 39 | 0.01 |
| header_optional_magic | 4 | unnamed | 0 | 0 |
| header_optional_subsystem | 1 | WINDOWS_GUI / XBOX | 368960 | 82.63 |
| header_optional_subsystem | 2 | WINDOWS_CUI | 70839 | 15.86 |
| header_optional_subsystem | 3 | NATIVE | 2943 | 0.66 |
| header_optional_subsystem | 4 | EFI_BOOT_SERVICE_DRIVER | 2173 | 0.49 |
| header_optional_subsystem | 5 | UNKNOWN | 1033 | 0.23 |
| is_malicious | 1 | Yes | 230813 | 51.69 |
| is_malicious | 2 | No | 215709 | 48.31 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a27e6d-04ab-7a95-8284-ae72c4854931 |
| checksum | v2:c980c786b1346a190920a992b6f3da2244e3c4f2300cba6400eefc3ad3732a07 |
| built_at | 2026-12-16T10:46:03+00:00 |
| path | sorel_malicious_pe_1m/01a27e6d-04ab-7a95-8284-ae72c4854931 |
| data_foundry_version | 0.0.5 |
| git_sha | b646d5b9bf018570046122e6ffba031be29608fa |
| libraries | {'python': '3.13.15', 'pandas': '2.3.3', 'numpy': '2.5.5', 'pyarrow': '24.0.0', 'scikit-learn': '1.7.2', 'polars': '2.2.0'} |
