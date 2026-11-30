---
report_format: data-foundry-report-v2
unique_name: danish_ed_triage_30day_mortality
container_format: 2
checksum: v2:22d9b67a52cc326136da70231e24fd35a0c9e7d4843008b2296085efabfb3447
build: null
build_stale: false
data:
  n_rows: 10865
  n_features: 16
  dtypes:
    category: 3
    float64: 13
    int64: 1
  n_test_dataset_rows: null
task:
  target: death_within_30_days
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: iid
  stratify_on: death_within_30_days
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Dated event log: each presentation is dated by its cohort file to one of
    two documented periods (SPLIT-34),

    and the use case meets later patients of the same department (SPLIT-36: LOG.meets,
    cases after the data), so

    the order and windows step. The two cohorts are the only order, and two periods
    cannot hold three windows

    (ORDER.windows no; the exception is a person''s call, ORDER.exception), so the
    forced step: the stationary-relation test reads flat on its one

    window, which only a person can sign off (FORCED.reason); no patient id and two
    periods cannot form groups

    (FORCED.groups), so random rows (L-FORCED.random). The source''s own split, a
    model built on 2010 and validated

    on 2013 (Methods, "Statistics"), is one window: logistic regression on the paper''s
    inputs (eight blood

    tests, age, sex, triage) scores ROC AUC 0.900 on 2013 (the paper: 0.908; Brier
    score 3.40%, the paper''s

    3.40%) and LightGBM on every input 0.899, against 0.887 and 0.901 on random folds
    of both cohorts (5 folds x

    3 seeds); one window cannot carry the repeats a benchmark needs (SPLIT-14, SPLIT-15),
    so it is no option here.'
  n_train:
    min: 7243
    max: 7244
  n_test:
    min: 3621
    max: 3622
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- 2010 potassium, sodium and creatinine rounded to the laboratory's resolution
- The triage levels shift between the two triage systems
---

# danish_ed_triage_30day_mortality

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `death_within_30_days`, scored with `roc_auc` on IID splits. 10,865 rows and 16 features. Source: Other (2017).

Not built yet. The current definition gives checksum `v2:22d9b67a52cc326136da70231e24fd35a0c9e7d4843008b2296085efabfb3447`.

## In brief

**Question.** Will an adult emergency department patient die within 30 days, given the triage nurse's urgency level, age, sex, vital signs and the routine blood panel taken at triage?

**Use case.** In a Danish emergency department, once the nurse has set the triage level and the routine blood panel is back (about 15 minutes), a model refines the patient's short-term risk so that staff can correct the triage level and reprioritise who is seen first, the aim of Kristensen et al. (2017).

**One row.** One presentation to the emergency department of Nordsjaelland University Hospital, Hillerod, with a full routine blood panel and a triage level, in one of two periods: 22 Sep 2009 - 28 Feb 2010 and 4 Sep - 13 Dec 2013.

**Predicted.** Whether the patient died within 30 days of presentation, from the Danish Civil Registration System, which follows every resident whether admitted or sent home.

**Known at prediction time.** The triage level (green, yellow, orange or red), age, sex, oxygen saturation, respiratory rate, heart rate, systolic blood pressure, the eight routine blood tests (C-reactive protein, potassium, sodium, haemoglobin, creatinine, leukocytes, albumin, lactate dehydrogenase) and the cohort's year, which also names the triage system in use.

**What the test data stands for.** Random presentations of both periods, stratified by the outcome, so the test data stands for patients of the same department in the same two periods, not for a later year.

**Our changes to the source.** We pool the two cohorts, which the paper kept apart for development (2010) and validation (2013), keep the paper's analysis set, round three converted 2010 blood tests to the laboratory's reporting resolution, and drop the stay, intensive care and readmission columns, which are known only later.

> **Use case fit: approximate (a stand-in with a known gap).** Inputs and a registry outcome for every patient match the decision, but 30-day death only proxies urgency: it counts chronic and terminal disease, and fast treatment lowers it. The random split mixes two triage systems and cannot test a later year, so the calibration shift the paper met (its 2010 model overestimated 2013 risk) stays untested. Patients without a full panel or sent to fast track are missing.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/danish_ed_triage_30day_mortality.md`](../../../../curation/records/danish_ed_triage_30day_mortality.md)
- The original source: <https://doi.org/10.5061/dryad.m2bq5>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/danish_ed_triage_30day_mortality/`. To get them:

```text
Dryad asks for a login for every file download (web and API, 2026-11-30), so the files are downloaded by hand:
log in at https://datadryad.org, open https://doi.org/10.5061/dryad.m2bq5 (version of 2018-11-28) and download
the whole dataset as one zip, then

mkdir -p local-data-warehouse/danish_ed_triage_30day_mortality && cd local-data-warehouse/danish_ed_triage_30day_mortality
mv ~/Downloads/doi_10_5061_dryad_m2bq5__v20181128.zip . && unzip doi_10_5061_dryad_m2bq5__v20181128.zip
sha256sum doi_10_5061_dryad_m2bq5__v20181128.zip *.rda
# bdb0df27b52d6159420c16dd7a9effdc34082d5deb12f10669c9554d477574e7  doi_10_5061_dryad_m2bq5__v20181128.zip
# 2254d025b1cfe354229d6cee1102a40b7940cd3c152ef520c4b69a39ffee6508  PrimaryDataAkutDB_Upload2017.rda
# 1046369dfe896a831207397c77ad16e61e83b40d7c54e684207828b43117c758  ValidationDataTriageDB_Upload2017.rda

The R files are exported to CSV with pyreadr (the 2013 file keeps its row names); in R, write.csv(data, ...)
after load() gives the same values.

uvx --from pyreadr==0.5.7 --with pandas==3.0.6 python -c "import pyreadr; pyreadr.read_r('PrimaryDataAkutDB_Upload2017.rda')['data'].to_csv('PrimaryDataAkutDB_Upload2017.csv', index=False); pyreadr.read_r('ValidationDataTriageDB_Upload2017.rda')['data'].to_csv('ValidationDataTriageDB_Upload2017.csv', index=True)"
sha256sum *.csv
# 34cbb2f0d60489b409eb7d678e33988e9b13cdb1b855638daf8fb2d2a7c5f9b3  PrimaryDataAkutDB_Upload2017.csv
# ae18a8fc188ffc7815bc8736b9c22bdb7b54583549087e4bc163c17b76b920c7  ValidationDataTriageDB_Upload2017.csv
```

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/danish_ed_triage_30day_mortality   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/danish_ed_triage_30day_mortality   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5061/dryad.m2bq5 |
| year | 2017 |
| domain | medical & healthcare |
| license | CC0 1.0 |
| data_tags | IID, ForcedIIDFromTemporal |
| reference | kristensen2017routine |
| rows x columns | 10,865 x 17 |
| task.target | death_within_30_days |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | iid |
| task.stratify_on | death_within_30_days |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | The paper reports two criteria side by side, ROC AUC for discrimination and the Brier score with calibration plots (Table 2, Figs. 3-4), and ranks by neither alone (MET-5); no competition. So the fallback, ROC AUC, which is also the paper's headline comparison with the triage level. |

<details>
<summary>Feature types: 2 categorical, 1 ordinal, 0 string, 0 datetime</summary>

- categorical (2): `sex`, `death_within_30_days`
- ordinal (1): `triage (green < yellow < orange < red)`
- string (0): none
- datetime (0): none

</details>

Dropped as no features (declared in `non_features`): `length_of_stay` (outcome), `icu_admission` (outcome), `icu_days` (outcome), `readmitted_30d` (outcome).

<details>
<summary>BibTeX</summary>

```bibtex
@article{kristensen2017routine,
  title={Routine blood tests are associated with short term mortality and can improve emergency department triage: a cohort study of {>}12,000 patients},
  author={Kristensen, Michael and Iversen, Anne Kristine Servais and Gerds, Thomas Alexander and {\O}stervig, Rebecca and Linnet, Jakob Danker and Barfod, Charlotte and Lange, Kai Henrik Wiborg and S{\"o}l{\'e}tormos, Gy{\"o}rgy and Forberg, Jakob Lundager and Eugen-Olsen, Jesper and Rasmussen, Lars Simon and Schou, Morten},
  journal={Scandinavian Journal of Trauma, Resuscitation and Emergency Medicine},
  volume={25},
  pages={115},
  year={2017},
  doi={10.1186/s13049-017-0458-x}
}
```

</details>

## Sample rows

The first 5 of 10,865 rows of the final frame (random rows: the frame is shuffled); 12 of 17 columns, the target first. Cells are cut at 40 characters.

| death_within_30_days | triage | age | sex | crp | potassium | sodium | haemoglobin | creatinine | leukocytes | albumin | ldh |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | green | 70 | female | 17 | 4.6 | 141 | 7.6 | 55 | 8.06 | 32.3 | 227.5 |
| No | yellow | 41 | male | 176 | 3.5 | 138 | 8.8 | 71 | 13.8 | 36.3 | 111 |
| No | yellow | 86 | female | 2.9 | 3.1 | 141 | 7.2 | 90 | 4.93 | 32 | 318 |
| No | yellow | 67 | female | 28.3845 | 3.5 | 136 | 9.5 | 61 | 16.01 | 43.9809 | 168.825 |
| No | yellow | 35 | female | 2.9 | 4 | 137 | 8.1 | 59 | 17.1 | 39.1 | 162.7 |

## Curation notes

We start with the two R files of the authors' Dryad deposit (doi:10.5061/dryad.m2bq5), exported to CSV: PrimaryDataAkutDB (the Acute Admission Database, 22 Sep 2009 - 28 Feb 2010, 6,249 presentations, 21 columns) and ValidationDataTriageDB (the TRIAGE study, 4 Sep - 13 Dec 2013, 6,383 presentations, 18 columns), each with a ReadME (read; their variable lists are all the deposit holds). Both cohorts come from the emergency department of Nordsjaelland University Hospital; the deposit keeps only the paper's variables and no admission time, personal ID or birthday (ReadMEs).

- The two files are stacked under one set of names; `cohort_year` (2010 or 2013) says which file a row comes from. The paper developed its model on 2010 and validated it on 2013 (Methods, "Statistics").
- Rows: the paper's analysis set, patients "with a full routine biochemical screening ... and vital status" and a triage category (Methods; Results). In 2010 this gives the paper's 5,371 patients and 284 deaths exactly. In 2013 it gives 5,494 patients and 219 deaths, not the paper's 5,738 and 234: the deposit holds only 5,600 rows with a full panel, so the paper's 2013 set cannot be rebuilt from it. Rows without a full panel die at the same rate (2010: 5.0% against 5.3%; 2013: 4.2% against 4.1%).
- The 63 rows triaged blue in 2013 are dropped (59 with a full panel). The paper says no patient of the lowest level was included ("no patients categorized at the lowest level of urgency were included", Methods) and its 2013 table counts only green to red; 2010 has no blue. Blue rows died at 14% (9 of 63), far above green (2.0%), so the deposit's blue may not be the fast-track level the paper describes; undocumented.
- The triage system changed between the cohorts: HAPT in 2010, DEPT (HAPT customised for local conditions in 2011) in 2013 (Methods, "Triage"). Red holds 3.0% of the kept 2010 rows and 0.6% of the kept 2013 rows (the paper's 2013 table: 33 patients), so a level does not mean the same in both years; `cohort_year` tells a model which system set it.
- Dropped as known only after the triage decision (LEAK-10): length of stay, intensive care admission and days, and readmission within 30 days, declared as outcomes in `non_features`.
- Dropped: the Glasgow coma score, recorded in 2010 only (missing for every 2013 row), so in the pooled table it would mostly name the cohort.
- Missing values: in 2013, 91 rows of the deposit (63 kept) have all four vital signs at 0, a placeholder for not recorded; set to missing. Other missing values stay missing.
- Class-dependent recording (record marker `Class-dependent Recording`; harmonised, LEAK-13): in 2010, about four in five values of potassium, sodium and creatinine carry six or more digits (3.266996 mmol/L) and the rest the laboratory's resolution (one decimal for potassium, whole numbers for the other two); the three are converted or not together (all albumin and LDH values and most CRP values carry the long digits too, haemoglobin and leukocytes none). Patients with the unconverted values died at 8.4% (89 of 1,058) against 4.5% (195 of 4,313) (the format alone: ROC AUC 0.561 in 2010). In 2013, 21% of sodium values are whole numbers (a tenth would be by chance) and those patients died at 7.3% against 3.1%. A model could read the format rather than the values, so potassium and creatinine are rounded to the laboratory's resolution in 2010 and sodium to whole mmol/L in both cohorts. After it, the number format alone scores ROC AUC 0.694 (probe 17), all from CRP (0.705, the same as CRP's value alone, 0.703): a CRP's digits follow its size and the reporting floors (1.0, 2.9), so they carry the value, not a recording artefact. The unconverted 2010 values also sit elsewhere (median sodium 136 against 138 mmol/L, creatinine 75 against 71 umol/L), which rounding cannot undo: sicker patients or another analyser, undocumented. After rounding, the unconverted group can still be told from the other 2010 rows by their values (gradient boosting ROC AUC 0.72-0.75), but it adds nothing to predicting death beyond the features: on the 2010 rows of the nine shipped splits, the true group flag or a cross-fitted group score lowers ROC AUC by 0.0001 to 0.0012 and raises log loss by 0.0001 to 0.0006 on average (logistic regression and LightGBM), and its odds ratio for death, 1.94 crude, falls to 1.15-1.19 (95% CI 0.85-1.60) given the features: sicker patients, not an outcome-linked recording, so it is kept.
- Anomaly: albumin is lower in 2013 (median 37.2 against 42.0 g/L, the paper's Table 1) and every 2010 albumin value carries the long digits, so the 2010 values were converted or recalibrated by a rule the deposit does not give. The paper had to recalibrate its model for 2013 and names "biochemical assays used" among the possible reasons (Discussion). Kept as published.
- Anomaly: CRP's lowest value is 1.0 in 2010 (15% of kept rows) and 2.9 in 2013 (42%), two reporting floors. CRP is in mg/L (median 5, maximum 728), though both ReadMEs write "nmol/L", a typo: no conversion is applied. Kept as published.
- Anomaly: haemoglobin heaps at 10.0 mmol/L in 2013 (255 kept rows against 74 at 9.9, and 23 above, all whole numbers: 11.0, 12.0, 15.0): the 2013 laboratory reports haemoglobin of 10 and more as whole numbers, as it does CRP of 10 and more, a change of reporting resolution, not a cap; the format carries no class signal. Kept as published.
- Impossible values, kept as published (the ReadMEs give no correction; six cells of 10,865 rows): ages 112 and 113 (2013), respiratory rate 96 (2013), haemoglobin 15.0 mmol/L (2013), creatinine 5 and 7 umol/L (2010).
- Anomaly: age is rounded down to whole years by the depositors. Five kept 2013 rows are aged 14 to 16 though the TRIAGE study took patients from 17 (2010's 16-year-olds fit its "age > 16"); kept.
- Repeat presentations (LEAK-42, verdict 4, not recoverable): no patient id, admission time or birthday survives, so a patient presenting twice within a cohort, or in both cohorts, cannot be linked. Repeats exist: 881 of the 6,249 2010 presentations (14%) were readmitted within 30 days (the dropped readmission column), and the paper counts 6,279 patients in the 2010 database. The tests find no copies to drop: no two rows share every feature value, the nearest neighbour is never a near copy (smallest distance 0.565 on scaled features), and presumed repeat pairs (same cohort, sex and age, close creatinine, haemoglobin and albumin) die together at 6-12%, against 7.3% for random pairs. The random split stays, with an unknown share of patients on both sides.
- Worth benchmarking (TP-4): on the nine shipped splits (3,622 test rows, 168 deaths per split on average), log loss is 0.1875 for the outcome's rate, 0.1799 for each triage level's own death rate (ROC AUC 0.640) and the same for each level's rate per cohort, against 0.1309 for logistic regression and 0.1287 for LightGBM (ROC AUC 0.896 and 0.902; without `cohort_year` 0.1332 and 0.1306): 26-28.5% below the triage levels' rates on 9 of 9 splits. Within a triage level the models rank at ROC AUC 0.80-0.83 (red) and 0.87-0.90 (the others).
- Time basis: ForcedIIDFromTemporal: the use case meets later patients of the same department, but the deposit dates a patient only by its cohort file (22 Sep 2009 - 28 Feb 2010 or 4 Sep - 13 Dec 2013), with no date within it: two periods, too few for three test windows or for holding out whole periods over repeats. The stationary-relation test on the one window two periods allow (2013, trained on 2010; LightGBM, 5 seeds; no foundation model run) reads flat: gap +0.0070 ± 0.0060 ROC AUC against a floor of 0.0040 (forward 0.892, contemporaneous 0.899); the death rate moves from 5.3% to 4.0% (factor 1.3). One window is a partial reading, and nobody has signed it off, so the forced tag stands. The training rows of a test row's own period add +0.012 ROC AUC within a period (SE 0.001, 9 of 9 splits; probe 23), which a model deployed in a new period would not have. The random split cannot test a later year, a new triage system or a new assay.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `death_within_30_days`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 10,865 rows (SPLIT-33).

Dated event log: each presentation is dated by its cohort file to one of two documented periods (SPLIT-34),
and the use case meets later patients of the same department (SPLIT-36: LOG.meets, cases after the data), so
the order and windows step. The two cohorts are the only order, and two periods cannot hold three windows
(ORDER.windows no; the exception is a person's call, ORDER.exception), so the forced step: the stationary-relation test reads flat on its one
window, which only a person can sign off (FORCED.reason); no patient id and two periods cannot form groups
(FORCED.groups), so random rows (L-FORCED.random). The source's own split, a model built on 2010 and validated
on 2013 (Methods, "Statistics"), is one window: logistic regression on the paper's inputs (eight blood
tests, age, sex, triage) scores ROC AUC 0.900 on 2013 (the paper: 0.908; Brier score 3.40%, the paper's
3.40%) and LightGBM on every input 0.899, against 0.887 and 0.901 on random folds of both cohorts (5 folds x
3 seeds); one window cannot carry the repeats a benchmark needs (SPLIT-14, SPLIT-15), so it is no option here.

3 repeat(s) x 3 fold(s) with seed 4267; train 7,243 to 7,244 rows, test 3,621 to 3,622 rows.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 7243 | 3622 |
| 0 | 1 | 7243 | 3622 |
| 0 | 2 | 7244 | 3621 |
| 1 | 0 | 7243 | 3622 |
| 1 | 1 | 7243 | 3622 |
| 1 | 2 | 7244 | 3621 |
| 2 | 0 | 7243 | 3622 |
| 2 | 1 | 7243 | 3622 |
| 2 | 2 | 7244 | 3621 |

## Decisions

### 1. 2010 potassium, sodium and creatinine rounded to the laboratory's resolution

In 2010 the three tests are either converted (six or more digits) or at the laboratory's resolution, and the two formats die at different rates, so a model could read the format.

| index | rows | deaths | death_rate |
|---|---|---|---|
| laboratory resolution | 1058 | 89 | 0.084 |
| long digits (converted) | 4313 | 195 | 0.045 |

### 2. The triage levels shift between the two triage systems

HAPT (2010) and DEPT (2013) put very different shares of patients at red; the cohort's year stays a feature so a model can tell the systems apart.

| triage | 2010 | 2013 |
|---|---|---|
| green | 0.296 | 0.322 |
| yellow | 0.405 | 0.397 |
| orange | 0.269 | 0.275 |
| red | 0.03 | 0.006 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

<details>
<summary>Show the table (17 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| triage | category | 0 | 0 | 4 | yellow, green, orange, red |
| sex | category | 0 | 0 | 2 | female, male |
| death_within_30_days | category | 0 | 0 | 2 | No, Yes |
| respiratory_rate | float64 | 1559 | 14.35 | 41 | 16.0, 18.0, 20.0, 14.0, 12.0, 24.0, 15.0, 22.0, 17.0, 19.0 |
| oxygen_saturation | float64 | 892 | 8.21 | 33 | 100.0, 98.0, 99.0, 97.0, 96.0, 95.0, 94.0, 93.0, 92.0, 91.0 |
| heart_rate | float64 | 767 | 7.06 | 150 | 80.0, 70.0, 78.0, 72.0, 74.0, 90.0, 77.0, 75.0, 82.0, 76.0 |
| systolic_bp | float64 | 745 | 6.86 | 181 | 130.0, 140.0, 135.0, 120.0, 137.0, 132.0, 134.0, 131.0, 141.0, 124.0 |
| age | float64 | 0 | 0 | 89 | 67.0, 69.0, 66.0, 70.0, 65.0, 63.0, 71.0, 64.0, 62.0, 76.0 |
| crp | float64 | 0 | 0 | 4871 | 2.9, 1.0, 10.0, 11.0, 12.0, 13.0, 15.0, 14.0, 16.0, 20.0 |
| potassium | float64 | 0 | 0 | 55 | 4.0, 4.1, 3.9, 3.8, 4.2, 4.3, 3.7, 4.4, 3.6, 4.5 |
| sodium | float64 | 0 | 0 | 57 | 139.0, 140.0, 138.0, 137.0, 141.0, 136.0, 142.0, 135.0, 134.0, 143.0 |
| haemoglobin | float64 | 0 | 0 | 97 | 8.5, 8.3, 8.4, 8.7, 8.6, 8.2, 8.8, 9.0, 8.0, 8.9 |
| creatinine | float64 | 0 | 0 | 413 | 68.0, 63.0, 66.0, 71.0, 73.0, 61.0, 75.0, 59.0, 70.0, 69.0 |
| leukocytes | float64 | 0 | 0 | 1708 | 10.1, 10.2, 10.3, 10.0, 10.4, 11.3, 10.5, 11.5, 11.0, 10.9 |
| albumin | float64 | 0 | 0 | 6645 | 38.1, 38.5, 38.3, 38.9, 37.1, 37.5, 36.1, 38.4, 39.0, 38.2 |
| ldh | float64 | 0 | 0 | 7213 | 145.7, 192.4, 160.1, 190.6, 190.1, 163.4, 177.1, 149.6, 181.9, 164.2 |
| cohort_year | int64 | 0 | 0 | 2 | 2013, 2010 |

</details>

### Target distribution

| death_within_30_days | count | pct |
|---|---|---|
| No | 10362 | 95.37 |
| Yes | 503 | 4.63 |

### Numeric features

<details>
<summary>Show the table (14 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| age | 10865 | 60.1282 | 19.6698 | 14 | 113 |
| crp | 10865 | 30.0233 | 59.0321 | 1 | 727.828 |
| potassium | 10865 | 4.03635 | 0.483532 | 1.2 | 8 |
| sodium | 10865 | 137.62 | 4.25452 | 100 | 168 |
| haemoglobin | 10865 | 8.22685 | 1.21252 | 2.2 | 15 |
| creatinine | 10865 | 86.1594 | 77.173 | 5 | 1831 |
| leukocytes | 10865 | 9.41419 | 5.01839 | 0.35 | 169.59 |
| albumin | 10865 | 38.7429 | 5.79863 | 10.8 | 55.9276 |
| ldh | 10865 | 202.318 | 152.627 | 57.1853 | 7097.79 |
| oxygen_saturation | 9973 | 97.2388 | 2.88854 | 52 | 100 |
| respiratory_rate | 9306 | 17.633 | 4.29428 | 6 | 96 |
| heart_rate | 10098 | 83.3136 | 19.4597 | 21 | 221 |
| systolic_bp | 10120 | 139.229 | 25.1763 | 50 | 273 |
| cohort_year | 10865 | 2011.52 | 1.49997 | 2010 | 2013 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| death_within_30_days | 1 | No | 10362 | 95.37 |
| death_within_30_days | 2 | Yes | 503 | 4.63 |
| sex | 1 | female | 5566 | 51.23 |
| sex | 2 | male | 5299 | 48.77 |
| triage | 1 | yellow | 4357 | 40.1 |
| triage | 2 | green | 3359 | 30.92 |
| triage | 3 | orange | 2957 | 27.22 |
| triage | 4 | red | 192 | 1.77 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
