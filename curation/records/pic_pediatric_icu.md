---
unique_name: pic_pediatric_icu
name: Paediatric Intensive Care database (PIC)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Time: Within Entity'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Other
year: '2019'
collection_period: 2010-2018
domain: medical & healthcare
problem_type: TBD
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://physionet.org/content/picdb/
- https://doi.org/10.13026/32x9-wv38
- https://doi.org/10.1038/s41597-020-0355-4
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: the Paediatric Intensive Care database, 12,881 children with 13,449 admissions to five critical care units of the Children's Hospital of Zhejiang University (2010-2018) in a MIMIC-III layout; the one paediatric ICU database among our candidates, but no task as published and a cohort and target to define.
- Source: Li, Zeng, Yu, PIC on PhysioNet (v1.0.0 of Dec 2019, v1.1.0 of 12 Nov 2020, doi 10.13026/32x9-wv38); data paper Zeng, Yu, Lu et al., "PIC, a paediatric-specific intensive care database", Sci Data 7:14 (2020). As published: 16 tables (named: ADMISSIONS, PATIENTS, ICUSTAYS, LABEVENTS, DIAGNOSES_ICD, SURGERY_VITAL_SIGNS, SURGERY_INFO, EMR_SYMPTOMS and the D_ dictionaries), keys SUBJECT_ID, HADM_ID, ICUSTAY_ID; 12,881 patients and 13,449 admissions (paper Table 2; one search snippet says 13,499), 119 beds in CICU, GICU, NICU, PICU, SICU; a Table 2 row of 971 (7.2%) is probably in-hospital death (row label not read). Task tables: ADMISSIONS 1:1 PATIENTS, 1:N ICUSTAYS, 1:N LABEVENTS, 1:N chart/vital events, DIAGNOSES_ICD: 4-6; entity the admission (13,449 rows); the merge is non-trivial.
- Use case: a paediatric intensivist at 24 h after admission estimating death or length of stay (our reading: the page lists ML, decision support and quality improvement, no decision); fit approximate. Collection: admissions over 2010-2018, dates shifted into 2060-2120 (per patient, as in MIMIC-III, not checked), so the cross-patient calendar is lost; patients recur across admissions; type Clinical Study.
- Split: leaf [L-PLACE.units] because the use case meets another hospital ([CLI.meets] another site), the release is one hospital ([PLACE.several] no) and patients have several admissions ([PLACE.units] yes); the five units (NICU against PICU) are another possible group key. Open: whether a cohort should keep one unit type (neonates differ from older children).
- Siblings and duplicates: `mimic_iv`, `eicu_collaborative_research_database`, `hirid_icu`, `amsterdamumcdb` (adult ICUs, 2nd Tier): no duplicate (PROV-4). External collections: BEDS-Bench (arXiv 2107.08189) appears in searches for PIC (not checked).
- Better data: none found (a quick look at the publisher's other releases and PhysioNet/registry neighbours; the run's data scouts searched this domain).
- Papers and pages: https://physionet.org/content/picdb/ ; Sci Data 7:14 (2020).
- Metric: none found (PhysioNet page, data paper abstract), so the fallback.
- Risks for /add-dataset: a target to define (hospital death from ADMISSIONS, not checked), mixed neonatal and paediatric units, ITEMID is a character field unlike MIMIC; post-prediction-point events must be cut. **How the data is fetched:** PhysioNet credential, CITI training (or a Chinese GCP certificate) and the Credentialed Health Data DUA 1.5.0, about three working days; no redistribution; `blocked on data` until a curator holds access.
- Priority: gap 0 (medical not thin), use case 0 (no decision named), source + (PhysioNet page, Sci Data paper), shape + (13,449 admissions, 4-6 joined tables), risk - (a task to define): 2.
