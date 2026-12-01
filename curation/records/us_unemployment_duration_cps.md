---
unique_name: us_unemployment_duration_cps
name: UnempDur / Unemployment
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Survey
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '1996'
domain: social science
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=Ecdat
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/Ecdat/man/UnempDur.html
- https://www.econometricsociety.org/publications/econometrica/1996/05/01/unemployment-insurance-rules-joblessness-and-part-time-work
- https://rdrr.io/cran/Ecdat/man/Unemployment.html
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: 3,343 unemployment spells of displaced workers from the CPS Displaced Worker Supplements (McCall, Econometrica 1996) with UI claim, replacement and disregard rates, prior wage, tenure and age; a fixed-horizon target (still jobless after 26 weeks, the UI benefit limit) fits the worker-profiling decision of US unemployment-insurance agencies; the same survey now runs to 2024 on IPUMS CPS (better data).
- Source: McCall, "Unemployment insurance rules, joblessness, and part-time work", Econometrica 64(3):647-682 (1996), "using data from the Current Population Survey's Displaced Worker Supplements"; shipped as Ecdat `UnempDur` (and in Cameron and Trivedi 2005, Microeconometrics, ch. 17-19): 3,343 rows x 11 columns: spell (two-week intervals), censor1 (re-employed full-time), censor2 (part-time), censor3 (re-employed, left, status unknown), censor4 (still jobless), age, ui, reprate, disrate, logwage (1985 dollars), tenure. SurvSet keeps 3,241 rows, 39% censored. Which DWS waves (1986-1992 likely) the paper uses was not confirmed (paywalled).
- The record also names `Unemployment` (Ecdat; Romeo, Journal of Applied Econometrics 14(6), 1999): "a cross-section from 1993" of 452 US individuals, weeks of the first unemployment spell, race, sex, reason, search intensity, public agency use, full-time search at four surveys. Another source with the same task, not a duplicate (PROV-4); the main session may give it its own record. This screening covers `UnempDur`.
- Use case: when a claimant files for unemployment insurance, the state agency's Worker Profiling and Reemployment Services model scores the risk of exhausting benefits, to refer the likely long-term unemployed to reemployment services; fit approximate (the source studies the effect of UI rules, not a profiling model; displaced workers recall the spell, they are not scored at filing). Target: jobless at 26 weeks (13 two-week intervals), spells censored earlier dropped (USE-5); the competing exits (full-time, part-time) collapse into re-employment. Collection: spells started over years before each survey wave, no wave or year column in Ecdat (`Samples: Over Time`, `Time: Lost`); the spell end at a varying delay, censored at the interview (`Target: Varying Delay`); one spell per person; type `Survey`.
- Split: leaf [L-FORCED.random] (Random, `ForcedIIDFromTemporal`) because [SUR.meets] later respondents or the population at a later round, [ORDER.order] the release keeps no wave or year, nothing measurable at [FORCED.test]; open: whether McCall's file or the CPS raw waves can date the rows (then [L-ORDER.windows] on the survey year).
- Siblings and duplicates: no record of UnempDur, McCall or the DWS; unemployment-adjacent records (`wioa_employment_after_exit`, in draft PR 67; `census_income`) hold other targets; no duplicate. External collections: the SurvSet R-package collection (Drysdale 2022, arXiv 2203.03094, GitHub ErikinBC/SurvSet; not in the `collections` vocabulary, so named here only) and the survival benchmark of arXiv 2611.24837 (item 42); Cameron and Trivedi's textbook data.
- Better data: IPUMS CPS Displaced Worker Supplement (https://cps.ipums.org/cps-action/variables/DWLOSTJOB; U.S. Census Bureau and BLS, harmonised by IPUMS; January 1984-1992, February 1994-2000 and January of every even year 2002-2024, displaced workers of the past 3 or 5 years, with weeks without work, UI receipt, tenure and earnings of the lost job): the same survey and target over 40 years and about 20 waves instead of four (a newer release of the same source, PROV-6, so the curator decides which enters).
- Papers and pages: McCall 1996; Cameron and Trivedi 2005; Romeo 1999 (Unemployment); SurvSet; arXiv 2611.24837.
- Metric: McCall 1996 estimates a competing-risks hazard model, no prediction metric; the benchmark paper (arXiv 2611.24837) scores Antolini's time-dependent C-index, the integrated Brier score, MAE-PO and X-CAL side by side and selects by each in turn: several survival measures, none for a fixed horizon; so the fallback `roc_auc` on the 26-week target (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: `ui` (filed a claim) and the rates are set at the start of the spell, fine; spells recalled up to five years back (recall error, heaping at round durations); the four censor flags are the outcome and go; the horizon label drops spells censored before 26 weeks; the waves are not in the release, so no temporal split without the raw CPS.
- Priority: gap + (social science thin, 3 accepted), use case 0 (written by the curation, the source names none), source + (Econometrica, CPS), shape + (3,343 spells, 6 features), risk - (better data: the IPUMS DWS waves to 2024).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- UnempDur: survival (right-censored time-to-event); paper N=3241, P=6 after one-hot/filters, 39% censored; domain Socioeconomic; original: Ecdat::UnempDur, McCall 1996 CPS displaced worker supplements, unemployment spells; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN).
- Unemployment: survival (right-censored time-to-event); paper N=450, P=7 after one-hot/filters, 44% censored; domain Socioeconomic; original: Ecdat::Unemployment, Romeo 1999 unemployment duration; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Tiny.
