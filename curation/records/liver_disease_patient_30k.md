---
unique_name: liver_disease_patient_30k
name: Liver Disease Patient Dataset 30K (abhi8923shriv, Kaggle)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
- AHDS (Artifical/Handmade/Deterministic/Simulated)
- Missing source information
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
collections:
- https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1
original_source: Kaggle
year: '2021'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/abhi8923shriv/liver-disease-patient-dataset
- https://doi.org/10.24432/C5D02C (ILPD, the presumed origin)
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Duplicate`, PROV-6; `AHDS (Artifical/Handmade/Deterministic/Simulated)`, PROV-3; `Missing source information`): ILPD's 583 patients copied and inflated to 30,691 rows by near-copies with one or two values changed, from an upload that names no source.
- Source: Kaggle user abhi8923shriv, "Liver Disease Patient Dataset 30K train data" (2021-01-14, CC0); train CSV 30,691 x 11 and a test xlsx; description from Kaggle's template, attribute list copied from UCI ILPD; no source named.
- Why out: measured 2026-12-01 against UCI ILPD (Ramana and Venkateswarlu, 2012, 583 rows): the file's first 583 rows are ILPD in its order; in a systematic sample of 3,070 rows, 146 equal an ILPD row and 2,915 more differ from the nearest ILPD row in only 1 or 2 of 11 values; 11,323 rows are exact repeats; 3,533 rows carry blanks ILPD does not have. A cut of ILPD with added near-copies adds no task (PROV-6); the added rows are made, not observed (PROV-3, SEL-16); the uploader says nothing of where they come from (PROV-1).
- Siblings and duplicates: `indian_liver_patient_dataset` (`Yes`, shipped: the original 583-row ILPD).
- Metric: none on Kaggle; the Zotero paper pools 20 metrics.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 47: "Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness" (https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1).
- Liver Disease Patient Dataset 30K (abhi8923shriv, Kaggle): binary: liver patient vs not (ILPD columns: age, gender, TB, DB, Alkphos, SGPT, SGOT, TP, ALB, A/G); ~30k train + ~1k test (paper 700 balanced); access: open (Kaggle, CC0); the paper's use: Downsampled 350:350; related records: `indian_liver_patient_dataset` (Yes (the original 583-row UCI ILPD)); remarks: Same schema as UCI ILPD (583 rows) but ~30k rows with no stated source: likely an expanded/generated version. Provenance doubtful.
