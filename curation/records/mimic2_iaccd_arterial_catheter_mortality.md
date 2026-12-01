---
unique_name: mimic2_iaccd_arterial_catheter_mortality
name: IACCD
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Unknown'
- 'Target: Fixed Delay'
- Clinical Study
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2016'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://physionet.org/content/mimic2-iaccd/1.0/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 28-day mortality of 1,776 ICU patients with respiratory failure from first-day data, a real triage question with a clean PhysioNet release, but the file is a textbook case study (an exposure-effect question, not a prediction task) and MIMIC-IV holds the same task with far more patients.
- Source: Raffa, "Clinical data from the MIMIC-II database for a case study on indwelling arterial catheters" (v1.0), PhysioNet, published 2016-10-28, for the case study in the book Secondary Analysis of Electronic Health Records (Springer 2016, ch. 16; after Hsu et al., Chest 2015). As published: `full_cohort_data.csv`, 1,776 patients, 46 variables extracted from MIMIC-II by SQL ("recreated for the purpose of the textbook"): exposure `aline_flg` (IAC use), outcomes `day_28_flg`, `hosp_exp_flg`, `icu_exp_flg`, `icu_los_day`, `hospital_los_day`, `mort_day_censored`, `censor_flg`, first-day vitals and labs, severity scores (SAPS I, SOFA), comorbidity flags, `abg_count`; ODC-By 1.0, open (no credentialing, unlike MIMIC-II).
- Use case: at the end of the first ICU day the intensivist or ICU quality team estimates the 28-day death risk for triage and monitoring; fit approximate (the book's own question is whether the IAC changes mortality, a causal question; the prediction task is TabBioMed's). Collection: patients of one hospital system, features from the first ICU day, death within 28 days of admission (`Target: Fixed Delay`); no date is shipped, only the weekday and hour of ICU admission (`day_icu_intime`, `hour_icu_intime`), and the page gives no collection period (`Samples: Unknown`); one row per patient; type Clinical Study.
- Split: leaf L-FORCED.random (Random, `ForcedIIDFromTemporal`) because [CLI.meets] reads later patients of the same clinic, [CLI.dated] finds no date per patient and [ORDER.order] has no order to rebuild; open: whether the use case is another hospital (then L-PLACE.random, one place), and the stationary-relation reading cannot be measured without time.
- Siblings and duplicates: `mimic_iv_icu_in_hospital_mortality_30d` (MIMIC-IV, survival form), `physionet_challenge_2012_icu_mortality`, `gossis_icu_hospital_mortality`, `eicu_collaborative_research_database`; none holds this cohort (grep on mimic2, iaccd, aline). External collections: TabBioMed task #73.
- Better data: MIMIC-IV (https://physionet.org/content/mimiciv/3.1/, Johnson et al. 2023, credentialed, ICU stays 2008-2019, tens of thousands of stays against 1,776), already screened as `mimic_iv_icu_in_hospital_mortality_30d`; GOSSIS and eICU also exist as records. They do not carry the arterial-catheter exposure.
- Papers and pages: PhysioNet page (abstract, data dictionary read); Hsu et al., Chest 2015 (148:1470, not read); the book chapter (not read); TabBioMed (arXiv 2611.23779).
- Metric: none found in the source (the case study fits logistic regression and matched analyses; PhysioNet page and abstract read); TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression), a suite-wide choice (MET-5); inputs none.
- Risks for /add-dataset: `aline_flg` is a treatment that may be placed after the first day, and `hosp_exp_flg`, `icu_exp_flg`, `mort_day_censored`, `censor_flg`, `icu_los_day`, `hospital_los_day` and the whole-stay `abg_count` carry the outcome or the stay (LEAK-10; TabBioMed drops `abg_count`); `sepsis_flg` is constant 0 per the dictionary; the cohort is selected (hemodynamically stable respiratory failure), so the base rate is that of the selection; no time and no hospital column (SPLIT-32).
- Priority: gap 0, use case 0 (approximate), source + (PhysioNet, textbook), shape + (1,776 patients, mixed features), risk - (better data, outcome-bearing columns).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- IACCD: binary; 1776 x 34; domain clinical & healthcare. Indwelling Arterial Catheter Clinical Dataset (IACCD) for 28-day mortality prediction. TabBioMed uses the separately released PhysioNet mimic2-iaccd dataset, available without credentialed access under the Open Data Commons Attribution License v1.0; it does not directly access the credentialed MIMIC-II database. The whole-stay blood-gas test count (abg_count) is excluded from predictors; access: open (ODC-By-1.0, no credentialing); the paper's use: TabBioMed task #73: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: MIMIC-II derived ICU cohort, 1,776 patients; 28-day mortality.
