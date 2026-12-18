---
report_format: data-foundry-report-v2
unique_name: 2_month_survival_rate_prediction
container_format: 2
checksum: v2:18a194021fd95d57ced68c0645ef469e54aa7b3f926eee75ab2f726fa5993b00
build:
  uuid: 01a2727d-9491-7b80-8a5e-5db7cfd2708e
  checksum: v2:18a194021fd95d57ced68c0645ef469e54aa7b3f926eee75ab2f726fa5993b00
  built_at: '2026-12-14T02:59:24+00:00'
  path: 2_month_survival_rate_prediction/01a2727d-9491-7b80-8a5e-5db7cfd2708e
  data_foundry_version: 0.0.5
  git_sha: 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8
  libraries:
    python: 3.12.3
    pandas: 2.3.3
    numpy: 2.1.3
    pyarrow: 20.0.0
    scikit-learn: 1.7.2
    polars: 1.41.1
build_stale: false
data:
  n_rows: 8967
  n_features: 22
  dtypes:
    category: 8
    datetime64[ns]: 1
    float64: 13
    int64: 2
  n_test_dataset_rows: null
task:
  target: death_within_2_months
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: death_within_2_months
  time_on: entry_date
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 6
  time_horizon_unit: months
  time_gap: 60
  time_gap_unit: days
  reason: 'Each trains on every patient who entered

    60 days or more before the window starts: 82%, 69% and 56% of the 8,967 patients
    (Andrej, 2026-11-19,

    decision B).

    The file has no entry date. Within each of its ten blocks the rows are in entry
    order: the survivors'' entry

    dates (31 Dec 1994 minus d.time) rise with the file position, Spearman 1.000 in
    every block, and each death is

    dated between its neighbouring survivors (the two survivors either side a median
    4 days apart). The eight half-years hold 934 to 1,284

    patients each.

    Gap: the label, death within 60 days of entry, is known 60 days after entry, so
    the patients who entered in

    the 60 days before a window are in neither side of it (325 to 382 per window):
    training holds only outcomes

    known when the window starts.

    Three windows against the nine splits that 8,967 patients would get at random
    (SPLIT-33): a fourth, the first

    half of 1992, would train only on phase I (4,232 patients, 47%), below the floor
    of half the data, and the

    study enrolled no one from mid-1991 to January 1992.

    Until 2026-11-19 the split was random patients (`ForcedIIDFromTemporal`).'
  n_train:
    min: 5029
    max: 7369
  n_test:
    min: 1099
    max: 1247
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    task_label_time_gap: 'The 60-day gap is the label''s own delay: death within 60
      days of entry is known 60 days later, so each window trains only on patients
      whose outcome was known when it starts (SPLIT-10). `entry_date` is declared
      `time_of="label"` because it is our reconstruction of the entry order and no
      field of the release, so no actor holds it at the prediction point and it must
      stay out of the inputs; it dates the entry, not the moment the label became
      known, and the gap is not redundant with it (Andrej, 2026-11-19).'
    splits_dimensions_off_protocol: Three windows against the nine an IID split of
      8,967 patients would get (SPLIT-33). A fourth window, the first half of 1992,
      would train only on phase I (4,232 patients, 47%), below the floor of half the
      data, and the study enrolled no one from mid-1991 to January 1992. The splits
      comment names the target, the count reached and what stops more (SPLIT-15).
decisions:
- 'Phase II physiology restored: published in other patients'' rows'
- Where each block of the file took its physiology from
- Checks of the link to ICPSR 2957
- Outcomes, model outputs, estimates and fields recorded after day 3 are dropped
- Interview fields dropped
- Patients who died on study day 3 are dropped
- 'Target: death within 2 months'
- Three half-year windows on the rebuilt entry date, with a 60-day gap
---

# 2_month_survival_rate_prediction

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `death_within_2_months`, scored with `roc_auc` on temporal splits by `entry_date`. 8,967 rows and 22 features. Source: Other (2003).

Built as `01a2727d-9491-7b80-8a5e-5db7cfd2708e` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a seriously ill hospital patient die within two months?

**Use case.** On the third day after study entry, an objective estimate of the patient's chance of dying within two months, from the day-3 physiology, the diagnosis and the patient's background, is set beside the physician's own estimate to inform the discussion of prognosis and the goals of care, as the SUPPORT prognostic model was (Knaus et al. 1995).

**One row.** One adult patient of five US teaching hospitals (1989-1994) with one of eight serious diagnoses, such as heart failure, COPD or lung cancer, alive at the end of study day 3.

**Predicted.** Whether the patient dies within 60 days of study entry (33% do).

**Known at prediction time.** Age, sex, race, diagnosis, other illnesses, days in hospital before study entry, and the day-3 vital signs and lab values; the rebuilt entry date orders the split but is no model input.

**What the test data stands for.** Three half-year windows of study entry, from the second half of 1992 to January 1994, each trained on the patients who entered at least 60 days earlier, when their outcome was known. The file has no entry date; it is rebuilt from the file order and the survivors' follow-up.

**Our changes to the source.** In the public file the day-3 measurements of most phase II patients belong to other patients; we moved them back to their own rows with the study's archive. We drop the earlier models' scores and, since the task is the objective estimate set beside the physician's, the physicians' own estimates and the DNR orders.

> **Use case fit: direct (the rows, features and split mirror the use case).** Everything the model sees is recorded by day 3 and the outcome follows within two months, as when the model is used, and each window trains only on outcomes known when it starts. The care is that of 1989-1994, and the entry date is rebuilt, not recorded.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/2_month_survival_rate_prediction.md`](../../../../curation/records/2_month_survival_rate_prediction.md)
- The original source: <https://hbiostat.org/data/repo/supportdesc>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/2_month_survival_rate_prediction/`. To get them:

```text
Two downloads. Every value of the dataset comes from the first; the second only tells where each patient's physiology sits in it.

1. support2.csv (all 9,105 SUPPORT patients, 47 variables) from the Vanderbilt Biostatistics data repository (https://hbiostat.org/data, "SUPPORT study datasets"), which released this extract of the SUPPORT study data. The file is not versioned: ours is dated 2003-06-23 inside the zip and has SHA-256 79621945edf2a5c8dc36359684ff356d3c6025e773ba4fefac26f865f7894c78. UCI dataset 880 (SUPPORT2, https://archive.ics.uci.edu/static/public/880/data.csv) serves the same table, with the same misplaced phase II physiology (see the curation notes); it differs only in the rounding of prg6m, which we drop.
2. The full study data, ICPSR 2957 V2 (https://doi.org/10.3886/ICPSR02957.v2, Knaus and Lynn, released 2020-02-20): the public-use parts 9 ("Physiology Data, SUPPORT Phases I and II and HELP") and 10 ("Key Common Analytical Variables, SUPPORT Phases I and II and HELP"), as ASCII data with their data maps. ICPSR asks for a free login and the acceptance of its terms of use, so there is no download command: log in at https://www.icpsr.umich.edu/web/ICPSR/studies/2957, download DS9 and DS10 (each a zip with the folder ICPSR_02957) and unzip both into local-data-warehouse/2_month_survival_rate_prediction/icpsr_2957/. The study-level download gives the same parts in one zip (ICPSR_02957-V2.zip, every part under ICPSR_02957/DSxxxx), from which the two parts can be taken alone. Ours: 02957-0009-Data.txt SHA-256 96859cd2860862d670379def714badcd314c90ea3445c6f6da38d1c32ad56b7d, 02957-0010-Data.txt SHA-256 1a9a41ba78ba13db60d9e4ce9347922f5f2fad77f386ef02ac802d9a7bb4fd86. ICPSR's terms forbid passing these files on.

mkdir -p local-data-warehouse/2_month_survival_rate_prediction && cd local-data-warehouse/2_month_survival_rate_prediction && wget https://hbiostat.org/data/repo/support2csv.zip && unzip support2csv.zip && rm support2csv.zip
# after downloading from ICPSR (login), in the same folder, either the two parts:
unzip -o <DS9 zip> -d icpsr_2957 && unzip -o <DS10 zip> -d icpsr_2957
# or the two parts out of the whole-study zip:
unzip -o <study zip> "ICPSR_02957/DS0009/*" "ICPSR_02957/DS0010/*" -d icpsr_2957
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/2_month_survival_rate_prediction   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/2_month_survival_rate_prediction   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://hbiostat.org/data/repo/supportdesc |
| year | 2003 |
| domain | medical & healthcare |
| license | Free use with attribution: hbiostat.org/data states "Permission is granted to anyone wishing to use the data sets provided here" and asks to cite the original paper and Vanderbilt Biostatistics. Every value of the dataset comes from that file. The ICPSR 2957 public-use files, read only to find the rows of the phase II physiology, are under ICPSR's terms of use (no redistribution without ICPSR's written agreement; cite the study) and are not part of the dataset |
| data_tags | Non-IID, Temporal |
| reference | knaus1995support,knaus2020supporticpsr |
| rows x columns | 8,967 x 24 |
| task.target | death_within_2_months |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | death_within_2_months |
| task.time_on | entry_date |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | ROC area (C index) of the SUPPORT prognostic model for 2- and 6-month survival |
| reference | Knaus et al. 1995, Ann Intern Med 122(3):191-203, The SUPPORT prognostic model |
| definition | Area under the ROC curve of the predicted probability of death within 2 months |

<details>
<summary>Feature types: 7 categorical, 1 ordinal, 0 string, 0 datetime</summary>

- categorical (7): `sex`, `dzgroup`, `dzclass`, `race`, `diabetes`, `dementia`, `death_within_2_months`
- ordinal (1): `ca (no < yes < metastatic)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{knaus1995support,
  title={The {SUPPORT} prognostic model: Objective estimates of survival for seriously ill hospitalized adults},
  author={Knaus, William A and Harrell, Frank E and Lynn, Joanne and Goldman, Lee and Phillips, Russell S and Connors, Alfred F and Dawson, Neal V and Fulkerson, William J and Califf, Robert M and Desbiens, Norman and others},
  journal={Annals of Internal Medicine},
  volume={122},
  number={3},
  pages={191--203},
  year={1995},
  doi={10.7326/0003-4819-122-3-199502010-00007},
  note={Data obtained from https://hbiostat.org/data courtesy of the Vanderbilt University Department of Biostatistics}
}
@misc{knaus2020supporticpsr,
  title={Study to Understand Prognoses and Preferences for Outcomes and Risks of Treatment ({SUPPORT}) and Hospitalized Elderly Longitudinal Project ({HELP}), 1989-1997},
  author={Knaus, William and Lynn, Joanne},
  publisher={Inter-university Consortium for Political and Social Research [distributor]},
  year={2020},
  note={ICPSR 2957, version V2, 2020-02-20; used to restore the row order of the phase II physiology},
  doi={10.3886/ICPSR02957.v2}
}
```

</details>

## Sample rows

The first 5 of 8,967 rows of the final frame (the oldest rows: the frame is sorted by `entry_date`); 12 of 24 columns, the target first. Cells are cut at 40 characters.

| death_within_2_months | age | sex | dzgroup | dzclass | num_co | scoma | race | hday | diabetes | dementia | ca |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 62.85 | male | Lung Cancer | Cancer | 0 | 0 | other | 1 | 0 | 0 | metastatic |
| No | 65.81 | male | CHF | COPD/CHF/Cirrhosis | 1 | 0 | black | 1 | 0 | 0 | no |
| No | 42.385 | female | Lung Cancer | Cancer | 2 | 0 | white | 1 | 0 | 0 | metastatic |
| Yes | 59.598 | male | Lung Cancer | Cancer | 2 | 0 | white | 1 | 0 | 0 | metastatic |
| No | 79.885 | female | ARF/MOSF w/Sepsis | ARF/MOSF | 1 | 26 | white | 3 | 0 | 0 | no |

## Curation notes

We start with support2.csv from the Vanderbilt Biostatistics data repository (hbiostat.org/data): the 9,105 patients of SUPPORT phases I (1989-1991) and II (1992-1994), seriously ill adults at five US teaching hospitals. We keep the 8,967 patients alive after study day 3.

- Prediction point: the end of study day 3, as in the SUPPORT model ("11 physiologic measures recorded on day 3 after study entry", Knaus et al. 1995, abstract).
- Physiology restored. In most phase II rows the day-3 physiology block (meanbp to urine, 14 columns) belongs to another patient: crea against aps, the APACHE III score of the same values, has Spearman 0.52 in phase I and 0.05 in phase II. The study data, ICPSR 2957 V2 parts 9 and 10, show where each block is. `_link` matches each row to its ICPSR patient on ten columns both files hold on the patient's row (all 9,105 match once, and the 6,201 deaths agree to the day). `_source_rows` finds the block that holds the patient's ICPSR day-3 values, with ICPSR's normal-value fills set missing as in support2: phase I rows hold their own and 431 of the 4,804 phase II rows do; for 4,102 others the block sits 1 to 90 rows further down, for 181 further still (up to 1,094 rows) and for 90 above. `_restored` moves each block back. Every value comes from support2.csv; ICPSR only decides the row and is not shipped. Restored, phase II matches phase I (crea against aps 0.49).
- Both phases, split by the rebuilt entry date (Andrej, 2026-11-19, decision B; it replaces the IID split over
  patients and its `ForcedIIDFromTemporal` tag). The use case is new patients after those the model learned
  from; the phase II intervention "failed to improve care or patient outcomes" (SUPPORT Principal
  Investigators 1995, JAMA, abstract), so both phases are one population. The ten blocks of the file form five
  phase I / phase II pairs, probably the hospitals (the public ICPSR file blanks the site); leaving one pair
  out scored ROC AUC 0.815 (0.793-0.831) against 0.818 for random patients (LightGBM, review panel
  2026-10-20), so we do not group by them.
- `entry_date`, the study-entry date rebuilt by `_entry_dates` (exact for survivors, end of follow-up minus days followed; deaths placed between them; the file holds no date).
  Rebuilt order: file position within each of the ten blocks, Spearman 1.000 with the survivors' entry dates
  (31 Dec 1994 minus d.time: support2 follows every patient to the end of 1994); deaths placed between
  neighbouring survivors (the two survivors either side a median 4 days apart). Eight half-years, 934 to 1,284 patients each (the first holds
  June 1989, the last January 1994), from 1989-06-11 to 1994-01-21; patients entering in the 60 days before a
  test period are left out of its training. It orders and splits the rows and is no model input
  (`Temporal(..., time_of="label")`): the date is our reconstruction, not a field of the release.
- What the windows cost, measured (stationary-relation test, 2026-11-19): Kumo-Tabular is flat on every
  half-year; pooled over the newest three, forward training scores +0.0002 ± 0.0011 ROC AUC against training
  on contemporaneous patients (two SD 0.87 of the noise floor), LightGBM +0.0024 ± 0.0030. The test ran on
  the shipped features without the 11 physiology columns (the ICPSR files that restore phase II were not at
  hand); on phase I's three half-years with physiology it is flat as well. The relation does not drift, so
  the windows cost little against random patients while testing the use case's order.
- Target `death_within_2_months`: `death` = 1 and `d.time` < 60, the cut-off of the source's sfdm2 level 5. Survivors were followed at least 344 days, so no label is censored. 2,993 of 8,967 (33.4%).
- We drop the 138 patients who died on day 3: they are dead at the prediction point, and their values include values at death (heart rate 0 in 38% of them).
- Dropped: the outputs of earlier models, sps, surv2m, surv6m and aps (supportdesc also advises against them).
- Dropped by the use case: the physicians' day-3 estimates prg2m and prg6m and the DNR fields dnr and dnrday. SUPPORT built "objective estimates of survival" and interviewed the physicians on day 3 for their own estimates as its comparator (Knaus et al. 1995, title and abstract), so the task is the estimate set beside the physician's, and the physician's estimate is not an input (CC 2026-10-26). This differs from breast_cancer_prediction, which keeps the radiologist's BI-RADS reading: there the actor's own reading is the input of the task. On our cohort prg2m alone scores ROC AUC 0.801. dnrday also equals slos for every patient without an order, and 1,659 of the 2,956 orders written after study entry are dated after day 3.
- Dropped as outcomes or fields recorded after day 3: death, d.time, sfdm2, hospdead, slos, charges, totcst, totmcst and avtisst.
- Dropped: bun, glucose and urine, which phase I did not measure.
- Dropped: the interview fields adls, adlsc, adlp, edu and income. The interviews took place on study days 2-7 (median day 4), after the prediction point for many patients, and their gaps record what happened by then. adls is missing for 46% of the patients whose stay ended by day 7 against 24% of longer stays; adlsc is adls, or calibrated adlp, or an imputation that used the interview status ("Pt Death", "Pt Discharged"; codebook Appendix A). adlp is missing mostly when the patient cannot answer (coma, intubation), but its gaps also hold the 475 patients whose interview status in ICPSR part 10 is "Pt Death", all of whom die within 2 months: 95.4% of the 767 deaths on days 4-7 lack adlp against 58.2% of the other patients, worth 0.0035 ROC AUC (CC 2026-10-26, which replaces CC 2026-10-12 for adlp). edu and income are missing more often among the deaths on days 4-7 (edu 31.4% against 16.3%, income 43.0% against 31.5%), with no measurable effect (dropping both changes ROC AUC by 0.0001); dropping them keeps the fit direct (CC 2026-10-26). Decision table.
- pafi, the day-3 ratio of arterial oxygen to inspired oxygen fraction, above 713 is set missing (9 patients, 714 to 890): by the alveolar gas equation at sea level PaO2 stays below FiO2 x 713 minus PaCO2/0.8, so such ratios cannot occur and likely hold a mis-recorded FiO2. The 5 values from 650 to 713 are unusual but possible and stay.
- Year 2003: the rows we ship are Vanderbilt's support2 extract (follow-up cut at the end of 1994, its own derived columns), dated 2003-06-23 inside hbiostat's zip. ICPSR 2957 V1 (January 2001) holds the study data in another form (follow-up to 1997) and serves here only to place rows.
- We rename num.co to num_co.
- Anomaly: heart rate 0 (30 patients), mean blood pressure 0 (16) and respiration rate 0 (30) remain among the patients alive after day 3. Most of them die within 2 months, so these look like arrests on day 3; we keep them. wblc 0 (9 patients, 8 with MOSF w/Malig) stays too: the smallest non-zero values are 0.05, 0.07 and 0.08, so 0 reads as a count below the lab's resolution in profound neutropenia.
- alb above 6 g/dL (4 patients: 6.3, 8.6, 10.9 and 29.0) is set missing: serum albumin does not reach such values (29.0 reads as g/L).
- Note: dzclass groups the eight dzgroup values into four classes; both are kept as in the source. No duplicate rows.
- Ordinal scales (2026-10-30, the curator's marks of 2026-10-31 and 2026-11-01, CLEAN-14): 1 column is ordered
  categories in the order of the source's codebook (`ORDINAL_LEVELS`).

## Splits

Expanding-window temporal splits: 3 test window(s), each from its start to the next start, the newest to the end of the data (starts: 1993-07-01, 1993-01-01, 1992-07-01), newest first; train is all earlier data up to a gap of 60 days. The test windows by `entry_date`, as listed: 1993-07-01 to 1994-01-21 (1,216 test, 7,369 train rows); 1993-01-01 to 1993-06-30 (1,247 test, 6,179 train rows); 1992-07-01 to 1992-12-30 (1,099 test, 5,029 train rows).

Each trains on every patient who entered
60 days or more before the window starts: 82%, 69% and 56% of the 8,967 patients (Andrej, 2026-11-19,
decision B).
The file has no entry date. Within each of its ten blocks the rows are in entry order: the survivors' entry
dates (31 Dec 1994 minus d.time) rise with the file position, Spearman 1.000 in every block, and each death is
dated between its neighbouring survivors (the two survivors either side a median 4 days apart). The eight half-years hold 934 to 1,284
patients each.
Gap: the label, death within 60 days of entry, is known 60 days after entry, so the patients who entered in
the 60 days before a window are in neither side of it (325 to 382 per window): training holds only outcomes
known when the window starts.
Three windows against the nine splits that 8,967 patients would get at random (SPLIT-33): a fourth, the first
half of 1992, would train only on phase I (4,232 patients, 47%), below the floor of half the data, and the
study enrolled no one from mid-1991 to January 1992.
Until 2026-11-19 the split was random patients (`ForcedIIDFromTemporal`).

3 repeat(s) x 1 fold(s) with seed 4267; train 5,029 to 7,369 rows, test 1,099 to 1,247 rows. Prediction horizon: 6 months. Gap between train and test: 60 days. The time column `entry_date` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 7369 | 1216 | 1989-06-11 00:00:00 | 1993-05-01 00:00:00 | 1993-07-01 00:00:00 | 1994-01-21 00:00:00 |
| 1 | 0 | 6179 | 1247 | 1989-06-11 00:00:00 | 1992-11-01 00:00:00 | 1993-01-01 00:00:00 | 1993-06-30 00:00:00 |
| 2 | 0 | 5029 | 1099 | 1989-06-11 00:00:00 | 1992-05-01 00:00:00 | 1992-07-01 00:00:00 | 1992-12-30 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows 2_month_survival_rate_prediction`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | Jul 1993 - Jan 1994 | 1216 | 0.822 | Yes 33.1% (about 402) | Yes 33.5% (about 2,469) | 0.05 | hrt (0.05), bili (0.05), meanbp (0.03) | 0 |
| 1 | Jan 1993 - Jun 1993 | 1247 | 0.689 | Yes 31.4% (about 392) | Yes 34.0% (about 2,101) | 0.045 | temp (0.04), meanbp (0.03), scoma (0.03) | 0 |
| 2 | Jul 1992 - Dec 1992 | 1099 | 0.561 | Yes 31.7% (about 348) | Yes 34.5% (about 1,734) | 0.073 | hrt (0.07), temp (0.04), bili (0.04) | 0 |

## Decisions

### 1. Phase II physiology restored: published in other patients' rows

In most phase II rows of support2.csv the day-3 physiology block (meanbp to urine) holds another patient's values. Each row now takes its block from the row that holds it, found with the public ICPSR 2957 files; the values are those of support2.csv. As published, the phase II columns do not correlate with aps, the APACHE III score of the same day-3 values, and carry no signal for the target; restored, they behave as in phase I. Spearman correlations on all rows of each phase; ROC AUC alone for the target on the patients alive after day 3. bun, glucose and urine were not measured in phase I and are dropped.

| column | phase I: rho with aps | phase II as published: rho with aps | phase II restored: rho with aps | phase I: ROC AUC alone | phase II as published: ROC AUC alone | phase II restored: ROC AUC alone |
|---|---|---|---|---|---|---|
| meanbp | -0.334 | -0.03 | -0.297 | 0.589 | 0.502 | 0.585 |
| wblc | 0.199 | 0.008 | 0.249 | 0.583 | 0.507 | 0.583 |
| hrt | 0.354 | 0.025 | 0.372 | 0.611 | 0.501 | 0.592 |
| resp | 0.3 | 0.001 | 0.204 | 0.546 | 0.5 | 0.544 |
| temp | 0.128 | 0.032 | 0.124 | 0.534 | 0.504 | 0.52 |
| pafi | -0.378 | 0.007 | -0.33 | 0.604 | 0.515 | 0.56 |
| alb | -0.43 | -0.053 | -0.499 | 0.636 | 0.512 | 0.637 |
| bili | 0.4 | 0.092 | 0.387 | 0.595 | 0.528 | 0.606 |
| crea | 0.522 | 0.053 | 0.489 | 0.583 | 0.503 | 0.596 |
| sod | -0.014 | 0.022 | 0.03 | 0.514 | 0.5 | 0.511 |
| ph | -0.139 | 0.027 | -0.118 | 0.514 | 0.52 | 0.503 |
| glucose | not measured | 0.017 | 0.233 | not measured | 0.502 | 0.558 |
| bun | not measured | 0.07 | 0.617 | not measured | 0.507 | 0.644 |
| urine | not measured | -0.035 | -0.341 | not measured | 0.504 | 0.622 |

### 2. Where each block of the file took its physiology from

The file's ten blocks of rows alternate between phase I and phase II. Phase I rows hold their own physiology; in phase II the source row lies 0 to about 90 rows further down, and the last rows of a block take the block of a later one. Offset: the source row minus the row.

| block | rows | phase | patients | own_physiology | offset_min | offset_median | offset_max |
|---|---|---|---|---|---|---|---|
| 0 | 1-832 | I | 832 | 832 | 0 | 0 | 0 |
| 1 | 833-1,589 | II | 757 | 431 | 0 | 0 | 838 |
| 2 | 1,590-2,413 | I | 824 | 824 | 0 | 0 | 0 |
| 3 | 2,414-3,232 | II | 819 | 0 | 14 | 14 | 1094 |
| 4 | 3,233-4,279 | I | 1047 | 1047 | 0 | 0 | 0 |
| 5 | 4,280-5,815 | II | 1536 | 0 | 47 | 47 | 963 |
| 6 | 5,816-6,731 | I | 916 | 916 | 0 | 0 | 0 |
| 7 | 6,732-7,746 | II | 1015 | 0 | 47 | 52 | 755 |
| 8 | 7,747-8,428 | I | 682 | 682 | 0 | 0 | 0 |
| 9 | 8,429-9,105 | II | 677 | 0 | -7752 | 73 | 90 |

### 3. Checks of the link to ICPSR 2957

The ten link columns are the same in both files on the patient's own row; the outcomes, which the link does not use, agree too.

| check | result |
|---|---|
| support2 rows linked to one ICPSR patient | 9,105 of 9,105 |
| support2 deaths with the same day of death in ICPSR | 6,201 of 6,201 |
| support2 survivors who died after 1994 (ICPSR follows to 1997) | 878, the earliest on day 361 |
| phase I rows holding their own physiology | 4,301 of 4,301 |
| phase II rows holding their own physiology | 431 of 4,804 |

### 4. Outcomes, model outputs, estimates and fields recorded after day 3 are dropped

The prediction point is the end of study day 3. Outcomes, costs and scores of the whole stay come later; sps, surv2m, surv6m and aps are outputs of earlier models (the SUPPORT model fit on phase I survival, APACHE III), and the physicians' estimates and DNR orders are the comparator of the objective estimate the task makes (Knaus et al. 1995).

| column | why |
|---|---|
| death | outcome: death by 31 Dec 1994 (builds the target) |
| d.time | outcome: days of follow-up, ends at death or censoring (builds the target) |
| hospdead | outcome: death in hospital |
| slos | outcome: days from study entry to discharge |
| sfdm2 | outcome: functional disability at 2 months; level 5 is death before 2 months |
| charges | recorded at discharge: hospital charges of the whole stay |
| totcst | recorded at discharge: total ratio-of-costs-to-charges cost |
| totmcst | recorded at discharge: total micro-cost |
| avtisst | recorded after day 3: average TISS score over days 3-25 |
| dnr | DNR order; 1,659 of the 2,956 orders written after study entry are dated after … |
| dnrday | day of the DNR order; equals slos for every patient without one |
| sps | SUPPORT physiology score: SUPPORT model output, fit on phase I survival |
| surv2m | SUPPORT model 2-month survival estimate (fit on phase I survival) |
| surv6m | SUPPORT model 6-month survival estimate (fit on phase I survival) |
| aps | APACHE III physiology score (phase I with imputed BUN and urine output) |
| prg2m | physician's 2-month survival estimate: the comparator of the objective estimate… |
| prg6m | physician's 6-month survival estimate: the comparator of the objective estimate… |
| adls | surrogate ADL interview (days 2-7): missing when the stay ended before the inte… |
| adlsc | adls, else calibrated adlp, else imputed with the interview status (which recor… |
| adlp | patient ADL interview (days 2-7): its gaps hold the 475 patients with interview… |
| edu | demographic interview (days 2-7): missing more often among the deaths on days 4… |
| income | demographic interview (days 2-7): missing more often among the deaths on days 4… |

### 5. Interview fields dropped

The ADL answers describe function two weeks before admission, but the interviews took place on study days 2-7 (median day 4). A surrogate answer is missing far more often when the stay ended by day 7, so its gaps record events after the prediction point. The patient's answer is missing mostly when the patient cannot answer, but also for nearly every patient who died on days 4-7; edu and income are missing about as often for short as for long stays and more often among the deaths on days 4-7. Patients alive after day 3.

| missing share | longer stay | stay ended by day 7 | all other patients | died on days 4-7 | kept |
|---|---|---|---|---|---|
| adlp | 0.651 | 0.534 | 0.582 | 0.954 | no |
| adls | 0.238 | 0.462 | 0.294 | 0.462 | no |
| adlsc | 0 | 0 | 0 | 0 | no |
| edu | 0.171 | 0.186 | 0.163 | 0.314 | no |
| income | 0.326 | 0.323 | 0.315 | 0.43 | no |

### 6. Patients who died on study day 3 are dropped

They are dead at the prediction point, and their day-3 values include values at death: heart rate 0 in 38% and mean blood pressure 0 in 25% of them, against at most 7.1% and 3.4% on any later day. All patients by day of death, with the restored physiology.

| day of death | patients | heart rate 0 | mean BP 0 | adls missing | adlp missing | prg2m missing |
|---|---|---|---|---|---|---|
| 3 | 138 | 0.384 | 0.254 | 0.717 | 0.986 | 0.529 |
| 4 | 238 | 0.071 | 0.034 | 0.647 | 0.971 | 0.357 |
| 5 | 194 | 0 | 0 | 0.474 | 0.959 | 0.273 |
| 6-7 | 335 | 0.006 | 0.003 | 0.322 | 0.94 | 0.206 |
| 8-59 | 2226 | 0.003 | 0.002 | 0.268 | 0.772 | 0.151 |
| 60+ | 3070 | 0.001 | 0 | 0.331 | 0.492 | 0.17 |
| alive | 2904 | 0.001 | 0.001 | 0.276 | 0.532 | 0.176 |

### 7. Target: death within 2 months

The source names 2- and 6-month survival; the record is named after the 2-month one, which is also the cut-off of the source's own outcome sfdm2. Every survivor was followed for more than 6 months, so both are known for every patient. Counts on the cohort of 8,967 patients.

| index | definition | positives | share |
|---|---|---|---|
| death within 2 months (shipped) | death = 1 and d.time < 60 | 2993 | 0.334 |
| death within 6 months | death = 1 and d.time < 180 | 4119 | 0.459 |
| death in hospital | hospdead = 1 | 2222 | 0.248 |
| death by 31 Dec 1994 | death = 1 (follow-up 344-2029 days) | 6063 | 0.676 |

### 8. Three half-year windows on the rebuilt entry date, with a 60-day gap

The file has no entry date. Within each of its ten blocks the rows are in entry order, so a survivor's entry date (31 Dec 1994 minus d.time) dates its neighbours: a patient who died is placed between the neighbouring survivors of the block. The windows test the second half of 1992, the first half of 1993 and the second half of 1993 with January 1994; each trains on the patients who entered 60 days or more before it starts, whose 2-month outcome is known by then. Newest window first.

| test window | test patients | train patients | train share | left out by the gap |
|---|---|---|---|---|
| 1993-07-01 to 1994-01-21 | 1216 | 7369 | 82.2% | 382 |
| 1993-01-01 to 1993-06-30 | 1247 | 6179 | 68.9% | 325 |
| 1992-07-01 to 1992-12-30 | 1099 | 5029 | 56.1% | 376 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `task_label_time_gap`: The 60-day gap is the label's own delay: death within 60 days of entry is known 60 days later, so each window trains only on patients whose outcome was known when it starts (SPLIT-10). `entry_date` is declared `time_of="label"` because it is our reconstruction of the entry order and no field of the release, so no actor holds it at the prediction point and it must stay out of the inputs; it dates the entry, not the moment the label became known, and the gap is not redundant with it (Andrej, 2026-11-19).
- `splits_dimensions_off_protocol`: Three windows against the nine an IID split of 8,967 patients would get (SPLIT-33). A fourth window, the first half of 1992, would train only on phase I (4,232 patients, 47%), below the floor of half the data, and the study enrolled no one from mid-1991 to January 1992. The splits comment names the target, the count reached and what stops more (SPLIT-15).

## Data checks

### Feature summary

<details>
<summary>Show the table (24 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| race | category | 39 | 0.43 | 5 | white, black, hispanic, other, asian |
| sex | category | 0 | 0 | 2 | male, female |
| dzgroup | category | 0 | 0 | 8 | ARF/MOSF w/Sepsis, CHF, COPD, Lung Cancer, MOSF w/Malig, Coma, Colon Cancer, Ci… |
| dzclass | category | 0 | 0 | 4 | ARF/MOSF, COPD/CHF/Cirrhosis, Cancer, Coma |
| diabetes | category | 0 | 0 | 2 | 0, 1 |
| dementia | category | 0 | 0 | 2 | 0, 1 |
| ca | category | 0 | 0 | 3 | no, metastatic, yes |
| death_within_2_months | category | 0 | 0 | 2 | No, Yes |
| entry_date | datetime64\[ns\] | 0 | 0 | 1463 | 1989-06-11 00:00:00, 1989-06-14 00:00:00, 1992-02-09 00:00:00, 1991-03-10 00:00… |
| alb | float64 | 3322 | 37.05 | 55 | 2.5, 2.5996, 2.7998, 2.3999, 2.8999, 2.6997, 3.2998, 3.0996, 3.0, 2.2998 |
| bili | float64 | 2552 | 28.46 | 291 | 0.4, 0.5, 0.6, 0.7, 0.3, 0.7999, 0.8999, 1.0, 1.0999, 0.2 |
| pafi | float64 | 2329 | 25.97 | 1426 | 200.0, 240.0, 266.625, 300.0, 220.0, 260.0, 140.0, 190.0, 233.3125, 150.0 |
| ph | float64 | 2279 | 25.42 | 73 | 7.4492, 7.4297, 7.4092, 7.4395, 7.4199, 7.46, 7.3994, 7.4697, 7.3896, 7.4795 |
| wblc | float64 | 208 | 2.32 | 488 | 6.7998, 6.5, 6.0996, 9.5, 10.0, 10.3984, 11.0996, 6.8994, 7.0996, 8.6992 |
| crea | float64 | 66 | 0.74 | 130 | 0.8999, 0.7999, 0.7, 1.0, 1.0999, 1.2, 1.2998, 0.6, 1.3999, 1.5 |
| age | float64 | 0 | 0 | 7223 | 71.9969, 52.386, 68.641, 54.853, 85.0649, 66.146, 75.923, 66.056, 71.461, 71.15… |
| scoma | float64 | 0 | 0 | 11 | 0.0, 9.0, 26.0, 44.0, 100.0, 37.0, 41.0, 61.0, 55.0, 94.0 |
| meanbp | float64 | 0 | 0 | 155 | 63.0, 73.0, 67.0, 77.0, 65.0, 107.0, 70.0, 103.0, 68.0, 60.0 |
| hrt | float64 | 0 | 0 | 180 | 80.0, 70.0, 110.0, 120.0, 100.0, 60.0, 115.0, 125.0, 72.0, 105.0 |
| resp | float64 | 0 | 0 | 66 | 20.0, 24.0, 28.0, 22.0, 10.0, 16.0, 32.0, 26.0, 12.0, 30.0 |
| temp | float64 | 0 | 0 | 95 | 36.0938, 36.1953, 36.3984, 36.0, 36.2969, 36.5938, 36.5, 36.6953, 36.7969, 38.0 |
| sod | float64 | 0 | 0 | 59 | 136.0, 137.0, 138.0, 135.0, 139.0, 134.0, 140.0, 141.0, 142.0, 133.0 |
| num_co | int64 | 0 | 0 | 10 | 1, 2, 3, 0, 4, 5, 6, 7, 8, 9 |
| hday | int64 | 0 | 0 | 85 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |

</details>

### Target distribution

| death_within_2_months | count | pct |
|---|---|---|
| No | 5974 | 66.62 |
| Yes | 2993 | 33.38 |

### Numeric features

<details>
<summary>Show the table (15 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| age | 8967 | 62.6356 | 15.5796 | 18.042 | 101.848 |
| num_co | 8967 | 1.8732 | 1.34496 | 0 | 9 |
| scoma | 8967 | 11.2428 | 23.327 | 0 | 100 |
| hday | 8967 | 4.35675 | 9.10291 | 1 | 148 |
| meanbp | 8967 | 85.2486 | 26.9455 | 0 | 195 |
| wblc | 8759 | 12.2642 | 9.15348 | 0 | 200 |
| hrt | 8967 | 97.7078 | 30.6287 | 0 | 300 |
| resp | 8967 | 23.4291 | 9.44628 | 0 | 90 |
| temp | 8967 | 37.1012 | 1.24556 | 31.6992 | 41.2969 |
| pafi | 6638 | 239.55 | 107.415 | 12 | 695.625 |
| alb | 5645 | 2.94626 | 0.79283 | 0.399963 | 6 |
| bili | 6415 | 2.5264 | 5.2861 | 0.0999908 | 63 |
| crea | 8901 | 1.75442 | 1.67327 | 0.0999908 | 21.5 |
| sod | 8967 | 137.551 | 5.96221 | 110 | 175 |
| ph | 6688 | 7.41705 | 0.0781317 | 6.8291 | 7.76953 |

</details>

### Categorical features

<details>
<summary>Show the table (30 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| ca | 1 | no | 5901 | 65.81 |
| ca | 2 | metastatic | 1837 | 20.49 |
| ca | 3 | yes | 1229 | 13.71 |
| death_within_2_months | 1 | No | 5974 | 66.62 |
| death_within_2_months | 2 | Yes | 2993 | 33.38 |
| dementia | 1 | 0 | 8679 | 96.79 |
| dementia | 2 | 1 | 288 | 3.21 |
| diabetes | 1 | 0 | 7222 | 80.54 |
| diabetes | 2 | 1 | 1745 | 19.46 |
| dzclass | 1 | ARF/MOSF | 4139 | 46.16 |
| dzclass | 2 | COPD/CHF/Cirrhosis | 2853 | 31.82 |
| dzclass | 3 | Cancer | 1415 | 15.78 |
| dzclass | 4 | Coma | 560 | 6.25 |
| dzgroup | 1 | ARF/MOSF w/Sepsis | 3455 | 38.53 |
| dzgroup | 2 | CHF | 1383 | 15.42 |
| dzgroup | 3 | COPD | 966 | 10.77 |
| dzgroup | 4 | Lung Cancer | 904 | 10.08 |
| dzgroup | 5 | MOSF w/Malig | 684 | 7.63 |
| entry_date | 1 | 1989-06-11 00:00:00 | 15 | 0.17 |
| entry_date | 2 | 1989-06-14 00:00:00 | 15 | 0.17 |
| entry_date | 3 | 1992-02-09 00:00:00 | 15 | 0.17 |
| entry_date | 4 | 1991-03-10 00:00:00 | 14 | 0.16 |
| entry_date | 5 | 1993-12-12 00:00:00 | 14 | 0.16 |
| race | 1 | white | 7088 | 79.05 |
| race | 2 | black | 1368 | 15.26 |
| race | 3 | hispanic | 287 | 3.2 |
| race | 4 | other | 109 | 1.22 |
| race | 5 | asian | 76 | 0.85 |
| sex | 1 | male | 5049 | 56.31 |
| sex | 2 | female | 3918 | 43.69 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a2727d-9491-7b80-8a5e-5db7cfd2708e |
| checksum | v2:18a194021fd95d57ced68c0645ef469e54aa7b3f926eee75ab2f726fa5993b00 |
| built_at | 2026-12-14T02:59:24+00:00 |
| path | 2_month_survival_rate_prediction/01a2727d-9491-7b80-8a5e-5db7cfd2708e |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
