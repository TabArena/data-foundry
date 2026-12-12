---
unique_name: gse278476_muc1_vaccine_response
name: 'GSE278476: immune responder status in a MUC1 vaccine prevention trial (PBMC)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- Tiny Data
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2024'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE278476
- https://doi.org/10.3389/fimmu.2024.1437391
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: baseline PBMC RNA-seq of 46 people with past colon adenomas vaccinated with a MUC1 peptide in two prevention trials, labelled immune responder or not; 13 responders in all, picked from the trials, and the response rate differs by trial.
- Source: Cameron, Raghu, ..., Finn, Benos, Cameron, "Pre-vaccination transcriptomic profiles of immune responders to the MUC1 peptide vaccine for colon cancer prevention", Front Immunol 2024 (doi 10.3389/fimmu.2024.1437391, PMID 39450169); GEO GSE278476, public 2024-12-04, raw and normalised counts. As published (series matrix): 89 PBMC samples of 69 donors at baseline (`BL`, 46) and week 2 (`Wk2`, 43); `batch` C1 and C2 (the two trials), `vaccine response` R or NR, `response status` HR, LR or NR. Baseline: C1 9 R and 6 NR, C2 4 R and 27 NR (13 R of 46; GeneICL n = 46). "PBMC pre-vaccination and 2 weeks after the first vaccine of responders and non-responders selected from both trials" (GEO summary).
- Use case: before vaccination, a prevention clinic decides whom to vaccinate or how to boost, from the predicted immune response; the paper seeks "early biomarkers of immune response"; fit approximate (selected responders and non-responders, not a consecutive trial population). Collection: trial participants over time, no date per sample (`Samples: Over Time`, `Time: Lost`); response measured after the vaccine course (`Target: Fixed Delay`); two time points per donor in the source (`Entities: Recur`). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later participants, [CLI.dated] no, [ORDER.order] no order, [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] answered no, and [FORCED.groups] finds no repeated unit once only baseline samples are kept; open: whether the two trials (C1, C2) should be the groups ([PLACE.several]: two groups only).
- Siblings and duplicates: no other GSE278476 or MUC1 record; GeneICL siblings `early_sepsis_mortality_transcriptome` (`TBD -> 2nd Tier`, 1) and `target_pediatric_relapse_transcriptome` (`TBD -> Yes`, 2). External collections: GeneICL (n = 46).
- Better data: none found (quick look: GEO for MUC1 vaccine response; no larger cohort with expression and response).
- Papers and pages: the Front Immunol paper (GEO summary read); GeneICL 2026.
- Metric: none deliberate (the paper reports differential expression); GeneICL (Bohl, Theus, Wissel, Boeva, arXiv 2610.08694, 2026), Table 1 and Appendix A: AUROC, AUPRC and balanced accuracy for classification, Pearson, Spearman and R2 for regression, models ranked by the mean rank over all six; so the fallback `roc_auc` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` (13 responders, two or three per test fold; TP-5); the trial (C1, C2) tracks the response rate (9/15 against 4/31) and the processing batch (LEAK-15, `Class-dependent Recording` if the batch carries it); keep baseline samples only (LEAK-10); GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case 0 (approximate), source + (paper, GEO), shape 0 (46 donors), risk - (trial confounded with the label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE278476: immune responder status in a MUC1 vaccine prevention trial (PBMC): immune responder status in a MUC1 vaccine prevention trial (PBMC); binary; n=46 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
