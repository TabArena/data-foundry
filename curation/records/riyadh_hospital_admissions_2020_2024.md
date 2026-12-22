---
unique_name: riyadh_hospital_admissions_2020_2024
name: Riyadh Hospital Admissions Dataset (2020-2024) (Kaggle, datasetengineer)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- TBD
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Unknown'
- 'Entities: Recur'
original_source: Kaggle
year: '2024'
collection_period: Unknown
domain: medical & healthcare
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/datasetengineer/riyadh-hospital-admissions-dataset-20202024
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-22):** `TBD -> 2nd Tier`, priority 1: fev-bench forecasts 8 daily admission series from this upload (SEL-10), but the Kaggle release itself has 14 per-row columns (severity, length of stay, readmissions, comorbidities, diagnosis code) and names "advanced predictive modeling for patient outcomes", so the forecasting reject alone does not carry it; whether the data is real is doubtful but unmeasured (PROV-3), and the next stage decides it from the rows.
- Source: Kaggle dataset by `datasetengineer`, created 2024-11-23, licence CC BY-NC-SA 4.0, files `Hospital_Dataset_2020_2024.csv` (5.4 MB) and `Hospital_Dataset_2022_2024.csv` (3.1 MB) (Kaggle API metadata, read 2026-12-22); subtitle "General Directorate of Health Affairs & Ministry of Health, Saudi Arabia", "Owner: General Directorate of Health Affairs, Ministry of Health". Columns per the description: admission_date (hourly), hospital_name, admission_count, condition_type, patient_age_group, patient_gender, readmission_count, severity_level, length_of_stay_avg, seasonal_indicator, comorbid_conditions_count, primary_diagnosis_code, daily_medication_dosage, emergency_visit_count; "~23,000 hourly observations".
- Use case: hospital capacity planning (fev-bench's admission forecast, out by SEL-10); a per-row outcome task (length of stay, readmissions from condition, severity, comorbidities) only if the rows are real records; fit approximate at best. Collection: `Samples: Over Time`, `Time: Dated` (hourly admission_date), `Target: Unknown`, `Entities: Recur` (hospitals); type Panel Data (as claimed).
- Split: leaf undecided until the rows are read (a per-hospital panel reaches the order-and-windows leaf; a per-row outcome task needs the rows' unit first); open: what one row is.
- Doubts (not measured, PROV-1 / PROV-3): the card's only link is the Ministry of Health home page, and no Ministry release of such a table was found; fev-bench's copy names hospitals in Dammam, Jeddah, Mecca and Medina under a Riyadh title; the title says 2020-2024, the text "January 2022 – September 2024"; about 23,000 hourly rows over about 24,000 hours for several hospitals; one row carries a single gender, age group and condition with an admission count; the same uploader's `ev_charging_station_data_california_region` is `No` (`AHDS`, `Missing source information`).
- Siblings and duplicates: none of this source; external collections: fev-bench (Hospital Admissions, D and W, 8 series, no covariates).
- Better data: not searched (forecasting run).
- Papers and pages: the Kaggle page; fev-bench (arXiv 2509.26468, Appendix A.6).
- Metric: none from the source.
- Risks for /add-dataset: first download both CSVs and run the PROV-3 generated-data tests (row coherence of one gender/age/condition with admission_count > 1, independence and uniformity of the categorical columns, readmission_count against admission_count, overlap of the 2020 and 2022 files); marks found mean `No` with `AHDS` and `Missing source information`; none found means a task check (TP-10 style) of the per-row columns before SEL-10 decides. Data fetched with a Kaggle sign-in.
- Priority: gap -, use case - (unclear), source - (provenance doubtful), shape -; known risk (provenance) - : floor 1.
