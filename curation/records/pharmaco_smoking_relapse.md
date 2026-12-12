---
unique_name: pharmaco_smoking_relapse
name: pharmacoSmoking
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
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
collection_period: 2005-2007
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=asaur
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/asaur/man/pharmacoSmoking.html
- https://doi.org/10.7326/0003-4819-150-7-200904070-00004
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 125 medically ill smokers of a randomised trial of triple pharmacotherapy against the nicotine patch (2005-2007), with the arm, demographics, smoking history and days to relapse; a documented trial, but tiny.
- Source: Steinberg et al., "Triple-combination pharmacotherapy for medically ill smokers: a randomized trial", Ann Intern Med 150(7):447-54 (2009), abstract: "Randomized clinical trial from 2005 to 2007. SETTING: Single primary care setting. PATIENTS: 127 smokers 18 years or older with predefined medical illnesses"; secondary outcome "the time to first relapse". Released as `pharmacoSmoking` in the R package asaur (Moore, Applied Survival Analysis Using R): 125 rows x 14 columns (id, ttr, relapse, grp, age, gender, race, employment, yearsSmoking, levelSmoking, ageGroup2, ageGroup4, priorAttempts, longestNoSmoke).
- Use case: at the quit date, a clinician chooses the cessation treatment and follow-up from the smoker's relapse risk; the trial compares two treatments and names no prediction; fit approximate. Target: relapse within a fixed horizon (for example 26 weeks, the trial's primary time point) from `ttr` and `relapse`. Collection `Samples: Over Time` (recruited 2005-2007), `Time: Lost`, `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per row) → ORDER.order no (no date, no id issued in sequence) → Forced step: FORCED.test nothing measurable, FORCED.reason and FORCED.risk answered no by the agent (a person's questions) → FORCED.groups: one row per patient, no periods → leaf [L-FORCED.random] `ForcedIIDFromTemporal`; open: none beyond the forced step's questions for a person.
- Siblings and duplicates: none (grep on pharmacoSmoking, Steinberg). External collections: SurvSet; asaur.
- Better data: none found in a quick look (the unit data of larger cessation trials are not public).
- Papers and pages: https://rdrr.io/cran/asaur/man/pharmacoSmoking.html; Steinberg et al. 2009 (PubMed abstract); SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Metric: none for a prediction (the trial's primary outcome is CO-confirmed 7-day point abstinence at 26 weeks, an effect estimate); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL side by side, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `ageGroup2` and `ageGroup4` are cuts of `age` (CLEAN); `grp` is the randomised arm, an input when the use case predicts under the chosen treatment; 125 patients with about 85 relapses (32% censored per Dening), so the minority within a long horizon are the abstainers (TP-5 to count); how losses to follow-up are coded in the asaur copy (the paper counted them as smoking).
- Priority: gap 0, use case 0, source + (Ann Intern Med and the asaur package), shape - (125 patients), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- pharmacoSmoking: survival (right-censored time-to-event); paper N=113, P=15 after one-hot/filters, 32% censored; domain Socioeconomic; original: asaur::pharmacoSmoking, Steinberg et al. 2009 triple pharmacotherapy trial, time to smoking relapse (125 patients); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny.
