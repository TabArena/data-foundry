---
unique_name: nchs_infant_death_after_apgar
name: 'NCHS linked birth/infant death: infant death after the 5-minute Apgar'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- Dated Event Log
original_source: GOV Website
collection_period: '2022'
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.cdc.gov/nchs/nvss/linked-birthinfant-death-data.htm
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/DVS/period-cohort-linked/
- https://ftp.cdc.gov/pub/Health_Statistics/nchs/Dataset_Documentation/DVS/period-cohort-linked/23PE22CO_linkedUG.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and a one-off test on the public files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> 2nd Tier`, priority 2: infant death within a year with the 5-minute Apgar score as an input, on the NCHS linked birth/infant death cohort file; models beat Apgar's own death rates by 14-18% log loss, but about 84% of that gain comes from gestational age, birth weight, plurality and sex, the known prematurity story, and the Apgar is a structured score, not a decision.
- Source: NCHS, National Vital Statistics System, 2023 period / 2022 birth cohort linked birth/infant death public-use files (ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/DVS/period-cohort-linked/; user guide 23PE22CO_linkedUG.pdf). As published: fixed-width birth records with the death record appended for infants who died; the cohort denominator holds 3,667,758 US-resident births of 2022 and 20,268 linked infant deaths; "The 2022 cohort linked file ... includes 20,299 linked infant death records and 282 unlinked infant death records (98.6% linked, 1.4% unlinked)" (by occurrence). Fields include APGAR5 ("Five Minute APGAR Score", 0-10), APGAR10 (ten-minute score), birth month (DOB_MM) and time of birth; no 1-minute Apgar, no day of birth and no geography ("for public-use files from 2005 forward, geographic detail such as state of birth/death is not included"). Linked files exist for birth cohorts 1983-1991 and 1995-2015 and period/cohort pairs since 2017.
- Task as tested (one-off test, 2026-11-30, a random 600,000 births, 3,349 deaths): features known at birth only; dropped as decided after the Apgar: abnormal conditions of the newborn (ventilation, NICU admission, surfactant, antibiotics, seizures), transfer, infant living at the time of report (a leak), breastfeeding, maternal morbidity and everything from the death record; congenital anomalies kept only where visible at birth.
- Use case: in the delivery room, after the 5-minute Apgar, the newborn team estimates the infant's risk of death to decide on monitoring and transfer to intensive care, refining the Apgar with gestational age, birth weight and the pregnancy (USE-6: the score is the attendant's assessment, made before the outcome); fit approximate: the Apgar describes the newborn's condition and is not meant to predict an individual death, and the decisions it informs (NICU, ventilation) are themselves in the file and dropped as after the prediction point. Collection: births over 2022 with the month recorded; death within 365 days of birth (a fixed horizon); no entity recurs identifiably; type `Dated Event Log`.
- Split: leaf L-ORDER.windows (Temporal, windows on the birth month or the cohort year) because the use case predicts for later births (LOG.meets) and the month is recorded (ORDER.order); open: one cohort year gives 12 months and a one-year outcome horizon, so a forward split needs several cohort files (the 2017-2022 cohorts share the 2003 certificate) or windows within the year with the gap the horizon sets (SPLIT-10, SPLIT-14).
- Siblings and duplicates: `nchs_natality_birth_weight` (`TBD -> Yes`, priority 2; the natality files, birth weight from early-pregnancy items) and `nvss_natality_pregnancy_outcomes` (unscreened): the same births, other targets (PROV-7); `jnu_ctg_fetal_wellbeing` (fetal monitoring, other data); this run's correction tasks `nhamcs_ed_death_after_triage`, `cbis_ddsm`; `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30). External collections: none found.
- Better data: none found (quick look by the data scout of 2026-11-30): the NCHS file is the public linked birth-death file; Brazil's SINASC-SIM linkage is not public; Norway not searched.
- Papers and pages: the 2022 cohort user guide (read 2026-11-30); NCHS Data Users Agreement (cdc.gov/nchs/data_access/restrictions.htm): "Use the data in this dataset for statistical reporting and analysis only", "Make no attempt to learn the identity of any person or establishment", no linkage with identifiable data, no research on re-identification (no criterion against a benchmark use, EV-4).
- Metric: none set by the source (NCHS publishes rates), so the fallback `roc_auc` (MET-1); log loss also against the Apgar's rates (TP-4); inputs none.
- Evidence (one-off test, 2026-11-30): a baseline that predicts each 5-minute Apgar score's training-fold death rate against logistic regression, LightGBM and a random forest, 3 folds x 3 repeats, paired per fold: log loss 14.4-17.7% below, on all 9 folds; ROC AUC 0.89-0.91 against 0.82; within a single Apgar score 0.77-0.88. Apgar, gestational age, birth weight, plurality and sex alone already gain 8.3-14.9% (about 84% of the gain). Neonatal death (under 28 days, 2,140 deaths): 21-26%.
- Risks for /add-dataset: a rare outcome (0.56%; about 20,000 deaths a year, so subsample births rather than deaths); post-Apgar items to drop (above) and APGAR10, scored only when the 5-minute score is low and later than it (LEAK-10, USE-3); anomalies split into visible at birth and diagnosed later; births without a 5-minute Apgar leave the task (USE-7); the gain is mostly gestational age and birth weight (TP-4 step 2: report it); unlinked deaths (1.4%) count as survivors (USE-5); millions of rows need a subsample.
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case 0 (no source names a decision on the Apgar; the framing is the curation's), source + (NCHS, user guide per file), shape + (3.67 million births, mixed types, dated), risk - (most of the gain is prematurity and birth weight, post-Apgar items in the file, a very rare outcome).

Created 2026-11-30 as a clinical decision correction candidate (a clinician's assessment as an input, an outcome checked independently of it): infant death within the first year, with the 5-minute Apgar score assigned at delivery as an input, on the NCHS linked birth/infant death files. Sibling of `nchs_natality_birth_weight` (same natality records, other target).
