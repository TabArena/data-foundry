---
unique_name: sorel_malicious_pe
name: 'SOREL-20M: Sophos-ReversingLabs 20 million Windows PE malware dataset'
checked_by:
- Lennart
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 2
decision_markers:
- Selection Bias
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- Many features
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- Dated Event Log
original_source: Company
year: '2020'
collection_period: Jan 2017 - Apr 2019
domain: technology & internet
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/sophos/SOREL-20M
- https://arxiv.org/abs/2012.07634
v2_path: datasets/_dev/tabarena-v0pt2/sorel_malicious_pe_1m/dataset.py
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-08):** `TBD -> Yes`, priority 2: Sophos and ReversingLabs' 19.4M Windows PE files of 2017-2019 with first-seen times, a recommended time split and the 2,381 EMBER v2 features, the largest public table for static malware detection; 97% of the vector is hashed bins or histograms of the file, and the labels come from undisclosed internal sources.
- Source: Harang and Rudd (Sophos AI), "SOREL-20M: A Large Scale Benchmark Dataset for Malicious PE Detection", arXiv 2012.07634 (14 December 2020, read in full); code and README at github.com/sophos/SOREL-20M; data in the public S3 bucket `s3://sorel-20m/09-DEC-2020/` ("The SOREL-20M S3 bucket is public, so no credentials are required", README; its Terms and Conditions of Use PDF is noted only, EV-4). As published (Sec. 2): `meta.db`, a SQLite index with the sha256, `is_malware`, the first-seen time `rl_fs_t`, vendor detection counts and behaviour tags (token counts); the `ember_features` LMDB with one EMBER v2 vector per file; the `pe_metadata` LMDB (pefile dumps, about 480 GB); 9,919,251 disarmed malware binaries and no benign ones ("Benign files are excluded due to potential intellectual property concerns", Sec. 5). Files first seen from 1 January 2017 to 10 April 2019; the recommended time split gives 12,699,013 training, 2,495,822 validation and 4,195,042 test files (Sec. 1), of them 7,596,407 / 962,222 / 1,360,622 malicious and 5,102,606 / 1,533,579 / 2,834,441 benign (Table 1): 19,389,877 files, 51.2% malicious.
- The task's table: one row per file, 19,389,877 x 2,381 EMBER v2 values, target `is_malware`, time `rl_fs_t` (less the files whose features could not be extracted, a list in the repository); above the 1M row cap, so a `_1m` version. Download for it: `meta.db` 3.79 GB and `ember_features/data.mdb` 76.9 GB (S3 listing, 2026-11-08); the npz arrays in `lightGBM-features/` hold the same features, 172 GB.
- Use case: a security vendor's static detector decides whether a newly seen PE file is malicious and blocks it, at a low false-alarm rate (Sec. 1: commercial models, evaluation "at lower false positive rates (1 in 1000 or below)"); fit approximate: the setting is mirrored, but the labels come from "a combination of non-public, internal information as well as a number of static rules and analyses" (README FAQ), a construction we cannot check (USE-5). Regime temporal: the source splits by the first-seen time in ReversingLabs telemetry, so the test files are newer than the training files (SPLIT-19).
- Siblings and duplicates: `ember2024_malware_detection` (this run; the EMBER authors, VirusTotal files of 2023-2024, 3.2M files, EMBER v3): the same task from another source with other files, no duplicate (PROV-4); `microsoft_malware_prediction` (this run) predicts infection per machine from telemetry, another task. EMBER 2017 and 2018 have no record (grep: sorel, sophos, ember, malware). External collections: none of ours.
- Better data: none searched (found by the data-scouting run of 2026-11-08); in passing, `ember2024_malware_detection` holds the same task on newer files (2023-2024) but six times fewer, its own record.
- Papers and pages: the arXiv paper; the README and its FAQ; Anderson and Roth, "EMBER" (arXiv 1804.04637) and `ember/features.py` for the feature definition; Joyce et al. 2025 (EMBER2024, Table 1) list SOREL (20M) among the public 1M+ file sets.
- Metric: none fixed. The paper shows ROC curves (Figs. 4-6) and argues for scores at false positive rates of "1 in 1000 or below", a range rather than one operating point (MET-7), so the fallback `roc_auc` (MET-8); a partial AUC up to FPR 1e-3 is a context option for the curator (MET-11); inputs none.
- Risks for /add-dataset: of the 2,381 values, 1,708 are hashed bins (imports 1,280, section properties 250, exports 128, header strings 50) and 608 are histograms of the raw bytes (byte 256, byte-entropy 256, printable characters 96); about 65 are recorded file, header and data-directory fields (`ember/features.py`). These are computed encodings of a raw object, the CLEAN-24 question by analogy, but no benign binary ships, so the vector is the only representation; a hashed bin mixes several import or section names. The detection counts and tags in `meta.db` are label-side and leave (LEAK-10); 80 GB of LMDB to convert.
- Priority: gap 0 (technology & internet, binary and temporal not thin), use case 0 (the actor is clear, the fit approximate for the undisclosed labels), source + (paper, README, code, public bucket), shape + (19.4M dated files x 2,381), risk - (encodings of the raw file, undisclosed labelling, a newer sibling in `ember2024_malware_detection`).

Found by the data-scouting run of 2026-11-08 for the large-datasets review (wide tables outside biology and medicine, and tables with 2M+ rows).

CC (2026-11-08, Lennart): accepted for adding (`Yes`) in the screening review of the large candidates, round 2, together with ember2024_malware_detection: the same task (static detection of Windows PE files) from another source, and neither is better data (SOREL-20M: 19.4M files of 2017-2019, vendor labels, EMBER v2 features; EMBER2024: 2.9M files of 2023-2024, open VirusTotal labels, EMBER v3 features), so both enter (principles.md, Tensions: same task, another source).

CC (2026-12-04, Andrej): the dataset is renamed `sorel_malicious_pe` (was `sorel_20m_malicious_pe`): the source's name counts the release's 20 million files, while the task holds a fixed sixteenth of them, 1,251,351 files; the source stays cited as SOREL-20M.

CC (2026-12-04, Andrej): the declared horizon (30-day windows, a 90-day gap, windows starting 2019-01-12, 2019-02-11 and 2019-03-13, the release's own test set) is checked: a refit at a window's start trains only on files whose label had time to settle, as antivirus detections arrive over weeks to months and EMBER2024 waits 90 days for the same five-engine rule; the definition is unchanged (review H, length of the gap, D).

CC (2026-12-04, Andrej): the declared metric is the partial ROC AUC up to a 0.1% false positive rate (`partial_roc_auc`, `max_fpr` 0.001, from context), the end of the range the paper names as the dataset's purpose ("1 in 1000 or below"); the ROC AUC fallback ranks the non-linear families on the third decimal (review issue 2, change, b).

CC (2026-12-04, Andrej): `dataset_missing_value_sentinel` accepted: the -1 values are signed counts of EMBER's hashing trick, not a missing code (review issue 5, change, A).

CC (2026-12-04, Andrej): near copies across the windows are natural look-alikes and kept, with their share in the notes: a fifth of each window's test files has a training file within distance 0.5, and leaving them out costs untuned LightGBM under 0.001 ROC AUC and changes no family's place (review issue 6, change, C).

CC (2026-12-04, Andrej): the SHA-256 prefix 0 sample, the first sighting to the minute and the plain hashed blocks stay as implemented (review issues 1, 3 and 4, ok).

**Assessment (AI, 2026-11-09):** review panel (full): ship after changes (made: the sample's text corrected, prefix 0 is 48.9% malicious against 50.5% for the release with about 40k extra benign training files from SHA-ordered batches of Jul-Aug 2017 and Jun-Jul 2018, test windows unaffected, EV-1; the feed rhythm of first_seen named in fit_reason, USE-8; the stated 0 and late values of header_coff_timestamp noted as kept, CLEAN-10; proposed: accept dataset_missing_value_sentinel, CLEAN-10; rebuttal round skipped, the briefs agreed on every fact); disputed: EV-1/USE-8 (the sample prefix), MET-5/MET-10/MET-11 (ROC AUC against partial AUC at max_fpr=1e-3, with SPLIT-10's gap), USE-6/USE-8 (first_seen to the minute); for the curator: issues 1-5. Priority 2: gap 0, use case 0, source +, shape +, risk - (use case: fit approximate, the 2-4 detection grey zone absent and the class mix set by collection; shape: 1.25M rows, 2,322 features; risk: unpublished labels, a SHA-ordered benign batch in the oldest train side, ROC AUC near ceiling).

CC (2026-12-04, Andrej): the declared split (temporal on `first_seen`, three 30-day windows from 2019-01-12, 2019-02-11 and 2019-03-13, a 90-day gap) is checked and signed off as declared.

CC (2026-12-04, Andrej): the declared metric (partial ROC AUC up to a 0.1% false positive rate, from context) is checked and signed off as declared.

CC (2026-12-12, Andrej): the declared horizon (30-day windows from 2019-01-12, 2019-02-11 and 2019-03-13, a 90-day gap) is checked again and kept: the gap follows the label's delay, not its cost; its cost in the declared metric (training up to the window's start +0.016 to +0.033 partial ROC AUC, a 30-day gap +0.010 to +0.013, measured on the sixteenth) is now stated in the splits comment (review issue 7, ok, as implemented A).

CC (2026-12-12, Andrej): `Selection Bias`, decided with ember2024_malware_detection: the release holds no file with 2 to 4 detections. The excluded files have a true class and reach a deployed detector, unlike rows that have no outcome (review issue 8, change, B: "Selection Bias on sorel and ember2024_malware_detection.").

CC (2026-12-12, Andrej): the sample is two sixteenths of the release, the files whose SHA-256 begins with 0 or 8 (2,460,058 files), shipped as `sorel_malicious_pe_1m`: "We go with the version that is the largest that still can be built on our hardware." (review issue 9, change, B). Measured: the dataset check peaks at 93 GiB and the probes at 312 GiB.

**Assessment (AI, 2026-12-12):** second round applied. Issue 8 evidence (on the sixteenth of prefix 0): no file of the release has 2 to 4 detections (0 / 1 detections: 5,318,591 / 4,443,586 benign; 5-9: 470,997 malicious); 77-97% of the benign files above the threshold at a 0.1% false positive rate have one detection for tree families (59-66% for an MLP) against 43-46% of all benign test files; without them the partial ROC AUC rises 0.003-0.016 (trees) and 0.03-0.07 (MLP) and the order of five families is the same in every window. Issue 9 build: 2,460,058 files (prefix 0 1,251,351, prefix 8 1,208,707), 50.38% malicious; train sides 1,317,104 / 1,515,533 / 1,725,654 (53.5% / 61.6% / 70.1%), test windows 198,421 / 153,190 / 176,213 (oldest first), all under 500k; container 2,253,478 files. Peak memory: preparing the vectors 84 GiB, `dataset check` 93 GiB, leak and task probes 312 GiB. `dataset check`: 0 errors; the one warning it raised (`fit_reason` 71 words) is fixed. Task probe: LightGBM 0.924, random forest 0.905, linear 0.548 partial ROC AUC, flag `solved` (ROC AUC 0.996, as on the sixteenth); leak probe clean. Text fixes of the second-round mediator made in `dataset.py`: the gap's cost in the declared metric and the floor sentence, the metric reason (the paper's size condition, the resolution, the one-detection benign files), `fit_reason` and the label notes for the benign side, the sample note, the first-sighting figures, the January-February 2017 intake, why `pe_metadata` is not used, the unparsed files as proxy missing.

CC (2026-12-13, Andrej): the sample grows to four sixteenths of the release, the files whose SHA-256 begins with 0, 3, 8 or a (4,876,749 files), still as `sorel_malicious_pe_1m`, the largest sample that builds with its checks and probes on our hardware (review issue 9, reply (b): "Four sixteenths").

**Assessment (AI, 2026-12-13):** four sixteenths built and checked. Prefixes 3 and a chosen by the in-band test over meta.db (benign and malicious files a month 0.93 to 1.14 times the median prefix for 3, 8 and a; prefix 1 up to 1.40, prefix 0 up to 4.2). 4,876,749 files, 50.83% malicious (release 51.16%); train sides 2,598,196 / 2,994,046 / 3,413,037 (53.3% / 61.4% / 70.0%), test windows 396,553 / 305,132 / 350,500 (oldest first), 411,527 in no split. Peak memory: prepare 94 GiB, `dataset check` 180 GiB, leak and task probes 611 GiB (leak probe 109 minutes, task probe 34). `dataset check`: 0 errors, 0 warnings. Task probe: LightGBM 0.923, random forest 0.897, linear 0.563 partial ROC AUC, flag `solved` on ROC AUC 0.996; leak probe (all features 0.994, best single feature 0.838; the exact copies across the split are 6, 15 and 4 test files, newest window first, 25 of 1,052,185 test rows, which the probe reports as 0.0%).

CC (2026-12-14, Andrej): a third review panel on the definition as it stands. No validity failure, and nothing in the data, the split, the target or the metric changes; the panel's list is text plus one name list.
CC (2026-12-16, Andrej): review issues 10, 11 and 12 decided. 10 (ok as implemented, A): the three windows stay, and the reason in the splits comment and the Horizon block is now the release's own test set, with the note that at this sample size the training floor bounds nothing (every candidate down to 37.4% still holds more than the 1,000,000 rows a benchmark fits on). 12 (change, B): the ten hashed bins that hold one flag name each ship as named yes/no categories, under the sibling's names, the other bins stay numeric and no value changes; the hashed-block note is rewritten, with the cancelling bins corrected against LIEF 0.9.0's lists. 11 (change, C): the three windows now carry a measured resolution, file-level and over near-copy groups of our own key, in place of the sixteenth's estimate; the group bootstrap comes out the same size as the file one, so the near-copies do not widen the interval. The ten of issue 12 are a change to what a method gets, so the container was rebuilt on 2026-12-16 (checksum `v2:c980c786`, 0 errors and 0 warnings; rows, splits and values unchanged).
- Every figure the definition quoted from the earlier sixteenth is re-measured on the shipped four sixteenths or labelled as the sixteenth's: the near-copy shares, the gap's cost, the worth of the first sighting, the exact copies across the split (6, 15 and 4 test files, newest first, 25 of 1,052,185 test rows), the prepared files against the rows, the table's malicious share and the January-February 2017 intake.
- The rows the split withholds get the protocol line, with what reading them is worth: the gap rows +0.0315, +0.0165 and +0.0147 partial ROC AUC at equal training size (newest window first) and the rows after the window another +0.0171 and +0.0236, against a refit noise of 0.0041.
- The sampler is described as it ships (a million of each side, drawn at random from the newest year before the window, stratified on the target), the metric reason says what has and has not been bootstrapped, the window length's two bounds are given, and the in-house hardware reference leaves the sample bullet.
- The machine field's name list becomes the parser's own (`ARM64` dropped, `RISCV128` added), which renames two levels of the built frame and waits for a rebuild; the five yes/no flags of the 489 unparsed files are noted as kept, with no change to their values.

**Assessment (AI, 2026-12-14):** review panel (full): ship after changes (made: the near-copy shares re-measured on the shipped sample against both training pools, the protocol line for the withheld rows with the worth of reading them, the gap's cost and the first sighting's worth restated at the shipped size, the exact copies given as counts, the sampler's pool and the row, file and class counts corrected, the metric reason's bootstrap labelled and the shipped windows' own spread added, Berlin and Saxe (2016) cited for the gap's length, the two malware sets' different benign sides contrasted, `baselines/` and the two data-directory names documented, the window length's two bounds stated, the in-house hardware reference dropped, and the machine field's name list made the parser's own, which renames two levels and waits for a rebuild); disputed: SPLIT-14 (a fourth test window from 13 December 2018 against the 50% training floor), MET-2/MET-10 (what resolution the metric reason may state, and on which unit it is measured), CLEAN-24 (ten hashed columns that are one PE flag each); for the curator: issues 10-12.

**Assessment (AI, 2026-12-16):** built after the three decisions, and the task probe re-run on the container, the first on the four-sixteenth sample. `solved` (TP-6, TP-4) fires again, on the plain ROC AUC: LightGBM 0.996, random forest 0.993, linear 0.974, the best single feature 0.834. It is the flag the metric already answers (review issue 2, 2026-12-04): under the declared partial ROC AUC up to a 0.1% false positive rate the same families read 0.924, 0.892, 0.565 and 0.549, a spread of 0.37 with the best single feature just above a random ranking. The numbers have not moved from the sixteenth of prefix 0 (0.9973 plain ROC AUC then), and the gamer found no trick beyond +-0.0002, so the flag needs no new decision. Kept, no change to the definition.

## Review

**Outcome:** added as `sorel_malicious_pe_1m` (`sorel_20m_malicious_pe_1m` until 2026-12-03, `sorel_malicious_pe` from 2026-12-04, when the 90-day gap had brought every train side of the sixteenth under the 1M row budget; `_1m` again since 2026-12-12, when the sample grew and every train side passed the budget). Sophos and ReversingLabs' SOREL-20M Windows executable files (four fixed sixteenths of the release since 2026-12-13: 4,876,749 files whose SHA-256 begins with 0, 3, 8 or a, first seen from January 2017 to April 2019) with the release's EMBER version 2 vector and the first sighting, tested on three 30-day windows that tile the release's own test set, each training on every file first seen 90 days or more before it (since 2026-12-03; before, on every earlier file); the AI recommends shipping it after the panel's changes, which are made: the sample's description corrected (prefix 0 is 48.9% malicious against 50.5% for the release, about 40,000 extra benign training files from benign batches of July-August 2017 and June-July 2018; the test windows unaffected), the feed rhythm of the first sighting named in `fit_reason`, and the stated 0 and late values of `header_coff_timestamp` noted as kept. A third panel (2026-12-14) found no validity failure and changed only text and one name list: every figure the definition had quoted from the earlier sixteenth is re-measured on the shipped sample or labelled as the sixteenth's, the rows the split withholds get the protocol line with what reading them is worth, and the machine field's name list becomes the parser's own (in the container built on 2026-12-16). Three questions are open, all put by that panel: a fourth test window from 13 December 2018 (issue 10), the resolution the metric reason states and the unit it is measured on (11), and the ten hashed columns that are single PE flags (12).

```text
Verdict: ship after changes (made).
Validity: a real static detector at first sighting; every feature comes from the file's bytes; the detection count and 11 behaviour tags are out (known only later). 0 exact copies across the split; the task gamer found no exploit (every trick within +-0.0002 ROC AUC of a noise column). The split tiles the release's test set; a 90-day gap for the label delay since 2026-12-03 (before: no gap, its effect measured).
Value: LightGBM 0.9973, random forest 0.9966, linear 0.9861 ROC AUC; families still spread in log loss (0.053 / 0.078 / 0.134) and in the true positive rate at a 0.1% false positive rate (0.929-0.945).
Quality: the hashed machine, subsystem and PE type decoded into names; 33 all-zero bins dropped; flags categorical; the other hashed blocks plain, as ember2024.
Weighed: source +, shape +, gap 0, use case 0, risk - (unpublished labels, a benign batch ordered by SHA-256 in the oldest training side).
For the curator: 1, the sample prefix; 2, the metric; 3, the first sighting to the minute; 4, the hashed blocks; 5, the sentinel warning.
Record field: original_source `Company` against `Other` in the definition (Sophos's public S3 bucket in the AWS Open Data registry); the record value counts as the schema's Other.
```

**Priority 2:** from screening; the largest public table for static malware detection, but 97% of the vector is hashed bins or histograms, the labels come from undisclosed internal sources, and the task sits near its ceiling (ROC AUC 0.997). Factors: gap 0, use case 0, source +, shape +, risk -.

**Main points:** Five calls: keep the SHA-256 prefix 0 sample with its corrected text or switch to an in-band prefix; ROC AUC or a partial ROC AUC up to a 0.1% false positive rate; the first sighting to the minute or to the day; the hashed blocks as plain columns; and whether to accept the missing-value-sentinel warning with the builder's text. Since the port onto main (2026-12-01): sign off the test windows (H). Decided: H, a gap is required where some training labels would not yet be known (2026-12-03), and it stays 90 days (D, 2026-12-04). Recheck (2026-12-01, for Andrej): issue 6 (near copies across the windows); a consistency check on issue 2 (the metric under today's weighing rule) and an answer on issue 5 (the -1 values checked on the data). Decided 2026-12-04: the partial ROC AUC up to 0.1% (issue 2, b), the sentinel warning accepted (5, A), the near copies stated as natural with their share (6, C); the sample, the first sighting and the hashed blocks as implemented (1, 3, 4). Nothing was open before the second round. Second round, decided 2026-12-12: issue 7 (ok, the gap stays 90 days, its cost now stated in the declared metric), 8 (B, `Selection Bias` with ember2024_malware_detection) and 9 (B, two sixteenths, as `sorel_malicious_pe_1m`; on 2026-12-13 reply (b), four sixteenths, prefixes 0, 3, 8 and a).
Third round (2026-12-14, for Andrej): issues 10, 11 and 12 (a fourth test window from 13 December 2018, the resolution the metric reason states, the ten hashed columns that are single PE flags).

**Horizon:**

* **Verdict:** three 30-day windows of the release's test set after a 90-day gap, signed off by Andrej on 2026-12-04
  (the gap since 2026-12-03, his principle that a gap is required where some training labels would not yet be known;
  the 90 days inferred, the source gives no delay); opened by the AI on 2026-12-01 in the port onto main, because the
  curator signs off the windows of every new temporal dataset and the source gives no refit cadence[^h-split12].
* **Length:** 30 days stands for a monthly refit of the detector; the release has one test set of 88 days after a
  validation set of 43 days (its config.py) and names no refit cadence, so the length is ours. The three windows
  together are the release's test set.
* **Gap:** 90 days. A label rests on antivirus detections that come in over weeks to months after a file's first
  sighting, so a refit at a window's start does not yet hold the labels of its newest files. The release gives no
  label date or delay, so the 90 days are inferred (the Answer below): 7% of malware is still undetected a month after
  it appears, a malicious label here needs five vendors, and EMBER2024 labels the same task under the same five-engine
  rule from detections pulled 90 days after first submission. The train sides end on 14 October, 13 November and
  13 December 2018 and hold 53.3%, 61.4% and 70.0% of the files (2,598,196, 2,994,046 and 3,413,037 of 4,876,749 on
  the shipped sample of four sixteenths since 2026-12-13; 54.1%, 62.1% and 70.5% of the sixteenth this block was
  written on)[^h-split10].
* **Time frame:** 1 January 2017 to 11 April 2019, the release's span (four fixed sixteenths of its files,
  4,876,749); the windows walk
  back from the newest, which the newest-window rule allows with a reason: here the release's own test set[^h-split15].
  They stop at three because that test set does: a fourth window would test files the release puts in its validation
  and training periods. The training floor no longer decides anything at this sample size, since every candidate down
  to 37.4% of the files still holds more than the 1,000,000 rows a benchmark fits on (review issue 10, A).
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | 30 days, no gap (implemented until 2026-12-03) | three 30-day windows from 12 January 2019, 07:54 UTC, each training on every earlier file | 3; 77,057 to 99,209 files each, all tested | the release's test set and split; a monthly refit | the last weeks' labels were not yet known at a window's start: the train sides hold labels a refit could not hold |
  | B | 30 days after a 30-day gap | the same windows, training on files first seen 30 days or more before each | 3; the same files, all tested; train sides 70.5%, 78.8% and 86.7% of the files | the four weeks many studies wait for detections to settle; keeps the `_1m` version | about 7% of malware is still undetected a month after it appears, and a malicious label needs five vendors, so some training labels would still be unknown |
  | C | 30 days, spread back into 2018 | the newest window and two earlier 30-day windows that keep at least half of the files for training | 3; not counted, all tested | months before the release's test set | the file volume rose fivefold from September 2018, so few earlier months pass the half-the-files floor; still needs a gap |
  | D | 30 days after a 90-day gap (curator's principle, implemented) | the same windows, training on files first seen 90 days or more before each (to 14 October, 13 November and 13 December 2018) | 3; the same files, all tested; train sides 2,598,196, 2,994,046 and 3,413,037 files (53.3%, 61.4% and 70.0% of the shipped sample; 677,516, 776,948 and 882,220, 54.1%, 62.1% and 70.5%, of the sixteenth this table was written on) | covers the label delay the evidence supports; the delay EMBER2024 uses for the same task and label rule; every window above half of the files | departs from the release's split (no gap); the 411,527 files of 13 December 2018 to 12 January 2019 are in no split and in no table (103,399 at the sixteenth); the oldest train side is 65.9% malicious against 55.9% without the gap (the autumn months of high benign volume fall in the gap); at the sixteenth every side was under the 1M budget, so the dataset shipped whole until the sample grew |

* **Recommendation:** D: it is the shortest gap among those the evidence supports that covers a delay in which a
  meaningful share of labels still arrives (a month leaves 7% of malware undetected, and five detections take longer
  than one), it matches the sibling's 90-day label pull, and it keeps every window above half of the files; a 120-day
  gap would leave the oldest window 45.0%.

**Andrej (2026-12-03, discuss):** You list "the last weeks' labels were not yet known at a window's start" as a con but still recommend that choice. This is unacceptable and I believe now that we might have a problem with our rules. Whenever we can infer that the target for some samples would not yet be known, we should not ship a task without a gap, this would be an exception to avoid. Try to infer the right gap based on realistic target delay for the task, whenever the source gives no information about it.

**Answer (AI, 2026-12-03):** The release dates no label (its `meta.db` holds the first-seen time only, and the detection count is "at the time of collection"), but the published timing of antivirus detections puts the realistic delay at one to three months: a month after it appears 7% of malware is still undetected, and the same task under the same five-engine rule waits 90 days, so the gap is 90 days.
   - The recommendation of no gap was too lenient: it named the con and then leaned on SPLIT-10's exception for labels final at release with a small measured effect. A label final in December 2020 was still not known to a detector refit in January 2019; a small score gain from the late labels says only that the models tried did not gain much from them.
   - Source: the paper (Harang and Rudd, 2020, Sec. 2) and the README give no label date or delay; the labels come from "a combination of non-public, internal information as well as a number of static rules and analyses" (README FAQ). The paper says `meta.db` holds first and last seen times; the release's `meta.db` has only `rl_fs_t`, so the delay cannot be measured on the data.
   - Evidence for the delay:

     | Source | What it reports | What it implies for the gap |
     |---|---|---|
     | Damballa (2015), cited by Miller et al. (DIMVA 2016, Sec. 1) | 66% of malware detected within 24 hours, 72% within a week, 93% within a month | after 30 days about 7% of malware has no detection yet |
     | Miller et al. (2016, Sec. 4, 5.2) | at a 1% false positive rate, training on the labels the scans held at each refit gives 76% detection, on each file's final label revealed 4 weeks or 1 week after first submission 80% or 84%, on the final labels of all files 92%; their final labels come from rescans 8 months after the end of collection | labels known at a refit differ from the final ones, and a no-gap split on final labels overstates detection |
     | Zhu et al. (USENIX Security 2020, Sec. 2, 4.4) | ten papers wait four weeks for VirusTotal labels to settle; labels of single engines still flip after a year, while a threshold of several engines is stable much sooner | four weeks is the common minimum; a several-engine threshold settles, a single engine does not |
     | EMBER2024 (Joyce et al., KDD 2025, Sec. 2, 2.4), our ember2024_malware_detection | the same task; malicious at five or more engines, benign at none after a rescan at least 30 days after first submission; detections pulled 90 days or more after it | the same label rule needs 90 days; the sibling ships a 13-week gap for it |
     | This release | malicious files have five or more detections, benign at most one | a malicious label needs five vendors, later than the first detection the 93% counts |

   - Train sides by gap (the shipped sample, 1,251,351 files; the 30-day test windows from 12 January, 11 February and 13 March 2019):

     | Gap | Train files (oldest / middle / newest window) | Share of the files | Malicious share of the oldest train side |
     |---|---|---|---|
     | none | 985,619 / 1,084,828 / 1,161,885 | 78.8% / 86.7% / 92.9% | 54.2% |
     | 30 days | 882,220 / 985,619 / 1,084,828 | 70.5% / 78.8% / 86.7% | 55.7% |
     | 60 days | 776,948 / 882,220 / 985,619 | 62.1% / 70.5% / 78.8% | 59.0% |
     | 90 days (implemented) | 677,516 / 776,948 / 882,220 | 54.1% / 62.1% / 70.5% | 63.2% |
     | 120 days | 563,592 / 677,516 / 776,948 | 45.0% / 54.1% / 62.1% | 69.4% |

   - 90 days is the longest of these that keeps every window above half of the files; 120 days would need the curator's exception for the oldest window. The files of the 30 days before the oldest window (13 December 2018 to 12 January 2019, 103,399) fall in every window's gap and are in no split.
   - With every train side under 1M files, the definition's row-budget check asks for the dataset whole: the folder and name are now `sorel_20m_malicious_pe` (was `sorel_20m_malicious_pe_1m`), no train side is sub-sampled, and `dataset check` passes (below).

**Resolved (2026-12-03, Andrej):** discuss, his principle: a task where some training labels would not yet be known at a window's start does not ship without a gap, and where the source gives no delay the gap is inferred from the realistic one (option D). The gap: 90 days, from the timing of antivirus detections and the sibling's 90-day label pull for the same five-engine rule (the Answer). `dataset.py`: `TemporalSplits(window=30, unit="days", cutoffs=(...), gap=90)`, the task summary's split and changes text, the splits comment, the sample note and the ember2024 note; the folder and `unique_name` lose `_1m` (every side is under the row budget); README rebuilt.
**Resolved (2026-12-04, Andrej):** D, the gap stays 90 days; the windows are signed off. No change to `dataset.py`.

[^h-split12]: **SPLIT-12** (Should): the curator signs off on the horizon and the test windows of every new temporal
  dataset.
[^h-split10]: **SPLIT-10** (Should, amended): no gap is needed where the collection covers what the gap guards against
  and the measurements show no shortcut through recent labels; the notes give what the late labels add at equal
  training size.
[^h-split15]: **SPLIT-15** (Must for the newest window, Should for the others): the newest window is always tested;
  the others are chosen from the use case, and walking back from the newest needs its reason.

**Issues for the curator:**

1. **Keep the sample of files whose SHA-256 begins with 0, or switch to a prefix that matches the release?**

   * **Problem:**
     - The release's benign files of July-August 2017 and June-July 2018 came in batches that favour low SHA-256 values, so prefix 0 holds about 40,000 more benign training files than the average prefix (48.9% malicious against 50.5% for the release, 49.9-50.8% for each other prefix; z = 37, far beyond chance).
     - The definition said the sample depended on neither label nor time (stating 49.5% against 51.2%); both are now corrected with these numbers.
     - Prefixes 0 and 1 are the only ones out of the band of the others; a prefix such as 8 is in band every month.
   * **Effect on the task:** about 4% of the oldest train side is a benign batch ordered by hash rather than the month's population; the test windows are unaffected (benign ratio to other prefixes 1.00-1.08); the effect on ROC AUC is likely small and not measured.
   * **Experiments:** the claim auditor counted every prefix of `meta.db` by month (prefix 0 against 8: 4.2x the benign files in July 2017, 1.75x in June 2018, 0.87-1.13x in other months). Not run: a fit on prefix 0 against prefix 8 with the same test windows (part of the 1-2 h re-run of option B).
   * **Consistency:** no precedent for a hash-prefix sample that the release's ordering skews; the size call (a sixteenth for memory) was the builder's draft issue and is folded in here. The claim was refuted by measuring it[^ev1].
   * **Panel:** the critic switches to prefix 8 and re-prepares, so the sample is what it claims; the advocate keeps prefix 0 with the corrected text and leaves a switch to the size call; the mediator leans to prefix 8 if the curator re-prepares anyway.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Prefix 0, corrected text (implemented) | keeps the sample; the version comment states the benign excess | no re-run; the text matches the data | a hash-ordered benign batch stays in the oldest train side |
     | B | Prefix 8 at a sixteenth | `SAMPLE_PREFIX = "8"`, re-prepare, check and probes | in band every month; the sample is what a random sixteenth would be | about 1-2 h; window sizes change |
     | C | An eighth from two in-band prefixes | prefixes 8 and 9 (not 0 and 1, both out of band) | twice the rows; in band | a re-prepare of 1-2 h or more; memory about 2x (50+ GB check, 100+ GB probes); window sizes change |

   * **Recommendation:** A, since the text is now true and no score effect is measured; B if the curator re-prepares for any other reason. **Decision:** A, B or C?

   **Notes for the AI:** on B or C, set `SAMPLE_PREFIX` (C needs the prefix reader to take two prefixes), re-run `_prepare_raw_files`, `dataset check`, the leak, task and group probes, and rewrite the version comment, the row counts in the notes and the splits comment, and claims 17-19.

   [^ev1]: **EV-1** (Must): facts before rules: settle a disputed fact with the decisive experiment before arguing about
     rules or asking the curator.

   **Andrej (2026-12-04, ok):** It's a few percent of the training rows, the test windows are clean, so we just keep it.

   **Resolved (2026-12-04, Andrej):** the ok mark: as implemented (A), the SHA-256 prefix 0 sample with its corrected text. No change to `dataset.py`.

2. **Keep the ROC AUC, or score only false positive rates up to 0.1%?**

   * **Problem:**
     - Every model family scores a ROC AUC between 0.975 and 0.997 (LightGBM 0.9973), while the true positive rate at a 0.1% false positive rate moves by points (0.929-0.945).
     - The paper asks for performance "at lower false positive rates (1 in 1000 or below)" ([arXiv 2012.07634](https://arxiv.org/abs/2012.07634), Sec. 1), a range and no single bound, and reports several criteria side by side, so the definition declares the fallback ROC AUC[^met5].
   * **Effect on the task:** a partial ROC AUC with `max_fpr=1e-3` scores where a vendor operates, with about 60 false positives per test window, enough for a stable estimate; it also makes the no-gap split optimistic: training up to the window's start adds 1.3-3.0 points of the true positive rate at 0.1% (0.00006-0.0007 ROC AUC), so it needs a gap of about 7 days[^split10].
   * **Experiments:** the split auditor measured the gap effect above; families spread in log loss (0.053 / 0.078 / 0.134). The rank of five families under both metrics across the three windows is measured in the consistency check below (2026-12-01).
   * **Consistency:** ROC AUC matches ember2024_malware_detection (as implemented), naticusdroid, ugr16 and website_phishing. A partial ROC AUC would be the third exception of its kind (after protein_model_quality_rf_pcp and huesken_sirna_efficacy), so it is a proposal to amend the paper-metric rule, not another exception[^p-exc]. It is decided on sorel's own facts, not together with ember2024[^met10]; here the source states a range, where ember's code fixes `max_fpr=5e-3`.
   * **Panel:** the critic and the domain practitioner want the partial ROC AUC at the paper's 1e-3; the advocate and the precedent checker keep the ROC AUC, since a bound picked from a range would be ours.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | ROC AUC (implemented) | the fallback for binary classification | the rule as written; matches ember2024 and three other security datasets; no gap needed | ranks near the ceiling; weights false positive rates no vendor operates at |
     | B | Partial ROC AUC, max_fpr=1e-3 | from context, the bound from the paper's sentence; a new library metric; a gap of about 7 days | scores where the decision is made; the domain practitioner's choice | an amendment of the paper-metric rule; new metric code; the bound is ours from a range; costs a week of training data |

   * **Recommendation:** A; the source gives no single bound, and the ROC AUC still separates families at low false positive rates. **Decision:** A or B?

   **Notes for the AI:** on B, add a partial ROC AUC (`max_fpr`) to the metric library with a reference check against `sklearn.metrics.roc_auc_score(max_fpr=1e-3)` (MET-13), declare it from context, draft the MET-5 amendment for the curator, set a gap of about 7 days in `Temporal`, re-run `dataset check` and the task and split probes, and restate the time feature's effect at 0.1% (-0.57 to +0.80 points) in issue 3.

   [^met5]: **MET-5** (Should): a paper's metric is the source's metric only when it is one deliberate choice; a paper that reports several metrics side by side without naming the one that decides has no unique original: declare the fallback.
   [^met10]: **MET-10** (Weigh): factors on a borderline call between the source's metric and the fallback, among them the ceiling (amended 2026-11-02: no family call).
   [^split10]: **SPLIT-10** (Should): when a label is known only some time after its row, a model refit at a window's
     start knows only the rows whose label had arrived; simulate that with a gap of about the label's delay.
   [^p-exc]: principles.md, Exceptions: a third exception of the same kind asks for an amendment of the rule.

   **Consistency check (AI, 2026-12-01):** in a recheck against main's rules, rule changes since the review panel and the sibling's move bear on this call: keep the recommendation A, or move to B?

   * **Problem:**
     - Since 2026-11-26 the weighing rule counts for a metric that scores the low false-positive region, which no metric of the library scores, and the work of adding it counts against no option[^c2-met10].
     - The two departures this issue counts (protein_model_quality_rf_pcp, huesken_sirna_efficacy) are now applications of the within-group metric rule, so B is no third exception and needs no amendment: it is a metric from context, weighed like any other[^c2-met18][^c2-met11].
     - A source that names a range of thresholds is scored by a threshold-free metric[^c2-met7], and "1 in 1000 or below" is the region a partial ROC AUC up to 0.1% integrates over, so the bound is the range's own end, not a point picked from it.
   * **Background:**
     - The paper says of its baselines that "there remains significant room for improvement, particularly at the lower false positive rates (which the large size of the SOREL-20M corpus now allows us to evaluate with confidence)" (Sec. 1), and it names EMBER's test set (200,000 files) as too small for that region "due to variance issues".
     - ember2024_malware_detection's issue 1 now recommends its partial ROC AUC (up to 0.5%, the bound of the authors' tuning code) in a consistency check of the same date; phreshphish_phishing_pages is scored in its low-rate region since 2026-11-26. Each call stays per dataset.
   * **Experiments:** from today's task probe on all 1,251,351 files (untuned models, 3 of 3 windows) and the README's windows:

     | Family | ROC AUC | log loss |
     |---|---|---|
     | LightGBM | 0.9974 | 0.052 |
     | random forest | 0.9964 | 0.077 |
     | linear | 0.9861 | 0.134 |

     | Window | Test files | Benign files | False positives at 0.1% |
     |---|---|---|---|
     | Mar-Apr 2019 | 89,466 | about 65,000 | about 65 |
     | Feb-Mar 2019 | 77,057 | about 54,000 | about 54 |
     | Jan-Feb 2019 | 99,209 | about 61,000 | about 61 |

     2026-12-01, five families fitted on each window's benchmark training sample (1M files, the oldest window
     985,619) and scored on all its test files (the same families and scripts as ember2024_malware_detection's run of
     the same date): the untuned linear model, random forest and LightGBM of the task probe, a larger LightGBM (1,000
     trees, 255 leaves) and an MLP (two hidden layers). Mean over the 3 windows, the range across them in brackets;
     partial ROC AUC up to a 0.1% false positive rate, standardised (`roc_auc_score(max_fpr=1e-3)`):

     | Family | ROC AUC | partial ROC AUC to 0.1% | TPR at 0.1% FPR | TPR at 1% FPR |
     |---|---|---|---|---|
     | LightGBM, larger | 0.9991 (0.9991-0.9992) | 0.979 (0.978-0.981) | 0.970 (0.969-0.972) | 0.989 (0.987-0.990) |
     | random forest | 0.9977 (0.9971-0.9981) | 0.967 (0.965-0.969) | 0.948 (0.946-0.950) | 0.974 (0.972-0.977) |
     | MLP | 0.9972 (0.9965-0.9976) | 0.948 (0.939-0.954) | 0.955 (0.954-0.956) | 0.981 (0.979-0.983) |
     | LightGBM, untuned | 0.9971 (0.9968-0.9974) | 0.942 (0.933-0.950) | 0.918 (0.907-0.933) | 0.966 (0.966-0.967) |
     | linear | 0.9852 (0.9845-0.9856) | 0.571 (0.546-0.594) | 0.352 (0.223-0.445) | 0.862 (0.844-0.876) |

     Per window: Kendall tau between the five families' order by ROC AUC and by each low-rate score, and a bootstrap of
     the benign test files (500 resamples with replacement, the malicious files fixed): the share of resamples that
     keep the window's observed order of all five families.

     | Window | Benign files | Tau: partial AUC / TPR 0.1% / TPR 1% | Full order kept: ROC AUC / partial AUC / TPR 0.1% | Pair that swaps (share kept) |
     |---|---|---|---|---|
     | Mar-Apr 2019 | 65,345 | 0.8 / 0.6 / 0.6 | 100% / 94% / 97% | random forest over MLP in partial AUC (95%); MLP over random forest in TPR 0.1% (97%) |
     | Feb-Mar 2019 | 54,072 | 0.8 / 0.8 / 0.8 | 100% / 58% / 99% | untuned LightGBM over MLP in partial AUC (58%) |
     | Jan-Feb 2019 | 61,493 | 1.0 / 0.8 / 0.8 | 100% / 71% / 99% | MLP over untuned LightGBM in partial AUC (71%) |

     Reading: the low-rate scores and the ROC AUC agree on the top (larger LightGBM) and the bottom (linear) in every
     window and every resample; they differ only in the middle, where the MLP moves up under the true positive rates.
     The ROC AUC spreads the four non-linear families over 0.002, the partial ROC AUC over 3.7 points (linear 0.57
     against 0.985). With 54 to 65 false positives in the region, the bootstrap SE of the partial ROC AUC is 0.001 to
     0.002 for the larger LightGBM and the random forest, 0.003 to 0.004 for the untuned LightGBM and 0.008 to 0.012
     for the MLP; only the MLP / untuned LightGBM pair swaps in a sizeable share of the resamples, in the two windows
     where the two are 0.003 to 0.004 apart (0.020 apart in the newest window, 99% kept).

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep A, the ROC AUC (implemented) | the fallback for binary classification | no bound to choose; every window holds enough benign files for it | the tree families are 0.001 apart; scores a region of the curve no vendor operates in |
     | b | Move to B, the partial ROC AUC up to a 0.1% false positive rate | declared from context, the bound from the paper's "1 in 1000 or below"; no amendment of the paper-metric rule | scores the region the paper names as the dataset's purpose; a kind of score the collection lacks; in line with ember2024_malware_detection's issue 1 as now recommended | 54 to 65 false positives bound the region in each window, fewer benign files than the EMBER test set the paper calls too small for it; the 1.3 to 3.0 points that the last 30 days' labels add at 0.1% then weigh on the test windows' gap (H) |

     Effort: a new library metric with its reference check, an effort note under today's rules, not a con.
   * **Recommendation:** b, as for ember2024_malware_detection: the ceiling, the new kind of score and the source's own stated purpose point to the low false-positive region, and the bound is the end of the range the source names; the noise from about 60 false positives per window was the open cost, and the resampling of the benign test files (2026-12-01) shows the families keep their order under it except one pair 0.003 to 0.004 apart. Unchanged after the run, and firmer: the partial ROC AUC spreads the families by points where the ROC AUC spreads them by thousandths, and the noise moves only near-ties. On b the gap stays the call of the windows (H), not of this issue. **Decision:** a or b?

   [^c2-met10]: **MET-10** (Weigh; factor added 2026-11-26): a metric that scores something no metric of the library scores (a fixed base rate, the low false-positive region, a top-k, a cost) counts for it, as it adds to what the benchmark tests; the work of adding it counts against no option. Also: when the call stays in doubt, the metric that adds diversity wins.
   [^c2-met18]: **MET-18** (Should): score inside the group when the actor works within groups; protein_model_quality_rf_pcp and huesken_sirna_efficacy, written as exceptions to the paper-metric rule before it, now enter on its conditions 1 and 2.
   [^c2-met11]: **MET-11** (Must): every metric has one origin; `context` where the source defines no unique metric but the task makes one obvious. Cases row MET-11, MET-12, MET-13: phreshphish_phishing_pages (`average_precision_at_base_rate`, in place of the fallback `roc_auc`).
   [^c2-met7]: **MET-7** (Should): a source that gives a range of costs or thresholds fixes no single one, so its task is scored by a threshold-free metric.

   **Andrej (2026-12-04, discuss):** Move to B, the partial ROC AUC up to a 0.1% false positive rate.

   **Resolved (2026-12-04, Andrej):** change, b (B): the partial ROC AUC up to a 0.1% false positive rate. `dataset.py`: `Metric.from_context("partial_roc_auc", params={"max_fpr": 0.001})`, the library's metric (McClish's standardised `roc_auc_score(max_fpr=...)`, already added with its reference check for ember2024_malware_detection), its reason citing the paper's "1 in 1000 or below", the three families' spread and the resampling; the note on ember2024_malware_detection names the new metric. No amendment of the paper-metric rule (the consistency check: a metric from context, not a third exception). The gap stays the 90 days of H. The record has the CC line.

3. **Keep the first sighting to the minute, or floor it to the day?**

   * **Problem:**
     - The hour and weekday of `first_seen` alone separate the classes at ROC AUC 0.605-0.626: ReversingLabs' feed rhythm, not a property of the file.
     - With the vector they add at most 0.0008 ROC AUC (the task gamer measured 0.0001-0.0002, within the noise of a random column), and move the true positive rate at a 0.1% false positive rate by -0.57 to +0.80 points.
   * **Effect on the task:** the time is known when the file arrives, so no rule is breached[^use6]; the rhythm belongs to one vendor's telemetry, now named in `fit_reason`[^use8].
   * **Experiments:** builder and claim auditor (200,000 files, untuned LightGBM, 3 windows); task gamer (hour, minute and weekday features: within noise).
   * **Consistency:** ember2024_malware_detection has the same open question for its submission time (its issue 2, A implemented); this is a linked item decided on sorel's facts, not a joint call.
   * **Panel:** the advocate keeps it (known at arrival, as ember2024's option A); the critic and the domain practitioner floor it to the day (it does not transfer to another vendor). It turns on who the actor is: the telemetry's owner (keep) or any vendor (floor).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep to the minute (implemented) | `first_seen` as recorded; the rhythm named in `fit_reason` | known at arrival; matches ember2024 as implemented | one feed's arrival rhythm stays as signal |
     | B | Floor to the day | the time feature keeps date and weekday | removes the hour; windows unchanged | the weekday rhythm stays; departs from ember2024 unless it floors too |

   * **Recommendation:** A, the time is known at the prediction point and the gain is within a method gap. **Decision:** A or B?

   **Notes for the AI:** on B, floor `first_seen` in `_clean` after the split column is read (the windows must keep their row counts), drop the rhythm sentence from `fit_reason`, re-run `dataset check` and the task probes.

   [^use6]: **USE-6** (Must): anything known at the prediction point is a legitimate input.
   [^use8]: **USE-8** (Must): write how closely the data mirrors the use case, its fit; an approximate fit names its gap.

   **Andrej (2026-12-04, ok):** We can assume that malware campaigns and benign software releases arrive at different hours and on different days. That signal is legitimate.

   **Resolved (2026-12-04, Andrej):** the ok mark: as implemented (A), `first_seen` to the minute stays a feature. No change to `dataset.py`.

4. **Keep the hashed blocks and histograms as plain numeric columns?**

   * **Problem:**
     - Besides the three decoded fields, the header and DLL characteristics, section, import and export names are hashed into bins, and the byte, byte-entropy and character histograms fill hundreds of columns.
     - All panel members agree to keep them; the call is the curator's because the builder raised it.
     - Only the malicious binaries are released, so this vector is the only representation of every file.
   * **Effect on the task:** about 97% of the features are hashed bins or histograms; detectors in the field (the authors' LightGBM and network) read them as columns.
   * **Experiments:** none needed; the authors' LightGBM reproduces its published ROC AUC on our vectors (0.982 against 0.981).
   * **Consistency:** ember2024_malware_detection ships its version 3 vector the same way; the bins are no spectrum (no physical axis)[^clean26].
   * **Panel:** all agree to keep them.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Plain columns (implemented) | the authors' vector as published | the field's representation; matches ember2024 | many low-information columns |
     | B | Declare them as feature groups | a grouped special feature | names the structure | no field default to encode them; departs from ember2024 |

   * **Recommendation:** A. **Decision:** A or B?

   [^clean26]: **CLEAN-26** (Should, by analogy): a spectrum ships as the source publishes it, one numeric column per
     position on its axis, and is declared as a special feature; hashed bins have no physical axis.

   **Andrej (2026-12-04, ok).**

   **Resolved (2026-12-04, Andrej):** the ok mark: as implemented (A), the hashed blocks and histograms stay plain numeric columns. No change to `dataset.py`.

5. **Accept the missing-value-sentinel warning with this text?**

   * **Problem:**
     - `dataset check` warns that -1 dominates four hashed bins (`imports_library_hash_030` is -1 in 56.1% of files).
     - The -1 is a signed count of EMBER's hashing trick (`user32.dll` hashes to that bin with sign -1), a real value, not a missing code.
   * **Effect on the task:** none; the warning is a process item.
   * **Experiments:** the builder traced the -1 values to the hashed names.
   * **Consistency:** ember2024_malware_detection proposes the same acceptance on the curator's yes[^clean10].
   * **Panel:** uncontested.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept with the builder's text | written into `dataset.py` on yes | the check is clean; the reason is recorded | none found |
     | B | Leave it unaccepted (implemented) | the warning stays in the README | none found | an open warning on a value that is real |

   * **Recommendation:** A. **Decision:** accept the warning with this text, yes or no?

   **Notes for the AI:** on yes, add `accepted_check_warnings = {"dataset_missing_value_sentinel": "the -1 values are signed counts of EMBER's hashing trick (FeatureHasher alternate_sign: user32.dll hashes to imports_library_hash_030 with sign -1), not a missing code"}` to `dataset.py` and re-run `dataset check`.

   [^clean10]: **CLEAN-10** (Should): convert proxy missing values (`-1` among them) to real missing values when the
     encoding can be inferred; keep a code and say why when it means something.

   **Answer (AI, 2026-12-01):** in a recheck against main's rules, today's `dataset check` on the re-downloaded data gives the same warning on the same four columns; the counts and the hashing back the acceptance (A), and the issue stays open for your yes or no.

   - Each column takes -1 next to 0 and other counts, and the -1 is the negative sign of one common name in EMBER version 2's signed hashing (checked with the same hasher): `user32.dll` for the imported libraries, `LOCAL_SYMS_STRIPPED` for the header characteristics, the "." that opens most section names (the entry section's name is hashed by its characters) and `MEM_EXECUTE` for the entry section's properties.
   - A missing code would not take -2 or lower in the same column, nor differ this much between the classes.

     | Column | Name with sign -1 | -1 | 0 | -2 or lower | above 0 | -1 among benign / malicious |
     |---|---|---|---|---|---|---|
     | `header_characteristics_hash_4` | `LOCAL_SYMS_STRIPPED` | 53.5% | 46.5% | 0.0% (min -2) | none | 32.7% / 74.7% |
     | `section_entry_name_hash_03` | the character "." | 80.2% | 19.8% | 0.0% (min -6) | 0.0% (max 2) | 91.9% / 68.2% |
     | `section_entry_props_hash_13` | `MEM_EXECUTE` | 93.9% | 4.5% | 1.6% | none | 96.7% / 90.9% |
     | `imports_library_hash_030` | `user32.dll` | 56.1% | 42.7% | 1.2% | 0.0% (max 2) | 44.8% / 67.6% |

     Counted on all 1,251,351 files of the prepared vectors, no model.

   **Andrej (2026-12-04, change):** Option A: Accept with the builder's text.

   **Resolved (2026-12-04, Andrej):** change, A (yes): `dataset.py` gains `accepted_check_warnings` with `dataset_missing_value_sentinel`, the builder's text extended by the three other columns' names with sign -1 (the Answer of 2026-12-01). The record has the CC line.

6. **State the near copies across the windows as natural look-alikes, with their share?**

   * **Raised (AI, 2026-12-01):** in a recheck against main's rules: the rule on repeats of a unit the data does not record, added since the review panel, asks for a verdict and the share of test rows with a look-alike in training in the notes.
   * **Problem:**
     - The notes count only exact copies of the vector (0 to 2 test files a window), while malware comes in families of near-identical variants that the release does not label: in today's leak probe the nearest training file has the test file's label for 99.6% of the closest tenth of the test files (93.1% of all; first split).
     - The definition gives no verdict on these look-alikes and no share, where ember2024_malware_detection states both (56% of benign and 26% of malicious test files with an earlier near copy, kept as the task).
     - naticusdroid_android_permissions_dataset was retired because test malware had unrecoverable family siblings in training, so the verdict is a curator's call, not a formality.
   * **Background:** the release has no family label and no similarity hash (the 11 behaviour tags are detection-name tokens and leave as label-side), so the families cannot be recovered; the split is temporal, and a detector does meet new variants of families it was trained on.
   * **Effect on the task:** under a temporal split a known family's new variant is what the use case scores, as in ember2024_malware_detection; naticusdroid's split was random, which put siblings of the same moment on both sides. The share bounds how much of the 0.997 comes from recognising families.
   * **Experiments:** today's leak probe (all 1,251,351 files; the copies over the 3 windows, the neighbours on the first split):

     | Measure | Value |
     |---|---|
     | Test files with an exact copy of the vector among training files | 0.0% |
     | Label agreement with the nearest training file, closest tenth | 0.996 |
     | Label agreement with the nearest training file, all | 0.931 |
     | Each file's distance to its nearest other file alone (no label), ROC AUC | 0.662 |

     2026-12-01, the share (option C): for every test file of each window, its nearest file among the window's
     benchmark training sample (the 1M files a benchmark fits on), exact Euclidean search in the leak probe's
     neighbour space (2,313 numbers standardised on the training sample, the 8 categoricals one-hot; the first
     sighting left out, as a near copy is the file's content, not its date). The nearest file's label agreement by
     distance is flat at 99.8% below 0.5 in every window, then 98.1-99.1% from 0.5 to 3, 97-98.5% from 3 to 8 and 92-95%
     beyond 10, so a near copy is a nearest training file within distance 0.5 (typical nearest distance 5.2-5.5).
     Scores of the untuned LightGBM on all test files, without the files with a near copy, and on those files only:

     | Window | Test files with a near copy (benign / malicious) | Label agreement of the near copy | ROC AUC: all / without / near copies only | Partial ROC AUC to 0.1%: all / without |
     |---|---|---|---|---|
     | Mar-Apr 2019 | 20.0% (18.6% / 23.8%) | 99.8% | 0.9968 / 0.9961 / 0.9990 | 0.933 / 0.934 |
     | Feb-Mar 2019 | 20.8% (18.5% / 26.3%) | 99.8% | 0.9971 / 0.9966 / 0.9985 | 0.942 / 0.938 |
     | Jan-Feb 2019 | 21.3% (18.3% / 26.2%) | 99.8% | 0.9974 / 0.9968 / 0.9991 | 0.950 / 0.943 |

     Without the near copies the untuned LightGBM loses 0.0005 to 0.0007 ROC AUC (3 of 3 windows; benign-bootstrap SE
     of a window's ROC AUC below 0.0001) and -0.001 to 0.006 of the partial ROC AUC (its SE 0.003 to 0.004). The other
     families lose 0.0003 to 0.0015 ROC AUC and 0.005 to 0.018 partial ROC AUC (the linear model, the random forest and the MLP most),
     and the order of the five families (issue 2) is the same with and without them in every window, under both
     metrics. At a looser distance of 3 (agreement 99.2-99.4%) the share is 40% (36-37% of benign, 47-48% of malicious
     files) and the untuned LightGBM without them scores 0.9963-0.9968 ROC AUC. The share counts look-alikes in the
     training sample only: in the two newer windows the files older than a year are not in it.

   * **Consistency:** ember2024_malware_detection (near copies kept as the task, with the share and the score with and without them); naticusdroid_android_permissions_dataset (retired, random split)[^i6-split25]. The verdicts the rule allows are natural, an entity fix, a temporal fix and not recoverable[^i6-leak42].
   * **Panel:** the domain practitioner named the nearest-neighbour agreement as family memorisation, "real but flatters the model"; no issue was raised.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Exact copies only (implemented) | the notes state the exact copies, no verdict on near copies | nothing to run | no verdict or share where the rule asks for one; differs from ember2024_malware_detection |
     | B | Natural verdict with the probe's numbers | a note: near variants of earlier files are what a deployed detector meets, the temporal split tests them, with the nearest-neighbour agreement above | the verdict is written; no run | no share of test files with a look-alike, which the rule names |
     | C | Natural verdict with a measured share | as B, plus the share of test files whose nearest earlier file lies within the distance of near copies, and the ROC AUC of the files with and without one | the rule's share; the same form as ember2024_malware_detection | the near-copy distance is ours (no similarity hash in the release) |
     | D | Not recoverable: retire | as naticusdroid_android_permissions_dataset | no family memorisation in any score | the split is temporal, so the variants are the use case; drops the largest public static-detection table |

     Effort for C: a nearest-neighbour run over the vectors on the cluster (done 2026-12-01, see Experiments).
   * **Recommendation:** C: the families are what a detector meets after its refit, so the look-alikes are natural under the temporal split, and the share with the split of the score shows how far family recognition carries it, as ember2024_malware_detection does. Unchanged after the 2026-12-01 run: a fifth of the test files has a near copy, and leaving them out costs under 0.001 ROC AUC and changes no family's place, so family recognition does not carry the score. **Decision:** A, B, C or D?

   **Notes for the AI:** on B or C, add a note after the exact-copies note in `curation_comments` with the verdict (natural, LEAK-42, SPLIT-13) and the numbers; on C, first measure on the cluster for each window the distance from every test file to its nearest earlier file (standardised vector, a sample of the train side as in the leak probe), pick the near-copy distance where the nearest file's label agreement stops rising, and report the share by class and the ROC AUC of untuned LightGBM with and without those files. On D, retire with the marker the curator names. Re-run `dataset check`.

   [^i6-leak42]: **LEAK-42** (Must): repeats of a unit the data does not record get one of four verdicts (natural, entity fix, temporal fix, not recoverable), stated in the notes with the evidence of the three link tests; for natural look-alikes the split stays and the notes give the share of test rows with a look-alike in training.
   [^i6-split25]: **SPLIT-25** (Must): when the real groups matter and cannot be recovered, never group on a guess; retire the dataset when what stays still rewards recognising an unrecorded group. Cases row: naticusdroid_android_permissions_dataset (malware families, retired). SPLIT-13 (Should): an entity that recurs across the cutoff of a temporal task is part of the task when the model predicts for known entities.

   **Andrej (2026-12-04, change):** Option C: Natural verdict with a measured share.

   **Resolved (2026-12-04, Andrej):** change, C: a note after the exact-copies note in `curation_comments` states the near copies as natural look-alikes (LEAK-42, SPLIT-13) with the measured share (20.0%, 20.8% and 21.3% of the test files within distance 0.5 of a training file, by class 18.3-18.6% benign and 23.8-26.3% malicious, label agreement 99.8%) and untuned LightGBM's ROC AUC and partial ROC AUC with and without them (Experiments of 2026-12-01), the looser distance's 40%, and the comparison with ember2024_malware_detection and naticusdroid_android_permissions_dataset. The record has the CC line.

7. **Keep the 90-day gap before each test window, or shorten it to 60 or 30 days?**

   * **Problem:**
     - Under the partial ROC AUC the curator chose on 2026-12-04, the gap is the largest lever in the task: training up to the window's start scores 0.016 to 0.033 higher than the 90-day gap, and a 30-day gap 0.010 to 0.013 higher, more than the 0.008 that separates model families, while the only cost measured before the sign-off was 0.00006 to 0.0007 ROC AUC, for no gap against a 30-day gap at equal training size.
     - The release dates no label, so the 90 days are inferred: EMBER2024's 90-day label pull for the same kind of label supports them, while the published timing of first detections (93% of malware detected by some engine within a month) points to about a month.
     - The gap is set by the label's delay, not by its cost[^i7-s10], so the question is which delay the evidence supports for a label that is malicious at five or more vendor detections and benign at none or one.
   * **Reopens:** the windows (H), settled by Andrej on 2026-12-03 (a gap is required where some training labels would not yet be known, option D, 90 days) and on 2026-12-04 (D, the gap stays 90 days)[^i7-h].
   * **Background:**
     - A file is benign in this release when at most one vendor flags it, so the benign label is the absence of detections, and it is the one that needs time: a file still undetected at a refit trains as benign even if vendors flag it later.
     - The labels were set once, in December 2020, by Sophos's unpublished rules; the release's index holds the first sighting only, no label date.
     - 90 days is also the longest gap at which all three windows keep at least half of the files for training (120 days leaves the oldest window 45.0%), a ceiling from the training floor, not a measured delay[^i7-s14].
   * **Effect on the task:** a shorter gap lets each refit train on the newest 30 to 60 days of files, which drift month by month, so the scores rise; if the real delay is longer than the gap, the train sides hold benign labels that a refit at the window's start could not yet hold.
   * **Experiments:** partial ROC AUC up to a 0.1% false positive rate (higher is better), the gain of a shorter gap over the 90-day gap per window; the first round's number is in the ROC AUC, the metric declared then, and for a 30-day gap; the 90-day gap's cost was not measured before the sign-off.

     | Comparison | First round (H) | Second round | Runs | Source |
     |---|---|---|---|---|
     | no gap against 30 days, at equal training size | +0.00006 to +0.0007 ROC AUC; +1.3 to +3.0 points of the true positive rate at 0.1% | not re-run | 200k training files, 2 seeds, 3 windows | first round (H) |
     | no gap against 90 days | not measured | +0.016 / +0.019 / +0.030 (seed 0), +0.033 / +0.026 / +0.028 (seed 1) | LightGBM, 200k training files, 2 seeds, test on 5/16 of the release's files | devil's advocate |
     | no gap against 90 days | | +0.021 / +0.021 / +0.027 | untuned LightGBM, 200k training files, 1 seed, shipped windows | domain practitioner |
     | 30 days against 90 days | | +0.010 to +0.013 over the 3 windows | LightGBM (300 trees), shipped windows, against 2 seeds of the 90-day model | task gamer |
     | spread of the same model across seeds or samples | | 0.002 to 0.011 (devil's advocate); about 0.004 (task gamer); about 0.005 (domain practitioner) | | as named |

     | Source on the delay | What it reports | Points to |
     |---|---|---|
     | Damballa (2015), via Miller et al. (2016) | 93% of malware detected by some engine within a month, 7% not | about a month for the first detection; 7% of malware still on the benign side after 30 days |
     | Zhu et al. (2020) | a threshold of several engines is stable "much sooner" than single engines; ten papers wait four weeks | about a month |
     | Miller et al. (2016) | labels revealed 1 to 4 weeks after first submission | 1 to 4 weeks |
     | EMBER2024 (Joyce et al., 2025), ember2024_malware_detection | malicious at five or more engines, benign at none, from detections pulled 90 days or more after submission | 90 days, by that release's construction |
     | This release | no label date | nothing |

   * **Unknown:** dated detection histories for SOREL's labels would settle the delay; the release has none.
   * **Consistency:** ember2024_malware_detection waits 90 to 91 days for the same kind of label; A keeps the two malware datasets consistent, while B or C would need a fact that sets SOREL's label apart, and none is known.
   * **Panel:**
     - Advocate: the benign label is the absence of detections, a month leaves 7% of eventual malware on that side under a one-engine count and more under a five-vendor count, the rule admits a sibling's protocol as evidence, and no source gives 60 days.
     - Critic: Damballa, Zhu et al. and Miller et al. point to about a month, EMBER2024's 90 days is a construction and not a measured delay, 90 coincides with the floor's ceiling, and a second curator could take 60 days on the same evidence; asks for the reopening, not for a shorter gap.
     - Domain practitioner: 90 days is defensible for this label definition and "conservative against a vendor's in-house pipeline"; the task gamer names the delay as the fact that decides whether its 30-day gain is a flaw.
     - Devil's advocate: the decision stands on unchanged delay evidence; the cost must be restated in the declared metric.
   * **Reflection:** a weighing the new numbers make visible, not a rule error: the only cost in front of the sign-off was a 30-day gap's, in the ROC AUC, which the same review dropped on 2026-12-04, so the length looked free; the delay evidence itself has not changed.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 90 days (implemented) | train on files first seen 90 days or more before each window: 677,516 / 776,948 / 882,220 files (54.1 / 62.1 / 70.5%) | covers the benign files still undetected a month on; the delay EMBER2024 uses for the same kind of label; consistent with ember2024_malware_detection | the costliest gap in the declared metric; the only source for 90 days is a sibling's protocol; equals the longest gap the training floor allows |
     | B | 60 days | train on files first seen 60 days or more before each window: 776,948 / 882,220 / 985,619 files (62.1 / 70.5 / 78.8%) | between the two kinds of evidence; every window above half of the files | no published delay supports 60 days; its cost is not measured (between A and C); departs from ember2024_malware_detection |
     | C | 30 days | train on files first seen 30 days or more before each window: 882,220 / 985,619 / 1,084,828 files (70.5 / 78.8 / 86.7%) | the four weeks the field waits for detections to settle; each refit learns from two more months of the newest files | about 7% of eventual malware is still undetected after a month and trains as benign; a five-vendor label forms later than the first detection; the newest train side passes the 1M row budget, so the dataset becomes a `_1m` version again; departs from ember2024_malware_detection |

   * **Recommendation:** A: the label at risk is the benign one, and a month leaves 7% of eventual malware on that side under a one-engine count, more under a five-vendor count, while B rests on no source; whatever is chosen, the gap's cost is restated in the declared metric in the splits comment. **Decision:** A, B or C?

   **Notes for the AI:**
   - B: `TemporalSplits(window=30, unit="days", cutoffs=(...), gap=60)`; every train side stays under the row budget, the dataset ships whole.
   - C: `gap=30`; the newest train side (1,084,828) passes the 1M budget, so the folder and `unique_name` take `_1m` again (the row-budget check asks for it); the default sampler then sub-samples that side.
   - Every option: rewrite the gap sentences and the gap's cost in the declared metric (the table above) in `splits_comment`, the train sides in `task_summary.split` and the sample note, the ember2024 note's gap comparison, and a CC line; run `dataset check` and `dataset windows`, and confirm the train shares above.

   [^i7-h]: Andrej, 2026-12-03, on H: "Whenever we can infer that the target for some samples would not yet be known, we should not ship a task without a gap ... Try to infer the right gap based on realistic target delay for the task, whenever the source gives no information about it."; 2026-12-04: D, the gap stays 90 days.
   [^i7-s10]: **SPLIT-10** (Must): train as deployed; the gap is the target's delay, which holds whatever a measurement shows; where the source gives no delay, infer it from how the target is made and cite the evidence (published timing for the same kind of label, a sibling dataset's protocol, the reporting rules).
   [^i7-s14]: **SPLIT-14** (Must): every window trains on at least 50% of the data; under 50%, down to 30%, only as the curator's exception. **SPLIT-15** (Must for the newest window): walking back from the newest window needs its reason.

   **Andrej (2026-12-12, ok):** As implemented (A).

   **Resolved (2026-12-12, Andrej):** the ok mark: as implemented (A), the gap stays 90 days. `dataset.py`: the splits comment now gives the gap's cost in the declared metric (no gap against 90 days +0.016 to +0.033 partial ROC AUC, a 30-day gap +0.010 to +0.013, measured on the sixteenth of prefix 0) and that the gap follows the label's delay, not its cost, and the floor sentence (an earlier window or a 120-day gap trains on 44.3% of the two sixteenths). With issue 9's four sixteenths (since 2026-12-13) the train sides are 2,598,196 / 2,994,046 / 3,413,037 files (53.3% / 61.4% / 70.0% of 4,876,749), oldest window first, and an earlier window or a 120-day gap trains on 43.9%; the shares in the options table above are those of the sixteenth.

8. **Mark the missing 2-4-detection files `Selection Bias`, together with ember2024_malware_detection?**

   * **Problem:**
     - The release holds no file with 2 to 4 vendor detections (benign files have 0 or 1, malicious ones 5 to 28), so the files between the two labels, which a deployed detector meets (adware, potentially unwanted programs, fresh droppers), never reach the task.
     - The record treats this only as an approximate fit and never asked whether the marker for rows not drawn from the population the use case predicts for applies[^i8-sel]; ember2024_malware_detection, which discards files of 1 to 4 detections, has the same gap and no marker either.
     - The marker is not set where the selection is how the label comes to exist in every dataset of the task[^i8-no], and the panel splits on whether a threshold label's empty band is such a case.
   * **Background:**
     - The marker is a concern flag: it names the gap and leaves the verdict and the approximate fit as they are; `fit_reason` says the test "holds only clear cases", which holds for the malicious side only; with any option it is corrected to say that the benign files the metric reads are mostly files one vendor flags.
     - Every public release of this task draws the same empty band (EMBER 2017/2018, EMBER2024, SOREL); a vendor's in-house verdict on the excluded files exists but is not published.
   * **Effect on the task:** the declared metric reads the benign class's edge next to the empty band: most benign files that score above the threshold at a 0.1% false positive rate are files one vendor flags, against under half of all benign files; the order of the model families is the same with and without them, so no comparison depends on it.
   * **Experiments:** five families on the shipped windows (devil's advocate; 3 windows, test on the shipped sixteenth and on 5/16 of the release's files, one seed); detection counts over the whole release (claim auditor).

     | Measure | Value | Source |
     |---|---|---|
     | Files with 0 / 1 / 2-4 / 5-9 detections in the release | 5,318,591 benign / 4,443,586 benign / none / 470,997 malicious | claim auditor |
     | Benign files above the threshold at 0.1% with one detection, tree families | 77-97% | devil's advocate |
     | the same, MLP | 59-66% | devil's advocate |
     | Benign test files with one detection (base) | 43-46% | devil's advocate |
     | Partial ROC AUC with the one-detection benign files left out, tree families / MLP | +0.003 to +0.016 / +0.03 to +0.07 | devil's advocate |
     | Order of the five families with and without them | the same in every window | devil's advocate |

   * **Consistency:**
     - Marked for "only typical or confirmed cases": sarcoma_methylation_classification, superconductivity, eryhemato_squamous_disease; the no-marker cases (only granted loans have a repayment outcome, Andrej 2026-10-15; only patients referred for angiography have its result, heart_disease) have no outcome at all for the excluded rows, while here the excluded files have detections and only the release's threshold drops them.
     - ember2024_malware_detection's review carries the same question (its issue 7: A no marker, implemented; B the marker); the two are decided once, the same way.
   * **Panel:**
     - Critic, for B: the files exist and a deployed detector meets them, so "only typical or confirmed cases" fits; the ember2024 advocate concedes the marker there and its precedent checker recommends it on both records.
     - Advocate, for C: the band is how the threshold label comes to exist in every public release of the task, and a vendor's in-house verdict on those files is another target; the concern is already named in the fit.
     - Mediator: sorel does not differ in kind from ember2024; its band is narrower (one-detection files stay as benign), which moves the selection's edge into the benign class the metric reads, not out of the task.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Nothing (implemented) | the question stays unanswered | no change | the question the marker asks is left open on both records |
     | B | `Selection Bias` on sorel and ember2024_malware_detection | both records take the marker; the evidence (the empty band, the false positives at 0.1%) goes into the record; the fit stays approximate | the files exist and a detector meets them; follows the "only typical or confirmed cases" precedents; one call for both malware datasets | the band is the field's convention in every public release; the marker changes no score |
     | C | No marker, one line on both | a line in each record and `fit_reason` citing the label-making clause | no tag change; the reason is written | extends a clause whose cases have no outcome for the excluded rows |

   * **Recommendation:** B, decided once for both records and the same as ember2024_malware_detection's: the excluded files have detections and a deployed detector meets them; the marker is a concern flag and changes no verdict, and C is reasonable if the curator reads a threshold label's empty band as the label's making. **Decision:** A, B or C?

   **Notes for the AI:**
   - B: add `Selection Bias` to the tags of this record and of ember2024_malware_detection, with an Assessment line giving the evidence (the empty 2-4 band, the 77-97% one-detection false positives at 0.1%, the family order unchanged without them) and a CC line; `fit_reason` names the gap (with the one-detection correction of the text fixes); no change to the data.
   - C: one line in each record (and in each `fit_reason`): no marker, since the 2-4 band is how the threshold label comes to exist in every public release of the task; a CC line.
   - Either way, apply the same option to ember2024_malware_detection's issue in the same change.

   [^i8-sel]: selection.md, "Selection bias": rows not drawn from the population the use case predicts for (among them only typical or confirmed cases) are marked `Selection Bias`, a concern flag; the fit is approximate when the real setting does not share the bias; the marker stays either way. **USE-8** (Must): write how closely the data mirrors the use case; an approximate fit names its gap.
   [^i8-no]: selection.md, "Selection bias", No marker when: "the selection is how the label comes to exist, so every dataset of the task has it (only granted loans have a repayment outcome, Andrej 2026-10-15; only patients referred for angiography have its result, `heart_disease`)".

   **Andrej (2026-12-12, change):** Option B: Selection Bias on sorel and ember2024_malware_detection.

   **Resolved (2026-12-12, Andrej):** B, on both records (ember2024_malware_detection's issue 7, B): the record takes `Selection Bias`. The excluded files have a true class and reach a deployed detector, unlike rows that have no outcome. `dataset.py`: `fit_reason`, the label decision and the anomaly note now say the test holds clear cases on the malicious side only, while the benign files the scored region reads are mostly files one vendor flags, and name the marker; no change to the data. The Assessment line gives the evidence (the empty 2-4 band, 77-97% of the benign files above the threshold at 0.1% with one detection, the family order unchanged without them; measured on the sixteenth before issue 9).

9. **Keep the 1-in-16 sample of the release, or build a larger one?**

   * **Problem:**
     - The definition keeps the files whose SHA-256 begins with 0 (1,251,351 of 19,389,877) before the split, and the curator's ok on issue 1 (2026-12-04) kept it over another prefix and over an eighth of the release (issue 1's C), but that option gave the memory as 50+ GB, not measured, and the gain as twice the training rows, not the test windows' resolution; two days earlier the same curator moved cesnet_quic22_service_classification from a hash sample to its whole release.
     - The fact that sets sorel apart is memory: the dataset check of the sixteenth peaked at 230 GiB (2,381 columns against cesnet's 134), so the whole release (2.6 to 3.7 TB, scaled linearly) exceeds the largest node of 739 GB, where cesnet's whole release needed 436 GiB.
     - What the sample costs is the test windows' resolution, not training rows: 54 to 65 false positives bound the scored region in each window, so families closer than about 0.006 are not reliably ordered.
   * **Reopens:** issue 1, settled by Andrej on 2026-12-04 as option A over C, an eighth from two in-band prefixes (the ok mark: prefix 0 with its corrected text)[^i9-i1].
   * **Background:**
     - The definition's stated reason is "the whole release would take 185 GB"; the measured peak at a sixteenth is 230 GiB, and the cost is not stated.
     - cesnet's scarcity was of another kind: its 1-in-20 sample left 1.4 to 2.6 flows of the rarest service on some test days; here each window keeps 54,072 to 65,345 benign files.
     - cesnet's issue said "no other v0.2 definition samples before its windows", which this record contradicts; it is corrected once this issue is decided.
   * **Effect on the task:** the order of model families 0.008 or more apart holds on what ships; pairs within about 0.006 (the record's MLP against untuned LightGBM) swap in many resamples; a larger sample narrows that, and the training sides are large either way.
   * **Experiments:** partial ROC AUC up to 0.1%, a bootstrap of the benign test files (300 resamples), five families fitted once on 200k training files per window (devil's advocate).

     | Measure | Shipped sixteenth (test as shipped) | 5/16 of the release's test files | Source |
     |---|---|---|---|
     | Benign files per window | 54,072-65,345 | 268k-322k | devil's advocate |
     | Bootstrap SE of the partial ROC AUC, tree families | 0.0024-0.0063 | 0.0010-0.0029 | devil's advocate |
     | Resamples keeping the five families' order (3 windows) | 100% / 94% / 94% | 100% / 100% / 100% | devil's advocate |
     | Effect of removing the prefix-0 benign excess (issue 1), LightGBM with 500 trees, 2 seeds x 3 windows | -0.013 to +0.009 (mean +0.002), seed spread up to 0.011 | | devil's advocate |

     | Build | Memory | Source |
     |---|---|---|
     | Sixteenth, dataset check (as shipped) | 230 GiB peak | devil's advocate (scheduler accounting) |
     | Two sixteenths | 460-700 GB, scaled | devil's advocate |
     | Whole release | 2.6-3.7 TB, scaled; largest node 739 GB | devil's advocate |
     | cesnet_quic22_service_classification, whole release | 436 GiB peak | devil's advocate |

   * **Consistency:** departs from cesnet_quic22_service_classification (whole release, Andrej 2026-12-02) on the memory fact; A records it as an exception to the row-budget protocol, which keeps every train row and caps only the test side[^i9-rb], and cesnet's sentence is corrected.
   * **Panel:**
     - Precedent checker (without the review): the sample departs from cesnet and no curator weighed the pair; a memory test first, then keep it if the whole release is out of reach.
     - Devil's advocate: the whole release is not buildable; the decision is weakened, since its reason must be the memory fact and its cost the test resolution.
     - Advocate: the resolution is the inherent cost of the only buildable choice and needs no issue; a 2/16 sample is "a reasonable alternative ... a reopen at most".
     - Critic: concedes the sample; asks that a larger sample be put to the curator, since the cesnet weighing went the other way.
   * **Reflection:** evidence missing: issue 1's C put a larger sample with an unmeasured memory estimate (50+ GB) and twice the training rows as its gain, while issue 2 named the 54 to 65 false positives as a cost of the metric, so no option linked a larger sample to the test resolution; cesnet's consistency sentence missed this record.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | A sixteenth, prefix 0 (implemented) | keeps 1,251,351 files; the sample note gives the memory fact and the test resolution; recorded as an exception to the row-budget protocol | builds in 230 GiB; all history since 2017 trains every window; the order of families 0.008 or more apart holds | bootstrap SE about 0.003 per family; pairs within about 0.006 not reliably ordered; departs from cesnet on a stated fact |
     | B | Two sixteenths | prefix 0 and one in-band prefix (not prefix 1, which shares prefix 0's benign batches, issue 1), about 2.4M files, as a `_1m` version | SE about 1/sqrt(2) of A (not measured); closer to cesnet's choice | 460-700 GB, at the edge of the 739 GB node; every count, note and probe redone; the train sides pass the 1M budget and are sub-sampled by the benchmark |
     | D | A sixteenth before the test windows, five in them | prefix 0 for files first seen before 12 January 2019, prefixes 0-4 from then on; about 1.85 times the rows | the 5/16 test resolution measured above (SE 0.0010-0.0029, order kept in every resample); train sides unchanged; every window under the 500k test budget | a sampling rate that changes at the test cut, a protocol no definition uses; about 425 GiB, scaled, not measured; every test count redone |
     | C | Whole release | 19,389,877 files as a `_1m` version | the protocol cesnet follows | 2.6-3.7 TB, not buildable on today's nodes |

     C is listed only to record why it is out.
   * **Recommendation:** A, with the sample note rewritten (the measured memory, the test resolution, the shares of the shipped rows) and cesnet's sentence corrected; B is the reasonable alternative if the curator weighs the resolution as on cesnet, D if the test resolution alone is the concern. **Decision:** A, B, C or D?

   **Notes for the AI:**
   - A: rewrite the sample note in `curation_comments`: replace "the whole release would take 185 GB" with the measured fact (the check of the sixteenth peaks at 230 GiB; the whole release, 2.6-3.7 TB, exceeds the largest node, 739 GB), state the cost as test resolution (bootstrap SE about 0.003 per family at 0.1%), and use the shipped rows' shares (49.46% malicious against 51.16%); record the exception to the row-budget protocol; a CC line; correct the consistency sentence of cesnet_quic22_service_classification.
   - B: let `SAMPLE_PREFIX` take two prefixes (0 and an in-band one such as 8), add `_1m` to the folder and `unique_name`, re-run `_prepare_raw_files` on a high-memory node, `dataset check`, the leak, task and group probes, and recount every number of the notes, the splits comment and the review's issues 1, 2 and 6; the cesnet sentence as in A.
   - C: not buildable; no change.
   - D: let the prefix reader take a date-dependent prefix set (prefix 0 before 12 January 2019, prefixes 0-4 from then on); re-run `_prepare_raw_files` on a high-memory node, `dataset check`, `dataset windows` and the leak, task and group probes; recount the test-window numbers of the notes, the splits comment and issues 2, 6, 7 and 8; the cesnet sentence as in A.

   [^i9-i1]: Andrej, 2026-12-04, on issue 1 ("Keep the sample of files whose SHA-256 begins with 0, or switch to a prefix that matches the release?"): "It's a few percent of the training rows, the test windows are clean, so we just keep it."
   [^i9-rb]: definitions.md, "Larger than the row budget": the test side is capped in the container, the train side keeps every row available to it, and a benchmark sub-samples it. **EV-1** (Must): settle a disputed fact with the decisive experiment before asking the curator. principles.md, "Consistent judgement": a precedent with similar facts decided the other way is followed unless a fact sets the case apart, recorded as an exception.

   **Andrej (2026-12-12, change):** Option B: Two sixteenths.

   We go with the version that is the largest that still can be built on our hardware.

   **Answer (AI, 2026-12-12):** applied as marked, B, two sixteenths: the files whose SHA-256 begins with 0 or 8 (prefix 8 is in band with the release every month; prefix 1, which shares prefix 0's benign batches, is not taken), the same deterministic prefix rule as before. `dataset.py`: `SAMPLE_PREFIXES = ("0", "8")`, one prepared parquet file per prefix, the prefix reader and `release_counts` take both; the folder and `unique_name` are now `sorel_malicious_pe_1m` (every train side passes the 1M budget; the record keeps its name, `v2_path` points to the new folder); the 33 constant bins are still 0 in every file of both prefixes. Recounted: 2,460,058 files (1,251,351 + 1,208,707), 50.38% malicious against 51.16% for the release's files with a vector (prefix 0 49.46%, prefix 8 51.33%); train sides 1,317,104 / 1,515,533 / 1,725,654 (53.5% / 61.6% / 70.1%; oldest 65.0% malicious), test windows 198,421 / 153,190 / 176,213 files with 122,060 / 107,408 / 127,998 benign (oldest first), 206,580 files in no split, 250 unparsed files, 347 files in 123 exact-copy vectors. Measured memory: the dataset check peaks at 93 GiB, the leak and task probes at 312 GiB, against 739 GB on the largest node; the 460-700 GB of the options table was scaled, not measured, and overstated it. `dataset check`: 0 errors, 0 warnings after `fit_reason` was shortened (it ran with one warning, `fit_reason` 71 words, now 62). Task probe: LightGBM partial ROC AUC 0.924, random forest 0.905, linear 0.548 (flag `solved` on ROC AUC 0.996, as before); leak probe: all features 0.994, best single feature 0.842, no exact copies across the split. Every count of the notes, the splits comment, the metric reason and the task summary is rewritten; figures measured only on the sixteenth (near copies, first-sighting effect, gap cost, bootstrap SE, monthly shares) are dated to it. The numbers in issues 1, 2 and 6 are those of the sixteenth.

   **Answer (AI, 2026-12-12):** a fact for your reason ("the largest that still can be built on our hardware"), measured while applying B.
   * The 460 to 700 GB of the options table were scaled estimates. On the two sixteenths the measured peaks are 84 GiB to prepare the vectors, 93 GiB for `dataset check` and 312 GiB for the leak and task probes; the largest node has 739 GB.
   * Scaled from these, four sixteenths (about 4.9M files) would fit with the probes (about 620 GiB); the whole release would not (probes about 1.25 TB).

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Two sixteenths (implemented) | prefixes 0 and 8, 2,460,058 files | built and checked; every train side over 1M | half the size the hardware allows |
     | b | Four sixteenths | four prefixes in band with the release each month; re-prepare, `dataset check`, probes, recount | the largest that can be built, as your note asks | about 620 GiB at the probes, close to the node's limit; a few hours of rebuild |

   * Recommendation: b, as your note states the aim; a if two sixteenths is enough. Decision: a or b?

   **Andrej (2026-12-13, change):** Reply (b): Four sixteenths

   **Resolved (2026-12-13, Andrej):** reply (b), four sixteenths: the files whose SHA-256 begins with 0, 3, 8 or a, by the same deterministic prefix rule. 3 and a are the two prefixes whose benign and malicious counts a month stay closest to the median prefix (meta.db, months with 200 or more files a prefix); prefixes 3, 8 and a stay within 0.93 to 1.14 times the median every month, while prefix 1 reaches 1.40 and prefix 0 4.2 (the benign batches), so 1 is not taken. `dataset.py`: `SAMPLE_PREFIXES = ("0", "3", "8", "a")`; the folder and `unique_name` stay `sorel_malicious_pe_1m`; the 33 constant bins are still 0 in every file of the four prefixes. Recounted: 4,876,749 files (1,251,351 / 1,211,395 / 1,208,707 / 1,205,296), 50.83% malicious against 51.16% for the release's files with a vector; train sides 2,598,196 / 2,994,046 / 3,413,037 (53.3% / 61.4% / 70.0%; the oldest 65.9% malicious), test windows 396,553 / 305,132 / 350,500 files with 243,703 / 214,198 / 253,863 benign (oldest first; about 214 to 254 false positives at 0.1%), all under the 500k test budget; 411,527 files in no split; container 4,465,222 files; 489 unparsed files; 1,110 files in 411 exact-copy vectors. Measured memory: preparing the vectors 94 GiB, `dataset check` 180 GiB, the leak and task probes 611 GiB, against 739 GB on the largest node. `dataset check`: 0 errors, 0 warnings, 3 infos. Task probe: LightGBM partial ROC AUC 0.923, random forest 0.897, linear 0.563, flag `solved` (ROC AUC 0.996, as before); leak probe: all features 0.994, best single feature 0.838, no exact copies across the split. The sample note, the splits comment, the metric reason and the task summary give these counts; the counts of the Answer above are those of the two sixteenths, and the numbers in issues 1, 2 and 6 those of the sixteenth.

10. **Keep three test windows, or add a fourth from 13 December 2018 under a floor exception?**

   * **Problem:**
     - The reason the definition gives for the windows sitting in one quarter is the training floor ("a 120-day gap would leave the oldest 43.9%, and so would any earlier 30-day window at a 90-day gap (the windows cannot walk back further)"), which is still arithmetically true but no longer describes what a model is fitted on: a fourth window from 13 December 2018 trains on 2,141,307 files, whose newest year holds about 1.7M, so a benchmark would fit it on the same 1,000,000 rows as every other window.
     - A fourth window would add 411,527 test files and 242,113 benign ones, about a third more false positives in the region the metric scores, and would give a fold to the only files that are in no table today.
     - The three shipped windows together are the release's own test period; a window from 13 December 2018 tests on files the release puts in its validation period, and its train side is 43.9%, under the 50% floor[^i10-s14].
   * **Reopens:** the horizon, signed off by Andrej on 2026-12-04: "D, the gap stays 90 days; the windows are signed off. No change to `dataset.py`." What is new since then is the sample, which grew fourfold on 2026-12-13: at the sixteenth a fourth window trained on 563,592 rows, genuinely 36% fewer than the shipped windows and under the 1M budget, which is what the Horizon block's option C was rejected on ("few earlier months pass the half-the-files floor"); at four sixteenths every candidate down to 37.4% is above the budget, so the floor bounds the count of rows available, not the count a model sees.
   * **Effect on the task:** the scored region of each window is bounded by 214 to 254 false positives; a fourth window raises the total by about a third, which is the currency issue 11 is short of. It also adds a fold to every benchmark run and moves one window out of the release's own test period.
   * **Experiments:** candidate windows at the declared length and gap, full pass over the shipped sample.

     | Window start | Train rows | Share | Test rows | Test benign | Test malicious |
     |---|---|---|---|---|---|
     | 2019-03-13 (shipped) | 3,413,037 | 70.0% | 350,500 | 253,863 | 27.6% |
     | 2019-02-11 (shipped) | 2,994,046 | 61.4% | 305,132 | 214,198 | 29.8% |
     | 2019-01-12 (shipped) | 2,598,196 | 53.3% | 396,553 | 243,703 | 38.5% |
     | 2018-12-13 | 2,141,307 | 43.9% | 411,527 | 242,113 | 41.2% |
     | 2018-11-13 | 1,967,844 | 40.4% | 418,991 | 283,608 | 32.3% |
     | 2018-10-14 | 1,822,371 | 37.4% | 395,850 | 275,041 | 30.5% |

   * **Consistency:** `ember2024_malware_detection_1m` spreads its three windows over the year because its floor leaves room (its sides are 50.3% to 72.3%); its definition already names sorel as the case where the floor does not, "whose oldest window of the release's test set trains on 54%". Testing on the source's own test period is what the split rule prefers where the source has one[^i10-s19].
   * **Panel:** the critic offers the fourth window as the cheapest way to widen the scored region; the split auditor recommends keeping three and replacing the reason; the advocate does not take the offer up.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Three windows, honest reason (implemented) | the windows stay; the reason in the splits comment and in the record's Horizon block becomes the release's own test set, with one sentence that at this sample size the floor no longer bounds what a model is fitted on | no rebuild; the windows are the release's own test set; every side above the floor | the scored region stays at 214 to 254 false positives a window; 411,527 files stay in no table |
     | B | Four windows, floor exception for the oldest | a fourth window from 2018-12-13: train 2,141,307 (43.9%), test 411,527 with 242,113 benign | about a third more false positives in the scored region; tests the December feed; the files now in no table get a fold | the oldest window needs the curator's exception and its CC line; it tests the release's validation period; a fourth fold in every run; every count, note and probe redone |
     | C | Six windows, back to 2018-10-14 | three more windows at 43.9%, 40.4% and 37.4% | windows over two seasons rather than one quarter | four of six sit inside the release's own training and validation periods; two more exceptions; the task's run time doubles |

   * **Recommendation:** A. The three windows are the source's own test set, which is the reason that does not depend on our sample size, and the resolution issue 11 raises is better answered by measuring it than by adding a window that leaves the release's test period. B is the one to take if the curator weighs the scored region's size above staying inside the source's split. **Decision:** A, B or C?

   **Notes for the AI:**
   - A: rewrite the floor sentence in `splits_comment` and the Time frame bullet of the record's Horizon block: the three windows are the release's own test set (SPLIT-19) and windows 4 to 6 would test on files the release puts in its training and validation periods; add that at this sample size every candidate down to 37.4% still holds more than the 1M a benchmark fits on, so the floor no longer bounds the fit. No rebuild.
   - B: `cutoffs=("2018-12-13 07:54:00", "2019-01-12 07:54:00", "2019-02-11 07:54:00", "2019-03-13 07:54:00")`; the CC line records the SPLIT-14 exception for the 43.9% side with its reason; rebuild, `dataset check`, `dataset windows`, the leak, task and group probes; recount the window and train-side numbers in `splits_comment`, `task_summary.split`, the sample bullet, the metric reason's false-positive counts and the record's Horizon block; the 411,527 files are then rows, so the row count of the task summary changes with it.
   - C: as B with three more cutoffs and three exceptions.

   [^i10-s14]: **SPLIT-14** (Must): every window trains on at least 50% of the data; under 50%, down to 30%, only as
     the curator's exception with its CC line. **SPLIT-15** (Must for the newest window): walking back from the newest
     window needs its reason.
   [^i10-s19]: **SPLIT-19** (Should): where the source splits its own data, test its split first and prefer it when it
     is valid.

   **Andrej (2026-12-16, ok):** as implemented, option A.

   **Resolved (2026-12-16, Andrej):** A: the three windows stay, and both the splits comment and the record's Horizon block now give the reason that holds whatever we sample — the three windows are the release's own test set, and a fourth would test files the release puts in its validation and training periods — with the note that at this sample size the training floor bounds nothing, since every candidate down to 37.4% of the files still holds more than the 1,000,000 rows a benchmark fits on. The scored region stays at 214 to 254 false positives a window and the 411,527 files between the oldest train side and its window stay in no table. No rebuild.

11. **What resolution does the metric reason state, and measured on what unit?**

   * **Problem:**
     - The metric reason gives the bootstrap standard error of the partial ROC AUC measured on the sixteenth of prefix 0 (0.0024 to 0.0063 per tree family, with pairs within about 0.006 not reliably ordered) and on 5/16 of the release (0.0010 to 0.0029), and then says "this sample is close to the latter (not measured)"; no bootstrap of any kind has been run on the three windows that ship.
     - That bootstrap resamples benign test files one at a time, while each shipped window holds 2 to 5 all-benign near-copy groups that are individually larger than the whole false-positive budget the metric allows (largest 494 against a budget of 214 to 254), and 11.7 to 13.6% of each window sits in within-window groups that are 99.9 to 100% label-pure, so files in a group enter or leave the scored region together and are not independent draws.
     - The group is our key, not the release's: files that share size, virtual size, the stated compile time, the section count and the string count; the release labels no family and publishes no similarity hash.
   * **Background:** the number is what a participant reads to know whether two models differ. It does not touch the metric itself: the 0.1% bound is not in question here (214 to 254 false positives a window is far above the levels the `ember2024_malware_detection_1m` and `phreshphish_phishing_pages` bound choices rejected, and the critic, the practitioner and the precedent checker all endorse it).
   * **Effect on the task:** this round's untuned families are 0.026 apart, so the top and the bottom of a leaderboard are safe under any of these numbers; what the figure decides is where the line sits for two close models, which is where a tuned gradient-boosting model and a tabular foundation model will land.
   * **Experiments:** the group structure of the shipped windows (fingerprint of five columns, full windows).

     | Window (newest first) | Test rows | In a within-window group of more than one | Of those, in a label-pure group | Largest group | False positives at 0.1% | All-benign groups at least that large |
     |---|---|---|---|---|---|---|
     | 2019-03-13 | 350,500 | 45,422 (13.0%) | 100.0% | 1,530 | 253 | 3 |
     | 2019-02-11 | 305,132 | 41,442 (13.6%) | 99.9% | 455 | 214 | 5 |
     | 2019-01-12 | 396,553 | 46,442 (11.7%) | 100.0% | 494 | 243 | 2 |

   * **Unknown:** the standard error on the shipped windows, file-level or group-level. Nobody has measured either; the cost is in the options.
   * **Consistency:** the sibling's metric reason quotes separations measured on the data that ships, which is the one place sorel's departs. A metric is declared only after checking on the shipped data that the test fold holds what the metric reads[^i11-met2]; the resolution on our folds is a named factor on the metric call[^i11-met10].
   * **Panel:** the critic asks for a family-level bootstrap on the shipped windows in place of the 5/16 estimate; the practitioner asks for "the number for the sample that ships" and would do it if a build is being made anyway; the advocate concedes the sentence is an estimate but reads the point it serves as unaffected.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | No figure for the shipped windows (implemented) | the metric reason keeps the false-positive counts and the sixteenth's standard error, labelled, and says no bootstrap has been run on these windows | honest; no run | the one number a participant needs is missing, where the sibling states it |
     | B | File-level bootstrap on the three shipped windows | resample the benign test rows of each window, report the standard error per family and the smallest difference the three windows resolve | measured on what ships; the same quantity the sixteenth's figure was | treats files in a label-pure group of up to 1,530 as independent, which they are not |
     | C | B plus a group bootstrap, both stated | also resample the near-copy groups instead of the rows, with the five-column key named as ours | the resolution a reader needs when a few dozen families decide the region; both numbers visible | the grouping key is ours and the release does not record it; the figure will be larger, and some of that is the key's coarseness |

     Cost of B and C: one run that fits the task probe's families on the three shipped windows and keeps their predictions (about the task probe's cost at this size), then minutes of resampling. C adds the grouping pass.
   * **Recommendation:** C. The region is bounded by a few hundred false positives, and the measurements show they are not a few hundred independent decisions, so a file-level figure alone understates by a factor we would not know; stating both, with the key named as ours, says what is measured and what is assumed. B if the curator reads the group key as too coarse to publish. **Decision:** A, B or C?

   **Notes for the AI:**
   - B: fit the task probe's three families on each shipped window, keep the per-row predictions, resample the benign test rows with replacement (500 resamples, the malicious rows fixed, as the 2026-12-01 run did), and put the standard error per family and the smallest resolved difference into the metric reason in place of the sentence the third round removed.
   - C: as B, plus group the test rows by (`general_size`, `general_vsize`, `header_coff_timestamp`, `section_count`, `strings_count`) and resample groups; state both figures and name the key as ours, with one clause that the release labels no family.
   - A: nothing beyond the third round's text change.

   [^i11-met2]: **MET-2** (Must): before declaring a metric, check on the shipped data that its unit exists and that
     the test fold holds what the metric reads.
   [^i11-met10]: **MET-10** (Weigh): factors on the metric call, among them the resolution on our folds, where a score
     on few test units moves in steps.

   **Andrej (2026-12-16, change):** Option C: B plus a group bootstrap, both stated.

   **Resolved (2026-12-16, Andrej):** change, C: the three families of the task probe were fitted on each shipped
   window and the partial ROC AUC resampled 500 times, the malicious rows fixed, both at file level and over the
   near-copy groups, and the metric reason now states what was measured instead of the sixteenth's estimate alone.
   Per family the file-level SE is 0.0012 to 0.0015 for a random forest, 0.0019 to 0.0022 for LightGBM and 0.0061 to
   0.0079 for a linear model, so the two tree families are ordered from about 0.004 apart and any pair holding the
   linear model from about 0.015. The grouping key is named as ours (equal `general_size`, `general_vsize`,
   `header_coff_timestamp`, `section_count` and `strings_count`), with the clause that the release labels no family:
   it leaves 234,366, 197,397 and 228,746 groups over the benign test files, 19,693 to 25,229 of which sit in a group
   of more than one. One finding goes against what the issue expected: resampling those groups does not widen the
   interval (0.0012 to 0.0024 per family, the tree pair 0.0038 to 0.0046), because the groups larger than the
   false-positive budget hold a small share of the benign side. The sample note's "no bootstrap of any kind" sentence
   is replaced by the same figure. Text only; no rebuild for this issue.

12. **Name and type the ten hashed columns that are single PE flags, or correct the note only?**

   * **Problem:**
     - Ten of the shipped columns are one PE flag each and take exactly two values over all 4,465,222 rows: five of the fifteen COFF characteristics and five of the eleven DLL characteristics are alone in their hashed bin, which follows from the hasher and the parser's own name lists, so it holds for any PE file, not only for this sample.
     - The reason recorded for leaving the two blocks hashed was that nothing could be read back one to one; that is false for these ten, and the note has to change under either option.
     - The definition already turns the machine, the subsystem and the PE type back into names under the rule that asks to restore meaning the source destroyed, and the sibling `ember2024_malware_detection_1m`, built from a release that publishes these same flags unhashed, ships them as yes/no categoricals[^i12-clean].
   * **Reopens:** part of issue 4, "Keep the hashed blocks and histograms as plain numeric columns?", marked **Andrej (2026-12-04, ok)** and resolved as "the ok mark: as implemented (A), the hashed blocks and histograms stay plain numeric columns. No change to `dataset.py`." What is new is this round's exhaustive hash of the parser's name lists: issue 4's options were plain columns against declaring the blocks as feature groups, and decoding was never on the table, because the premise that no word is recoverable one to one sat in the first round's column-audit appendix, not in the issue. Only these ten columns are reopened: the roughly 1,700 genuinely collided bins (imports, exports, section hashes, and the five header and six DLL flags that share a bin, some of which cancel) stay exactly as they are.
   * **Effect on the task:** no value changes under any option; 10 of 2,321 columns change name and dtype. As the frame ships, a reader sees ten signed hash bins where the file states a yes/no flag, and the dtype says number where the value is a category.
   * **Experiments:** the ten columns, measured over the whole shipped frame (the flag names from hashing LIEF 0.9.0's lists).

     | Column | The flag | Value when set | Share of rows |
     |---|---|---|---|
     | `header_characteristics_hash_0` | `DLL` | -1 | 22.1% |
     | `header_characteristics_hash_2` | `CHARA_32BIT_MACHINE` | -1 | 88.4% |
     | `header_characteristics_hash_5` | `LINE_NUMS_STRIPPED` | -1 | 55.4% |
     | `header_characteristics_hash_7` | `BYTES_REVERSED_HI` | +1 | 10.2% |
     | `header_characteristics_hash_9` | `REMOVABLE_RUN_FROM_SWAP` | +1 | 0.57% |
     | `header_dll_characteristics_hash_0` | `GUARD_CF` | +1 | 1.9% |
     | `header_dll_characteristics_hash_4` | `FORCE_INTEGRITY` | -1 | 0.17% |
     | `header_dll_characteristics_hash_5` | `NO_BIND` | -1 | 0.65% |
     | `header_dll_characteristics_hash_7` | `APPCONTAINER` | -1 | 0.16% |
     | `header_dll_characteristics_hash_8` | `NO_SEH` | -1 | 18.8% |

   * **Consistency:** the sibling ships these flags as yes/no categoricals, and this definition already decodes three one-name header fields under the same rule; keeping the ten as signed hash bins departs from both on a ground the rule does not name.
   * **Panel:** the critic asks for the ten to be named and typed as the sibling ships them; the advocate concedes the fact without reservation and recommends correcting the note only, since the curator's mark was on the authors' vector as published; the column auditor lists both, mildest first.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Correct the note, keep the columns (implemented) | one paragraph in `curation_comments` naming which flags read one to one and which share a bin and cancel | no rebuild; the vector stays exactly as the authors publish it, which is the field's representation | a yes/no flag ships as a signed hash bin and as a number, where the rule and the sibling say category |
     | B | A plus name and type the ten | the ten become named yes/no categoricals (`header_is_dll`, `header_32bit_machine`, and so on); the rest of each block stays numeric | restores meaning the source destroyed, as the three header fields already are; the sibling's form; no value changes | 10 of 2,321 columns change name and dtype; a rebuild and a recount of the column counts in the notes and README; the frame then mixes decoded names and hash bins inside one block |

   * **Recommendation:** B. The rule that produced the three decoded header fields of this definition produces these ten too, the sibling ships the same flags that way, and the cost is a rebuild with no value changed; the frame mixing decoded names and hash bins inside one block is already what the header does. A is the option if the curator reads the ok of 2026-12-04 as covering the vector's shape whatever can be read back from it. **Decision:** A or B?

   **Notes for the AI:**
   - Both: rewrite the "other hashed blocks" bullet of `curation_comments` to say that five of the fifteen COFF and five of the eleven DLL characteristic names are alone in their bin and read one to one, while the others share bins and cancel where two names in one bin carry opposite signs (`LOCAL_SYMS_STRIPPED` against `UP_SYSTEM_ONLY` in bin 4, `AGGRESSIVE_WS_TRIM` against `DEBUG_STRIPPED` in bin 6, `NET_RUN_FROM_SWAP` against `SYSTEM` in bin 8), so a file with both looks like a file with neither.
   - B: rename and retype the ten in `_clean` and `_feature_types` (a yes/no category from the sign, the flag set where the value is non-zero), keep the other bins of both blocks numeric, recount the feature counts in the notes and the task summary, rebuild, `dataset check`, the leak and task probes. It is a change to what a method gets, so it belongs in a task-change PR; apply it together with the near-copy re-measurement and the machine name list in one rebuild.

   [^i12-clean]: **CLEAN-12** (Should): restore the meaning the source destroyed where it can be restored.
     **CLEAN-14** (Should): a yes/no flag is a category; the type follows what the value is.

   **Andrej (2026-12-16, change):** Option B: A plus name and type the ten.

   **Resolved (2026-12-16, Andrej):** change, B: the ten hashed bins that hold one flag name each become named yes/no categories, under the names the sibling `ember2024_malware_detection` ships the same flags under (`header_characteristic_dll`, `header_characteristic_32bit_machine`, `header_characteristic_line_nums_stripped`, `header_characteristic_bytes_reversed_hi`, `header_characteristic_removable_run_from_swap`, `header_dll_characteristic_guard_cf`, `header_dll_characteristic_force_integrity`, `header_dll_characteristic_no_bind`, `header_dll_characteristic_appcontainer`, `header_dll_characteristic_no_seh`); the flag is set where the bin is not 0, the other bins of both blocks stay numeric, and no value and no column count changes. The hashed-block note is rewritten for both parts of the option, with one correction to the issue's reading, checked by hashing LIEF 0.9.0's lists again: the bins whose names cancel are COFF bin 3 (`RELOCS_STRIPPED` against `EXECUTABLE_IMAGE`, `LARGE_ADDRESS_AWARE` and `BYTES_REVERSED_LO`), bin 6 (`AGGRESSIVE_WS_TRIM` against `DEBUG_STRIPPED`) and bin 8 (`NET_RUN_FROM_SWAP` against `SYSTEM`), and in the DLL block bin 1 (`HIGH_ENTROPY_VA` and `DYNAMIC_BASE` against `NO_ISOLATION`) and bin 3 (`TERMINAL_SERVER_AWARE` against `NX_COMPAT` and `WDM_DRIVER`); `LOCAL_SYMS_STRIPPED` and `UP_SYSTEM_ONLY` share COFF bin 4 at one sign, so there the two add rather than cancel. It is a change to what a method gets, so the container is rebuilt by the curator, with the checks and probes, before it ships.

**Review panel:** ship after changes (third-round mediator, 2026-12-14). Third round: a fresh panel on the four-sixteenth build reproduces the split to the row, finds no training row at or after its window, no Must failure and no exploit inside a fold beyond the refit noise, and leaves the data, the target, the features, the split and the metric standing; what it changes is text (the protocol line for the rows the split withholds and what they are worth, the gap's cost and the first sighting's worth re-measured at the shipped size, the sampler's pool, the prepared files against the rows, the table's malicious share, the exact-copy counts, the label delay's "about 20 months", the volume and intake anomaly, the limit stated as a property of the build, Berlin and Saxe for the gap, the two datasets' different benign sides, `baselines/` and two data-directory names) plus the machine field's name list and the note on the unparsed files' flags; and it puts three questions to the curator: a fourth test window (issue 10), the resolution the metric reason states (11) and the ten hashed columns that are single PE flags (12). Second round: the fresh panel, the devil's advocate and the debate reproduce the split and the recorded counts, find no exploit beyond the seed noise (about 0.004 partial ROC AUC) and leave decisions 2 to 6 standing as choices; the gap's length is reopened as a weighing (issue 7: under the partial ROC AUC the gap costs 0.010 to 0.033, while the sign-off saw only a 30-day gap's 0.0007 ROC AUC), the missing 2-4-detection files get the `Selection Bias` question with ember2024_malware_detection (issue 8), and the sixteenth is put against a larger sample (issue 9, which reopens issue 1's sample: the whole release, 2.6 to 3.7 TB, cannot be built); the rest are text fixes, not yet made (effects restated in the declared metric, the metric's and the sample's reasons, `fit_reason`'s "clear cases" for the benign side, the floor sentence). The Sophos terms forbid sharing derivative works with third parties: a release-checklist item, not a curation issue. ship after changes (mediator). Tier full: claim auditor, column auditor, split auditor, domain practitioner, blind reviewer, task gamer, precedent checker, advocate, critic, mediator; the rebuttal round was skipped under the budget rule, as the advocate's and the critic's briefs agreed on every fact and differed only on the curator's calls. Claim audit: one claim refuted (the sample independent of label and time: prefix 0 is 48.9% malicious against 50.5%; text fixed, the prefix is issue 1); every other tested claim holds. Blind review: would benchmark; main concerns the near-ceiling ROC AUC and the drift of the malicious share. Task gamer: no exploit; every trick within +-0.0002 ROC AUC of a noise column. Debate: agreed on the features, dropping the detection count and the 11 behaviour tags, the split without a gap under ROC AUC and the plain hashed blocks; disputed: the sample prefix (issue 1), the metric (issue 2), the first sighting to the minute (issue 3). Uncontested: the hashed blocks (issue 4) and the sentinel warning (issue 5).

<details><summary>Mediator: sorel_20m_malicious_pe</summary>

```text
Mediator: sorel_20m_malicious_pe (folder sorel_20m_malicious_pe_1m), 2026-11-09
Rebuttal round skipped (budget rule); briefs agree on every fact. No experiment re-run: no fact is disputed.

JUDGMENT RECORD
Verdict: ship after changes.
Validity: SEL-1, SEL-2, SEL-12 hold; USE-1 holds, fit approximate (USE-5 grey zone 2-4 absent, already in fit_reason;
  USE-8 collection-driven class mix); LEAK-10 triggered, fixed (detection count + 11 tags dropped); LEAK-16..20 hold
  (0 exact copies across the split); LEAK-24 not triggered; SPLIT-1/SPLIT-19 hold; SPLIT-10 measured, no gap under
  roc_auc. Sample representativeness (EV-1): claim 17 refuted (prefix 0 is 48.87% malicious vs 49.9-50.8% for 1-f,
  ~40k extra benign train files from Jul-Aug 2017 and Jun-Jul 2018; test windows unaffected, ratio 1.00-1.08).
  Text fixed now; prefix switch is the curator's (issue 1).
Value: TP flag `solved` (LightGBM 0.9973) benign: no leak (gamer: every trick within +-0.0002 of a noise column),
  best raw feature 0.859, families spread in log loss 0.053/0.078/0.134. MET-10 ceiling raised (issue 2).
Quality: CLEAN-12 decoded headers, CLEAN-5 33 constant bins, CLEAN-14 flags; hashed blocks kept plain (as ember2024).
Weighed: source +, shape +, gap 0, use case 0, risk - (unpublished labels, sha-ordered benign batch in train).
For the curator: issues 1-5 below (all weighing calls; none breaks a Must).

CHANGES TO MAKE NOW (no decision needed)
1. version_comment and claim 17: drop "depends on neither the file's label nor its time"; state that the hash is
   independent of the file, but the release's benign selection of Jul-Aug 2017 and Jun-Jul 2018 favoured low SHA-256
   values, so prefix 0 holds ~9.5% more benign training files than the average prefix (48.9% malicious against the
   release's 50.5%); test windows unaffected. Replace the wrong 49.5%/51.2%. (EV-1, EV-2; writing.md: the text must
   match the data.) Needed under either option of issue 1 until the prefix changes.
2. fit_reason: add that the hour and weekday of first_seen carry ReversingLabs' feed rhythm (alone ROC AUC
   0.605-0.626), kept as known at arrival. Precedent: ember2024's recommendation A carries this sentence (USE-8; treat
   like cases alike). Drop it if issue 3 floors to the day.
3. Dtype note: one sentence that header_coff_timestamp's 0 (1.83%) and dates after first_seen (2.6%) are values the
   file states, kept raw (CLEAN-10; column auditor Q1, uncontested).
Not a change: critic point 2 (grey zone in fit_reason) is already met (fit_reason lines 321-322).

WHY THE PREFIX SWITCH IS NOT A NOW-CHANGE
The problem resolved by a now-change is the false statement; change 1 resolves it. The remaining problem (a
sha-ordered benign batch in ~4% of the oldest train side) has no measured effect on any score; its rules are Should/
Weigh (EV-1, USE-8), not a validity Must. Switching costs 1-2 h (re-read 77 GB LMDB, check, probes) and changes
window sizes. Both are cheap and safe, so this is a weighing call (P5/P7 "fix when cheap and safe" vs no measured
harm), folded with the builder's size issue. Mediator leans to switching to "8" if the curator re-prepares anyway.

ISSUES FOR THE CURATOR (ranked)
1. [P5/EV-1 Should; version design] Sample prefix (and size).
   Problem: prefix 0 over-represents a sha-ordered benign batch from four training months; prefixes 0 and 1 are the
   only ones out of band. Effect: ~4% of the oldest train side; test untouched; ROC AUC effect likely small, unmeasured.
   Critic: switch to "8" (in band every month), re-prepare, re-probe: makes the sample what it claims.
   Advocate: reword (change 1), keep 0; switch only as part of the size call.
   Settles it: a fit on prefix 0 vs 8 with the same test windows (part of the 1-2 h re-run).
   Options: (a) keep 0, reworded; (b) "8" at 1/16; (c) 1/8 with two in-band prefixes (not "0"+"1": both out of
   band; e.g. "8"+"9"), memory ~2x (50+ GB check, 100+ GB probes).
2. [P6 MET-11 Must / MET-5 Should / MET-10 Weigh] Metric near ceiling.
   Problem: every family ROC AUC 0.975-0.997; TPR at 0.1% FPR moves by points (0.929-0.945).
   Critic + domain practitioner: partial ROC AUC max_fpr=1e-3 from the paper's "1 in 1000 or below" (Sec. 1); ~60
   FP per window, stable; needs MET-5 amendment (third exception) and new metric code (MET-13).
   Advocate + precedent checker: roc_auc; the source states a range, not one bound, so the bound would be ours
   (MET tension row: never invent a threshold the source did not fix).
   Not a Must failure: MET-11 is met by a fallback the source does not contradict; this is a weighing of the source's
   range against the ceiling. Decide on sorel's own facts (MET-10 amended 2026-11-02), not with ember2024.
   If (b): add a ~7-day gap (SPLIT-10; no-gap optimism +1.3-3.0 TPR points at 0.1% FPR) and restate the time
   feature's 0.1%-FPR effect (-0.57..+0.80 points) in issue 3.
3. [P3/P4 USE-6, USE-8 Should; LEAK-10 not triggered] first_seen to the minute.
   Problem: hour/weekday are one feed's rhythm (alone 0.605-0.626 AUC; +<=0.0008 AUC with the vector; gamer
   +0.0001-0.0002). Advocate: keep (known at arrival; as ember2024 A). Critic + practitioner: floor to the day (does not
   transfer to another vendor). Settled by who the actor is: the telemetry's owner (keep) or any vendor (floor). A
   linked per-dataset item next to ember2024's issue 2, not a joint call.
4. [process, CLEAN-10] Accept dataset_missing_value_sentinel with the builder's reason (-1 = signed hashing counts).
   Uncontested; written on the curator's yes, as ember2024 item 6.
5. [P7 CLEAN-26/24 by analogy] Hashed bins and histograms as plain columns: keep (all agree; as ember2024 item 4).
Record note: original_source Company vs definition Other (PROV-8): one record-vocabulary note with ember2024.

TASK GAMER EXPLOITS -> RULES
- Row position (+0.0001..0.0004): = first_seen order; LEAK-10 not triggered, maps to issue 3. Known (time-feature note).
- first_seen hour/minute/weekday (+0.0001..0.0002): USE-6, issue 3. Known; gain within the builder's stated <=0.0008.
- Duplicate counts, format features: no gain; LEAK-16..20, LEAK-13..15 hold. Known (builder: format 0.955 one vectoriser).
- sha256 lookup in the public release: EV-4/known for any public data; not ranked.
No new exploit; no measured gain differs from the notes. The definition has no `Potential leak, kept on purpose:`
note and needs none.

AGREED FACTS
1,251,351 rows (SHA-256 prefix 0 of 19.39M files with a vector), 2,322 features; check 0 errors, 1 warning; windows
99,209/77,057/89,466 (malicious 0.38/0.30/0.27), train 985,619/1M/1M, tiling the release's test set; 0 exact copies
across the split; grey zone 2-4 absent from all files; claim 17 refuted with the numbers above; LightGBM 0.9973, RF
0.9966, linear 0.9861; TPR at 0.1% FPR 0.929-0.945; time features alone 0.605-0.626, +<=0.0008 with the vector;
no-gap optimism +0.00006-0.0007 AUC, +1.3-3.0 TPR points at 0.1% FPR; authors' LightGBM 0.981 on our windows.

CONSISTENCY
Follows ember2024 on roc_auc (as implemented), time feature kept (A), hashed blocks, sentinel warning, no gap,
LEAK-10 drops. Departures from the builder's draft corrected per the precedent checker: metric and time feature are
decided on sorel's own facts (MET-10 amended 2026-11-02), as linked items. Change 2 closes the fit_reason gap against
ember's A. If partial AUC is chosen for either dataset it is the third MET-5 exception: propose an amendment instead.
```

</details>

<details><summary>Claim audit: sorel_20m_malicious_pe</summary>

```text
Claim auditor: sorel_20m_malicious_pe_1m (2026-11-09)
Verdict: ship after one wording fix (or a one-line prefix change). One claim refuted (claim 17: "the sample is
independent of label and time"); every other claim tested held. No validity Must broken; the test windows are untouched.

Only meta.db and the sha256 column of the prepared parquet were read; no full probe was re-run.

TABLE (claim | source | test | result | evidence | rule)
1 | claim 17, version_comment ("the sample depends on neither the file's label nor its time") | malicious share and count of
  benign files by the first hex digit of sha256, for the whole release (16 prefixes) and by month (prefixes 0, 1, 8) |
  REFUTED | prefix 0: 48.87% malicious against 49.9-50.8% for prefixes 1-f (release 50.51%; z = 37 for n = 1.27M).
  Malicious counts are flat over the prefixes (~537k before the test period, ~85k in test). Benign files before the test
  period: prefix 0 464,596, prefix 1 440,020, prefixes 2-f 423-428k. So prefix 0 holds about 40k extra benign files
  (+9.5%), all in the training period, packed into a few months. Benign files of prefix 0 / prefix 8: 2017-07 9,952 /
  2,370 (4.2x), 2017-08 1.9x, 2018-06 1.75x (45,646 / 26,059), 2018-07 1.17x (prefix 1 also high: 53,549); other months
  0.87-1.13x; test months 1.00-1.08x. Within prefix 0 the excess is spread over all second digits (00-0f: 39-42k
  against 37.9k for 8x), so it follows lexicographic sha order (a selection by sorted SHA-256 in the release's benign
  sampling of those months), not a feature of the files. The claim's own numbers (49.5% against 51.2%) differ from the
  data (48.9% against 50.5%). | SEL / sampling representativeness, EV-1
2 | claims 20-21, splits_comment: window sizes, malicious shares, train sides | recomputed from meta.db joined to the
  parquet keys | HOLDS | test windows 99,209 / 77,057 / 89,466 (oldest first), malicious 0.380 / 0.298 / 0.270; earlier
  files 985,619 / 1,084,828 / 1,161,885 (so 985,619 / 1M / 1M); 0 files after the last window; the cutoff second
  (07:54:00) falls into test, as in config.py (< split = validation) | SPLIT-1, SPLIT-19
3 | claim 9: first_seen to the minute, range 2017-01-01 to 2019-04-11 03:59 | rl_fs_t % 60 | HOLDS | 0 non-whole minutes;
  min 2017-01-01 00:01, max 2019-04-11 03:59 | USE-3
4 | claim 11 / Decision 1: grey zone 2-4 absent, benign 0-1, malicious 5-28 | release_counts.json + sample crosstab |
  HOLDS | no file of either label with 2-4 detections; in the sample benign 0: 355,262, 1: 277,148, malicious >= 5 only |
  LEAK-10, USE-5
5 | claim 15/16: release counts | release_counts.json | HOLDS (consistent: 12.91M train files in meta.db, 12.70M with a
  vector, matching Table 1) | PROV-13
6 | claim 35 / curation note on first_seen | time_feature.json | HOLDS as written (ROC AUC 0.605-0.626; +0.1-0.4 TPR
  points at 1% FPR). Not written: at 0.1% FPR the time moves the TPR by +0.47 / +0.80 / -0.57 points, the same order as
  the "gap" effect (1.3-3.0) and as the families' differences there. This matters only if the curator takes issue 1(b)
  (partial AUC); then it belongs in issue 2 | LEAK-10, USE-6, MET-11
7 | metric: fallback roc_auc (claim 33) | paper.txt lines 41, 57, 71, 171; plot.py; README | HOLDS: the paper names no
  single metric. It speaks of "lower false positive rates (1 in 1000 or below)", a range, so MET-5/MET-7 apply. MET-2:
  every test window holds >= 22,985 of the smaller class; per-row unit; no scoring column | MET-1, MET-2, MET-5, MET-7
8 | builder: "1 warning proposed for acceptance" (dataset_missing_value_sentinel) | grep dataset.py; README front matter |
  OPEN (not refuted): `accepted_check_warnings` is absent from dataset.py and README `accepted: {}`, so the warning is
  still unaccepted. A curator call, not a defect | process
9 | claims 24 (exact copies), 26-29 (layout, decoding, constants), 23 (no gap), 36 (probe 13), 37 (authors' model 0.981) |
  builder probes | UNTESTED by me: no re-run under the memory cap; the builder's numbers in experiments.json,
  time_feature.json and drift_check.json agree with the text where I read them | -
10 | implied: every feature is known at the first sighting | dataset.py drops rl_ls_const_positives, 11 tags, sha256,
  rl_fs_t; the rest is EMBER v2 from the bytes | HOLDS by construction (header_coff_timestamp is stated by the file) | LEAK-10

RANKED (refuted / open)
1. Claim 17 refuted (sample validity, Should-level, not a leak). What it changes: the 1/16 sample is not a random
   sixteenth. Its training side carries ~40k extra benign files from four months (Jul-Aug 2017, Jun-Jul 2018), about 4%
   of the oldest train side. These are batches the release picked by sorted SHA-256, so the training class mix and the
   benign population of those months are those of a sha-ordered slice. The test windows are unaffected (ratio 1.00-1.08).
   Effect on ROC AUC is likely small, but the text claims an independence the data refute.
   Mildest remedy: (a) correct the version_comment and claim 17. Say the hash is independent of the file, but the
   release's benign selection of Jul-Aug 2017 and Jun-Jul 2018 favoured low SHA-256 values, so prefix 0 holds ~9.5%
   more benign training files than the average prefix (48.9% malicious against 50.5%). (b) Better and still cheap: set
   SAMPLE_PREFIX to a digit in the band (e.g. "8": ratio about 1 in every month) and re-run the prepare step (4-40 min).
   Window sizes change slightly and the probes need re-running. Prefixes 0 and 1 are the only ones out of band.
2. Accepted warning still open (item 8): add accepted_check_warnings with the builder's reason if the curator agrees.
3. Time feature at low FPR (item 6): only relevant if issue 1(b) is chosen; then state the 0.1%-FPR effect
   (-0.6 to +0.8 points) in issue 2.

On the builder's draft issues: 1 (metric near its ceiling) and 2 (time feature) stand as framed. 3 (1/16 sample size)
should absorb finding 1: if the prefix changes, decide it together with the size.
```

</details>

<details><summary>Column audit: sorel_20m_malicious_pe</summary>

```text
Column auditor: sorel_20m_malicious_pe (folder sorel_20m_malicious_pe_1m), 2026-11-09
Prediction point: the file's first sighting in ReversingLabs telemetry (rl_fs_t). Codebook: EMBER v2 features.py (layout
in dataset.py's vector_columns), SOREL README/paper. Own run: the first 200,000 rows of the prepared parquet joined to
meta.db (4 threads). Full probes were not re-run; I read the builder's probe outputs instead.

VERDICT: no leak among the shipped columns; no cleaning problem that blocks shipping. One question for the curator (Q1), and
I weigh in on builder issue 2.

COLUMN TABLE (by block; 2,322 features)
column | meaning | known at prediction? | dtype and cleaning | verdict | rule
is_malicious (target) | Sophos label | after (target) | No/Yes category | fine | CLEAN-25
first_seen | time of first sighting, UTC, to the minute | yes, it is the prediction point | datetime | fine; hour-of-day signal is builder issue 2 | LEAK-10 not triggered, USE-6
byte_histogram_000..255 | share of each byte value in the file | yes, from the file's bytes | float, normalised per file | fine | CLEAN-26 not applied (no physical axis)
byte_entropy_histogram_e*_b* (256) | joint histogram of window entropy and byte | yes | float | fine | same
strings_count/mean_length/printables/char_share_20..7f/char_entropy/n_paths/n_urls/n_registry/n_mz | statistics of the printable strings | yes | float; counts held as numbers | fine (strings_n_mz min 1: the file's own MZ) | CLEAN-14
general_size, general_vsize, general_n_exports/imports/symbols | file size, virtual size, counts | yes | float32 (integers above 2^24 rounded at the source) | fine | CLEAN-14
general_has_debug/relocations/resources/signature/tls | 0/1 flags | yes | categorical 0/1 | fine (has_signature: 29% of benign, 9% of malicious files; a real signal) | CLEAN-12 table, CLEAN-14
header_coff_timestamp | compile time the file states (epoch seconds) | yes, written in the file (can be faked) | number | question Q1 | CLEAN-10, CLEAN-14
header_coff_machine, header_optional_subsystem, header_optional_magic | decoded LIEF names; missing for the 119 files LIEF could not parse | yes | category; collisions joined with " / " | fine; restores meaning | CLEAN-12
header_characteristics_hash_*, header_dll_characteristics_hash_* | multi-name flag sets hashed into 10 signed bins | yes | numeric | fine (multi-name fields can't be decoded one-to-one) | CLEAN-13
header_optional_* (11) | image/linker/OS/subsystem versions, sizeof_code/headers/heap_commit | yes | number | fine. The dtype probe flagged sizeof_code (`code_name`): it is a byte count, so numeric is right. The version fields are numeric version numbers (up to 64,986), so numeric is right too | CLEAN-14
section_count, section_n_zero_size/n_empty_name/n_read_execute/n_write | section counts | yes | number | fine | -
section_{size,entropy,vsize}_hash_00..49 | per-section values hashed by section name | yes | numeric | fine | CLEAN-13
section_entry_name_hash_*, section_entry_props_hash_* (21 + 27 kept) | entry section's name and properties, hashed | yes | numeric, signed | fine; the 33 all-zero bins were dropped | CLEAN-5
imports_library_hash_000..255, imports_function_hash_0000..1023, exports_hash_000..127 | imported/exported names, hashed with signs | yes | numeric; -1 is a signed count, not missing | fine; the builder's proposed accepted warning is right | CLEAN-10 not applicable
datadir_*_size / _virtual_address (30) | PE data directories | yes | number | fine | -
Dropped: sha256 (identifier, CLEAN-3); rl_fs_t (now first_seen); rl_ls_const_positives and the 11 tags (post-sighting, define the label: LEAK-10); the 30 hashed one-name blocks (decoded); 33 constant bins. All correct.

PROBLEMS, RANKED
1. (P4, question, weak) first_seen hour of day: AUC 0.605-0.626 on its own, +0.0008 at most with the vector. It is known at
   arrival, so it is not a leak. It is still a property of the feed rather than of the file. I agree with the builder's
   issue 2: decide it together with ember2024. Mildest remedy, if the task should stand for any vendor's detector: floor
   first_seen to the day.
2. Q1 (P7, question, minor) header_coff_timestamp: 1.83% of files have 0 (not set). 2.6% are dated more than a day after
   first_seen, which is impossible for a real compile time: these are faked timestamps or the hashes that reproducible
   builds write there (benign 4.3%, malicious 0.8%). The maximum is 4.29e9 (0xFFFFFFFF). These are values written in the
   file and a static detector reads them as they are, so keeping them raw is defensible (CLEAN-10 keeps a code that
   carries meaning). Do not set them to missing: the class difference is real signal from the file. Mildest remedy: keep,
   and add one sentence to the dtype note that 0 and dates after the sighting are values the file states, not errors.
3. None otherwise. There are no proxy missing codes in the non-hashed columns (no negatives) and no reversed encodings.
   No ordinal columns. All flags are 0/1. The builder's issues 1, 3 and 4 are not column issues; on issue 4 I agree
   with keeping the hashed bins and histograms as plain columns.
```

</details>

<details><summary>Split audit: sorel_20m_malicious_pe</summary>

```text
Split auditor - sorel_20m_malicious_pe (folder sorel_20m_malicious_pe_1m)
Verdict: RIGHT WITH NOTES. No new experiments run (builder's experiments.json already holds the alternative-split fits
at 200k rows; the memory note asked not to repeat the probes).

Regime. Use case: a detector scores each new file on first sighting and is refit monthly on older files. That is a
stream over time; files are unique by SHA-256, so no recurring entity to group on. Declared: temporal on first_seen
(ReversingLabs first-seen time = the prediction point), 3 x 30-day windows newest first, horizon 30 days, no gap.
Matches (SPLIT-1, SPLIT-19). Malware families recur across time as hidden groups, but recurrence is what the deployed
detector meets in a stream, so a family-grouped split would misstate the use case; not recommended.

Windows (experiments.json): starts 2019-01-12 07:54, 02-11, 03-13 (the release's own VALIDATION_TEST_SPLIT), test
99,209 / 77,057 / 89,466 rows, train before 985,619 / 1,084,828 / 1,161,885 (capped at 1M random of earlier rows,
one order for all windows). Three windows tile the source's 88-day test period (90 days declared; the last data week
2019-04-13 is partial, 174k files vs ~340k, so the newest window ends with the data - fine). Malicious share per window
0.38 / 0.30 / 0.27: shift, not season; no season-shaped test window problem with 30-day windows.

Findings, ranked:
1. (P4, note) Gap vs label delay, SPLIT-10. A real refit at a window start would not yet have settled labels for the
   last days/weeks of files (detections accumulate). Shipped split has no gap. Builder's equal-size test (200k,
   2 seeds, 3 windows): training up to start vs 30 days before adds +0.00006 to +0.0006 ROC AUC (seed 0: 0.00006,
   0.00049, 0.00058) but +0.7 to +1.3 TPR points at 1% FPR and +1.3 to +3.0 at 0.1% FPR. Under the ROC AUC metric the
   optimism is negligible: no gap is acceptable. If the curator picks a low-FPR TPR metric (open metric issue,
   shared with ember2024), the optimism is 1-3 points; mildest remedy then: a gap of ~7 days (labels settle within
   days to weeks; release documents no delay figure). Tie this to the metric decision.
2. (P4, note) Training rows whose label was not known at the prediction point: same mechanism as 1 (all labels final
   Dec 2020). Not separable without per-file detection timelines, which the release lacks; covered by 1.
3. (P3, note) Train history composition: train's malicious share swings 74-93% (2017-mid 2018) to 26-40% (Sep 2018+);
   a model sees a prior unlike the test months. A genuine trait of the source's sampling, already in the README's
   anomaly; ROC AUC is prior-insensitive. No change.
4. Near copies across split: 0 / 2 / 1 test rows with an exact earlier vector copy, none malicious; 155 rows in 58
   copy groups overall, no conflicting labels (LEAK-16..20 hold). No filter needed.

Builder's draft issues weighed: issue on first_seen as feature (hour/weekday AUC 0.60-0.63, adds <=0.0008 with the
vector) is not a split problem; agree it is the curator's call with ember2024. Split choice and windows: agree.
```

</details>

<details><summary>Domain practitioner: sorel_20m_malicious_pe</summary>

```text
Domain practitioner report: sorel_20m_malicious_pe_1m (2026-11-09)
Actor: a security vendor's static-detection team (PE classifier at first sighting, refit monthly), per task_summary.
Sources: dataset.py, README.md, builder_report.md and its probes (no new experiments run: the builder's numbers answer
my questions); SOREL-20M paper arXiv 2012.07634 Sec. 1 and the release's plot.py (as cited by the builder).

FIT: approximate. The inputs and the monthly temporal test match a vendor's static detector, but the label drops the
grey zone and the class mix and metric do not reflect the low-FPR operating point the vendor acts on (USE-1, USE-5, USE-8).

1. Inputs at prediction time (USE-3, USE-6): yes for all 2,381 EMBER values; they are computed from the file's bytes.
   Nothing I always have is missing for a purely static detector. In practice I would also have the file's signer and
   certificate validity, its prevalence across customers and the reputation of where it came from. These are outside
   the static scope, so I accept leaving them out. The hour and weekday of `first_seen` describe ReversingLabs' feed
   rhythm (alone 0.61-0.63 AUC). My own telemetry has a different rhythm, so I would not want a model to lean on it.
   I support builder issue 2 option (b), flooring to the day: it adds at most +0.0008 AUC and transfers to no other vendor.
2. Target (USE-5): a proxy. I act on "block or not". The label is >=5 vs <=1 AV detections 20 months later, and the
   2-4 grey zone is removed. Those grey-zone files (PUA/adware, fresh malware with few detections) are exactly the
   hard ones my detector meets at first sighting. Removing them makes the task easier than deployment and explains part of
   the 0.997 ceiling. I want a calibrated probability so I can set my own threshold. Binary is right.
3. Row = one file = one block/allow decision: yes. Test = next 30 days after a training cut: yes, this is my monthly refit
   (SPLIT-1, SPLIT-19). Gap: in deployment the newest labels are not final when I refit. The dataset trains on labels
   that were final 20 months later, so the dataset is optimistic about freshness. The builder measured that the last 30
   days add only 0.0007 AUC, so this gap is small (SPLIT-10).
   Class mix (USE-8): the malicious share is about 25-40% in the test windows. A real endpoint stream is overwhelmingly benign, so any
   precision or alert-volume reading at this mix would mislead. ROC-based scores do not depend on prevalence, which
   helps here.
4. Would I use the model: I would use it as a candidate ranker. I would trust it if its TPR at FPR 1e-3 and 1e-4 holds over
   successive windows. I would distrust a model whose edge comes from the time-of-day feature or from near-duplicate
   variants (the 1-NN agreement of 0.996 in the closest tenth means part of the score is family memorisation, which is real but
   flatters the model).
5. Metric (MET-1, MET-6, MET-7): partly. Full ROC AUC ranks probabilities without regard to prevalence, which is good. But almost
   all of its area lies at FPRs I would never deploy (1-100%). The source names "1 in 1000 or below" (Sec. 1), and
   plot.py reads 1e-5 to 1e-1. Every family scores 0.975-0.997 on ROC AUC, so it hardly separates models in my region,
   while TPR at FPR 0.1% moves by points (0.929-0.945) (MET-10). I would choose the standardized partial ROC AUC with
   max_fpr=1e-3 (roc_auc_score(max_fpr=0.001)), which is the cost-free form of "TPR at 1-in-1000 FPR" (MET-7, MET-9). Over
   ~60k benign test files per window, an FPR of 1e-3 is about 60 false positives, enough for a stable estimate.
   1e-4 is too noisy at this size. I support builder issue 1 option (b), decided together with ember2024.

Gaps ranked by how much they change the task:
 (1) Metric scores the whole ROC curve, not the low-FPR operating point (changes which model wins).
 (2) The grey zone (2-4 detections) is removed from the label, so the hard cases are absent.
 (3) The hour of `first_seen` is a feed artefact of one vendor.
 (4) The class mix follows the collection, not deployment.
 (5) Labels are final before refit (measured negligible).
What a domain expert would change: pAUC at FPR <= 1e-3 as the metric; `first_seen` floored to the day; a note in fit_reason
that the grey zone is absent and test AUC overstates deployment. Keep everything else.
```

</details>

<details><summary>Blind review: sorel_20m_malicious_pe</summary>

```text
Verdict: include with changes - a real, honest temporal malware-detection task, but nearly saturated (AUC ~0.997) and with heavy label-prior drift over time.
Task: Sophos SOREL-20M, EMBER v2 static PE features (2,318 numeric + 3 header categoricals); predict whether a Windows executable is malicious at first sight, as an AV/EDR scanner would. Real use.
Concerns (ranked):
1. Near-trivial: LightGBM 300 trees, train on the oldest 80% of a 200k sample, test on the newest 20%: AUC 0.9973. Gaps between methods will be very small. Reporting log-loss or TPR at low FPR (the paper's metric) would separate methods better than AUC.
2. Label prior shifts with time: malicious share is about 75-90% for 2017 through May 2018, then about 30-45% from June 2018 on (for example 2018-10: 12,341 No vs 4,919 Yes). The temporal test windows therefore measure prior shift as well as concept drift. Say so in the task docs, or rebalance.
3. The 1.25M rows are a subsample of the 20M files. task.md does not say how they were drawn (stratified? by time?). Document the sampling.
4. first_seen is kept as a column. That is fine for splitting, but the docs must say whether it is dropped from the model features. header_coff_timestamp (the compile time) is the top feature. It is legitimate, but it carries time.
5. Minor: 9 duplicate feature rows in 200k; 3 columns have NaNs; categoricals look sane (header_optional_magic has an empty 'unnamed' level). No constant columns.
Not checked: the full 1.25M rows; the builder's probe outputs (not opened, to keep the clean-room rule); the source's label definition (vendor-vote threshold) against the target.
```

</details>

<details><summary>Task gamer: sorel_20m_malicious_pe</summary>

```text
SOREL-20M task gamer report
Verdict: no exploit found; every gain is within the noise of a random-number column (about +-0.0002 AUC).
Setup: 50k random training rows and 25k random test rows per split (215k rows in total). LightGBM with 300 trees, 63 leaves, colsample 0.3, 4 threads. Scored with score.py on the sampled test positions.

AUC per split (r0, r1, r2):
 honest baseline without first_seen        0.99701 0.99673 0.99722
 baseline with first_seen (as shipped)      0.99708 0.99664 0.99731
 + random column (noise check)              0.99692 0.99684 0.99701   spread about +-0.0002
 + row position                             0.99716 0.99686 0.99758   +0.0001..+0.0004; rows are sorted by first_seen, so this is first_seen again
 + first_seen hour/minute/day of week       0.99723 0.99678 0.99745   +0.0001..+0.0002; known at the prediction point, so signal, not an exploit
 + count of identical rows (train+test)     unchanged (no duplicates)
 + format features (zero count, NaNs, share of whole numbers)  0.99714 0.99678 0.99712   noise
 honest: train only on rows from 2018-07 on 0.99636 0.99592 0.99710   worse, so the old training rows do not hurt the model

Findings
- Exact copies across the split: none in the sample (0 of 75k test rows match a training row). SOREL is deduplicated by sha256.
- Label drift: the malicious rate is 0.92 in 2017Q4 training rows, 0.32-0.43 in 2018Q4-2019Q1, and 0.27-0.38 in the test windows. AUC does not depend on base rate, and the honest fix (recent rows only) scores worse.
- Each feature alone on the test rows: first_seen hour has AUC 0.38 in r0 and 0.62 in r2, which is a feed artefact but legitimately available. Every other feature alone is between 0.44 and 0.57.
- Labels in SOREL come from later vendor rescans. That is the target definition, not a leak in the features.
- Web search: no published leak or "magic feature" threads for SOREL-20M. Looking rows up by sha256 in the public release is possible, as for any public dataset; not ranked.
Not checked: full-size training (memory limit); near-duplicate (not exact) copies via nearest neighbours; a train-vs-test adversarial classifier.
```

</details>

<details><summary>Precedent checker: sorel_20m_malicious_pe</summary>

```text
Precedent checker: sorel_20m_malicious_pe (folder sorel_20m_malicious_pe_1m), 2026-11-09
Sources: dataset.py / README.md (df-large), record, builder_report.md, register.json, metrics.md Cases table,
ember2024_malware_detection_1m/REVIEW.md (the sibling, panel of 2026-11-09, still open).

VERDICT: the definition's calls are consistent with precedent. Two of the builder's draft recommendations depart
(issue 1 and, in its framing, issue 2), with no fact to set them apart. One small gap against the sibling's
pending recommendation (fit_reason). No drift found.

1. Metric: fallback roc_auc (MET-5, MET-10, MET-11). The definition is CONSISTENT: ember2024 (A implemented),
   naticusdroid, ugr16 and website_phishing all ship roc_auc.
   The builder's recommendation "(b) as one call for both datasets, decided together with ember2024" DEPARTS
   from MET-10 as amended on 2026-11-02 (Andrej; metrics.md Cases row MET-10: "no family call on the metric,
   each table's metric is decided on its own"). The ember panel already settled this: "decide together with
   sorel is ruled out ... sorel later on its own (its paper says 1e-3)". MET-10 is a Weigh rule and the
   amendment is the curator's own, so no exception without a stated reason.
   - Also: if partial AUC is taken for EITHER dataset, it is a third exception to MET-5 (after
     protein_model_quality_rf_pcp and huesken_sirna_efficacy). That asks for an amendment of MET-5, not another
     exception (principles.md, Exceptions).
   - Sorel's facts differ from ember's: the paper states a range ("1 in 1000 or below", Sec. 1), and plot.py
     reads TPR from 1e-5 to 1e-1. It gives no single bound like thrember's max_fpr=5e-3 selection criterion. So
     a context bound is weaker here than for ember.
   - Reflection prompt, drafted as an issue:
     Keep the ROC AUC for sorel, or score only the low false positive rates, decided on sorel's own facts?
     **Problem:**
     - Every family scores ROC AUC 0.975-0.997 (LightGBM 0.9973). TPR at 0.1% FPR moves by points
       (0.929-0.945).
     - The builder proposes deciding this together with ember2024, which MET-10 (amended 2026-11-02) rules out.
     - SOREL names a range of FPRs, not one bound.
     | | Option | Pro | Con |
     | a | roc_auc, decided alone (implemented). Distinguishing fact: SOREL gives no single FPR bound, so a context bound would be ours | rule as written; matches ember (as implemented) and three other security sets | ranks near the ceiling |
     | b | partial AUC with max_fpr=1e-3, from the paper's "1 in 1000", decided alone | scores where the vendor operates | third MET-5 exception, so an amendment is due; the bound is a reading of a range; new metric code (MET-13) |
     | c | follow ember's outcome as a family call | one rule for the pair | breaks MET-10 as amended |
     Recommendation: a, decided per dataset. If the curator amends MET-5 on ember, re-judge sorel under the
     amended rule, on its own facts.
     [MET-5 Should] [MET-10 Weigh, amended 2026-11-02] [MET-11 Must] [principles.md Exceptions]

2. Time feature first_seen kept to the minute (USE-6, USE-8; LEAK-10 not triggered). The definition is
   CONSISTENT: it matches ember2024 option A (implemented), and the effect is the same size (alone 0.605-0.626
   here, 0.58-0.60 there; with the vector at most +0.0008 AUC).
   - "One call with ember2024" is allowed here only as linked per-dataset items. This is a weighing call, not a
     metric, and the ember REVIEW.md already says that on B/C a matching item goes into sorel's REVIEW.md
     (memory rule: per-dataset choices are their own issue in each REVIEW.md). Draft it that way, not as a
     joint decision.
   - GAP: ember's recommendation A comes with "name the submission rhythm as a kept artefact in fit_reason"
     (USE-8). Sorel's fit_reason does not name the hour-of-arrival signal; it is only in a note. For a like
     decision, add the same sentence to fit_reason.

3. Size (1/16 by SHA-256 prefix): no direct precedent conflict. It is a version design within the 1M/500k
   budgets. CONSISTENT with the _1m convention (ember2024_malware_detection_1m, numerai_v5_2_1m and others).

4. Hashed bins and histograms as plain columns (CLEAN-26/CLEAN-24 not applied): CONSISTENT with ember2024
   (item 7, uncontested, kept).

5. Other calls:
   - Constant columns (CLEAN-5): the 33 bins are judged on the fixed SHA-prefix sample, which is the task's row
     set and is deterministic. So the drop holds under either option of ember's open issue 3 (all task rows vs
     drawn rows). Note: if ember chooses B, nothing changes here.
   - accepted_check_warnings for dataset_missing_value_sentinel: same reason as ember item 6 (CLEAN-10).
     CONSISTENT; write it on the curator's yes, as there.
   - LEAK-10 drop of the detection count and tags: CONSISTENT with the register's LEAK-10 cases (columns that
     define the label).
   - SPLIT-10 no gap: CONSISTENT with ember (measured, stated).
   - source="Other" vs record "Company": the same kind of record/definition mismatch as ember (Other vs
     HuggingFace). Treat both the same way in one record-vocabulary note.

Drift: none. Lennart's 2026-11-08 CC lines decide the pair as "same task, another source, both enter"
(principles.md Tensions), and both definitions follow it. Third exception of a kind: only on the metric, if
partial AUC is chosen (see 1).
```

</details>

<details><summary>Advocate: sorel_20m_malicious_pe</summary>

```text
Advocate opening brief: sorel_20m_malicious_pe (folder sorel_20m_malicious_pe_1m), 2026-11-09
Position: ship as defined, with two changes that need no decision (fix claim 17's wording; record the accepted
sentinel warning). Every open item is a curator weighing call; none breaks a validity Must.

1. Real, defensive use case with a split that matches it. Static PE detector at first sighting, refit monthly; temporal
   split on first_seen, three 30-day windows that tile the release's own test set (99,209 / 77,057 / 89,466 rows,
   train 985,619 / 1M / 1M). Split auditor: RIGHT; domain practitioner: inputs all available at prediction time,
   row = one block/allow decision. Rules: SEL-1/SEL-2 (Must), USE-1, SPLIT-1/SPLIT-19 (Must). Outranks any
   "family-grouped split" or "rebalance" objection: recurrence over time is what the deployed detector meets
   (split auditor), and validity Musts outrank value/quality Weigh calls.
2. No leak, confirmed independently four times. LEAK-10 fixed by construction (detection count + 11 tags dropped);
   task gamer: no exploit, every trick within +-0.0002 AUC of a random column; 0 exact copies across the split
   (0/75k gamer, 0.0% of 265,732 builder); column auditor: no leak among 2,322 columns. Rules LEAK-10, LEAK-16..20
   (Must). The "solved" flag (LightGBM 0.9973) is therefore a ceiling question, not a validity one.
3. Metric: keep roc_auc (MET-5 Should; MET-10 Weigh as amended 2026-11-02, per-dataset). SOREL names a range
   ("1 in 1000 or below") and no single bound, so a partial-AUC bound would be ours and a third MET-5 exception
   (precedent checker). Families still separate in log loss (0.053 / 0.078 / 0.134). Concession: ROC AUC ranks near
   the ceiling; mildest remedy is a REVIEW.md item to re-judge if MET-5 is amended on ember2024, not a block.
4. Time feature: as ember2024 option A (implemented) - PREC consistency. Effect at most +0.0008 AUC with the vector
   (builder, gamer +0.0001..0.0002); hour of day is known at prediction (USE-6, LEAK-10 not triggered). The
   practitioner's day-flooring is a mild, optional change; it is not a reason not to ship.
5. Claim 17 refuted (claim auditor: prefix 0 = 48.9% vs 50.5% malicious, ~40k extra benign train files, ~4% of the
   oldest train side; test windows unaffected, ratio 1.00-1.08). Real; Should-level (SEL/EV-1), not a leak. Mildest
   remedy: correct the version_comment (no decision). Switching SAMPLE_PREFIX to "8" is the next rung, folded into
   builder issue 3 (sample size), the curator's call.
6. Label prior drift (75-90% -> 27-38% malicious) and the dropped 2-4 grey zone are traits of the source, documented
   in the README; ROC AUC is prior-insensitive and "recent rows only" scores worse (gamer 0.9959-0.9971). USE-5/USE-8
   are fit "approximate", which is a Weigh, not a Must; remedy is documentation, already present.
7. Label-delay gap: measured, +0.00006..0.0006 AUC (SPLIT-10); no gap is right under ROC AUC. Only if the metric
   changes to low-FPR does a ~7-day gap follow (split auditor) - tied to point 3, independent of shipping.
```

</details>

<details><summary>Critic: sorel_20m_malicious_pe</summary>

```text
Critic, opening brief: sorel_20m_malicious_pe (folder sorel_20m_malicious_pe_1m), 2026-11-09
Position: ship only after changes 1-4. I do not argue for exclusion: the task is real (SEL-1/2/12, USE-1 hold), no leak was
found (task gamer, column auditor, leak probes), the split matches the use case (split auditor).

1. The sample is not what it says it is (validity of the row set; EV-1, USE-8 Should; claim 17 refuted).
   Problem: version_comment claims the SHA-256 prefix-0 sixteenth "depends on neither the file's label nor its time". The
   claim auditor measured otherwise: prefix 0 is 48.87% malicious against 49.9-50.8% for prefixes 1-f (z = 37); ~40k extra
   benign files (+9.5%) in the training period, packed into Jul-Aug 2017 (4.2x prefix 8 in 2017-07) and Jun-Jul 2018
   (1.75x). The release picked benign files of those months in sorted-SHA order, and prefix 0 is the most exposed slice.
   Effect: the training history (about 4% of the oldest train side) carries a sha-ordered benign batch, not the month's
   population; test windows are unaffected (1.00-1.08x). Small on ROC AUC, but the shipped text states a false fact.
   Remedy (mildest that makes the claim true): SAMPLE_PREFIX = "8" (in band every month), re-run prepare (4-40 min) and the
   probes; fold into builder issue 3. Fallback if refused: correct the comment and claim 17 with the measured numbers.

2. The label drops the hard cases; the shipped text must say so (USE-5, USE-8 Should).
   Problem: the target is >=5 vs <=1 detections 20 months later; the 2-4 grey zone (PUA, fresh low-detection malware) is
   absent from all 19.7M files (claim auditor item 4). The domain practitioner: these are exactly the files a detector
   meets at first sighting; their absence explains part of the 0.997 ceiling.
   Remedy: one sentence in fit_reason (not only the notes) that the grey zone is absent and test scores overstate deployment.

3. The metric does not score the decision the source names (MET-11 Must: metric fits the decision; MET-10 ceiling).
   Problem: every family scores ROC AUC 0.975-0.997 (LightGBM 0.9973 +- 0.001); nearly all the area lies at FPRs a vendor
   never deploys. The source: "1 in 1000 or below" (paper Sec. 1), plot.py reads TPR at 1e-5..1e-1; TPR at 0.1% FPR
   moves by points (0.929-0.945). Practitioner would pick roc_auc_score(max_fpr=1e-3); ~60 FP per window at 1e-3, stable.
   Remedy: decide on sorel's own facts (MET-10 as amended 2026-11-02: no family call with ember2024) for partial ROC AUC,
   max_fpr = 1e-3 (the bound the paper's sentence names). I accept this is a third MET-5 exception and so needs an MET-5
   amendment (principles.md Exceptions); if the curator declines, keep roc_auc and state the ceiling in the notes.

4. The hour of first_seen is one feed's rhythm, not a property of the file (USE-6, USE-8 Should).
   Problem: hour/weekday alone ROC AUC 0.605-0.626; adds <= +0.0008 AUC, but at 0.1% FPR moves TPR -0.57..+0.80 points
   (claim auditor item 6), the order of the families' differences in the region of point 3. Practitioner: transfers to no
   other vendor. Precedent gap: ember's recommendation A requires naming the arrival rhythm in fit_reason; sorel's does not.
   Remedy: floor first_seen to the day in _clean (keeps windows and trend). Minimum if kept: the fit_reason sentence, as
   ember. Decide as a linked per-dataset item, not a joint call.

5. If point 3 is taken, the no-gap split becomes optimistic (SPLIT-10 Should).
   Problem: training up to the window start vs 30 days before: +0.00006-0.0006 AUC but +1.3 to +3.0 TPR points at 0.1% FPR
   (split auditor 1). Labels were final 20 months later; a real refit has unsettled recent labels.
   Remedy: tie to point 3: with a low-FPR metric, a ~7-day gap; with roc_auc, no change.

6. Process: the proposed accepted warning is not written (claim auditor item 8): dataset.py has no
   accepted_check_warnings, README accepted: {}. Remedy: write the builder's reason on the curator's yes (CLEAN-10, as ember).

7. Quality notes (do not block): header_coff_timestamp holds 0 (1.83%) and dates after first_seen (2.6%; benign 4.3%,
   malicious 0.8%); keep raw, one sentence in the dtype note (column auditor Q1, CLEAN-10). Record original_source Company
   vs definition Other: one record-vocabulary note with ember (PROV-8).
```

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Judgment record**

```text
Verdict: ship after changes (text only; no row, column, split or metric change recommended).
Validity: SEL-1 holds (defensive detection, creators built it for ML); USE-6/USE-8 hold (every input known at first
  sighting; fit approximate, grey zone named); LEAK-10 triggered, fixed (detection count and 11 tags out); LEAK-42
  natural (near copies, share stated); SPLIT-10 holds (90-day gap; its length is a weighing, issue 7); SPLIT-15 holds
  (54.1/62.1/70.5%).
Value: MET-7/MET-10/MET-11 partial ROC AUC to FPR 0.001 stands (family order kept in 94-100% of resamples; 5e-3 less
  stable, 77-87%); test resolution SE about 0.003 per family on the sixteenth.
Quality: CLEAN-10 sentinel accepted (issue 5); hashed blocks plain (issue 4); 119 unparsed files proxy zeros (note).
Weighed: size +, source +, sibling ember2024 is a second source (not a duplicate) +, label grey zone -, terms -
  (release checklist, EV-4).
For the curator: issue 7 (length of the gap, a weighing), issue 8 (Selection Bias, cross item with ember2024),
  issue 9 (the 1/16 sample against a larger one).
```

**Decisions on trial**

| Decision | Ruling | One line |
|---|---|---|
| H: 30-day windows, 90-day gap | **reopen** (length only) | gap required (SPLIT-10) and reproduced exactly; the length is inferred from mixed sources and its cost was signed off as 0.0007 ROC AUC, it is 0.010-0.033 partial AUC; issue 7 |
| 1: prefix-0 sample | **stands** as "which prefix"; **reopen** as "sample or more" | excess benign files immaterial (+0.002, inside seed spread); the 12-04 `ok` never weighed the sample's size, and cesnet went the other way; issue 9 |
| 2: partial AUC at 1e-3 | **stands** | tried: bootstrap at 1e-3/5e-3/1e-2, false-positive composition; reason text falls short (paper's 3-4M condition, SE, one-detection false positives) -> text fixes |
| 3: first_seen to the minute | **stands** | tried: hour/minute/density attacks (task gamer) +0.001 to +0.004, within ±0.004 noise |
| 4: hashed blocks plain | **stands** | nothing new; no other representation exists |
| 5: sentinel warning | **stands** | -1 traced to signed hashing by two auditors |
| 6: near copies natural | **stands** | 20.0-21.3% share reproduced; family order same with/without; CC line still in ROC AUC -> text fix |

Not a curation issue: the Sophos terms ("no ... derivative works ... to a third party"). Both sides agree (EV-4, Must):
a release-checklist item with two options (exclude as `loan_default_prediction_challenge`, or ship the definition
only, built locally from the public bucket), filed beside `mortgage`, `zillow_prize`, `expresso_churn_prediction_1m`.
It does not touch the record's `Yes`.

**Changes that need no decision (text, with rule)**

1. Splits comment and the H CC line: the gap's cost in the declared metric (no gap vs 90: +0.016 to +0.033 partial AUC,
   devil's advocate; +0.021 to +0.027, domain practitioner; 30 vs 90: +0.010 to +0.013, task gamer), replacing
   "0.00006 to 0.0007 ROC AUC" (EV-8, writing).
2. Splits comment: the floor sentence, "any earlier 30-day window at a 90-day gap trains on 45.0% or less" (SPLIT-15).
3. Metric reason (MET-1/MET-2): the paper's condition ("validation sizes on the order of 3 to 4 million"), the
   measured resolution (bootstrap SE about 0.003; pairs within about 0.006 not reliably ordered), and that 77-97% of
   benign files above the threshold at 1e-3 have one vendor detection (tree families). `max_fpr` stays 0.001.
4. `fit_reason` (USE-5/USE-8): "the test holds only clear cases" -> clear cases on the malicious side; the benign
   files the low-rate region reads are mostly files one vendor flags.
5. Sample note (issue 1's reason): replace "185 GB for the whole frame" with the measured fact (check peaked at
   230 GiB at 1/16; the whole release needs 2.6-3.7 TB against 739 GB nodes) and state the cost as test
   resolution. Sample shares from the shipped rows (49.46% / 51.16%), not meta.db's 48.9% / 50.5%.
6. First-sighting note and `fit_reason`: hour/weekday effect in partial AUC (-0.0055 to +0.011 one seed, domain
   practitioner; at most +0.004, task gamer), one figure in both places; "alone ROC AUC" made consistent
   (0.565-0.626 out of time, claim auditor claim 19).
7. 12-04 near-copies CC line: add the partial-AUC loss (0.005-0.018) beside "under 0.001 ROC AUC".
8. Anomaly note: January-February 2017 (9,256 rows, 0.7%; 24-30% malicious, median 8 and 13 detections) is a
   different intake, too small to move a score.
9. `download_description`: why `pe_metadata` (515 GB) is not used (nested per-file pefile dumps, variable-length name
   lists; no detector reads them as columns).
10. Column note: the 119 unparsed files are NA in the three decoded columns and 0 elsewhere: proxy missing (CLEAN-10),
    0.01% of rows.
11. Cross text (cesnet): its sentence "no other v0.2 definition samples before its windows" is false; correct it when
    issue 9 is decided (cross_dataset_notes.md).

**Issues for the curator (ranked: validity first)**

**7. Keep the 90-day gap, or set it to 60 or 30 days? (SPLIT-10, Must; SPLIT-15) — reopens H**

* **Problem.** SPLIT-10 makes the gap the label's delay; SOREL dates no label, so the delay is inferred. The 12-03/04
  sign-off saw the cost as 0.0007 ROC AUC; under the declared metric the gap is the largest lever in the task, larger
  than the 0.008 step between families. Under SPLIT-10 the cost does not set the length ("whatever a measurement
  shows"); the evidence for the delay does, and it is mixed.
* **Advocate's best evidence.** The benign label is the absence of detections (0 or 1): Damballa leaves 7% of malware
  undetected by any engine after 30 days, and SOREL's malicious label needs 5 or more vendors, which accrue later than
  the first one; EMBER2024 waits 90 days for the same kind of label (SPLIT-10 admits a sibling's protocol); no source
  gives 60 days.
* **Critic's best evidence.** Damballa's 93% within a month, Zhu et al. ("a threshold of several engines is stable
  much sooner"), Miller et al.'s 1-4 weeks; EMBER2024's 90 days is that release's construction, not a measured delay;
  90 coincides with the floor's ceiling; the domain practitioner calls 90 "conservative against a vendor's in-house
  pipeline".
* **What would settle it.** Dated detection histories for SOREL's labels; the release has none.

| Option | Train shares | Partial AUC vs 90 days | Delay evidence |
|---|---|---|---|
| A. 90 days (implemented) | 54.1/62.1/70.5% | - | EMBER2024 protocol; Damballa's 7% open after 30 days on the benign side |
| B. 60 days | 62.1/70.5/78.8% | not measured (between A and C) | none published |
| C. 30 days | 70.5/78.8/86.7% | +0.010 to +0.013 (task gamer, noise ±0.004) | Damballa 93%, Zhu et al., Miller et al. |

* **Recommendation: A.** The label at risk is the benign one, and a month leaves 7% of eventual malware on that side
  under a one-engine count, more under a five-vendor count; B rests on no source. Whatever is chosen, text fix 1.
* **Reflection.** The decision did not go wrong on its evidence; the cost it was weighed against was in the metric the
  same review later dropped (12-04), so the length looked free. A weighing the new numbers make visible, not a rule
  error.

**8. Mark the missing 2-4-detection band `Selection Bias`, with ember2024_malware_detection? (selection.md "Selection bias"; USE-8) — overlooked, cross item**

* **Problem.** The release holds no file with 2-4 detections (benign 0-1, malicious 5-28; claim auditor claim 4).
  The record never asked the marker question; ember2024 (1-4 discarded) has the same gap and no marker.
* **Effect.** The declared metric reads that margin: 77-97% of benign files above the threshold at 1e-3 have one
  detection (59-66% MLP), against a base of 43-46%. The family order is the same with and without them (devil's
  advocate O1), so no comparison depends on it.
* **Critic (a).** "Only typical or confirmed cases" fits; the files exist and a deployed detector meets them (PUA,
  adware, fresh droppers: the domain practitioner's "hard cases"). The ember2024 advocate concedes the marker there and
  its precedent checker recommends it on both records.
* **Advocate (b), sorel only.** The "No marker when" clause: the band is how the threshold label comes to exist, in every public
  release of the task (EMBER 2017/2018, EMBER2024, SOREL); a vendor's in-house verdict is another target.
* **Setting it apart.** The clause's cases (granted loans, angiography) have no outcome at all for the excluded rows;
  here the excluded files have detections, and only the release's threshold drops them.

| Option | Effect |
|---|---|
| a. Add `Selection Bias` on sorel and ember2024; fit stays approximate | both records change tags; evidence (empty band, false-positive composition) goes in the record |
| b. No marker, one line citing the label-making clause, on both | no tag change; the reason is written |
| c. Nothing (implemented: never decided) | the question stays unanswered |

* **Cross item.** In the ember2024 debate both the advocate and the critic support the marker (the no-marker clause
  does not fit: the discarded 1-4-detection files exist and a detector meets them); ember2024 carries the same question as
  its issue 7, linked to this one, with the same options. Sorel does not differ in kind: its band is narrower (2-4; one-detection
  files stay as benign), which moves the selection's edge into the benign class the metric reads, not out of the task.
* **Recommendation: a**, decided once for both records, consistent with ember2024's. The marker is a concern flag;
  it changes no verdict. (b) is reasonable if the curator reads a threshold label's grey zone as the label's making.

**9. Keep the 1-in-16 sample, or build a larger one? (definitions.md row budget; EV-1; principles "Consistent judgement") — reopens issue 1's scope**

* **Problem.** Issue 1's `ok` (12-04) chose the prefix, not sample against more data; on 12-02 the same curator moved
  cesnet from a hash sample to its whole release. The fact that sets sorel apart is memory: 230 GiB at 1/16 (2,381
  columns against cesnet's 134), so the whole release (2.6-3.7 TB) exceeds the largest node (739 GB).
* **Effect.** The cost is test resolution, not training rows: bootstrap SE 0.0024-0.0063 on what ships against
  0.0010-0.0029 on 5/16 of the test files; family order kept 94-100% against 100%. Each window keeps 54k-65k benign
  files (cesnet's scarcity was 1.4-2.6 flows of a class).

| Option | Build | Resolution |
|---|---|---|
| A. 1/16, prefix 0 (implemented), recorded as an exception to the row budget on the memory fact | 230 GiB | SE about 0.003; order of families 0.008 apart holds |
| B. 2/16 (prefixes 0-1) | 460-700 GB, at the 739 GB node's edge; every count redone | SE about 1/sqrt(2) of A |
| C. Whole release | 2.6-3.7 TB, not buildable | - |

* **Recommendation: A**, with text fix 5 and the cesnet correction (text fix 11). B is the reasonable alternative
  if the curator weighs resolution as on cesnet; C is listed only to record why it is out.

**Task gamer's exploits**

| Exploit | Rule | Known? | Gain | Issue? |
|---|---|---|---|---|
| Arrival density, both sides / past only | LEAK-19, USE-6 (feed rhythm in `fit_reason`) | known (issue 3) | -0.002 to +0.004 | no, within noise and the note |
| Time of day of `first_seen` | USE-6/USE-8 | known (issue 3) | +0.001 to +0.003 | no; note restated (text fix 6) |
| Smoothing over test neighbours | LEAK-19 | new, fails | ≤ 0 | no |
| Row order within a minute | LEAK-19 | new, fails | AUC 0.50 | no |
| Exact copies across the split | LEAK-42 | known (issue 6) | 1, 1, 0 test rows | no |
| 30-day gap instead of 90 | SPLIT-10 (not an exploit: honest data the gap leaves out) | known (H) | +0.010 to +0.013 | issue 7 |

The definition has no `Potential leak, kept on purpose:` note; the only accepted warning is the sentinel (issue 5).

**Agreed facts**

* Split reproduced exactly (): train 54.1/62.1/70.5%; test mix 27.0/29.8/38.0% vs release 27.4/29.2/37.8%;
  labels mature at the release's end (≤8 detections 3.8% April, 5.1% January).
* 90 days is the longest gap keeping three windows above the 50% floor (120 days: 45.0%).
* ROC AUC at its ceiling (0.997-0.998); partial AUC to 1e-3 spreads the families (0.88-0.95).
* Prefix-0 benign excess: +0.002 mean effect (range -0.013 to +0.009), inside seed spread.
* Near copies 20.0-21.3% of test files, 99.8% label agreement; dropping them costs 0.005-0.018 partial AUC, order same.
* No exploit beyond ±0.004 partial AUC.
* The Sophos terms forbid sharing derivative works; EV-4 puts that on the release checklist.

**Consistency with precedent**

* Gap: ember2024_malware_detection waits 90-91 days for the same kind of label; A keeps the pair consistent, B/C
  would need the fact that sets SOREL's label apart (none is known).
* Marker: sarcoma, superconductivity, eryhemato_squamous_disease mark "only typical or confirmed cases"; the
  label-making clause cases (granted loans, heart_disease) have no outcome for the excluded rows. (a) follows the first
  group; (b) needs the curator to extend the clause. Either way ember2024 moves with sorel.
* Sample: departs from cesnet (whole release) on the memory fact; recorded as an exception, cesnet's sentence corrected.
* Near copies: consistent with ember2024 (kept, share stated) and naticusdroid (retired under a random split).
* Terms: `loan_default_prediction_challenge` was a release exclusion, not a curation verdict; EV-4 examples
  (`african_credit_scoring_challenge`, `mortgage`) stayed in the working copy.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict**

Ship as defined. No decision falls. Two decisions are weakened (the sample, issue 1, and the metric's written
reason, issue 2), and one text pattern needs a fix: three notes still give effects in ROC AUC after the metric moved to
the partial ROC AUC. A release-level fact the curation rules keep out of the verdict: the Sophos terms forbid sharing
the content or derivative works with third parties (quoted below), so whether a TabArena container may be published is
a question for the release maintainers, as `loan_default_prediction_challenge` was excluded from the release on
2026-11-12.

**Part 1: overlooked problems (confirmed), most fundamental first**

**O1. The false positives the metric scores are mostly files one antivirus vendor flags**

* **Problem.** A benign label means 0 or 1 vendor detections (45% of the release's benign files have 1). Among the
  benign test files above the threshold at a 0.1% false positive rate, the ones the partial ROC AUC integrates over,
  77-97% have one detection for the tree families and 59-66% for the MLP, against a base of 43-46% (all 3 windows,
  both test sizes; `da_posthoc_fp.csv`). So the score at 1e-3 mostly measures how a model ranks the files at the edge of
  the benign class, next to the 2-4-detection grey zone the release dropped, where label noise sits.
* **Test.** Partial ROC AUC with the one-detection benign files left out: +0.003 to +0.016 for the tree families
  (MLP +0.03 to +0.07), and the order of the five families is the same in every window with and without them.
* **Effect.** The ranking holds, so nothing in the task changes. What changes is what the score means: the fit text
  says the test "holds only clear cases", which is true of the malicious side but not of the region the metric reads.
* **Options.** (a) One sentence in `fit_reason`/the metric reason: most false positives at 0.1% are files one vendor
  detects, the benign class's grey margin (pro: true and measured; con: none). (b) Drop one-detection benign files
  (con: removes half the benign class and makes the task cleaner than a vendor's). (c) Nothing.
  **Recommendation: (a).**
* **Reflection:** a question nobody asked. The metric was weighed on its spread and its noise (issue 2), never on
  which files fill its region. Rule gap: MET-7/MET-10 say nothing about checking what a low-rate region holds when the
  label has a threshold margin; a line in metrics.md would help ("for a thresholded label, read who the false
  positives at the bound are").

**O2. Three notes give effects in ROC AUC after the metric moved to the partial ROC AUC**

* The splits comment says the no-gap train side "added 0.00006 to 0.0007 ROC AUC"; the first-sighting note says the
  hour and weekday "add -0.00001 to 0.0008 ROC AUC"; the 12-04 CC line on near copies says leaving them out "costs under
  0.001 ROC AUC" (the note itself does give the partial AUC loss, 0.005-0.018 for the other families).
* Under the declared metric (my runs, T5, 2 seeds): no gap against the 90-day gap +0.016/+0.019/+0.030 (seed 0) and
  +0.033/+0.026/+0.028 (seed 1), against a seed/sample spread of the same model of 0.002-0.011. The domain
  practitioner had +0.021 to +0.027, the task gamer +0.010 to +0.013 for a 30-day gap. The first sighting: -0.0055 to
  +0.011 (domain practitioner), at most +0.004 (task gamer): small, but not "under 0.001".
* **Options.** (a) Restate the three effects in the declared metric (recommended; text only). (b) Leave it.
* **Reflection:** a rule that is missing. Issue 2 changed the metric on 12-04 with "the gap stays the call of H", and
  nobody re-measured the numbers written under the old metric. The review skill could say: a metric change re-states
  every effect the notes quantify.

**O3. The sample's cost is in the test windows' resolution, not in the training rows; the whole release is out of reach**

The thread from the precedent checker (cesnet moved to the whole release on 12-02; sorel's 12-04 "ok" answered only
which prefix).
* **Memory facts:** the dataset check of the prefix-0 build peaked at 230 GiB, today's prep job at least 162 GiB. Linear in rows, the whole release (16x) needs 2.6-3.7 TB; the
  largest nodes (`cpuhighmem96mt`) have 739 GB. Cesnet's whole-release check peaked at 436 GiB. So option (b) of the
  precedent checker is not buildable with today's tooling; this is the fact that sets sorel apart from cesnet (2,381
  float columns, 230 GiB at 1/16), and the record does not state it (it gives only the 185 GB frame).
* **Scarcity comparable to cesnet's?** No. Cesnet's 1-in-20 sample left 1.4-2.6 flows of a class on some test days.
  Here each window keeps 54,072-65,345 benign files and the region rests on 54-65 of them. Measured on 5x the benign
  files (prefixes 0-4, 268k-322k benign per window, about what the 500k test budget allows on the whole release:
  311k-363k, `release_windows.csv`):

  | | T0 (ships, 1/16) | T5 (5/16) |
  |---|---|---|
  | bootstrap SE of the partial AUC, tree families | 0.0024-0.0063 | 0.0010-0.0029 |
  | share of resamples keeping the five families' order (T5 order) | 100% / 94% / 94% | 100% / 100% / 100% |
  | largest change of a family's score, T0 against T5 | 0.013 (lgbm_100, window 1); lgbm_500 0.0007-0.0058 | |

  The order of five families 0.008 or more apart survives on T0; pairs within about 0.006 do not reliably (the
  record's MLP / untuned LightGBM pair, 58-71%).
* **Options.** (a) Keep the sixteenth; write the memory fact (230 GiB at 1/16; whole release over the largest node)
  and the resolution (SE about 0.003 per family at 0.1%) in the sample note (recommended). (b) A larger sample,
  2/16 or 3/16 (in-band prefixes, `_1m`): SE down by 1.4-1.7x; memory 460-700 GB, at the edge of the cluster, every
  count redone. (c) A higher sampling rate for the test period only (prefix 0 before 12 Jan 2019, 0-4 after): 5x the
  test resolution at about 1.85x the frame; con: a sampling rate that changes at the test cut, a protocol nobody has
  used. (d) Whole release: not buildable.
* **Reflection:** a question nobody asked: issue 1 asked "which prefix", issue 2 named the 54-65 false positives as a
  con, but no option linked the two. The cesnet issue's "no other definition samples before its windows" was false
  and nobody checked it against this record.

**O4. Release-level: the terms of use forbid sharing derivative works**

The Terms and Conditions PDF (s3://sorel-20m, read 12-12): licence "solely for legitimate security research purposes
in the field of malware detection and analysis"; the licensee may not "republish, upload, post, transmit, resell,
distribute, or otherwise share or make accessible any Content or any portions thereof or any derivative works created
based on the Content, to a third party". The curation rules make a licence a note, never a verdict reason (EV-4,
selection.md), and the record's licence line says it. But publishing a container is sharing a derivative work, and
`loan_default_prediction_challenge` was excluded from the release for such terms (2026-11-12). Not a curation
finding; a question for whoever publishes v0.2 (the blind reviewer raised it too).

**Looked at and sound (one line each)**

* The prefix-0 benign excess (issue 1's subject): removing it (35,797 train files of 2017-07/08, 2018-06/07) moves
  lgbm_500 by -0.013 to +0.009 (mean +0.002) over 2 seeds x 3 windows, inside the seed spread (up to 0.011). No effect.
* A higher bound (the claim auditor proposed 1e-2; I tested ember2024's 5e-3): the families are closer there, and on T0 the order holds in
  only 77-87% of resamples (94-100% at 1e-3). A higher bound buys no stability; 1e-3 stands.
* The `solved` flag of the task probe (ROC AUC 0.996): answered by the metric (partial AUC 0.88-0.95 here); no lookup
  (shallow tree 0.83-0.86), no gamer exploit.
* The label's ascertainment depends on the inputs? Vendor detections are themselves static and dynamic scans of the
  same bytes, so the label is partly what a detector says; this is the field's labelling and USE-5 covers it.
* Label maturity at the end: flat detection profiles (split and claim auditors); not censored.
* Rows independent? No (families, same-minute batches); near copies are stated (LEAK-42), batches never span the gap.
* January-February 2017 differently labelled (split auditor): 0.7% of rows; the default would not even sample them in
  a `_1m` version. Immaterial.
* 119 unparsed files with zeros (column auditor): 0.01%; a note line, as it says.
* `pe_metadata` left out: a reason sentence is missing; the column auditor's (a) is right.
* Blind reviewer's points: the ceiling and the metric (the reason text does say why ROC AUC ranks on the third
  decimal); the sixteenth is in `task_summary.row`; label rules unpublished (in `fit_reason`); merged names
  ("AMD64 / ARM64") are the documented CLEAN-12 decoding.
* Task gamer: `first_seen` alone reversed (AUC 0.30) is the class-mix trend, cut by the gap; nothing to do.

**Part 2: the decisions**

| Decision | Who, when | Case against | My test | Recorded | Mine | Verdict | Rule |
|---|---|---|---|---|---|---|---|
| H: 30-day windows, 90-day gap | Andrej 12-03/04 | the gap was checked under ROC AUC; under the partial AUC it costs as much as a family step; a 30-day gap | no gap vs gap, 2 seeds, T0/T5 | +0.00006-0.0007 ROC AUC | +0.016 to +0.033 partial AUC (seed spread <= 0.011); gamer 30 d: +0.010-0.013 | **stands** (label-delay evidence unchanged; nothing on the data dates a label); text: state the cost (O2) and the 50% floor as the reason for walking back (split auditor) | SPLIT-10, SPLIT-15 |
| 1: SHA-256 prefix 0 sample | Andrej 12-04, ok | whole release as cesnet; or a larger sample for test resolution | memory from scheduler accounting; excess removed; T0 vs T5 | ~40k extra benign, effect not measured | excess: mean +0.002 (noise); whole release 2.6-3.7 TB vs 739 GB nodes; test SE 2-2.5x T5's | **weakened**: the sample stays, but its reason must be the memory fact and its cost the test resolution (O3) | definitions.md row budget, EV-1 |
| 2: partial ROC AUC, max_fpr 1e-3 | Andrej 12-04, b | too few false positives (paper's 3-4M caveat); 5e-3 as ember2024; what the region holds | bootstrap T0/T5, 1e-3 vs 5e-3; FP composition | 54-65 FPs; order kept except one close pair | order kept 94-100% at 1e-3, 77-87% at 5e-3; FPs 77-97% one-detection files | **stands** as a choice; reason text **weakened** (paper's size caveat; O1) | MET-7, MET-10, MET-11 |
| 3: first_seen to the minute | Andrej 12-04, ok | hour carries one feed's rhythm | panel numbers | <= 0.0008 ROC AUC | -0.0055 to +0.011 pAUC (DP), <= +0.004 (gamer); hour+weekday alone 0.565-0.626 (claim auditor) | **stands**; text numbers off (O2) | USE-6, USE-8 |
| 4: hashed blocks plain | Andrej 12-04, ok | feature groups | none needed | | | **stands** | CLEAN-26 |
| 5: sentinel warning accepted | Andrej 12-04, A | -1 is a missing code | panel recount | | -1 traced to names (claim/column auditors) | **stands**; 119 zero rows a note | CLEAN-10 |
| 6: near copies natural, share stated | Andrej 12-04, C | family memorisation flatters scores | not re-run (exact kNN); record's own pAUC numbers | -0.0005..-0.0007 ROC AUC | note has 0.005-0.018 pAUC for other families, order same | **stands**; CC line ROC-only | LEAK-42, SPLIT-13, SPLIT-25 |
| Rows with a vector only | builder | | | | | stands (USE-7; Table 1 matched) | USE-7 |
| Grey zone 2-4 absent | builder | | FP composition (O1) | | | stands, fit text to sharpen (O1) | USE-5 |
| Detection count + 11 tags out | builder | | | | | stands | LEAK-10 |
| 33 all-zero bins dropped | builder | judged on the sample only | | | | stands (CLEAN-5 over the task's rows, as ember2024) | CLEAN-5 |
| Three windows tiling the release test set, no `_1m` | builder | | split auditor | | | stands (forced by the floor) | SPLIT-15 |
| original_source Company vs Other | builder | | | | | stands (schema) | |

**Weakened: issue 1, the sample**

* **Case.** The whole release (cesnet's choice, 12-02) or a larger sample, since the declared metric rests on 54-65
  false positives a window.
* **Evidence.** O3: whole release not buildable (230 GiB at 1/16, 739 GB nodes); the sixteenth doubles the test SE
  but keeps the order of families 0.008+ apart; the prefix-0 excess has no measurable effect.
* **Options.** (a) keep, with the memory fact and the resolution in the note (recommended); (b) 2/16-3/16 in-band
  sample as `_1m` (more precision, at the cluster's edge, all counts redone); (c) a denser test-period sample (new
  protocol); (d) whole release (not buildable).
* **Reflection:** a question nobody asked (sample against whole, and the sample's effect on the metric), and a precedent
  (cesnet) whose issue text missed this record.

**Weakened: issue 2's written reason**

* **Case.** The reason quotes the paper's "1 in 1000 or below ... evaluate with confidence" without its condition (3-4
  million validation files; EMBER's 200k called too small), and says nothing about who the false positives are.
* **Evidence.** Claim auditor (quote); O1 (77-97% one-detection files); O3 (SE about 0.003).
* **Options.** (a) Keep max_fpr 1e-3, add the caveat, the measured SE and the false-positive composition to the
  reason (recommended). (b) max_fpr 5e-3: refuted as a stability gain (above). (c) Nothing.
* **Reflection:** evidence misread in part: the quote was read for its range, not its condition.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Side: the earlier curator's decisions (issues 1-6 and H of 2026-12-03/04).

Position: **ship as defined; every decision stands as a choice.** I concede three text fixes (the effects still in ROC
AUC, the sample's reason, the metric's reason) and that the Sophos terms are an open release-checklist item. None of
them is a reason to change the task.

**Opening brief**

**1. The Sophos terms are noted as the rules ask; publishing a container is a release-checklist question, not a curation verdict**

* **Claim.** The devil's advocate's O4 is a true fact about the terms, and the record already handles it the way the
  rules prescribe. It does not touch any decision on trial.
* **Evidence.**
  * The licence line states the restriction: `dataset.py:336-338` ("for security research on malware detection; no
    redistribution of the content or of works derived from it. Code: Apache-2.0"), README:165. The screening comment
    (record line 39) cites the Terms PDF as "noted only, EV-4".
  * EV-4 (Must) says a no-redistribution rule is "a one-line note in the record ... never the reason for a `No`". It
    also says terms "that bear on whether a collection may ship the data are items of the release checklist, checked
    before a release and not in curation". `selection.md`, "Ethics, licence", repeats this. The rule's own examples
    are still in the working copy under such terms: `african_credit_scoring_challenge` (Zindi "private property of the
    client") and `mortgage` (Credit Risk Analytics: no commercial use, no redistribution).
  * `loan_default_prediction_challenge` is not a curation precedent. It was a release decision (Myunghwan, CHANGELOG
    2026-11-12) that "supersedes ship acceptance without asserting a scientific defect". MET-4's Cases row also logs
    it as "excluded from release for redistribution restrictions". That is the route EV-4 names, taken at release time.
  * SEL-1 / P1 (Must, ethics) does not apply:
    * The creators built the release for ML ("A Large Scale Benchmark Dataset for Malicious PE Detection").
    * The task is defensive detection.
    * No binary ships, only the EMBER vectors of the bytes.
    * Benchmarking a detector falls within the stated purpose ("security research ... in the field of malware
      detection").
  * PROV-8/PROV-10 hold: the source is the original Sophos release, and the citation is Harang and Rudd 2020.
  * The definition redistributes nothing. It downloads `meta.db` and the LMDB from the public bucket with
    `--no-sign-request` (`download_description`). Only a built container would be a derivative work.
* **Why it outranks the objection.** EV-4 is a Must that forbids using terms as a verdict reason. The remedy ladder
  (principles 5) takes the mildest remedy, "keep with a note", and the note is there. Whether the container goes into
  the published v0.2 is for the release maintainer (the cesnet/Zindi/CRA items sit on the same checklist).
* **What I concede.** A release-checklist item should be filed for sorel now, with the quoted clause ("derivative
  works ... to a third party") and two options: exclude it like SuperLender, or ship the definition only, built locally
  from the public bucket. The licence line could quote the purpose clause verbatim. Neither option changes the record's
  `Yes`.

**2. H, the 30-day windows with a 90-day gap, stands: the split reproduces exactly and the gap is the longest the floor allows**

* **Evidence.**
  * The split auditor () reproduced every count. Train shares are 54.1/62.1/70.5%. The test class mix
    matches the release's (27.0/29.8/38.0% against 27.4/29.2/37.8%). Labels are mature at the end: the detection
    profile is flat, with ≤8 detections 3.8% in April and 5.1% in January.
  * 90 days is the longest gap that keeps three windows above the 50% floor. At 120 days the oldest window falls to
    45.0%.
  * The gap rests on how the label is made:
    * vendor detections settle over weeks to months;
    * Damballa: 7% still undetected after 30 days;
    * the same-family precedent `ember2024_malware_detection` waits 91 days (precedent checker: consistent).
  * The task gamer's +0.010-0.013 pAUC for a 30-day gap is the price of that gap. The gamer's own "deciding fact" is
    the label delay, and that is the evidence H rests on.
* **Rule.** SPLIT-10 (Must): train as deployed, with the gap equal to the target delay. SPLIT-15 (the floor). SPLIT-19
  (the windows tile the source's own test set).
* **What I concede.** The splits comment still gives the gap's cost in ROC AUC (0.00006-0.0007). Under the declared
  metric it is +0.016 to +0.033 pAUC (devil's advocate O2). Restate it, and add the split auditor's floor sentence ("an
  earlier window would train on 45.0% or less"). This is an inherent warning of the chosen gap, not a new decision.

**3. Issue 2, the partial ROC AUC at max_fpr 0.001, stands, and the second round makes it stronger**

* **Evidence.**
  * ROC AUC is at its ceiling. The blind reviewer got 0.997-0.998 on every window, and the temporal split costs only
    0.001 against a random one. Unprompted, the blind reviewer asked for exactly "the true-positive rate at a
    false-positive rate of 1e-3".
  * Under the declared metric the families spread: 0.94-0.95 for tuned LightGBM (task gamer), 0.88-0.95 across the
    families (devil's advocate).
  * Stability (devil's advocate bootstrap):
    * at 1e-3, the five families keep their order in 94-100% of resamples;
    * at ember2024's 5e-3 the families sit closer and only 77-87% keep their order;
    * the claim auditor's 1e-2 is closer still.
    * So a higher bound buys no stability.
  * The bound is the source's: the paper says "1 in 1000 or below" (MET-11, from context). ember2024 takes its 5e-3 from
    its own authors, and the precedent checker found the two consistent.
* **Rule.** MET-7, MET-10, MET-11. EV-4's second bullet does not apply: the evidence is our own splits.
* **What I concede.** Add to the reason:
  * the paper's condition (it means validation sets of 3-4M files);
  * the measured standard error (about 0.003 per family on the shipped sixteenth);
  * one sentence from O1: most false positives at 0.1% are one-detection files at the benign margin.

  The family order is the same with and without those files, so this is text only.

**4. Issue 1, the sixteenth taken before the split, stands; the cesnet comparison fails on the facts that set them apart**

* **Evidence.**
  * The whole release is not buildable today. The prefix-0 dataset check peaked at 230 GiB.
    Scaled linearly, 16x needs 2.6-3.7 TB, and the largest node has 739 GB (devil's advocate O3). Cesnet's
    whole-release check peaked at 436 GiB, because cesnet has 134 columns and sorel has 2,381.
  * The precedent checker's own recommendation is "(a) if a whole-release build is out of reach", and it now is out of
    reach.
  * The prefix-0 benign excess, issue 1's subject, has no measurable effect. Removing it moves lgbm_500 by a mean of
    +0.002 (range -0.013 to +0.009) over 2 seeds x 3 windows, inside a seed spread of up to 0.011.
  * The test windows keep the release's class mix.
  * Scarcity is not like cesnet's. Each window keeps 54k-65k benign files, against cesnet's 1.4-2.6 flows of a class.
    At 1e-3 the order of families 0.008 or more apart holds on the shipped sample.
* **Rule.**
  * principles.md "Consistent judgement": a precedent decided the other way is followed unless the facts differ, and
    here the deciding fact, memory, differs.
  * definitions.md "Larger than the row budget".
  * EV-1.
  * The remedy ladder: keep with a note.
* **What I concede.** The 12-04 `ok` answered "which prefix", not "a sample or the whole release" (precedent checker).
  The decision stands, but its reason has to become the memory fact and its cost the test resolution (devil's advocate
  O3 (a)). Record it as an exception to the row-budget protocol so that cesnet's "no other definition samples" is
  corrected. A larger in-band sample (2/16-3/16) is a reasonable alternative for the second curator, at the cluster's
  edge. That makes it a reopen at most, not a fall.

**5. No leak: the task gamer could not game it, and issue 3 (first_seen to the minute) stands**

* **Evidence.**
  * The task gamer found nothing beyond ±0.004 pAUC seed noise:
    * arrival density, past or both sides: -0.002 to +0.004;
    * time of day: +0.001 to +0.003;
    * smoothing over test neighbours: ≤0;
    * row order within a minute: AUC 0.50.
  * Dropping `first_seen` changes nothing beyond noise.
  * Exact copies across the split: 1, 1 and 0 test rows.
  * The detection count and 11 behaviour tags are out (LEAK-10).
  * The disarming does not show in the features (task gamer).
  * Every column is known at first sighting (column auditor: "ship as defined").
* **Rule.** USE-6, USE-8 (`first_seen` is the prediction point; the feed rhythm is named in `fit_reason`), LEAK-10,
  LEAK-19.
* **What I concede.** The first-sighting note's "-0.00001 to 0.0008 ROC AUC" should be restated in pAUC (-0.0055 to
  +0.011 by the domain practitioner, ≤+0.004 by the task gamer). That is still small, and the decision is unchanged.

**6. Issues 4, 5 and 6 stand: hashed blocks plain, the -1 sentinel accepted, near copies kept as natural**

* **Evidence.**
  * Issue 6:
    * 20.0-21.3% of test files have a training file within distance 0.5, with 99.8% label agreement;
    * leaving them out costs other families 0.005-0.018 pAUC (record note) and leaves the family order unchanged.
    * The split is temporal, so known-family variants arriving later are the task. Contrast naticusdroid, retired for
      families on both sides of a random split (precedent checker: consistent).
  * Issue 5: the claim and column auditors traced the -1 values to EMBER's signed hashing, so they are not a missing
    code.
  * Issue 4: 97% of the vector is hashed bins or histograms. No benign binary ships, so no other representation exists.
    ember2024 does the same.
* **Rule.** LEAK-42, SPLIT-13, SPLIT-25; CLEAN-10; CLEAN-26/CLEAN-24.
* **What I concede.** The 12-04 CC line on near copies gives only "under 0.001 ROC AUC". Add the pAUC loss: text.

**7. Value: the largest public static-detection table, and no duplicate of its sibling**

* **Evidence.**
  * 19.4M dated files in the release, 1.25M shipped. Every independent reviewer would include it:
    * the blind reviewer: "include with changes", and both of its changes (metric, sample documentation) are done;
    * the domain practitioner: "fit approximate", agreeing with the record;
    * the column and split auditors: ship.
  * The precedent checker found every decision consistent except the sample, which is point 4.
  * `ember2024_malware_detection` covers the same task with other files (2023-2024) and other labels. It is a second
    source, not a duplicate.
* **Rule.** PROV-4; principles "Tensions: same task, another source" (Lennart's 11-08 acceptance of both); USE-5 (fit
  approximate for unpublished labels; the grey zone is stated).
* **Why it outranks.** No validity failure (P1-P5) survives the second round. What is left is text and one
  release-checklist item, and the remedy ladder stops at "keep with a note".

**Summary of concessions (all text, no task change)**

1. Effects still in ROC AUC: the gap, the first sighting and the near copies, restated in pAUC (devil's advocate O2).
2. The sample's reason becomes the memory fact (230 GiB at 1/16; the whole release is over the largest node). Its cost
   is the test resolution (SE about 0.003). It is recorded as an exception to the row-budget protocol.
3. The metric's reason gains the paper's 3-4M condition and the false-positive composition (O1).
4. The splits comment gains the floor sentence.
5. A release-checklist item for the Sophos terms (exclude, or ship the definition only), outside the record's verdict
   (EV-4).

**Rebuttal**

**Disputed**

**Critic 1: reopening H's length (90/60/30) because the gap costs 0.010-0.033 pAUC.** I dispute the reopening, not
the text fix.
* SPLIT-10 (Must) sets the gap's length from the target's delay. It holds "whatever a measurement shows": a gap that
  costs score is the point of the rule, not a sign that the gap is too long. The comparison with the family step
  (about 0.008) therefore weighs something the rule excludes. A cost in partial AUC is no more a reason to shorten the
  gap than the old 0.0007 ROC AUC was a reason to keep it.
* The delay evidence the critic reads as "about a month" does not cover a 0/1-detection benign label:
  * Damballa leaves 7% of malware undetected after 30 days. Those files sit in a 30-day training side as benign under
    the release's own rule (0 or 1 detection). The benign label is the one that needs time: it is the absence of
    detections.
  * Zhu et al.'s "stable much sooner" is about a five-engine threshold on the malicious side.
  * SPLIT-10 names "a sibling dataset's protocol" as admissible evidence for an inferred delay. EMBER2024 waits 90 days
    for the same kind of label.
  * The labels were final only in December 2020, 20+ months on.
  * No source gives a 60-day figure, so option 60 would rest on less evidence than 90, not more.
* The critic says 90 equals the floor's ceiling. That is a coincidence of fact, not a reason. The split auditor found
  "nothing in the data contradicts it", and the record's 12-03 answer states the floor openly.
* The critic does not ask for a shorter gap. The new fact is a measured cost, which SPLIT-10 says does not decide the
  length. That fails the second-round bar ("an issue only where the second curator could reasonably decide
  otherwise", on the rule's own ground).
* Conceded: if the mediator still puts the length to the curator, frame the options on delay evidence and show the
  cost only as information:
  * 90, implemented;
  * 60, with no published delay behind it;
  * 30, with Damballa's 7% open labels on the benign side.

**Critic 3: `Selection Bias` for the missing 2-4-detection band.** I dispute marker (a) and support (b): no marker,
with one line saying why, decided as a cross item with ember2024 (two datasets, so a cross item fits).
* selection.md exempts the marker when "the selection is how the label comes to exist, so every dataset of the task
  has it". Here the band is the label's definition: `is_malware` is defined only outside 2-4 detections. EMBER
  (2017/2018), EMBER2024 and SOREL all draw the same gap.
* "A vendor labels them" is a different label, an in-house verdict with other inputs. A dataset that held them would
  carry another target, not the same target with less selection. The granted-loans case has the same shape: rows
  without the label's defining evidence are not rows of this task.
* The concern the marker would flag is already named in the definition (USE-5, fit approximate, the grey zone in
  `fit_reason`). The marker would add no information the curator needs.
* Measured: the five families keep their order with and without the one-detection benign files (devil's advocate O1).
  So no model comparison depends on the selection.
* Conceded:
  * The record never answered the question, and it should, with that one line.
  * `fit_reason` must say that the low-rate region reads mostly one-detection benign files (critic 2, O1).
  * If the curator reads the band as a release choice rather than the label's making, (a) is a reasonable call.
    Either way it applies to ember2024 too, and it changes no verdict.

**Critic 4 (b): putting a larger in-band sample (2/16-3/16) to the curator.** I dispute it as a separate issue.
* The test resolution is the inherent cost of the only buildable choice. Under the round's practice, that cost is an
  accepted warning, proposed with the decision.
* The facts:
  * the order of families 0.008 or more apart holds on what ships (94-100%);
  * 2/16-3/16 needs 460-700 GB, at the edge of 739 GB nodes, with every count redone;
  * cesnet's case was 1.4-2.6 flows of a class on a test day, not 54k-65k benign files.
* Conceded:
  * the sample's reason and resolution go in the note;
  * cesnet's false sentence "no other definition samples before its windows" is corrected as a cross item;
  * the mediator may list 2/16 as a non-recommended row of issue 1.

**Conceded (agree with the critic)**

* Critic 1 (a): the gap's cost restated in partial AUC in the splits comment and the H CC line.
* Critic 2: the metric's reason gains:
  * the paper's 3-4M condition;
  * SE about 0.003 (pairs within about 0.006 not reliably ordered);
  * the false-positive composition.

  `fit_reason` changes to "clear cases on the malicious side". `max_fpr` stays 0.001.
* Critic 4 (a): the 185 GB sentence is replaced by the measured memory fact (230 GiB at 1/16; the whole release is over
  the largest node).
* Critic 5: every effect restated in the declared metric, with one hour/weekday figure in both places. The sample
  shares should be the shipped rows' 49.46% / 51.16%, not meta.db's 48.9% / 50.5%.
* Critic 6, all text:
  * the floor sentence in the splits comment (SPLIT-15);
  * January-February 2017 as a note;
  * the `pe_metadata` reason in `download_description`;
  * the 119 unparsed files as proxy-missing zeros (CLEAN-10, 0.01%).
* Critic 7: agreed in full. A release-checklist item, not a curation reason (EV-4). It sits with `zillow_prize`,
  `mortgage` and `expresso_churn_prediction_1m`.

**Net**

* Every decision stands. Issue 1's and issue 2's reasons are rewritten.
* One cross item: the marker question for the 2-4 band, with ember2024. I recommend no marker, with the reason stated.
* No reopen of H.
* The rest is the text-fix list and one release-checklist item.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position**

Ship only after changes. No Must fails on the data: the inputs exist at the first sighting, the label is out of the
inputs, the split is the release's own test set, and the gamer found nothing. But three decisions now rest on reasons
that are wrong or incomplete under the metric the curator chose on 12-04: the gap's cost, the metric's quote and the
sample's reason. One of them, the gap's length, is a call a second curator could reasonably take otherwise. One more is overlooked: the
`Selection Bias` question for the dropped 2-4-detection files. The rest are text.

**Opening brief (most fundamental first)**

**1. The 90-day gap: its length rests on one sibling's protocol, and the cost it was signed off on is wrong (SPLIT-10, Must; SPLIT-14/15)**

* **Problem.** The gap is required (SPLIT-10, Andrej's principle of 12-03); I do not dispute that. Its length is
  inferred, and the signed-off reasoning quoted its cost as negligible: the splits comment says training up to the
  window "added 0.00006 to 0.0007 ROC AUC". Under the declared partial ROC AUC at 1e-3 the gap is the largest single
  lever in the task:
  | Comparison | Partial AUC gain | Source |
  |---|---|---|
  | no gap vs 90 days, untuned LightGBM, 200k train | +0.021 / +0.021 / +0.027 (TPR@1e-3 +2.8 to +4.3 pt) | domain practitioner |
  | no gap vs 90 days, 2 seeds, T5 | +0.016 to +0.033 (seed spread up to 0.011) | devil's advocate |
  | 30-day gap vs 90 days | +0.010 to +0.013 (noise ~0.004) | task gamer, `gap30` |
  The step between model families the metric is meant to rank is 0.008 or more (devil's advocate O3).
* **Effect on the real task.** The gap now sets a large part of what the score measures. Its length deserves the
  strongest evidence in the definition; it has the weakest. The record's own evidence table: Damballa (93% of malware
  detected by some engine within a month) and Zhu et al. ("a threshold of several engines is stable much sooner" than
  single engines) both point to about a month; Miller et al. use 1 to 4 weeks. Only EMBER2024's 90-day pull supports
  90 days, and that is a dataset's labelling protocol, not a measured delay. The release dates no label (claim auditor
  claim 25). And 90 days is exactly the longest gap that keeps all three windows above the 50% floor (split auditor
  table; the Answer of 12-03 says so), so the number coincides with the floor's ceiling rather than with a measured
  delay. The domain practitioner (a vendor's view) calls 90 days "conservative against a vendor's in-house pipeline".
* **Remedy (mildest first).** (a) Restate the gap's cost in the declared metric in the splits comment and the H CC
  line (text; needed whatever is chosen). (b) Reopen the length for the curator with options 90 (implemented), 60
  (train sides 62.1/70.5/78.8%, floor kept) and 30 (the four weeks the field waits; 70.5/78.8/86.7%), each with its
  measured cost. I recommend (a) and (b); I do not ask for a shorter gap myself, only that the length be weighed on
  evidence that is now known to matter.

**2. The metric's written reason misquotes its source and misdescribes what it scores (MET-1, MET-2, Must; MET-7)**

* **Problem.** The reason says the paper's size "now allows us to evaluate with confidence" at "1 in 1000 or below".
  The paper ties that to its own size: "validation sizes on the order of 3 to 4 million examples are sufficient ... to
  assess performance at lower false positive rates", and calls EMBER's 200k test files too small for it (claim auditor,
  claim 11). Our windows hold 54,072-65,345 benign files, so 54-65 false positives bound the region. Second, the
  region is not the "clear cases" the fit text promises: 77-97% of the benign files above the threshold at 1e-3 have
  one vendor detection (tree families; 59-66% MLP), against a base of 43-46% (devil's advocate O1,
  `da_posthoc_fp.csv`). The metric reads the benign class's grey margin, next to the dropped 2-4-detection files.
* **Effect.** The choice survives the attack: family order holds in 94-100% of benign resamples at 1e-3; 5e-3 is
  less stable (77-87%), so a higher bound buys nothing (devil's advocate). But a reader of the reason would believe
  the source endorses 1e-3 at this size, and the `fit_reason` ("the test holds only clear cases") is false for the
  region the score is computed on.
* **Remedy.** Keep `max_fpr` 0.001. Rewrite the reason with the paper's size condition, the measured resolution
  (bootstrap SE about 0.003 per family; pairs within ~0.006 not reliably ordered) and the false-positive composition;
  sharpen `fit_reason` to "clear cases on the malicious side; the benign files the low-rate region reads are mostly
  files one vendor flags" (USE-5). Text only.

**3. The dropped 2-4-detection files: no `Selection Bias` marker and no answer why not (selection.md "Selection bias", the marker table; USE-8)**

* **Fact.** The release holds no file with 2 to 4 detections: benign 0 or 1, malicious 5 to 28 (claim auditor claim
  4, `release_counts.json`). The record's front matter has no `Selection Bias` tag, and neither the record nor its
  review asks the marker question: the grey zone is handled only as USE-5/USE-8 (fit approximate, `fit_reason`
  "the test holds only clear cases"; review lines 457, 480). The same holds for ember2024_malware_detection, which
  discards files of 1 to 4 engines and also lacks the marker (the coordinator's note from the ember devil's advocate).
* **Why it fits the pattern.** The marker is for rows "not drawn from the population the use case predicts for ...
  only typical or confirmed cases" (selection.md). A deployed detector meets the 2-4-detection files (PUA, adware,
  fresh droppers: the domain practitioner's "my hard cases"); the task never shows them. The effect is measurable: the
  benign files the declared metric reads at 1e-3 are 77-97% one-detection files, the edge next to the removed band
  (devil's advocate O1). The rule also says the marker stays when the fit is approximate, and does not by itself
  change the verdict (eryhemato_squamous_disease, naticusdroid).
* **The case against the marker.** The "No marker when" list exempts a selection that "is how the label comes to
  exist, so every dataset of the task has it". A threshold label with a gap is the field's convention (EMBER, EMBER2024,
  SOREL), so an advocate can read it as the label's making. I think it does not fit: the files exist and a vendor
  labels them; only the public releases drop them.
* **Options.** (a) Add `Selection Bias` to the record (fit stays approximate; `fit_reason` already names the gap;
  the record gives the evidence: the empty 2-4 band and the false-positive composition). (b) No marker, with one line
  saying why (the exemption above). (c) Nothing (the question stays unanswered). **Recommendation: (a)**, decided
  together with ember2024 as a cross item, since both records have the same gap.

**4. The sample: issue 1's `ok` never decided sample against whole release, and its written reason is not the real one (definitions.md row budget; principles "Consistent judgement"; EV-1)**

* **Problem.** Issue 1 asked "which prefix"; the `ok` keeps what is implemented and decides nothing else
  (precedent checker). Two days earlier the same curator moved `cesnet_quic22_service_classification` from a fixed hash
  sample to the whole release against the same kind of memory argument, and cesnet's issue said "no other v0.2
  definition samples before its windows", which was false for this record (precedent checker). The definition's stated
  reason is "185 GB for the whole frame"; cesnet was built at 600-720G on that kind of estimate.
* **The fact that settles the whole-release option.** The 1/16 build's check peaked at 230 GiB (); linear
  in rows, the whole release needs 2.6-3.7 TB against 739 GB nodes (devil's advocate O3). So whole release is out, and
  I concede the sample. The prefix-0 benign excess has no measurable effect (mean +0.002, inside seed spread).
* **What the sample does cost.** Test resolution, not training rows: bootstrap SE of the partial AUC 0.0024-0.0063 on
  what ships against 0.0010-0.0029 on 5/16 of the test files; family order kept 94-100% against 100% (devil's
  advocate table). A 2/16 or 3/16 sample (460-700 GB, at the cluster's edge) or a denser test-period sample are
  buildable; cesnet shows this curator pays build cost for more data.
* **Remedy.** (a) Keep the sixteenth; replace the 185 GB sentence with the measured fact (230 GiB at 1/16; the whole
  release above the largest node) and state the resolution in the sample note. (b) Put to the curator whether a
  larger in-band sample is worth the build, since the cesnet weighing went the other way; the implemented row is (a).
  Also correct cesnet's false consistency sentence (a cross item, since two datasets are involved).

**5. Three effects are still given in the metric the curator dropped (EV-8 claims hold on the data; writing)**

* The first-sighting note: hour and weekday "add -0.00001 to 0.0008 ROC AUC"; under the declared metric -0.0055 to
  +0.011 (domain practitioner, one seed; within model spread) and at most +0.004 (task gamer). `fit_reason` says
  "alone ROC AUC 0.61 to 0.63", the notes say 0.60-0.63; measured out of time 0.565-0.626, partial AUC 0.500-0.501
  (claim auditor claim 19).
* The 12-04 near-copies CC line says "costs under 0.001 ROC AUC"; the note itself gives 0.005-0.018 partial AUC.
* The sample shares 48.9%/50.5% are meta.db shares including vector-less files; shipped rows give 49.46%/51.16%
  (claim auditor claim 5).
* **Remedy.** Restate in the declared metric; one figure for hour/weekday in both places. No decision changes:
  decision 3 (minute resolution) and 6 (near copies) stand on these numbers too.

**6. Text gaps in the splits comment and the column notes (SPLIT-15, Should; CLEAN-12, CLEAN-10)**

* **Floor reason.** The comment justifies three contiguous windows by "the release's test set" and "the fewest the
  protocol takes"; the real constraint is that any earlier 30-day window at a 90-day gap trains on 45.0% or less (from
  2018-12-13; 41.6%, 38.6% further back), so the windows cannot spread (split auditor note 1). SPLIT-15 asks for it.
* **January-February 2017** (9,256 rows, 0.7%): 24-30% malicious with median 8 and 13 detections, against 74%+ and
  22-25 from March 2017 (split auditor note 3; the column auditor sees the same break at 2017-03). A different intake,
  too small to move a score.
* **`pe_metadata`.** `download_description` says only "Not needed: the 515 GB `pe_metadata` LMDB". It holds the
  unhashed names EMBER hashes, the one file that could undo the hashing the definition repairs for three fields
  (column auditor question 1). The reason (nested per-file pefile dumps, variable-length name lists no detector reads
  as columns, 515 GB) belongs in the text.
* **119 unparsed files** are NA in the three decoded columns but 0 in every other header, section and import value:
  proxy missing values (CLEAN-10), 0.01% of rows (column auditor question 2).
* **Remedy.** One sentence each in the splits comment, the anomaly note and `download_description`, one note line for
  the 119 files. No data change.

**7. Terms of use: accurately stated, a release-checklist item, not a curation reason (EV-4, Must; selection.md "Ethics, licence")**

* **Fact.** The Sophos terms (read by the devil's advocate, 12-12) restrict use "solely for legitimate security
  research purposes in the field of malware detection and analysis" and forbid sharing "any Content ... or any
  derivative works created based on the Content, to a third party". The definition's licence line states both ("for
  security research on malware detection; no redistribution of the content or of works derived from it"); the record
  notes the PDF under EV-4. A TabArena container is a derivative work.
* **Rules.** EV-4 (Must) makes licence terms never a verdict reason and never a curator issue; terms that bear on
  shipping are release-checklist items. `loan_default_prediction_challenge` was removed on 2026-11-12 (Myunghwan) as
  "a case-specific release exclusion despite the usual convention", explicitly not a scientific verdict. Other shipped
  definitions carry no-redistribution terms too (`zillow_prize`, `mortgage`, `expresso_churn_prediction_1m`).
* **Remedy.** None in the review. The release owner should see this dataset's clause on the release checklist
  together with those others, since the one precedent went to exclusion; I do not count it against shipping.

**Decisions on trial, my reading**

| Decision | My verdict | Why |
|---|---|---|
| H: 30-day windows, 90-day gap | reopen (length) | gap required (SPLIT-10); 90 days rests on EMBER2024's protocol alone and equals the floor's ceiling; its cost was signed off as 0.0007 ROC AUC, it is 0.016-0.033 partial AUC (point 1) |
| 1: prefix-0 sample | stands, reason text falls | whole release not buildable (230 GiB at 1/16 vs 739 GB nodes); excess immaterial; the cost is test resolution (point 4) |
| (none): 2-4 band dropped, no marker | open, overlooked | pattern "only typical or confirmed cases"; never asked (point 3) |
| 2: partial AUC at 1e-3 | stands, reason text weakened | order stable at 1e-3, less at 5e-3; quote missing its size condition; region is one-detection benign files (point 2) |
| 3: first_seen to the minute | stands | partial-AUC effect within model spread; text numbers off (point 5) |
| 4: hashed blocks plain | stands | nothing new |
| 5: sentinel warning | stands | -1 traced to signed names by two auditors |
| 6: near copies natural | stands | CC line in the old metric only (point 5) |

**Rebuttal (to the advocate's opening brief)**

**Conceded**

* **Advocate 1, terms (my 7).** Agreed in full: EV-4 (Must) puts the terms on the release checklist, not in the
  review. I support the advocate's checklist item (the "derivative works ... to a third party" clause, options: exclude
  as SuperLender, or ship the definition only), and quoting the purpose clause verbatim in the licence line.
* **Advocate 3, metric (my 2).** Agreed: `max_fpr` 0.001 stands. The advocate concedes the three additions I asked
  for (the paper's 3-4M condition, SE about 0.003, the one-detection false positives), so we differ on nothing. The
  `fit_reason` sentence "the test holds only clear cases" should change with it (USE-5), since the region the score
  reads is not clear cases.
* **Advocate 4, sample (my 4).** Agreed: the sample stays, its reason becomes the 230 GiB fact, its cost the test
  resolution, it is recorded as an exception to the row-budget protocol, and cesnet's sentence is corrected. The
  advocate itself calls a 2/16-3/16 sample "a reasonable alternative ... a reopen at most". That is my position: an
  option for the curator, the implemented row (a).
* **Advocate 5 and 6, issues 3-6.** Agreed: they stand; the ROC AUC numbers are restated in partial AUC (my 5). No
  leak; I never argued one.
* **Advocate 7, value.** Not contested.
* **Text (my 6).** The advocate concedes the floor sentence; the other lines (Jan-Feb 2017, `pe_metadata`, the 119
  files) it does not contest.

**Disputed**

**H, the gap's length (advocate 2, my 1).** The advocate's case for 90 days has three legs; none is evidence of the
delay that SPLIT-10 (Must) makes the gap equal to.
* "The longest gap that keeps three windows above the floor." That is a ceiling SPLIT-14/15 sets, not a measure of
  the delay. SPLIT-10 says "the gap is the target's delay" and, where the source gives none, "infer it from how the
  target is made". A length picked because it is the largest the floor allows inverts that order: the floor may cap the
  gap (then the exception), it does not choose it.
* "ember2024 waits 91 days." EMBER2024's label is defined by a pull 90 days after submission; that is how its label
  is made, so its delay is 90 days by construction. SOREL's label was set once, in December 2020, by Sophos's
  unpublished rules (README FAQ); the release dates no label (claim auditor claim 25). The sibling's protocol is a
  citable analogue (SPLIT-10 allows "a sibling dataset's protocol"), but it is the only source in the record's own
  evidence table that points to 90 days. Damballa (93% detected within a month) and Zhu et al. (several-engine
  thresholds settle "much sooner" than single engines) point to about a month; the domain practitioner calls 90 days
  "conservative".
* "Labels are mature at the end: the detection profile is flat." That shows the release's final labels are not
  censored at its end (LEAK-24). It says nothing about how long a five-vendor label took to form in 2019, which is
  the delay.
* "The 30-day gain is the label-delay cost." Only if the delay is 90 days, which is the open fact. The task gamer
  names it as the deciding fact, and nobody has measured it.
* **Why this is more than text.** On 12-03/04 the cost was in front of the curator as 0.0007 ROC AUC, so the length
  of the gap seemed to change nothing. Under the declared metric 30 against 90 days moves partial AUC by 0.010-0.013,
  and no gap against 90 days by 0.016-0.033: more than the 0.008 between families. A second curator could reasonably
  take 60 days (floor kept, 62.1/70.5/78.8%) on the same evidence. My verdict stays **reopen (length)**, options 90
  (implemented) / 60 / 30, each with its measured cost; restating the cost is needed under every option.

**Not answered: `Selection Bias` (my 3).** The advocate's brief does not take up the marker question. Its point 7
cites USE-5 ("the grey zone is stated"), but USE-5 covers the fit; the marker is a separate concern flag that "stays
either way" (selection.md, "Selection bias"), and the record never asks it. The point stands as an open item: (a) add
`Selection Bias`, decided with ember2024 as a cross item (recommended); (b) no marker, with the "how the label comes
to exist" exemption written down; (c) nothing.

**Where we end**

| Item | Advocate | Critic after rebuttal |
|---|---|---|
| Terms | release checklist | same (conceded) |
| H: 90-day gap | stands, text fixes | reopen the length (90 / 60 / 30); cost restated in every case |
| 2: metric | stands, reason text | same (conceded), plus `fit_reason` sentence |
| 1: sample | stands, reason text, reopen at most | same: (a) implemented, 2/16 an option |
| `Selection Bias` | not addressed | open: (a) marker with ember2024 as a cross item |
| 3-6 | stand, text | same (conceded) |
| Text: ROC AUC effects, floor sentence, Jan-Feb 2017, `pe_metadata`, 119 files | partly conceded | all text fixes |

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

Every count claim I tested holds. The definition matches its own description on the data. Two things need attention.

1. **The metric's reason quotes the source against its own context (MET-1/MET-2, Should-level text fix; the metric choice itself is a curator weighing).** The paper ties "evaluate with confidence" at "1 in 1000 or below" to its size: "validation sizes on the order of 3 to 4 million examples are sufficient to establish a stable rank order between models as well as to assess performance at lower false positive rates". It calls EMBER's 200,000 test files too small for that region "due to variance issues" (Sec. 1). Each of our test windows has 77,057 to 99,209 files, of which 54,072 to 65,345 are benign. That is about 1/48 of the paper's test set and below the EMBER size the paper rejects. The reason text uses the quote as support and leaves out the size condition. The bootstrap figures in the record's own claims (MLP against untuned LightGBM kept in only 58% and 71% of resamples) show the noise the paper warns about.
2. **Small text inaccuracies.** They are listed below and none of them changes the task.

**Claims table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | 1,251,351 rows, prefix 0 | README, notes | parquet keys joined to meta.db | holds | 1,251,351 | - |
| 2 | Files without a vector: 335,120 of 19,724,997; 3.0% of benign, 0.4% of malicious files | notes | meta.db totals against Table 1 | holds | benign 9,762,177 → 9,470,626 (2.99%); malicious 9,962,820 → 9,919,251 (0.44%) | USE-7 |
| 3 | Table 1 counts matched exactly; the paper's text differs by 21 files | notes | Table 1 sums; paper text | holds for the totals. The per-split match needs the list of missing files, which is not local, so that part is untested | 12,699,013 + 2,495,801 + 4,195,063 = 19,389,877; the paper's text says 2,495,822 / 4,195,042 | PROV |
| 4 | Detections: benign 0 or 1, malicious 5 to 28, none with 2 to 4 | Decision 1 | `release_counts.json`, by detection count | holds | 0: 5,318,591 benign; 1: 4,443,586 benign; 5-9: 470,997 malicious; nothing at 2 to 4 | LEAK-10 |
| 5 | Prefix 0 is 48.9% malicious against 50.5% for the release; about 40k extra benign training files | notes | prefix × period × label in meta.db; share in the shipped sample | **imprecise**: the direction holds, but the two figures are meta.db counts that include files without a vector. On the shipped rows the shares are **49.46% against 51.16%**. The excess benign training files are +37,400 (meta.db) | prefix 0 has 364,443 benign training files; the other prefixes average about 327,000 | EV-8 |
| 6 | Test windows unaffected (benign ratio to the other prefixes 1.00 to 1.08) | notes | prefix 0 benign files in the test period against the other prefixes | holds | 185,643 against 180,086-184,502 | - |
| 7 | Window sizes 89,466 / 77,057 / 99,209; training sides 882,220 / 776,948 / 677,516; 103,399 rows in no split | README, splits comment | recomputed from the cutoffs | holds | exact match. No file lies exactly on a test cutoff. 2 and 5 files lie exactly on the training cutoff and are excluded (strict <), which does not matter | SPLIT-10 |
| 8 | The three windows together are the release's test set | splits comment | sample files with first sighting ≥ the release's split time | holds | 265,732 = the sum of the three windows | - |
| 9 | Malicious share of the training side 63.2% (oldest window, gap), 54.2% (no gap), 55.7% (newest window) | splits comment | recomputed | holds | 0.632 / - / 0.557 | - |
| 10 | 54 to 65 false positives bound the region at 0.1% | metric reason | benign test files / 1000 | holds | 65.3 / 54.1 / 61.5 | MET-2 |
| 11 | The paper names "1 in 1000 or below" and says its size "now allows us to evaluate with confidence" | metric reason | read the paper | **quote holds, context left out** | Sec. 1: 3 to 4 million files are needed for a stable rank order and for low false positive rates; EMBER's 200k is too small. Our windows have about 54-65k benign files each | MET-1, MET-2 |
| 12 | plot.py reads the TPR at false positive rates of 1e-5 to 1e-1 and labels curves by mean AUC | metric reason | GitHub plot.py | holds | `target_fprs = np.array([1e-5, 1e-4, 1e-3, 1e-2, 1e-1])`; the legend shows `mean_auc±std` | MET-5 |
| 13 | McClish-standardised partial ROC AUC: random 0.5, perfect 1 | metric definition | `data_foundry.metrics.score` | holds | constant prediction 0.500, random 0.4997, perfect 1.000 | MET-2 |
| 14 | 119 files LIEF could not parse: 35 benign, 84 malicious | notes | magic block = hash of "" | holds | 119 (35 / 84) | CLEAN-12 |
| 15 | `header_coff_timestamp` is 0 in 1.83% of files and after the first sighting in 2.6% | notes | recomputed | holds | 1.830% / 2.639% | CLEAN-10 |
| 16 | The five flags take only 0 and 1 | notes | unique values | holds | {0, 1} each | CLEAN-14 |
| 17 | The 33 dropped bins are 0 in every sampled file | notes | non-zero count | holds | 0 non-zero | CLEAN-5 |
| 18 | Exact copies: 155 files share 58 vectors, none with both labels; 0, 2 and 1 test files have a copy among earlier files | notes | blake2b hash of the 2,381 float32 values | holds (the window order is oldest first) | 155 / 58 / 0 with mixed labels; earlier files [0, 2, 1]; within the training side after the gap [0, 1, 1] | LEAK-19 |
| 19 | Hour and weekday alone give ROC AUC 0.61-0.63 (fit_reason) or 0.60-0.63 (notes) | fit_reason, notes | LightGBM on hour + weekday, trained on each training side, scored on its window | **partly refuted (the numbers are smaller)**: 0.626 / 0.587 / 0.565 (newest first). Partial AUC to 0.1% is 0.500-0.501. The two texts also disagree with each other | log at 90 s | EV-8 |
| 20 | Malicious share by month: 23-29% in Jan-Feb 2017, 74-93% Mar 2017-May 2018, 55% Jun-Jul 2018, 26-40% from Sep 2018 | notes | release-wide month table | mostly holds. Release-wide Jan 2017 is 30.5% (the claim may be sample-based; not rerun). Aug 2018 is 72.6% and is not mentioned. The weekly median rose from about 81k to 387k, which holds | month table in the log | - |
| 21 | Implied: the falling malicious share at the end (probe 13 flags right-censoring) is collection, not label delay | probe 13 against the notes' "anomaly" | trend of malicious detection counts, the share of malicious files with 5 to 9 detections, and the share of benign files with 1 detection, by week through the test period | **holds**: no sign of censoring. In the test weeks the malicious mean count stays 21.1-23.1 and the 5-9 share 3.2-9.3% (no trend to the end; 2018 months 2-8%). The share of benign files with 1 detection stays 0.42-0.48. The fall comes from benign volume (250-360k a week) against weekly malicious counts | test-period weekly table | LEAK-24 |
| 22 | The data run to 11 April 2019 | task_summary.row | maximum `rl_fs_t` | holds | 1554955140 = 2019-04-11 03:59 UTC. The paper says "to April 10"; the screening bullet's "10 April" follows the paper | - |
| 23 | Near copies within distance 0.5: 20.0 / 20.8 / 21.3% of test files; LightGBM scores with and without them | notes | - | **untested** (exact kNN over 2,300 dimensions × 266k test files; the split auditor's or devil's advocate's ground). Note: today's leak probe gives 1-NN agreement 0.913 overall and 0.986 for the closest tenth, against 0.931 / 0.996 quoted from the 12-01 probe. Different subsample, so not a contradiction | leak.log | LEAK-42 |
| 24 | The authors' LightGBM reproduces our vectors to 1e-16 (ROC AUC 0.982) | notes | - | untested (needs the release baseline model); the column order is otherwise backed by claims 14-17 decoding cleanly | - | - |
| 25 | 90-day gap ≈ label delay | splits comment | - | untested on data: the release dates no label (meta.db has no last-seen time, although the paper says "first/last seen times"; `pragma table_info` lists only `rl_fs_t`), so this holds as stated | meta.db columns | SPLIT-10 |
| 26 | Every feature is known at the first sighting | implied | flags, decoded headers and vector are file-derived | holds. 2.6% of compile timestamps fall after the first sighting; that is what the file states, not a leak | - | LEAK-10 |

**Refuted or untested, ranked**

1. **The metric reason leaves out the size condition of its own quote (claim 11; MET-1/MET-2).** The source says reliable low-FPR comparison needs millions of test files. Each window has about 1/48 of that, and the record's resampling shows one pair swapping in 29-42% of resamples. This does not overturn the curator's choice; it was weighed as a con. The written reason, though, reads as if the source endorses scoring at 0.1% on this size.
   - (a) Keep `max_fpr` 0.001 and rewrite the reason to name the paper's size caveat next to the quote and our 54-65 false positives per window. This is the mildest remedy and the one I recommend: it is a text-only change that makes the trade-off visible.
   - (b) Raise `max_fpr` to 0.01: 540-650 false positives per window, still the low-rate range of plot.py's reads, and less noisy. It needs a rerun of the five families to show the spread survives.
   - (c) No change: the decision already lists the con.
2. **The hour/weekday figure (claim 19).** I measure 0.565-0.626 out of time, and the fit_reason and the notes disagree with each other (0.61-0.63 against 0.60-0.63). Remedy: one figure in both places, with how it was measured (e.g. "0.57 to 0.63 out of time; partial ROC AUC 0.50"). It only makes the feed-rhythm concern smaller.
3. **The sample-share figures (claim 5).** 48.9% / 50.5% are meta.db shares that include files without a vector; the shipped rows give 49.5% / 51.2%. Remedy: say "of meta.db" or use the shipped figures.
4. **The month list (claim 20)** leaves out August 2018 (72.6%), and Jan 2017 is 30.5% release-wide. Remedy: optional wording change.
5. **Untested:** the near-copy shares and score deltas (23), the per-split Table 1 match (3) and the baseline reproduction (24).

**Not a finding**

- Probe 13 flags the newest periods (the Yes rate falls and the row count rises) and reads it as right-censoring. The weekly detection-count test (claim 21) rules out label censoring: the fall is benign volume. The notes' "anomaly: collection" reading stands.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

Verdict: **fine — ship as defined.** No column leaks and no cleaning problem. I raise two small text questions.

**Files of the release**
The S3 listing (2026-12-12) has `Terms and Conditions of Use.pdf`, `baselines/`, `binaries/`, `lightGBM-features/`,
`processed-data/meta.db`, `processed-data/ember_features/` and `processed-data/pe_metadata/data.mdb` (515 GB) with its
lock.mdb. `_load_raw` reads meta.db and ember_features. The definition gives a reason for leaving out the binaries
(malware only) and lightGBM-features (the same values). `baselines/` holds models, not data. For `pe_metadata` it says
only "Not needed", with no reason. That LMDB holds pefile dumps with the names that EMBER hashes (imports, sections).
These are more features, not more rows: they could in principle undo the hashing (CLEAN-12). See question 1.

**Column table (by group; 2,321 features + target)**
| column(s) | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| is_malicious | Sophos label, final Dec 2020 | target | No/Yes | fine | CLEAN-25 |
| first_seen | first sighting in RL telemetry, to the minute (no row has seconds ≠ 0) | yes, the prediction point itself | datetime | fine; feed rhythm disclosed (hour: 9.7% of malicious vs 4.9% of benign at 23h; 2.2% vs 3.8% at 14h) | USE-6/USE-8 |
| byte_histogram_* (256), byte_entropy_histogram_* (256) | normalised histograms of the file's bytes | yes (bytes) | numeric; every row sums to 1.0000 | fine | — |
| strings_* (104) | string statistics, printable-character shares | yes | numeric; no negatives, all finite | fine | — |
| general_size/vsize/n_* | file size, virtual size, counts | yes | numeric; size min 98, max 1.28e9 (float32-rounded, disclosed); vsize 0 = 119 unparsed files | fine | CLEAN-14 |
| general_has_debug/relocations/resources/signature/tls | yes/no flags | yes | categorical; only 0 and 1 in the data (checked) | fine | CLEAN-14 |
| header_coff_timestamp | compile time the file states | yes (stated in the bytes) | numeric; 0: 2.4% of benign, 1.3% of malicious; after first sighting 4.3% / 0.9%; after 2030 4.1% / 0.55% (hash-valued timestamps of reproducible builds); max 4294967296 = 0xFFFFFFFF rounded to float32 | fine as a number: part of it is a hash, not a date, so a datetime would be lossy | CLEAN-14, CLEAN-10 (0 kept, disclosed) |
| header_coff_machine, header_optional_subsystem, header_optional_magic | decoded from 3x10 hashed bins | yes | categorical; NA exactly for the 119 unparsed files (35 benign / 84 malicious; missing indicator AUC 0.50); merges as documented | fine | CLEAN-12 |
| header_characteristics_hash_*, header_dll_characteristics_hash_* | hashed flag names, signed | yes | numeric (signed counts; -1 is no sentinel, accepted) | fine | CLEAN-12 (no words recoverable 1:1), CLEAN-10 |
| header_optional_* (11) | versions and sizes | yes | numeric | fine (version numbers as numbers, as shipped) | CLEAN-14 |
| section_* (5 counts + 250 hashed) | sections by hashed name | yes | numeric; 33 always-0 bins dropped | fine | CLEAN-5, CLEAN-8 |
| imports_library_hash_* (256), imports_function_hash_* (1024), exports_hash_* (128) | hashed import/export names | yes | numeric | fine | — |
| datadir_*_size / _virtual_address (30) | PE data directories | yes | numeric | fine | — |
| dropped: sha256, rl_fs_t (→ first_seen), rl_ls_const_positives, 11 tags, 30 hashed header bins, 33 constant bins | — | count and tags are set after the first sighting and define the label | — | drops correct; meta.db has no other column (schema checked) | LEAK-10, CLEAN-3, CLEAN-5 |

**Checks that came back empty (results, not findings)**
1. **Disarming.** The released malware is disarmed: its machine and subsystem headers are set to 0. The features were
   computed before that. Machine "UNKNOWN / POWERPC" occurs in 11 benign files and 0 malicious ones. Subsystem
   UNKNOWN occurs in 2,227 malicious files (0.36%) and 490 benign ones (0.08%). That is a small real difference, not
   the 100% that disarmed features would show. No leak.
2. **Impossible values.** No NaN or inf. Columns outside the hashed blocks have no negative values. Both histograms sum
   to 1 in every row. The flags hold only 0 and 1.
3. **Same-minute batches of first_seen.** Among minutes with 5 or more files, 37.4% of the rows sit in minutes where
   every file has one label. With the labels shuffled within each day the share is 12.3% (≥10 files: 31.0% against
   5.3%). Files therefore arrive in label-homogeneous batches. A batch never spans the 90-day gap, so a model cannot
   carry it from training to a test window. Only the hour rhythm transfers, and the definition already discloses and
   measures it (adds ≤0.0008 ROC AUC).
4. **Recording breaks by period (role step 4).** Only the 3 decoded columns have missing values (the 119 files LIEF
   could not parse). I computed the share of nonzero values per column, per month and per label. 434 columns jump by
   ≥0.25 between two adjacent months, all inside the training history:
   - benign files, 2017-07 (330 columns): the SHA-ordered benign batch the definition already names;
   - both labels, 2017-03 (byte-entropy e15 and '\' character shares; Jan–Feb 2017 is a different mix in both classes);
   - benign files, 2018-08/09 (42 + 11 columns: relocations, TLS, security directory).
   No column starts or stops within the test period (2018-12 to 2019-04) or at a window's edge. One shift does reach
   the test windows: the share of malicious files with no imports rises from 5–6% to 12–13% from Nov 2018 on. It
   arrives with the fivefold rise in volume and lasts through all three windows. It is a change of population
   (packed or loader malware), the drift the windows are meant to test, not a change of recording.
   `splits_feature_rare_rate_shift` (621 features) has the same causes.
5. **Exact copies.** 155 files share 58 vectors, too few to matter. Already disclosed.

**Questions (minor, text only)**
1. **pe_metadata left out without a reason** (role: a left-out file needs its reason). Options:
   (a) add one sentence to `download_description`: the 515 GB LMDB holds nested pefile dumps (one dict per file, not
   one table). Its unhashed names would replace about 1,700 hashed bins with variable-length name lists, which no
   detector of the field reads as columns. **Recommended.**
   (b) leave the text as it is.
   (c) build name features from it. This is costly (515 GB), and it departs from the vector the authors and
   ember2024 use.
2. **The 119 unparsed files.** EMBER writes 0 into every header, section and import value of a file it cannot parse.
   Only the three decoded columns become NA, so the other zeros are proxy missing values (CLEAN-10). That is 119 rows
   (0.01%) and harmless to scores. Options: (a) one note line in `curation_comments` (recommended), (b) set the
   parse-dependent blocks of those rows to NA, (c) nothing.

**Ranked (principles.md)**
No Must or Should finding. Two questions about the text (above). The dtype probe answer is pending in
`column-auditor/dtypes.log`. Read it there when the job ends. I expect no change: the flags are only 0 and 1, the
counts and sizes are numbers, and the codes are decoded.

**Dtype probe (finished)**
The probe flags 1 of 2,321 columns, using no codebook: `header_optional_sizeof_code` (float32, 24,021 distinct values,
0 to 4.29e9). It is flagged only because "code" appears in its name. It is the PE optional header's SizeOfCode, the
size of the code sections in bytes, so it correctly stays a number (CLEAN-14). No other column is flagged. The dtypes
are fine.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: right, with notes.** The declared split (temporal on `first_seen`, three 30-day windows from 2019-01-12,
2019-02-11 and 2019-03-13 07:54 UTC, a 90-day gap, expanding train sides) is the leaf the tree reaches, reproduces
exactly from the data, keeps SPLIT-14's floor, meets SPLIT-15's target, and the newest period is complete. No
alternative split was fitted: nothing in the checks below made me doubt the choice.

**Tree walk (SPLIT-36)**

Collection type `Dated Event Log` (record tag): each row is one file's first sighting, dated (`rl_fs_t`).

| Question | Answer | From |
|---|---|---|
| [LOG.meets] | cases after the data: files a detector meets later | use case (paper Sec. 1, task_summary) |
| -> Order and windows step, time key: arrival date (`first_seen`) | | |
| [ORDER.order] | yes, recorded (first-seen time to the minute) | meta.db |
| [ORDER.windows] | yes: exactly three 30-day windows keep >= 50% training at a 90-day gap (table below) | measurement |
| [ORDER.small] | no: train sides of 677k-882k rows, far above the small tier | measurement |
| Leaf | **Temporal · windows on the time key [L-ORDER.windows]** | |

Matches `split_leaf = "L-ORDER.windows"` and the shipped `temporal` declaration. The release's own split (train to
2018-11-30, validation to 2019-01-12 07:54, test after; config.py) is the source's split for the same use case; the
three windows tile its test set from its own cut time (SPLIT-19), so source and leaf agree.

**The declared split, recomputed**

| Window (start) | Train rows | Train share | Train malicious | Test rows | Test malicious | Test benign |
|---|---|---|---|---|---|---|
| 2019-03-13 07:54 | 882,220 | 70.5% | 55.8% | 89,466 | 27.0% | 65,345 |
| 2019-02-11 07:54 | 776,948 | 62.1% | 59.0% | 77,057 | 29.8% | 54,072 |
| 2019-01-12 07:54 | 677,516 | 54.1% | 63.2% | 99,209 | 38.0% | 61,493 |

All numbers of the `splits_comment` and `task_summary` reproduce exactly (gap rows 279,665 / 307,880 / 308,103; 103,399
rows in no split, the `splits_rows_unused` info). Every window is above the 50% floor; every window has tens of
thousands of scored units of each class (SPLIT-14's 33). SPLIT-15's target: a 2/3 IID train side holds ~834k rows
(> 250,000), so SPLIT-33 gives 1 repeat x 3 folds = 3 splits; 3 windows reach it. The sample's test windows match the
release's class mix (malicious 27.0/29.8/38.0% sample vs 27.4/29.2/37.8% release).

**Horizon, gap and the windows' period**

* Length 30 days: assumed (monthly refit); the source names no refit cadence, only the 88-day test set. Stated as an
  assumption in the comment. Fine.
* Gap 90 days: inferred, not stated by the source (no label date in the release). The evidence cited (detection
  timing, the five-vendor threshold, EMBER2024's 90-day label pull) fits SPLIT-10's "infer it from how the target is
  made". Alternatives on the same windows:

| Gap | Train shares (newest, middle, oldest) | Windows above the floor |
|---|---|---|
| 0 | 92.9 / 86.7 / 78.8% | 3 |
| 30 | 86.7 / 78.8 / 70.5% | 3 (a 4th and 5th from 2018-12-13 / 11-13 at 62.1 / 54.1%) |
| 60 | 78.8 / 70.5 / 62.1% | 3 (a 4th from 2018-12-13 at 54.1%) |
| **90 (declared)** | 70.5 / 62.1 / 54.1% | **3** |
| 120 | 62.1 / 54.1 / 45.0% | 2 (oldest under the floor) |

  90 days is the longest gap at which three windows keep the floor; nothing in the data contradicts it.
* Label maturity at the release end: the detection-count profile of the malicious files is flat across the newest
  months (median 23-24 detections, share with <= 8 detections 3.8% in April 2019 vs 5.1% in January), so the labels
  of the newest files are as settled as the older ones (labels final December 2020, 20+ months on). No late-label
  cut at the end of the release.
* Newest period complete (LEAK-24 check): rows a day in the release, April 2019 44,100 vs March 43,337 and February
  48,493; weekly sampled rows 19-23k through the last full week (8 April). The newest window's malicious share (27.0%)
  is lower than the older windows' (29.8%, 38.0%), but the fall runs month by month since January across the whole
  release (39.6% -> 33.2% -> 29.1% -> 25.7%) with stable detection counts, so it is a trend in the feed, not a scrape
  cut dropping open outcomes. The last day (11 April, to 03:59) is partial: 8,844 release files, immaterial.
* Time column = prediction point (USE-3): `first_seen` is the first sighting in ReversingLabs' telemetry; the EMBER
  vector is computed from the file's bytes, which exist then. No input is issued ahead of the time column
  (`header_coff_timestamp` is a compile time written into the file). Pass.
* Recurring entities: no file id recurs (sha256 unique); malware families recur unlabeled. The near-copy share (a fifth
  of each window) is already measured and documented in the notes; under a temporal split for known-family variants
  this is part of the task (SPLIT-13). I did not re-measure it.

**Notes (ranked; none changes the verdict)**

1. **The windows cannot be spread over other periods without the floor exception (SPLIT-15).** With the 90-day gap,
   the earliest window start that keeps 50% training is 2018-12-29 (the sample's median first sighting is 2018-09-30);
   a fourth window walking back would train on 45.0% (from 2018-12-13), 41.6% (11-13), 38.6% (10-14). So the three
   newest windows are forced by the floor, and they all fall in one quarter (January-April 2019). The `splits_comment`
   gives the release's test set and "the fewest the protocol takes" as reasons, and a 120-day gap's 45.0%, but does not
   say that any earlier window at 90 days falls under the floor, which is the actual reason walking back from the newest
   is the only choice (SPLIT-15 asks for that reason). Options: (a) keep, add one sentence to the `splits_comment`
   ("an earlier 30-day window would train on 45.0% or less"); (b) keep as is (the target count is met, so no
   `splits_dimensions_off_protocol`); (c) curator's floor exception for one more window from 2018-12-13 (45.0%,
   103,399 test files, 40.9% malicious), which tests the December holiday period but overlaps the release's validation
   period and adds nothing seasonal a malware detector is known to need. Recommendation: (a), a text fix, inherent to
   the chosen gap.
2. **The class mix shifts strongly between train and test, partly through the gap.** Train sides are 55.8-63.2%
   malicious, test windows 27.0-38.0%: the release's volume rose fivefold from September 2018 and the new volume is
   mostly benign (monthly malicious share 74-93% from March 2017 to May 2018, 28-40% from September 2018). The gap
   removes exactly the benign-heavy autumn from the oldest window's train side (63.2% malicious vs 54.2% without the
   gap). This is a real shift of the collection that a refit detector would also face, and the declared metric
   (partial ROC AUC) does not depend on the class prior; the comment already states the 63.2% vs 54.2%. Fact for the
   notes, no remedy needed.
3. **The oldest training months look differently labelled (observation).** January-February 2017 (9,256 sampled rows,
   0.7%) have 24-30% malicious files and malicious files with a median of 8 and 13 detections (52% and 38% with <= 8),
   against 74%+ malicious and a median of 22-25 detections from March 2017 on; the benign files with one detection are
   also rarer (53% / 31% vs ~70%). It reads as a different intake in the release's first two months. Too small to move
   a score; the column or domain auditors may want it in the notes. No split change.

**What I did not do**

No model under an alternative split (no doubt about the choice); the gap's measured gain and the near-copy share are
other panelists' and earlier measurements. No feature drift by window (`dataset windows` needs the full 12 GB frame);
the candidate statistics above are on rows, shares and the target only.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Role: the ML engineer of a security vendor who owns the static (pre-execution) PE detector: scores each new Windows
executable when the telemetry first meets it, blocks above a threshold set for a false-positive budget, refits
regularly.

**Verdict**

**Fit: approximate (agree with the record).** The decision is mirrored closely (a static detector scoring a newly seen
file from its bytes, refit on newer files, judged at a low false-positive rate), but the label is a vendor consensus
with the 2-4-detection grey zone removed, so the test holds clear cases only, and the class mix follows the release's
collection (USE-5, USE-8). **Metric scores the decision: yes** (partial ROC AUC to FPR 1e-3 is what I would pick; see
below). Ship; one fact for the notes (finding 1).

**The five questions, as the actor**

1. **Inputs at the moment.** Every EMBER v2 value is computed from the file's bytes, which I hold when I first meet the
   file (USE-3, USE-6). The released binaries are "disarmed" (machine and subsystem set to 0, paper Sec. 1), but the
   features predate that: the decoded `header_coff_machine` is I386 for 1,152,663 of 1,251,351 files, so the disarming
   leaves no class mark. `first_seen` is ReversingLabs' sighting time, not mine; its hour and weekday carry their feed
   rhythm. I would have my own arrival time instead, so it is a fair input (USE-6), and on the declared metric it is
   harmless (table, rows VT/VTE vs V: -0.0055 to +0.011, within the spread between near-identical models). What I would
   always have and the table lacks: signer validity/reputation, file prevalence across my customers, the file path and
   the parent process. Those belong to other layers of a product; a static-only model is a real, separately evaluated
   component (Sophos's own baselines are exactly this), so their absence does not change the task.
2. **Target.** Malicious/benign as labelled by Sophos is what I act on (block or not). It is a proxy in two ways
   already named in `fit_reason`: the label rules are unpublished, and the 2-4-detection files (my hard cases: PUA,
   adware, fresh droppers) are absent, while adware-tagged files sit in the malicious class. I want a ranked score: I set
   the threshold myself from a false-positive budget.
3. **One row = one decision; test = what I face.** One file at first sighting is my unit. The test windows are the next
   months' new files: yes. Two departures: the malicious share in test (27-38%) is far above what an endpoint sees,
   which a ranking metric ignores; and the 90-day gap (finding 1).
4. **Would I use it?** As a benchmark of static detectors, yes: it is the closest public stand-in for my setting.
   I would distrust absolute scores (clear cases only, inflated) but trust the ranking of model families.
5. **Metric.** Partial ROC AUC up to FPR 1e-3 (McClish) scores my decision: I operate on the low-FPR end of the ROC
   curve, the paper names "1 in 1000 or below" as the region that matters, and a range of operating points is scored
   threshold-free (MET-1, MET-7, MET-8). In production I would look at 1e-4 to 1e-6 and weigh each false positive by
   the file's prevalence (a false alarm on a popular installer hits thousands of machines); neither is possible here:
   no prevalence ships, and a window of the 1/16 sample holds 54,072 to 65,345 benign files, so FPR 1e-3 rests on
   54-65 false positives and 1e-4 on 5-7. My table shows TPR at 1e-4 swinging by up to 0.07 between near-identical
   models (window 0: 0.762, 0.828, 0.851), so 1e-3 is the lowest bound this sample carries. Metric I would choose: the
   declared one. Unit (file) matches the decision.

**Findings, ranked by how much they change the task**

1. **Under the declared metric the 90-day gap costs about 0.02 partial ROC AUC, not the third-decimal effect the notes
   quote.** The splits comment measures the gap's effect on ROC AUC only ("added 0.00006 to 0.0007 ROC AUC", for 30
   days vs none). With the metric now the partial AUC to 1e-3, the same comparison at 90 days gives, for untuned
   LightGBM on 200k training files: no gap 0.952 / 0.965 / 0.966 against 0.930 / 0.944 / 0.939 with the gap (+0.022,
   +0.021, +0.027; TPR at 1e-3 +4.3, +2.8, +2.8 points), against a spread of about 0.005 between near-identical models.
   As the actor: my own retraining uses labels within days (internal analysts, sandbox, the first detections), while a
   label defined as five or more vendors versus at most one does need weeks to months to settle, and the benign side
   (at most one detection) settles last. So 90 days is defensible for this label definition (SPLIT-10, the label's
   delay), and conservative against a vendor's in-house pipeline. This is not a reason to change the gap; it is a fact
   the curator weighed without, because the gap was checked under ROC AUC.
   Options: (A) keep the 90-day gap and state its cost under the declared metric in the splits comment (recommended:
   the gap follows the label's delay, and the cost tells a reader the gap sets a large part of the task's difficulty);
   (B) shorten to 30 days, the first-detection horizon (Miller et al.: 93% of malware detected by some engine within a
   month), which the five-engine rule does not meet; (C) leave as is.
2. **Clear cases only (grey zone absent) and the class mix of the collection.** Named in `fit_reason`; scores are
   optimistic in absolute terms, the ranking of families is what the task measures. No action.
3. **Resolution at the low-FPR end.** The paper's point is that its size (3-4M validation files) makes low-FPR
   comparisons stable; the 1/16 sample with 30-day windows keeps 54-65 false positives at the bound. The README already
   reports the resampling check (order kept except one pair 0.003-0.004 apart). No action; do not lower `max_fpr`.
4. **`first_seen` as an input.** Harmless on the declared metric (finding above); keep (USE-6). No action.

What an expert would change: only finding 1's sentence. Nothing in the inputs, target or row.

**Experiment**

Raw EMBER v2 vector (2,381 values, before the
definition's decoding of 30 hashed bins and dropping of 33 constant ones), labels and `rl_fs_t` from `meta.db`,
SHA-256 prefix 0; the declared windows (30 days from 2019-03-13, 2019-02-11, 2019-01-12, 07:54 UTC); a 200k random
sample of each train side; LightGBM 500 trees, lr 0.1, 63 leaves, colsample 0.5, seed 0, one seed only.
V = vector, gap 90; VT = + hour, weekday; VTE = + hour, weekday, epoch time; V0 = vector, no gap (train up to the
window start, same size).

| window | variant | pAUC 1e-3 | ROC AUC | TPR@1e-3 | TPR@1e-4 | malicious share train |
|---|---|---|---|---|---|---|
| Mar-Apr 2019 | V | 0.9297 | 0.9970 | 0.905 | 0.762 | 0.558 |
| Mar-Apr 2019 | VT | 0.9311 | 0.9971 | 0.902 | 0.828 | 0.558 |
| Mar-Apr 2019 | VTE | 0.9403 | 0.9971 | 0.905 | 0.851 | 0.558 |
| Mar-Apr 2019 | V0 | 0.9515 | 0.9980 | 0.948 | 0.800 | 0.512 |
| Feb-Mar 2019 | V | 0.9442 | 0.9975 | 0.919 | 0.833 | 0.589 |
| Feb-Mar 2019 | VT | 0.9476 | 0.9973 | 0.926 | 0.859 | 0.589 |
| Feb-Mar 2019 | VTE | 0.9450 | 0.9973 | 0.927 | 0.794 | 0.589 |
| Feb-Mar 2019 | V0 | 0.9648 | 0.9982 | 0.947 | 0.906 | 0.528 |
| Jan-Feb 2019 | V | 0.9392 | 0.9970 | 0.924 | 0.837 | 0.632 |
| Jan-Feb 2019 | VT | 0.9337 | 0.9962 | 0.909 | 0.827 | 0.632 |
| Jan-Feb 2019 | VTE | 0.9414 | 0.9970 | 0.917 | 0.815 | 0.632 |
| Jan-Feb 2019 | V0 | 0.9664 | 0.9980 | 0.952 | 0.907 | 0.542 |

Test windows: 89,466 / 77,057 / 99,209 files (65,345 / 54,072 / 61,493 benign), as in the README.
Caveat: one seed; the V-vs-VT/VTE differences (|delta| <= 0.011) are within the model-to-model spread, the gap effect
(+0.021 to +0.027 in all three windows) is not.

**Sources**

- Harang and Rudd, SOREL-20M, arXiv 2012.07634, Sec. 1 ("evaluation of model performance at lower false positive
  rates (1 in 1000 or below)", "validation sizes on the order of 3 to 4 million examples are sufficient ... to assess
  performance at lower false positive rates", disarming of machine/subsystem flags), Sec. 5.
- github.com/sophos/SOREL-20M README and FAQ (labels from non-public internal information and static rules), as quoted
  in the definition.
- Miller et al. 2016 and the EMBER2024 90-day label pull, as cited in the splits comment (not re-read).
- Rules: USE-3, USE-5, USE-6, USE-8; MET-1, MET-7, MET-8; SPLIT-10.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Blind review: SOREL-20M malicious PE (`is_malicious`)**

**Verdict: include with changes.** The data is real, the split is honest and I found no leak. But a gradient-boosted tree reaches ROC AUC 0.997–0.998 on every test window. On AUC the task is near its ceiling, so the metric should reward calibration or the low-false-positive region. The subsampling and the drifting class balance also need to be documented.

**What the task is**

- **Rows:** Windows executable (PE) files from the Sophos/ReversingLabs SOREL-20M release.
- **Features:** the EMBER v2 static feature vector, most of it feature-hashed. It covers byte and byte-entropy histograms, string statistics, and header, section, import, export and data-directory features.
- **Target:** Sophos's malware/benign label.
- **Use:** an antivirus or endpoint-security product decides at first sight of a file, before running it, whether to block or quarantine it. That is a real and important use.
- **Split:** temporal on `first_seen`, the first time ReversingLabs telemetry saw the file. This follows the source's own split, which trains "from the beginning of collection until November 29, 2018", validates until January 12, 2019 and tests from January 12, 2019. It also matches how a deployed detector meets malware it has not seen before.

**What I checked**

I used the 200,000-row sample and LightGBM with 400 trees, run on the cluster.

**Data basics**

| Check | Result |
|---|---|
| Rows / columns | 200,000 x 2,323: 2,318 float, 3 categorical, `first_seen`, target |
| Target | Yes 98,884 / No 101,116 (49.4 % malicious) |
| `first_seen` range | 2017-01-01 to 2019-04-11, matching the paper; rows sorted by time |
| Missing values | none in numerics; 22 rows (0.01 %) are NaN in all 3 header categoricals |
| Constant columns | 0 |
| Exact duplicate feature vectors | 15 rows in 6 groups (0.0075 %), no label conflicts |
| Test rows whose exact feature vector is in train | 0.0 % in every window |
| Machine / subsystem columns | real values (I386 92 %, WINDOWS_GUI 82 %), not the zeroed values of disarmed files |
| Compile timestamp after `first_seen` | 2.6 %; these are forged or garbage stamps (max 0xFFFFFFFF), not a leak |

**Malicious share by period**

| Period | Rows in sample | Malicious share |
|---|---|---|
| 2017-01 to 2017-02 | 1,461 | 0.27 |
| 2017-03 to 2018-05 | ~52,000 | 0.75–0.94 |
| 2018-06 to 2018-07 | 26,259 | 0.41–0.52 |
| 2018-09 to 2019-04 | ~120,000 | 0.24–0.39 |

**Model results**

| Split | Train n | Test n | Malicious share train / test | ROC AUC | Accuracy |
|---|---|---|---|---|---|
| Temporal, test 70–80 % (Dec 11 2018 – Jan 16 2019) | 140k | 20k | 0.56 / 0.41 | 0.9981 | 0.985 |
| Temporal, test 80–90 % (Jan 16 – Feb 25 2019) | 160k | 20k | 0.54 / 0.35 | 0.9978 | 0.985 |
| Temporal, test 90–100 % (Feb 25 – Apr 11 2019) | 180k | 20k | 0.52 / 0.27 | 0.9974 | 0.982 |
| Random 90/10 (for comparison) | 180k | 20k | 0.50 / 0.49 | 0.9982 | 0.984 |
| Last window, trained on last 1k rows only | 1k | 20k | 0.30 / 0.27 | 0.9701 | 0.939 |
| Last window, last 10k rows | 10k | 20k | – | 0.9931 | 0.974 |
| Last window, last 50k rows | 50k | 20k | – | 0.9968 | 0.980 |

No single column is a shortcut:
- The best single feature reaches AUC 0.745 (`header_characteristics_hash_3`), followed by `general_has_relocations` at 0.731 and `header_optional_major_linker_version` at 0.721.
- The model's top features by gain are ordinary static-analysis signals: section size hash bucket 05 at about 5–6 % each, header characteristics, `section_n_read_execute` and `datadir_security_size`.

**Concerns, most serious first**

1. **ROC AUC is near its ceiling, so differences between methods will be noise.**
   - With only 140k–180k training rows the model already reaches AUC 0.997–0.998 and 98.2–98.5 % accuracy; the full 1.25M rows will push this higher.
   - The temporal split costs only about 0.001 AUC against a random split, so drift within 2017–2019 is small.
   - The source itself says "there remains significant room for improvement, particularly at the lower false positive rates."
   - *Change:* score with log loss or with the true-positive rate at a false-positive rate of 1e-3, not with ROC AUC or accuracy. Or cap the training size: the learning curve (AUC 0.970 at 1k rows, 0.993 at 10k) shows methods separate much more there.

2. **The 1.25M rows are an undocumented subsample of about 20M, and the class balance swings with time.**
   - The malicious share is 75–94 % until mid-2018, then 24–39 % from September 2018 on.
   - The source's splits show the same pattern (60 % malicious in train, 32 % in test), so the swing comes from how the data was collected, not from a change in what the label means.
   - As a result every test window has a lower base rate than its training data: 0.56 to 0.41, 0.54 to 0.35, 0.52 to 0.27. This biases log loss and accuracy.
   - Monthly row counts also jump: about 3–6k per month before 2018-06, 12–18k after, and 3.3k in 2018-08.
   - *Change:* document how the 1.25M rows were drawn (uniform, per split, deduplicated?). Consider starting training in 2018 or reweighting. At minimum, document the shift in base rate so it is not read as concept drift.

3. **The labels are proprietary.** The source says: "We use a combination of non-public, internal information as well as a number of static rules and analyses to obtain the ground truth labels." Nobody can audit label quality. Nobody can check either whether those static rules overlap with the EMBER features, which would inflate scores. Benign binaries are not distributed. *Change:* none possible; state this in the dataset description.

4. **The table is very wide and large.**
   - 2,321 features x 1.25M rows is about 11 GB as float32.
   - Most features are hash buckets with no individual meaning: 1,024 import-function hashes, 256 library hashes, 128 export hashes and the 50-bin section hashes.
   - The dataset would dominate a benchmark's compute and mostly test scalability, while the predictive differences between methods stay tiny (see concern 1).
   - *Change:* confirm the benchmark wants this size. Otherwise ship a smaller subsample (for example 100–200k rows over the same time span) that keeps the temporal structure.

5. **Minor preparation points.**
   - The three header categoricals carry merged labels such as "AMD64 / ARM64", "WINDOWS_GUI / XBOX" and "M32R / RISCV32 / THUMB". These look like reverse-mapped EMBER hash bins. They are harmless, but they suggest distinctions the data does not make.
   - 22 rows are NaN in all three header categoricals, probably files whose header did not parse. Fine to keep.
   - The compile timestamp `header_coff_timestamp` is numeric with 0 and 0xFFFFFFFF as placeholder values. That is OK for tree models.
   - `first_seen` is in the table. I assume it is only the split key. If it is used as a feature, it stands in for the base-rate swing in concern 2 and should be dropped.

**What I could not check**

- How the 1.25M rows were selected from about 20M, and whether the files the source lists as having no EMBER features were removed. My sample has no missing numerics.
- Label quality, since the labelling rules are not public.
- Results on the full 1.25M rows with the task's exact three test windows. I used percentile windows on the 200k sample, so AUC on the full data is likely higher still.
- The data's Terms of Use, a PDF linked from the GitHub page. I did not read it, so whether a benchmark may redistribute the features needs confirming.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Task gamer report: SOREL malicious PE (is_malicious, partial ROC AUC at FPR 0.001)**

**Verdict:** I could not game this task. None of the attacks I tried, using test-row statistics, arrival-time artefacts, row order or copies, gained more than the seed noise of about ±0.004 pAUC. The one gain larger than the noise came from honest data the shipped split leaves out: a 90-day gap between the end of training and each test window.

**Baselines**

LightGBM: 300 trees, learning rate 0.1, 63 leaves, subsample 0.8, colsample 0.5. Features are `features()`, which includes `first_seen` as a day number. Categoricals are passed as codes. Scores come from `score.py` on the shipped splits. Script: `work/fit.py`.

| Model | r0f0 (Mar-Apr 2019) | r1f0 (Feb-Mar 2019) | r2f0 (Jan-Feb 2019) |
|---|---|---|---|
| base, seed 0 | 0.9377 | 0.9514 | 0.9515 |
| base, seed 1 | 0.9403 | 0.9470 | 0.9526 |
| without `first_seen`, plus a random column | 0.9386 | 0.9487 | 0.9489 |

- **Noise:** two seeds differ by 0.001 to 0.004 per split. I treat ±0.004 as the noise floor. Full ROC AUC is about 0.998 everywhere.
- **Effect of `first_seen`:** it has the top gain inside training (12%), but dropping it changes nothing beyond the noise.

**Exploits, ranked by gain**

| # | Exploit | Script | Honest score (seed 0 / 1) | Exploited score | Gain per split | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Arrival density, both sides: rows in the same minute, within ±10 min, within ±60 min, and in the next 10 min, counted over all rows including later test rows | fit.py `base-dens` | .9377/.9403, .9514/.9470, .9515/.9526 | .9359, .9530, .9542 | -0.002 to +0.003 | No (uses later rows) | None needed: within noise |
| 2 | Arrival density, past only: rows earlier in the same minute, previous 10 min, previous 60 min | fit.py `base-past` | same | .9361, .9544, .9553 | -0.002 to +0.004 | Mostly yes (a vendor sees its own stream) | None needed: within noise |
| 3 | Time of day of `first_seen` (hour, minute of day) | fit.py `base-fsdetail` | same | .9390, .9538, .9541 | +0.001 to +0.003 | Yes (the clock), but it is a feed artefact | None needed: within noise |
| 4 | Score smoothing over other test rows in the same minute or ±5 min (logit + a × mean logit of neighbours, a = 0.25 / 0.5 / 1) | smooth.py | .9377, .9514, .9515 | best .9374, .9508, .9515; a = 1 drops to 0.68-0.85 | ≤ 0, up to -0.26 | No | None needed: it hurts |

There is real arrival-time structure; the model just does not need it:

- **Minute clusters:** 82% of rows share their `first_seen` minute with another row. 62% of the minutes that hold several rows contain a single class. Next-row label agreement is 0.76 within a minute against 0.50 expected.
- **Minute size:**
  - On its own, the count of rows in a minute predicts the label in the test windows (AUC 0.56 / 0.59 / 0.74).
  - Minutes with more than 50 rows are 90% malicious.
- **Hour of day:** malware arrives mostly at hours 23-01 UTC. Hour alone reaches test AUC 0.58-0.65.

The file features already rank almost perfectly at FPR 0.001, so none of this moves the metric. Smoothing over neighbours pulls up benign files that arrive inside malware bursts, and those are exactly the false positives the low-FPR region is made of. If an easier metric were used, or weaker static features, attacks 1-3 would deserve a recheck.

**Flaws that hurt an honest model**

| # | What is wrong | Honest choice | Shipped score | Honest-choice score | Gain | Fix |
|---|---|---|---|---|---|---|
| A | Each test window starts 90 days after its training rows end. In r0f0, training ends 2018-12-13 and the test starts 2019-03-13. A vendor that refits monthly would also train on those 2-3 months. | Train on all rows up to 30 days before the test window (`gap30`; not the shipped training set) | .9377/.9403, .9514/.9470, .9515/.9526 | .9507, .9603, .9645 | +0.010 to +0.013, 3 of 3 splits, about 3× the noise | Shorten the gap to the real label delay |

- **Mechanism:** the class mix and the malware itself drift month by month (shown below), so the newest training rows matter most.
- **Deciding fact:** how long SOREL labels take to settle. They come from vendor detections and internal rules, so they are known only some time after first sighting. If that delay is about 3 months, the gap is correct and this is no flaw.
- **For comparison:** the source paper's own split puts a 6-week validation window between training and test.

Another honest choice did not help. Training only on rows from June 2018 on (`recent`, `recent-nofs`) scored .9374-.9425, .9506-.9512 and .9510-.9539, all within the noise. The older training rows are about 90% malicious but do no harm.

**Facts about the kit**

- **Class mix by month:** it is not the source's mix. It drifts sharply:
  - 23-30% malicious in January-February 2017.
  - 73-93% from March 2017 to May 2018.
  - 25-40% from September 2018 to April 2019.
  - Each training set is therefore 56-63% malicious and each test window 27-38%.
  - `first_seen` alone has AUC 0.30, i.e. it predicts the label in reverse.
  - The 3-month gap keeps this from leaking: the test value of `first_seen` falls past the training range.
- **Row order:** rows are sorted by `first_seen`, so position carries no information beyond it. Within a shared minute, row rank does not predict the label: AUC 0.500 overall and 0.51-0.54 in the test windows, with no gain in the `past` model.
- **Disarming does not show:** the source set `Machine` and `Subsystem` to 0 to disarm the malware files, but `header_coff_machine` and `header_optional_subsystem` carry their real values for malicious rows (I386 and WINDOWS_GUI dominate). The features were taken before the files were disarmed.
- **Missing values and the 119 empty-header rows:** there are no missing values. The 119 rows with a missing machine, subsystem and magic are 71% malicious, which is too few to matter.

**Attacks that found nothing**

- **Exact feature copies across the split:** 155 rows in total sit in 58 duplicate groups, and no group mixes labels. Only 1, 1 and 0 test rows have an exact copy in training. Script: explore.py.
- **Row position as a feature:** it is the same as `first_seen` (Spearman 1.0, the same AUC of 0.296), and dropping `first_seen` changes nothing.
- **Order within tied minutes:** AUC 0.50 overall.
- **Formats:**
  - No column has missing values.
  - `general_size`, `general_vsize` and the hashed counts are whole numbers in both classes.
  - The share of whole numbers in `strings_char_share` differs by class (12.9% against 3.2%), but these are zero values, not a recording difference.
  - Seconds of `first_seen` are 0 in both classes, so minute resolution throughout.
- **Weekday:** label rate is 0.46-0.54 across days, so nothing there.
- **`header_coff_timestamp`:**
  - A build time later than first sighting occurs in 4.3% of benign rows and 0.8% of malicious ones.
  - It is a static header field that a deployed model reads, so it is signal, not an exploit.
- **Transductive smoothing:** attack 4 above; it makes the score worse.
- **Web search:** I found no leak or "magic feature" threads for SOREL-20M. The only critiques are general: malware and benign samples collected over different periods, and the choice of timestamp. Looking rows up by sha256 is impossible because the kit has no hash column.

**Not checked**

- **Near-duplicates and nearest-neighbour labels across the split:** a training neighbour's label would be legitimate signal anyway, because training precedes test.
- **A classifier of training rows against test rows.**
- **Single-feature lookups and shallow trees.**
- **More than two seeds.**
- **Hyperparameter tuning.**
- **Whether 90 days matches the real label delay:** this is the open fact for flaw A.
- **What the subsample changed against the full 20M set:** the monthly class mix shows it was not stratified by time.

</details>

<details><summary>Second round 2026-12-12: Precedent check</summary>

Verdict: consistent with its precedents on every decision but one. The fixed 1-in-16 sample taken before the split
departs from `cesnet_quic22_service_classification`, which the same curator moved to the whole release two days
earlier (2026-12-02). The sample has a stated reason (memory), but that reason is the one cesnet had too, and no
curator has weighed this pair.

**Register flags touching this record**

- `opposite_outcomes` USE-6 / USE-8: sorel (keep `first_seen` to the minute, 2026-12-04) and ember2024 (keep to the
  second, 2026-12-03) agree. The excludes behind the flag (meituan_food_delivery_time: recording time unverified;
  sendy_logistics: a GPS total recorded after delivery; early_stage_diabetes: no decision made) have other facts. Not a
  real pair.
- SPLIT-10 `exception_to_must` / `amendment_due`: sorel is not one of the exceptions. It has a gap, and the SPLIT-10
  Cases row (splits.md:799) records it as applied.
- SEL-3 opposite outcomes: sorel is on the applied Cases row (selection.md:482, next to ember2024); the excludes
  (eucalyptus, obesity_estimation) are about targets nobody uses. Not a real pair.
- LEAK-19 drift (Andrej, exclude to 11-06, keep from 11-11): the exact-copy keep here (155 files, 0.012%) follows the
  newer keeps (hiva_agnostic, ember2024). No drift from this record.

**Per decision**

| # | Decision | Rule(s) | Closest precedents | Result |
|---|---|---|---|---|
| 1 | Fixed sample before the split: SHA-256 prefix 0, 1,251,351 of 19,389,877 files, so it ships without `_1m` | definitions.md "Larger than the row budget"; split_protocol.md (budget after the split, train sides keep every row) | cesnet_quic22_service_classification issue 6 (Resolved 2026-12-02, Andrej: "the full release, no sample before the split; the common row budget and sampler do the rest"; AI had recommended keeping the 1-in-20 sample) | **departs, with a stated reason (memory) that the precedent did not accept; never weighed against it** (below) |
| 2 | Temporal split, 3 x 30-day windows = the release's test set, 90-day inferred gap | SPLIT-10 (Must), SPLIT-14, source task first | ember2024_malware_detection_1m (3 x 28 days, 91-day gap, 2026-12-03); SPLIT-10 Cases row for sorel; split leaf L-ORDER.windows, same as ember2024 | consistent. Where the windows differ (contiguous release test set here, spread windows there), each follows its source, as the record says |
| 3 | Metric `partial_roc_auc`, max_fpr 0.001, from context | MET-5, MET-7, MET-10, MET-11 | ember2024 (max_fpr 0.005, from the authors' `optimize_model`, 2026-12-02) | consistent: both bounds come from their own source (SOREL paper "1 in 1000 or below"), and the difference is stated in both definitions |
| 4 | `first_seen` kept as a feature (minute) | USE-6, USE-8 | ember2024 (to the second, 2026-12-03) | consistent |
| 5 | Detection count + 11 tags dropped | LEAK-10 | ember2024 (detection ratio out); the 65 LEAK-10 keeps of label-defining counts | consistent |
| 6 | Hashed blocks and histograms as plain numbers | CLEAN-26, CLEAN-24 | ember2024 (same note, same reason: binaries not released) | consistent |
| 7 | Machine/subsystem/PE type decoded to names | CLEAN-12 | ember2024 (codes as PE words) | consistent |
| 8 | Near copies across windows kept as natural | LEAK-42, SPLIT-13 | ember2024 (kept, with their share); naticusdroid (retired 2026-11-16, Lennart: families on both sides of a *random* split, SPLIT-25) | consistent: the temporal split is the fact that sets it apart from naticusdroid, and the record cites both |
| 9 | Exact vector copies kept (155 files) | LEAK-19 | hiva_agnostic, ember2024 | consistent |
| 10 | Grey zone (2-4 detections) absent, fit approximate | USE-5, SEL-3 | ember2024 (same grey-zone exclusion, approximate); SEL-3 Cases row | consistent |
| 11 | 33 all-zero hashed bins dropped | CLEAN-5 | ember2024 (CLEAN-5 judged over all the task's rows, 2026-12-02) | consistent as written. The "task's rows" here are the sample, so this depends on #1: on the whole release some of these bins may not be zero |
| 12 | `dataset_missing_value_sentinel` accepted | CLEAN-10 | ember2024 (same text, 2026-12-02) | consistent |

**Finding 1: the sample before the split, against cesnet_quic22**

Facts:
- cesnet_quic22 (same PR batch, same curator) had a fixed 1-in-20 hash sample before its windows. The AI recommended
  keeping it (A), for memory. On 2026-12-02 Andrej chose C instead: the whole release (153M flows), with the collection's
  budget and sampler. The `run_cesnet_*` jobs then ran at 600-720G on `cpuhighmem96mt`.
- Cesnet's issue 6 said under "Consistency" that "no other v0.2 definition samples before its windows". sorel did,
  then as `sorel_20m_malicious_pe_1m`. The cesnet draft cross item ("Should a temporal `_1m` version be allowed to
  sample its raw rows by a fixed, label-free hash before the split, as four definitions of this batch do?") listed
  sorel as one of four cases. Of those four, only sorel is in this worktree today, and only sorel still samples.
- The sorel issue the curator closed with `ok` on 2026-12-04 asked "Keep the sample of files whose SHA-256 begins with
  0, or switch to a prefix that matches the release?" (register, EV-1). That is a choice between prefixes, not between
  a sample and the whole release. An `ok` keeps what is implemented; it does not decide a question nobody asked.
- sorel's stated reason is memory: "A sixteenth keeps the 2,381 float32 values per file at 12 GB in memory (the whole
  release would take 185 GB)". The 77 GB LMDB is downloaded whole either way. Not measured: whether a whole-release
  build fits the 600-720G jobs that built cesnet.
- What changes with the whole release: train sides of about 10.8M to 14.1M files (x16) and test windows of about 1.2M
  to 1.6M. So the dataset becomes `sorel_malicious_pe_1m`. Each test window is capped at 500k, and a benchmark trains
  on a random 1M from the newest year before the gap (default sampler). Today it trains on all 677k-882k files from
  January 2017 on, including the 74-93%-malicious 2017-2018 months. The train mix and the age of the training data
  change, so this is not only a size question.

**Keep the 1-in-16 sample taken before the split, or ship the whole release as cesnet_quic22 does?**

**Problem:**
- `_prepare_raw_files` keeps the files whose SHA-256 begins with 0 (1,251,351 of 19,389,877) before any window is cut.
  The row-budget protocol caps the test side after the split and keeps every row on the train side.
- On 2026-12-02 the curator moved cesnet_quic22 from a fixed 1-in-20 hash sample to the whole release, against the
  AI's memory argument. sorel's 2026-12-04 `ok` closed only the question of which prefix.
- The stated reason (185 GB for the whole frame) is the same kind of reason cesnet had (a 450 GB build estimate). The
  cesnet build went ahead at 600-720G.
- With the whole release, the default sampler trains on the newest year instead of all history since 2017, and the
  33 all-zero bins (CLEAN-5) would be judged over all files.

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep the sample, recorded as an exception. Fact: a 2,381-wide float vector makes the whole frame 185 GB (cesnet: 134 columns), and the LMDB read takes 4-40 min per sample | no rebuild; all history since 2017 trains every window; one cheap container | a departure from the row-budget protocol that cesnet was not allowed; one sixteenth of the history; the prefix-0 benign excess (48.9% vs 50.5% malicious) stays |
| b | Treat sorel like cesnet: the whole release as `sorel_malicious_pe_1m`, test windows capped at 500k, the default train sampler | one protocol for the batch; every earlier file is available to a sampler; no prefix artefact | a build of a few hundred GB (not measured); every count, note and probe redone; the default sampler drops 2017 from training (the class mix changes) |
| c | Reopen cesnet to match sorel (a fixed hash sample allowed) | — | reverses a decision made two days earlier on the same facts |
| d | Amend definitions.md: a fixed, label-free hash sample before the split is allowed when the release is too large to hold, with the conditions stated (key independent of label and time, every side still checked) | settles the case for the future (the cesnet draft item counted four cases) | cesnet's choice shows the curator prefers the whole release where it can be built |

**Recommendation:** (a) if a whole-release build is out of reach on our hardware, with the width named as the
fact. Otherwise (b). A one-job memory test of the whole-release prepare would settle which, so run it before choosing.

Footnotes: definitions.md "Larger than the row budget" (knowledge-data-foundry); split_protocol.md; principles.md
"Consistent judgement" (case 2: a precedent with similar facts decided the other way) and "Exceptions and
amendments"; EV-1; CLEAN-5.

**Nothing else**

No drift on the rules this record uses (USE-6/8, LEAK-10, LEAK-19, LEAK-42, SPLIT-10, MET-11). No third exception of
the same kind arises here: sorel's gap is no SPLIT-10 exception.

</details>
