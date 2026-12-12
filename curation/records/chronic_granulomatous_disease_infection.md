---
unique_name: chronic_granulomatous_disease_infection
name: cgd
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
- Tiny Data
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '1991'
collection_period: Aug 1988 - Mar 1989
domain: medical & healthcare
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=survival
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survival/man/cgd.html
- https://doi.org/10.1056/NEJM199102213240801
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the 128 patients with chronic granulomatous disease of a 13-centre placebo-controlled trial of interferon gamma, randomised August 1988 to March 1989, with arm, age, sex, height, weight, inheritance, steroid and prophylactic antibiotic use and the times of serious infections; a real trial with dated rows, but a rare disease, about 25 first infections within 180 days, and a trial built to test a treatment.
- Source: The International Chronic Granulomatous Disease Cooperative Study Group, "A controlled trial of interferon gamma to prevent infection in chronic granulomatous disease", NEJM 324(8):509-516 (1991) (not read); the data published in Fleming and Harrington, Counting Processes and Survival Analysis (Wiley, 1991), appendix D.2, and shipped in the R package survival as `cgd0` ("one line per patient") and `cgd` ("cast into (start, stop] format with one line per event"): "Data are from a placebo controlled trial of gamma interferon in chronic granulotomous disease (CGD). Contains the data on time to serious infections observed through end of study for each patient", with id, center, random ("date of randomization"), treatment, sex, age, height, weight, inherit, steroids, propylac, hos.cat, and the infection times (https://rdrr.io/cran/survival/man/cgd.html). Preview (Rdatasets CSV of survival::cgd0): 128 patients, 13 centres, randomisation 28 Aug 1988 to 21 Mar 1989 (3 to 27 per month), follow-up up to 439 days; a first infection by day 180 for 25 patients (125 known at that horizon), by day 300 for 40 (75 known).
- Use case: at a clinic visit the immunologist estimates a CGD patient's risk of a serious infection in the coming months, to set prophylaxis (antibiotics, interferon gamma); our reading, fit approximate (the trial tests a treatment). Collection `Samples: Over Time`, `Time: Dated` (the randomisation date per row), `Target: Varying Delay`, `Entities: Recur` (the `cgd` form holds one row per infection of a patient); type `Dated Event Log` (a clinical set whose rows record a date, SPLIT-34 rule 3).
- Split: LOG.meets "cases after the data" → Order and windows step on the randomisation date → ORDER.windows no (seven months of 128 patients, 25 events at 180 days) → ORDER.exception (a person's call; the agent answers no) → Forced step: FORCED.test inconclusive (too few rows per period) → FORCED.reason no → FORCED.risk no → FORCED.groups: one row per patient in `cgd0`, no periods enough for the repeats → L-FORCED.random; or LOG.meets "a place the data does not contain" (another centre) → Place step: 13 centres with few patients each, the enough-groups check likely fails; open: which reading the use case implies (SPLIT-3), and the horizon (follow-up ends by day 439).
- Siblings and duplicates: no other record (grep on cgd, granulomatous, interferon gamma). External collections: SurvSet (Drysdale 2022, arXiv 2203.03094; the first event only), the survival package.
- Better data: none found (a quick look: the US CGD registry, Winkelstein et al., Medicine 2000, 368 patients, and later cohort papers publish no unit records).
- Papers and pages: the NEJM trial 1991; Fleming and Harrington 1991; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: none found (the trial compares the time to the first serious infection by arm; the survival package's page names none); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL, several measures of a methods study (MET-5); so the fallback `roc_auc` on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: `treatment` is the randomised arm, an input only where the use case predicts under a known treatment (to decide); tstart, tstop, status, enum and the etime columns are the outcome (LEAK-10); `center` and `hos.cat` code the centre; the first infection only, later events never enter the features; 25 events at 180 days (`Too Small`, TP-5).
- Priority: gap 0 (medical, binary are not thin), use case 0 (our reading), source + (a trial paper and a textbook appendix), shape - (128 patients), risk - (Too Small likely).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- cgd: survival (right-censored time-to-event); paper N=128, P=17 after one-hot/filters, 66% censored; domain Clinical; original: survival::cgd, interferon-gamma trial in chronic granulomatous disease (1991); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Source is recurrent-event (multiple rows per patient); SurvSet keeps a first-event version. Tiny.
