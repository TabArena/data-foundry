---
unique_name: cfmedip_plasma_cancer_detection
name: cfMeDIP plasma (GSE275598)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
- Tiny Data
- Many features
original_source: Other
year: '2024'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275598
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 93 plasma cfMeDIP-seq profiles (77 paediatric brain tumours, 16 non-neoplastic) for a liquid-biopsy tumour-or-not task; about 3 negatives per test fold, between `parkinsons` (retired) and `musk` (kept).
- Source: An, McCortney, Walshon, Leonard, Wray, McCord, DeCuypere and Horbinski, "Methylation profiling of plasma cell-free DNA in pediatric brain tumor patients", Acta Neuropathol 148(1):29 (2024), doi 10.1007/s00401-024-02795-x (PMC12194907); GEO GSE275598 (submitted 2024-08-24, Northwestern University, Lurie Children's Hospital); as published: one CPM-normalised matrix (`GSE275598_cpm_normalized.csv.gz`) over genomic windows (very wide), the class in each sample's source name.
- Use case: a paediatric neuro-oncologist tells a tumour from a non-neoplastic lesion, and its type, from a blood draw before surgery; fit approximate (a case series, controls from non-neoplastic patients).
- Split: leaf L-PLACE.units (clinical study, one patient per row); open: control counts per test fold under the planned split.
- Siblings and duplicates: `cns_tumor_methylation_classification` (tissue arrays, 2,801 tumours), `gse243474_cfdna_medip_profiles` and `cfdna_5hmc_cancer_detection` (plasma epigenomics, adults); no duplicate. External collections: none found.
- Papers and pages: An et al. 2024 (above); GEO: "Binomial GLMnet classifiers of tumor and tumor subtypes were built in training sets, and performance was evaluated in test sets", tumour against non-tumour "with 0.83 accuracy".
- Metric: accuracy with precision in a held-out test set (GEO summary).
- Fast reject refuted: a fast reject was proposed under `Too Small`, TP-5 and refuted by the reject check, because: TP-5 counts a class per test fold and in total: GSE275598 has 77 tumour and 16 non-neoplastic plasma samples, about 3 controls per fold, between parkinsons (8 in total, retired) and musk (13 per fold, kept); a real use exists (a liquid biopsy for paediatric brain tumours).
- Risks for /add-dataset: confirm GEO ships a processed cfMeDIP matrix with one sample per patient and who the non-neoplastic controls are; count controls per test fold under the planned split and apply TP-5 then; keep the binary task.
- Priority: gap 0, use case + (liquid biopsy), source +, shape - (93 rows, very wide), risk - (TP-5 borderline).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- cfMeDIP plasma (GSE275598): ME2: cancer vs non-cancer from cfMeDIP; 93 plasma samples; access: open (GEO); the paper's use: Proposal only, no experiments: candidate set for ME2; remarks: Tiny n, very wide.
