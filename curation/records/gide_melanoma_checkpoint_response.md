---
unique_name: gide_melanoma_checkpoint_response
name: Gide 2019 anti-PD-1 / anti-CTLA-4 melanoma (ENA PRJEB23709)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Tiny Data
original_source: Other
year: '2019'
collection_period: Unknown
domain: medical & healthcare
original_data_state: Other
source_links:
- https://www.ebi.ac.uk/ena/browser/view/PRJEB23709
- https://pubmed.ncbi.nlm.nih.gov/30753825/
- https://doi.org/10.1016/j.ccell.2019.01.003
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: response of melanoma to anti-PD-1 alone or with anti-CTLA-4 from pre-treatment RNA-seq, a real treatment decision, but 73 pre-treatment samples published as raw reads only, so the expression table would be ours.
- Source: Gide et al., "Distinct Immune Cell Populations Define Response to Anti-PD-1 Monotherapy and Anti-PD-1/Anti-CTLA-4 Combined Therapy", Cancer Cell 35:238-255 (2019), https://doi.org/10.1016/j.ccell.2019.01.003; ENA PRJEB23709 (public 2019-02-13 and 2019-04-03): 91 RNA-seq runs (listed through the ENA API): PD1 PRE 41, PD1 EDT 9, ipiPD1 PRE 32, ipiPD1 EDT 9 (EDT: early during treatment). Response and clinical fields are in the paper's supplementary tables (not read); no processed expression table at the source.
- Use case: an oncologist decides on PD-1 monotherapy or the combination from a pre-treatment biopsy; the paper characterises immune populations associated with response. Fit approximate; collection: patients treated over years (Melanoma Institute Australia), no dates; response arrives months after the biopsy; PRE and EDT biopsies of one patient; type Clinical Study.
- Split: leaf L-PLACE.random (Random · `ForcedIIDFromGrouped`) because the use case meets other hospitals [CLI.meets] and the release names no second site [PLACE.several]; open: the treatment arm as an input, the EDT samples (after the prediction point: drop).
- Siblings and duplicates: `gse78220_melanoma_antipd1_response`, `gse91061_melanoma_nivolumab_response`, `liu2019_melanoma_pd1_response`, `imvigor210_checkpoint_response`: same task, other cohorts (PROV-7). External collections: processed versions in ICB compendia (TIDE, ICBatlas), not first publications.
- Better data: Chowell et al., "Improved prediction of immune checkpoint blockade efficacy across multiple cancer types", Nature Biotechnology 40:499-506 (2022), https://doi.org/10.1038/s41587-021-01070-8: 1,479 MSK patients treated with checkpoint inhibitors across 16 cancer types (melanoma among them), RECIST response from 16 clinical and genomic features (TMB, NLR, albumin, HLA, ...), patient-level data in Supplementary Table 3 and ioexplorer.org; the same target (ICB response) at a pre-treatment prediction point, with routine instead of RNA features; no record yet.
- Papers and pages: the Cancer Cell paper; reused in ICB-signature benchmarks.
- Metric: none found (ENA project page, the paper's abstract), so the fallback.
- Risks for /add-dataset: the table must be built from FASTQ (alignment and quantification: `Needs extensive data wrangling`, our own processing choices); labels joined from supplementary tables; `Too Small` (73 rows over two arms; TP-5).
- Priority: gap 0, use case 0 (ours), source + (Cancer Cell, ENA), shape - (73 rows, raw reads), risk - (better data found); a score of 1.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- Gide 2019 anti-PD-1 / anti-CTLA-4 melanoma (ENA PRJEB23709): R1: response; 120 patients, raw reads; access: open (raw reads on ENA; table must be built); the paper's use: Proposal only, no experiments: R1 cohort; remarks: Raw reads only; expression table would be derived by us.
