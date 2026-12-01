---
unique_name: tcga_splicing_psi
name: TCGA alternative splicing PSI (8,705 patients)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
- 'Target: Unknown'
- Many features
original_source: GOV Website
year: '2018'
collection_period: Unknown
domain: biology & life sciences
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://gdc.cancer.gov/about-data/publications/PanCanAtlas-Splicing-2018
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: TCGA PSI matrices over 8,705 patients published as a discovery resource; the page states no label, but one (cancer type, outcome) may be joinable.
- Split: leaf L-EXP.random (clinical-study-like, no date per row) because no time is recorded; open: which label, if any.
- Source: Kahles et al., "Comprehensive Analysis of Alternative Splicing Across Tumors from 8,705 Patients", Cancer Cell 34(2):211-224, 2018 (doi 10.1016/j.ccell.2018.07.001; TCGA PanCanAtlas, hosted by the NCI GDC); 8,705 patients of 32 TCGA cancer types plus GTEx normals; 39 open-access and 6 controlled-access files: PSI values for alternative 3' and 5' splice sites, exon skipping, intron retention and mutually exclusive exons, event counts, GFF3 coordinates, neojunctions, somatic variant matrices, association results, HLA types.
- Siblings and duplicates: `tcga_pancancer_tumor_type` (draft PR 67), `tcga_multiomics_pfi_survival`, `tcga_brca_tumor_vs_normal_rnaseq`, `tcga_atac_seq_tumours`: other TCGA tasks and blocks (PROV-7).
- Papers and pages: Kahles et al. 2018.
- Metric: none (no task).
- Fast reject refuted: a fast reject was proposed under `No Good Target / Scientific Discovery`, SEL-3 and refuted by the reject check, because: 'No target' rests on the screener's reading of the GDC page (https://gdc.cancer.gov/about-data/publications/PanCanAtlas-Splicing-2018), not the source's words; the PSI matrix over 8,705 patients is real and tabular, and a label (cancer type, outcome) may be joinable.
- Risks for /add-dataset: check for a sample-level label in or joinable to the download and for a published prediction task; otherwise retire under SEL-3 with the source's wording; overlap with `tcga_pancancer_tumor_type` and `tcga_multiomics_pfi_survival` (PROV-7); 6 files are controlled access.
- Priority: gap 0, use case -, source +, shape - (very wide, no target), risk - (no target).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- TCGA alternative splicing PSI (8,705 patients): Splicing PSI matrices as inputs; parked (no demand evidence); access: open; the paper's use: Proposal only, no experiments: parked candidate; remarks: No target defined by the proposal.
