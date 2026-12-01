---
unique_name: divat_kidney_transplant_1
name: dataDIVAT1 / dataDIVAT3
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
collection_period: 2000-2012
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=RISCA
- http://www.divat.fr/
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/RISCA/man/dataDIVAT1.html
- https://rdrr.io/cran/RISCA/man/dataDIVAT3.html
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: samples of the French DIVAT kidney transplant data bank: 5,943 recipients transplanted 2000-2012 with age, sex, year and delayed graft function, followed to rejection, return to dialysis or death (dataDIVAT1), and 4,267 recipients of 2000-2010 with age, sex, diabetes, panel-reactive antibodies and donor age, followed to death (dataDIVAT3); real dated cohorts, but four to six inputs, and the US transplant registry holds the same task with far more.
- Source: DIVAT (Données Informatisées et VAlidées en Transplantation, http://www.divat.fr/), samples shipped in the R package RISCA (version 1.0.7): dataDIVAT1 "A data frame with 5943 French kidney transplant recipients from the DIVAT cohort", 7 variables (trajectory over "a 4-state structure": healthy, acute rejection, definitive return to dialysis, death; time1 and time2 in days; ageR; sexR; year.tx "the calendar year of the transplantation"; z "the delayed graft function"); dataDIVAT3 "4267 French kidney transplant recipients", 8 variables (ageR, sexeR, year.tx, ante.diab, pra, ageD, death.time, death), citing Le Borgne et al., Stat Methods Med Res 27(11):3397-3410 (2018) (https://rdrr.io/cran/RISCA/man/dataDIVAT1.html, .../dataDIVAT3.html). Preview (the package's `.rda` files): dataDIVAT1 transplants of 2000-2012 (265 to 653 a year), return to dialysis or death within one year for 253 recipients (3,985 known at that horizon) and within five years for 680 (2,268 known); dataDIVAT3 transplants of 2000-2010, 241 deaths (5.6%), 104 within one year. RISCA also ships dataDIVAT2 (1,837 recipients: age, HLA, retransplant, expanded-criteria donor, graft failure, no year) and dataDIVAT4 (hospital only).
- Use case: at transplantation, or at discharge once delayed graft function is known, the transplant nephrologist estimates the risk of graft failure or death in the next years, to set the follow-up; our reading, fit approximate (RISCA's samples illustrate multi-state and ROC methods). Collection `Samples: Over Time`, `Time: Dated` (the year of transplantation per row), `Target: Varying Delay`; one row per recipient; type `Dated Event Log`.
- Split: LOG.meets "cases after the data" → Order and windows step on year.tx → ORDER.windows: 13 years with 250-650 recipients each and 253 one-year failures in all, so three windows of two to three years look possible → L-ORDER.windows; open: which sample and target (DIVAT1 graft failure or death, the task; DIVAT3 death, few events), the horizon, the window size, and administrative censoring in the last years (SPLIT-9, LEAK-24). A place reading has no key: the samples carry no centre.
- Siblings and duplicates: no other record of DIVAT (grep on divat, RISCA); `gse112927_kidney_allograft_loss` (allograft loss from biopsy expression) and `optn_kidney_delayed_graft_function` (delayed graft function from donor biopsies) are other kidney transplant tasks. dataDIVAT1 and dataDIVAT3 overlap in years and probably in recipients: one task per record (PROV-6, to check). External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), RISCA.
- Better data: the OPTN Standard Transplant Analysis and Research (STAR) files (https://optn.transplant.hrsa.gov/data/view-data-reports/request-data/; HRSA and UNOS): every US kidney transplant since 1987 with recipient, donor and match variables and follow-up of graft failure and death, by data request; the same task (graft failure after a kidney transplant from transplant-time variables) with hundreds of times the recipients and many more inputs; no kidney record yet (`optn_liver_waitlist_90day_mortality` uses the same registry for the liver waitlist). The full DIVAT data bank (on request) is a version of this source (PROV-6).
- Papers and pages: RISCA's help pages; Le Borgne et al. 2018; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none on RISCA's pages; Le Borgne et al. evaluate a marker with time-dependent ROC curves (AUC at a time), which matches `roc_auc` at a fixed horizon; Dening et al. score several measures (MET-5); so `roc_auc` on graft failure or death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: z (delayed graft function) is known only after the first post-transplant week, which sets the prediction point (LEAK-10); trajectory, time1 and time2 are the outcome; four inputs in dataDIVAT1 (TP-2, TP-4); how the samples were drawn from the data bank is not stated (PROV-2); restricted full cohort.
- Priority: gap 0 (medical, binary, temporal are not thin), use case 0 (our reading), source + (a named cohort, the package's documentation, a paper for dataDIVAT3), shape 0 (thousands of recipients and a year, but four inputs), risk - (better data found; the timing of delayed graft function).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- dataDIVAT1: survival (right-censored time-to-event); paper N=5943, P=14 after one-hot/filters, 84% censored; domain Clinical; original: RISCA::dataDIVAT1, DIVAT French kidney transplantation cohort; graft failure/death after transplant; access: open (R package sample; full DIVAT cohort is restricted); the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: RISCA ships samples of the DIVAT cohort; the full cohort needs a DIVAT request.
- dataDIVAT3: survival (right-censored time-to-event); paper N=4267, P=16 after one-hot/filters, 94% censored; domain Clinical; original: RISCA::dataDIVAT3, DIVAT kidney transplant cohort (Le Borgne 2018 variant); access: open (R package sample); the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Overlaps patients with dataDIVAT1 most likely (same cohort, different extract); treat as a sibling.
