---
unique_name: kaggle_alzheimers_disease_synthetic
name: Alzheimer's Disease Dataset (Rabie El Kharoua, Kaggle)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
collections:
- https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1
original_source: Kaggle
year: '2024'
collection_period: Not applicable (generated)
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/rabieelkharoua/alzheimers-disease-dataset
- https://doi.org/10.34740/KAGGLE/DSV/8668279
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the uploader states that the 2,149 "patients" are synthetic, generated for teaching.
- Source: Rabie El Kharoua, "Alzheimer's Disease Dataset", Kaggle (2024, doi 10.34740/KAGGLE/DSV/8668279, CC BY 4.0). As published: 2,149 rows (PatientID 4751 to 6900) x 35 columns: demographics, lifestyle, history, blood pressure and cholesterol, MMSE, functional assessment, ADL, symptoms, `Diagnosis`, and a constant `DoctorInCharge`.
- Why out: the dataset's source field: "This dataset is synthetic and was generated for educational purposes, making it ideal for data science and machine learning projects"; the page's keywords include "synthetic". Generated rows are out (SEL-16, PROV-3).
- Siblings: none of this upload; real Alzheimer's and dementia cohorts are recorded (`adni_mci_to_alzheimers_conversion`, `nacc_uds_dementia_conversion`, `nacc_mci_progression`, `oasis3_dementia_status`, `tadpole`).
- Metric: none on Kaggle; the Zotero paper pools 20 metrics into one score.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 47: "Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness" (https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1).
- Alzheimer's Disease Dataset (Rabie El Kharoua, Kaggle): binary: Alzheimer's diagnosis; 2,149 patients x ~33 features (paper: 700 balanced); access: open (Kaggle, CC BY 4.0); the paper's use: Downsampled to 350:350; 5-fold stratified CV; 20 metrics combined into CMES; remarks: Kaggle description: 'This dataset is synthetic and was generated for educational purposes'. Synthetic, not a real candidate.
