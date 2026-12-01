---
unique_name: mimic_iv_icu_in_hospital_mortality_30d
name: mimic_iv
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2024'
collection_period: 2008 - 2022
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/mimiciv/3.1/
- https://doi.org/10.1038/s41597-022-01899-x
- https://doi.org/10.13026/kpb9-mt58
- https://github.com/sdening/surv-bench-study
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: a cohort built by Dening et al. from MIMIC-IV v3.1: 54,724 adult first ICU stays at Beth Israel Deaconess lasting 24 hours or more, with demographics and first-24-hour vitals and labs, and in-hospital death within 30 days; a public script on a credentialed database, the same task as the accepted `gossis_icu_hospital_mortality`.
- Source: the database: Johnson et al., "MIMIC-IV, a freely accessible electronic health record dataset", Scientific Data 10:1 (2023), v3.1 on PhysioNet (October 2024, doi 10.13026/kpb9-mt58; admissions 2008-2022), credentialed access (training and a data-use agreement). The cohort: Dening et al.'s script `Data_Preprocessing/run_preprocess_mimic_iv.py` (GitHub sdening/surv-bench-study, read): "Adult (>=18) first ICU stay per patient", "Minimum 24h observation window", event = in-hospital death, time from ICU intime in hours, "Administrative censoring at 30 days (720h)"; features: gender, race, insurance, marital status, admission type, first care unit, means over the first 24 h of seven vitals and twelve labs (creatinine, glucose, haematocrit, haemoglobin, platelets, WBC, potassium, sodium, bicarbonate, BUN, bilirubin, lactate), features with over 50% missing dropped, then rows with any missing value dropped; following Tang et al. (SODEN, arXiv 2008.08637) and Purushotham et al. (J Biomed Inform 83:112-134, 2018). The table is not released (the paper's own remark); we would build it.
- Use case: at 24 hours after ICU admission the intensivist (or a severity score) estimates the patient's risk of dying in hospital, for triage, family conversations and quality benchmarking (the APACHE/SAPS use); the sources name no decision beyond the benchmark, fit approximate. Collection `Samples: Over Time` (stays 2008-2022), `Time: Dated` (shifted dates per stay, with the real 3-year `anchor_year_group` per patient), `Target: Varying Delay` (death or discharge within 30 days); one row per patient (first stay only); type `Dated Event Log`.
- Split: LOG.meets "cases after the data" (later admissions at this hospital) → Order and windows step on `anchor_year_group` (five 3-year groups, about 10,000 stays each) → L-ORDER.windows if three test windows pass; open: the 3-year groups are coarse (a window equals a group), and whether "another hospital" is the use case (then the Place step with one hospital, L-PLACE.random, and `gossis_icu_hospital_mortality` holds that reading).
- Siblings and duplicates: `mimic_iv` (`TBD -> 2nd Tier`, priority 1: the database record, "a relational database with no task of its own"; this is one task on it, not a duplicate); `mimic_iv_ed_triage` (`TBD -> Yes`, another MIMIC-IV task); `gossis_icu_hospital_mortality` (`Yes`, accepted: in-hospital death from the first 24 h of 91,713 eICU stays, the same task on other hospitals); `physionet_challenge_2012_icu_mortality` (`TBD -> 2nd Tier`, MIMIC II, 48 h); `icu_length_of_stay_icu_mortality` (TableShift, MIMIC-III first stays, a mortality target); `eicu_collaborative_research_database`, `hirid_icu` (other ICU databases). External collections: YAIB and the MIMIC-IV extraction benchmarks define similar cohorts.
- Better data: none beyond the accepted `gossis_icu_hospital_mortality` (more stays, 200+ hospitals, the same task; existing record); no new hit.
- Papers and pages: https://physionet.org/content/mimiciv/3.1/; Johnson et al. 2023; https://github.com/sdening/surv-bench-study (the cohort script and config); Purushotham et al. 2018; Tang et al. (SODEN); Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1, tier 2.
- Metric: Purushotham et al. score AUROC for in-hospital mortality (one of their benchmark tasks); Dening et al. score Antolini's C-index, IBS, MAE-PO and X-CAL, several measures (MET-5); so `roc_auc` on in-hospital death within 30 days (MET-1, MET-8); inputs none.
- Risks for /add-dataset: credentialed access: the table can be built but not redistributed (sources_access; a container that ships no data); the cohort conditions on the stay lasting 24 h, whose end is part of the outcome time (define the inclusion at 24 h after intime, LEAK-24); 30-day administrative censoring and discharge before death (discharge to hospice counts as censored, a label definition to check); complete-case deletion biases the cohort (`Selection Bias` to check); the build is ours (`Needs extensive data wrangling`); overlap with the MIMIC-III records in 2008-2012 (one MIMIC task per target, as `mimic_iv` notes).
- Priority: gap 0 (medical, binary, temporal are not thin), use case 0 (approximate; no decision named by the source), source + (the database paper and a public cohort script), shape + (54,724 stays, mixed features, dated), risk - (credentialed build; the same task accepted with `gossis_icu_hospital_mortality`).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- mimic_iv: survival (right-censored time-to-event); paper N=54724, P=66 after one-hot/filters, 91% censored; domain Clinical; original: MIMIC-IV v3.1 (Johnson 2023), adult first ICU stays alive at 24h; in-hospital death within 30 days, features from the first 24h (Tang 2022 / Purushotham 2018 pipeline); access: restricted (PhysioNet credentialed, CITI training, DUA); the paper's use: tier 2, own loader; 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); related records: `mimic_iv` (TBD -> 2nd Tier (same database; record is the database, paper's 24h-features cohort is one derived task)); remarks: Derived table built by the paper; not released (credentialed source).
