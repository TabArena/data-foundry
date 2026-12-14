---
report_format: data-foundry-report-v2
unique_name: international_stroke_trial_outcome
container_format: 2
checksum: v2:2c529a1d8ae3699b98f40f933b2bfff17616bc59be2f6436a1ffc2694f4136f7
build:
  uuid: 01a272c1-2819-7e64-add9-a7083489399c
  checksum: v2:2c529a1d8ae3699b98f40f933b2bfff17616bc59be2f6436a1ffc2694f4136f7
  built_at: '2026-12-14T04:13:11+00:00'
  path: international_stroke_trial_outcome/01a272c1-2819-7e64-add9-a7083489399c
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
raw_files:
  IST_corrected.csv: a350aed2329bbcde23c05caaa96b9275b44b017adecc2fd02231d590454695d5
data:
  n_rows: 19285
  n_features: 27
  dtypes:
    category: 21
    datetime64[ns]: 1
    float64: 2
    int64: 5
  n_test_dataset_rows: null
task:
  target: six_month_outcome
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: six_month_outcome
  time_on: null
  group_on: hospital
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 464
    test_groups_per_fold:
      min: 147
      max: 164
splits:
  n_repeats: 3
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: null
  n_train:
    min: 12147
    max: 13563
  n_test:
    min: 5722
    max: 7138
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - meta_time_present_unused
  accepted: {}
decisions:
- Infarct on CT is unknown without a CT
---

# international_stroke_trial_outcome

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `six_month_outcome`, scored with `log_loss` on grouped splits by `hospital`. 19,285 rows and 27 features. Source: Other (2011).

Built as `01a272c1-2819-7e64-add9-a7083489399c` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Six months after a clinically suspected acute stroke, will a patient be dead, dependent on others or independent, judged from the randomisation form at a hospital the model has not seen?

**Use case.** At admission, once the stroke physician has examined the patient and graded consciousness (the randomisation program computes the stroke subtype from the form), a model refines the six-month prognosis for patients at hospitals outside the trial, to inform the family, plan rehabilitation and discharge, or select patients for a trial.

**One row.** One of 19,285 patients with a suspected ischaemic stroke and no clear indication for or against the trial drugs, randomised within 48 hours of onset in the International Stroke Trial (IST-1), 1991-1996, at 464 hospitals in 36 countries; 150 patients with no six-month outcome are left out.

**Predicted.** The six-month outcome from a blinded follow-up, a postal questionnaire answered by the patient (a telephone interview in Italy): dead (22%), dependent on others for daily activities (41%) or independent (37%). Dependency is the patient's own answer and its share varies by country (dead, dependent, independent: UK 27/52/21%, Poland 30/24/47%, Sweden 12/29/58%).

**Known at prediction time.** Age, sex, hours since onset, symptoms on waking, consciousness, eight neurological deficits, the Oxfordshire stroke subtype, blood pressure, atrial fibrillation, prior aspirin or heparin, whether a CT was done and showed an infarct, the country, the month and local time, and the trial drugs allocated.

**What the test data stands for.** Whole hospitals are held out, so the test data stands for the patients of hospitals the model has never seen. Not tested: a later period at a known hospital, and a hospital in a country outside the trial (holding out whole countries scores log loss 0.89-0.93 against 0.867, depending on where the UK falls).

**Our changes to the source.** We keep only the randomisation form, drop the 150 patients without an outcome, and record the infarct on CT as unknown for the 6,373 patients who had no CT before randomisation.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are the randomisation form, as at admission; the trial enrolled only patients with no clear indication for, or contraindication to, aspirin or heparin; care predates thrombolysis and thrombectomy; the form lacks pre-stroke dependency and a severity score; dependency is self-reported and varies by country. `country` (0.02 log loss, 84% on dependency, two thirds of the lead over a simple clinical model) may partly encode that: accepted.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/international_stroke_trial_outcome.md`](../../../../curation/records/international_stroke_trial_outcome.md)
- The original source: <https://doi.org/10.1186/1745-6215-12-101>
- A copy (Edinburgh DataShare, International Stroke Trial database (version 2)): <https://doi.org/10.7488/ds/104>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/international_stroke_trial_outcome/`. To get them:

```text
Edinburgh DataShare (https://doi.org/10.7488/ds/104; the item https://datashare.ed.ac.uk/handle/10283/124) answers automated requests with HTTP 403. Fetch the files in a browser from the item page, or from the Internet Archive's copies of the same URLs (snapshot of 2024-08-22; checked to give the same checksums on 2026-11-30):

mkdir -p local-data-warehouse/international_stroke_trial_outcome && cd local-data-warehouse/international_stroke_trial_outcome
B=https://web.archive.org/web/20240822003411id_/https://datashare.ed.ac.uk/bitstream/handle/10283/124
wget -O IST_corrected.csv "$B/IST_corrected.csv?sequence=5&isAllowed=y"
wget -O IST_variables.csv "$B/IST_variables.csv?sequence=9&isAllowed=y"
wget -O license_text "$B/license_text?sequence=12&isAllowed=y"
sha256sum -c <<EOF
a350aed2329bbcde23c05caaa96b9275b44b017adecc2fd02231d590454695d5  IST_corrected.csv
bab564a5e44328d4c8c1cce534d029366d2847c79548d8a5de5f00f2d1bbcf8c  IST_variables.csv
48d327284f2e0eb65312be37199ca20695eae409777e9aca99156ec309959626  license_text
EOF
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `IST_corrected.csv` | Edinburgh DataShare, International Stroke Trial database (version 2) | 4,798,288 |  | `a350aed2329bbcde` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/international_stroke_trial_outcome   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/international_stroke_trial_outcome   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1186/1745-6215-12-101 |
| year | 2011 |
| domain | medical & healthcare |
| license | CC BY (the article, per Europe PMC at screening; not re-read) |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | sandercock2011ist |
| copy: Edinburgh DataShare, International Stroke Trial database (version 2) | Other (2011): https://doi.org/10.7488/ds/104; license: ODC-By (Open Data Commons Attribution License) |
| rows x columns | 19,285 x 29 |
| task.target | six_month_outcome |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | grouped_non_iid |
| task.stratify_on | six_month_outcome |
| task.group_on | hospital |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | The data paper (Sandercock et al. 2011) offers the data for planning trials and sample-size calculations and names no prediction metric; the trial report (Lancet 1997) compared the share dead or dependent between the treatment arms, not a prognosis; the DataShare page and the codebook name none. The three-class outcome is scored with the multiclass fallback (MET-1, MET-8). |

<details>
<summary>Feature types: 18 categorical, 3 ordinal, 0 string, 1 datetime</summary>

- categorical (18): `sex`, `stroke_subtype`, `country`, `symptoms_on_waking`, `atrial_fibrillation`, `ct_before_randomisation`, `infarct_visible_on_ct`, `heparin_within_24h`, `aspirin_within_3d`, `trial_aspirin`, `deficit_face`, `deficit_arm_hand`, `deficit_leg_foot`, `deficit_dysphasia`, `deficit_hemianopia`, `deficit_visuospatial`, `deficit_brainstem_cerebellar`, `deficit_other`
- ordinal (3): `conscious_level (unconscious < drowsy < fully alert)`, `trial_heparin (none < low dose < medium dose)`, `six_month_outcome (dead < dependent < independent)`
- string (0): none
- datetime (1): `randomisation_month (%Y-%m)`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{sandercock2011ist,
  title = {The International Stroke Trial database},
  author = {Sandercock, Peter A. G. and Niewada, Maciej and Cz{\l}onkowska, Anna and {International Stroke Trial Collaborative Group}},
  journal = {Trials},
  volume = {12},
  pages = {101},
  year = {2011},
  doi = {10.1186/1745-6215-12-101}
}
```

</details>

## Sample rows

The first 5 of 19,285 rows of the final frame (random rows: the frame is shuffled); 12 of 29 columns, the target first. Cells are cut at 40 characters.

| six_month_outcome | hospital | hours_since_onset | conscious_level | sex | age | symptoms_on_waking | atrial_fibrillation | ct_before_randomisation | infarct_visible_on_ct | heparin_within_24h | aspirin_within_3d |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dependent | 143 | 15 | fully alert | male | 67 | no | no | no | nan | no | no |
| dead | 113 | 11 | drowsy | female | 78 | yes | no | yes | yes | yes | no |
| independent | 37 | 23 | fully alert | male | 68 | no | no | no | nan | no | no |
| dependent | 366 | 16 | fully alert | male | 68 | no | no | yes | no | no | no |
| dependent | 2 | 23 | fully alert | female | 88 | no | yes | yes | yes | no | no |

## Curation notes

We start with IST_corrected.csv (version 2, the corrected file; 19,435 patients x 112 columns) of the International Stroke Trial database on Edinburgh DataShare, documented by Sandercock et al. (Trials 12:101, 2011; erratum Trials 13:24, 2012), with the codebook IST_variables.csv.

- Prediction point: the randomisation form, completed by the physician at entry within 48 hours of onset (`hours_since_onset` 1 to 48), after the examination, the consciousness grading, the Oxfordshire classification and any CT, with the trial drugs allocated by the randomisation itself. Everything later is left out: the 14-day/discharge form (treatments given, final diagnosis, recurrent strokes, discharge, death; DASP14 to DDEADX), the 6-month follow-up (FDEAD to FOAC), the derived outcome indicators (DIED, TD, SET14D, ID14, DEAD1-8, H14 to NCB14), compliance (NCCODE, CMPLASP, CMPLHEP) and the form dates (FU1_RECD, FU2_DONE, FU1_COMP).
- EXPDD, EXPD6 and EXPD14 are the trial's predicted probabilities of death or dependence at six months, death at six months and death at 14 days, from a model the codebook does not describe (possibly fit on these outcomes, LEAK-27); left out. EXPDD is the trial's own baseline formula: dead-or-dependent ROC AUC 0.788 against 0.816 for LightGBM on the hospital folds.
- Release files: the original version of the data (IST_data, with errors in the event dates that the erratum describes) is superseded by the corrected file; the tab-delimited copy repeats it; the papers, the protocol and the commentary are documentation. Only IST_corrected.csv is read.
- Target: OCCODE ("Six month outcome (1-dead/2-dependent/3-not recovered/4-recovered/8 or 9 - missing status"); the file has 0 (97 patients) and 9 (53) for a missing status, and those 150 are dropped. Three ordered classes (curator's decision, 2026-11-30): dead, dependent, and independent, which merges OCCODE 3 (not recovered) and 4 (recovered); dead or dependent is the trial's primary outcome, and the three classes are that outcome with death split out (Sandercock et al. 2011), roughly the modified Rankin bands 6, 3-5 and 0-2. The outcome code is built from two yes/no answers of the follow-up form besides death: dependent (FDENNIS) takes precedence, and an independent patient is not recovered or recovered by the recovery answer (FRECOVER). The recovery answer barely follows the patient's data (LightGBM 1.1% better than its shares, hospital folds) and the country explains more than everything else, so that boundary records how each country answered rather than how the patient fared; this measurement supports the merge. The dependency answer follows the patient's data (17.8% better than its shares), and the country adds a fifth of that gain, which may be care, case mix or answering habit; accepted, as most of the signal is the patient's (approximate fit). Three-class shares 22%, 41% and 37%. Worth benchmarking (TP-4): LightGBM log loss 0.867 under the hospital folds against 0.965 for the outcome shares of each subtype and consciousness level (LightGBM's loss 10-12% below the rates', 9 of 9 folds) and 1.067 for the class shares. Collected six months after randomisation by a postal questionnaire to the patient, in Italy by a telephone interview, blinded to the treatment (Sandercock et al. 2011 and the trial report, Lancet 1997, per the screening; not re-read). OCCODE 2 includes 128 patients whom the follow-up form records as dead (FDEAD Y), whose death "is not necessarily within 6 months"; the source's code is kept; with 29 whose dependency answer is unknown (FDENNIS U), 157 dependent labels (0.8%) are the source's imputation; the 128 died on days 184-567; OCCODE 2 also holds 421 patients whose follow-up form says recovered (FRECOVER Y), as dependence takes precedence. Only death means the same in every country: dependency is the patient's own postal answer, and its share varies by country (dead, dependent, independent: UK 27/52/21%, Poland 30/24/47%, Sweden 12/29/58%); the corrected file has no column for the follow-up method (FMETHOD is in the codebook only). Under the hospital split the country is worth about 0.02 log loss (three classes: 0.867 with it, 0.889 without; tuned 0.8628 against 0.8840, worse without on 9 of 9 splits), which may partly encode how the outcome was assessed: about 84% of its worth sits on the dependency boundary (0.0170 on dependent against independent, 0.0033 on dead against alive), it makes up about 0.020 of the 0.032 lead over a 10-input logistic regression (age, consciousness, 8 deficits), it may partly encode each country's follow-up and answering habit, and its worth differs by method, from 0.009 (kNN) to 0.023 (MLP), swapping the MLP and the random forest in a six-family test. It stays (curator's decision, 2026-11-30, confirmed 2026-12-01), as a new hospital's country is known, and without it the other inputs name a patient's country no better than the largest country does (33.1-34.5% against 32.4%).
- `infarct_visible_on_ct` (RVISINF, "Infarct visible on CT (Y/N)") is N for 6,410 of the file's 6,411 patients without a CT before randomisation (6,373 of them with an outcome), so its N mixed "no infarct seen" with "not scanned"; it is made missing where `ct_before_randomisation` is no (the one such patient with Y, a contradiction, too). `ct_before_randomisation` stays a feature.
- Pilot phase: the first 984 patients (January 1991 to March 1993) were entered on the pilot form, which had no atrial fibrillation and no prior aspirin ("not coded for pilot phase"), and for 344 of them no prior heparin; these stay missing. The pilot coded the medium heparin dose as H ("M is coded as H=high in pilot"), merged into the medium dose.
- `local_hour` and `local_minute` (HOURLOCAL, MINLOCAL, the local time of randomisation) are 99 for 348 patients: missing. `local_weekday` (DAYLOCAL, "Estimate of local day of week (assuming RDATE is Oxford)") is coded 1 to 7 and the codebook does not name the days; the counts (1,751 and 2,050 for 1 and 7 against 2,943 to 3,314 for the others) suggest 1 is Sunday. It is a cycle, so it stays numeric. The local hour, minute and weekday are trial artefacts with no prognostic meaning (dropping them lowered log loss by 0.0006 on the three classes, within noise); they stay, as known at the prediction point.
- `randomisation_month` (RDATE, year and month) is written with Polish month abbreviations in the file's cp1250 encoding ("paź-95") and parsed to the month. It is known at the prediction point and stays a feature.
- `hospital` (HOSPNUM, 466 hospitals in the file, 464 with an outcome) is the group column, never a feature; the numbers follow roughly the order in which hospitals joined (rank correlation with a hospital's first month 0.91). `country` (36) stays a feature, as a new hospital's country is known; CNTRYNUM, its numeric code, is left out.
- The deficits (RDEF1-8) keep "can't assess" (C) as a level of its own. The Oxfordshire subtype is computed by the randomisation program from the deficits and consciousness, not written by the physician: of the 18,660 patients who share their deficits and consciousness with another patient, no such group holds two subtypes, and a gradient-boosted model predicts the subtype from them at 98.7% accuracy (every LACS patient is fully alert, every TACS has two or three of the face, arm and leg deficits). It stays: not an exact copy, and dropping it changed log loss by +0.0002 on the three classes.
- The allocated trial drugs (`trial_aspirin`, `trial_heparin`) are set by the randomisation and known at the prediction point; kept, a trial allocation with no counterpart outside the trial; dropping both changes log loss by +0.0002. The trial found small effects on this outcome (Lancet 1997).
- No duplicate rows; one pair of patients shares every randomisation value except the hospital, the month and the local hour, minute and weekday.
- Codes get the codebook's words (CLEAN-12): Y/N flags yes/no; consciousness fully alert, drowsy, unconscious (ordered); the subtype keeps the Oxfordshire abbreviations (TACS, PACS, POCS, LACS; OTH as other); heparin none, low dose, medium dose (ordered).
- Dated care (`Outdated`, a note): the patients were treated before thrombolysis (14 of them got it) and thrombectomy, and the form has no NIHSS; today's prognosis would add these. The task, a prognosis at admission, is still made.
- Time basis: UnseenGroup: the prognosis is made at hospitals the trial did not include, so whole hospitals are held out (464 hospitals, 1 to 524 patients each). The rows carry the month of randomisation (January 1991 to May 1996), and the use case also meets later patients, but the step from 1990s care to today's is not one a window inside 1991-1996 can test, so the split does not weigh the dates (the month is worth 0.0004 log loss, and the independent share drifts from 33% in 1993 to 41% in 1996). Not tested: a later period at a known hospital, and a hospital in a country outside the trial: only 1-5% (2.4% on average) of a fold's test rows come from a country absent from its training rows, and holding out whole countries scores log loss 0.89-0.93 against 0.867, depending on where the UK falls (LightGBM, 3 repeats of 3 folds), so the score does not stand for a new country.

## Splits

Repeated 3-fold cross-validation keeping each group of `hospital` whole (shuffled group k-fold, a new draw per repeat), stratified on `six_month_outcome`: 3 repeat(s) x 3 folds, 9 splits, the repeats set by the 19,285 rows (SPLIT-33).

3 repeat(s) x 3 fold(s) with seed 4267; train 12,147 to 13,563 rows, test 5,722 to 7,138 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 13275 | 6010 |
| 0 | 1 | 13076 | 6209 |
| 0 | 2 | 12219 | 7066 |
| 1 | 0 | 13007 | 6278 |
| 1 | 1 | 13416 | 5869 |
| 1 | 2 | 12147 | 7138 |
| 2 | 0 | 12706 | 6579 |
| 2 | 1 | 13563 | 5722 |
| 2 | 2 | 12301 | 6984 |

## Group structure

One group is a hospital that randomised patients into IST-1 (464 hospitals with an outcome, in 36 countries, 1 to 524 patients each; each hospital lies in one country). A six-month prognosis at admission is made at hospitals that were not in the trial, whose case mix and care differ, so whole hospitals are held out and the model is not told the hospital; the inputs are the baseline form ("the least biased assessment of the patient characteristics is that recorded at baseline, before randomisation", Sandercock et al. 2011). Each patient is one prediction.

| field | value |
|---|---|
| group column | `hospital` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 464 |
| rows per group (min / median / max) | 1 / 23.0 / 524 |
| largest group | 2.7% of the rows |
| test groups per fold | 147 to 164 |
| groups of two or more rows with a single label | 3.1% |
| nearest neighbour in the same group | 1.3% of the rows (chance: 0.6%) |
| label variance explained by the group | 0.09 (shuffled groups: 0.03) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Decisions

### 1. Infarct on CT is unknown without a CT

The codebook codes RVISINF Y/N only, and the patients without a CT before randomisation (RCT N) are N but one, so N meant both 'no infarct seen' and 'not scanned'. It is made missing for them; whether a CT was done stays its own feature.

| RCT | N | Y |
|---|---|---|
| N | 6410 | 1 |
| Y | 6610 | 6414 |

## Bundle checks

0 error(s), 0 warning(s), 1 info (29 checks run, plus the dataset's own checks).

- **info** `meta_time_present_unused`: Date columns ['randomisation_month'] are in the data, and the split is not temporal. (hint: Information for the split (SPLIT-32): the data carries dates.)

## Data checks

### Feature summary

<details>
<summary>Show the table (29 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| infarct_visible_on_ct | category | 6373 | 33.05 | 2 | no, yes |
| atrial_fibrillation | category | 981 | 5.09 | 2 | no, yes |
| aspirin_within_3d | category | 981 | 5.09 | 2 | no, yes |
| heparin_within_24h | category | 342 | 1.77 | 2 | no, yes |
| conscious_level | category | 0 | 0 | 3 | fully alert, drowsy, unconscious |
| sex | category | 0 | 0 | 2 | male, female |
| symptoms_on_waking | category | 0 | 0 | 2 | no, yes |
| ct_before_randomisation | category | 0 | 0 | 2 | yes, no |
| deficit_face | category | 0 | 0 | 3 | yes, no, can't assess |
| deficit_arm_hand | category | 0 | 0 | 3 | yes, no, can't assess |
| deficit_leg_foot | category | 0 | 0 | 3 | yes, no, can't assess |
| deficit_dysphasia | category | 0 | 0 | 3 | no, yes, can't assess |
| deficit_hemianopia | category | 0 | 0 | 3 | no, can't assess, yes |
| deficit_visuospatial | category | 0 | 0 | 3 | no, can't assess, yes |
| deficit_brainstem_cerebellar | category | 0 | 0 | 3 | no, yes, can't assess |
| deficit_other | category | 0 | 0 | 3 | no, can't assess, yes |
| stroke_subtype | category | 0 | 0 | 5 | PACS, LACS, TACS, POCS, other |
| trial_aspirin | category | 0 | 0 | 2 | no, yes |
| trial_heparin | category | 0 | 0 | 3 | none, medium dose, low dose |
| country | category | 0 | 0 | 36 | UK, ITAL, SWIT, POLA, NETH, SWED, AUSL, NORW, ARGE, CZEC |
| six_month_outcome | category | 0 | 0 | 3 | dependent, independent, dead |
| randomisation_month | datetime64\[ns\] | 0 | 0 | 65 | 1995-11-01 00:00:00, 1995-10-01 00:00:00, 1995-12-01 00:00:00, 1996-01-01 00:00… |
| local_hour | float64 | 346 | 1.79 | 24 | 16.0, 12.0, 15.0, 17.0, 11.0, 14.0, 10.0, 13.0, 18.0, 9.0 |
| local_minute | float64 | 346 | 1.79 | 60 | 34.0, 31.0, 21.0, 36.0, 25.0, 40.0, 35.0, 39.0, 32.0, 19.0 |
| hospital | int64 | 0 | 0 | 464 | 134, 39, 121, 1, 2, 6, 290, 10, 73, 344 |
| hours_since_onset | int64 | 0 | 0 | 48 | 24, 12, 6, 36, 8, 10, 4, 30, 5, 20 |
| age | int64 | 0 | 0 | 82 | 74, 75, 81, 73, 80, 76, 72, 79, 71, 82 |
| systolic_bp | int64 | 0 | 0 | 162 | 160, 150, 140, 170, 180, 130, 190, 200, 120, 210 |
| local_weekday | int64 | 0 | 0 | 7 | 6, 4, 5, 2, 3, 7, 1 |

</details>

### Target distribution

| six_month_outcome | count | pct |
|---|---|---|
| dependent | 7884 | 40.88 |
| independent | 7160 | 37.13 |
| dead | 4241 | 21.99 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| hospital | 19285 | 198.906 | 159.682 | 1 | 568 |
| hours_since_onset | 19285 | 20.1183 | 12.4739 | 1 | 48 |
| age | 19285 | 71.7511 | 11.5961 | 16 | 99 |
| systolic_bp | 19285 | 160.186 | 27.6079 | 70 | 295 |
| local_hour | 18939 | 14.0587 | 4.38999 | 0 | 23 |
| local_minute | 18939 | 29.6024 | 17.1804 | 0 | 59 |
| local_weekday | 19285 | 4.08286 | 1.84149 | 1 | 7 |

### Categorical features

<details>
<summary>Show the table (68 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| aspirin_within_3d | 1 | no | 14387 | 74.6 |
| aspirin_within_3d | 2 | yes | 3917 | 20.31 |
| aspirin_within_3d | 3 | &lt;NA> | 981 | 5.09 |
| atrial_fibrillation | 1 | no | 15151 | 78.56 |
| atrial_fibrillation | 2 | yes | 3153 | 16.35 |
| atrial_fibrillation | 3 | &lt;NA> | 981 | 5.09 |
| conscious_level | 1 | fully alert | 14809 | 76.79 |
| conscious_level | 2 | drowsy | 4217 | 21.87 |
| conscious_level | 3 | unconscious | 259 | 1.34 |
| country | 1 | UK | 6252 | 32.42 |
| country | 2 | ITAL | 3437 | 17.82 |
| country | 3 | SWIT | 1631 | 8.46 |
| country | 4 | POLA | 755 | 3.91 |
| country | 5 | NETH | 713 | 3.7 |
| ct_before_randomisation | 1 | yes | 12912 | 66.95 |
| ct_before_randomisation | 2 | no | 6373 | 33.05 |
| deficit_arm_hand | 1 | yes | 16509 | 85.61 |
| deficit_arm_hand | 2 | no | 2653 | 13.76 |
| deficit_arm_hand | 3 | can't assess | 123 | 0.64 |
| deficit_brainstem_cerebellar | 1 | no | 15575 | 80.76 |
| deficit_brainstem_cerebellar | 2 | yes | 2130 | 11.04 |
| deficit_brainstem_cerebellar | 3 | can't assess | 1580 | 8.19 |
| deficit_dysphasia | 1 | no | 10252 | 53.16 |
| deficit_dysphasia | 2 | yes | 8453 | 43.83 |
| deficit_dysphasia | 3 | can't assess | 580 | 3.01 |
| deficit_face | 1 | yes | 13984 | 72.51 |
| deficit_face | 2 | no | 5056 | 26.22 |
| deficit_face | 3 | can't assess | 245 | 1.27 |
| deficit_hemianopia | 1 | no | 12296 | 63.76 |
| deficit_hemianopia | 2 | can't assess | 3921 | 20.33 |
| deficit_hemianopia | 3 | yes | 3068 | 15.91 |
| deficit_leg_foot | 1 | yes | 14558 | 75.49 |
| deficit_leg_foot | 2 | no | 4472 | 23.19 |
| deficit_leg_foot | 3 | can't assess | 255 | 1.32 |
| deficit_other | 1 | no | 16827 | 87.25 |
| deficit_other | 2 | can't assess | 1245 | 6.46 |
| deficit_other | 3 | yes | 1213 | 6.29 |
| deficit_visuospatial | 1 | no | 12705 | 65.88 |
| deficit_visuospatial | 2 | can't assess | 3425 | 17.76 |
| deficit_visuospatial | 3 | yes | 3155 | 16.36 |
| heparin_within_24h | 1 | no | 18508 | 95.97 |
| heparin_within_24h | 2 | yes | 435 | 2.26 |
| heparin_within_24h | 3 | &lt;NA> | 342 | 1.77 |
| infarct_visible_on_ct | 1 | no | 6546 | 33.94 |
| infarct_visible_on_ct | 2 | &lt;NA> | 6373 | 33.05 |
| infarct_visible_on_ct | 3 | yes | 6366 | 33.01 |
| randomisation_month | 1 | 1995-11-01 00:00:00 | 667 | 3.46 |
| randomisation_month | 2 | 1995-10-01 00:00:00 | 642 | 3.33 |
| randomisation_month | 3 | 1995-12-01 00:00:00 | 592 | 3.07 |
| randomisation_month | 4 | 1996-01-01 00:00:00 | 589 | 3.05 |
| randomisation_month | 5 | 1996-02-01 00:00:00 | 579 | 3 |
| sex | 1 | male | 10319 | 53.51 |
| sex | 2 | female | 8966 | 46.49 |
| six_month_outcome | 1 | dependent | 7884 | 40.88 |
| six_month_outcome | 2 | independent | 7160 | 37.13 |
| six_month_outcome | 3 | dead | 4241 | 21.99 |
| stroke_subtype | 1 | PACS | 7792 | 40.4 |
| stroke_subtype | 2 | LACS | 4616 | 23.94 |
| stroke_subtype | 3 | TACS | 4604 | 23.87 |
| stroke_subtype | 4 | POCS | 2218 | 11.5 |

(8 more rows not shown)

</details>

## Build

| field | value |
|---|---|
| uuid | 01a272c1-2819-7e64-add9-a7083489399c |
| checksum | v2:2c529a1d8ae3699b98f40f933b2bfff17616bc59be2f6436a1ffc2694f4136f7 |
| built_at | 2026-12-14T04:13:11+00:00 |
| path | international_stroke_trial_outcome/01a272c1-2819-7e64-add9-a7083489399c |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
