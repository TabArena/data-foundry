---
unique_name: nsfh_marriage_to_divorce
name: divorce
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Survey
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Website
collection_period: Unknown
domain: social science
original_data_state: One Table
source_links:
- https://data.princeton.edu/wws509/datasets/#divorce
- https://github.com/ErikinBC/SurvSet
- https://web.archive.org/web/2023/https://data.princeton.edu/wws509/datasets/
- https://grodri.github.io/datasets/divorce.dat
- https://arxiv.org/abs/2203.03094
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 3,771 US couples from a longitudinal survey with the husband's education, two ethnicity flags and the marriage's duration to divorce or censoring; a teaching extract with three inputs, a survey the page does not name and no decision that uses the prediction.
- Source: Germán Rodríguez, Princeton WWS509 course datasets, "Marriage Dissolution in the U.S." (the page, read through the Wayback Machine since data.princeton.edu did not resolve): "This dataset, adapted from an example in the software package aML, is based on a longitudinal survey conducted in the U.S. The unit of observation is the couple and the event of interest is divorce, with interview and widowhood treated as censoring events"; variables `id`, `heduc` (three levels), `heblack`, `mixed`, `years`, `div`; "The dataset has 3771 couples"; reference: Lillard and Panis (2000), aML Multilevel Multiprocess Statistical Software, Release 1.0. SurvSet's df_ds.csv lists n 3,371, not 3,771 (to check). The page does not name the survey; the record's name says NSFH, which nothing read confirms (PROV-1, PROV-2).
- Use case: none from the source, a teaching example of hazard models; a counsellor or researcher estimating a couple's divorce risk is our reading, and no decision is named (USE-1; USE-2 to weigh, no reject on a reading). Target: divorce within a fixed number of years of the wedding, couples censored earlier dropped (USE-5). Collection `Samples: Over Time` (weddings over decades, durations up to 48 years), `Time: Lost` (no wedding date), `Target: Varying Delay`; one row per couple; type `Survey`.
- Split: SUR.meets "couples the survey did not sample, inside the population it covered" → Fill-in step: FILL.later no, FILL.scattered scattered, FILL.units one row per couple → leaf [L-FILL.random] `RetrospectiveFillIn`; open: the use case itself (later marriages would take the Order and windows step on the wedding year, which the extract dropped).
- Siblings and duplicates: none (grep on divorce, NSFH, aML, Lillard). External collections: SurvSet; Rodríguez's course pages.
- Better data: the PSID Marriage History File (https://psidonline.isr.umich.edu/documents/psid/intro/mh85_23intro.pdf): marriage events of the individuals living in a PSID family at any interview from 1985 to 2023, with month and year of each marriage and how it ended, linkable to the PSID individual and family files (education, income, race and more); free with registration; dated and much richer; no record yet.
- Papers and pages: the course page; Lillard and Panis 2000 (not read); SurvSet; Dening et al., arXiv 2611.24837 (2026, the Zotero item 42), SurvSet tier 1.
- Metric: none from the source (a course example); Dening et al. score Antolini's time-dependent C-index, IBS, MAE-PO and X-CAL side by side, several measures of a methods study (MET-5); so the fallback, `roc_auc` (or `log_loss`) on the event within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the survey's identity and the row count (PROV-1); three inputs (TP-2, TP-4); censoring by interview spreads over durations, so a horizon drops many couples; no use case (USE-2).
- Priority: gap + (social science is thin), use case 0, source 0 (a course page citing a software manual), shape 0 (3,771 couples, three inputs), risk - (unclear survey and use case; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- divorce: survival (right-censored time-to-event); paper N=3371, P=4 after one-hot/filters, 69% censored; domain Socioeconomic; original: Princeton (G. Rodríguez) WWS509 divorce data, from Lillard & Panis aML examples (US panel survey marriages); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Only 4 features.
