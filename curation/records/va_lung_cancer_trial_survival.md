---
unique_name: va_lung_cancer_trial_survival
name: veteran
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Outdated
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
year: '? (1973)'
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=survival
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survival/man/veteran.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the Veterans' Administration randomised trial of two chemotherapy regimens in 137 men with advanced inoperable lung cancer (Prentice 1973; Kalbfleisch and Prentice 1980), with cell type, Karnofsky score, months since diagnosis, age and prior therapy; a tiny, old classic, scorable as a fixed-horizon target but far from today's treatment.
- Source: survival package `veteran`: "Randomised trial of two treatment regimens for lung cancer", source Kalbfleisch and Prentice, The Statistical Analysis of Failure Time Data (Wiley, 1980); first analysed in Prentice, "Exponential survivals with censoring and explanatory variables", Biometrika 60 (1973). 137 rows x 8 columns: trt (standard or test), celltype (squamous, small cell, adeno, large), time, status, karno, diagtime (months from diagnosis to randomisation), age, prior (prior therapy). 7% censored (SurvSet).
- Use case: at randomisation the oncologist estimates survival of a patient with advanced lung cancer, to discuss prognosis and palliative care; the source names none, fit approximate. Target: death within a fixed horizon (for example 6 months; most patients die within a year), patients censored earlier dropped (USE-5); trt is randomised and known at the prediction point. Collection: patients enrolled over the trial's accrual, no dates (`Samples: Over Time`, `Time: Lost`); death after a varying delay (`Target: Varying Delay`); one row per patient; type `Clinical Study`.
- Split: leaf [L-FORCED.random] (Random, `ForcedIIDFromTemporal`) because [CLI.meets] later patients, [CLI.dated] no date, [ORDER.order] no order (row order not checked as an enrolment order), nothing measurable at [FORCED.test]; open: whether the row order follows enrolment (none documented).
- Siblings and duplicates: `ncctg_lung_cancer_survival` (unscreened; the NCCTG advanced lung cancer cohort of the same package, 228 patients, another trial); no duplicate. External collections: the SurvSet R-package collection (Drysdale 2022, arXiv 2203.03094, GitHub ErikinBC/SurvSet; not in the `collections` vocabulary, so named here only) and the survival benchmark of arXiv 2611.24837 (item 42); a staple of survival textbooks.
- Better data: none found (quick look: the survival package's lung cancer sets; `ncctg_lung_cancer_survival` is 228 patients from another trial, no clear gain; the SEER records hold breast, renal and bone cancers, no lung-cancer survival record; Project Data Sphere's lung trial arms not checked).
- Papers and pages: Prentice 1973; Kalbfleisch and Prentice 1980 (and 2002, second edition); SurvSet; arXiv 2611.24837.
- Metric: none in the source (parametric hazard models); the benchmark paper (arXiv 2611.24837) scores Antolini's time-dependent C-index, the integrated Brier score, MAE-PO and X-CAL side by side and selects by each in turn: several survival measures, none for a fixed horizon; so the fallback `roc_auc` on the fixed-horizon target (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: 137 patients, fewer after dropping early censoring: Too Small to be counted per class on the folds (TP-5); 1960s chemotherapy and a male veteran population (`Outdated` as a note, SEL-18; `Not Representative` to weigh); Karnofsky score and cell type likely carry most of the signal (TP-4 to check).
- Priority: gap 0, use case 0 (none named), source + (a published trial in a standard text), shape 0 (137 patients, 6 features), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- veteran: survival (right-censored time-to-event); paper N=137, P=8 after one-hot/filters, 7% censored; domain Clinical; original: survival::veteran, Veterans' Administration lung cancer trial (Prentice 1973); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny classic.
