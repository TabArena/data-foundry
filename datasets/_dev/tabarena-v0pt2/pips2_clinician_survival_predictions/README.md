---
report_format: data-foundry-report-v2
unique_name: pips2_clinician_survival_predictions
container_format: 2
checksum: v2:e4f3b66d2fda18b46448b66f5bc56ca1620f1bb9c0efff78d1c11ca2d78f618e
build: null
build_stale: false
raw_files:
  PiPS_Secondaryoutcomes_Nov2020_Plos.xls: 6b42d99fe9cb9e5db477e570d0cb8ca10806ec7cf0c84f6a7870965624bff36f
  PiPS2_validation_PLOS_ONE_20-Oct-2020.xls: 899c42d2bac20abec1345fb1fb77da1e2070a03de94ca7ac32862a0e480ffa65
data:
  n_rows: 1748
  n_features: 38
  dtypes:
    category: 21
    float64: 17
    int64: 1
  n_test_dataset_rows: null
task:
  target: survival_band
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: context
  scoring_columns: null
  split_regime: iid
  stratify_on: survival_band
  time_on: null
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 10
  n_folds: 3
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Random patients, stratified on the outcome, on the forced leaf L-PLACE.random:
    the use case is other

    palliative services [CLI.meets], the sites do not ship [PLACE.several], and a
    patient has one row

    [PLACE.units]. Were the use case later patients of the same services, [CLI.dated]
    finds no date and the IDs

    give no order, so the forced random split would follow as well. Limitation, accepted
    by the curator

    (2026-11-30): the score stands for new patients of the 27 services, not for a
    new service or a later period.

    A later version could ask the data owner (UCL) for the site, the recruitment date,
    age, sex and primary site.'
  n_train:
    min: 1165
    max: 1166
  n_test:
    min: 582
    max: 583
bundle_checks:
  ok: true
  errors: []
  warnings:
  - definition_summary_long
  infos: []
  accepted: {}
decisions:
- 'Target: the survival band, for patients alive on day 3'
- One column alone, no training
- Patients without bloods
- Inputs from the validation release
- Dropped columns
---

# pips2_clinician_survival_predictions

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `survival_band`, scored with `log_loss` on IID splits. 1,748 rows and 38 features. Source: Other (2021).

Not built yet. The current definition gives checksum `v2:e4f3b66d2fda18b46448b66f5bc56ca1620f1bb9c0efff78d1c11ca2d78f618e`.

## In brief

**Question.** Will a patient with incurable cancer, newly referred to palliative care and alive three days later, die within days, weeks or months, given the clinician's own estimates and the findings at referral?

**Use case.** Shortly after referral, a palliative care service like those in the study, whose team has just estimated how long the patient will live, refines that estimate with the patient's findings, to plan care and its place (hospice admission, community care, eligibility for benefits).

**One row.** One adult with incurable cancer at study entry, recruited by 27 inpatient units, community teams and hospital teams in England and Wales (2016-2018).

**Predicted.** When the patient dies, counted from study entry: in days (3-13), weeks (14-55) or months or more (56+), for patients alive on day 3.

**Known at prediction time.** The clinician's estimates (the doctor's, else the nurse's) of the chance of surviving 30 days and of the survival in weeks, the doctor's and nurse's agreed estimate (days, weeks or months), the setting, symptoms, performance scales, pulse, a mental test, cancer site and metastases, ongoing anticancer treatment, blood tests when taken, and three published prognostic scores.

**What the test data stands for.** Random patients, so the test data stands for new patients of the same services; the move to a service not in the study is untested, a limitation the curator accepted.

**Our changes to the source.** We keep the clinician's estimate as an input, the forecast the model corrects, and drop the 3 patients without one and copies of other columns. Two inputs come from a second release, joined on shared values (5 patients cannot be placed). The prediction is made on day 3, so the 76 patients who died earlier leave.

> **Use case fit: approximate (a stand-in with a known gap).** Inputs come from entry, bloods up to 72 hours after it, all before the day-3 prediction point; patients who died earlier are not in the task. Every death date is known. The source used the estimates as a benchmark; refining them is our framing. Age, sex and primary site are not in the file; the estimate is the doctor's, else the nurse's, unflagged, its probability 0-90 in tens as labelled. The 27 services are not in the file: a new service is untested.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/pips2_clinician_survival_predictions.md`](../../../../curation/records/pips2_clinician_survival_predictions.md)
- The original source: <https://doi.org/10.5522/04/13726900>
- A part of the data: <https://doi.org/10.5522/04/13117589>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/pips2_clinician_survival_predictions/`. To get them:

```text
One file of the UCL Research Data Repository item doi:10.5522/04/13726900 (version 1, published 2021-03-31,
CC0; md5 c8be53945259d133fdf054540f3f2df5), and one of the item doi:10.5522/04/13117589 (version 1, published
2021-03-30, CC0; md5 b641385ca7c096ab2e14020556f70ef9; published as "PiPS2 dataset for PLOS ONE publication
20-Oct-2020 Final.xls", saved under a name without spaces). The 2022 release, doi:10.5522/04/19212984, is not
read (curation notes).

mkdir -p local-data-warehouse/pips2_clinician_survival_predictions
wget -O local-data-warehouse/pips2_clinician_survival_predictions/PiPS_Secondaryoutcomes_Nov2020_Plos.xls https://ndownloader.figshare.com/files/26372458
wget -O local-data-warehouse/pips2_clinician_survival_predictions/PiPS2_validation_PLOS_ONE_20-Oct-2020.xls https://ndownloader.figshare.com/files/25162724
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `PiPS_Secondaryoutcomes_Nov2020_Plos.xls` | Other publication | 1,201,664 |  | `6b42d99fe9cb9e5d` |
| `PiPS2_validation_PLOS_ONE_20-Oct-2020.xls` | Other part | 1,508,864 |  | `899c42d2bac20abe` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/pips2_clinician_survival_predictions   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/pips2_clinician_survival_predictions   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.5522/04/13726900 |
| year | 2021 |
| domain | medical & healthcare |
| license | CC0 1.0 |
| data_tags | IID, ForcedIIDFromTemporal, ForcedIIDFromGrouped |
| reference | stone2021prognostic, stone2021pips2 |
| part | Other (2021): https://doi.org/10.5522/04/13117589; license: CC0 1.0 |
| rows x columns | 1,748 x 39 |
| task.target | survival_band |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | iid |
| task.stratify_on | survival_band |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | context: obvious from the task: the source defines no metric |
| definition | mean of -log p(true class) |
| reason | No single source metric: the 2021 paper reports C-statistics (PaP 0.771, PPS 0.757, FPN C-index 0.684) and the % correct of three bands (CPS 62.5%, PPI 54.2%); the 2022 paper the % correct of three bands, PPV and sensitivity for death within a week, and Brier scores and the IPA for the probabilities (MET-5: no unique original). The use case acts on the absolute probability of each band (telling a family, a hospice priority, fast-track funding), and the 2022 paper scores the probabilities' calibration (Brier, IPA), which neither a C-statistic nor the % correct scores. So log loss from context, over the three bands, as for heart_disease and gusto_i_mi_mortality (curator's decision, 2026-11-30). |

<details>
<summary>Feature types: 14 categorical, 7 ordinal, 0 string, 0 datetime</summary>

- categorical (14): `setting`, `on_anticancer_treatment`, `peripheral_oedema`, `delirium_last_week`, `anorexia_last_week`, `dysphagia_last_week`, `dyspnoea_at_rest_last_week`, `fatigue_last_week`, `weight_loss_last_month`, `breast_cancer`, `prostate_cancer`, `liver_metastases`, `bone_metastases`, `any_metastases`
- ordinal (7): `oral_intake_last_week (Severely reduced < Moderately reduced < Normal)`, `abbreviated_mental_test (under 4 < 4 or more)`, `clinician_survival_weeks (1 week or less < 2 weeks < 3 weeks < 4 weeks < 5 weeks < 6 weeks < 7 - 8 weeks < 9 - 10 weeks < 11 - 12 weeks < more than 12 weeks)`, `pap_risk_group (C: score 11.1-17.5, under 30% < B: score 5.6-11.0, 30-70% < A: score 0-5.5, over 70%)`, `ppi_group (shorter than 3 weeks < shorter than 6 weeks < more than 6 weeks)`, `agreed_survival_estimate (days (0-13) < weeks (14-55) < months or more (56+))`, `survival_band (days (3-13) < weeks (14-55) < months or more (56+))`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@article{stone2021prognostic,
  title   = {Prognostic tools or clinical predictions: Which are better in palliative care?},
  author  = {Stone, Patrick and Vickerstaff, Victoria and Kalpakidou, Anastasia and Todd, Chris and
             Griffiths, Jane and Keeley, Vaughan and Spencer, Karen and Buckle, Peter and Finlay,
             Dori-Anne and Omar, Rumana Z.},
  journal = {PLOS ONE},
  volume  = {16},
  number  = {4},
  pages   = {e0249763},
  year    = {2021},
  doi     = {10.1371/journal.pone.0249763},
  note    = {Data: UCL Research Data Repository, https://doi.org/10.5522/04/13726900}
}
@article{stone2021pips2,
  title   = {The Prognosis in Palliative care Study II (PiPS2): A prospective observational validation
             study of a prognostic tool with an embedded qualitative evaluation},
  author  = {Stone, P. C. and Kalpakidou, A. and Todd, C. and Griffiths, J. and Keeley, V. and
             Spencer, K. and Buckle, P. and Finlay, D. and Vickerstaff, V. and Omar, R. Z. and
             {on behalf of the PiPS2 investigators' group}},
  journal = {PLOS ONE},
  volume  = {16},
  number  = {4},
  pages   = {e0249297},
  year    = {2021},
  doi     = {10.1371/journal.pone.0249297},
  note    = {Data: UCL Research Data Repository, https://doi.org/10.5522/04/13117589}
}
```

</details>

## Sample rows

The first 5 of 1,748 rows of the final frame (random rows: the frame is shuffled); 12 of 39 columns, the target first. Cells are cut at 40 characters.

| survival_band | setting | white_blood_count | lymphocyte_count | neutrophil_count | platelet_count | urea | albumin | alkaline_phosphatase | alanine_transaminase | c_reactive_protein | lactate_dehydrogenase |
|---|---|---|---|---|---|---|---|---|---|---|---|
| months or more (56+) | inpatient palliative care unit | 4.6 | 0.93 | 3.21 | 162 | 6.5 | 34 | 73 | 13 | 77 | 469 |
| days (3-13) | inpatient palliative care unit | 9.4 | 0.52 | 8.47 | 171 | 17.7 | 19 | 1785 | 167 | nan | nan |
| months or more (56+) | community palliative care team | 11.6 | 1.12 | 9.55 | 175 | 6.1 | 43 | 124 | 8 | 11.7 | 212 |
| months or more (56+) | inpatient palliative care unit | 9.2 | 1.06 | 7.23 | 605 | 10.8 | 24 | 150 | 9 | 200 | 300 |
| weeks (14-55) | inpatient palliative care unit | 7.6 | 1.6 | 5.28 | 204 | 4.7 | 32 | 77 | 10 | 47 | 551 |

## Curation notes

We start with `PiPS_Secondaryoutcomes_Nov2020_Plos.xls` (sheet `data`, 1,833 patients x 43 columns; sheet `Variables` the labels) from the UCL Research Data Repository, doi:10.5522/04/13726900, the data of Stone et al. (2021, PLOS ONE 16:e0249763) from the Prognosis in Palliative care Study II (PiPS2), joined with a second release of the same patients for two inputs. We keep 1,748 patients alive on day 3. Model numbers below were measured on the 1,829 patients, from entry and for death within 30 days, before the join and the landmark unless a bullet says otherwise.

- Prediction point: day 3 after study entry, a 72-hour landmark (curator's decision, 2026-11-30), with the findings and the clinicians' estimates of entry, "shortly after referral to palliative care services" (2021 paper, Methods), when "the attending doctor and nurse estimated survival of study participants independently" (2021), "shortly after patients were enrolled" (Stone et al. 2022, PLOS ONE 17:e0267050). The symptoms cover the past week, weight loss the past month; the blood results are those "available within 72 h of being enrolled in the study" (protocol, Stone et al. 2018, BMC Palliat Care 17:101), so some come up to three days after entry; the landmark puts every one of them before the prediction point. The 76 patients who died on days 0-2 (13 on the day of entry) leave the task: a team acts on them before the bloods are back.
- Use case: the palliative team refines its own survival estimate with the patient's findings, for "prioritising hospice admissions, assessing eligibility for certain benefits, arranging community care" (2022 paper, Discussion). The clinician's estimate is the input the model corrects (USE-6, LEAK-37), not a comparator as in 2_month_survival_rate_prediction, which keeps SUPPORT's physicians' estimates out because its actor is the user of an objective estimate; here the actor is the team that made the estimate. The source compared prognostic scores against the clinicians' estimates; the correction framing is ours, so the fit is approximate.
- The clinician's estimate (`clinician_survival_30d`, the probability of surviving 30 days in tens, 0 to 90 as the file's label gives it ("0, 10, 20, 30, 40,.., 90"), and `clinician_survival_weeks`, ten bands) is the 2021 paper's CPS: the doctor's estimate, else the nurse's. We drop the 3 patients without one (USE-7: no estimate to correct; raw IDs 54, 314 and 1469).
- Two inputs from the PiPS2 validation release (`PiPS2_validation_PLOS_ONE_20-Oct-2020.xls`, doi:10.5522/04/13117589, Stone et al. 2021, PLOS ONE 16:e0249297; 1,833 patients x 36 columns; curator's decision, 2026-11-30): `on_anticancer_treatment`, whether the patient was receiving non-hormonal systemic anticancer treatment (230 of the kept; collected at enrolment with "the nature of on-going cancer treatment", 2021 validation paper, Methods), and `agreed_survival_estimate`, the agreed multi-professional estimate ("The attending doctor and nurse independently estimated survival. When they agreed, this was deemed as the AMPES. When estimates were initially discordant, the doctor and nurse discussed, and the consensus prediction was regarded as the AMPES"), in the paper's bands: days (0-13), weeks (14-55), months or more (56+). Both are known to the team at referral (USE-6). The releases' patient IDs were shuffled separately, so the patients are matched on the values both share: the ten blood values (rounded to 3 decimals), pulse and 14 coded findings (setting, ECOG, global health, the mental test, five symptoms, breast and prostate cancer, liver, bone and any metastases), built from the raw values before cleaning. 1,826 of the 1,833 match one to one; on the 1,824 kept before the landmark, the setting agrees on every patient and the release's survival bands agree with `days_followed` on every patient. The 5 kept-cohort patients who share every key value with another patient cannot be placed and are dropped (raw IDs 406, 449, 512, 828, 909); they are chosen by their inputs, not their outcome, though 4 of the 5 died within 30 days, so leaving them with missing values would have tied the gap to the outcome. Not taken from that release: its survival bands (outcome) and the PiPS-A and PiPS-B scores (no gain: logistic regression better on 15 of 30 splits, LightGBM on 12). On the 1,824 linked patients (3 folds x 10), the treatment flag improves log loss on 22 of 30 splits (logistic regression) and 21 (LightGBM), the agreed estimate on 25 and 28. Treated patients died within 30 days in 20% of cases against 42%, lower in every setting.
- Target `survival_band` (curator's decision, 2026-11-30): when the patient dies, counted from study entry, in the bands of the PiPS2 validation paper and of the agreed estimate: days (3-13 after the landmark), weeks (14-55) or months or more (56 and later, or alive), worst first. 323, 600 and 825 of the 1,748 kept. Every survivor but one was followed at least 90 days, so every band is known. The clinician's 30-day probability and the PaP and FPN 30-day scores stay as inputs: they forecast a neighbouring quantity. Alternatives were death within 30 or 60 days and the bands from entry (decision table).
- We drop the one patient censored before day 56 (raw ID 1754, a hospital team's patient censored on day 4): the outcome is unknown. Every other survivor was followed at least 90 days (death dates from NHS Digital, follow-up "at least three months after the last participant had been recruited").
- Patients who died before day 3 (76, 13 of them on the day of entry) leave the task with the landmark; the clinicians gave most of them a 0% chance of surviving 30 days.
- Dropped as copies: `clinician_survival_30d_band` (the 30-day probability cut at 30 and 70, no disagreement on any row), `clinician_survival_3_groups` (the weeks estimate cut at 3 and 6 weeks, no disagreement), `fpn_survival_15d` and `fpn_survival_60d` (the FPN's survival at 15 and 60 days, Spearman 1.000 with the 30-day value: one linear predictor).
- Kept as published prognostic scores (USE-6: known at entry; LEAK-27 does not apply, none is fitted on these patients): `pap_risk_group`, the Palliative Prognostic score's three groups (dyspnoea, anorexia, KPS, the clinician's estimate, white count and lymphocyte share; Pirovano et al. 1999); `fpn_survival_30d`, the Feliu Prognostic Nomogram's 30-day survival (ECOG, albumin, LDH, lymphocytes, time from diagnosis to terminal disease; Feliu et al. 2011); `ppi_group`, the Palliative Prognostic Index's three groups (PPS, oral intake, oedema, dyspnoea at rest, delirium; Morita et al. 1999). The file holds only the PaP and PPI groups, not their points. They add nothing measurable: with them, logistic regression scores -0.0008 ROC AUC (SE 0.0002) and gradient boosting -0.0003 (SE 0.0005), 30 splits (3 folds x 10). The PaP group is missing for 238 kept patients and the FPN for 399 (3 of them set missing with their impossible LDH): both need bloods. Kept missing.
- Bloods missing and bloods drawn after entry, kept with a note; the model numbers in this bullet were(measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count (LEAK-10, the clause for values read at a later pull; the curator's case-by-case call, review issue 1). The blood results count when "available within 72 h" of entry, and they are missing for whole patients: 210 of the 1,829 kept have none (174 in inpatient units). Those died on days 0-2 in 20.5% of cases against 2.0% of the others, so the gap carries some of the outcome, and 33 patients with bloods died within 72 hours, so some values postdate the prediction point; which ones is not in the file. The gap is mostly fixed before entry: for patients without capacity bloods were recorded only when taken for routine care (protocol), and the 212 of the file's patients without bloods are about as many as the 223 enrolled without capacity (2021 paper; capacity is not in the file). The traceable part shows no gain: a no-bloods flag adds +0.0004 ROC AUC to logistic regression on the clinician's estimate and PPS (ahead on 26 of 30 splits), and missing-value indicators make logistic regression on all features worse (log loss +0.0144, ahead on 1 of 30; ROC AUC -0.0067). The values themselves carry the patient's state at entry: dropping the bloods, PaP and FPN costs logistic regression 0.014 log loss (28 of 30) and 0.016 ROC AUC (30 of 30), LightGBM 0.024 ROC AUC. Marker `Class-dependent Recording` on the record. Revisit if the capacity flag or the draw dates are released.
- Impossible lab values set missing (CLEAN-11): LDH 1.3, 3.1 and 3.2 U/L on three inpatient rows (the next value is 30, the middle half 251-571; likely another unit, not converted as it is unconfirmed) and their `fpn_survival_30d`, computed from them; a white count of 0 on a row with every other blood value missing. Lab floors and caps stay as published (ALT 7, CRP 4, LDH 3001 for "> 3000"), as do 11 rows whose lymphocyte and neutrophil counts exceed the white count.
- Better than the clinician on log loss (TP-4) (measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count): against the death rate of each of the clinician's ten weeks levels (training rows, log loss 0.4979), logistic regression on all features scores 0.4598 (7.7% lower, ahead on 29 of 30 splits) and 0.4454 without missing-value indicators (10.5%, 29 of 30); untuned LightGBM scores 0.5624, worse than the rates, from overconfident probabilities on about 1,200 training rows (its ROC AUC 0.850 and the within-level ranking show the signal). 30 splits (3 folds x 10), all 1,829 patients. After the join, before the landmark and for death within 30 days (1,824 patients, 30 splits, log loss): logistic regression on all features scores 0.435 against the death rates of the clinician's weeks levels 0.498 (12.6% lower), of the agreed estimate's three levels 0.501 (13.2%) and of the two crossed 0.489 (11.0%), ahead on 30 of 30 splits each. On the shipped task (1,748 patients alive on day 3, three bands, 30 splits, log loss): logistic regression scores 0.771 and LightGBM 0.759 against the band shares of the clinician's weeks levels 0.847 (8.9% and 10.3% lower), of the agreed estimate's levels 0.854 (9.7%, 11.1%) and of the two crossed 0.832 (7.3%, 8.7%), ahead on 30 of 30 splits each; the class shares score 1.033.
- Note: the number of decimals written for the white cell counts and CRP follows the recruiting service's laboratory (CRP has a decimal for 86 of 424 community patients and 24 of 1,021 inpatients), so alone it scores ROC AUC 0.61 (leak probe), through the setting. Within a setting it scores 0.50-0.57, and adding it to logistic regression on all features changes ROC AUC by +0.0001 (SE 0.0003, 30 splits). Not a recording by class (LEAK-13); kept as published.
- `pap_risk_group`: the file labels group B "30%-40%: score 5.6-11.0"; PaP group B is a 30-70% chance of surviving 30 days (scores 5.6-11.0), so we decode it as such. Ordinal, worst group first.
- `subject_id` dropped: the IDs run by recruitment setting (inpatient units 1-1,241, community teams 1,242-1,709, hospital teams 1,710-1,833), so they give no recruitment order and tell the setting, which ships as `setting`.
- `months_diagnosis_to_terminal_disease` is the FPN's "time from diagnosis to terminal disease" in months (the file: "Time to terminal disease - months"), 0 to 468.
- Ordinal scales (CLEAN-14): oral intake, the mental test (under 4, 4 or more), the clinician's weeks estimate, and the PaP and PPI groups. ECOG (0-4) and the global health rating (1 very poor to 7 excellent) are numbers: the file gives words only for the ends of the rating.
- Yes/no fields decoded to words; `prostate_cancer` and `any_metastases` are 0/1 in the file.
- Not read: the second release (doi:10.5522/04/19212984, 2022), the same 1,833 patients with the doctor's and nurse's estimates kept apart (probabilities of surviving 1, 3, 7, 15, 30 and 60 days), the clinicians' characteristics and the agreed estimate. It holds no patient features, no survival days and no ID, and its rows are in another order (its three-band outcome agrees with this file's on 36% of rows, chance level), so it cannot be joined.
- No duplicate rows; no two patients share all features.
- Time basis: ForcedIIDFromTemporal: patients were recruited from August 2016 to April 2018 and no date ships; the IDs run by setting, not by recruitment, so the order is lost. For a stable relation: under two years of one study, one protocol and one outcome source (NHS Digital). Against: nothing in the file can test it. A dated release would test patients recruited later.
- Group basis: ForcedIIDFromGrouped: the use case is palliative services in general, which whole services held out would stand for, but the 27 recruiting sites are not in the file: `setting` is the type of service (inpatient unit, community team, hospital team), three kinds, not places. So the split is random over patients, one row each; every test fold holds patients of services seen in training: with about 68 patients per site, almost every one of the 27 sites has patients on both sides. No site can be rebuilt (the IDs are shuffled within a setting, and the laboratories' decimal patterns agree between neighbouring IDs no more than at random), and holding out one setting moves ROC AUC by -0.02 to +0.04 against random rows of the same size, so the score may be optimistic for a new service by an amount we cannot measure.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `survival_band`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 1,748 rows (SPLIT-33).

Random patients, stratified on the outcome, on the forced leaf L-PLACE.random: the use case is other
palliative services [CLI.meets], the sites do not ship [PLACE.several], and a patient has one row
[PLACE.units]. Were the use case later patients of the same services, [CLI.dated] finds no date and the IDs
give no order, so the forced random split would follow as well. Limitation, accepted by the curator
(2026-11-30): the score stands for new patients of the 27 services, not for a new service or a later period.
A later version could ask the data owner (UCL) for the site, the recruitment date, age, sex and primary site.

10 repeat(s) x 3 fold(s) with seed 4267; train 1,165 to 1,166 rows, test 582 to 583 rows.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1165 | 583 |
| 0 | 1 | 1165 | 583 |
| 0 | 2 | 1166 | 582 |
| 1 | 0 | 1165 | 583 |
| 1 | 1 | 1165 | 583 |
| 1 | 2 | 1166 | 582 |
| 2 | 0 | 1165 | 583 |
| 2 | 1 | 1165 | 583 |
| 2 | 2 | 1166 | 582 |
| 3 | 0 | 1165 | 583 |
| 3 | 1 | 1165 | 583 |
| 3 | 2 | 1166 | 582 |
| 4 | 0 | 1165 | 583 |
| 4 | 1 | 1165 | 583 |
| 4 | 2 | 1166 | 582 |
| 5 | 0 | 1165 | 583 |
| 5 | 1 | 1165 | 583 |
| 5 | 2 | 1166 | 582 |
| 6 | 0 | 1165 | 583 |
| 6 | 1 | 1165 | 583 |
| 6 | 2 | 1166 | 582 |
| 7 | 0 | 1165 | 583 |
| 7 | 1 | 1165 | 583 |
| 7 | 2 | 1166 | 582 |
| 8 | 0 | 1165 | 583 |
| 8 | 1 | 1165 | 583 |
| 8 | 2 | 1166 | 582 |
| 9 | 0 | 1165 | 583 |
| 9 | 1 | 1165 | 583 |
| 9 | 2 | 1166 | 582 |

</details>

## Decisions

### 1. Target: the survival band, for patients alive on day 3

The bands the team plans in and the agreed estimate's form (curator's decision, 2026-11-30); the landmark at day 3 puts every blood result before the prediction point. 30 and 60 days and the bands from entry were the alternatives. Patients with a clinician's estimate.

| index | definition | patients with a known outcome | positives or classes |
|---|---|---|---|
| three bands from day 3 (shipped) | alive on day 3; death on days 3-13 / 14-55 / later or alive | 1748 | days (3-13) 323, weeks (14-55) 600, months or more (56+) 825 |
| three bands from entry | death on days 0-13 / 14-55 / later or alive | 1829 | days (0-13) 403, months (56+) 825, weeks (14-55) 601 |
| death within 30 days | died and days_followed < 30 | 1829 | 719 |
| death within 60 days | died and days_followed < 60 | 1829 | 1,031 |

### 2. One column alone, no training

The clinician's estimate leads the published scores, as in both papers. Patients with a clinician's estimate and a known outcome; each column on its non-missing rows, in the better direction.

| column | ROC AUC, death within 30 days | ROC AUC, death within 60 days |
|---|---|---|
| clinician_survival_30d | 0.816 (n=1,829) | 0.800 (n=1,829) |
| clinician_survival_weeks | 0.824 (n=1,829) | 0.813 (n=1,829) |
| palliative_performance_scale | 0.759 (n=1,825) | 0.752 (n=1,825) |
| karnofsky | 0.759 (n=1,828) | 0.753 (n=1,828) |
| pap_risk_group | 0.772 (n=1,591) | 0.768 (n=1,591) |
| fpn_survival_30d | 0.750 (n=1,430) | 0.759 (n=1,430) |
| ppi_group | 0.692 (n=1,827) | 0.669 (n=1,827) |
| no bloods taken | 0.561 (n=1,829) | 0.547 (n=1,829) |

### 3. Patients without bloods

Bloods are missing for whole patients, most of them in inpatient units, and those patients die sooner, many within the 72 hours in which bloods could be recorded. The clinicians saw it: they gave most of them a low estimate. Shares of the kept patients.

| setting | bloods | patients | died_within_30_days | died_on_days_0_2 | clinician_estimate_0 |
|---|---|---|---|---|---|
| Community palliative care teams | bloods | 435 | 0.099 | 0 | 0.007 |
| Community palliative care teams | no bloods | 32 | 0.094 | 0 | 0 |
| Hospital Palliative care teams | bloods | 119 | 0.378 | 0.034 | 0.092 |
| Hospital Palliative care teams | no bloods | 4 | 0.75 | 0.25 | 0.25 |
| Inpatient palliative care units | bloods | 1065 | 0.465 | 0.027 | 0.072 |
| Inpatient palliative care units | no bloods | 174 | 0.747 | 0.241 | 0.454 |

### 4. Inputs from the validation release

The treatment flag and the agreed estimate, joined on the values both releases share; the 5 patients who cannot be placed are dropped. Kept patients: the share of each band by level.

| input | level | days (3-13) | weeks (14-55) | months or more (56+) | patients |
|---|---|---|---|---|---|
| on_anticancer_treatment | No | 0.196 | 0.367 | 0.437 | 1521 |
| on_anticancer_treatment | Yes | 0.11 | 0.185 | 0.705 | 227 |
| agreed_survival_estimate | days (0-13) | 0.728 | 0.224 | 0.048 | 125 |
| agreed_survival_estimate | months or more (56+) | 0.036 | 0.266 | 0.698 | 944 |
| agreed_survival_estimate | weeks (14-55) | 0.292 | 0.473 | 0.236 | 679 |
| linked of the release's 1,833 | patients | nan | nan | nan | 1826 |

### 5. Dropped columns

Outcomes, the row number and copies of other columns.

| column | why |
|---|---|
| subject_id | row number, sorted by recruitment setting (inpatient units 1-1,241, community t… |
| died | outcome (builds the target) |
| days_followed | outcome: days from study entry to death or censoring (builds the target) |
| clinician_survival_30d_band | copy: clinician_survival_30d cut at 30 and 70 |
| clinician_survival_3_groups | copy: clinician_survival_weeks cut at 3 and 6 weeks |
| fpn_survival_15d | copy: the same FPN linear predictor as fpn_survival_30d (Spearman 1.000) |
| fpn_survival_60d | copy: the same FPN linear predictor as fpn_survival_30d (Spearman 1.000) |

## Bundle checks

0 error(s), 1 warning(s), 0 info (29 checks run, plus the dataset's own checks).

- **warning** `definition_summary_long`: `task_summary` field(s) over 70 words: {'fit_reason': 83}. (hint: Keep each field to one or two plain sentences; the evidence belongs in `curation_comments`.)

## Data checks

### Feature summary

<details>
<summary>Show the table (39 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| pap_risk_group | category | 189 | 10.81 | 3 | A: score 0-5.5, over 70%, B: score 5.6-11.0, 30-70%, C: score 11.1-17.5, under … |
| abbreviated_mental_test | category | 3 | 0.17 | 2 | 4 or more, under 4 |
| ppi_group | category | 2 | 0.11 | 3 | more than 6 weeks, shorter than 3 weeks, shorter than 6 weeks |
| delirium_last_week | category | 1 | 0.06 | 2 | No, Yes |
| oral_intake_last_week | category | 1 | 0.06 | 3 | Moderately reduced, Normal, Severely reduced |
| anorexia_last_week | category | 1 | 0.06 | 2 | Yes, No |
| dysphagia_last_week | category | 1 | 0.06 | 2 | No, Yes |
| setting | category | 0 | 0 | 3 | inpatient palliative care unit, community palliative care team, hospital pallia… |
| peripheral_oedema | category | 0 | 0 | 2 | No, Yes |
| dyspnoea_at_rest_last_week | category | 0 | 0 | 2 | No, Yes |
| fatigue_last_week | category | 0 | 0 | 2 | Yes, No |
| weight_loss_last_month | category | 0 | 0 | 2 | Yes, No |
| breast_cancer | category | 0 | 0 | 2 | No, Yes |
| prostate_cancer | category | 0 | 0 | 2 | No, Yes |
| liver_metastases | category | 0 | 0 | 2 | No, Yes |
| bone_metastases | category | 0 | 0 | 2 | No, Yes |
| any_metastases | category | 0 | 0 | 2 | Yes, No |
| clinician_survival_weeks | category | 0 | 0 | 10 | more than 12 weeks, 11 - 12 weeks, 7 - 8 weeks, 6 weeks, 9 - 10 weeks, 4 weeks,… |
| on_anticancer_treatment | category | 0 | 0 | 2 | No, Yes |
| agreed_survival_estimate | category | 0 | 0 | 3 | months or more (56+), weeks (14-55), days (0-13) |
| survival_band | category | 0 | 0 | 3 | months or more (56+), weeks (14-55), days (3-13) |
| fpn_survival_30d | float64 | 339 | 19.39 | 1409 | 0.5927, 0.6892, 0.501, 0.5975, 0.5283, 0.3804, 0.4308, 0.8097, 0.5504, 0.2355 |
| lactate_dehydrogenase | float64 | 308 | 17.62 | 665 | 3001.0, 235.0, 251.0, 188.0, 317.0, 228.0, 200.0, 218.0, 243.0, 407.0 |
| c_reactive_protein | float64 | 216 | 12.36 | 384 | 4.0, 5.0, 6.0, 11.0, 15.0, 7.0, 19.0, 45.0, 13.0, 9.0 |
| alanine_transaminase | float64 | 201 | 11.5 | 143 | 7.0, 10.0, 12.0, 9.0, 11.0, 15.0, 19.0, 13.0, 20.0, 17.0 |
| alkaline_phosphatase | float64 | 194 | 11.1 | 462 | 93.0, 80.0, 85.0, 89.0, 101.0, 81.0, 84.0, 76.0, 87.0, 99.0 |
| lymphocyte_count | float64 | 186 | 10.64 | 245 | 0.9, 0.7, 0.8, 0.6, 1.1, 1.0, 1.2, 1.3, 0.5, 0.4 |
| neutrophil_count | float64 | 183 | 10.47 | 740 | 5.5, 7.7, 4.6, 5.6, 7.1, 6.6, 7.3, 4.4, 10.6, 6.2 |
| platelet_count | float64 | 183 | 10.47 | 541 | 244.0, 274.0, 278.0, 348.0, 215.0, 251.0, 248.0, 189.0, 291.0, 255.0 |
| albumin | float64 | 183 | 10.47 | 38 | 29.0, 30.0, 32.0, 35.0, 34.0, 31.0, 26.0, 33.0, 28.0, 36.0 |
| white_blood_count | float64 | 182 | 10.41 | 264 | 6.1, 6.4, 7.1, 5.5, 10.5, 9.1, 7.5, 8.9, 10.9, 10.6 |
| urea | float64 | 181 | 10.35 | 217 | 4.7, 5.0, 4.5, 4.4, 5.7, 5.2, 5.6, 4.3, 5.3, 6.5 |
| pulse | float64 | 13 | 0.74 | 82 | 80.0, 84.0, 72.0, 88.0, 78.0, 82.0, 76.0, 90.0, 68.0, 86.0 |
| months_diagnosis_to_terminal_disease | float64 | 10 | 0.57 | 102 | 0.0, 12.0, 1.0, 24.0, 3.0, 36.0, 4.0, 6.0, 2.0, 7.0 |
| global_health | float64 | 7 | 0.4 | 7 | 3.0, 2.0, 4.0, 5.0, 1.0, 6.0, 7.0 |
| palliative_performance_scale | float64 | 4 | 0.23 | 10 | 50.0, 60.0, 70.0, 40.0, 30.0, 80.0, 20.0, 90.0, 10.0, 100.0 |
| karnofsky | float64 | 1 | 0.06 | 10 | 50.0, 60.0, 70.0, 40.0, 30.0, 80.0, 20.0, 90.0, 10.0, 100.0 |
| clinician_survival_30d | float64 | 0 | 0 | 10 | 90.0, 70.0, 80.0, 60.0, 50.0, 40.0, 0.0, 20.0, 30.0, 10.0 |
| ecog | int64 | 0 | 0 | 5 | 3, 2, 4, 1, 0 |

</details>

### Target distribution

| survival_band | count | pct |
|---|---|---|
| months or more (56+) | 825 | 47.2 |
| weeks (14-55) | 600 | 34.32 |
| days (3-13) | 323 | 18.48 |

### Numeric features

<details>
<summary>Show the table (18 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| white_blood_count | 1566 | 11.0525 | 8.3771 | 0.3 | 138.9 |
| lymphocyte_count | 1562 | 1.23977 | 2.00912 | 0.02 | 68.51 |
| neutrophil_count | 1565 | 8.72491 | 6.18632 | 0.1 | 68.51 |
| platelet_count | 1565 | 313.638 | 147.163 | 3 | 946 |
| urea | 1567 | 7.8187 | 5.86735 | 1.1 | 96 |
| albumin | 1565 | 30.1994 | 7.0135 | 11 | 48 |
| alkaline_phosphatase | 1554 | 225.833 | 297.57 | 16 | 2944 |
| alanine_transaminase | 1547 | 31.4253 | 50.2142 | 7 | 847 |
| c_reactive_protein | 1532 | 66.9799 | 72.2807 | 4 | 531 |
| lactate_dehydrogenase | 1440 | 497.142 | 427.536 | 30 | 3001 |
| pulse | 1735 | 81.981 | 14.3146 | 40 | 150 |
| ecog | 1748 | 2.56808 | 0.879356 | 0 | 4 |
| global_health | 1741 | 3.17231 | 1.16518 | 1 | 7 |
| karnofsky | 1747 | 53.4058 | 16.6466 | 10 | 100 |
| palliative_performance_scale | 1744 | 53.3257 | 16.0341 | 10 | 100 |
| months_diagnosis_to_terminal_disease | 1738 | 13.6461 | 33.3715 | 0 | 468 |
| fpn_survival_30d | 1409 | 0.513709 | 0.171158 | 0.074064 | 0.9999 |
| clinician_survival_30d | 1748 | 58.4211 | 26.6208 | 0 | 90 |

</details>

### Categorical features

<details>
<summary>Show the table (58 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| abbreviated_mental_test | 1 | 4 or more | 1598 | 91.42 |
| abbreviated_mental_test | 2 | under 4 | 147 | 8.41 |
| abbreviated_mental_test | 3 | &lt;NA> | 3 | 0.17 |
| agreed_survival_estimate | 1 | months or more (56+) | 944 | 54 |
| agreed_survival_estimate | 2 | weeks (14-55) | 679 | 38.84 |
| agreed_survival_estimate | 3 | days (0-13) | 125 | 7.15 |
| anorexia_last_week | 1 | Yes | 924 | 52.86 |
| anorexia_last_week | 2 | No | 823 | 47.08 |
| anorexia_last_week | 3 | &lt;NA> | 1 | 0.06 |
| any_metastases | 1 | Yes | 1479 | 84.61 |
| any_metastases | 2 | No | 269 | 15.39 |
| bone_metastases | 1 | No | 1213 | 69.39 |
| bone_metastases | 2 | Yes | 535 | 30.61 |
| breast_cancer | 1 | No | 1607 | 91.93 |
| breast_cancer | 2 | Yes | 141 | 8.07 |
| clinician_survival_weeks | 1 | more than 12 weeks | 556 | 31.81 |
| clinician_survival_weeks | 2 | 11 - 12 weeks | 218 | 12.47 |
| clinician_survival_weeks | 3 | 7 - 8 weeks | 209 | 11.96 |
| clinician_survival_weeks | 4 | 6 weeks | 158 | 9.04 |
| clinician_survival_weeks | 5 | 9 - 10 weeks | 151 | 8.64 |
| delirium_last_week | 1 | No | 1693 | 96.85 |
| delirium_last_week | 2 | Yes | 54 | 3.09 |
| delirium_last_week | 3 | &lt;NA> | 1 | 0.06 |
| dysphagia_last_week | 1 | No | 1249 | 71.45 |
| dysphagia_last_week | 2 | Yes | 498 | 28.49 |
| dysphagia_last_week | 3 | &lt;NA> | 1 | 0.06 |
| dyspnoea_at_rest_last_week | 1 | No | 1148 | 65.68 |
| dyspnoea_at_rest_last_week | 2 | Yes | 600 | 34.32 |
| fatigue_last_week | 1 | Yes | 1534 | 87.76 |
| fatigue_last_week | 2 | No | 214 | 12.24 |
| liver_metastases | 1 | No | 1248 | 71.4 |
| liver_metastases | 2 | Yes | 500 | 28.6 |
| on_anticancer_treatment | 1 | No | 1521 | 87.01 |
| on_anticancer_treatment | 2 | Yes | 227 | 12.99 |
| oral_intake_last_week | 1 | Moderately reduced | 657 | 37.59 |
| oral_intake_last_week | 2 | Normal | 583 | 33.35 |
| oral_intake_last_week | 3 | Severely reduced | 507 | 29 |
| oral_intake_last_week | 4 | &lt;NA> | 1 | 0.06 |
| pap_risk_group | 1 | A: score 0-5.5, over 70% | 791 | 45.25 |
| pap_risk_group | 2 | B: score 5.6-11.0, 30-70% | 647 | 37.01 |
| pap_risk_group | 3 | &lt;NA> | 189 | 10.81 |
| pap_risk_group | 4 | C: score 11.1-17.5, under 30% | 121 | 6.92 |
| peripheral_oedema | 1 | No | 1104 | 63.16 |
| peripheral_oedema | 2 | Yes | 644 | 36.84 |
| ppi_group | 1 | more than 6 weeks | 896 | 51.26 |
| ppi_group | 2 | shorter than 3 weeks | 430 | 24.6 |
| ppi_group | 3 | shorter than 6 weeks | 420 | 24.03 |
| ppi_group | 4 | &lt;NA> | 2 | 0.11 |
| prostate_cancer | 1 | No | 1595 | 91.25 |
| prostate_cancer | 2 | Yes | 153 | 8.75 |
| setting | 1 | inpatient palliative care unit | 1163 | 66.53 |
| setting | 2 | community palliative care team | 467 | 26.72 |
| setting | 3 | hospital palliative care team | 118 | 6.75 |
| survival_band | 1 | months or more (56+) | 825 | 47.2 |
| survival_band | 2 | weeks (14-55) | 600 | 34.32 |
| survival_band | 3 | days (3-13) | 323 | 18.48 |
| weight_loss_last_month | 1 | Yes | 1147 | 65.62 |
| weight_loss_last_month | 2 | No | 601 | 34.38 |

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
