---
report_format: data-foundry-report-v2
unique_name: nhamcs_ed_death_after_triage
container_format: 2
checksum: v2:6c0adfe4b39cf6dda085829a6528f550c32486cb94d776475a62c6723fd1d01e
build: null
build_stale: false
raw_files:
  ED2015-stata.zip: e6022e0811ccc4d9bb1196f60c9f467f8baa1032989822cc8ba24c693eec1184
  ED2016-stata.zip: 537832e04aaad5949f38bbb0492e45041ba5fbdc716b4a416cb55e79f327f655
  ED2018-stata.zip: 78cbde244c3ec6e1f9d41853b027df12a40ccac75a7fdb5ed3c45a865750f132
  ED2019-stata.zip: 1c62f4f240390b9f73bf32bce2b65ec662e98db13d81bfe5aaa5192a148aae9f
  ed2012-stata.zip: 0e5cf9b4445670620b3ffdff19ea450945da20c7eb48336832d73dd7c83b853e
  ed2013-stata.zip: bc27ea0345e7b7be2b9335f19dc33af23408c0633c24ab006fa43b6ab4007e2e
  ed2014-stata.zip: ea5d226415c5c9b8e10a8fd03fa44d99cba00345ef94004e4ec60058f58ad7e5
  ed2017-stata.zip: 1c2ef8fb29e24d6e7ce2c455c830e9fa994e335dba139df30ff11bbfdb6162a4
  ed2020-stata.zip: 1c9de2ddd3e3ada0fa1b9faafeac6471f5f27b4e614908636d4eaff511d93a1b
  ed2021-stata.zip: d1e33d8189077b6ad3271068f9765dd96c3affbfe628f2079611326968623e47
  ed2022-stata.zip: aa32e635ef9564b1c8e03cea16c87ec2ed02e9a928d22a257df18100a38ad683
data:
  n_rows: 112603
  n_features: 50
  dtypes:
    category: 38
    float64: 9
    int16: 2
    int64: 1
    int8: 1
  n_test_dataset_rows: null
task:
  target: died
  problem_type: binary_classification
  metric: log_loss
  metric_origin: context
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: died
  time_on: year
  time_unit: years
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 5
  n_folds: 1
  random_state: 4267
  time_horizon: 1
  time_horizon_unit: years
  time_gap: null
  time_gap_unit: null
  reason: 'Leaf L-ORDER.windows: a triage model is fitted on the visits seen so far
    and used on later visits; the survey

    year orders the visits. Each test window is one survey year, NHAMCS''s sampling
    round: each sampled hospital

    reports the visits of one 4-week period of the year, so a shorter window holds
    other hospitals and another

    season rather than later visits of the same ones, and a half-year window would
    hold 21-33 deaths (SPLIT-17).

    The month ships as an input and, with the year, orders the visits by month, but
    no window is cut shorter than

    the round. The length and the refit are an assumption, since the source is silent
    on how a deployed model is

    refitted (SPLIT-12): one window per annual round, refitted yearly. The target
    of SPLIT-33 is 9 splits; 5 are

    reached: the fifth window, 2018, trains on 49.996% of the rows (56,298 of 112,603),
    under the half-the-data

    floor by 4 rows, by the curator''s exception (Andrej, 2026-11-30), so that two
    windows test the years before

    the pandemic; a sixth, 2017, would train on 39.5%. Half-year windows were weighed
    and declined (Andrej,

    2026-11-30): a window keeps one whole survey year, enough deaths, and a year''s
    sample together. The five

    windows test 2018 and 2019, the last years before the pandemic, and the three
    pandemic years 2020-2022, in which

    the death rate rises from 0.3% to 0.5-0.6%. No gap: the label is

    known at the department or hospital discharge, days to weeks after the visit,
    against windows of a year; this

    assumes the department trains on its own records, while a model built from the
    public files would wait for

    NCHS''s release, about two years (not checked). Hospital codes are re-drawn every
    year, so a hospital may

    recur between training and test years under another code, as a deployed model
    meets the same departments

    again.'
  n_train:
    min: 56298
    max: 102658
  n_test:
    min: 9302
    max: 13734
bundle_checks:
  ok: true
  errors: []
  warnings:
  - dataset_pure_feature_value
  - task_time_on_few_unique
  - splits_dimensions_off_protocol
  infos:
  - dataset_duplicate_rows
  - splits_feature_rare_rate_shift
  accepted:
    splits_train_under_half: 'The curator''s exception (Andrej, 2026-11-30): the 2018
      window trains on 49.996% of the visits (56,298 of 112,603), 4 visits short of
      half; it is the second window before the pandemic, beside four on 62.2% to 91.2%.'
decisions: []
---

# nhamcs_ed_death_after_triage

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `died`, scored with `log_loss` on temporal splits by `year` (one step is a year). 112,603 rows and 50 features. Source: GOV Website (2016).

Not built yet. The current definition gives checksum `v2:6c0adfe4b39cf6dda085829a6528f550c32486cb94d776475a62c6723fd1d01e`.

## In brief

**Question.** Will a patient who has just been triaged in a US emergency department die in the department or later in the same hospital, judging from the triage nurse's level and the other triage-time items?

**Use case.** Once the triage nurse has assigned the patient's level (1 immediate to 5 nonurgent), a model reads the same triage-time items and refines the risk of dying, to flag patients the level under-calls for earlier assessment, as published triage models are compared against the ESI level (Raita et al. 2019).

**One row.** One visit to a US hospital emergency department sampled by the National Hospital Ambulatory Medical Care Survey in 2014-2022, with a triage level recorded; visits dead on arrival, admitted visits whose hospital discharge status is unknown and visits transferred to another hospital are left out.

**Predicted.** Whether the patient died in the emergency department or in this hospital: in the department, or, when admitted to this hospital, before discharge from it. Patients transferred to another hospital, whose later death is not recorded, are left out.

**Known at prediction time.** The triage level, the first vital signs and pain score, up to five reasons for the visit in the patient's words, age, sex, race and ethnicity, residence, expected payer, arrival by ambulance and from another hospital, a visit to this department in the last 72 hours, chronic conditions, and the month, weekday and hour of arrival.

**What the test data stands for.** Whole survey years are held out, each tested on a model trained on the years before it, so the test visits stand for later visits to the departments the survey samples.

**Our changes to the source.** We keep only visits with a triage level (levels 1-5): visits from departments without nursing triage, with no triage for the visit, or with the level unknown or blank leave the task. Every item recorded after triage is left out.

> **Use case fit: approximate (a stand-in with a known gap).** The inputs are what the triage desk holds, and the level is the nurse's own estimate. The target is death in the ED or in this hospital, not death in general: the 3,128 visits transferred to another or a psychiatric hospital are left out, and patients discharged home, and their later deaths are not seen. Children and adults are pooled.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/nhamcs_ed_death_after_triage.md`](../../../../curation/records/nhamcs_ed_death_after_triage.md)
- The original source: <https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/stata/>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/nhamcs_ed_death_after_triage/`. To get them:

```text
We download CDC's Stata version of the NHAMCS emergency department file for each survey year 2014-2022 (nine
zip files, 25 MB), with the 2022 readme (the data use restrictions) and codebook. The SHA-256 of each file as
downloaded on 2026-11-30:

ea5d226415c5c9b8e10a8fd03fa44d99cba00345ef94004e4ec60058f58ad7e5  ed2014-stata.zip
e6022e0811ccc4d9bb1196f60c9f467f8baa1032989822cc8ba24c693eec1184  ED2015-stata.zip
537832e04aaad5949f38bbb0492e45041ba5fbdc716b4a416cb55e79f327f655  ED2016-stata.zip
1c2ef8fb29e24d6e7ce2c455c830e9fa994e335dba139df30ff11bbfdb6162a4  ed2017-stata.zip
78cbde244c3ec6e1f9d41853b027df12a40ccac75a7fdb5ed3c45a865750f132  ED2018-stata.zip
1c62f4f240390b9f73bf32bce2b65ec662e98db13d81bfe5aaa5192a148aae9f  ED2019-stata.zip
1c9de2ddd3e3ada0fa1b9faafeac6471f5f27b4e614908636d4eaff511d93a1b  ed2020-stata.zip
d1e33d8189077b6ad3271068f9765dd96c3affbfe628f2079611326968623e47  ed2021-stata.zip
aa32e635ef9564b1c8e03cea16c87ec2ed02e9a928d22a257df18100a38ad683  ed2022-stata.zip
5cc1269b3dd4b8aa77cfac6e5c7d22da442956cc2032739743a4067aa2b1d7cc  readme2022.txt

mkdir -p local-data-warehouse/nhamcs_ed_death_after_triage && cd local-data-warehouse/nhamcs_ed_death_after_triage
B=https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS
for f in ed2014 ED2015 ED2016 ed2017 ED2018 ED2019 ed2020 ed2021 ed2022; do
  curl -sSfO "$B/stata/$f-stata.zip"
done
curl -sSfO "$B/readme2022.txt" && curl -sSfO "$B/doc22-ed-508.pdf"
sha256sum *-stata.zip readme2022.txt
```

<details>
<summary>The 11 raw files the sources name</summary>

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `ED2015-stata.zip` | GOV Website publication | 3,093,471 |  | `e6022e0811ccc4d9` |
| `ED2016-stata.zip` | GOV Website publication | 2,488,708 |  | `537832e04aaad594` |
| `ED2018-stata.zip` | GOV Website publication | 2,674,618 |  | `78cbde244c3ec6e1` |
| `ED2019-stata.zip` | GOV Website publication | 2,737,522 |  | `1c62f4f240390b9f` |
| `ed2012-stata.zip` | GOV Website publication | 7,794,832 |  | `0e5cf9b444567062` |
| `ed2013-stata.zip` | GOV Website publication | 3,182,240 |  | `bc27ea0345e7b7be` |
| `ed2014-stata.zip` | GOV Website publication | 3,468,567 |  | `ea5d226415c5c9b8` |
| `ed2017-stata.zip` | GOV Website publication | 2,429,971 |  | `1c2ef8fb29e24d6e` |
| `ed2020-stata.zip` | GOV Website publication | 2,120,650 |  | `1c9de2ddd3e3ada0` |
| `ed2021-stata.zip` | GOV Website publication | 4,641,221 |  | `d1e33d8189077b6a` |
| `ed2022-stata.zip` | GOV Website publication | 2,311,045 |  | `aa32e635ef9564b1` |

</details>

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/nhamcs_ed_death_after_triage   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/nhamcs_ed_death_after_triage   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/stata/ |
| year | 2016 |
| domain | medical & healthcare |
| license | US federal government data (public domain); the NCHS data use restrictions of the readme apply: use for statistical reporting and analysis only, no attempt to identify persons or establishments, no linkage with individually identifiable data |
| data_tags | Non-IID, Temporal |
| reference | nchs2016nhamcsed |
| rows x columns | 112,603 x 51 |
| task.target | died |
| task.problem_type | binary_classification |
| task.metric | log_loss |
| task.split_regime | temporal_non_iid |
| task.stratify_on | died |
| task.time_on | year |
| task.time_unit | years |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | NCHS publishes national estimates, not a prediction task. Raita et al. 2019 (Crit Care 23:64), the triage-model paper on NHAMCS, report the ROC AUC with net benefit (decision curves) and counts of under- and over-triage, several criteria (MET-5), so no source fixes one metric; the original is their ROC AUC, also the binary fallback. Log loss is declared from context: the task refines a risk the nurse's level already sets, so what counts is whether a model's probability beats each level's own death rate, which log loss scores and a ranking does not (TP-4 is measured on it: 22-33% below the level's rates); the pooled ROC AUC (0.94-0.98) is carried by level 1 and the 903 arrest and unconscious visits, which hold 35% of the deaths. Log loss, a strictly proper rule, scores calibration and discrimination together (MET-1, MET-8), as on heart_disease and gusto_i_mi_mortality. Unweighted: the survey weights produce national estimates, and the triage desk scores the patient in front of it. |

<details>
<summary>Feature types: 37 categorical, 1 ordinal, 0 string, 0 datetime</summary>

- categorical (37): `sex`, `ethnicity`, `race`, `residence`, `arrived_by_ambulance`, `ambulance_transfer_from_hospital`, `expected_payer`, `seen_in_this_ed_last_72h`, `episode`, `reason_for_visit_1`, `reason_for_visit_2`, `reason_for_visit_3`, `reason_for_visit_4`, `reason_for_visit_5`, `alcohol_misuse`, `dementia`, `asthma`, `cancer`, `cerebrovascular_disease`, `chronic_kidney_disease`, `copd`, `congestive_heart_failure`, `coronary_artery_disease`, `depression`, `diabetes_type_unspecified`, `diabetes_type_1`, `diabetes_type_2`, `end_stage_renal_disease`, `history_of_pulmonary_embolism`, `hiv`, `hyperlipidemia`, `hypertension`, `obesity`, `obstructive_sleep_apnea`, `osteoporosis`, `substance_misuse`, `died`
- ordinal (1): `triage_level (Immediate < Emergent < Urgent < Semi-urgent < Nonurgent)`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{nchs2016nhamcsed,
  author       = {{Centers for Disease Control and Prevention, National Center for Health Statistics}},
  title        = {{National Hospital Ambulatory Medical Care Survey: Emergency Department Public Use
                  Data Files, 2014-2022}},
  year         = {2016},
  howpublished = {\url{https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHAMCS/}},
  note         = {One file per survey year, with its documentation (for 2022:
                  \url{https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/doc22-ed-508.pdf})}
}
```

</details>

## Sample rows

The first 5 of 112,603 rows of the final frame (the oldest rows: the frame is sorted by `year`); 12 of 51 columns, the target first. Cells are cut at 40 characters.

| died | year | month | day_of_week | arrival_hour | triage_level | age_years | sex | ethnicity | race | residence | arrived_by_ambulance |
|---|---|---|---|---|---|---|---|---|---|---|---|
| No | 2014 | 12 | 6 | 21.15 | Urgent | 42 | Male | nan | White only | Homeless/homeless shelter | No |
| No | 2014 | 7 | 1 | 15.3333 | Semi-urgent | 43 | Male | nan | Black/African American only | Private residence | Yes |
| No | 2014 | 5 | 5 | 16.5833 | Urgent | 87 | Male | Not Hispanic or Latino | White only | Private residence | No |
| No | 2014 | 5 | 6 | 13.05 | Nonurgent | 0 | Female | nan | nan | Private residence | No |
| No | 2014 | 12 | 5 | 4.6 | Urgent | 3 | Female | Not Hispanic or Latino | Black/African American only | Private residence | No |

## Curation notes

We start with CDC's Stata files of the NHAMCS emergency department survey, one per year 2014-2022 (the
visit records of each year's sampled departments; codebook doc22-ed-508.pdf and those of earlier years).

- Prediction point: triage. The nurse has recorded the first vital signs, the pain score, the reasons for the
  visit and the triage level ("Immediacy with which patient should be seen", IMMEDR). The level stays an
  input: it is the nurse's own estimate, made before the outcome, and the task refines it (USE-6).
- Target `died`: "Died in ED" (DIEDED), or, for a patient admitted to this hospital, a hospital discharge
  status of dead (HDSTAT 2): 408 deaths among the 112,603 task rows (138 died in the department, 271 in
  hospital; one 2016 visit is coded both). Deaths per year 45, 43, 39, 30, 45, 43, 47, 57 and 59 (2014-2022): 0.27% of
  the 2014 rows, 0.59% of the 2022 rows, rising through the pandemic years.
- The target is death in the ED or in this hospital, not death in general (USE-5, fit approximate): hospital
  status is abstracted only for patients admitted to this hospital, so a patient transferred out has no
  recorded outcome after the transfer. The 2,066 task visits transferred to a non-psychiatric hospital
  (TRANOTH) and the 1,066 transferred to a psychiatric hospital (TRANPSYC), 3,128 in all (4 coded both, none
  died in the department), are left out as outcome unknown, like the admitted visits of unknown status
  (curator's decision, 2026-11-30: one rule for every unknown death; a transfer soon after arrival leaves the
  department's care, and keeping them as alive mislabels the sickest; over 100,000 rows remain). They are
  mostly levels 2-3 (1,197 and 1,492). Deaths after a discharge home are not seen.
- Left out as outside the task: visits dead on arrival (DOA), whose outcome precedes triage, and admitted
  visits whose discharge status is unknown or blank (HDSTAT -8, -9), whose target is not known: 51 and 917
  visits of the 167,945 of 2014-2022.
- Visits without a triage level leave the task (USE-7): IMMEDR 0 ("no triage" for the visit in a department
  that triages), 7 (a department without nursing triage), -8 unknown and -9 blank. The level is the input the
  task corrects, and "Since 2012, this item is NOT imputed" (2022 codebook). This drops 51,246 visits (31% of
  the visits left after the two filters above) and 226 of their 634 deaths: IMMEDR -8 34,267 visits (125
  deaths), 7 7,010 (30), -9 5,417 (50), 0 4,552 (21). 115,731 visits and 408 deaths remained before the
  transfers left; 112,603 visits and 408 deaths remain. Model numbers below were measured on the 115,731 visits
  unless a bullet says otherwise.
- Years: 2014-2022. 2012 and 2013 lack 17 of the 22 chronic-condition boxes and the fourth and fifth reasons
  for visit; before 2012 the level was imputed.
- Not read, as recorded after triage (LEAK-10, USE-3): waiting time and length of visit, diagnostic services,
  imaging, procedures, medications, providers seen, vitals after triage, diagnoses and the injury items coded
  from them (INJURY, INJPOISAD, INJURY72, INTENT15, CAUSE1-3), every disposition, the admission unit, the
  hospital stay and discharge diagnoses, boarding and observation times.
- Not read, as no property of the patient at triage: the survey design and weights (CSTRATM, CPSUM, PATWT,
  EDWT), the imputation flags, the imputed race and ethnicity (we ship the unimputed ones, missing where
  blank), the age recode, the hospital and patient codes ("Hospital codes are randomly assigned each year",
  so a code names no hospital across years), and the hospital's ED questionnaire (electronic records, boarding,
  ambulance diversion and the like).
- Reasons for visit: up to five per visit, in the patient's words, coded by NCHS's Reason for Visit
  Classification; decoded into the words of the value labels the Stata files carry (the same words for a
  code in every year). Cardiac arrest (5837.0), cardiopulmonary arrest (5839.0) and unconscious on arrival
  (5840.0) are reasons known at triage and stay inputs: they are what the patient arrives with, not the
  criterion of the label (87 of the 105 cardiac-arrest visits died, 72 of the 810 unconscious ones), so no
  circular feature (LEAK-4, SEL-5). With respiratory arrest and the one "dead on arrival" reason of a visit
  not coded DOA, 903 visits hold 144 of the 408 deaths (35%): the task is partly to recognise them.
  The task is more than the level and these reasons (TP-4; untuned logistic regression against each level's
  training death rate, the five test years 2018-2022, measured after the transfers left): log loss 22-33%
  below the level's rates, ROC AUC 0.94-0.98 against 0.84-0.90, ROC AUC within levels 1-3 0.78-0.99
  (logistic regression and LightGBM); with the 903 visits left out, 15-25% and 0.92-0.97 against 0.76-0.86.
  Untuned LightGBM gains less (9-25%, and on rare positives without the 903 visits loses on one year).
- 2018 uses two codes without a value label in its file (20152, 26754): taken in the words of the 2018-2022
  codebooks' tabular list (hemorrhagic fevers, stomatitis).
- Codes that mean unknown become missing (-9 blank, -8 unknown, -7 not applicable for the 72-hour item). A heart
  rate of 998 ("DOPP or DOPPLER", 79 task visits) and a diastolic pressure of 998 ("P, Palp, DOP or DOPPLER",
  30) are a way of measuring, not a value, and become missing too. Zeros of heart rate (20), systolic
  pressure (8) and oximetry (64) are in the codebook's reported ranges, but a zero vital sign is a value only for
  a patient in or near arrest: it stays at level Immediate or with one of the arrest reasons for visit below,
  and otherwise becomes missing, "not taken" written as 0 (55 oximetry, 10 heart-rate, 14 respiratory-rate and
  5 diastolic zeros, none of them a death; mostly levels 2-5 with a normal heart rate and blood pressure, and a
  2018 run of young psychiatric visits with heart rate, respiratory rate and oximetry all 0). Every death with
  a zero vital sign is level Immediate or has an arrest reason. Arrest is usually shown by missing vital signs,
  not zeros (of the 903 arrest visits, 92 have no oximetry, 6 a zero). Vital signs typed into the wrong field
  become missing: a respiratory rate above 90 (166 visits, 92-150, mostly with a normal oximetry: the
  oximetry typed into the rate) and an oximetry of 1-49 equal to the respiratory rate (79 visits: the rate
  typed twice). When the whole chronic-condition item is blank (NOCHRON 2, 840 visits) the 22 boxes become
  missing, not "no".
  Temperature carries an implied decimal (84.0-109.9 F kept as recorded); the arrival time HHMM becomes hours
  after midnight. Age is top-coded at 94 by NCHS (259 visits).
- Chronic conditions: the 22 "Does patient have" boxes and their count. SUBSTAB (substance abuse or
  dependence) is read as `substance_misuse` (8,198 task visits, 6-9% a year, 27 deaths): left out, the count
  exceeded the boxes by one on exactly those visits. The boxes are abstracted by Census field representatives
  from the visit record, not only the triage form, so whether they are held at triage in this form is not
  certain (LEAK-10), and "none" is recorded for 33% of the deaths in the department and 8% of the deaths in
  hospital (LEAK-13). Measured on the four test years (untuned logistic regression and LightGBM, three seeds),
  the block changes log loss by 2% or less and ROC AUC by 0.007 or less, often in favour of dropping it, and
  its gain does not follow the documentation: the deaths in the department are ranked no better with it. The
  "none" share follows the length of the visit (33% of the deaths in the department with or without an
  arrest reason, 34.5% of the arrest survivors). Kept, with the drop for the curator (review).
- Class-dependent recording (record marker `Class-dependent Recording`): the first vital signs are missing
  more often for the deaths (each vital 19-21% of the deaths against 3-9% of the survivors, temperature 30%
  against 4%, the pain score 54% against 23%); the missing values alone give ROC AUC 0.66. Kept as recorded,
  not harmonised: a patient arriving in arrest is resuscitated before any vital sign is taken, and the triage
  desk meets the same blanks; adding counts of missing values to an untuned model changes nothing (ROC AUC
  0.9327 against 0.9323).
- Feature drift: a case-mix step in 2020. Most chronic boxes are filled more often from 2020 (hypertension
  25% of the visits to 29.5%, depression 11% to 14.6%, hyperlipidemia 9.6% to 13.2%; the mean count 1.19 to
  1.48), level Emergent rises from 9.8% to 15.6% of the visits and self-pay falls from 10.9% to 5.1% (2022);
  obesity, sleep apnoea, chronic kidney disease, end-stage renal disease and a past pulmonary embolism grow
  further in the newest years (obesity 5.1% of the 2014-2021 rows, 8.5% of 2022; the box read "Obesity" in
  2014 and "Obesity (BMI >=30)" in 2022). Kept as the deployed model meets it.
- Note: the task probe on log loss, the declared metric, flags `no_spread` (four windows, untuned: logistic
  regression 0.0202, the triage level alone 0.0245, LightGBM 0.0282, random forest 0.0282, the class share
  0.0306): the untuned tree models overfit the rare deaths, which a tuned model avoids; the logistic regression
  beats the class share on every window.
- Children (25,283 visits, 10 deaths) and adults are pooled, as the triage scale is.
- 19 rows repeat another row exactly, 38 rows share all features with another; kept as natural (distinct
  visits with the same coarse values, mostly young nonurgent visits with items blank).

## Splits

Expanding-window temporal splits: 5 test window(s) of 1 time value, walking back from the newest data, newest first; train is all earlier data. The test windows by `year`, as listed: 2022 (9,945 test, 102,658 train rows); 2021 (10,152 test, 92,506 train rows); 2020 (9,302 test, 83,204 train rows); 2019 (13,172 test, 70,032 train rows); 2018 (13,734 test, 56,298 train rows).

Leaf L-ORDER.windows: a triage model is fitted on the visits seen so far and used on later visits; the survey
year orders the visits. Each test window is one survey year, NHAMCS's sampling round: each sampled hospital
reports the visits of one 4-week period of the year, so a shorter window holds other hospitals and another
season rather than later visits of the same ones, and a half-year window would hold 21-33 deaths (SPLIT-17).
The month ships as an input and, with the year, orders the visits by month, but no window is cut shorter than
the round. The length and the refit are an assumption, since the source is silent on how a deployed model is
refitted (SPLIT-12): one window per annual round, refitted yearly. The target of SPLIT-33 is 9 splits; 5 are
reached: the fifth window, 2018, trains on 49.996% of the rows (56,298 of 112,603), under the half-the-data
floor by 4 rows, by the curator's exception (Andrej, 2026-11-30), so that two windows test the years before
the pandemic; a sixth, 2017, would train on 39.5%. Half-year windows were weighed and declined (Andrej,
2026-11-30): a window keeps one whole survey year, enough deaths, and a year's sample together. The five
windows test 2018 and 2019, the last years before the pandemic, and the three pandemic years 2020-2022, in which
the death rate rises from 0.3% to 0.5-0.6%. No gap: the label is
known at the department or hospital discharge, days to weeks after the visit, against windows of a year; this
assumes the department trains on its own records, while a model built from the public files would wait for
NCHS's release, about two years (not checked). Hospital codes are re-drawn every year, so a hospital may
recur between training and test years under another code, as a deployed model meets the same departments
again.

5 repeat(s) x 1 fold(s) with seed 4267; train 56,298 to 102,658 rows, test 9,302 to 13,734 rows. Prediction horizon: 1 years.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 102658 | 9945 | 2014 | 2021 | 2022 | 2022 |
| 1 | 0 | 92506 | 10152 | 2014 | 2020 | 2021 | 2021 |
| 2 | 0 | 83204 | 9302 | 2014 | 2019 | 2020 | 2020 |
| 3 | 0 | 70032 | 13172 | 2014 | 2018 | 2019 | 2019 |
| 4 | 0 | 56298 | 13734 | 2014 | 2017 | 2018 | 2018 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows nhamcs_ed_death_after_triage`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | 2022 - 2022 (years) | 9945 | 0.912 | Yes 0.6% (about 59) | Yes 0.3% (about 318) | 0.043 | month (0.04), triage_level (0.04), ethnicity (0.03) | 0.0013 |
| 1 | 2021 - 2021 (years) | 10152 | 0.822 | Yes 0.6% (about 57) | Yes 0.3% (about 241) | 0.062 | month (0.06), triage_level (0.05), ethnicity (0.04) | 0.003 |
| 2 | 2020 - 2020 (years) | 9302 | 0.739 | Yes 0.5% (about 47) | Yes 0.3% (about 216) | 0.078 | ethnicity (0.08), month (0.04), race (0.04) | 0.0081 |
| 3 | 2019 - 2019 (years) | 13172 | 0.622 | Yes 0.3% (about 43) | Yes 0.3% (about 193) | 0.063 | month (0.06), arrival_hour (0.04), reason_for_visit_3 (0.03) | 0.0025 |
| 4 | 2018 - 2018 (years) | 13734 | 0.5 | Yes 0.3% (about 45) | Yes 0.3% (about 189) | 0.038 | reason_for_visit_4 (0.04), reason_for_visit_5 (0.03), reason_for_visit_3 (0.03) | 0.0026 |

## Bundle checks

0 error(s), 3 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **warning** `dataset_pure_feature_value`: 143 feature value(s) determine the class on their own: year = 2014: 16,540 rows, 99.7% died=No (overall 99.6%); year = 2015: 14,618 rows, 99.7% died=No (overall 99.6%); year = 2018: 13,734 rows, 99.7% died=No (overall 99.6%); year = 2016: 13,309 rows, 99.7% died=No (overall 99.6%); year = 2019: 13,172 rows, 99.7% died=No (overall 99.6%); year = 2017: 11,831 rows, 99.7% died=No (overall 99.6%); month = 1: 11,354 rows, 99.6% died=No (overall 99.6%, year 2014-2022); month = 8: 10,605 rows, 99.8% died=No (overall 99.6%, year 2014-2022); month = 5: 9,815 rows, 99.5% died=No (overall 99.6%, year 2014-2022); month = 4: 9,733 rows, 99.6% died=No (overall 99.6%, year 2014-2022); ... (133 more). (hint: Often a leak: a column derived from the outcome or recorded after it. Check the column's documentation; drop it if so, otherwise accept the warning with the reason.)
- **warning** `task_time_on_few_unique`: `time_on='year'` has only 9 distinct time points. (hint: Consumers derive inner validation folds by cutting the time axis into intervals; too few time points makes that degenerate.)
- **warning** `splits_dimensions_off_protocol`: 5 test window(s) with their own training side, against the 9 splits an IID split of 112,603 scored units would get (SPLIT-33). (hint: SPLIT-15 aims at that count and accepts fewer: the splits comment names the target, the count reached and what stops more windows (the use case's horizon or gap, the training floor, the least test window); then accept this warning with it.)
- **info** `dataset_duplicate_rows`: 18 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `splits_feature_rare_rate_shift`: 5 feature(s) mostly one value whose other values become much rarer or more common in a test window: `end_stage_renal_disease` (r0f0 0.81% of the train rows other than 0.0, 1.23% of the test rows); `obesity` (r0f0 5.08% of the train rows other than 0.0, 8.45% of the test rows); `obstructive_sleep_apnea` (r0f0 2.28% of the train rows other than 0.0, 3.71% of the test rows); `chronic_kidney_disease` (r2f0 2.63% of the train rows other than 0.0, 4.33% of the test rows); `history_of_pulmonary_embolism` (r2f0 1.34% of the train rows other than 0.0, 2.49% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_train_under_half`: The curator's exception (Andrej, 2026-11-30): the 2018 window trains on 49.996% of the visits (56,298 of 112,603), 4 visits short of half; it is the second window before the pandemic, beside four on 62.2% to 91.2%.

## Data checks

### Feature summary

<details>
<summary>Show the table (51 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| reason_for_visit_5 | category | 97959 | 87 | 605 | Accident, NOS, Nausea, Vomiting, Hypertension, Cough, Headache, pain in head, F… |
| reason_for_visit_4 | category | 85513 | 75.94 | 657 | Nausea, Vomiting, Accident, NOS, Cough, Diarrhea, Headache, pain in head, Fever… |
| reason_for_visit_3 | category | 65482 | 58.15 | 691 | Vomiting, Nausea, Cough, Accident, NOS, Fever, Headache, pain in head, Diarrhea… |
| reason_for_visit_2 | category | 36861 | 32.74 | 721 | Vomiting, Nausea, Cough, Accident, NOS, Fever, Headache, pain in head, Shortnes… |
| ethnicity | category | 20246 | 17.98 | 2 | Not Hispanic or Latino, Hispanic or Latino |
| race | category | 19981 | 17.74 | 6 | White only, Black/African American only, Asian only, American Indian/Alaska Nat… |
| expected_payer | category | 9359 | 8.31 | 7 | Medicaid or CHIP or other state-based program, Private insurance, Medicare, Sel… |
| seen_in_this_ed_last_72h | category | 6156 | 5.47 | 2 | No, Yes |
| episode | category | 5127 | 4.55 | 2 | Initial visit to this ED, Follow-up visit to this ED |
| ambulance_transfer_from_hospital | category | 2996 | 2.66 | 3 | Not arrived by ambulance, No, Yes |
| arrived_by_ambulance | category | 2337 | 2.08 | 2 | No, Yes |
| residence | category | 2097 | 1.86 | 4 | Private residence, Nursing home, Homeless/homeless shelter, Other |
| alcohol_misuse | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| dementia | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| asthma | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| cancer | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| cerebrovascular_disease | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| chronic_kidney_disease | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| copd | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| congestive_heart_failure | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| coronary_artery_disease | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| depression | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| diabetes_type_unspecified | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| diabetes_type_1 | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| diabetes_type_2 | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| end_stage_renal_disease | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| history_of_pulmonary_embolism | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| hiv | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| hyperlipidemia | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| hypertension | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| obesity | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| obstructive_sleep_apnea | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| osteoporosis | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| substance_misuse | category | 826 | 0.73 | 2 | 0.0, 1.0 |
| reason_for_visit_1 | category | 50 | 0.04 | 679 | Abdominal pain, cramps, spasms, NOS, Chest pain, Fever, Cough, Shortness of bre… |
| triage_level | category | 0 | 0 | 5 | Urgent, Semi-urgent, Emergent, Nonurgent, Immediate |
| sex | category | 0 | 0 | 2 | Female, Male |
| died | category | 0 | 0 | 2 | No, Yes |
| pain_scale | float64 | 26105 | 23.18 | 11 | 0.0, 8.0, 10.0, 7.0, 5.0, 6.0, 9.0, 4.0, 3.0, 2.0 |
| diastolic_bp | float64 | 10469 | 9.3 | 156 | 78.0, 80.0, 74.0, 76.0, 79.0, 77.0, 72.0, 82.0, 75.0, 81.0 |
| systolic_bp | float64 | 10301 | 9.15 | 219 | 130.0, 128.0, 120.0, 122.0, 132.0, 127.0, 129.0, 133.0, 124.0, 134.0 |
| pulse_oximetry_pct | float64 | 5050 | 4.48 | 78 | 100.0, 98.0, 99.0, 97.0, 96.0, 95.0, 94.0, 93.0, 92.0, 91.0 |
| temperature_f | float64 | 4049 | 3.6 | 158 | 98.2, 98.1, 98.4, 97.9, 98.6, 98.0, 97.7, 98.3, 97.5, 98.8 |
| heart_rate | float64 | 3798 | 3.37 | 219 | 88.0, 80.0, 78.0, 90.0, 84.0, 86.0, 82.0, 89.0, 85.0, 87.0 |
| respiratory_rate | float64 | 3015 | 2.68 | 91 | 18.0, 16.0, 20.0, 22.0, 24.0, 17.0, 14.0, 19.0, 28.0, 26.0 |
| arrival_hour | float64 | 1726 | 1.53 | 1440 | 11.1667, 11.4, 12.6667, 19.5, 15.0333, 13.15, 11.0833, 18.6833, 12.7667, 17.4167 |
| n_chronic_conditions | float64 | 826 | 0.73 | 14 | 0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0 |
| month | int16 | 0 | 0 | 12 | 1, 8, 5, 4, 11, 3, 2, 9, 7, 6 |
| age_years | int16 | 0 | 0 | 95 | 0, 1, 2, 27, 26, 25, 28, 19, 23, 30 |
| year | int64 | 0 | 0 | 9 | 2014, 2015, 2018, 2016, 2019, 2017, 2021, 2022, 2020 |
| day_of_week | int8 | 0 | 0 | 7 | 2, 3, 4, 5, 6, 1, 7 |

</details>

### Target distribution

| died | count | pct |
|---|---|---|
| No | 112195 | 99.64 |
| Yes | 408 | 0.36 |

### Numeric features

<details>
<summary>Show the table (13 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| year | 112603 | 2017.59 | 2.5687 | 2014 | 2022 |
| month | 112603 | 6.28166 | 3.4475 | 1 | 12 |
| day_of_week | 112603 | 3.94599 | 1.97207 | 1 | 7 |
| arrival_hour | 110877 | 14.0102 | 5.87271 | 0 | 23.9833 |
| age_years | 112603 | 38.435 | 24.2812 | 0 | 94 |
| temperature_f | 108554 | 98.3062 | 1.01932 | 87.8 | 109.9 |
| heart_rate | 108805 | 91.5388 | 22.8702 | 0 | 244 |
| respiratory_rate | 109588 | 19.3246 | 5.30992 | 0 | 90 |
| systolic_bp | 102302 | 134.215 | 23.9322 | 0 | 289 |
| diastolic_bp | 102134 | 78.7593 | 14.7218 | 0 | 190 |
| pulse_oximetry_pct | 107553 | 97.5592 | 4.49264 | 0 | 100 |
| pain_scale | 86498 | 4.67352 | 3.69958 | 0 | 10 |
| n_chronic_conditions | 111777 | 1.18996 | 1.64641 | 0 | 13 |

</details>

### Categorical features

<details>
<summary>Show the table (131 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| alcohol_misuse | 1 | 0.0 | 107638 | 95.59 |
| alcohol_misuse | 2 | 1.0 | 4139 | 3.68 |
| alcohol_misuse | 3 | &lt;NA> | 826 | 0.73 |
| ambulance_transfer_from_hospital | 1 | Not arrived by ambulance | 93865 | 83.36 |
| ambulance_transfer_from_hospital | 2 | No | 14783 | 13.13 |
| ambulance_transfer_from_hospital | 3 | &lt;NA> | 2996 | 2.66 |
| ambulance_transfer_from_hospital | 4 | Yes | 959 | 0.85 |
| arrived_by_ambulance | 1 | No | 92204 | 81.88 |
| arrived_by_ambulance | 2 | Yes | 18062 | 16.04 |
| arrived_by_ambulance | 3 | &lt;NA> | 2337 | 2.08 |
| asthma | 1 | 0.0 | 99666 | 88.51 |
| asthma | 2 | 1.0 | 12111 | 10.76 |
| asthma | 3 | &lt;NA> | 826 | 0.73 |
| cancer | 1 | 0.0 | 107491 | 95.46 |
| cancer | 2 | 1.0 | 4286 | 3.81 |
| cancer | 3 | &lt;NA> | 826 | 0.73 |
| cerebrovascular_disease | 1 | 0.0 | 108081 | 95.98 |
| cerebrovascular_disease | 2 | 1.0 | 3696 | 3.28 |
| cerebrovascular_disease | 3 | &lt;NA> | 826 | 0.73 |
| chronic_kidney_disease | 1 | 0.0 | 108373 | 96.24 |
| chronic_kidney_disease | 2 | 1.0 | 3404 | 3.02 |
| chronic_kidney_disease | 3 | &lt;NA> | 826 | 0.73 |
| congestive_heart_failure | 1 | 0.0 | 107767 | 95.71 |
| congestive_heart_failure | 2 | 1.0 | 4010 | 3.56 |
| congestive_heart_failure | 3 | &lt;NA> | 826 | 0.73 |
| copd | 1 | 0.0 | 105487 | 93.68 |
| copd | 2 | 1.0 | 6290 | 5.59 |
| copd | 3 | &lt;NA> | 826 | 0.73 |
| coronary_artery_disease | 1 | 0.0 | 104588 | 92.88 |
| coronary_artery_disease | 2 | 1.0 | 7189 | 6.38 |
| coronary_artery_disease | 3 | &lt;NA> | 826 | 0.73 |
| dementia | 1 | 0.0 | 110333 | 97.98 |
| dementia | 2 | 1.0 | 1444 | 1.28 |
| dementia | 3 | &lt;NA> | 826 | 0.73 |
| depression | 1 | 0.0 | 99620 | 88.47 |
| depression | 2 | 1.0 | 12157 | 10.8 |
| depression | 3 | &lt;NA> | 826 | 0.73 |
| diabetes_type_1 | 1 | 0.0 | 111086 | 98.65 |
| diabetes_type_1 | 2 | &lt;NA> | 826 | 0.73 |
| diabetes_type_1 | 3 | 1.0 | 691 | 0.61 |
| diabetes_type_2 | 1 | 0.0 | 104817 | 93.09 |
| diabetes_type_2 | 2 | 1.0 | 6960 | 6.18 |
| diabetes_type_2 | 3 | &lt;NA> | 826 | 0.73 |
| diabetes_type_unspecified | 1 | 0.0 | 105974 | 94.11 |
| diabetes_type_unspecified | 2 | 1.0 | 5803 | 5.15 |
| diabetes_type_unspecified | 3 | &lt;NA> | 826 | 0.73 |
| died | 1 | No | 112195 | 99.64 |
| died | 2 | Yes | 408 | 0.36 |
| end_stage_renal_disease | 1 | 0.0 | 110830 | 98.43 |
| end_stage_renal_disease | 2 | 1.0 | 947 | 0.84 |
| end_stage_renal_disease | 3 | &lt;NA> | 826 | 0.73 |
| episode | 1 | Initial visit to this ED | 100501 | 89.25 |
| episode | 2 | Follow-up visit to this ED | 6975 | 6.19 |
| episode | 3 | &lt;NA> | 5127 | 4.55 |
| ethnicity | 1 | Not Hispanic or Latino | 77297 | 68.65 |
| ethnicity | 2 | &lt;NA> | 20246 | 17.98 |
| ethnicity | 3 | Hispanic or Latino | 15060 | 13.37 |
| expected_payer | 1 | Medicaid or CHIP or other state-based program | 39441 | 35.03 |
| expected_payer | 2 | Private insurance | 29507 | 26.2 |
| expected_payer | 3 | Medicare | 21331 | 18.94 |

(71 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
