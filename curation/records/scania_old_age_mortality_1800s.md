---
unique_name: scania_old_age_mortality_1800s
name: scania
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
collection_period: 1813-1894
domain: social science
original_data_state: One Table
source_links:
- https://cran.r-project.org/package=eha
- https://github.com/ErikinBC/SurvSet
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: old-age survival of 1,931 people in Scania, 1813-1894, from age 50; the page names no purpose and rules none out, an actuarial use case (annuity pricing) is a reading.
- Source: R package eha (Broström), dataset `scania`: "Old age life histories from 1813 to 1894" in Scania, southern Sweden, "only the parts of each life history above age 50"; source "The Scanian Economic Demographic Database, Lund University, Sweden" (Centre for Economic Demography). 1,931 rows (one per person) x 9 columns: id, enter, exit (ages), event (death), birthdate (decimal year), sex, parish (5), ses (upper or lower at age 50), immigrant (no, region, yes). SurvSet: 1,931 rows, 44% censored.
- Use case: none fits. The data serve historical demography (mortality differences by sex, class and migration in a 19th-century rural population); a fixed-horizon target (death within 10 years of age 50) would predict for people born 1763-1844, and an annuity or burial-society pricing use case of the period is not documented by the source and would be our invention (USE-1). Collection: people entering observation at 50 over 1813-1894, dated by birthdate (`Samples: Over Time`, `Time: Dated`), death after a varying delay (`Target: Varying Delay`); type `Dated Event Log`.
- Split: leaf L-ORDER.windows (dated event log by birthdate, temporal split); open: deaths per fold against TP-5.
- Siblings and duplicates: `scania_component_x` (Scania trucks, unrelated, only the name); no record of eha or SEDD. External collections: SurvSet (Drysdale 2022) and the survival benchmark of arXiv 2611.24837 (item 42), which labels it "Engineering".
- Papers and pages: the eha help page (https://rdrr.io/cran/eha/man/scania.html); Broström, Event History Analysis with R (2012, 2nd ed. 2021); SurvSet; arXiv 2611.24837.
- Metric: none in the source (hazard models); the benchmark paper scores Antolini's C-index, IBS, MAE-PO and X-CAL.
- Fast reject refuted: a fast reject was proposed under `No Good Target / Scientific Discovery`, USE-2, SEL-3 and refuted by the reject check, because: The eha page (https://rdrr.io/cran/eha/man/scania.html) states no purpose and rules none out; 'no decision fits' is a reading the screener itself doubted. Old-age mortality from age 50 by sex, class and migration is the actuarial annuity question; a 19th-century population is an Outdated note, which alone does not exclude (SEL-18, SEL-2).
- Risks for /add-dataset: write the use case (an actuary pricing survival from age 50) with an approximate fit naming the historical gap (an Outdated note alone does not exclude, SEL-18, SEL-2); TP-2 signal of 4 features plus birth year; a temporal split by birthdate; deaths per fold against TP-5 (1,931 people, 44% censored).
- Priority: gap + (social science), use case 0, source + (SEDD), shape 0, risk - (invented use case).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- scania: survival (right-censored time-to-event); paper N=1931, P=8 after one-hot/filters, 44% censored; domain Engineering (paper's label; really historical demography); original: eha::scania, Scanian Economic-Demographic Database (Sweden), old-age mortality 1813-1894; access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Paper lists it as Engineering, but it is historical human mortality (not Scania trucks; unrelated to the scania_component_x record).
