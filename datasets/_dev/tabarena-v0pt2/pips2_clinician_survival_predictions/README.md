---
report_format: data-foundry-report-v2
unique_name: pips2_clinician_survival_predictions
container_format: 2
checksum: v2:78314b2b6aa07db8a07ae55ca34ea137b546f5777827a57685798b874c91b513
build:
  uuid: 01a272c1-2782-7350-ba56-be16c7bff725
  checksum: v2:78314b2b6aa07db8a07ae55ca34ea137b546f5777827a57685798b874c91b513
  built_at: '2026-12-14T04:13:11+00:00'
  path: pips2_clinician_survival_predictions/01a272c1-2782-7350-ba56-be16c7bff725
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
  PiPS_Secondaryoutcomes_Nov2020_Plos.xls: 6b42d99fe9cb9e5db477e570d0cb8ca10806ec7cf0c84f6a7870965624bff36f
  PiPS2_validation_PLOS_ONE_20-Oct-2020.xls: 899c42d2bac20abec1345fb1fb77da1e2070a03de94ca7ac32862a0e480ffa65
data:
  n_rows: 1722
  n_features: 37
  dtypes:
    category: 21
    float64: 16
    int64: 1
  n_test_dataset_rows: null
task:
  target: survival_band
  problem_type: multiclass_classification
  metric: log_loss
  metric_origin: fallback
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

    [PLACE.units]. The later-time half, which gives the time basis: [CLI.dated] finds
    no date; [ORDER.order]: the

    IDs run by setting and give no order (the ID does not follow the survivors'' follow-up,
    Spearman 0.07 over

    135 survivors); [FORCED.test] nothing measurable; [FORCED.reason] no person has
    signed a stationary

    relation; [FORCED.risk] answered no by the agent, open for a person; [FORCED.groups]
    one row per patient, so

    the leaf L-FORCED.random (`ForcedIIDFromTemporal`). Limitation, accepted by the
    curator (2026-11-30, kept

    2026-12-01): the score stands for new patients of the 27 services, not for a new
    service or a later period.

    The site, the recruitment date, age, sex and primary site are held by the PiPS2
    group at UCL

    (doi:10.5522/04/13726900) and were not requested; a release keyed by `Subject
    ID` would allow a grouped or

    dated split.'
  n_train:
    min: 1148
    max: 1148
  n_test:
    min: 574
    max: 574
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted: {}
decisions:
- 'Target: the survival band, for patients alive on day 4'
- One column alone, no training
- Patients without bloods
- Inputs from the validation release
- Dropped columns
---

# pips2_clinician_survival_predictions

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Multiclass classification of `survival_band`, scored with `log_loss` on IID splits. 1,722 rows and 37 features. Source: Other (2021).

Built as `01a272c1-2782-7350-ba56-be16c7bff725` on 2026-12-14. See [Build](#build).

## In brief

**Question.** Will a patient with incurable cancer, referred to palliative care and still alive four days later, die within days, weeks or months, given the clinicians' estimates from referral and the findings then?

**Use case.** Four days after referral, once the bloods are back, a palliative care service like those in the study reviews a patient still alive: it refines the survival estimate its team made at referral with the patient's findings, to plan care and its place (hospice admission, community care).

**One row.** One adult with incurable cancer at study entry, recruited by 27 inpatient units, community teams and hospital teams in England and Wales (2016-2018), alive on day 4.

**Predicted.** When the patient dies, counted from study entry: in days (4-13), weeks (14-55) or months or more (56+).

**Known at prediction time.** From entry: the clinician's estimates (the doctor's, else the nurse's) of the chance of surviving 30 days, floored to tens (0 means 0-9%), and in weeks; the agreed estimate (days, weeks or months; one clinician's for about 20 patients); setting, symptoms, performance scales, pulse, a mental test (under 4 includes patients unable to take it), cancer sites, anticancer treatment, bloods when taken, two published points scores.

**What the test data stands for.** Random patients, so the test data stands for new patients of the same services; the move to a service not in the study is untested, a limitation the curator accepted.

**Our changes to the source.** We keep the clinician's estimate as an input, the forecast the model corrects, and drop the 3 patients without one and copies of other columns. Two inputs come from a second release, joined on shared values (2 patients cannot be placed and keep them missing). The prediction is made on day 4, so the 107 patients who died earlier leave.

> **Use case fit: approximate (a stand-in with a known gap).** Inputs come from entry, bloods within 72 hours, all before the day-4 prediction point; the estimates are not refreshed and earlier deaths are not in the task. The PaP score already corrects a clinician's estimate with findings; the source used the estimates as a benchmark. Site, recruitment date, age, sex and primary site, held by the PiPS2 group at UCL, were not requested: a new service is untested.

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
| rows x columns | 1,722 x 38 |
| task.target | survival_band |
| task.problem_type | multiclass_classification |
| task.metric | log_loss |
| task.split_regime | iid |
| task.stratify_on | survival_band |

**Metric**

| field | value |
|---|---|
| name | `log_loss` (standard; takes proba; lower is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | mean of -log p(true class) |
| reason | No single source metric: the 2021 paper reports C-statistics (PaP 0.771, PPS 0.757, FPN C-index 0.684) and the % correct of three bands (CPS 62.5%, PPI 54.2%); the 2022 paper the % correct of three bands, PPV and sensitivity for death within a week, and Brier scores and the IPA for the probabilities (MET-5: no unique original). So the multiclass fallback, log loss over the three bands, as for the other multiclass definitions (curator's decision, 2026-12-01; chosen from the context on 2026-11-30 while the target was death within 30 days). It suits the use case, which acts on the absolute probability of each band (telling a family, a hospice priority, fast-track funding), as the 2022 paper's Brier scores and IPA do. Log loss scores the bands as unordered: a near miss (weeks for days) costs as much as a far one. |

<details>
<summary>Feature types: 14 categorical, 7 ordinal, 0 string, 0 datetime</summary>

- categorical (14): `setting`, `on_anticancer_treatment`, `peripheral_oedema`, `delirium_last_week`, `anorexia_last_week`, `dysphagia_last_week`, `dyspnoea_at_rest_last_week`, `fatigue_last_week`, `weight_loss_last_month`, `breast_cancer`, `prostate_cancer`, `liver_metastases`, `bone_metastases`, `any_metastases`
- ordinal (7): `oral_intake_last_week (Severely reduced < Moderately reduced < Normal)`, `abbreviated_mental_test (under 4 < 4 or more)`, `clinician_survival_weeks (1 week or less < 2 weeks < 3 weeks < 4 weeks < 5 weeks < 6 weeks < 7 - 8 weeks < 9 - 10 weeks < 11 - 12 weeks < more than 12 weeks)`, `pap_risk_group (C: score 11.1-17.5, under 30% < B: score 5.6-11.0, 30-70% < A: score 0-5.5, over 70%)`, `ppi_group (shorter than 3 weeks < shorter than 6 weeks < more than 6 weeks)`, `agreed_survival_estimate (days (0-13) < weeks (14-55) < months or more (56+))`, `survival_band (days (4-13) < weeks (14-55) < months or more (56+))`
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

The first 5 of 1,722 rows of the final frame (random rows: the frame is shuffled); 12 of 38 columns, the target first. Cells are cut at 40 characters.

| survival_band | setting | white_blood_count | lymphocyte_count | neutrophil_count | platelet_count | urea | albumin | alkaline_phosphatase | alanine_transaminase | c_reactive_protein | lactate_dehydrogenase |
|---|---|---|---|---|---|---|---|---|---|---|---|
| weeks (14-55) | hospital palliative care team | 20.8 | 0.35 | 20.08 | 102 | 8.2 | 34 | 21 | 26 | 32 | 321 |
| weeks (14-55) | inpatient palliative care unit | 12.6 | 2.3 | 9.7 | 481 | 6.9 | 20 | 384 | 57 | 71 | 181 |
| days (4-13) | inpatient palliative care unit | 11 | 1.34 | 8.57 | 332 | 17.7 | 27 | 86 | 13 | 113 | 232 |
| months or more (56+) | community palliative care team | 8.1 | 1.1 | 6.6 | 298 | 7.4 | 39 | 62 | 18 | 4 | 176 |
| weeks (14-55) | inpatient palliative care unit | 10.4 | 1.8 | 7.4 | 560 | 4.7 | 28 | 156 | 17 | 45 | 563 |

## Curation notes

We start with `PiPS_Secondaryoutcomes_Nov2020_Plos.xls` (sheet `data`, 1,833 patients x 43 columns; sheet `Variables` the labels) from the UCL Research Data Repository, doi:10.5522/04/13726900, the data of Stone et al. (2021, PLOS ONE 16:e0249763) from the Prognosis in Palliative care Study II (PiPS2), joined with a second release of the same patients for two inputs. We keep 1,722 patients alive on day 4. Model numbers below were measured on the 1,829 patients, from entry and for death within 30 days, before the join and the landmark unless a bullet says otherwise.

- Prediction point: day 4 after study entry (a landmark, curator's decision of 2026-11-30; day 4 rather than day 3, curator's decision of 2026-12-01), with the findings and the clinicians' estimates of entry, "shortly after referral to palliative care services" (2021 paper, Methods), when "the attending doctor and nurse estimated survival of study participants independently" (2021), "shortly after patients were enrolled" (Stone et al. 2022, PLOS ONE 17:e0267050). The estimates are not refreshed at the landmark: the task is a review on day 4 of patients still alive, with what the team recorded at entry. The symptoms cover the past week, weight loss the past month; the blood results are those "available within 72 h of being enrolled in the study" (protocol, Stone et al. 2018, BMC Palliat Care 17:101), so some come up to three days after entry. The days are calendar days between the entry date and the NHS death date, so a death on day 3 lies between about 48 and 96 hours after entry; day 4 is the first day at least 72 hours after entry, so every blood result counted precedes the prediction point and no kept patient is dead at it, the cut 2_month_survival_rate_prediction makes on SUPPORT's day 3. The 107 patients who died on days 0-3 (13 on the day of entry, 31 on day 3) leave the task: a team acts on them before the review.
- Use case: on day 4, the palliative team reviews a patient still alive and refines the survival estimate it made at referral with the patient's findings, for "prioritising hospice admissions, [...] arranging community care" (2022 paper, Discussion). The paper also names "assessing eligibility for certain benefits", left out here: the UK's special rules turn on 6 to 12 months, which no band separates. The clinician's estimate is the input the model corrects (USE-6, LEAK-37), not a comparator as in 2_month_survival_rate_prediction, which keeps SUPPORT's physicians' estimates out because its actor is the user of an objective estimate; here the actor is the team that made the estimate. The Palliative Prognostic score (PaP) is the published precedent for this: it adds the clinician's estimate to findings and bloods (Pirovano et al. 1999). The source compared prognostic scores against the clinicians' estimates; the correction framing is ours, so the fit is approximate.
- The clinician's estimate (`clinician_survival_30d`, the probability of surviving 30 days, and `clinician_survival_weeks`, ten bands) is the 2021 paper's CPS: the doctor's estimate, else the nurse's. The file labels the probability "0, 10, 20, 30, 40,.., 90"; the 2022 release holds the doctor's and the nurse's at 1% resolution (0-100), and taking the doctor's, else the nurse's, floored to tens with 100 put into 90, reproduces this file's counts exactly (171 / 54 / 98 / 88 / 117 / 226 / 226 / 278 / 252 / 320 and 3 missing). So 0 means 0-9%, not certain death, and 90 means 90-100%. We drop the 3 patients without an estimate (USE-7: no estimate to correct; raw IDs 54, 314 and 1469).
- Two inputs from the PiPS2 validation release (`PiPS2_validation_PLOS_ONE_20-Oct-2020.xls`, doi:10.5522/04/13117589, Stone et al. 2021, PLOS ONE 16:e0249297; 1,833 patients x 36 columns; curator's decision, 2026-11-30): `on_anticancer_treatment`, whether the patient was receiving non-hormonal systemic anticancer treatment (225 of the kept; the release's `therapies_excl` is 1 for 230 patients and blank for the rest, read as No; collected at enrolment with "the nature of on-going cancer treatment", 2021 validation paper, Methods), and `agreed_survival_estimate`, the release's `mdt_3categories`, the agreed multi-professional estimate (AMPES: "The attending doctor and nurse independently estimated survival. When they agreed, this was deemed as the AMPES. When estimates were initially discordant, the doctor and nurse discussed, and the consensus prediction was regarded as the AMPES"), in the paper's bands: days (0-13), weeks (14-55), months or more (56+). For about 20 patients it is not a consensus: its counts (188 / 696 / 947, 2 blank) match the 2022 release's fallback column `mdt_predictdeath` ("MDT final_if agreed use this, only one estimate use this, if no agreed survival estimate use hiearchy doctor > nurse", 189 / 693 / 948) rather than its consensus `mdt_agreed` (183 / 683 / 943, 24 blank), so for those patients it is one clinician's estimate. Both inputs are known to the team at entry (USE-6). The releases' patient IDs were shuffled separately, so the patients are matched on the values both share, the key: the ten blood values (rounded to 3 decimals), pulse and 14 coded findings (setting, ECOG, global health, the mental test, five symptoms, breast and prostate cancer, liver, bone and any metastases), built from the raw values before cleaning. Three rules place a patient: (1) 1,828 of the 1,833 hold a key the release holds once; (2) a key both releases hold twice gives the two patients the release's values when both release rows hold the same values: raw IDs 828 and 909 (both rows: agreed estimate days, no treatment; curator's decision, 2026-12-01); (3) a patient whose key the release does not hold takes the one release row that differs in a single key field, when every other release row differs in 10 or more: raw ID 449 (alkaline phosphatase 1067 here, 4067 in the release; the next nearest row differs in 10 fields; curator's decision, 2026-12-01). The pair 406 and 512 shares a key whose two release rows differ (agreed estimate weeks against days), so neither patient is known to own either row: both are kept with the two inputs missing, as any other missing secondary input stays missing (USE-7; curator's decision, 2026-12-01, which reverses the drop of 2026-11-30; they died on days 5 and 7, both in the days band). The release's survival bands agree with `days_followed` on every placed patient but raw ID 1754 (censored on day 4, not shipped), and among the 207 patients without bloods matched one to one, keyed only on pulse and the coded findings, they agree on every one against 39.7% when the links are permuted, so the links are right. `setting` is part of the key, not a check. Not taken from that release: its survival bands (outcome) and the PiPS-A and PiPS-B scores, fitted models' predictions (bullet on the published scores). On the 1,824 linked patients (3 folds x 10), the treatment flag improves log loss on 22 of 30 splits (logistic regression) and 21 (LightGBM), the agreed estimate on 25 and 28. Treated patients died within 30 days in 20% of cases against 42%, lower in every setting.
- Target `survival_band` (curator's decision, 2026-11-30): when the patient dies, counted from study entry, in the bands of the PiPS2 validation paper and of the agreed estimate: days (4-13, after the landmark), weeks (14-55) or months or more (56 and later, or alive), worst first. 296, 601 and 825 of the 1,722 kept. Every survivor but one was followed at least 90 days, so every band is known. The clinician's 30-day probability and the PaP's 30-day groups stay as inputs: they forecast a neighbouring quantity. Alternatives were death within 30 or 60 days and the bands from entry (decision table).
- We drop the one patient censored before day 56 (raw ID 1754, a hospital team's patient censored on day 4): the outcome is unknown. Every other survivor was followed at least 90 days (death dates from NHS Digital, follow-up "at least three months after the last participant had been recruited").
- Patients who died before day 4 (107, 13 of them on the day of entry) leave the task with the landmark; the clinicians gave 72 of them a 0-9% chance of surviving 30 days.
- Dropped as copies: `clinician_survival_30d_band` (the 30-day probability cut at 30 and 70, no disagreement on any row), `clinician_survival_3_groups` (the weeks estimate cut at 3 and 6 weeks, no disagreement), `fpn_survival_15d` and `fpn_survival_60d` (the FPN's survival at 15 and 60 days, Spearman 1.000 with the 30-day value: one linear predictor).
- The published prognostic scores, one reason (curator's decision, 2026-12-01): a score the clinician adds up as part of the bedside assessment stays as an input; a fitted model's prediction does not (CLEAN-6, as `gossis_icu_hospital_mortality` dropped APACHE IVa's death probabilities and `2_month_survival_rate_prediction` SUPPORT's `surv2m`, `surv6m` and `sps`). Kept, all known at entry (USE-6; LEAK-27 does not apply, none is fitted on these patients): `pap_risk_group`, the Palliative Prognostic score's three groups (dyspnoea, anorexia, KPS, the clinician's estimate, white count and lymphocyte share; Pirovano et al. 1999); `ppi_group`, the Palliative Prognostic Index's three groups (PPS, oral intake, oedema, dyspnoea at rest, delirium; Morita et al. 1999). The file holds only the PaP and PPI groups, not their points. They add nothing measurable: with them, logistic regression scores -0.0008 ROC AUC (SE 0.0002) and gradient boosting -0.0003 (SE 0.0005), 30 splits (3 folds x 10). The PaP group is missing for 181 kept patients: it needs bloods. Kept missing. Left out: `fpn_survival_30d`, the Feliu Prognostic Nomogram's predicted 30-day survival (ECOG, albumin, LDH, lymphocytes, time from diagnosis to terminal disease; Feliu et al. 2011): a nomogram is a regression fitted on another cohort, drawn as a chart, so its output is a fitted model's prediction like PiPS-A and PiPS-B, and its five inputs are features (curator's decision, 2026-12-01; the source column is "FPN model - predicted survival at 30days"). PiPS-A and PiPS-B (validation release), logistic models fitted on the PiPS1 cohort and released as 14- and 56-day log odds and as days / weeks / months, the target's own bands; they are a fitted model's prediction from inputs the file already has, not a score added up at the bedside. SUPPORT also dropped `aps`, the APACHE III physiology score, a points score; it differs in that SUPPORT's documentation advises against it and the study staff computed it from day-3 physiology as an input of SUPPORT's own model, not the treating clinician as part of the assessment. Gain was not the reason: with PiPS-A and PiPS-B logistic regression scored better on 15 of 30 splits, LightGBM on 12 (1,824 linked patients, death within 30 days).
- Bloods missing, kept with a note (LEAK-10; the landmark of review issue 1, curator's decisions of 2026-11-30 and 2026-12-01). The blood results count when "available within 72 h of being enrolled" (protocol); the sources state that window for patients without capacity, whose bloods were recorded only when taken for routine care, while for the others the protocol says "Data were collected at a single time point" and "a fresh blood specimen must have been taken", with no window. Day 4 lies past the 72 hours either way. The results are missing for whole patients: 155 of the 1,722 kept have none (120 in inpatient units), and those died in the days band in 39.4% of cases against 15.0% of the others, so the gap carries some of the outcome (marker `Class-dependent Recording` on the record). Capacity is not a column, but `abbreviated_mental_test` stands in for it: the protocol scores patients without capacity 0, so "under 4" holds them (208 of the file's patients score under 4, against the 223 enrolled without capacity, 2021 paper). Of the 155 kept without bloods, 81 score under 4, 72 score 4 or more and 2 are not scored: about half the gap are patients with capacity, for whom the file gives no reason. The traceable part shows no gain on the shipped task (logistic regression on all features, 30 splits, log loss): a no-bloods flag changes it by +0.0010 (SE 0.0005, lower on 12 of 30 splits), a flag for no bloods with a mental test of 4 or more by +0.0005 (15 of 30). The values themselves carry the patient's state at entry: dropping the bloods, PaP and FPN costs logistic regression 0.014 log loss (28 of 30) and 0.016 ROC AUC (30 of 30), LightGBM 0.024 ROC AUC (measured from entry for death within 30 days, before seven impossible lab cells were set missing). Revisit if the capacity flag or the draw dates are released.
- Impossible lab values set missing (CLEAN-11): LDH 1.3, 3.1 and 3.2 U/L on three inpatient rows (the next value is 30, the middle half 251-571; likely another unit, not converted as it is unconfirmed) and their `fpn_survival_30d`, computed from them; a white count of 0 on a row with every other blood value missing. Lab floors and caps stay as published (ALT 7, CRP 4, LDH 3001 for "> 3000"), as do 12 kept rows whose lymphocyte and neutrophil counts together exceed the white count; one of them (raw ID 191, an inpatient unit's patient) has lymphocytes and neutrophils both 68.51 with a white count of 135, most likely a copied cell, kept as published.
- Better than the clinician on log loss (TP-4) (measured before seven impossible lab cells were set missing: three LDH values, their FPN and one white count): against the death rate of each of the clinician's ten weeks levels (training rows, log loss 0.4979), logistic regression on all features scores 0.4598 (7.7% lower, ahead on 29 of 30 splits) and 0.4454 without missing-value indicators (10.5%, 29 of 30); untuned LightGBM scores 0.5624, worse than the rates, from overconfident probabilities on about 1,200 training rows (its ROC AUC 0.850 and the within-level ranking show the signal). 30 splits (3 folds x 10), all 1,829 patients. After the join, before the landmark and for death within 30 days (1,824 patients, 30 splits, log loss): logistic regression on all features scores 0.435 against the death rates of the clinician's weeks levels 0.498 (12.6% lower), of the agreed estimate's three levels 0.501 (13.2%) and of the two crossed 0.489 (11.0%), ahead on 30 of 30 splits each. On the shipped task (1,722 patients alive on day 4, three bands, the shipped 30 splits, log loss; measured 2026-12-01; logistic regression on all features with median imputation and scaling): the strongest clinician baseline is a logistic regression fitted on the three clinician columns alone (the 30-day probability, the weeks estimate and the agreed estimate), 0.831, ahead of the band shares of the clinician's weeks levels, 0.846. Logistic regression scores 0.757 at C=0.03 (8.9% below the clinician-only fit, ahead on 30 of 30 splits), 0.771 at C=0.3 (7.3%, 30 of 30) and 0.775 at C=1 (6.7%, 29 of 30); LightGBM with 200 trees, learning rate 0.03 and 15 leaves scores 0.791 (4.8%, 28 of 30). Default LightGBM (100 trees, 31 leaves) scores 0.969, worse than the clinician-only fit on every split, from overconfident probabilities on about 1,148 training rows. The class shares score 1.023. The figures recorded on 2026-11-30 for the day-3 task (logistic regression 0.771, LightGBM 0.759, 7.3-11.1% below the clinicians' level shares) did not name their settings and are replaced by these.
- Note: the number of decimals written for the white cell counts and CRP follows the recruiting service's laboratory (CRP has a decimal for 86 of 424 community patients and 24 of 1,021 inpatients), so alone it scores ROC AUC 0.61 (leak probe), through the setting. Within a setting it scores 0.50-0.57, and adding it to logistic regression on all features changes ROC AUC by +0.0001 (SE 0.0003, 30 splits). Not a recording by class (LEAK-13); kept as published.
- `pap_risk_group`: the file labels group B "30%-40%: score 5.6-11.0"; PaP group B is a 30-70% chance of surviving 30 days (scores 5.6-11.0), so we decode it as such. Ordinal, worst group first.
- `subject_id` dropped: the IDs run by recruitment setting (inpatient units 1-1,241, community teams 1,242-1,709, hospital teams 1,710-1,833), so they give no recruitment order and tell the setting, which ships as `setting`.
- `months_diagnosis_to_terminal_disease` is the FPN's "time from diagnosis to terminal disease" in months (the file: "Time to terminal disease - months"), 0 to 468.
- Ordinal scales (CLEAN-14): oral intake, the mental test (under 4, 4 or more; under 4 includes the patients without capacity, whom the protocol scores 0, as the PiPS models use it), the clinician's weeks estimate, and the PaP and PPI groups. ECOG (0-4) and the global health rating (1 very poor to 7 excellent) are numbers: the file gives words only for the ends of the rating.
- Yes/no fields decoded to words; `prostate_cancer` and `any_metastases` are 0/1 in the file.
- Not read: the 2022 release (doi:10.5522/04/19212984, the data of Stone et al. 2022, PLOS ONE 17:e0267050), the same 1,833 patients with the doctor's and nurse's estimates kept apart (probabilities of surviving 1, 3, 7, 15, 30 and 60 days), the clinicians' characteristics and the agreed estimate. It holds no patient features, no survival days and no ID, and its rows are in another order (its three-band outcome agrees with this file's on 36% of rows, chance level), so it cannot be joined (it was read once to check the meaning of `clinician_survival_30d` and of the agreed estimate, above).
- No duplicate rows; no two patients share all features.
- Time basis: ForcedIIDFromTemporal: patients were recruited from August 2016 to April 2018 and no date ships; the IDs run by setting, not by recruitment, so the order is lost. For a stable relation: under two years of one study, one protocol and one outcome source (NHS Digital). Against: nothing in the file can test it. A dated release would test patients recruited later.
- Group basis: ForcedIIDFromGrouped: the use case is palliative services in general, which whole services held out would stand for, but the 27 recruiting sites are not in the file: `setting` is the type of service (inpatient unit, community team, hospital team), three kinds, not places. So the split is random over patients, one row each; every test fold holds patients of services seen in training: with about 68 patients per site, almost every one of the 27 sites has patients on both sides. No site can be rebuilt (the IDs are shuffled within a setting, and the laboratories' decimal patterns agree between neighbouring IDs no more than at random; blocks of about 68 IDs within a setting, as pseudo-sites, score as random splits do). Holding out one kind of service, on the three bands in log loss (measured on the day-3 task, 2026-12-01), costs -0.006 to +0.063 against random training rows of the same size scored on the same patients (logistic regression C=0.1 and LightGBM with 8 leaves, 10 halves), or +5% to +16% for LightGBM with 7 leaves (community teams +16%, inpatient units +13%, hospital teams +5%). Most of it is the shift in the bands' shares between services, which hurts the clinician's levels too: LightGBM stays below the clinician's levels in every held-out setting, logistic regression not on the hospital teams (0.968 against 0.952). So the score is likely optimistic for a new service, by an amount the file cannot measure for a single site.

## Splits

Repeated 3-fold cross-validation over the rows, stratified on `survival_band`: 10 repeat(s) x 3 folds, 30 splits, the repeats set by the 1,722 rows (SPLIT-33).

Random patients, stratified on the outcome, on the forced leaf L-PLACE.random: the use case is other
palliative services [CLI.meets], the sites do not ship [PLACE.several], and a patient has one row
[PLACE.units]. The later-time half, which gives the time basis: [CLI.dated] finds no date; [ORDER.order]: the
IDs run by setting and give no order (the ID does not follow the survivors' follow-up, Spearman 0.07 over
135 survivors); [FORCED.test] nothing measurable; [FORCED.reason] no person has signed a stationary
relation; [FORCED.risk] answered no by the agent, open for a person; [FORCED.groups] one row per patient, so
the leaf L-FORCED.random (`ForcedIIDFromTemporal`). Limitation, accepted by the curator (2026-11-30, kept
2026-12-01): the score stands for new patients of the 27 services, not for a new service or a later period.
The site, the recruitment date, age, sex and primary site are held by the PiPS2 group at UCL
(doi:10.5522/04/13726900) and were not requested; a release keyed by `Subject ID` would allow a grouped or
dated split.

10 repeat(s) x 3 fold(s) with seed 4267; train 1,148 rows, test 574 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

<details>
<summary>Show all 30 splits</summary>

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 1148 | 574 |
| 0 | 1 | 1148 | 574 |
| 0 | 2 | 1148 | 574 |
| 1 | 0 | 1148 | 574 |
| 1 | 1 | 1148 | 574 |
| 1 | 2 | 1148 | 574 |
| 2 | 0 | 1148 | 574 |
| 2 | 1 | 1148 | 574 |
| 2 | 2 | 1148 | 574 |
| 3 | 0 | 1148 | 574 |
| 3 | 1 | 1148 | 574 |
| 3 | 2 | 1148 | 574 |
| 4 | 0 | 1148 | 574 |
| 4 | 1 | 1148 | 574 |
| 4 | 2 | 1148 | 574 |
| 5 | 0 | 1148 | 574 |
| 5 | 1 | 1148 | 574 |
| 5 | 2 | 1148 | 574 |
| 6 | 0 | 1148 | 574 |
| 6 | 1 | 1148 | 574 |
| 6 | 2 | 1148 | 574 |
| 7 | 0 | 1148 | 574 |
| 7 | 1 | 1148 | 574 |
| 7 | 2 | 1148 | 574 |
| 8 | 0 | 1148 | 574 |
| 8 | 1 | 1148 | 574 |
| 8 | 2 | 1148 | 574 |
| 9 | 0 | 1148 | 574 |
| 9 | 1 | 1148 | 574 |
| 9 | 2 | 1148 | 574 |

</details>

## Decisions

### 1. Target: the survival band, for patients alive on day 4

The bands the team plans in and the agreed estimate's form (curator's decision, 2026-11-30); the landmark at day 4 puts every blood result before the prediction point. 30 and 60 days and the bands from entry were the alternatives. Patients with a clinician's estimate.

| index | definition | patients with a known outcome | positives or classes |
|---|---|---|---|
| three bands from day 4 (shipped) | alive on day 4; death on days 4-13 / 14-55 / later or alive | 1722 | days (4-13) 296, weeks (14-55) 601, months or more (56+) 825 |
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

The treatment flag and the agreed estimate, joined on the values both releases share; the 2 patients who cannot be placed keep them missing. Kept patients: the share of each band by level.

| input | level | days (4-13) | weeks (14-55) | months or more (56+) | patients |
|---|---|---|---|---|---|
| on_anticancer_treatment | No | 0.181 | 0.374 | 0.445 | 1495 |
| on_anticancer_treatment | Yes | 0.102 | 0.187 | 0.711 | 225 |
| on_anticancer_treatment | nan | 1 | 0 | 0 | 2 |
| agreed_survival_estimate | days (0-13) | 0.682 | 0.262 | 0.056 | 107 |
| agreed_survival_estimate | months or more (56+) | 0.033 | 0.268 | 0.7 | 942 |
| agreed_survival_estimate | nan | 1 | 0 | 0 | 2 |
| agreed_survival_estimate | weeks (14-55) | 0.283 | 0.478 | 0.238 | 671 |
| linked of the release's 1,833 | patients | nan | nan | nan | 1829 |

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
| fpn_survival_30d | a fitted model's prediction: the Feliu Prognostic Nomogram's 30-day survival, a… |

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


## Data checks

### Feature summary

<details>
<summary>Show the table (38 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| pap_risk_group | category | 181 | 10.51 | 3 | A: score 0-5.5, over 70%, B: score 5.6-11.0, 30-70%, C: score 11.1-17.5, under … |
| abbreviated_mental_test | category | 2 | 0.12 | 2 | 4 or more, under 4 |
| ppi_group | category | 2 | 0.12 | 3 | more than 6 weeks, shorter than 6 weeks, shorter than 3 weeks |
| on_anticancer_treatment | category | 2 | 0.12 | 2 | No, Yes |
| agreed_survival_estimate | category | 2 | 0.12 | 3 | months or more (56+), weeks (14-55), days (0-13) |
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
| survival_band | category | 0 | 0 | 3 | months or more (56+), weeks (14-55), days (4-13) |
| lactate_dehydrogenase | float64 | 298 | 17.31 | 658 | 3001.0, 235.0, 251.0, 317.0, 188.0, 228.0, 219.0, 200.0, 407.0, 243.0 |
| c_reactive_protein | float64 | 208 | 12.08 | 382 | 4.0, 5.0, 6.0, 11.0, 15.0, 7.0, 19.0, 45.0, 9.0, 13.0 |
| alanine_transaminase | float64 | 193 | 11.21 | 141 | 7.0, 10.0, 12.0, 9.0, 11.0, 15.0, 19.0, 13.0, 20.0, 17.0 |
| alkaline_phosphatase | float64 | 185 | 10.74 | 459 | 93.0, 85.0, 80.0, 101.0, 89.0, 84.0, 87.0, 81.0, 110.0, 108.0 |
| lymphocyte_count | float64 | 178 | 10.34 | 242 | 0.9, 0.7, 0.8, 1.1, 0.6, 1.0, 1.3, 1.2, 0.5, 0.4 |
| neutrophil_count | float64 | 175 | 10.16 | 732 | 5.5, 7.7, 4.6, 5.6, 7.3, 7.1, 4.4, 4.2, 8.4, 6.6 |
| platelet_count | float64 | 175 | 10.16 | 541 | 348.0, 278.0, 215.0, 274.0, 307.0, 246.0, 189.0, 291.0, 206.0, 255.0 |
| albumin | float64 | 175 | 10.16 | 38 | 29.0, 30.0, 32.0, 34.0, 35.0, 31.0, 26.0, 33.0, 28.0, 36.0 |
| white_blood_count | float64 | 174 | 10.1 | 262 | 6.4, 6.1, 7.1, 5.5, 9.1, 7.5, 10.5, 8.9, 7.9, 10.6 |
| urea | float64 | 173 | 10.05 | 214 | 4.7, 5.0, 4.5, 4.4, 5.7, 5.2, 5.6, 4.3, 6.5, 4.8 |
| pulse | float64 | 13 | 0.75 | 82 | 80.0, 84.0, 72.0, 88.0, 78.0, 82.0, 76.0, 90.0, 68.0, 64.0 |
| months_diagnosis_to_terminal_disease | float64 | 10 | 0.58 | 101 | 0.0, 12.0, 1.0, 24.0, 3.0, 36.0, 6.0, 4.0, 2.0, 7.0 |
| global_health | float64 | 7 | 0.41 | 7 | 3.0, 2.0, 4.0, 5.0, 1.0, 6.0, 7.0 |
| palliative_performance_scale | float64 | 3 | 0.17 | 10 | 50.0, 60.0, 70.0, 40.0, 30.0, 80.0, 20.0, 90.0, 10.0, 100.0 |
| karnofsky | float64 | 1 | 0.06 | 10 | 50.0, 60.0, 70.0, 40.0, 30.0, 80.0, 20.0, 90.0, 10.0, 100.0 |
| clinician_survival_30d | float64 | 0 | 0 | 10 | 90.0, 70.0, 80.0, 60.0, 50.0, 40.0, 0.0, 20.0, 30.0, 10.0 |
| ecog | int64 | 0 | 0 | 5 | 3, 2, 1, 4, 0 |

</details>

### Target distribution

| survival_band | count | pct |
|---|---|---|
| months or more (56+) | 825 | 47.91 |
| weeks (14-55) | 601 | 34.9 |
| days (4-13) | 296 | 17.19 |

### Numeric features

<details>
<summary>Show the table (17 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| white_blood_count | 1548 | 11.0269 | 8.37725 | 0.3 | 138.9 |
| lymphocyte_count | 1544 | 1.23815 | 2.0174 | 0.02 | 68.51 |
| neutrophil_count | 1547 | 8.69955 | 6.16897 | 0.1 | 68.51 |
| platelet_count | 1547 | 314.296 | 147.14 | 3 | 946 |
| urea | 1549 | 7.77986 | 5.81498 | 1.1 | 96 |
| albumin | 1547 | 30.265 | 6.97841 | 11 | 48 |
| alkaline_phosphatase | 1537 | 226.271 | 298.466 | 16 | 2944 |
| alanine_transaminase | 1529 | 31.2335 | 49.8209 | 7 | 847 |
| c_reactive_protein | 1514 | 66.09 | 71.8799 | 4 | 531 |
| lactate_dehydrogenase | 1424 | 494.864 | 426.206 | 30 | 3001 |
| pulse | 1709 | 81.9432 | 14.294 | 40 | 150 |
| ecog | 1722 | 2.55285 | 0.873688 | 0 | 4 |
| global_health | 1715 | 3.193 | 1.15566 | 1 | 7 |
| karnofsky | 1721 | 53.8059 | 16.3104 | 10 | 100 |
| palliative_performance_scale | 1719 | 53.6707 | 15.7642 | 10 | 100 |
| months_diagnosis_to_terminal_disease | 1712 | 13.6776 | 33.5337 | 0 | 468 |
| clinician_survival_30d | 1722 | 59.0244 | 26.1911 | 0 | 90 |

</details>

### Categorical features

<details>
<summary>Show the table (60 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| abbreviated_mental_test | 1 | 4 or more | 1582 | 91.87 |
| abbreviated_mental_test | 2 | under 4 | 138 | 8.01 |
| abbreviated_mental_test | 3 | &lt;NA> | 2 | 0.12 |
| agreed_survival_estimate | 1 | months or more (56+) | 942 | 54.7 |
| agreed_survival_estimate | 2 | weeks (14-55) | 671 | 38.97 |
| agreed_survival_estimate | 3 | days (0-13) | 107 | 6.21 |
| agreed_survival_estimate | 4 | &lt;NA> | 2 | 0.12 |
| anorexia_last_week | 1 | Yes | 910 | 52.85 |
| anorexia_last_week | 2 | No | 811 | 47.1 |
| anorexia_last_week | 3 | &lt;NA> | 1 | 0.06 |
| any_metastases | 1 | Yes | 1457 | 84.61 |
| any_metastases | 2 | No | 265 | 15.39 |
| bone_metastases | 1 | No | 1193 | 69.28 |
| bone_metastases | 2 | Yes | 529 | 30.72 |
| breast_cancer | 1 | No | 1583 | 91.93 |
| breast_cancer | 2 | Yes | 139 | 8.07 |
| clinician_survival_weeks | 1 | more than 12 weeks | 555 | 32.23 |
| clinician_survival_weeks | 2 | 11 - 12 weeks | 218 | 12.66 |
| clinician_survival_weeks | 3 | 7 - 8 weeks | 207 | 12.02 |
| clinician_survival_weeks | 4 | 6 weeks | 159 | 9.23 |
| clinician_survival_weeks | 5 | 9 - 10 weeks | 151 | 8.77 |
| delirium_last_week | 1 | No | 1667 | 96.81 |
| delirium_last_week | 2 | Yes | 54 | 3.14 |
| delirium_last_week | 3 | &lt;NA> | 1 | 0.06 |
| dysphagia_last_week | 1 | No | 1242 | 72.13 |
| dysphagia_last_week | 2 | Yes | 479 | 27.82 |
| dysphagia_last_week | 3 | &lt;NA> | 1 | 0.06 |
| dyspnoea_at_rest_last_week | 1 | No | 1137 | 66.03 |
| dyspnoea_at_rest_last_week | 2 | Yes | 585 | 33.97 |
| fatigue_last_week | 1 | Yes | 1509 | 87.63 |
| fatigue_last_week | 2 | No | 213 | 12.37 |
| liver_metastases | 1 | No | 1230 | 71.43 |
| liver_metastases | 2 | Yes | 492 | 28.57 |
| on_anticancer_treatment | 1 | No | 1495 | 86.82 |
| on_anticancer_treatment | 2 | Yes | 225 | 13.07 |
| on_anticancer_treatment | 3 | &lt;NA> | 2 | 0.12 |
| oral_intake_last_week | 1 | Moderately reduced | 653 | 37.92 |
| oral_intake_last_week | 2 | Normal | 580 | 33.68 |
| oral_intake_last_week | 3 | Severely reduced | 488 | 28.34 |
| oral_intake_last_week | 4 | &lt;NA> | 1 | 0.06 |
| pap_risk_group | 1 | A: score 0-5.5, over 70% | 789 | 45.82 |
| pap_risk_group | 2 | B: score 5.6-11.0, 30-70% | 643 | 37.34 |
| pap_risk_group | 3 | &lt;NA> | 181 | 10.51 |
| pap_risk_group | 4 | C: score 11.1-17.5, under 30% | 109 | 6.33 |
| peripheral_oedema | 1 | No | 1089 | 63.24 |
| peripheral_oedema | 2 | Yes | 633 | 36.76 |
| ppi_group | 1 | more than 6 weeks | 893 | 51.86 |
| ppi_group | 2 | shorter than 6 weeks | 416 | 24.16 |
| ppi_group | 3 | shorter than 3 weeks | 411 | 23.87 |
| ppi_group | 4 | &lt;NA> | 2 | 0.12 |
| prostate_cancer | 1 | No | 1569 | 91.11 |
| prostate_cancer | 2 | Yes | 153 | 8.89 |
| setting | 1 | inpatient palliative care unit | 1140 | 66.2 |
| setting | 2 | community palliative care team | 466 | 27.06 |
| setting | 3 | hospital palliative care team | 116 | 6.74 |
| survival_band | 1 | months or more (56+) | 825 | 47.91 |
| survival_band | 2 | weeks (14-55) | 601 | 34.9 |
| survival_band | 3 | days (4-13) | 296 | 17.19 |
| weight_loss_last_month | 1 | Yes | 1131 | 65.68 |
| weight_loss_last_month | 2 | No | 591 | 34.32 |

</details>

## Build

| field | value |
|---|---|
| uuid | 01a272c1-2782-7350-ba56-be16c7bff725 |
| checksum | v2:78314b2b6aa07db8a07ae55ca34ea137b546f5777827a57685798b874c91b513 |
| built_at | 2026-12-14T04:13:11+00:00 |
| path | pips2_clinician_survival_predictions/01a272c1-2782-7350-ba56-be16c7bff725 |
| data_foundry_version | 0.0.5 |
| git_sha | 6f5006b8f83a823045a5c6aca8f830f1bc8f8cf8 |
| libraries | {'python': '3.12.3', 'pandas': '2.3.3', 'numpy': '2.1.3', 'pyarrow': '20.0.0', 'scikit-learn': '1.7.2', 'polars': '1.41.1'} |
