---
unique_name: ovarian_cancer_trial_survival
name: ovarian
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Too Small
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
collection_period: Unknown
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=survival
- https://github.com/ErikinBC/SurvSet
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Too Small`, TP-5): 26 patients of a 1970s randomised ovarian carcinoma trial with 12 deaths in all, so a fold of five holds 2 to 3 deaths, and a fixed-horizon target fewer; a handful of units of a class per test fold and in total.
- Source: Edmonson et al., "Different chemotherapeutic sensitivities and host factors affecting prognosis in advanced ovarian carcinoma versus minimal residual disease", Cancer Treatment Reports 63:241-47 (1979); released as `ovarian` in the R package survival: "Survival in a randomised trial comparing two treatments for ovarian cancer", 26 rows x 6 columns (futime, fustat, age, resid.ds, rx, ecog.ps).
- Use case: prognosis in advanced ovarian carcinoma under two chemotherapy arms; fit approximate; collection `Samples: Over Time`, `Time: Lost`, `Target: Varying Delay`; type `Clinical Study`.
- Siblings and duplicates: none of this trial (grep on Edmonson, survival::ovarian); the ovarian records `ov_ovarian_cancer`, `ovarian_cancer_prediction`, `plco_ovarian_cancer_screening` are other data. External collections: SurvSet (arXiv 2203.03094), Rdatasets.
- Papers and pages: https://rdrr.io/cran/survival/man/ovarian.html; SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1 ("N=26 with 4 features: far too small", the run's extraction note).
- Rule: TP-5, `Too Small`: 12 deaths in all and 14 censored, 2 to 3 deaths per test fold; precedent parkinsons (8 healthy people, 2-3 per fold, retired); this run's `cfmedip_plasma_cancer_detection` (proposed `Too Small`, TP-5).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- ovarian: survival (right-censored time-to-event); paper N=26, P=4 after one-hot/filters, 54% censored; domain Clinical; original: survival::ovarian, Edmonson et al. 1979 ovarian carcinoma trial; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: N=26 with 4 features: far too small.
