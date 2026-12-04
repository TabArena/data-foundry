---
report_format: data-foundry-report-v2
unique_name: sorel_malicious_pe
container_format: 2
checksum: v2:c046718d95e68d1bc9892052490bd67ed6dedfc84115f8069b524b9147d85a56
build: null
build_stale: false
data:
  n_rows: 1251351
  n_features: 2322
  dtypes:
    category: 9
    datetime64[ns]: 1
    float32: 2313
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
    are the fewest the protocol takes. The gap: a file''s label rests on antivirus
    detections that come in over weeks to months after its first sighting, so a detector
    refit at a window''s start does not yet hold the labels of the newest files. The
    release gives no label date and no delay (meta.db holds only the first-seen time;
    the paper and README say only that the labels combine internal information with
    static rules, and the detection count is "at the time of collection"), so the
    delay is inferred: a vendor study cited by Miller et al. (2016) found 66% of malware
    detected within a day, 72% within a week and 93% within a month, so 7% of it is
    still undetected after 30 days; many studies wait four weeks for VirusTotal labels
    to settle (Zhu et al., 2020, who find flips beyond that); here a malicious label
    needs five or more vendors, which takes longer than the first detection; and EMBER2024,
    the same task with the same five-engine rule, labels a file from detections pulled
    90 days or more after its first submission (ember2024_malware_detection uses a
    13-week gap for it). With 90 days every window still trains on more than half
    of the files: the train sides hold 677,516, 776,948 and 882,220 files (54.1%,
    62.1% and 70.5% of 1,251,351); a 120-day gap would leave the oldest 45.0%. Without
    the gap the newest training files have labels a refit could not hold (at equal
    training size, training up to the window''s start instead of 30 days before it
    added 0.00006 to 0.0007 ROC AUC); every label is final in the release (December
    2020), which does not make them known at a window''s start. The files of the 90
    days before each window (279,665 to 308,103) are in no train side of that window;
    the oldest window''s are the autumn months of the fivefold rise in volume, so
    its train side is 63.2% malicious against 54.2% without the gap (the newest 55.7%).
    Each test window keeps all of its 77,057 to 99,209 sampled files and each train
    side all of its files: no side exceeds the row budget (1M train, 500k test), so
    the dataset ships whole.'
  n_train:
    min: 677516
    max: 882220
  n_test:
    min: 77057
    max: 99209
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_rows_unused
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

# sorel_malicious_pe

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `is_malicious`, scored with `partial_roc_auc` on temporal splits by `first_seen`. 1,251,351 rows and 2,322 features. Source: Other (2020).

Not built yet. The current definition gives checksum `v2:c046718d95e68d1bc9892052490bd67ed6dedfc84115f8069b524b9147d85a56`.

## In brief

**Question.** Is a Windows program file malicious, judged from its contents alone when a security vendor's telemetry first sees it?

**Use case.** A security vendor's static detector scores each Windows program the first time it meets it, without running it, and blocks or quarantines the ones it calls malicious at a low false-alarm rate; the model is refit on newer files as malware changes (SOREL-20M, Sec. 1), for example every month.

**One row.** One Windows program file (PE) first seen in ReversingLabs' telemetry between 1 January 2017 and 11 April 2019, from the SOREL-20M release of Sophos and ReversingLabs: a fixed sixteenth of its files, those whose SHA-256 begins with 0.

**Predicted.** Whether Sophos labels the file malicious. In the release every malicious file has five or more antivirus detections and every benign one at most one, so files with two to four were left out; the labels were final at the release in December 2020, 20 months or more after each file was first seen.

**Known at prediction time.** The EMBER (version 2) features computed from the file's bytes: byte and byte-entropy histograms, string statistics, file and header fields, sections, imported and exported names folded into hashed bins, data directories; and the time it was first seen.

**What the test data stands for.** Each test window is 30 days of the release's test period (12 January to 11 April 2019), and each trains on the files first seen 90 days or more before the window starts, whose labels a detector refit then would hold: about the time antivirus detections take to settle (677,516 to 882,220 files, 54% to 71%).

**Our changes to the source.** We use a fixed sixteenth of the files and test on three 30-day windows that together are the release's test set, each training on the files first seen 90 days or more before it (the release's split has no gap); the hashed machine, subsystem and PE type are turned back into their names.

> **Use case fit: approximate (a stand-in with a known gap).** The features come from the file alone and exist when it is first seen, as for a deployed detector. The hour and weekday of that sighting carry ReversingLabs' feed rhythm (alone ROC AUC 0.61 to 0.63), known at arrival. But the labels follow Sophos's unpublished rules and leave out files with two to four detections, so the test holds only clear cases, and the malicious share follows the release's sampling.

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
We download the release's index `meta.db` (3.8 GB) and the EMBER feature LMDB `ember_features/data.mdb` (76.9 GB) from Sophos's public S3 bucket; no credentials are needed. The LMDB is downloaded whole: its pages lie in the order the entries were written, so the vectors of a sample are spread over the whole file. Not needed: the 515 GB `pe_metadata` LMDB, the 8 TB of malware binaries and the 172 GB `lightGBM-features` arrays (the same values without the SHA-256 or the time). `_prepare_raw_files` then reads the sampled vectors (4 to 40 minutes).

D=local-data-warehouse/sorel_malicious_pe && mkdir -p $D/ember_features && cd $D
aws s3 cp --no-sign-request s3://sorel-20m/09-DEC-2020/processed-data/meta.db .
aws s3 cp --no-sign-request s3://sorel-20m/09-DEC-2020/processed-data/ember_features/data.mdb ember_features/
# or over https: https://sorel-20m.s3.amazonaws.com/09-DEC-2020/processed-data/meta.db (and .../ember_features/data.mdb)
# S3 ETags (MD5 of the 8 MiB parts): meta.db f1a8b94f82855126f1fc75491abb7d79-452, data.mdb d85369833ea82488bc98c1daa8fefc56-9164
```

On first use, `_prepare_raw_files` writes `ember_v2_vectors_sha256_0.parquet`, `release_counts.json` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/sorel_malicious_pe   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/sorel_malicious_pe   # also saves the container and records its UUID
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
| rows x columns | 1,251,351 x 2,323 |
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
| reason | A detector is judged where it operates, at very low false positive rates: the paper names the dataset's purpose as performance 'at lower false positive rates (1 in 1000 or below)', which its size 'now allows us to evaluate with confidence' (arXiv 2012.07634, Sec. 1), so the score is the ROC AUC up to a 0.1% false positive rate, the end of that range (MET-7: a range of thresholds is scored threshold-free), in McClish's standardised form (a random ranking 0.5, a perfect one 1; `roc_auc_score(max_fpr=1e-3)`). The paper shows ROC curves of its baselines (Figs. 4 to 6; the release's plot.py labels each with its mean ROC AUC and reads the true positive rate at false positive rates of 1e-5 to 1e-1), several criteria side by side, none named as the one that decides (MET-5), so the metric is declared from context. Under the full ROC AUC four non-linear families score 0.997 to 0.999 and are ranked on the third decimal; up to 0.1% they spread from 0.942 to 0.979 (linear 0.571; mean of the 3 windows, 2026-12-01), and the low-rate region is scored by no other metric of the collection at this bound (MET-10). About 54 to 65 false positives bound the region in each window; resampling the benign test files keeps the five families' order except for one pair 0.003 to 0.004 apart (curator's choice, 2026-12-04). |
| params | {'max_fpr': 0.001} |

<details>
<summary>Feature types: 9 categorical, 0 string, 1 datetime</summary>

- categorical (9): `header_coff_machine`, `header_optional_subsystem`, `header_optional_magic`, `general_has_debug`, `general_has_relocations`, `general_has_resources`, `general_has_signature`, `general_has_tls`, `is_malicious`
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

The first 5 of 1,251,351 rows of the final frame (the oldest rows: the frame is sorted by `first_seen`); 12 of 2,323 columns, the target first. Cells are cut at 40 characters.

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
- Rows: a fixed sixteenth of the release, the files whose SHA-256 begins with 0 (the sample, below). Files without a feature vector (335,120 of the release's 19,724,997, 3.0% of the benign and 0.4% of the malicious files; EMBER could not process them, the repository's `shas_missing_ember_features.json`) are not in the LMDB and not rows: no task row without the input (USE-7), as in the authors' splits, whose Table 1 counts (12,699,013 / 2,495,801 / 4,195,063 files) we match exactly. The paper's text gives 2,495,822 and 4,195,042, 21 files apart; its table adds up to our counts.
- The sample: before the split, `_prepare_raw_files` keeps a fixed sixteenth of the release: the files whose SHA-256 begins with 0 (the hash of the file's bytes), 1,251,351 of the 19,389,877 files with a feature vector. The hash is independent of the file, but the release's benign files of July-August 2017 and June-July 2018 came in batches favouring low SHA-256 values, so this prefix holds about 40,000 more benign training files than the average prefix: 48.9% malicious against 50.5% for the release. The test windows are unaffected (benign ratio to the other prefixes 1.00 to 1.08). A sixteenth keeps the 2,381 float32 values per file at 12 GB in memory (the whole release would take 185 GB). With the 90-day gap (splits comment) every train side (677,516 to 882,220 files) and every test window (77,057 to 99,209) is under the row budget (1M train, 500k test), so the dataset ships whole, without a `_1m` version (it was `sorel_20m_malicious_pe_1m` while the train sides reached every earlier file, up to 1,161,885). The files first seen from 13 December 2018 to 12 January 2019 (103,399) fall in the gap of every window and are in no split.
- Out, as known only after the first sighting or taken from the label (LEAK-10): `rl_ls_const_positives`, the number of antivirus vendors detecting the file in ReversingLabs' telemetry ("at the time of collection", abstract), and the 11 behaviour tags (token counts parsed from the vendors' detection names). The count splits the labels without overlap: benign 0 or 1, malicious 5 or more, no file with 2 to 4 (decision below). Out too: `sha256` (an identifier, CLEAN-3) and `rl_fs_t` (now the date `first_seen`).
- Repair (CLEAN-12): EMBER v2 hashes the machine, the subsystem and the PE type (magic) into 10 bins each, one entry of +1 or -1 per file. We turn each back into the names that hash to the file's bin and sign: the names LIEF 0.9.0 gives these fields (LIEF is the parser of EMBER v2), with ARM64 and "unnamed" for a code LIEF does not name, joined by " / " where names share one ("AMD64 / ARM64", "WINDOWS_GUI / XBOX"); missing for the 119 files LIEF could not parse (35 benign, 84 malicious; all three fields hashed the empty string). The 30 hashed columns leave.
- Note: the other hashed blocks (the header and DLL characteristics, the section sizes, entropies and virtual sizes by section name, the entry section's name and properties, the imported libraries and functions, the exports) and the byte, byte-entropy and character histograms ship as plain numeric columns, as the authors vectorise them. Only the malicious binaries are released ("Benign files are excluded due to potential intellectual property concerns", Sec. 5, footnote 3), so this vector is the only representation of every file, and the field's detectors (the authors' LightGBM and neural network) read it as columns. They are no spectrum (CLEAN-26): no axis of a physical measurement and no field default to process them by. ember2024_malware_detection ships its version 3 vector the same way.
- Dtypes (CLEAN-14): categorical for the decoded machine, subsystem and PE type and for the five yes/no flags (`general_has_debug`, `_relocations`, `_resources`, `_signature`, `_tls`; 0 or 1 only); the first sighting a date; numbers for the rest, float32 as the authors' vector (integers above 2^24, such as sizes, are rounded there). `header_coff_timestamp` stays a number: the compile time the file states, which a file can fake. Its 0 (1.83% of the files) and its dates after the first sighting (2.6%) are what the file states and stay as they are.
- We drop 33 hashed bins that are 0 in every sampled file (CLEAN-5): no name of these files hashes into them (one of the header characteristics, three of the DLL characteristics, six of the entry section's name and 23 of its properties).
- Note: `first_seen` stays a feature, as in ember2024_malware_detection: the time of arrival is known when the file arrives. Its hour and weekday alone separate the classes at ROC AUC 0.60 to 0.63 (malicious and benign files reach the telemetry at different hours); with the vector they add -0.00001 to 0.0008 ROC AUC and 0.1 to 0.4 points of the true positive rate at a 1% false positive rate (200,000 files, untuned LightGBM, 3 windows).
- Exact copies of the vector are kept: 155 files (0.012%) share 58 vectors, none with both labels, and 0, 2 and 1 test files of the three windows have a copy among the earlier files. They are distinct files the vector cannot tell apart (LEAK-19, as hiva_agnostic and ember2024_malware_detection), too few to matter.
- Near copies across the windows are natural look-alikes and kept (LEAK-42, SPLIT-13): malware comes in families of near-identical variants the release does not label, and a detector refit on earlier files meets new variants of families it was trained on, which the temporal split tests. A near copy is a test file whose nearest file in the window's training side lies within distance 0.5 (standardised vector, the 8 categoricals one-hot, the first sighting left out; below 0.5 the nearest file's label agrees in 99.8% of cases in every window, beyond that less, against a typical nearest distance of 5.2 to 5.5). 20.0%, 20.8% and 21.3% of the test files of the three windows (newest first) have one (18.3-18.6% of the benign, 23.8-26.3% of the malicious files), with the same label in 99.8% of cases. Untuned LightGBM scores 0.9968, 0.9971 and 0.9974 ROC AUC on all test files and 0.9961, 0.9966 and 0.9968 without them; the partial ROC AUC up to 0.1% moves from 0.933, 0.942 and 0.950 to 0.934, 0.938 and 0.943. The other families lose 0.0003 to 0.0015 ROC AUC and 0.005 to 0.018 partial ROC AUC, and the order of five families is the same with and without them in every window under both metrics. At a looser distance of 3 (agreement 99.2-99.4%) the share is 40%. The share counts look-alikes in the training sample only; the near-copy distance is ours, as the release has no family label or similarity hash. Cf. ember2024_malware_detection (near copies kept with their share) and naticusdroid_android_permissions_dataset (retired: siblings on both sides of a random split).
- Anomaly: the share of malicious files follows the release's collection, not what a detector meets: 74-93% of the files a month from March 2017 to May 2018 (23-29% in January and February 2017), 55% in June and July 2018 and 26-40% from September 2018 on, when the weekly count rose from about 80,000 to 400,000 files. The paper does not say how the files were selected.
- Anomaly: how the labels were set is not published ("a combination of non-public, internal information as well as a number of static rules and analyses", README FAQ). On the data they agree with a threshold on the detection count, and the files of two to four detections are missing, so the test holds clear cases only, as in EMBER and EMBER2024 (USE-5: kept, fit approximate).
- Note: `ember2024_malware_detection` is the same task (static detection of Windows PE files) from another source, and no duplicate (PROV-4, PROV-7): VirusTotal files of 2023-2024 labelled by public engine counts, balanced per week, with the EMBER version 3 vector (2,568 values); here Sophos and ReversingLabs telemetry files of 2017-2019, labelled by Sophos, with the version 2 vector (2,381 values). The task's conventions are shared: the target `is_malicious` (No/Yes), the first sighting as the prediction point and the time column, and three monthly test windows after a gap of about the label delay (13 weeks there, the authors' 90-day label pull; 90 days here). They differ where the curator chose for EMBER2024 (2026-12-02): its windows are spread over August to December 2024 and it is scored by the partial ROC AUC up to a 0.5% false positive rate; here the windows are the release's test set and the metric the partial ROC AUC up to a 0.1% false positive rate, the end of the range the SOREL-20M paper names. Both enter (principles.md, Tensions: same task, another source; Lennart, 2026-11-08).

## Splits

Expanding-window temporal splits: 3 test window(s) of 30 days, starting at 2019-03-13 07:54:00, 2019-02-11 07:54:00, 2019-01-12 07:54:00, newest first; train is all earlier data up to a gap of 90 days. The test windows by `first_seen`, as listed: 2019-03-13 to 2019-04-11 (89,466 test, 882,220 train rows); 2019-02-11 to 2019-03-13 (77,057 test, 776,948 train rows); 2019-01-12 to 2019-02-11 (99,209 test, 677,516 train rows).

We test on three 30-day windows that together are the release's test set (files first seen from 12 January 2019, 07:54 UTC, the split time of the release's config.py, to 11 April 2019), newest first: from 13 March, 11 February and 12 January, each training on every file first seen 90 days or more before the window starts (to 13 December, 13 November and 14 October 2018). The length: the release has one test set of 88 days after a validation set of 43 days and names no refit cadence; 30-day windows are a monthly refit of the detector, and three windows are the fewest the protocol takes. The gap: a file's label rests on antivirus detections that come in over weeks to months after its first sighting, so a detector refit at a window's start does not yet hold the labels of the newest files. The release gives no label date and no delay (meta.db holds only the first-seen time; the paper and README say only that the labels combine internal information with static rules, and the detection count is "at the time of collection"), so the delay is inferred: a vendor study cited by Miller et al. (2016) found 66% of malware detected within a day, 72% within a week and 93% within a month, so 7% of it is still undetected after 30 days; many studies wait four weeks for VirusTotal labels to settle (Zhu et al., 2020, who find flips beyond that); here a malicious label needs five or more vendors, which takes longer than the first detection; and EMBER2024, the same task with the same five-engine rule, labels a file from detections pulled 90 days or more after its first submission (ember2024_malware_detection uses a 13-week gap for it). With 90 days every window still trains on more than half of the files: the train sides hold 677,516, 776,948 and 882,220 files (54.1%, 62.1% and 70.5% of 1,251,351); a 120-day gap would leave the oldest 45.0%. Without the gap the newest training files have labels a refit could not hold (at equal training size, training up to the window's start instead of 30 days before it added 0.00006 to 0.0007 ROC AUC); every label is final in the release (December 2020), which does not make them known at a window's start. The files of the 90 days before each window (279,665 to 308,103) are in no train side of that window; the oldest window's are the autumn months of the fivefold rise in volume, so its train side is 63.2% malicious against 54.2% without the gap (the newest 55.7%). Each test window keeps all of its 77,057 to 99,209 sampled files and each train side all of its files: no side exceeds the row budget (1M train, 500k test), so the dataset ships whole.

3 repeat(s) x 1 fold(s) with seed 4267; train 677,516 to 882,220 rows, test 77,057 to 99,209 rows. Prediction horizon: 30 days. Gap between train and test: 90 days.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 882220 | 89466 | 2017-01-01 00:01:00 | 2018-12-13 07:53:00 | 2019-03-13 07:55:00 | 2019-04-11 03:59:00 |
| 1 | 0 | 776948 | 77057 | 2017-01-01 00:01:00 | 2018-11-13 07:53:00 | 2019-02-11 07:55:00 | 2019-03-13 07:48:00 |
| 2 | 0 | 677516 | 99209 | 2017-01-01 00:01:00 | 2018-10-14 07:53:00 | 2019-01-12 07:55:00 | 2019-02-11 07:53:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows sorel_malicious_pe`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Mar 2019 - Apr 2019 | 89466 | 0.705 | Yes 27.3% (about 24,415) | Yes 55.0% (about 484,824) | 0.599 | header_coff_timestamp (0.60), header_optional_major_linker_version (0.18), head… | 1357: general_n_symbols, header_characteristics_hash_6, header_characteristics_… | 0 |
| 1 | Feb 2019 - Mar 2019 | 77057 | 0.621 | Yes 29.7% (about 22,882) | Yes 58.6% (about 455,525) | 0.575 | header_coff_timestamp (0.57), header_optional_major_linker_version (0.18), gene… | 1357: general_n_symbols, header_characteristics_hash_2, header_characteristics_… | 0 |
| 2 | Jan 2019 - Feb 2019 | 99209 | 0.541 | Yes 38.5% (about 38,156) | Yes 63.2% (about 428,088) | 0.504 | header_coff_timestamp (0.50), header_optional_major_linker_version (0.19), gene… | 1352: general_n_symbols, header_characteristics_hash_2, header_characteristics_… | 0 |

## Decisions

### 1. The label is a threshold on the vendor detections, which leave

`rl_ls_const_positives`, the number of antivirus vendors detecting a file in ReversingLabs' telemetry 'at the time of collection' (abstract), splits the labels without overlap in all 19,724,997 files of `meta.db`: benign files have 0 or 1 detections, malicious ones 5 to 28, and no file has 2 to 4. The count and the 11 behaviour tags parsed from the detection names are set after the file's first sighting and define its label, so they leave (LEAK-10); the left-out grey zone makes the test hold clear cases only.

| detections | benign | malicious |
|---|---|---|
| 0 | 5318591 | 0 |
| 1 | 4443586 | 0 |
| 2-4 | 0 | 0 |
| 5-9 | 0 | 470997 |
| 10-19 | 0 | 1169580 |
| 20-28 | 0 | 8322243 |

### 2. The hashed machine, subsystem and PE type decoded into names

EMBER v2 hashes each of the three one-name header fields into 10 bins with one entry of +1 or -1 per file; the names that give the file's bin and sign (LIEF 0.9.0's, with ARM64 and 'unnamed') replace the 30 columns, joined by ' / ' where names share one. Counts in the shipped frame.

| column | name | files |
|---|---|---|
| header_coff_machine | I386 | 1152663 |
| header_coff_machine | AMD64 / ARM64 | 93724 |
| header_coff_machine | ARMNT | 2125 |
| header_coff_machine | IA64 | 1685 |
| header_coff_machine | ARM / unnamed | 561 |
| header_coff_machine | M32R / RISCV32 / THUMB | 351 |
| header_coff_machine | (no PE header parsed) | 119 |
| header_coff_machine | R4000 | 73 |
| header_coff_machine | MIPSFPU16 / SH3 | 34 |
| header_coff_machine | UNKNOWN / POWERPC | 11 |
| header_coff_machine | MIPSFPU / SH4 / SH5 | 5 |
| header_optional_subsystem | WINDOWS_GUI / XBOX | 1019406 |
| header_optional_subsystem | WINDOWS_CUI | 212172 |
| header_optional_subsystem | NATIVE | 9567 |
| header_optional_subsystem | EFI_BOOT_SERVICE_DRIVER | 5787 |
| header_optional_subsystem | UNKNOWN | 2717 |
| header_optional_subsystem | POSIX_CUI / WINDOWS_CE_GUI | 850 |
| header_optional_subsystem | NATIVE_WINDOWS / EFI_RUNTIME_DRIVER | 442 |
| header_optional_subsystem | EFI_APPLICATION | 208 |
| header_optional_subsystem | (no PE header parsed) | 119 |
| header_optional_subsystem | WINDOWS_BOOT_APPLICATION | 69 |
| header_optional_subsystem | unnamed | 14 |
| header_optional_magic | PE32 | 1155668 |
| header_optional_magic | PE32_PLUS | 95563 |
| header_optional_magic | (no PE header parsed) | 119 |
| header_optional_magic | unnamed | 1 |

## Bundle checks

0 error(s), 0 warning(s), 4 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 2,906,888,373 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 2,906,888,373 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_rows_unused`: 103,399 row(s) (8.3%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 621 feature(s) mostly one value whose other values become much rarer or more common in a test window: `header_dll_characteristics_hash_0` (r0f0 1.53% of the train rows other than 0.0, 3.93% of the test rows); `header_dll_characteristics_hash_4` (r0f0 0.15% of the train rows other than 0.0, 0.23% of the test rows); `header_dll_characteristics_hash_5` (r0f0 0.80% of the train rows other than 0.0, 0.11% of the test rows); `section_size_hash_01` (r0f0 0.13% of the train rows other than 0.0, 0.06% of the test rows); `section_size_hash_02` (r0f0 5.25% of the train rows other than 0.0, 8.42% of the test rows); and 616 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `dataset_missing_value_sentinel`: the -1 values are signed counts of EMBER's hashing trick (FeatureHasher alternate_sign: user32.dll hashes to imports_library_hash_030 with sign -1), not a missing code; the same holds for LOCAL_SYMS_STRIPPED in header_characteristics_hash_4, the "." opening most section names in section_entry_name_hash_03 and MEM_EXECUTE in section_entry_props_hash_13 (Andrej, 2026-12-04)

## Data checks

### Feature summary

<details>
<summary>Show the table (2,323 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| header_coff_machine | category | 119 | 0.01 | 10 | I386, AMD64 / ARM64, ARMNT, IA64, ARM / unnamed, M32R / RISCV32 / THUMB, MIPSFP… |
| header_optional_subsystem | category | 119 | 0.01 | 10 | WINDOWS_GUI / XBOX, WINDOWS_CUI, NATIVE, EFI_BOOT_SERVICE_DRIVER, UNKNOWN, POSI… |
| header_optional_magic | category | 119 | 0.01 | 3 | PE32, PE32_PLUS, unnamed |
| is_malicious | category | 0 | 0 | 2 | No, Yes |
| general_has_debug | category | 0 | 0 | 2 | 0.0, 1.0 |
| general_has_relocations | category | 0 | 0 | 2 | 1.0, 0.0 |
| general_has_resources | category | 0 | 0 | 2 | 1.0, 0.0 |
| general_has_signature | category | 0 | 0 | 2 | 0.0, 1.0 |
| general_has_tls | category | 0 | 0 | 2 | 0.0, 1.0 |
| first_seen | datetime64\[ns\] | 0 | 0 | 487334 | 2018-09-28 17:22:00, 2018-05-18 10:26:00, 2018-09-28 17:24:00, 2018-09-28 17:19… |
| byte_histogram_000 | float32 | 0 | 0 | 996384 | 0.4636, 0.404, 0.4639, 0.134, 0.1885, 0.3137, 0.4647, 0.1798, 0.3137, 0.4509 |
| byte_histogram_001 | float32 | 0 | 0 | 901048 | 0.0228, 0.0054, 0.0141, 0.0161, 0.0048, 0.0128, 0.0307, 0.0164, 0.0059, 0.0128 |
| byte_histogram_002 | float32 | 0 | 0 | 880627 | 0.0146, 0.0055, 0.0114, 0.0112, 0.0039, 0.0085, 0.0039, 0.0121, 0.0195, 0.0085 |
| byte_histogram_003 | float32 | 0 | 0 | 860932 | 0.0128, 0.0036, 0.002, 0.0078, 0.0128, 0.0056, 0.0039, 0.0055, 0.0036, 0.0036 |
| byte_histogram_004 | float32 | 0 | 0 | 882266 | 0.0102, 0.0032, 0.0104, 0.0081, 0.0117, 0.0039, 0.011, 0.0063, 0.0111, 0.0042 |
| byte_histogram_005 | float32 | 0 | 0 | 843244 | 0.0029, 0.002, 0.002, 0.0056, 0.0039, 0.003, 0.001, 0.0047, 0.0087, 0.0 |
| byte_histogram_006 | float32 | 0 | 0 | 858792 | 0.0059, 0.0015, 0.0074, 0.002, 0.0031, 0.0039, 0.0087, 0.0092, 0.0013, 0.0089 |
| byte_histogram_007 | float32 | 0 | 0 | 838265 | 0.002, 0.0, 0.0012, 0.0037, 0.0025, 0.001, 0.0051, 0.0036, 0.0051, 0.0058 |
| byte_histogram_008 | float32 | 0 | 0 | 868952 | 0.0033, 0.0035, 0.0039, 0.005, 0.0104, 0.002, 0.0039, 0.0092, 0.0059, 0.0042 |
| byte_histogram_009 | float32 | 0 | 0 | 831639 | 0.002, 0.0008, 0.001, 0.0037, 0.0015, 0.0049, 0.002, 0.0013, 0.0005, 0.0029 |
| byte_histogram_010 | float32 | 0 | 0 | 860467 | 0.0065, 0.0017, 0.0035, 0.001, 0.0023, 0.002, 0.0023, 0.0134, 0.004, 0.0135 |
| byte_histogram_011 | float32 | 0 | 0 | 828237 | 0.0011, 0.001, 0.002, 0.0006, 0.0009, 0.0013, 0.0045, 0.0012, 0.0018, 0.0007 |
| byte_histogram_012 | float32 | 0 | 0 | 843625 | 0.0015, 0.002, 0.0033, 0.0014, 0.0012, 0.0066, 0.0134, 0.0039, 0.0011, 0.0013 |
| byte_histogram_013 | float32 | 0 | 0 | 829152 | 0.0011, 0.002, 0.0026, 0.0024, 0.0022, 0.0023, 0.0038, 0.001, 0.0021, 0.0023 |
| byte_histogram_014 | float32 | 0 | 0 | 826999 | 0.003, 0.0007, 0.002, 0.001, 0.0033, 0.0011, 0.0015, 0.0046, 0.0013, 0.0031 |
| byte_histogram_015 | float32 | 0 | 0 | 853094 | 0.0003, 0.0, 0.0021, 0.0005, 0.0008, 0.001, 0.0087, 0.0115, 0.0007, 0.0011 |
| byte_histogram_016 | float32 | 0 | 0 | 867438 | 0.0041, 0.0264, 0.0029, 0.0115, 0.0039, 0.0146, 0.002, 0.0026, 0.0036, 0.0032 |
| byte_histogram_017 | float32 | 0 | 0 | 841065 | 0.0027, 0.0, 0.008, 0.001, 0.0048, 0.0012, 0.002, 0.0032, 0.0049, 0.0033 |
| byte_histogram_018 | float32 | 0 | 0 | 835555 | 0.0056, 0.0, 0.0005, 0.001, 0.0034, 0.001, 0.0071, 0.0039, 0.0068, 0.0015 |
| byte_histogram_019 | float32 | 0 | 0 | 832408 | 0.0026, 0.0, 0.002, 0.0005, 0.0017, 0.0005, 0.001, 0.0021, 0.0007, 0.0015 |
| byte_histogram_020 | float32 | 0 | 0 | 828514 | 0.0012, 0.0024, 0.0, 0.002, 0.0005, 0.001, 0.0056, 0.0017, 0.0037, 0.0016 |
| byte_histogram_021 | float32 | 0 | 0 | 843299 | 0.0012, 0.0, 0.0079, 0.001, 0.003, 0.004, 0.002, 0.0038, 0.0013, 0.0024 |
| byte_histogram_022 | float32 | 0 | 0 | 824716 | 0.002, 0.0, 0.0005, 0.001, 0.0017, 0.0007, 0.0035, 0.0011, 0.0006, 0.0014 |
| byte_histogram_023 | float32 | 0 | 0 | 819179 | 0.0, 0.0011, 0.0007, 0.001, 0.002, 0.001, 0.0005, 0.0018, 0.0025, 0.0014 |
| byte_histogram_024 | float32 | 0 | 0 | 823234 | 0.0015, 0.002, 0.0021, 0.0013, 0.0017, 0.001, 0.0, 0.0028, 0.0026, 0.0029 |
| byte_histogram_025 | float32 | 0 | 0 | 815136 | 0.0009, 0.0, 0.001, 0.0012, 0.0005, 0.0007, 0.0013, 0.0006, 0.0015, 0.002 |
| byte_histogram_026 | float32 | 0 | 0 | 809392 | 0.0, 0.0007, 0.001, 0.0005, 0.0007, 0.0004, 0.0003, 0.0022, 0.0003, 0.0009 |
| byte_histogram_027 | float32 | 0 | 0 | 811934 | 0.0, 0.0003, 0.001, 0.0005, 0.0005, 0.0007, 0.002, 0.0012, 0.0015, 0.0003 |
| byte_histogram_028 | float32 | 0 | 0 | 820756 | 0.003, 0.0, 0.002, 0.0011, 0.0032, 0.001, 0.0013, 0.0017, 0.0042, 0.0022 |
| byte_histogram_029 | float32 | 0 | 0 | 814304 | 0.0026, 0.0, 0.001, 0.0012, 0.0007, 0.0005, 0.0007, 0.0009, 0.0012, 0.0016 |
| byte_histogram_030 | float32 | 0 | 0 | 811246 | 0.0, 0.0009, 0.0005, 0.0005, 0.0007, 0.0011, 0.0021, 0.002, 0.001, 0.0008 |
| byte_histogram_031 | float32 | 0 | 0 | 822937 | 0.0006, 0.0005, 0.0004, 0.002, 0.001, 0.0007, 0.0004, 0.0033, 0.0, 0.001 |
| byte_histogram_032 | float32 | 0 | 0 | 881112 | 0.0087, 0.0041, 0.0086, 0.0071, 0.0085, 0.0117, 0.007, 0.0072, 0.0059, 0.0074 |
| byte_histogram_033 | float32 | 0 | 0 | 816103 | 0.003, 0.002, 0.001, 0.0009, 0.0005, 0.0018, 0.0034, 0.0009, 0.0007, 0.0007 |
| byte_histogram_034 | float32 | 0 | 0 | 820564 | 0.0003, 0.0, 0.001, 0.0003, 0.0005, 0.0039, 0.0007, 0.002, 0.0009, 0.0028 |
| byte_histogram_035 | float32 | 0 | 0 | 816619 | 0.0014, 0.0, 0.001, 0.0003, 0.0013, 0.002, 0.0005, 0.0037, 0.0007, 0.0004 |
| byte_histogram_036 | float32 | 0 | 0 | 863916 | 0.0006, 0.0051, 0.0008, 0.0013, 0.001, 0.0007, 0.0005, 0.0038, 0.0023, 0.0005 |
| byte_histogram_037 | float32 | 0 | 0 | 823478 | 0.0011, 0.0, 0.0021, 0.002, 0.0007, 0.001, 0.0034, 0.0005, 0.0003, 0.0039 |
| byte_histogram_038 | float32 | 0 | 0 | 809271 | 0.0, 0.0005, 0.0005, 0.0009, 0.001, 0.0007, 0.0037, 0.0012, 0.0008, 0.002 |
| byte_histogram_039 | float32 | 0 | 0 | 805848 | 0.0, 0.0004, 0.0005, 0.001, 0.0002, 0.0004, 0.0051, 0.0004, 0.0003, 0.0003 |
| byte_histogram_040 | float32 | 0 | 0 | 844471 | 0.0029, 0.0017, 0.002, 0.0036, 0.001, 0.0016, 0.0, 0.0073, 0.0049, 0.0026 |
| byte_histogram_041 | float32 | 0 | 0 | 808457 | 0.0, 0.0008, 0.0005, 0.0004, 0.002, 0.0007, 0.001, 0.0004, 0.0021, 0.0004 |
| byte_histogram_042 | float32 | 0 | 0 | 824438 | 0.0026, 0.0, 0.0006, 0.002, 0.0005, 0.001, 0.0002, 0.0005, 0.004, 0.001 |
| byte_histogram_043 | float32 | 0 | 0 | 824513 | 0.0006, 0.0, 0.001, 0.0015, 0.002, 0.0034, 0.0008, 0.0005, 0.0009, 0.0039 |
| byte_histogram_044 | float32 | 0 | 0 | 822989 | 0.0015, 0.0, 0.001, 0.0023, 0.002, 0.0028, 0.0007, 0.0016, 0.0005, 0.0013 |
| byte_histogram_045 | float32 | 0 | 0 | 822947 | 0.0005, 0.0, 0.002, 0.0011, 0.001, 0.0022, 0.0007, 0.0013, 0.0005, 0.0007 |
| byte_histogram_046 | float32 | 0 | 0 | 838441 | 0.0104, 0.0016, 0.0025, 0.0014, 0.0039, 0.0071, 0.0046, 0.0072, 0.002, 0.0029 |
| byte_histogram_047 | float32 | 0 | 0 | 817635 | 0.0, 0.002, 0.0009, 0.0003, 0.0005, 0.001, 0.002, 0.0003, 0.0002, 0.0007 |
| byte_histogram_048 | float32 | 0 | 0 | 875698 | 0.0072, 0.0039, 0.0074, 0.0082, 0.0033, 0.0078, 0.0057, 0.0025, 0.0036, 0.0038 |
| byte_histogram_049 | float32 | 0 | 0 | 859333 | 0.0011, 0.0, 0.002, 0.0012, 0.0024, 0.0033, 0.0049, 0.001, 0.0023, 0.0017 |

(2,263 more rows not shown)

</details>

### Target distribution

| is_malicious | count | pct |
|---|---|---|
| No | 632410 | 50.54 |
| Yes | 618941 | 49.46 |

### Numeric features

<details>
<summary>Show the table (2,313 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| byte_histogram_000 | 125135 | 0.221985 | 0.175325 | 7.69388e-06 | 0.999852 |
| byte_histogram_001 | 125135 | 0.0121853 | 0.0114755 | 6.35359e-07 | 0.477661 |
| byte_histogram_002 | 125135 | 0.00777033 | 0.00815551 | 0 | 0.517841 |
| byte_histogram_003 | 125135 | 0.00609069 | 0.00717775 | 0 | 0.493403 |
| byte_histogram_004 | 125135 | 0.00818302 | 0.00793276 | 0 | 0.575509 |
| byte_histogram_005 | 125135 | 0.0041989 | 0.00368125 | 0 | 0.306055 |
| byte_histogram_006 | 125135 | 0.0049303 | 0.0058879 | 0 | 0.693003 |
| byte_histogram_007 | 125135 | 0.00361939 | 0.00402581 | 0 | 0.549759 |
| byte_histogram_008 | 125135 | 0.00676518 | 0.00493562 | 0 | 0.345882 |
| byte_histogram_009 | 125135 | 0.00301298 | 0.00338273 | 0 | 0.419921 |
| byte_histogram_010 | 125135 | 0.00499759 | 0.00637465 | 0 | 0.222452 |
| byte_histogram_011 | 125135 | 0.00266264 | 0.00261066 | 1.70694e-07 | 0.178849 |
| byte_histogram_012 | 125135 | 0.00434831 | 0.00285688 | 0 | 0.123639 |
| byte_histogram_013 | 125135 | 0.00299837 | 0.00293056 | 0 | 0.115493 |
| byte_histogram_014 | 125135 | 0.00249129 | 0.00314208 | 0 | 0.377637 |
| byte_histogram_015 | 125135 | 0.00486487 | 0.00607515 | 0 | 0.771618 |
| byte_histogram_016 | 125135 | 0.00622708 | 0.00671179 | 0 | 0.342943 |
| byte_histogram_017 | 125135 | 0.00305706 | 0.00428688 | 0 | 0.803259 |
| byte_histogram_018 | 125135 | 0.00256101 | 0.00279467 | 0 | 0.26158 |
| byte_histogram_019 | 125135 | 0.00240861 | 0.0028613 | 0 | 0.213268 |
| byte_histogram_020 | 125135 | 0.00311875 | 0.00349445 | 0 | 0.360422 |
| byte_histogram_021 | 125135 | 0.00337101 | 0.00371317 | 0 | 0.506874 |
| byte_histogram_022 | 125135 | 0.00224309 | 0.00319816 | 0 | 0.763378 |
| byte_histogram_023 | 125135 | 0.00204941 | 0.00291043 | 0 | 0.616179 |
| byte_histogram_024 | 125135 | 0.00286546 | 0.00235444 | 0 | 0.366253 |
| byte_histogram_025 | 125135 | 0.00192493 | 0.00204402 | 0 | 0.20654 |
| byte_histogram_026 | 125135 | 0.00179451 | 0.0026272 | 0 | 0.278098 |
| byte_histogram_027 | 125135 | 0.00189858 | 0.00216267 | 0 | 0.175379 |
| byte_histogram_028 | 125135 | 0.00247538 | 0.00211052 | 0 | 0.173656 |
| byte_histogram_029 | 125135 | 0.00188487 | 0.00194307 | 0 | 0.128581 |
| byte_histogram_030 | 125135 | 0.00184745 | 0.00216434 | 0 | 0.175384 |
| byte_histogram_031 | 125135 | 0.00206532 | 0.00231949 | 0 | 0.137126 |
| byte_histogram_032 | 125135 | 0.00911151 | 0.0160624 | 0 | 0.660876 |
| byte_histogram_033 | 125135 | 0.00197975 | 0.00227811 | 0 | 0.0960011 |
| byte_histogram_034 | 125135 | 0.00224073 | 0.00380508 | 0 | 0.719661 |
| byte_histogram_035 | 125135 | 0.00195739 | 0.00264962 | 0 | 0.169526 |
| byte_histogram_036 | 125135 | 0.0060621 | 0.00784242 | 0 | 0.628891 |
| byte_histogram_037 | 125135 | 0.00227712 | 0.00207862 | 0 | 0.134314 |
| byte_histogram_038 | 125135 | 0.00177882 | 0.0021483 | 0 | 0.151521 |
| byte_histogram_039 | 125135 | 0.00172059 | 0.00251079 | 0 | 0.288028 |
| byte_histogram_040 | 125135 | 0.00328613 | 0.0032742 | 0 | 0.216127 |
| byte_histogram_041 | 125135 | 0.0018133 | 0.00231423 | 0 | 0.333596 |
| byte_histogram_042 | 125135 | 0.00211465 | 0.00256616 | 0 | 0.385808 |
| byte_histogram_043 | 125135 | 0.00235656 | 0.00239092 | 0 | 0.1285 |
| byte_histogram_044 | 125135 | 0.00244133 | 0.00273199 | 0 | 0.229495 |
| byte_histogram_045 | 125135 | 0.00218756 | 0.00346613 | 0 | 0.85932 |
| byte_histogram_046 | 125135 | 0.0040422 | 0.0253625 | 0 | 0.976997 |
| byte_histogram_047 | 125135 | 0.00206145 | 0.00408005 | 0 | 0.425883 |
| byte_histogram_048 | 125135 | 0.00567813 | 0.011749 | 0 | 0.632843 |
| byte_histogram_049 | 125135 | 0.00329661 | 0.00412451 | 0 | 0.418196 |
| byte_histogram_050 | 125135 | 0.00308574 | 0.00506713 | 0 | 0.383581 |
| byte_histogram_051 | 125135 | 0.00450101 | 0.00431929 | 0 | 0.389805 |
| byte_histogram_052 | 125135 | 0.00314216 | 0.00467206 | 0 | 0.267938 |
| byte_histogram_053 | 125135 | 0.00272802 | 0.0031752 | 0 | 0.248962 |
| byte_histogram_054 | 125135 | 0.00265743 | 0.00472295 | 0 | 0.261663 |
| byte_histogram_055 | 125135 | 0.00241135 | 0.00315312 | 0 | 0.245866 |
| byte_histogram_056 | 125135 | 0.00329887 | 0.00487545 | 0 | 0.193299 |
| byte_histogram_057 | 125135 | 0.00289019 | 0.00284866 | 0 | 0.155034 |
| byte_histogram_058 | 125135 | 0.00238104 | 0.00230893 | 0 | 0.123704 |
| byte_histogram_059 | 125135 | 0.00287658 | 0.00225639 | 0 | 0.122656 |

(2,253 more rows not shown)

</details>

### Categorical features

<details>
<summary>Show the table (31 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| first_seen | 1 | 2018-09-28 17:22:00 | 21 | 0.02 |
| first_seen | 2 | 2018-05-18 10:26:00 | 19 | 0.02 |
| first_seen | 3 | 2018-09-28 17:24:00 | 18 | 0.01 |
| first_seen | 4 | 2018-09-28 17:19:00 | 17 | 0.01 |
| first_seen | 5 | 2018-09-27 21:04:00 | 15 | 0.01 |
| general_has_debug | 1 | 0.0 | 80860 | 64.62 |
| general_has_debug | 2 | 1.0 | 44275 | 35.38 |
| general_has_relocations | 1 | 1.0 | 63319 | 50.6 |
| general_has_relocations | 2 | 0.0 | 61816 | 49.4 |
| general_has_resources | 1 | 1.0 | 107059 | 85.55 |
| general_has_resources | 2 | 0.0 | 18076 | 14.45 |
| general_has_signature | 1 | 0.0 | 101503 | 81.11 |
| general_has_signature | 2 | 1.0 | 23632 | 18.89 |
| general_has_tls | 1 | 0.0 | 103458 | 82.68 |
| general_has_tls | 2 | 1.0 | 21677 | 17.32 |
| header_coff_machine | 1 | I386 | 115319 | 92.16 |
| header_coff_machine | 2 | AMD64 / ARM64 | 9337 | 7.46 |
| header_coff_machine | 3 | ARMNT | 185 | 0.15 |
| header_coff_machine | 4 | IA64 | 160 | 0.13 |
| header_coff_machine | 5 | ARM / unnamed | 64 | 0.05 |
| header_optional_magic | 1 | PE32 | 115600 | 92.38 |
| header_optional_magic | 2 | PE32_PLUS | 9515 | 7.6 |
| header_optional_magic | 3 | &lt;NA> | 20 | 0.02 |
| header_optional_magic | 4 | unnamed | 0 | 0 |
| header_optional_subsystem | 1 | WINDOWS_GUI / XBOX | 102160 | 81.64 |
| header_optional_subsystem | 2 | WINDOWS_CUI | 20995 | 16.78 |
| header_optional_subsystem | 3 | NATIVE | 902 | 0.72 |
| header_optional_subsystem | 4 | EFI_BOOT_SERVICE_DRIVER | 597 | 0.48 |
| header_optional_subsystem | 5 | UNKNOWN | 293 | 0.23 |
| is_malicious | 1 | No | 63201 | 50.51 |
| is_malicious | 2 | Yes | 61934 | 49.49 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
