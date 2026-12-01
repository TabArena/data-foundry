---
unique_name: sidama_ethiopia_heart_failure
name: Sidama heart failure case-control data (four public hospitals, Sidama Region, Ethiopia, Jan-Mar 2025)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
- Selection Bias
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
collections:
- https://www.medrxiv.org/content/10.64898/2026.11.26.26369031v1
original_source: Other
year: '2026'
collection_period: Jan 2025 - Mar 2025
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.medrxiv.org/content/10.64898/2026.11.26.26369031v1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, SEL-7): the label is a heart-failure diagnosis the cases already had ("HF status reflected pre-existing clinical documentation at recruitment"), the features come from one interview at recruitment, after it (prior heart attack or stroke, blood-pressure medication, medication adherence lead the model), and cases and controls come from different clinics; no feature can be dated before the label, as for `stroke_prediction` and `cdc_diabetes_health_indicators`.
- Source: Likka, Markos, Banteywalu, Gari (Hawassa University), "Development and evaluation of machine learning models for classifying heart failure using clinical and demographic data in Sidama, Ethiopia", medRxiv 10.64898/2026.11.26.26369031 (posted 2026-11-29, CC-BY 4.0); as published: 716 participants x 40 predictors (demographic, clinical, medication-related, behavioural) + `heartFDx`, 386 HF cases from the cardiac follow-up clinics and 330 OPD attendees without a documented HF diagnosis, four public hospitals (Hawassa University Comprehensive Specialized, Adare General, Leku General, Yirgalem General), Jan-Mar 2025. The dataset (S2 File) and code (S3 File) "will be made publicly available upon publication"; not public today.
- Use case: the authors' "candidate triage aid" to prioritise patients for HF assessment; but the positives are patients in HF follow-up care, interviewed after diagnosis and treatment, and the controls are OPD attendees never assessed for HF ("controls were not systematically assessed using a uniform reference standard"), so no screening decision fits these rows; collection: one interview per participant over three months, no date per row stated; type `Clinical Study`.
- Siblings and duplicates: `heart_failure_prediction_dataset` (`No`), `heart_failure_followup_survival`, `zigong_heart_failure_mortality` (other tasks); no duplicate.
- Better data: not searched (rejected on the label).
- Papers and pages: the medRxiv preprint only (Extra Trees test ROC-AUC 0.954 on an 80:20 stratified split; logistic regression 91.0% accuracy).
- Metric: ROC AUC, the paper's model-selection criterion (Methods, cross-validated ROC-AUC). Not applied (rejected).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 56: "Development and evaluation of machine learning models for classifying heart failure using clinical and demographic data in Sidama, Ethiopia | medRxiv" (https://www.medrxiv.org/content/10.64898/2026.11.26.26369031v1).
- Sidama heart failure case-control data (four public hospitals, Sidama Region, Ethiopia, Jan-Mar 2025): binary: documented heart failure (386 from cardiac follow-up clinics) vs no documented HF (330 from outpatient departments); 716 participants x 40 candidate predictors; access: not released (promised as supporting information on publication); the paper's use: 80:20 stratified split, CV model selection with ReliefF; Extra Trees test ROC-AUC 0.954, logistic regression 91.0% accuracy; remarks: Small, hospital-based case-control sample (cases and controls from different clinics), so features may encode the recruitment site/treatment; tiny n. Related records only: heart_failure (No), heart_failure_prediction_dataset (No).
