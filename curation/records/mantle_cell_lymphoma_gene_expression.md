---
unique_name: mantle_cell_lymphoma_gene_expression
name: MCLcleaned
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Too Small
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
year: '2003'
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=AdapEnetClass
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/AdapEnetClass/man/MCLcleaned.html
- https://doi.org/10.1016/S1535-6108(03)00028-X
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 92 mantle cell lymphoma patients of the LLMPP (Rosenwald et al. 2003) with 574 cDNA expression values and survival (64 deaths), a cleaned copy from a variable-selection package; a real cohort with a known prognostic signal (the proliferation signature), but tiny.
- Source: Rosenwald, Wright, Wiestner et al., "The proliferation gene expression signature is a quantitative integrator of oncogenic events that predicts survival in mantle cell lymphoma", Cancer Cell 3:185-197 (2003); full data at http://llmpp.nih.gov/MCL/ (not opened). Shipped as `MCLcleaned` in the R package AdapEnetClass (Khan and Shaw, "Variable selection for survival data with a class of adaptive elastic net techniques", Statistics and Computing, 2015): "total 577 columns namely, ID: array identifier for 92 patients", "574 cDNA" values and survival; "Survival times of 64 patients were available and the remaining 28 patients were censored". One table.
- Use case: at diagnosis the haematologist estimates survival to choose between watchful waiting and intensive therapy; our reading (the paper builds a prognostic signature), fit approximate. Collection `Samples: Over Time`, `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per patient ships) → Order and windows step: ORDER.order no (the order is lost) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's reason, open) → otherwise FORCED.groups no key → L-FORCED.random; open: FORCED.reason; 92 rows give few events per test fold under a horizon.
- Siblings and duplicates: no other MCL record (grep on mantle, MCLcleaned, AdapEnetClass); LLMPP siblings `lenz_rchop_dlbcl_gene_expression` and `rosenwald_dlbcl_chemotherapy_gene_expression` (this run, DLBCL). External collections: SurvSet, AdapEnetClass.
- Better data: none found (a quick look: GSE93291, Scott et al. 2017, 123 MCL FFPE biopsies, ships no survival in its series matrix (previewed); no larger open MCL expression cohort with survival found).
- Papers and pages: https://rdrr.io/cran/AdapEnetClass/man/MCLcleaned.html; Rosenwald et al. 2003; Khan and Shaw 2015; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (the paper reports survival by signature quartiles and Cox models; the package studies variable selection); Dening et al. several (MET-5); so the fallback `roc_auc` on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: 92 patients (`Too Small`, TP-5); the 574 genes are the package author's cleaned subset of the Lymphochip (a selection by an unknown rule, PROV-2; possibly on the outcome, LEAK check); `Many features`; `Outdated` (2003 cDNA arrays, SEL-18, a note).
- Priority: gap 0, use case 0 (our reading), source + (Cancer Cell paper and package doc), shape - (92 patients), risk - (Too Small; a pre-selected gene subset).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- MCLcleaned: survival (right-censored time-to-event); paper N=92, P=574 after one-hot/filters, 30% censored; domain Omics; original: AdapEnetClass::MCLcleaned, Rosenwald et al. 2003 mantle cell lymphoma gene expression; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n; tiny.
