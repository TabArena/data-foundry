---
unique_name: swiss_hospital_length_of_stay_z243
name: Z243
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Database Snapshot
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=RobustAFT
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/RobustAFT/man/Z243.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 100 Swiss hospital stays of one DRG (243, medical back problems) with length of stay, cost and a few patient fields, shipped in the RobustAFT package for robust accelerated-failure-time examples; tiny, uncensored, and length of stay has far larger public data (`ny_sparcs_inpatient_length_of_stay`).
- Source: RobustAFT (Marazzi and co-authors, CRAN), dataset `Z243`: "Sample of 100 patients hospitalized for medical back problems in Switzerland"; 100 rows x 14 columns: NoAdm (admission number), APDRG (always 243), Sex, Age, LOS, CouTot (total cost), CsansInv (cost), Adm (emergency or on notification), Ass (usual or private insurance), Death, BBD, BBDaggr, Charls (undocumented numerics, likely comorbidity scores), LOSF (adjusted LOS). The help page has no source or reference section; the data likely come from Marazzi, Paccaud, Ruffieux and Beguin's work on length-of-stay distributions in Swiss hospitals (Medical Care 36:915-927, 1998), not confirmed. SurvSet: 0% censored.
- Use case: at admission the hospital's bed manager or the DRG payer estimates the length of stay to plan beds or price the case; the source names none, so the fit is approximate. Target: LOS itself (regression; no censoring), or a long stay beyond a fixed number of days. Collection: admissions over an unstated period, no date (`Samples: Over Time`, `Time: Lost`; NoAdm might be issued in sequence, unchecked); LOS known at discharge (`Target: Varying Delay`); type `Database Snapshot` (a hospital's administrative records, no date per row).
- Split: leaf [L-FORCED.random] (Random, `ForcedIIDFromTemporal`) because [DB.meets] new cases one by one, [ORDER.order] no recorded order unless NoAdm is checked as a rebuilt one, and 100 rows give no three windows ([ORDER.windows]); open: whether NoAdm is a sequential admission number.
- Siblings and duplicates: no record of RobustAFT or Z243; length-of-stay records `ny_sparcs_inpatient_length_of_stay` (`TBD -> Yes`, priority 2), `av_healthcare_analytics_length_of_stay`, `length_of_stay`; no duplicate. External collections: the SurvSet R-package collection (Drysdale 2022, arXiv 2203.03094, GitHub ErikinBC/SurvSet; not in the `collections` vocabulary, so named here only) and the survival benchmark of arXiv 2611.24837 (item 42).
- Better data: `ny_sparcs_inpatient_length_of_stay` (existing record; New York SPARCS hospital inpatient discharges, millions of stays per year, with DRG, age, sex, admission type and payer): the same target at admission with features of the same kind.
- Papers and pages: the RobustAFT help page; Marazzi et al. 1998 (Medical Care, the likely origin, not read); SurvSet; arXiv 2611.24837.
- Metric: none in the package (robust AFT fits, no prediction score); the benchmark paper (arXiv 2611.24837) scores Antolini's time-dependent C-index, the integrated Brier score, MAE-PO and X-CAL side by side and selects by each in turn: several survival measures, none for a fixed horizon; so the fallback `rmse` for LOS, or `roc_auc` for a long-stay horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: CouTot and CsansInv are costs of the stay, known only after it and driven by LOS (leak, LEAK-10, USE-3); Death and LOSF are outcomes; BBD, BBDaggr and Charls undocumented (when they are read is unknown); 100 rows, Too Small to be counted on the folds (TP-5); the original publication to trace (PROV-1, PROV-2).
- Priority: gap 0, use case 0 (none named), source 0 (a package help page without a source section), shape 0 (100 rows), risk - (better data in `ny_sparcs_inpatient_length_of_stay`; cost columns leak).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- Z243: survival (right-censored time-to-event); paper N=100, P=15 after one-hot/filters, 0% censored; domain Clinical; original: RobustAFT::Z243, Marazzi hospital length of stay for diagnosis group 243 (Swiss hospital); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: 0% censored, so effectively regression on length of stay; tiny.
