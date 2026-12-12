---
report_format: data-foundry-report-v2
unique_name: bacteremia_vienna
container_format: 2
checksum: v2:d5bf94b1d302c545ea0fc72e5304fa88b9ea5798b84295765e91fabed57840c1
build: null
build_stale: false
raw_files:
  Bacteremia_public_S2.csv: 53edde6ad6a1fb22a0b0e1eea25bd0a9200713bf77cc2fded063ac31c9c7210f
  bacteremia-DataDictionary.csv: da682af9e47e2813e231392bb2eb6f42872a481747a9a04b060115f5362e2f7a
data:
  n_rows: 14691
  n_features: 51
  dtypes:
    category: 2
    float64: 49
    int64: 2
  n_test_dataset_rows: null
task:
  target: bacteremia
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: source
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: bacteremia
  time_on: id_rank
  time_of: label
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 1457
  time_horizon_unit: steps
  time_gap: 60
  time_gap_unit: steps
  reason: 'Five test windows of 1,457 patients over the newest half of the ID rank,
    newest first, each trained on every

    earlier patient up to 60 rows before the window (CC 2026-12-01, Andrej: five windows
    on the ID rank, the ID

    order taken as time):


    | Test window (ID rank) | Train rows (share) | Test rows | Yes |

    |---|---|---|---|

    | 13,235-14,691 | 13,174 (89.7%) | 1,457 | 150 |

    | 11,778-13,234 | 11,717 (79.8%) | 1,457 | 98 |

    | 10,321-11,777 | 10,260 (69.8%) | 1,457 | 124 |

    | 8,864-10,320 | 8,803 (59.9%) | 1,457 | 103 |

    | 7,407-8,863 | 7,346 (50.0%) | 1,457 | 107 |


    The tool scores later patients, and the paper validated on a later period (derived
    on January 2006 to July

    2010, validated on August to December 2010, not public). The file has no dates;
    the ID order is taken as the

    order of the requests, a judgement call checked against the paper''s dated Table
    2 (the curation notes give

    the check, the evidence against it, and what would overturn it: row dates, or
    the owner''s account of the IDs).

    A window of 1,457 patients is about five and a half months at the file''s 267
    patients a month, close to the

    paper''s five-month validation period; the source names no refit cadence. The
    curator chose windows of 1,469

    rows; with the gap the oldest of those trains on 49.6%, so they are 12 rows shorter,
    which the curator signed

    off (CC 2026-12-01, Andrej: the horizon as implemented). Five windows against
    the nine an IID split would

    get: the curator chose five, and the paper''s five-month validation is the horizon
    that stops more. Gap: 60

    rows, about one week, for the culture result, which arrives one to five days after
    the request; the rank has

    no calendar, so the gap is an estimate. Measured: forward training with and without
    the gap differs by at

    most 0.004 ROC AUC per window (mean 0.788 against 0.787). A urine culture (ed_uti_urine_culture_prediction)

    ships without a gap: its result is final in 24 to 48 hours and its rows carry
    a calendar. The newest window

    has 150 Yes of 1,457 (10.3%), mostly from its last fortieth (51 Yes of 367). The
    time key `id_rank` is the ID''s rank, no

    model input; the ID itself is dropped.'
  n_train:
    min: 7346
    max: 13174
  n_test:
    min: 1457
    max: 1457
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    task_label_time_gap: The time key is the ID's rank, marked as dating the label
      so that it stays out of the features; it orders the culture requests, the prediction
      point, and the 60-row gap (about one week) stands for the culture result's one
      to five days after the request (Andrej, 2026-12-01).
    splits_dimensions_off_protocol: 'Five windows of 1,457 rows against the nine an
      IID split would get: the curator chose five windows on the ID rank, and the
      paper''s five-month validation period is the horizon that stops more; each window
      trains on 50.0% to 89.7% of the rows (Andrej, 2026-12-01).'
decisions:
- Differential shares rebuilt from the counts
- ID order taken as time
- Missing tests kept as missing values
- Impossible values set to missing
---

# bacteremia_vienna

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `bacteremia`, scored with `roc_auc` on temporal splits by `id_rank`. 14,691 rows and 51 features. Source: Other (2023).

Not built yet. The current definition gives checksum `v2:d5bf94b1d302c545ea0fc72e5304fa88b9ea5798b84295765e91fabed57840c1`.

## In brief

**Question.** Will the blood culture of an adult with suspected bloodstream infection grow a bacterial pathogen?

**Use case.** When a physician requests a blood culture, a decision support tool reads the routine blood tests taken with it and flags the patients at very low risk of bacteremia, for whom the culture or its processing may be omitted.

**One row.** One adult patient of Vienna General Hospital, January 2006 to July 2010, whose physician requested a blood culture and routine blood tests (14,691 patients, the study's derivation set; patients with contaminated cultures, fungi, isolates without a species or rare species excluded).

**Predicted.** Whether the blood culture was positive for a bacterial pathogen (8.0% Yes).

**Known at prediction time.** Age, sex and 49 routine laboratory values: blood count with differential, coagulation, electrolytes, kidney and liver values, enzymes, glucose, lipids and CRP. Which tests were ordered varies by patient.

**What the test data stands for.** Later patients: five windows of 1,457 patients on the newest half of the order of the IDs, which is taken as the order of the requests, each trained on every earlier patient.

**Our changes to the source.** This is the owner's public version, slightly modified for privacy; the study's later validation patients (August to December 2010) are not public. We set 25 impossible values (haematocrit near 0, potassium 36.6) to missing.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are the tests taken with the culture request and the label is its result, but the paper keeps one row per patient without saying which of a patient's requests gives the values, nor whether the label is that request's culture or any of the stay; 3% were excluded by their culture's result. The windows follow the ID order, taken as the request order; no row is dated.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/bacteremia_vienna.md`](../../../../curation/records/bacteremia_vienna.md)
- The original source: <https://doi.org/10.5281/zenodo.7554815>
- A copy (Vanderbilt Biostatistics data repository (bacteremia)): <https://hbiostat.org/data/repo/cbacteremia>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/bacteremia_vienna/`. To get them:

```text
The public version on Zenodo (record 7554815, version S2): the data and its data dictionary.

mkdir -p local-data-warehouse/bacteremia_vienna && cd local-data-warehouse/bacteremia_vienna
wget -O Bacteremia_public_S2.csv https://zenodo.org/api/records/7554815/files/Bacteremia_public_S2.csv/content
wget -O bacteremia-DataDictionary.csv https://zenodo.org/api/records/7554815/files/bacteremia-DataDictionary.csv/content
md5sum Bacteremia_public_S2.csv bacteremia-DataDictionary.csv
# 732416931afbdad6247fb26368aacb97  Bacteremia_public_S2.csv
# bbe9f86aac95320d766a7a19be9cb24c  bacteremia-DataDictionary.csv
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `Bacteremia_public_S2.csv` | Other publication | 3,561,029 |  | `53edde6ad6a1fb22` |
| `bacteremia-DataDictionary.csv` | Other publication | 6,370 |  | `da682af9e47e2813` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/bacteremia_vienna   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/bacteremia_vienna   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5281/zenodo.7554815 |
| year | 2023 |
| domain | medical & healthcare |
| license | CC BY 4.0 |
| data_tags | Non-IID, Temporal |
| reference | heinze2023bacteremia,ratzinger2014risk |
| copy: Vanderbilt Biostatistics data repository (bacteremia) | Other: https://hbiostat.org/data/repo/cbacteremia; license: CC BY 4.0 |
| rows x columns | 14,691 x 53 |
| task.target | bacteremia |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | bacteremia |
| task.time_on | id_rank |
| task.time_of | label |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | source: the source's metric |
| original | ROC-AUC |
| reference | https://doi.org/10.1371/journal.pone.0106765 |
| definition | area under the ROC curve |

<details>
<summary>Feature types: 2 categorical, 0 string, 0 datetime</summary>

- categorical (2): `sex`, `bacteremia`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{heinze2023bacteremia,
  author = {Heinze, Georg},
  title = {Bacteremia},
  year = {2023},
  publisher = {Zenodo},
  version = {S2},
  doi = {10.5281/zenodo.7554815},
  note = {Public version of the data of Ratzinger et al. (2014), slightly modified for privacy;
    cleared by the Medical University of Vienna for public use (DC 2019-0054)}
}
@article{ratzinger2014risk,
  author = {Ratzinger, Franz and Dedeyan, Michel and Rammerstorfer, Matthias and Perkmann, Thomas
    and Burgmann, Heinz and Makristathis, Athanasios and Dorffner, Georg and L{\"o}tsch, Felix and
    Blacky, Alexander and Ramharter, Michael},
  title = {A Risk Prediction Model for Screening Bacteremic Patients: A Cross Sectional Study},
  journal = {PLoS ONE},
  volume = {9},
  number = {9},
  pages = {e106765},
  year = {2014},
  doi = {10.1371/journal.pone.0106765}
}
```

</details>

## Sample rows

The first 5 of 14,691 rows of the final frame (the oldest rows: the frame is sorted by `id_rank`); 12 of 53 columns, the target first. Cells are cut at 40 characters.

| bacteremia | sex | age | mean_corpuscular_volume_fl | haemoglobin_g_dl | haematocrit_pct | platelets_g_l | mean_corpuscular_haemoglobin_pg | mean_corpuscular_haemoglobin_concentrat… | red_cell_distribution_width_pct | mean_platelet_volume_fl | lymphocytes_g_l |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | female | 62 | 99.3 | 11.5 | 35.9 | 307 | 31.5 | 31.8 | 19.5 | 10.8 | 0.4 |
| No | male | 72 | 85.1 | 10.3 | 34.7 | 182 | 26 | 30.6 | 15 | 9.7 | 0.4 |
| No | male | 46 | 96.3 | 7.4 | 22.8 | 64 | 31.2 | 32.4 | 19.7 | 11.1 | 1.5 |
| No | male | 84 | 91.3 | 10.3 | 31.1 | 309 | 30.4 | 33.3 | 13.8 | 8.5 | 1.3 |
| No | female | 38 | 85.1 | 13.7 | 38.7 | 183 | 30.2 | 35.3 | 12.6 | 10 | 0.8 |

## Curation notes

We start with Bacteremia_public_S2.csv, the public version of the Vienna bacteremia data on Zenodo (G. Heinze,
Medical University of Vienna, 2023, CC BY 4.0), with its data dictionary. The data dictionary is read for the
codes only; it is not a model input. The Vanderbilt Biostatistics repository (hbiostat) holds the same table
(14,691 rows, the same missing counts per column).

- Prediction point: the blood culture request. Ratzinger et al. (2014) built the model "to identify those
  patients for whom blood culture sampling may safely be omitted" by an automated decision support tool;
  patients were included "if blood culture analysis was requested by the responsible physician and blood was
  sampled for assessment of haematology and biochemistry" (Methods, "Study Design and Data Collection"). Its
  Discussion sets the study apart from one whose laboratory markers were "allowed a considerable lag time to
  blood culture sampling of up to 72 hours" ("In contrast to our study"); the exact window is not stated.
- The full cohort and the public version. The study included 15,985 adults of 23,765 with a culture request
  (excluded: under 18, laboratory results unavailable, contaminated cultures, fungi or isolates without a
  species, and isolates under 0.15% frequency; Results, "Study population"). It split them by date: a
  derivation set (January 2006 to July 2010, 14,691 patients, 8% bacteremia) and a validation set (August to
  December 2010, 1,294 patients). Only the derivation set is public: the file holds 14,691 rows, 1,180 Yes
  (8.0%). The full data has access restrictions (the paper's data statement); the owner "slightly modified" the
  public version "to protect data privacy" without saying how. Signs of it: 29 patients are 16 or 17 years old
  although the study excluded patients under 18, and the IDs run from 1 to 62,455 with gaps, while the paper
  numbered its patients consecutively; RBC is off its identity with haematocrit and MCV by a median 0.075 T/L,
  WBC off the sum of the five counts by a median 0.12 G/L, and potassium carries a jitter of about 0.01, all
  the same in both classes. Medians and single-variable ROC AUCs agree with the paper's Table 1 (neutrophil
  share 0.696 here and in the paper), except the basophil share (below).
- Target `bacteremia`: the column BloodCulture (no / yes) as No / Yes. Contaminants were excluded by the
  study, so No means no growth.
- Potential leak, removed: we drop ID. It is not a plain row number: the 14,691 IDs spread over 1 to 62,455,
  and the gaps between neighbouring IDs carry the label. A patient whose nearest neighbouring ID is 1 away is
  positive in 5.1%, one 6 or more away in 14% to 15% (the gap alone: ROC AUC 0.62), and after a positive ID
  the next ID is positive in 67% when it follows directly (runs of 2 or 3 positives: 105 and 4 runs). The
  neighbours are not the same patients (age and sex agree no more often than at random). One reading is that
  the IDs number culture requests or patients before the study's exclusions and its one row per patient, so
  the gap counts dropped requests, more of them around bacteremic patients (repeat cultures follow a positive
  one); the source does not say, and its data dictionary gives ID as "1-14691" while the file runs to 62,455,
  more than the 23,765 patients screened. The ID itself adds nothing to LightGBM (5-fold ROC AUC 0.781 with,
  0.780 without), but the gap to the nearest ID as a feature raises it from 0.778 to 0.790, so dropping the ID
  is necessary. The ID's rank (`id_rank`, 1 to 14,691) orders the split and ships as its time key, never as
  an input (below): a rank keeps the order and the neighbours and loses the gaps. Neighbouring positives
  cluster (P(Yes | previous Yes) 0.264 against 0.064), so the rank is no input.
- Time order: the ID order is taken as the order of the requests (CC 2026-12-01, Andrej), a judgement call
  (SPLIT-22), since no row has a date and the owner does not say how the IDs were assigned. The check against
  something dated: the paper's Table 2 compares the derivation period (January 2006 to July 2010) with the
  validation period (August to December 2010), and the 7 missing shares that shift by at least 1 point there
  and trend along the ID (p < 0.01) all move the same way from the first to the last ID fifth (sign test p
  about 0.008; sodium missing 6.4% to 11.4%, the paper 8.8% to 12.4%; creatine kinase 17.0% to 12.4%, the
  paper 14.2% to 11.0%), and so do the 3 medians that move (CRP, neutrophil share, phosphate).
  Cholinesterase is reported with more decimals after the second ID fifth (mean 1.72, 1.78, then 1.89 by
  fifth), and the lipase median steps down once from 26-28 to 19-22 U/L at rank about 5,900 to 6,600: steps in
  practice, each at one place. Which tests are missing agrees more between near rows than far ones (0.191 at
  lag 1, 0.171 at lags 20 to 2,000, 0.163 for random pairs). The bacteremia rate stays at 7.3% to 8.8% by
  fifths (p 0.17) but moves by tenths (6.7% to 10.3%, p 0.004). An open fact about the source: the rate varies
  more than chance by fortieths of the rank (367 rows each; chi2 81.8 on 39 df), and the newest fortieth has
  51 Yes of 367 (13.9%, z +4.1), which the features and the ID gaps do not carry; it is not a cut at the end
  of the file and the paper's validation period (8.2%) does not continue it; its cause is unknown. Against
  it: the IDs are not the
  paper's consecutive numbers and their gaps go with the label (above), so the numbering is not a plain count
  of requests; the evidence is period aggregates, not row dates. Row dates, or the owner's account of how the
  IDs were assigned, would overturn it either way.
- The time key is no model input (`Temporal(..., time_of="label")`): the rank is a place in an undocumented
  numbering, not a date the laboratory holds at the request.
- Stationary relation along the rank (LightGBM, 5 seeds, ROC AUC; forward against contemporaneous training of
  the same size on the newest three periods; floor 0.003): flat on tenths of the rank (gaps -0.001, -0.005,
  -0.005), not flat on fifths (newest fifth 0.778 forward against 0.787, +0.009 ± 0.004); a model trained on
  the first half scores the second half as random training of the same size does (0.783 both). On the
  shipped windows, training on every earlier row scores ROC AUC 0.788 and random training of the same size
  0.787 (mean over the five windows, +0.0015).
- We rename the 51 predictors from the dictionary's codes to English names with their units (`FEATURES`); the
  dictionary swaps the units of MCV and MCH and gives GGT in G/L, the values are in fl, pg and U/L.
  `sex` is decoded from the dictionary's 1 = male, 2 = female (CLEAN-12), and the labs confirm it: code 1 has
  the male values (median creatinine 1.08 against 0.88 mg/dl, uric acid 5.4 against 4.5 mg/dl). The paper's
  Table 1 gives 58.06% female while code 1 is 58.1% of rows, so the paper's table has the two sexes swapped.
  Every other column is numeric.
- The five differential shares (`*_pct`) are computed from the five counts: on every row with all five they
  sum to exactly 100, each share being the count over the sum of the five counts (not over WBC), with up to
  15 decimals while the counts have one. The paper's shares had one decimal, so the owner rebuilt them from
  the counts. We keep them: the neutrophil share is the paper's best single predictor. The rebuilt basophil
  share is 0 in 83.5% of rows and lost the paper's signal (single-variable ROC AUC 0.531 here, 0.606 in the
  paper); the other four shares are within 0.015 of the paper's. At low counts the rebuilt shares are coarse: 473
  rows have counts summing under 2 G/L, and 46 lymphocyte shares are exactly 100.
- Impossible values to missing (25): haematocrit 0 to 0.2% in 24 rows (3 Yes), whose haemoglobin and MCHC rule
  such a value out (MCHC normal, RBC missing in all 24), and one potassium of 36.62 mmol/L. The other extremes are kept as possible: white cell counts up to 604 G/L with
  lymphocytes up to 578 G/L (leukaemia), potassium 11 to 15 mmol/L in 3 rows (haemolysed samples), counts of 0.
- Missing values are tests not ordered or not reported; there are no sentinels. Which tests were ordered says
  something about the patient (missing indicators alone: logistic regression ROC AUC 0.609, 5 folds; glucose
  missing in 29.5% of No and 18.1% of Yes, sodium in 9.2% and 3.1%). The ordering is part of the request and
  known at the prediction point, so it is kept as missing values, not recorded differently by class.
- No duplicate rows; no two patients share all 51 predictors.
- One row per patient; the paper counts patients, not culture episodes, and does not say which request of a
  patient with several gives the laboratory values, nor whether the label covers every culture of the stay.
  An unverified label definition is a known gap, so the fit is approximate; it goes back to direct if the
  owner confirms the index request and its culture.
- The number format scores ROC AUC 0.617 alone (leak probe 17), from the eosinophil count and share: a value
  of 0, written without decimals, is the value itself (eosinopenia goes with bacteremia, single-feature ROC
  AUC 0.62), not a recording difference. Every other column has the same mix of formats in both classes.
- Metric: ROC AUC, the paper's. It compares its classifiers by the area under the ROC curve (DeLong,
  Hanley-McNeil and paired t-tests over cross-validation folds; Methods, "Statistical Analysis") and reports
  it for every model (MET-5). Its low-risk cut-off is fit per model to a 1% post-test probability on the
  derivation folds, an operating point rather than a fixed threshold, so no threshold metric is declared
  (MET-6).

## Splits

Expanding-window temporal splits: 5 test window(s) of 1457 rows, walking back from the newest data, newest first; train is all earlier data up to a gap of 60 rows. The test windows by `id_rank`, as listed: 13235 to 14691 (1,457 test, 13,174 train rows); 11778 to 13234 (1,457 test, 11,717 train rows); 10321 to 11777 (1,457 test, 10,260 train rows); 8864 to 10320 (1,457 test, 8,803 train rows); 7407 to 8863 (1,457 test, 7,346 train rows).

Five test windows of 1,457 patients over the newest half of the ID rank, newest first, each trained on every
earlier patient up to 60 rows before the window (CC 2026-12-01, Andrej: five windows on the ID rank, the ID
order taken as time):

| Test window (ID rank) | Train rows (share) | Test rows | Yes |
|---|---|---|---|
| 13,235-14,691 | 13,174 (89.7%) | 1,457 | 150 |
| 11,778-13,234 | 11,717 (79.8%) | 1,457 | 98 |
| 10,321-11,777 | 10,260 (69.8%) | 1,457 | 124 |
| 8,864-10,320 | 8,803 (59.9%) | 1,457 | 103 |
| 7,407-8,863 | 7,346 (50.0%) | 1,457 | 107 |

The tool scores later patients, and the paper validated on a later period (derived on January 2006 to July
2010, validated on August to December 2010, not public). The file has no dates; the ID order is taken as the
order of the requests, a judgement call checked against the paper's dated Table 2 (the curation notes give
the check, the evidence against it, and what would overturn it: row dates, or the owner's account of the IDs).
A window of 1,457 patients is about five and a half months at the file's 267 patients a month, close to the
paper's five-month validation period; the source names no refit cadence. The curator chose windows of 1,469
rows; with the gap the oldest of those trains on 49.6%, so they are 12 rows shorter, which the curator signed
off (CC 2026-12-01, Andrej: the horizon as implemented). Five windows against the nine an IID split would
get: the curator chose five, and the paper's five-month validation is the horizon that stops more. Gap: 60
rows, about one week, for the culture result, which arrives one to five days after the request; the rank has
no calendar, so the gap is an estimate. Measured: forward training with and without the gap differs by at
most 0.004 ROC AUC per window (mean 0.788 against 0.787). A urine culture (ed_uti_urine_culture_prediction)
ships without a gap: its result is final in 24 to 48 hours and its rows carry a calendar. The newest window
has 150 Yes of 1,457 (10.3%), mostly from its last fortieth (51 Yes of 367). The time key `id_rank` is the ID's rank, no
model input; the ID itself is dropped.

5 repeat(s) x 1 fold(s) with seed 4267; train 7,346 to 13,174 rows, test 1,457 rows. Prediction horizon: 1457 steps. Gap between train and test: 60 steps. The time column `id_rank` dates the label, which arrives after the prediction point: it orders and splits the rows, so every training label was known at its window's start, and is no model input (`feature_columns(container)` leaves it out).

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 13174 | 1457 | 1 | 13174 | 13235 | 14691 |
| 1 | 0 | 11717 | 1457 | 1 | 11717 | 11778 | 13234 |
| 2 | 0 | 10260 | 1457 | 1 | 10260 | 10321 | 11777 |
| 3 | 0 | 8803 | 1457 | 1 | 8803 | 8864 | 10320 |
| 4 | 0 | 7346 | 1457 | 1 | 7346 | 7407 | 8863 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows bacteremia_vienna`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 13235 - 14691 | 1457 | 0.897 | Yes 10.3% (about 150) | Yes 7.8% (about 1,028) | 0.05 | mean_corpuscular_volume_fl (0.05), mean_corpuscular_haemoglobin_pg (0.04), norm… | 0 |
| 1 | 11778 - 13234 | 1457 | 0.798 | Yes 6.7% (about 98) | Yes 7.9% (about 928) | 0.083 | aptt_sec (0.08), mean_corpuscular_haemoglobin_concentration_g_dl (0.05), lipase… | 0 |
| 2 | 10321 - 11777 | 1457 | 0.698 | Yes 8.5% (about 124) | Yes 7.8% (about 805) | 0.134 | aptt_sec (0.13), lipase_u_l (0.07), mean_corpuscular_haemoglobin_concentration_… | 0 |
| 3 | 8864 - 10320 | 1457 | 0.599 | Yes 7.1% (about 103) | Yes 8.0% (about 700) | 0.109 | lipase_u_l (0.11), aptt_sec (0.05), alkaline_phosphatase_u_l (0.03) | 0 |
| 4 | 7407 - 8863 | 1457 | 0.5 | Yes 7.3% (about 107) | Yes 8.1% (about 593) | 0.177 | lipase_u_l (0.18), mean_corpuscular_haemoglobin_concentration_g_dl (0.08), mean… | 0 |

## Decisions

### 1. Differential shares rebuilt from the counts

The five shares sum to 100 on every complete row and equal each count over the sum of the five counts, so the owner rebuilt them; they are kept as features.

| rows with all five counts and shares | shares sum to 100 (within 1e-9) | median count / share x 100 against the sum of the counts |
|---|---|---|
| 13959 | 13959 | 1 |

### 2. ID order taken as time

Along the ID, the missing share of some tests drifts, while the bacteremia rate is steady by fifths (7.3% to 8.8%, p 0.17) but moves by tenths (6.7% to 10.3%, p 0.004); the drifts point the way the paper's dated Table 2 shifts from the derivation to the validation period, so the ID order is taken as the order of the requests (CC 2026-12-01, Andrej), a judgement call: the IDs are undocumented and no row has a date. Row dates or the owner's account of the IDs would overturn it. The split is five windows on the ID's rank.

| ID | ID range | bacteremia rate | pancreatic amylase missing | sodium missing | cholinesterase missing |
|---|---|---|---|---|---|
| ID fifth 1 | 1-10569 | 0.088 | 0.428 | 0.064 | 0.185 |
| ID fifth 2 | 10573-22559 | 0.073 | 0.44 | 0.081 | 0.18 |
| ID fifth 3 | 22560-34343 | 0.077 | 0.525 | 0.077 | 0.171 |
| ID fifth 4 | 34357-48731 | 0.078 | 0.501 | 0.1 | 0.16 |
| ID fifth 5 | 48732-62455 | 0.085 | 0.527 | 0.114 | 0.136 |

### 3. Missing tests kept as missing values

Tests not ordered at the request; the columns whose missingness alone gives a ROC AUC 0.02 or more away from 0.5.

| index | missing in No | missing in Yes | ROC AUC of missing alone |
|---|---|---|---|
| CK | 0.138 | 0.182 | 0.522 |
| GLU | 0.295 | 0.181 | 0.443 |
| LDH | 0.113 | 0.157 | 0.522 |
| PDW | 0.071 | 0.118 | 0.523 |
| SODIUM | 0.092 | 0.031 | 0.47 |

### 4. Impossible values set to missing

Haematocrit near 0 and one potassium of 36.62.

| index | rows | of them Yes |
|---|---|---|
| haematocrit below 1% | 24 | 3 |
| potassium above 20 mmol/L | 1 | 0 |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `task_label_time_gap`: The time key is the ID's rank, marked as dating the label so that it stays out of the features; it orders the culture requests, the prediction point, and the 60-row gap (about one week) stands for the culture result's one to five days after the request (Andrej, 2026-12-01).
- `splits_dimensions_off_protocol`: Five windows of 1,457 rows against the nine an IID split would get: the curator chose five windows on the ID rank, and the paper's five-month validation period is the horizon that stops more; each window trains on 50.0% to 89.7% of the rows (Andrej, 2026-12-01).

## Data checks

### Feature summary

<details>
<summary>Show the table (53 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| sex | category | 0 | 0 | 2 | male, female |
| bacteremia | category | 0 | 0 | 2 | No, Yes |
| pancreatic_amylase_u_l | float64 | 7114 | 48.42 | 280 | 13.0, 17.0, 21.0, 16.0, 14.0, 15.0, 18.0, 12.0, 19.0, 20.0 |
| triglycerides_mg_dl | float64 | 5061 | 34.45 | 538 | 83.0, 76.0, 91.0, 93.0, 90.0, 85.0, 88.0, 86.0, 87.0, 75.0 |
| cholesterol_mg_dl | float64 | 5045 | 34.34 | 339 | 123.0, 122.0, 147.0, 143.0, 150.0, 117.0, 148.0, 133.0, 135.0, 126.0 |
| glucose_mg_dl | float64 | 4192 | 28.53 | 389 | 98.0, 103.0, 101.0, 100.0, 99.0, 107.0, 104.0, 96.0, 109.0, 97.0 |
| amylase_u_l | float64 | 3913 | 26.64 | 488 | 37.0, 34.0, 33.0, 29.0, 42.0, 44.0, 38.0, 39.0, 27.0, 43.0 |
| lipase_u_l | float64 | 3699 | 25.18 | 444 | 13.0, 17.0, 10.0, 20.0, 19.0, 15.0, 12.0, 14.0, 16.0, 11.0 |
| uric_acid_mg_dl | float64 | 3061 | 20.84 | 169 | 4.2, 4.4, 4.1, 4.7, 4.3, 5.1, 4.8, 4.6, 5.2, 3.9 |
| fibrinogen_mg_dl | float64 | 2567 | 17.47 | 1084 | 691.0, 636.0, 595.0, 659.0, 425.0, 666.0, 594.0, 683.0, 489.0, 643.0 |
| aptt_sec | float64 | 2549 | 17.35 | 631 | 35.0, 36.1, 37.1, 36.0, 36.5, 34.9, 36.6, 36.7, 35.9, 37.0 |
| normotest_pct | float64 | 2467 | 16.79 | 149 | 81.0, 89.0, 76.0, 75.0, 91.0, 79.0, 84.0, 80.0, 73.0, 93.0 |
| cholinesterase_ku_l | float64 | 2447 | 16.66 | 997 | 3.79, 3.81, 3.9, 5.09, 4.7, 5.79, 4.1, 3.8, 4.99, 3.2 |
| creatine_kinase_u_l | float64 | 2080 | 14.16 | 1506 | 31.0, 37.0, 42.0, 25.0, 38.0, 36.0, 33.0, 35.0, 21.0, 40.0 |
| potassium_mmol_l | float64 | 2009 | 13.68 | 407 | 3.9, 4.0, 3.8, 4.1, 3.7, 4.2, 4.3, 3.91, 4.01, 3.6 |
| magnesium_mmol_l | float64 | 1869 | 12.72 | 146 | 0.8, 0.79, 0.83, 0.82, 0.81, 0.77, 0.78, 0.84, 0.85, 0.76 |
| ldh_u_l | float64 | 1714 | 11.67 | 1137 | 188.0, 192.0, 206.0, 218.0, 190.0, 170.0, 176.0, 198.0, 201.0, 200.0 |
| albumin_g_l | float64 | 1676 | 11.41 | 401 | 36.5, 29.8, 31.4, 34.3, 34.7, 35.3, 28.9, 33.4, 35.5, 29.7 |
| total_protein_g_l | float64 | 1583 | 10.78 | 649 | 70.5, 70.3, 69.1, 71.3, 64.3, 68.1, 74.4, 70.0, 72.9, 73.6 |
| bilirubin_mg_dl | float64 | 1441 | 9.81 | 885 | 0.59, 0.58, 0.57, 0.53, 0.47, 0.45, 0.43, 0.54, 0.5, 0.6 |
| alkaline_phosphatase_u_l | float64 | 1400 | 9.53 | 672 | 64.0, 72.0, 65.0, 60.0, 63.0, 70.0, 74.0, 77.0, 71.0, 73.0 |
| sodium_mmol_l | float64 | 1282 | 8.73 | 58 | 138.0, 139.0, 137.0, 136.0, 140.0, 135.0, 141.0, 134.0, 133.0, 142.0 |
| calcium_mmol_l | float64 | 1276 | 8.69 | 185 | 2.3, 2.21, 2.26, 2.25, 2.27, 2.17, 2.2, 2.14, 2.32, 2.22 |
| ggt_u_l | float64 | 1262 | 8.59 | 858 | 17.0, 21.0, 20.0, 19.0, 16.0, 23.0, 15.0, 22.0, 14.0, 26.0 |
| phosphate_mmol_l | float64 | 1242 | 8.45 | 306 | 0.94, 1.01, 0.96, 1.03, 0.93, 0.9, 0.98, 0.97, 0.86, 1.05 |
| asat_u_l | float64 | 1154 | 7.86 | 650 | 22.0, 20.0, 21.0, 18.0, 23.0, 24.0, 19.0, 26.0, 25.0, 27.0 |
| platelet_distribution_width_pct | float64 | 1102 | 7.5 | 167 | 11.4, 11.5, 10.8, 11.6, 11.0, 11.8, 11.7, 10.9, 11.9, 12.2 |
| alat_u_l | float64 | 987 | 6.72 | 578 | 17.0, 14.0, 18.0, 16.0, 13.0, 19.0, 15.0, 20.0, 12.0, 22.0 |
| basophils_pct | float64 | 732 | 4.98 | 419 | 0.0, 0.9901, 1.1236, 1.3889, 1.3699, 0.9009, 1.2346, 0.9804, 1.4085, 1.2987 |
| eosinophils_pct | float64 | 732 | 4.98 | 927 | 0.0, 2.7027, 1.4706, 2.0, 1.6129, 1.8182, 1.5873, 1.4286, 1.3889, 1.4085 |
| lymphocytes_pct | float64 | 732 | 4.98 | 3121 | 14.2857, 16.6667, 0.0, 12.5, 20.0, 25.0, 10.0, 11.1111, 9.0909, 33.3333 |
| monocytes_pct | float64 | 732 | 4.98 | 2334 | 0.0, 9.0909, 10.0, 8.3333, 11.1111, 7.6923, 12.5, 7.1429, 6.6667, 6.25 |
| neutrophils_pct | float64 | 732 | 4.98 | 3850 | 66.6667, 75.0, 0.0, 80.0, 83.3333, 85.7143, 71.4286, 50.0, 77.7778, 72.7273 |
| neutrophils_g_l | float64 | 728 | 4.96 | 374 | 5.4, 5.1, 5.3, 6.5, 4.3, 6.3, 4.5, 6.0, 7.1, 4.9 |
| mean_platelet_volume_fl | float64 | 702 | 4.78 | 71 | 10.0, 10.1, 10.2, 10.3, 9.9, 9.8, 9.6, 10.6, 9.7, 10.5 |
| red_blood_cells_t_l | float64 | 461 | 3.14 | 65 | 4.1, 3.7, 3.8, 3.9, 4.0, 3.5, 4.2, 4.3, 3.4, 4.4 |
| white_blood_cells_g_l | float64 | 462 | 3.14 | 2710 | 8.1, 8.3, 7.7, 10.4, 11.7, 7.65, 6.78, 9.1, 6.99, 7.36 |
| lymphocytes_g_l | float64 | 262 | 1.78 | 114 | 0.8, 0.9, 0.7, 0.6, 1.0, 1.1, 1.2, 0.5, 0.4, 1.3 |
| monocytes_g_l | float64 | 246 | 1.67 | 67 | 0.6, 0.7, 0.5, 0.8, 0.9, 0.4, 1.0, 0.3, 1.1, 1.2 |
| blood_urea_nitrogen_mg_dl | float64 | 172 | 1.17 | 947 | 12.1, 10.9, 10.4, 12.9, 11.0, 11.9, 12.4, 12.5, 12.3, 9.8 |
| creatinine_mg_dl | float64 | 159 | 1.08 | 674 | 0.86, 0.88, 0.98, 0.87, 0.93, 0.83, 0.76, 0.85, 0.91, 0.89 |
| crp_mg_dl | float64 | 155 | 1.06 | 3328 | 0.05, 0.09, 0.04, 0.15, 0.06, 0.08, 0.11, 0.12, 0.14, 0.21 |
| basophils_g_l | float64 | 146 | 0.99 | 18 | 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7, 0.6, 0.9, 1.1 |
| eosinophils_g_l | float64 | 135 | 0.92 | 36 | 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9 |
| haematocrit_pct | float64 | 66 | 0.45 | 401 | 33.8, 33.0, 35.4, 31.2, 30.4, 33.7, 33.4, 31.5, 38.0, 32.4 |
| red_cell_distribution_width_pct | float64 | 56 | 0.38 | 173 | 13.5, 13.3, 13.9, 13.2, 13.4, 14.4, 13.6, 12.8, 14.2, 13.1 |
| mean_corpuscular_volume_fl | float64 | 42 | 0.29 | 506 | 88.3, 87.2, 87.0, 87.7, 86.6, 88.5, 89.0, 86.1, 87.6, 90.1 |
| platelets_g_l | float64 | 42 | 0.29 | 718 | 204.0, 168.0, 194.0, 139.0, 169.0, 165.0, 218.0, 214.0, 198.0, 175.0 |
| mean_corpuscular_haemoglobin_pg | float64 | 42 | 0.29 | 232 | 29.6, 30.1, 30.0, 29.8, 29.9, 29.5, 29.7, 30.2, 29.2, 29.4 |
| mean_corpuscular_haemoglobin_concentration_g_dl | float64 | 42 | 0.29 | 124 | 33.7, 33.1, 33.2, 33.9, 33.3, 34.0, 33.6, 33.4, 33.0, 33.8 |
| haemoglobin_g_dl | float64 | 41 | 0.28 | 157 | 10.0, 10.5, 10.3, 11.2, 9.8, 10.4, 11.9, 11.4, 9.4, 10.1 |
| age | int64 | 0 | 0 | 85 | 66, 67, 68, 64, 65, 60, 63, 62, 61, 69 |
| id_rank | int64 | 0 | 0 | 14691 | 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 |

</details>

### Target distribution

| bacteremia | count | pct |
|---|---|---|
| No | 13511 | 91.97 |
| Yes | 1180 | 8.03 |

### Numeric features

<details>
<summary>Show the table (51 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| age | 14691 | 56.1681 | 18.152 | 16 | 101 |
| mean_corpuscular_volume_fl | 14649 | 88.3516 | 6.46433 | 51 | 128.7 |
| haemoglobin_g_dl | 14650 | 11.568 | 2.25077 | 3 | 21 |
| haematocrit_pct | 14625 | 34.5396 | 6.36465 | 9.7 | 66.6 |
| platelets_g_l | 14649 | 220.025 | 122.839 | 0 | 2092 |
| mean_corpuscular_haemoglobin_pg | 14649 | 29.5799 | 2.52551 | 14.9 | 47.4 |
| mean_corpuscular_haemoglobin_concentration_g_dl | 14649 | 33.4714 | 1.39658 | 23.7 | 43.5 |
| red_cell_distribution_width_pct | 14635 | 14.9974 | 2.28837 | 10.6 | 31.8 |
| mean_platelet_volume_fl | 13989 | 10.3818 | 1.00997 | 7.3 | 15 |
| lymphocytes_g_l | 14429 | 1.36578 | 7.45585 | 0 | 578.1 |
| monocytes_g_l | 14445 | 0.852738 | 0.651324 | 0 | 20.4 |
| eosinophils_g_l | 14556 | 0.114819 | 0.268836 | 0 | 15.8 |
| basophils_g_l | 14545 | 0.0172499 | 0.081186 | 0 | 6.5 |
| normotest_pct | 12224 | 83.2209 | 27.1538 | 4 | 152 |
| aptt_sec | 12142 | 40.0564 | 10.9666 | 21.4 | 176.1 |
| fibrinogen_mg_dl | 12124 | 547.365 | 208.128 | 55 | 1593 |
| sodium_mmol_l | 13409 | 137.211 | 4.73379 | 106 | 170 |
| potassium_mmol_l | 12682 | 4.00044 | 0.566564 | 1.92 | 14.6 |
| calcium_mmol_l | 13415 | 2.2138 | 0.202832 | 1.03 | 4.4 |
| phosphate_mmol_l | 13449 | 1.04769 | 0.396657 | 0.3 | 6.22 |
| magnesium_mmol_l | 12822 | 0.813601 | 0.15131 | 0.2 | 2.22 |
| creatinine_mg_dl | 14532 | 1.3293 | 1.16746 | 0.26 | 20.75 |
| blood_urea_nitrogen_mg_dl | 14519 | 22.6565 | 18.1102 | 2.5 | 184.8 |
| uric_acid_mg_dl | 11630 | 5.41255 | 2.45249 | 1.3 | 22.7 |
| bilirubin_mg_dl | 13250 | 1.40628 | 2.75102 | 0.11 | 51.77 |
| total_protein_g_l | 13108 | 64.9014 | 11.4601 | 29.9 | 120.9 |
| albumin_g_l | 13015 | 33.4246 | 7.44418 | 10 | 55.7 |
| amylase_u_l | 10778 | 90.8323 | 805.232 | 8 | 56146 |
| pancreatic_amylase_u_l | 7577 | 41.6583 | 448.01 | 1 | 38369 |
| lipase_u_l | 10992 | 63.8214 | 603.895 | 0 | 45991 |
| cholinesterase_ku_l | 12244 | 4.7904 | 2.10041 | 0.98 | 13.89 |
| alkaline_phosphatase_u_l | 13291 | 118.78 | 132.871 | 11 | 2995 |
| asat_u_l | 13537 | 86.8953 | 404.69 | 3 | 13991 |
| alat_u_l | 13704 | 67.6622 | 311.047 | 0 | 15059 |
| ggt_u_l | 13429 | 115.058 | 208.985 | 3 | 5171 |
| ldh_u_l | 12977 | 331.152 | 475.231 | 39 | 13906 |
| creatine_kinase_u_l | 12611 | 385.014 | 2241.21 | 8 | 98801 |
| glucose_mg_dl | 10499 | 126.406 | 56.9055 | 19 | 1403 |
| triglycerides_mg_dl | 9630 | 141.708 | 120.69 | 14 | 5440 |
| cholesterol_mg_dl | 9646 | 150.8 | 55.5091 | 25 | 1104 |
| crp_mg_dl | 14536 | 10.9159 | 9.58014 | 0 | 76.32 |
| basophils_pct | 13959 | 0.145046 | 0.585119 | 0 | 23.6559 |
| eosinophils_pct | 13959 | 1.29743 | 2.35631 | 0 | 73.4884 |
| lymphocytes_pct | 13959 | 14.6141 | 12.7353 | 0 | 100 |
| monocytes_pct | 13959 | 8.79255 | 5.81024 | 0 | 100 |
| neutrophils_g_l | 13963 | 8.36678 | 5.61469 | 0 | 83.8 |
| neutrophils_pct | 13959 | 75.1509 | 15.5295 | 0 | 100 |
| platelet_distribution_width_pct | 13589 | 12.2932 | 2.18943 | 6.6 | 25.3 |
| red_blood_cells_t_l | 14230 | 3.93573 | 0.774083 | 1 | 8.2 |
| white_blood_cells_g_l | 14229 | 11.2272 | 12.915 | 0 | 604.47 |
| id_rank | 14691 | 7346 | 4241.07 | 1 | 14691 |

</details>

### Categorical features

| column | rank | value | count | pct |
|---|---|---|---|---|
| bacteremia | 1 | No | 13511 | 91.97 |
| bacteremia | 2 | Yes | 1180 | 8.03 |
| sex | 1 | male | 8536 | 58.1 |
| sex | 2 | female | 6155 | 41.9 |

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
