---
unique_name: nki_70_gene_breast_cancer
name: nki70
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
collection_period: Unknown
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=penalized
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/penalized/man/nki70.html
- https://doi.org/10.1056/NEJMoa021967
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 144 lymph-node-positive breast cancer patients of the NKI cohort of van de Vijver et al. (2002) with five clinical factors and the 70 signature genes, followed to distant metastasis or death; a documented prognosis cohort, but a cut of the NKI cohort that `dutch_breast_cancer_gene_expression_dbcd` also holds, and METABRIC is the larger data for the task.
- Source: van de Vijver et al., "A gene-expression signature as a predictor of survival in breast cancer", NEJM 347(25):1999-2009 (2002); the cut is `nki70` in the R package penalized (Goeman): 144 lymph node positive patients, columns `time` (metastasis-free follow-up, months), `event` (metastasis or death), `Diam`, `N`, `ER`, `Grade`, `Age` and 70 gene expression columns (TSPYL5 ... C20orf46); its note: "The 70 gene signature was trained on lymph node negative patients only." One table, 77 columns.
- Use case: after surgery, the oncologist estimates the risk of distant metastasis to decide on adjuvant chemotherapy, the use of the 70-gene signature (MammaPrint); direct for the signature, approximate for this node-positive cut. Target: metastasis or death within 5 years from `time` and `event`, patients censored earlier dropped (USE-5). Collection `Samples: Over Time` (patients operated over years), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per row) → ORDER.order no (no date, no id issued in sequence) → Forced step: FORCED.test nothing measurable, FORCED.reason and FORCED.risk answered no by the agent (a person's questions) → FORCED.groups: one row per patient, no periods → leaf [L-FORCED.random] `ForcedIIDFromTemporal`; open: none beyond the forced step's questions for a person.
- Siblings and duplicates: `dutch_breast_cancer_gene_expression_dbcd` (no verdict yet; SurvSet `DBCD`, 295 patients x 4,919 genes, van Houwelingen et al. 2006, which the run's note calls the NKI 295 cohort of van de Vijver 2002): if so, the 144 node-positive patients are part of the 295 and the two records are cuts of one cohort (PROV-6, to confirm, PROV-5); nki70 adds the five clinical factors, DBCD the full gene set; one record of the NKI cohort with clinical and expression data should enter, the curator decides which. `vant_veer_breast_cancer_gene_expression` (no verdict yet; the 78 node-negative patients of van 't Veer 2002, other patients). External collections: SurvSet; the penalized package.
- Better data: `metabric_breast_cancer_clinical` (an existing record, `TBD -> Yes`): about 2,500 primary breast tumours with clinical data, expression and long follow-up, the same prognosis after surgery; no new hit.
- Papers and pages: https://rdrr.io/cran/penalized/man/nki70.html; van de Vijver et al. 2002 (not read in full); van 't Veer et al., Nature 2002 (the signature); SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Metric: none fixed by the source as one criterion (van de Vijver report hazard ratios and survival curves by signature group, per the abstract); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL side by side, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the cohort overlap with DBCD (PROV-6); 144 patients and about 48 events (67% censored per Dening), fewer within 5 years (TP-5 to count); the 70 genes were chosen on node-negative patients of the same institute, not on these rows (the help page), so no selection leak on them, to confirm (LEAK-27); 70 gene columns on 144 rows.
- Priority: gap 0, use case + (adjuvant chemotherapy, the signature's stated purpose), source + (NEJM and the penalized package), shape - (144 patients), risk - (a cut of a cohort another record holds; METABRIC is larger).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- nki70: survival (right-censored time-to-event); paper N=144, P=76 after one-hot/filters, 67% censored; domain Omics; original: penalized::nki70, NKI 70-gene signature cohort (van de Vijver 2002), 144 lymph-node-positive patients; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Overlaps DBCD and vdv (NKI cohorts).
