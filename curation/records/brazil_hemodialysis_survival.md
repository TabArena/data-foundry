---
unique_name: brazil_hemodialysis_survival
name: Dialysis
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2003'
collection_period: Jan 1998 - Aug 2000
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=RcmdrPlugin.survival
- https://github.com/ErikinBC/SurvSet
- https://doi.org/10.1093/intqhc/mzg035
- https://rdrr.io/cran/RcmdrPlugin.survival/man/Dialysis.html
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 6,805 haemodialysis patients of the 67 federally funded clinics of Rio de Janeiro State, January 1998 to August 2000, with centre, age, primary disease and the month dialysis began, followed to death or the study end; a real multi-centre cohort with dated starts, but three patient inputs and a source that profiles centres rather than predicting for patients.
- Source: Sá Carvalho, Henderson, Shimakura and Sousa, "Survival of hemodialysis patients: modeling differences in risk of dialysis centers", Int J Qual Health Care 15(3):189-196 (2003), doi 10.1093/intqhc/mzg035 (abstract: 11,579 patients in 67 facilities, 1998-2001, from routine information systems, a proportional hazards model "with time-varying covariates and prevalent data" and a centre frailty). The public copy is `Dialysis` in the R package RcmdrPlugin.survival: "6,805 hemodialysis patients treated at all federally funded clinics in Rio de Janeiro State", 7 columns: center (67), age, begin ("Month treatment began, where 1 = January 1998"), end ("The study ended in month 44 (August 2000)"), event (1 = death), time (end - begin), disease (congen, diabetes, hypert, other, renal). One table. How the 6,805 were drawn from the paper's 11,579 is not stated (to check).
- Use case: when a patient starts haemodialysis the nephrologist, or the state's health system, estimates the risk of death in the first year (care planning; the paper's own aim is profiling centres for quality of care); fit approximate (three patient inputs, the centre a code). Collection `Samples: Over Time`, `Time: Dated` (the month of start per row), `Target: Varying Delay` (death or the study end in August 2000); one row per patient, centres hold many patients; type `Dated Event Log`.
- Split: LOG.meets reads "cases after the data" (later starts) → Order and windows step on `begin` (44 months; death within 12 months leaves starts up to month 32) → L-ORDER.windows if the windows check passes; or "a place or group the data does not contain" (a new centre) → Place step → L-PLACE.groups (centres held out); open: which one the use case implies (SPLIT-3: one regime), whether prevalent patients (on dialysis before January 1998, which the paper models) carry begin = 1 (left truncation), and the deaths per window.
- Siblings and duplicates: no other record of this cohort (grep on dialysis, hemodialysis, Rio de Janeiro, Carvalho); `optn_kidney_delayed_graft_function` and `elaia1_aki_progression` are other kidney tasks. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), RcmdrPlugin.survival.
- Better data: none found (a quick look: the NIDDK HEMO Study, https://repository.niddk.nih.gov/study/7, 2,677 trial participants on request, fewer patients with more features; papers with 5,000-11,500 incident patients, Sheng et al. 2020 and the AROii database, release no data; USRDS needs a data-use agreement and was not checked).
- Papers and pages: Sá Carvalho et al. 2003 (abstract read); https://rdrr.io/cran/RcmdrPlugin.survival/man/Dialysis.html; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (the paper reports relative risks from Cox and frailty models, abstract); Dening et al. score Antolini's C-index, IBS, MAE-PO and X-CAL, several measures (MET-5); so the fallback `roc_auc` on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `end`, `time` and `event` are the outcome (LEAK-10); `begin` is the calendar month and the time key, with prevalent cases possibly piled at month 1 (left truncation, SPLIT-9); `center` is an input under a forward split and the group under a place split (SPLIT-3); three patient inputs (TP-2, age likely dominant, TP-4); the subset of the paper's patients is unexplained (PROV-2).
- Priority: gap 0 (medical, binary, temporal are not thin), use case 0 (approximate; the source profiles centres), source + (a paper and the documented package copy), shape + (6,805 patients, 67 centres, dated starts), risk - (three patient inputs, prevalent cases).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- Dialysis: survival (right-censored time-to-event); paper N=6805, P=16 after one-hot/filters, 76% censored; domain Clinical; original: RcmdrPlugin.survival::Dialysis, hemodialysis patients in Rio de Janeiro centres (Carvalho et al. 2003); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN).
