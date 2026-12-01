---
unique_name: gse112927_kidney_allograft_loss
name: 'GSE112927: death-censored kidney allograft loss from pre-transplant blood'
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
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2019'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE112927
- https://pubmed.ncbi.nlm.nih.gov/31167967/
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: pre-transplant whole-blood RNA-seq of 235 kidney recipients (GoCAR) with death-censored graft loss (30 events) and follow-up days; a real pre-transplant risk question, but 30 events over follow-ups of 90 to 2,550 days with no fixed horizon, and graft loss was the paper's secondary outcome.
- Source: Zhang, Yi, ..., Cravedi and Murphy, "Pretransplant transcriptomic signature in peripheral blood predicts early acute rejection", JCI Insight 4(11):e127543, 2019 (doi 10.1172/jci.insight.127543, PMID 31167967; Icahn School of Medicine at Mount Sinai, the multicentre prospective GoCAR cohort); GEO GSE112927 (public 2019-10-01, HiSeq 4000, `GSE112927_RAW.tar`). As published (series matrix header, read 2026-12-01): 235 samples "whole blood drawn from kidney transplant recipients prior to transplantation (baseline)"; characteristics `set` (Discovery 81, V1 74, V2 80), acute cellular rejection before or at 6 months (58 ACR or borderline, 97 none, 80 NA), ACR after 6 months, "death censored graft loss" (0: 205, 1: 30) and "follow up days" (90 to 2,550); no centre, date, HLA mismatch or donor data. GeneICL Table 3: "GSE112927 235 cls Death-censored kidney allograft loss from pre-transplant blood". GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: at transplant, the team sets the intensity of immunosuppression from the recipient's immunological risk (abstract: "determination of the recipient's immunological risk before kidney transplantation, and facilitation of an individualized approach to immunosuppressive therapy"); the paper's target is early acute rejection, graft loss a secondary association; fit approximate (no horizon). Collection: `Samples: Over Time` (enrolment over years), `Time: Lost`, `Target: Varying Delay` (graft loss during follow-up); type `Clinical Study`.
- Split: leaf [L-FORCED.random] because [CLI.meets] later recipients at the same centres (the centre is not on GEO, so the place step has no key), [CLI.dated] no date, [ORDER.order] no recorded order (P1 to P235 unchecked), [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] for a person, [FORCED.groups] one row per recipient; open: whether `set` (discovery, V1, V2) is an enrolment phase usable as periods, and the person's calls.
- Siblings and duplicates: `gse175718_kidney_rejection_type` (this run, GeneICL; rejection type from blood, another cohort and target), `divat_kidney_transplant_1`, `optn_kidney_delayed_graft_function`, `transplant` (clinical transplant records, other sources); no other record holds GSE112927. External collections: GeneICL.
- Better data: none found (quick look: GoCAR is the source cohort; registry data such as OPTN/SRTR hold graft loss for far more recipients but no blood expression, another feature set).
- Papers and pages: Zhang et al. 2019; GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper ranks its 23-gene set by AUC for early acute rejection (discovery 0.80, validation 0.74) and associates the risk score with graft loss by survival analysis; GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `roc_auc` (MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` risk (30 events, 6 per test fold; TP-5); no fixed horizon: follow-ups as short as 90 days count as no loss (USE-5; a fixed horizon drops the censored); the rejection columns are later outcomes and must not be features (LEAK-10); a set (V2) selected for surveillance biopsies (selection); about 20,000 genes from raw counts (LEAK-30); the selection on TabPFN-3's score.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (approximate fit), source + (JCI Insight with GEO), shape 0 (235 recipients), risk - (30 events without a horizon).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE112927: death-censored kidney allograft loss from pre-transplant blood: death-censored kidney allograft loss from pre-transplant blood; binary; n=235 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
