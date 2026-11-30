---
unique_name: pips2_clinician_survival_predictions
name: 'PiPS2: clinician predictions of survival in palliative care'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
original_source: Other
year: '2021'
collection_period: Aug 2016 - Apr 2018
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://doi.org/10.5522/04/19212984
- https://doi.org/10.1371/journal.pone.0267050
- https://doi.org/10.5522/04/13726900
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: 1,833 adults with incurable cancer newly referred to palliative care in England and Wales (2016-2018), each with the clinician's survival estimate, labs, performance scales and symptoms, and NHS Digital death dates for everyone. A clinical decision correction task: a model starts from the clinician's estimate and the bedside data. The usable table is the 2021 release, not the 2022 one this record was found by.
- Source: PiPS2 (Prognosis in Palliative care Study II), UCL Research Data Repository, CC0, two releases of the same cohort (PROV-6). (a) doi 10.5522/04/13726900, published 2021-03-31 with Stone et al., "Prognostic tools or clinical predictions: Which are better in palliative care?", PLOS ONE 16(4):e0249763 (2021). One xls, 1,833 x 43: `Subject ID`, recruitment setting (inpatient unit 1,241 / community team 468 / hospital team 124), 10 blood values (WBC, lymphocytes, neutrophils, platelets, urea, albumin, ALP, ALT, CRP, LDH; about 233 missing each), pulse, oedema, delirium, oral intake, ECOG, a global health rating, KPS, PPS, months since terminal diagnosis, AMTS, five symptoms, breast and prostate cancer, liver, bone and any metastases, `Patient died (1) or censored (0)`, `days from study entry until died or censored`, plus derived scores (the PaP 30-day group, FPN predictions at 15/30/60 days, PPI groups) and the clinicians' estimate (3 bands, 10 week bands, P(survive 30 days) rounded to tens). Measured on the file: 1,697 deaths; 1,040 by day 60 (56.7%), 727 by day 30; one patient censored before day 60. (b) doi 10.5522/04/19212984, published 2022-04-05 with Stone et al., "The accuracy of clinician predictions of survival in the Prognosis in Palliative care Study II (PiPS2): a prospective observational study", PLOS ONE (doi 10.1371/journal.pone.0267050). One xlsx, 1,833 x 40: the doctor's and nurse's estimates kept separate (days/weeks/months, week bands, P(survive 1/3/7/15/30/60 days)), the clinicians' own characteristics, the agreed MDT estimate and `actual_died_3groups` (<14, 14-55, 56+ days). It has no patient features, no survival days and no id. Its rows are in a different order from (a): the 3-group outcome agrees on 36% of rows, chance level. So (b) cannot be joined to (a) by key; a match on content was not tried. The 2022 paper: "Recruitment occurred between August 2016 and April 2018"; 27 sites; "Dates of death were obtained from NHS Digital"; "minimum follow up of three months".
- Use case: the treating palliative team, shortly after referral, refines its survival estimate (days, weeks or months; P(alive at 30 or 60 days)) to plan care and its place: "prioritising hospice admissions, assessing eligibility for certain benefits, arranging community care" (2022 paper, Discussion, given as general uses). Fit approximate: the papers use the clinicians' estimates as "a benchmark against which to judge the performance of the various prognostic scores", and the correction framing is the curation's. The estimate in (a) is the 2021 paper's CPS: the doctor's estimate, else the nurse's. It was made "shortly after patients were enrolled", by "the attending doctor and nurse", independently. Collection: `Samples: Over Time` (recruited Aug 2016 - Apr 2018), `Time: Lost`. No date ships, and `Subject ID` is sorted by setting (inpatient units on IDs 1-1,241, community teams last), so it gives no recruitment order. `Target: Fixed Delay` (death within a fixed horizon from entry, death dates for all). One row per patient. Type `Clinical Study`.
- Split: by Clinical study [CLI.meets]: the use case is other palliative services, so the Place step. [PLACE.several]: no, because the 27 sites do not ship (setting is a service type, not a place). [PLACE.units]: one row per patient. So leaf L-PLACE.random (Random, `ForcedIIDFromGrouped`, the transfer to another site untested). Open: if the use case is later patients of the same services, [CLI.dated] says no date, the order is lost, and the Forced step applies; whether UCL would release site or recruitment date.
- Siblings and duplicates: found as better data for `support_physician_survival_estimate` (SUPPORT 1989-1994, 8,967 seriously ill inpatients, the physician's 2-month estimate). PiPS2 is smaller but newer, cancer-only and palliative, has death dates for all and two professions' estimates. `2_month_survival_rate_prediction` (`Yes`) keeps the physicians' estimates out by use case. No record of PiPS2 itself (grep for palliative, PiPS and the DOIs). External collections: none found.
- Better data: none found (quick look: the UCL repository's PiPS2 deposits; the PiPS2 HTA report is the same cohort).
- Papers and pages: the two PLOS ONE papers above. 2021 paper: PaP C-statistic 0.771 (n=1,592), FPN C-index 0.684 (n=1,432), PPS 0.757, PPI 0.675 (3 weeks) and 0.655 (6 weeks); PPI 54.2% against CPS 62.5% correct (p<0.001); "none showed superiority to CPS". 2022 paper: MDT categories "accurate on 61.9% of occasions"; for death within a week, PPV 77% (doctors) and 79% (nurses), sensitivity 37% and 35%. Measured here on (a), one column each, no training: the clinician's P(30 days) has ROC AUC 0.816 for death by day 30 and 0.801 for day 60; PPS 0.759 and KPS 0.758 for day 30; FPN 30-day 0.750. In (b) the doctor's P(30 days) scores 0.798 for death before day 56, the nurse's 0.763.
- Metric: one of several. 2022: % correct in 3 categories, PPV and sensitivity, Brier/IPA for the probabilities (its Table 5). 2021: C-statistics and % correct. So the fallback: roc_auc for a binary horizon, log_loss for the source's 3 classes (MET-1, MET-5, MET-8). Inputs: none.
- Risks for /add-dataset:
  - Target: 30 days, 60 days (beside SUPPORT) or the source's 3 classes (days <14 / weeks 14-55 / months 56+; multiclass is thin in the benchmark). The curator chooses.
  - Composites: PaP includes the clinician's prediction and the FPN columns are a published model's output (LEAK-27 does not apply: not fitted on these rows). Drop them or keep them as scores, and say which. PPI is built from PPS and symptoms in the file.
  - The CPS P(30 days) in (a) is rounded to tens. The finer doctor and nurse probabilities are only in (b), which cannot be joined.
  - Blood values are missing for 233 patients, and those died by day 60 more often (73.8% against 54.2%). Plausibly too ill to be bled: check as class-dependent recording, not a leak.
  - `Time to terminal disease` and the symptoms cover the past week or month: they are known at entry.
- Priority: gap 0 (medical, binary; + if the 3-class target is chosen), use case 0 (uses named only in general, the correction framing is ours), source + (two PLOS ONE papers, variable sheets, CC0), shape + (1,833 patients, about 35 mixed features), no known risk.
- Not checked: the PiPS2 HTA report and protocol (sites, why bloods are missing); a content match of the 2022 file to the 2021 rows; no model trained.

Found as better data for `support_physician_survival_estimate` by the data scout of 2026-11-30 (a clinical decision correction task: a clinician's survival estimate as an input, death known for everyone). The secondary-outcomes file (doi:10.5522/04/13726900) is a second release of the same cohort. Not screened yet.
