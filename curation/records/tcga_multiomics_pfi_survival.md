---
unique_name: tcga_multiomics_pfi_survival
name: TCGA open-tier multi-omics with TCGA-CDR endpoints (PanCanAtlas)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Target: Varying Delay'
- Many features
original_source: GOV Website
year: '2018'
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://gdc.cancer.gov/about-data/publications/pancanatlas
- https://doi.org/10.1016/j.cell.2018.02.052
- https://doi.org/10.1016/j.cell.2018.03.022
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: real pan-cancer patients with a curated follow-up endpoint (progression-free interval) and open omics blocks, a prognosis task none of the TCGA records covers; the survival target and the block-wise missing omics need a curator decision.
- Source: the TCGA Research Network's PanCanAtlas (NCI GDC publication page; 11,160 patients of 33 cancer types per the Zotero paper's count), with the clinical outcome resource TCGA-CDR of Liu et al., "An Integrated TCGA Pan-Cancer Clinical Data Resource to Drive High-Quality Survival Outcome Analytics", Cell 2018 (doi 10.1016/j.cell.2018.02.052). The GDC page lists TCGA-CDR-SupplementalTableS1.xlsx ("a curated resource of the clinical annotations for TCGA data", recommended first for survival outcomes), batch-corrected RNA-seq (EBPlusPlus), 450K and merged 27K/450K methylation, miRNA, RPPA, the MC3 mutation calls and copy-number segments; it states no per-file access labels (the page offers an open and a controlled manifest; the MC3 PUBLIC maf and the TCGA-CDR table are open, the ABSOLUTE-annotated maf is controlled). As a task: one row per patient, the endpoints OS, DSS, DFI and PFI as event plus time (right-censored), features the omics blocks and clinical columns.
- Use case: a clinician or tumour board, after resection and molecular profiling, estimates the patient's risk of progression (PFI) to choose surveillance or adjuvant treatment; fit approximate, because TCGA samples are surgical specimens of treatment-naive primaries profiled in a research programme. Collection: patients accrued over time into one programme (`Samples: Over Time`; whether the release dates each patient (a year of diagnosis) the pages read do not say, so no `Time:` tag), the endpoint is observed at the data cut and censored for patients without an event (`Target: Varying Delay`), one row per patient; type `Clinical Study`.
- Split: leaf [L-PLACE.groups] (Place step, via CLI.meets "at another hospital or site") if the actor is another hospital, because the tissue source site is a recorded unit and the Zotero paper's proposal holds sites out; open: whether the use case is another site or later patients (then CLI.dated: no per-patient date known, so the Order and windows step on a rebuilt order), and the cancer type as a group.
- Siblings and duplicates: `tcga_pancancer_tumor_type` (draft PR 67, the same PanCanAtlas, target tumour type), `tcga_coad_molecular_subtype`, `tcga_brca_2y_survival_omics`, `tcga_kirc_2y_survival_omics`, `tcga_ucec_2y_survival_omics` (per-cancer 2-year OS or PFI binaries from the same TCGA patients, another source paper and binary target), `mlomics_tcga_brca_subtype`: other tasks on overlapping patients (PROV-7). No record of the pan-cancer PFI as a time-to-event task. External collections: none found.
- Better data: none found (TCGA is the open pan-cancer reference; the Zotero paper itself proposes the task without experiments; searched GDC, the PanCanAtlas page, the sibling records).
- Papers and pages: Liu et al. 2018 (the endpoint definitions, with guidance on which endpoint to use for which cancer type); Hoadley et al. 2018 (Cell, doi 10.1016/j.cell.2018.03.022, the pan-cancer molecular classification). Zotero item 13 proposes MO1 with Uno's C-index and site hold-out (proposal, no experiments).
- Metric: none fixed by the data source; the Zotero proposal names Uno's C-index (a time-to-event measure, one of several in survival work, MET-5); so the fallback (MET-1), for example `roc_auc` on progression within a fixed horizon among patients with enough follow-up; inputs: the time and event columns, the horizon.
- Risks for /add-dataset: right-censoring (a fixed-horizon target drops patients censored before it, as the 2-year siblings do) and which endpoint (PFI is Liu et al.'s recommended one for most types, not all); omics blocks missing for most patients per block (block missingness by design; up to ~100k columns, a block choice and the row budget); the cancer type and tissue source site are strong group or shortcut columns; stage and grade are clinical columns known at resection; the mutation and copy-number files and the ABSOLUTE ones are in part controlled (check each file's tier); batch effects across sites (LEAK-checks); open data licence not stated.
- Priority: gap +, use case +, source +, shape - (big and wide, but block-missing, censored, and a survival target the benchmark has few precedents for; the many TCGA siblings take the gap point only partly).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 13: "Bio Stuff pointers" ().
- TCGA open-tier multi-omics with TCGA-CDR endpoints (PanCanAtlas): Task MO1: progression-free interval from clinical + whichever omics blocks exist; survival; 11,160 patients, 33 types, up to ~100k features; access: open (GDC open tier, no formal licence); the paper's use: Proposal only, no experiments: MO1, patient folds within type + tissue-source-site hold-out, Uno C-index; related records: `tcga_pancancer_tumor_type`, `tcga_coad_molecular_subtype` (TBD -> Yes / (no suggestion line)); remarks: Records use TCGA for other targets (tumour type, subtype); no TCGA survival record found. Block missingness by design.
