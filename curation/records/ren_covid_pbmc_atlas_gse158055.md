---
unique_name: ren_covid_pbmc_atlas_gse158055
name: COVID-19 single-cell PBMC atlas (Ren et al. 2021, GSE158055)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
- 'Entities: Recur'
- Many features
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158055
- https://doi.org/10.1016/j.cell.2021.01.053
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: single-cell RNA-seq of 284 samples of 196 people in China (COVID-19 patients, convalescents and healthy controls), with PBMC, lavage and sputum; more people than the Stephenson cohort, but the donor-level table and its label are ours to build, the sample types are mixed and the raw reads are withheld; found as better data for `stephenson_covid_donor_level_scrna`.
- Source: Ren, Wen, Fan, ..., Zhang (Peking University), "COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas", Cell 184(7):1895-1913, 2021; GEO GSE158055, "Large-scale single-cell analysis reveals critical immune characteristics of COVID-19 patients", public 2021-02-04. As published (GEO page read 2026-12-01): "scRNA-seq of 284 samples collected from 196 individuals, including 22 patients with mild/moderate symptoms, 54 hospitalized patients with severe symptoms, and 95 recovered convalescent persons, as well as 25 healthy controls", of which PBMC 249, bronchoalveolar lavage 12, pleural effusion 1, sputum 22; supplementary: raw counts as a sparse matrix (barcodes, features), `GSE158055_cell_annotation.csv.gz`, `GSE158055_sample_metadata.xlsx` (not opened), BCR and TCR tables. "The GEO records contain only processed data (raw counts in sparse matrix format) as raw data is unavailable due to patient privacy concerns."
- Use case: a clinician triaging a COVID-19 patient by expected severity from a blood draw; as for the sibling the severity is the patient's state at sampling and the convalescent group is a past state, so the label is known with the blood (SEL-7 doubt); fit approximate, the donor table is built by us. Collection: patients and controls sampled during 2020 in China, dates not stated on the GEO page (`Samples: Unknown`), several samples per donor (284 samples for 196 people; `Entities: Recur`); type `Clinical Study`.
- Split: leaf [L-PLACE.random] (Random · `ForcedIIDFromGrouped`) on a donor-level table (one row per donor) provisionally, because the use case meets another hospital ([CLI.meets]) and the page names no hospital or batch column ([PLACE.several] unknown); open: the sample metadata's hospital, batch and days from onset (not opened), and, on a per-cell table, grouping by donor (USE-10).
- Siblings and duplicates: `stephenson_covid_donor_level_scrna` (found for), `combat_covid_donor_level_scrna`, `perez_sle_donor_level_scrna` (same construction); no record holds GSE158055 (grep; none in the draft PR records).
- Better data: found as better data for `stephenson_covid_donor_level_scrna`. Nothing larger on a quick look.
- Papers and pages: Ren et al. 2021 (a discovery atlas; the GEO page read, the paper not).
- Metric: none found (an atlas paper, descriptive), so the fallback `log_loss` for the severity classes (MET-1, MET-8); inputs the donor for grouping (ships in the sample metadata).
- Risks for /add-dataset: the donor table is derived from per-cell annotations made on the same profiles (LEAK-27); a donor-level label from per-sample groups (a donor with BALF and PBMC samples); severity and recovery confounded with sample type and batch (USE-8, TP-4); counts as processed sparse matrices of 1.46 million cells; about 196 donors (TP-5).
- Priority: gap 0, use case 0 (written by us), source + (Cell, GEO), shape - (196 donors, a built table), risk - (label moment, derived table, mixed tissues).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `stephenson_covid_donor_level_scrna`: about 196 individuals (171 with COVID-19), 284 samples (counts from memory, not checked).
