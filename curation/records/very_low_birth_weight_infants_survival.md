---
unique_name: very_low_birth_weight_infants_survival
name: vlbw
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
original_source: Website
year: '? (1992)'
collection_period: 1981-1987
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://hbiostat.org/data/
- https://github.com/ErikinBC/SurvSet
- https://hbiostat.org/data/repo/vlbw.html
- https://hbiostat.org/data/repo/Cvlbw.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 671 very-low-birth-weight infants (<1,600 g) born 1981-87 and cared for at Duke University Medical Center, with birth date, birth weight, gestational age, delivery, Apgar, maternal treatments and early neonatal events, from Vanderbilt's biostatistics data page; dated and real, but small and old, and the NCHS linked birth/infant death files hold the same target for millions of births.
- Source: Vanderbilt Department of Biostatistics data page (Frank Harrell), `vlbw`: "Data on 671 infants with very low (<1600 grams) birth weight from 1981-87 were collected at Duke University Medical Center by Dr. Michael O'Shea"; paper O'Shea, Savitz, Hage and Feinstein, Paediatric and Perinatal Epidemiology 6:352-362 (1992), on prenatal events and intraventricular haemorrhage. 671 rows x 26 columns: birth (date of birth), exit (date of death or discharge), hospstay, lowph (lowest pH in the first 4 days), pltct, race, bwt, gest, inout (born at Duke or transported), twn, lol (labour hours, 381 missing), magsulf, meth, toc, delivery, apg1, vent, pneumo, pda, cld (oxygen at 30 days), pvh, ivh, ipe, year, sex, dead. The source's response of interest is IVH; SurvSet makes dead with hospstay the survival outcome (257 rows after listwise deletion, 86% censored, that is about 36 deaths).
- Use case: at NICU admission the neonatologist estimates the risk of death, to counsel parents and set the intensity of care (as CRIB-type scores do); the source names IVH risk factors, not a decision, so the fit is approximate. Target: death before discharge or within 28 days from birth, exit and dead; the features at birth only (bwt, gest, sex, race, twn, inout, delivery, apg1, maternal treatments; lowph and pltct of the first 4 days for a later prediction point). Collection: infants born over 1981-87 with the birth date per row (`Samples: Over Time`, `Time: Dated`); death or discharge after a varying stay (`Target: Varying Delay`); type `Dated Event Log` (a clinical set whose rows record a date, SPLIT-34 rule 3).
- Split: leaf [L-ORDER.windows] (Temporal, windows on the birth date) because [LOG.meets] cases after the data, [ORDER.order] the birth date is recorded; open: [ORDER.windows], whether seven years and about 670 infants give three test windows with deaths in each (otherwise [ORDER.exception] or the Forced step); the source names a secular trend in the outcome as of interest.
- Siblings and duplicates: `lowbwt` (`No`, `AHDS`, an OpenML BNG set, unrelated); `nchs_linked_birth_infant_death` (draft PR 67, `Yes`) and `nchs_infant_death_after_apgar` (draft PR 169, `TBD -> 2nd Tier`), the national files of the same target; `nchs_natality_birth_weight`, `nvss_natality_pregnancy_outcomes` (other targets); no duplicate. External collections: the SurvSet R-package collection (Drysdale 2022, arXiv 2203.03094, GitHub ErikinBC/SurvSet; not in the `collections` vocabulary, so named here only) and the survival benchmark of arXiv 2611.24837 (item 42).
- Better data: `nchs_linked_birth_infant_death` (draft PR 67; https://www.cdc.gov/nchs/nvss/linked-birth.htm, NCHS, every US birth with death in the first year linked, about 3.6-4 million births a year over decades, with birth weight, gestation, plurality, delivery, Apgar and maternal factors): infant death from birth characteristics, of which VLBW infants are a cut with tens of thousands a year; the version after the 5-minute Apgar is `nchs_infant_death_after_apgar` (draft PR 169).
- Papers and pages: O'Shea et al. 1992; the hbiostat data page and its variable list (Cvlbw.html); SurvSet; arXiv 2611.24837.
- Metric: the source page names none (an epidemiological study of IVH); the benchmark paper (arXiv 2611.24837) scores Antolini's time-dependent C-index, the integrated Brier score, MAE-PO and X-CAL side by side and selects by each in turn: several survival measures, none for a fixed horizon; so the fallback `roc_auc` on death before discharge (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: vent, pneumo, pda, cld, pvh, ivh, ipe and hospstay are events during the stay, after birth (USE-3, LEAK-10): out at a birth prediction point; exit, hospstay and dead build the target; the page warns "Some errors in the data (primarily lengths of hospitalizations)" with a correction note; heavy missingness (lol 381, magsulf 247); about 36 deaths among the 257 complete rows of SurvSet (the total among 671 not counted), few per window (TP-9); 1980s neonatal care (`Outdated` to weigh, SEL-18).
- Priority: gap 0, use case 0 (none named), source + (a documented university data page and a paper), shape 0 (671 infants, under about 1,000), risk - (better data in the NCHS linked files; in-stay columns).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- vlbw: survival (right-censored time-to-event); paper N=257, P=30 after one-hot/filters, 86% censored; domain Clinical; original: Vanderbilt hbiostat vlbw, very low birth weight infants (O'Shea 1992), 671 infants; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Paper N=257 after listwise deletion; lowbwt record is unrelated (OpenML BNG).
