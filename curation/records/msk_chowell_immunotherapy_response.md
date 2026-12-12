---
unique_name: msk_chowell_immunotherapy_response
name: Immune checkpoint blockade response across cancers (Chowell et al. 2022, MSK)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Unknown'
- 'Target: Unknown'
original_source: Other
year: '2021'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://doi.org/10.1038/s41587-021-01070-8
- https://github.com/CCF-ChanLab/MSK-IMPACT-IO
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: a tabular-native immunotherapy-response table (1,479 patients, 16 cancer types, 16 clinical and panel-genomic features) that is larger and wider than the three melanoma GEO cohorts it was found for.
- Source: Chowell, ..., Morris and Chan, "Improved prediction of immune checkpoint blockade efficacy across multiple cancer types", Nature Biotechnology 40:499-506, 2022 (doi 10.1038/s41587-021-01070-8; online Nov 2021); patients of Memorial Sloan Kettering treated with checkpoint blockade, 409 responders and 1,070 non-responders. As published: the paper's data statement says the de-identified data are in Supplementary Table 3 and hosted at ioexplorer.org; the code is at github.com/CCF-ChanLab/MSK-IMPACT-IO (search result, not opened: the table and the repository were not checked).
- Use case: before the start of anti-PD-1/PD-L1/CTLA-4 therapy the oncologist decides whether to give it, from the tumour panel (mutation burden and others) and clinical features; fit direct. Collection: treated patients of one centre; no date per row seen (the table was not opened), so `Samples: Unknown`; response (RECIST) is read after treatment began, delay unknown (`Target: Unknown`); one row per patient assumed. Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) when [CLI.meets] is later patients at the same centre, [CLI.dated] no date column and [FORCED.groups] one row per patient; L-PLACE.random if the use case is another hospital (the paper validated on outside cohorts); open: whether a date or a cohort column ships, the cancer type as a stratum.
- Siblings and duplicates: `gse91061_melanoma_nivolumab_response`, `gse78220_melanoma_antipd1_response`, `gide_melanoma_checkpoint_response` (melanoma, expression; found for them, PROV-4 no duplicate), `cri_iatlas_checkpoint_inhibitor` and `imvigor210_checkpoint_response` (other cohorts); the MSK-IMPACT panel cohort of Samstein 2019 (cBioPortal) is likely the source of many of these patients (overlap not checked). External collections: none found.
- Better data: found as better data for `gse91061_melanoma_nivolumab_response`, `gse78220_melanoma_antipd1_response`, `gide_melanoma_checkpoint_response`.
- Papers and pages: Chowell et al. 2022 (data and code statements from the search result; full text not read).
- Metric: none found on the pages read (the paper's full text not read; it is a model paper that reports AUC-style and precision-recall measures, unverified), so the fallback `roc_auc` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: access of Supplementary Table 3 and the ioexplorer.org host (unchecked); the response definition (RECIST, SD handling); the features may include on-treatment or derived columns, such as an NLR or albumin at baseline versus later (LEAK-10 check); the paper's own training/test split is random (SPLIT-1).
- Priority: gap 0, use case + (direct), source + (Nature Biotechnology, MSK), shape + (1,479 x 16 mixed), risk - (table unverified, access, possible overlap with Samstein 2019).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `gse91061_melanoma_nivolumab_response, gse78220_melanoma_antipd1_response, gide_melanoma_checkpoint_response`: 1,479 ICB-treated patients, 16 cancer types, RECIST response from 16 clinical and panel-genomic features (Supplementary Table 3).
