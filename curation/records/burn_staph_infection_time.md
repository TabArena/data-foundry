---
unique_name: burn_staph_infection_time
name: burn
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
- https://cran.r-project.org/package=iBST
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/KMsurv/man/burn.html
- https://cran.r-project.org/package=KMsurv
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 154 burn patients with the wound-cleansing protocol, sex, race, burned surface, burn sites and type, and the days to a Staphylococcus aureus infection; a real clinical cohort, but 48 infections, one centre, and a treatment column that likely marks the period before and after a protocol change.
- Source: Ichida, Wassell, Keller and Ayers, "Evaluation of protocol change in burn-care management using the Cox proportional hazards model with time-dependent covariates", Stat Med 12:301-310 (1993) (not read); the data as published in Klein and Moeschberger, Survival Analysis: Techniques for Censored and Truncated Data (Springer, 1997), section 1.6, shipped as `burn` in KMsurv (also iBST): "154 rows and 17 columns": Z1 treatment (0 routine bathing, 1 body cleansing), Z2 gender, Z3 race, Z4 percentage of surface burned, Z5-Z10 burn-site flags (head, buttock, trunk, upper leg, lower leg, respiratory tract), Z11 burn type, T1/D1 time to excision, T2/D2 time to prophylactic antibiotics, T3/D3 time to Staphylococcus aureus infection (https://rdrr.io/cran/KMsurv/man/burn.html). Preview (Rdatasets CSV of KMsurv::burn): 48 infections, follow-up to day 97; by day 14, 35 infections with 124 rows known at that horizon; by day 21, 42 of 101.
- Use case: on admission to the burn unit the team estimates the patient's risk of a staphylococcal infection in the first weeks, to decide on prophylaxis and isolation; our reading, fit approximate (the source evaluates a change of the cleansing protocol). Collection `Samples: Over Time`, `Time: Lost` (no admission dates; Z1 probably separates the patients before and after the protocol change, as the paper's title suggests: to check), `Target: Varying Delay`; one row per patient; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no → Order and windows step: ORDER.order no (no dates or order in the copy) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's call; the agent answers no) → FORCED.risk no → FORCED.groups no (one row per patient, no periods) → L-FORCED.random; open: whether Z1 is the period (then two periods to measure, FORCED.test, and FORCED.periods likely no with two periods, L-FORCED.too-small), FORCED.reason, and the horizon.
- Siblings and duplicates: no other record (grep on burn, KMsurv, Ichida, staphyl); `crash2_trauma_early_death` is another acute-care task. External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), KMsurv, iBST.
- Better data: none found (a quick look: the American Burn Association's burn registry (NBR, now BCQP) is by application and records outcomes and complications without a public unit-level release; no public burn-infection cohort turned up).
- Papers and pages: Ichida et al. 1993; Klein and Moeschberger 1997; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (Ichida et al. estimate a protocol effect; the KMsurv page names none); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback `roc_auc` on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: excision (T1/D1) and prophylactic antibiotics (T2/D2) happen after admission and go, or they move the prediction point (LEAK-10); T3/D3 are the outcome; 48 events, about ten per test fold at a two-week horizon (`Too Small`, TP-5); Z1 mixes treatment and period.
- Priority: gap 0 (medical, binary are not thin), use case 0 (our reading), source + (a paper and a textbook), shape - (154 patients), risk - (Too Small likely; post-admission columns).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- burn: survival (right-censored time-to-event); paper N=154, P=13 after one-hot/filters, 69% censored; domain Clinical; original: iBST::burn (also KMsurv), Ichida et al. 1993: time to staphylococcus infection in burn patients; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny.
