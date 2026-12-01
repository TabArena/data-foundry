---
unique_name: ecog_e1684_melanoma_interferon
name: e1684
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=smcure
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/smcure/man/e1684.html
- https://doi.org/10.1200/JCO.1996.14.1.7
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 284 patients of the ECOG trial EST 1684 of adjuvant high-dose interferon alfa-2b after resection of high-risk melanoma, with arm, age and sex and the relapse-free time; a landmark trial, but three inputs, one of them the randomised arm.
- Source: Kirkwood, Strawderman, Ernstoff et al., "Interferon alfa-2b adjuvant therapy of high-risk resected cutaneous melanoma: the Eastern Cooperative Oncology Group Trial EST 1684", J Clin Oncol 14(1):7-17 (1996) (not read); shipped as `e1684` in the R package smcure ("Eastern Cooperative Oncology Group (ECOG) data used for modeling PH semicure model"): "A data frame with 284 observations on the following 5 variables": TRT (0 control, 1 interferon), FAILTIME ("observed relapse-free time"), FAILCENS, AGE ("centered to the mean"), SEX (https://rdrr.io/cran/smcure/man/e1684.html). Preview (`e1684.rda` of smcure 2.2): 285 rows, one without age and sex; 197 relapses (69%), 127 within one year (284 known), 164 within two years (282 known); follow-up to 9.6 years.
- Use case: after resection the oncologist estimates the patient's risk of relapse to decide on adjuvant therapy and follow-up; with arm, age and sex only, the data answers the trial's question (does interferon help) more than a patient's prognosis; fit weak. Collection `Samples: Over Time` (accrual over the trial's years, not dated in the file), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (no dates or order in the copy) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's call; the agent answers no) → FORCED.risk no → FORCED.groups no (one row per patient, no periods) → L-FORCED.random; open: FORCED.reason.
- Siblings and duplicates: no other record (grep on e1684, interferon, smcure, Kirkwood); the melanoma records (`gide_melanoma_checkpoint_response` and others) are response to checkpoint therapy, other tasks. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), smcure; the cure-model literature (Ibrahim, Chen and Sinha, Bayesian Survival Analysis, 2001).
- Better data: none found (a quick look: the companion ECOG trials E1690 and E1694 appear in the cure-model literature without a public unit-level copy; the AJCC melanoma staging database is not public).
- Papers and pages: Kirkwood et al. 1996; smcure's page; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (smcure fits a cure model; the trial compares arms); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback `roc_auc` on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: three inputs, one the randomised arm (`No Signal` or `Trivial` likely, TP-2, TP-4); AGE is centred in the copy (a shift, no leak); adjuvant immunotherapy has replaced interferon (`Outdated`, SEL-18: a note).
- Priority: gap 0 (medical, binary are not thin), use case 0 (weak), source + (a trial paper and the documented package copy), shape - (284 patients, three inputs), risk - (little signal likely).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- e1684: survival (right-censored time-to-event); paper N=284, P=3 after one-hot/filters, 31% censored; domain Clinical; original: smcure::e1684, ECOG trial EST 1684 interferon alfa-2b melanoma (Kirkwood 1996); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: 3 features (treatment, sex, age); tiny.
