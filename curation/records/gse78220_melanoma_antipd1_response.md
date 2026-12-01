---
unique_name: gse78220_melanoma_antipd1_response
name: Hugo 2016 anti-PD-1 melanoma (GSE78220)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Tiny Data
- Many features
original_source: Other
year: '2016'
collection_period: Unknown
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE78220
- https://doi.org/10.1016/j.cell.2016.02.065
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: anti-PD-1 response from pre-treatment melanoma RNA-seq, a real treatment decision, but 28 biopsies of 27 patients (15 responders) against about 25k genes.
- Source: Hugo et al., "Genomic and Transcriptomic Features of Response to Anti-PD-1 Therapy in Metastatic Melanoma", Cell 165:35-44 (2016), https://doi.org/10.1016/j.cell.2016.02.065; GEO GSE78220 (public 2016-03-18): `GSE78220_PatientFPKM.xlsx` (genes x samples) and the series matrix (previewed): 28 samples, `anti-pd-1 response` (Progressive Disease 13, Partial Response 10, Complete Response 5), study site (UCLA 23, VIC 5), sex, age, M stage, overall survival, vital status, previous MAPK inhibitor, anatomical location, BRAF/NRAS/NF1 status, biopsy time (one on-treatment), stranded or not.
- Use case: an oncologist decides whether a metastatic melanoma patient starts anti-PD-1 therapy from a pre-treatment biopsy. The paper looks for correlates of response, not a predictor ("to find the correlates of response vs. non-response to the therapy", GEO overall design). Fit approximate (discovery cohort, the use case is ours); collection: patients treated over years at two sites, no dates; the response (RECIST) arrives weeks to months after the biopsy; type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`) because the use case meets other hospitals [CLI.meets] and two sites are too few groups [PLACE.several]; open: Pt27's two biopsies (group them), the one on-treatment biopsy (drop).
- Siblings and duplicates: `gse91061_melanoma_nivolumab_response`, `gide_melanoma_checkpoint_response`, `liu2019_melanoma_pd1_response` (this run) and `imvigor210_checkpoint_response` (urothelial) are the same task on other cohorts (PROV-7); pooling the melanoma cohorts into one leave-one-cohort-out task is the proposal's plan. External collections: TIDE, ICBatlas and similar ICB compendia carry it.
- Better data: Chowell et al., "Improved prediction of immune checkpoint blockade efficacy across multiple cancer types", Nature Biotechnology 40:499-506 (2022), https://doi.org/10.1038/s41587-021-01070-8: 1,479 MSK patients treated with checkpoint inhibitors across 16 cancer types (melanoma among them), RECIST response from 16 clinical and genomic features (TMB, NLR, albumin, HLA, ...), patient-level data in Supplementary Table 3 and ioexplorer.org; the same target (ICB response) at a pre-treatment prediction point, with routine instead of RNA features; no record yet.
- Papers and pages: the Cell paper; reused in nearly every ICB-response signature paper (IMPRES, TIDE).
- Metric: none found (GEO page, the paper's abstract: an association study, no prediction scored), so the fallback.
- Risks for /add-dataset: `Too Small` (28 rows; TP-5); the response classes need a responder rule (CR/PR vs PD; no SD here); FPKM in an xlsx to reshape; overall survival and vital status are outcomes, not inputs (LEAK).
- Priority: gap 0, use case 0 (ours), source + (Cell, GEO), shape - (28 rows), risk - (better data found); a score of 1.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Hugo 2016 anti-PD-1 melanoma (GSE78220): R1: response; 28 patients; access: open (GEO); the paper's use: Proposal only, no experiments: R1 cohort; remarks: Tiny n (28).
