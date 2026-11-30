---
unique_name: support_physician_survival_estimate
name: 'SUPPORT: death within 2 months with the physician''s survival estimate'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- Dated Event Log
original_source: Other
collection_period: 1989-1991
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://hbiostat.org/data/repo/supportdesc
- https://doi.org/10.3886/ICPSR02957.v2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and a one-off test on the public files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> 2nd Tier`, priority 1: death within two months with the physician's day-3 estimate of 2-month survival (`prg2m`) as an input, phase I of SUPPORT; on the patients who have an estimate the models gain only 1.6-4.2% log loss over the estimate's calibrated rate, and the rows are those of the shipped `2_month_survival_rate_prediction` plus one column its curator kept out by use case.
- Source: SUPPORT (Study to Understand Prognoses and Preferences for Outcomes and Risks of Treatments), 9,105 seriously ill adults in five US teaching hospitals; support2.csv on hbiostat (Vanderbilt, 2003) and ICPSR 2957 (doi 10.3886/ICPSR02957.v2, terms forbid redistribution). hbiostat's description: "prg2m: Physician's 2-month survival estimate for pt."; "You also will probably not want to use prg2m, prg6m, dnr, dnrday". Death is known for everyone (study follow-up and the National Death Index).
- Task as tested (one-off test, 2026-11-30): phase I only, the 4,301 patients of the five file blocks the sibling's definition calls phase I, because in phase II's intervention arm physicians were shown the model's prognoses, so their estimates there may echo it; 4,232 alive after day 3, 1,446 dead by day 60; `prg2m` missing for 962 (23%).
- Use case: on study day 3 the physician has given an estimate of 2-month survival; a model refines it from the physiology and diagnosis, to inform the talk about goals of care and resuscitation (USE-6: the estimate is the physician's own, made before the outcome). Knaus et al. 1995 (Ann Intern Med 122:191) report this pattern: physician estimates and the SUPPORT model alike near ROC area 0.8, the two combined higher; fit approximate (the source frames the model as an objective estimate beside the physician's, and the sibling's curator chose that framing: CC 2026-10-26, Lennart, `prg2m` and `prg6m` out by use case). Collection: patients enrolled over 1989-1991 (phase I), entry dates rebuilt on the sibling (`Time: Dated` there); a fixed 60-day horizon; one row per patient; type `Dated Event Log`, as the sibling.
- Split: leaf L-ORDER.windows (Temporal, windows on the rebuilt entry date, a 60-day gap), the sibling's decision (CC 2026-11-19, Andrej); open: whether phase I alone, after the USE-7 drop (about 3,270 patients), holds three windows above the training floor (SPLIT-14).
- Siblings and duplicates: `2_month_survival_rate_prediction` (`Yes`, shipped; both phases, 8,967 patients, the same target, the estimates out by use case): a distinct task only if the curator accepts the correction framing; otherwise another cut of the same rows with one column added (PROV-6, curator's call). External collections: none beyond the sibling's.
- Better data: `pips2_clinician_survival_predictions` (PiPS2, UCL; the 2021 release, doi:10.5522/04/13726900, CC0, holds the patient features): 1,833 adults with incurable advanced cancer referred to palliative care in England, 2016-2018, with the clinicians' survival estimate, bloods, performance status and symptoms, and dates of death from NHS Digital for everyone (1,040 deaths by day 60); the 2022 release (doi:10.5522/04/19212984) has the doctors' and nurses' estimates separately but no patient features or id; 27 years newer and open, but smaller and cancer only. Found by the data scout of 2026-11-30.
- Papers and pages: Knaus et al. 1995 (abstract); the SUPPORT intervention trial (JAMA 274:1591, 1995) for phase II; hbiostat's support description (read 2026-11-30).
- Metric: ROC AUC, as on the sibling (the source's ROC area of the prognostic model, CC 2026-10-26); log loss also against the estimate's rates (TP-4); inputs none.
- Evidence (one-off test, 2026-11-30): a calibrated baseline (a spline plus logistic fit on `prg2m` alone) against logistic regression, LightGBM and a random forest, 3 folds x 10 repeats, paired per fold. Over all phase I patients log loss 7.3-10.1% below, but that counts the 962 without an estimate; on patients with an estimate 1.6-4.2% (random forest ahead on 26 of 30 folds); six months similar (2.5-4.6% with an estimate). ROC AUC: the physician alone 0.80, the features alone about 0.80, both 0.82-0.83.
- Risks for /add-dataset: patients without an estimate leave the task (USE-7); the gain over the estimate is small (TP-4 step 2, the curator's call whether it changes a goals-of-care decision); the phase II estimates may echo the shown model, so phase I only; the sibling's leak drops (adls, adlsc, adlp, edu, income; sps, aps, surv2m, surv6m) apply; ICPSR terms forbid redistribution, but `prg2m` also ships in support2.csv on hbiostat.
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case 0 (the source compares the physician with the model rather than refining one; the sibling's curator framed it the other way), source + (SUPPORT papers, hbiostat and ICPSR codebooks), shape + (about 3,270 patients with an estimate, mixed types, dated), risk - (gain over the estimate 1.6-4.2%, rows shared with a shipped dataset), better data found - (PiPS2).

Created 2026-11-30 as a clinical decision correction candidate: death within two months of study entry, with the physician's day-3 estimate of 2-month survival (`prg2m`) as an input. Sibling task of `2_month_survival_rate_prediction`, whose definition keeps the physician's estimates out by use case (CC 2026-10-26, Lennart).
