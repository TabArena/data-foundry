---
report_format: data-foundry-report-v2
unique_name: danish_ed_triage_30day_mortality
container_format: 2
checksum: v2:1ca3ad352dedc2a481d63ed56cab37caabccc6b390cc9b1a3712ba8aa4c0fc82
build: null
build_stale: false
data:
  n_rows: 5837
  n_features: 15
  dtypes:
    category: 3
    float64: 13
  n_test_dataset_rows: null
task:
  target: death_within_30_days
  problem_type: binary_classification
  metric: log_loss
  metric_origin: context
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
  reason: 'Dated event log by its source: the deposit dates a presentation only by
    its cohort file, and the shipped rows

    are one file, 4 Sep - 13 Dec 2013, with no date within it (SPLIT-34); the use
    case meets later patients of

    the same department (SPLIT-36: LOG.meets), and with no order within the period
    (ORDER.order no) the forced

    step follows. FORCED.test reads the deposit''s two periods: not flat in log loss
    for three models (the time

    basis), and two periods cannot be held out as whole periods for the repeats (FORCED.periods
    no), so the

    tree''s leaf over the source''s span is L-FORCED.too-small. The curator kept the
    2013 cohort only (Lennart,

    2026-12-01, review issue 10, C): the period mix the reading found leaves with
    2010, and within the one period

    nothing is measurable, no person gives a reason (FORCED.reason no) or declines
    the risk (FORCED.risk no), and

    no patient id forms groups (FORCED.groups no), so random rows stratified by the
    outcome (L-FORCED.random),

    the step to a later year untested. The paper''s own split (a model built on 2010,
    validated on 2013) left

    with the 2010 cohort.'
  n_train:
    min: 3891
    max: 3892
  n_test:
    min: 1945
    max: 1946
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- Sodium rounded to whole mmol/L
- The 2010 cohort is left out
---

# danish_ed_triage_30day_mortality

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `death_within_30_days`, scored with `log_loss` on IID splits. 5,837 rows and 15 features. Source: Other (2017).

Not built yet. The current definition gives checksum `v2:1ca3ad352dedc2a481d63ed56cab37caabccc6b390cc9b1a3712ba8aa4c0fc82`.

## In brief

**Question.** Will an adult emergency department patient die within 30 days, given the triage nurse's urgency level, age, sex, vital signs and the routine blood panel taken in the department (at least two of its eight tests)?

**Use case.** In a Danish emergency department, once the nurse has set the triage level and the routine blood panel taken in the department is back (about 15 minutes), a model refines the patient's short-term risk so that staff can correct the triage level and reprioritise who is seen first, the aim of Kristensen et al. (2017).

**One row.** One admission from the emergency department of Nordsjaelland University Hospital, Hillerod, between 4 Sep and 13 Dec 2013 (the TRIAGE study, every admission), with a DEPT triage level and a routine blood panel taken (at least two of its eight tests reported, the others missing).

**Predicted.** Whether the patient died within 30 days of presentation, from the Danish Civil Registration System, which follows every resident whether admitted or sent home.

**Known at prediction time.** The DEPT triage level (green, yellow, orange or red), age, sex, oxygen saturation, respiratory rate, heart rate, systolic blood pressure and the eight routine blood tests (C-reactive protein, potassium, sodium, haemoglobin, creatinine, leukocytes, albumin, lactate dehydrogenase).

**What the test data stands for.** Random admissions of the one three-month period, stratified by the outcome, so the test data stands for patients of the same department in the same months, not for a later year.

**Our changes to the source.** We keep the paper's 2013 validation cohort only, add the patients with at least two of the eight tests, round sodium to whole mmol/L, set three impossible values to missing, and drop the stay and intensive care columns, known only later.

> **Use case fit: approximate (a stand-in with a known gap).** Inputs and a registry outcome match the decision, but 30-day death only proxies urgency, and only admitted patients with a panel taken are included. One three-month period with no dates in it cannot test a later year; between 2010 and 2013 the relation measured not flat, so a later year may differ. The curation notes give the fit in full.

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
mv <download folder>/doi_10_5061_dryad_m2bq5__v20181128.zip . && unzip doi_10_5061_dryad_m2bq5__v20181128.zip
sha256sum doi_10_5061_dryad_m2bq5__v20181128.zip *.rda
# bdb0df27b52d6159420c16dd7a9effdc34082d5deb12f10669c9554d477574e7  doi_10_5061_dryad_m2bq5__v20181128.zip
# 2254d025b1cfe354229d6cee1102a40b7940cd3c152ef520c4b69a39ffee6508  PrimaryDataAkutDB_Upload2017.rda
# 1046369dfe896a831207397c77ad16e61e83b40d7c54e684207828b43117c758  ValidationDataTriageDB_Upload2017.rda
md5sum *.rda
# 9cfaf77268abd74ca71d02c051f70850  PrimaryDataAkutDB_Upload2017.rda (Dryad's file API, 260,836 bytes)
# dc03e6c8874b1ad9a47b94944904370d  ValidationDataTriageDB_Upload2017.rda (Dryad's file API, 154,313 bytes)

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
| rows x columns | 5,837 x 16 |
| task.target | death_within_30_days |
| task.problem_type | binary_classification |
| task.metric | log_loss |
| task.split_regime | iid |
| task.stratify_on | death_within_30_days |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | The paper compares every model by ROC AUC, its original, overruled here for calibration (MET-11); it reports the Brier score with calibration plots next to it (Table 2, Figs. 3-4). The decision acts on absolute risk: the paper maps predicted 30-day risk to fixed bands (green below 1%, yellow 1-10%, orange 10-25%, red above 25%; Table 3), and says ROC AUC "cannot indicate failure to model calibration", the failure its 2010 model met in 2013 ("systematically overestimated"). A model with balanced class weights ranks as well as plain LightGBM (ROC AUC 0.897 against 0.898 on the 10,865-row splits) but sends 20% of patients to red instead of 4%; log loss (0.218 against 0.132, the 10,865-row splits) and the Brier score flag it. So log loss from context, as for heart_disease and gusto_i_mi_mortality (curator's decision, 2026-11-30). |

<details>
<summary>Feature types: 2 categorical, 1 ordinal, 0 string, 0 datetime</summary>

- categorical (2): `sex`, `death_within_30_days`
- ordinal (1): `triage (green < yellow < orange < red)`
- string (0): none
- datetime (0): none

</details>

Dropped as no features (declared in `non_features`): `length_of_stay` (outcome), `icu_admission` (outcome).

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

The first 5 of 5,837 rows of the final frame (random rows: the frame is shuffled); 12 of 16 columns, the target first. Cells are cut at 40 characters.

| death_within_30_days | triage | systolic_bp | heart_rate | oxygen_saturation | respiratory_rate | crp | potassium | sodium | haemoglobin | creatinine | leukocytes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | yellow | 188 | 99 | 100 | 20 | 3.4 | 3.7 | nan | 8.7 | 46 | 8.21 |
| Yes | yellow | 132 | 130 | 80 | 19 | 10 | 3.7 | 138 | 8.2 | 57 | 18.4 |
| No | yellow | nan | nan | nan | nan | 30 | 4 | 136 | 10 | 72 | 8.1 |
| Yes | green | 148 | 102 | 95 | 22 | 23 | 3.5 | 142 | 7.8 | 78 | 8.33 |
| No | yellow | nan | nan | nan | nan | 2.9 | 4.2 | 138 | 8.8 | 76 | 5.83 |

## Curation notes

We start with the two R files of the authors' Dryad deposit (doi:10.5061/dryad.m2bq5), exported to CSV: PrimaryDataAkutDB (the Acute Admission Database, 22 Sep 2009 - 28 Feb 2010, 6,249 presentations, 21 columns) and ValidationDataTriageDB (the TRIAGE study, 4 Sep - 13 Dec 2013, 6,383 presentations, 18 columns), each with a ReadME (read; their variable lists are all the deposit holds). Plesner et al. (2015), the TRIAGE study's own paper, gives 5 Sep - 6 Dec 2013 and 6,005 included admissions (94.1% of the 6,383 admitted in the period); the dates above are Kristensen's. Both cohorts come from the emergency department of Nordsjaelland University Hospital; the deposit keeps only the paper's variables and no admission time, personal ID or birthday (ReadMEs). The task ships the 2013 cohort only (curator's decision, 2026-12-01); the paper developed its model on 2010 and validated it on 2013 (Methods, "Statistics").

- Cohorts: the 2010 cohort is left out (Lennart, 2026-12-01, review issues 10 and 11; before, both cohorts were pooled, Andrej, 2026-11-30). Trained on 2010 and tested on 2013, the stationary-relation test reads not flat in log loss for three models (the time basis), and the two periods differ in more than time: the triage system (HAPT in 2010, DEPT from 2011; red held 3.0% of the 2010 full-panel rows and 0.6% of 2013's), the albumin assay or its calibration (median 42.0 against 37.2 g/L, every 2010 value with six or more digits), the catchment (a closed local hospital; about 39 against 64 rows a day), the 2010 triage copied by hand from paper forms (Barfod et al. 2012), the 2010 laboratory values in two formats (converted or at the laboratory's resolution, the unconverted patients dying at 8.4% against 4.5%), and the selection: 2010 keeps each patient's latest admission only (Barfod: "Patients admitted more than once during the study period were only represented by the latest admission"), a selection on an event after triage. Measured 2026-12-01: the 2010 readmission flag is on 13.9% of the triaged rows, 26.5% of those who died against 13.2% of survivors, and in every tenth of the file (8.4% rising to 17.9%) with no jump at the end, so it most likely looks back; intensive care took 1.77% of 2010 and 1.67% of 2013 rows, so no sign that direct transfers are missing from 2010; the selection explains an estimated 12-45% of the gap between the periods' death rates (5.40% against 3.99% under the cut at two tests), if 11.7% of 2010's admissions were earlier ones dropped and those died at 0% to 3.99%. Pooled under random folds, a model learned each period's death rate from rows of the test row's own period.
- Rows: every 2013 admission with a triage level and a panel taken, at least two of the eight tests: 5,837, of which 233 died (4.0%; measured 2026-12-01). 5,494 have the full panel, 153 miss one test (mostly sodium or LDH), 190 miss two to six; the 390 with none or one test (16 deaths), for whom the panel was in effect not taken or not back, are left out, since a model run once the panel is back never meets them (Lennart, 2026-12-01, review issue 6). The cut at two tests is ours: it follows how the review grouped the counts (seven and eight missing together); "at least one result" would be another reading. The TRIAGE study included patients with "blood samples drawn in the ED" (Plesner 2015), so rows with no panel are more likely results lost in the deposit or not back. The paper's 2013 analysis set, patients "with a full routine biochemical screening ... and vital status" (Methods), counts 5,738 patients and 234 deaths; the deposit holds only 5,494 triaged rows with a full panel (219 deaths), so it lost about 244 such rows. Which tests are missing does not predict death: the eight missing flags and their count score ROC AUC 0.492 (logistic regression, 5 folds), each missing indicator alone at most 0.519 (leak probe; measured 2026-12-01).
- The 63 rows triaged blue are dropped (9 died). The paper says no patient of the lowest level was included ("no patients categorized at the lowest level of urgency were included", Methods) and its 2013 table counts only green to red. Blue rows died at 14%, far above green (1.9%), so the deposit's blue may not be the fast-track level the paper describes; undocumented.
- Triage: DEPT, HAPT customised for local conditions in 2011 (Methods, "Triage"); red holds 0.7% of the rows (38; the paper's 2013 table: 33 patients). The level is largely a rule over the vital signs and the presenting complaint: it adds 1.1 ROC AUC points to the blood tests and demographics in the paper's Table 2 (2013).
- Fit (USE-8): 30-day death only proxies urgency: it counts chronic and terminal disease, and fast treatment lowers it. The TRIAGE study holds admitted patients only, so patients sent home from the emergency department or to fast track are missing (Plesner 2015); it holds every admission, repeats included. One period with no date within it cannot test a later year; between 2010 and 2013 the relation measured not flat, mostly a calibration shift (the paper's 2010 model "systematically overestimated" 2013 risk), which is what a later year may bring.
- Dropped as known only after the triage decision (LEAK-10): length of stay and intensive care admission, declared as outcomes in `non_features`.
- Missing values: 91 rows of the 2013 file (67 kept) have all four vital signs at 0, a placeholder for not recorded; set to missing. Other missing values stay missing.
- Class-dependent recording (record marker `Class-dependent Recording`; harmonised, LEAK-13): 21.5% of sodium values are whole numbers (a tenth would be by chance), and those patients died at 7.1% (88 of 1,231) against 3.1% (141 of 4,494). A model could read the format rather than the value, so sodium is rounded to whole mmol/L, which drops resolution from about four in five values. After the rounding the whole-number group stays recognisable from the other features (LightGBM ROC AUC 0.649) and adds little to predicting death: on the nine shipped splits the true flag lowers logistic regression's log loss by 0.0004 (0.0001 to 0.0007, 9 of 9 splits, about 1% of its gain over the triage levels) and raises LightGBM's by 0.0009 (-0.0023 to +0.0033), and its odds ratio, 2.37 crude, falls to 1.30 (95% CI 0.94-1.81) given the features: mostly sicker patients, so it is kept (measured 2026-12-01). CRP's digits follow its value and the reporting floor (number format alone ROC AUC 0.677, all from CRP, 0.710; leak probe), so they carry the value, not a recording artefact.
- Anomaly: CRP's lowest value is 2.9 (41% of rows), a reporting floor; CRP is in mg/L (median 5, maximum 505), though the ReadME writes "nmol/L", a typo: no conversion is applied. Kept as published.
- Anomaly: haemoglobin heaps at 10.0 mmol/L (263 rows against 77 at 9.9, and 25 above, all whole numbers: 11.0, 12.0, 15.0): the laboratory reports haemoglobin of 10 and more as whole numbers, as it does CRP of 10 and more, a change of reporting resolution, not a cap. Kept as published.
- Impossible values set to missing, their rows kept (CLEAN-11; the ReadME gives no correction; three cells, counted 2026-12-01): ages 112 and 113 and respiratory rate 96. Haemoglobin 15.0 mmol/L is extreme but possible and stays.
- Anomaly: age is rounded down to whole years by the depositors. Five rows are aged 14 to 15 though the TRIAGE study took patients from 17; kept.
- Repeat admissions (LEAK-42, verdict 4, not recoverable): no patient id, admission time or birthday survives, so a patient admitted twice cannot be linked. The TRIAGE study holds every admission (Plesner et al. 2015, Table 2: 5,302 patients in 6,005 admissions, about 11.7% repeats). A later row tells that the earlier row's patient was alive then; the protocol reads only the training side (LEAK-9). No two rows share every feature value, and the hidden-groups probe finds no near copies. A pairing test (same sex, age within a year, creatinine within 10%, haemoglobin within 0.3 mmol/L, albumin within 2 g/L) finds 5,583 pairs against 5,466 ± 47 when the three tests are shuffled within sex and five-year age band: about 117 excess pairs, 2.0% of the rows, against the 11.7% expected (labs move between admissions weeks apart, so the test finds only part of them); when one partner of a candidate pair dies the other dies in 5 of 124 pairs (4.0%, the death rate), a weak test as 98% of the candidate pairs are chance matches (measured 2026-12-01). The random split stays, with an unknown share of patients on both sides.
- History of the hold (Lennart, 2026-12-01, review issue 5): the dataset was held until the stationary-relation test was re-run in log loss, with the reading written before the run: not flat moves the leaf to too small, the curator's call between retiring and keeping. The run read not flat (the time basis), and the curator kept the 2013 cohort only (review issue 10, C).
- Worth benchmarking (TP-4; measured 2026-12-01 on the nine shipped splits, 1,945 or 1,946 test rows and 77 or 78 deaths each): log loss is 0.1677 for the outcome's rate and 0.1619 for each triage level's own death rate (ROC AUC 0.632), against 0.1224 for logistic regression and 0.1248 for LightGBM (ROC AUC 0.884 and 0.895): 21.4-29.1% and 17.6-29.7% below the triage levels' rates, on 9 of 9 splits. The task probe: linear 0.117 against the dummy's 0.168 on every split, no flags; smallest test class 77.
- Time basis: ForcedIIDFromTemporal: the use case meets later patients of the same department, but the shipped rows are one period, the TRIAGE study's 4 Sep - 13 Dec 2013, with no date within it (the deposit keeps no admission time), so nothing in them can be measured over time and no windows or whole periods can be held out. The deposit's earlier cohort (22 Sep 2009 - 28 Feb 2010, left out on 2026-12-01) shows what a later year may bring: trained on 2010 and tested on 2013 (5 seeds, log loss, 2026-12-01), the relation reads not flat for LightGBM (gap 0.0103 ± 0.0033, floor 0.00054; forward 0.1238, contemporaneous 0.1135), logistic regression (0.0174 ± 0.0037) and TabPFN v3.5 (0.0149 ± 0.0010, floor 0.00060; 0.1223 against 0.1074; GPU), about two thirds of it the base rate (the 2010 models predict 6.3-7.4% deaths in 2013 against 3.9%), with a change of triage system, albumin assay, catchment and row selection between the periods. Read over the source's longest span, that leads the split tree to too small; the curator kept the 2013 period with a random split (Lennart, 2026-12-01, review issue 10), so the step to a later year is untested, the task's main limit. No person signs a stationary relation.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `death_within_30_days`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 5,837 rows (SPLIT-33).

Dated event log by its source: the deposit dates a presentation only by its cohort file, and the shipped rows
are one file, 4 Sep - 13 Dec 2013, with no date within it (SPLIT-34); the use case meets later patients of
the same department (SPLIT-36: LOG.meets), and with no order within the period (ORDER.order no) the forced
step follows. FORCED.test reads the deposit's two periods: not flat in log loss for three models (the time
basis), and two periods cannot be held out as whole periods for the repeats (FORCED.periods no), so the
tree's leaf over the source's span is L-FORCED.too-small. The curator kept the 2013 cohort only (Lennart,
2026-12-01, review issue 10, C): the period mix the reading found leaves with 2010, and within the one period
nothing is measurable, no person gives a reason (FORCED.reason no) or declines the risk (FORCED.risk no), and
no patient id forms groups (FORCED.groups no), so random rows stratified by the outcome (L-FORCED.random),
the step to a later year untested. The paper's own split (a model built on 2010, validated on 2013) left
with the 2010 cohort.

3 repeat(s) x 3 fold(s) with seed 4267; train 3,891 to 3,892 rows, test 1,945 to 1,946 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 3891 | 1946 |
| 0 | 1 | 3891 | 1946 |
| 0 | 2 | 3892 | 1945 |
| 1 | 0 | 3891 | 1946 |
| 1 | 1 | 3891 | 1946 |
| 1 | 2 | 3892 | 1945 |
| 2 | 0 | 3891 | 1946 |
| 2 | 1 | 3891 | 1946 |
| 2 | 2 | 3892 | 1945 |

## Decisions

### 1. Sodium rounded to whole mmol/L

A fifth of the sodium values are whole numbers and those patients die at more than twice the rate of the others, so a model could read the format; after the rounding the group adds nothing beyond noise to predicting death (LEAK-13, measured 2026-12-01).

| natr | rows | deaths | death_rate |
|---|---|---|---|
| whole number | 1281 | 92 | 0.072 |
| with a decimal | 4689 | 146 | 0.031 |

### 2. The 2010 cohort is left out

Trained on 2010 and tested on 2013 the relation reads not flat in log loss, and the two cohorts differ in triage system, albumin assay, catchment and row selection (2010 keeps each patient's latest admission only); the curator kept 2013 only (2026-12-01).

| cohort | triaged rows | death rate | red share | albumin median |
|---|---|---|---|---|
| 2010 (left out) | 6203 | 0.052 | 0.044 | 42 |
| 2013 | 6227 | 0.04 | 0.006 | 37.2 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

<details>
<summary>Show the table (16 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| triage | category | 0 | 0 | 4 | yellow, green, orange, red |
| sex | category | 0 | 0 | 2 | female, male |
| death_within_30_days | category | 0 | 0 | 2 | No, Yes |
| respiratory_rate | float64 | 1037 | 17.77 | 39 | 16.0, 18.0, 14.0, 20.0, 15.0, 12.0, 17.0, 19.0, 22.0, 13.0 |
| oxygen_saturation | float64 | 825 | 14.13 | 26 | 100.0, 98.0, 97.0, 99.0, 96.0, 95.0, 94.0, 93.0, 92.0, 90.0 |
| heart_rate | float64 | 753 | 12.9 | 137 | 80.0, 70.0, 72.0, 78.0, 73.0, 82.0, 76.0, 65.0, 75.0, 66.0 |
| systolic_bp | float64 | 734 | 12.57 | 162 | 130.0, 135.0, 120.0, 140.0, 137.0, 138.0, 134.0, 124.0, 128.0, 139.0 |
| ldh | float64 | 156 | 2.67 | 1936 | 181.9, 149.6, 145.7, 190.6, 190.1, 192.4, 163.4, 177.1, 170.6, 164.2 |
| sodium | float64 | 112 | 1.92 | 46 | 140.0, 139.0, 138.0, 141.0, 142.0, 137.0, 136.0, 135.0, 143.0, 134.0 |
| leukocytes | float64 | 112 | 1.92 | 868 | 10.2, 10.0, 10.1, 10.4, 10.5, 11.3, 11.5, 10.8, 10.3, 11.0 |
| haemoglobin | float64 | 103 | 1.76 | 76 | 10.0, 8.6, 8.5, 8.3, 8.4, 9.0, 8.8, 8.0, 8.7, 8.2 |
| crp | float64 | 80 | 1.37 | 339 | 2.9, 10.0, 11.0, 13.0, 12.0, 15.0, 14.0, 16.0, 20.0, 17.0 |
| potassium | float64 | 78 | 1.34 | 48 | 3.8, 4.0, 3.9, 4.1, 4.2, 3.7, 4.3, 3.6, 4.4, 3.5 |
| albumin | float64 | 75 | 1.28 | 1332 | 38.1, 38.9, 38.3, 37.5, 38.5, 36.1, 39.0, 38.4, 37.1, 38.2 |
| creatinine | float64 | 52 | 0.89 | 320 | 69.0, 66.0, 61.0, 70.0, 63.0, 60.0, 57.0, 64.0, 62.0, 68.0 |
| age | float64 | 2 | 0.03 | 86 | 69.0, 66.0, 70.0, 76.0, 67.0, 72.0, 81.0, 68.0, 73.0, 71.0 |

</details>

### Target distribution

| death_within_30_days | count | pct |
|---|---|---|
| No | 5604 | 96.01 |
| Yes | 233 | 3.99 |

### Numeric features

<details>
<summary>Show the table (13 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| systolic_bp | 5103 | 136.013 | 24.4546 | 50 | 263 |
| heart_rate | 5084 | 82.5419 | 19.5796 | 27 | 221 |
| oxygen_saturation | 5012 | 97.187 | 2.76895 | 50 | 100 |
| respiratory_rate | 4800 | 17.3525 | 3.97365 | 6 | 50 |
| crp | 5757 | 26.728 | 51.1019 | 2.9 | 505 |
| potassium | 5759 | 3.98488 | 0.463783 | 1.2 | 7.7 |
| sodium | 5725 | 138.385 | 3.99268 | 102 | 168 |
| haemoglobin | 5734 | 8.2226 | 1.19633 | 2.2 | 15 |
| creatinine | 5785 | 86.4512 | 76.2129 | 17 | 1453 |
| leukocytes | 5725 | 9.09082 | 4.55402 | 0.35 | 90.4 |
| albumin | 5762 | 36.337 | 5.31582 | 10.8 | 54.2 |
| ldh | 5681 | 200.998 | 112.343 | 62.6 | 3599 |
| age | 5835 | 59.9195 | 19.5847 | 14 | 101 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| death_within_30_days | 1 | No | 5604 | 96.01 |
| death_within_30_days | 2 | Yes | 233 | 3.99 |
| sex | 1 | female | 2940 | 50.37 |
| sex | 2 | male | 2897 | 49.63 |
| triage | 1 | yellow | 2313 | 39.63 |
| triage | 2 | green | 1893 | 32.43 |
| triage | 3 | orange | 1593 | 27.29 |
| triage | 4 | red | 38 | 0.65 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
