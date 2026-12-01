---
unique_name: copenhagen_stroke_study_survival
name: cost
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
- https://cran.r-project.org/package=pec
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/pec/man/cost.html
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 518 acute stroke patients of the Copenhagen Stroke Study with age, sex, eight history and risk-factor flags, stroke subtype, the Scandinavian Stroke Scale score at admission and cholesterol, followed to death for up to about 11.7 years; a real cohort with admission-time inputs, but small, and a far larger stroke trial for the same task already has a record.
- Source: the Copenhagen Stroke Study (a prospective, community-based cohort of 1,197 consecutive acute stroke patients of one stroke unit at Bispebjerg Hospital, Copenhagen), Jørgensen, Nakayama, Reith, Raaschou and Olsen, "Acute stroke with atrial fibrillation. The Copenhagen Stroke Study", Stroke 27(10):1765-1769 (1996) (not read); shipped as `cost` in the R package pec: "This data set contains a subset of the data from the Copenhagen stroke study", "the observations of 518 stroke patients", 15 columns (age, sex, hypTen, ihd, prevStroke, othDisease, alcohol, diabetes, smoke, atrialFib, hemor, strokeScore "at admission to the hospital", cholest, time in days, status), citing also Mogensen, Ishwaran and Gerds 2010 (https://rdrr.io/cran/pec/man/cost.html). Preview (`cost.rda` of pec 2025.06.24): 404 deaths (78%), 96 within one year and 183 within three years, every row known at both horizons. How the 518 were drawn from the 1,197 is not stated.
- Use case: at admission for an acute stroke the stroke physician estimates the risk of death within a year from the history, subtype and stroke severity, to plan care and inform the family; our reading, fit approximate (the package uses the data to compare survival models). Collection `Samples: Over Time` (consecutive admissions, not dated in the file), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (no dates or order in the copy) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's call; the agent answers no) → FORCED.risk no → FORCED.groups no (one row per patient, no periods) → L-FORCED.random; open: FORCED.reason.
- Siblings and duplicates: no other record of this study (grep on copenhagen, pec, cost); `international_stroke_trial_outcome` (`TBD -> Yes`, 3) and `international_stroke_trial` hold the International Stroke Trial; `charls_incident_stroke` is incident stroke, another task. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), pec.
- Better data: `international_stroke_trial_outcome` (existing record): the International Stroke Trial database, 19,435 acute stroke patients randomised 1991-1996 with the variables at randomisation (age, sex, consciousness, deficits, subtype, atrial fibrillation) and death or dependency at 14 days and six months, an open data paper (Sandercock et al., Trials 2011); the same task (outcome after an acute stroke from admission findings) with about 37 times the patients, though only six months of follow-up.
- Papers and pages: Jørgensen et al. 1996; Mogensen, Ishwaran and Gerds, "Evaluating random forests for survival analysis using prediction error curves", J Stat Softw 50(11) (2012); SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: Mogensen et al. compare models on this data by prediction error curves (the time-dependent Brier score), the purpose of pec: one criterion of a methods paper, not a decision's (MET-5 to weigh); else Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback `roc_auc` on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the Scandinavian Stroke Scale at admission is a published severity score that may carry most of the signal (`Trivial`, TP-4); 518 patients (TP-5 is fine at one year: 96 deaths); the subset's selection is unexplained (PROV-2); a cohort from before thrombolysis and thrombectomy (`Outdated`, SEL-18: a note).
- Priority: gap 0 (medical, binary are not thin), use case 0 (our reading), source + (a cohort paper and the documented package copy), shape - (518 patients), risk - (better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- cost: survival (right-censored time-to-event); paper N=518, P=13 after one-hot/filters, 22% censored; domain Clinical; original: pec::cost, Copenhagen Stroke Study (Jørgensen 1996), stroke with atrial fibrillation; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN).
