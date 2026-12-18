---
unique_name: rf2_river_flow
name: River flow 48 h ahead at 8 sites of the Mississippi, with weather (Mulan rf2, OpenML copy)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Time-series (Forecasting)
tags:
- Multi-target
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
collection_period: 2011-09 to 2012-09
domain: environmental science & climate
problem_type: Regression
source_links:
- https://www.openml.org/d/41484
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1211.6581
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `No` (`Time-series (Forecasting)`, SEL-10): river flow 48 h ahead at 8 Mississippi sites from the same sites' current and lagged flows, plus precipitation forecasts; the rf1 data (`rf1_river_flow`, `No`, SEL-10, 2026-12-02) with 512 forecast columns added.
- Evidence: OpenML 41484 (https://www.openml.org/d/41484): "prediction of river network flows for 48 h in the future ... Each row includes the most recent observation for each of the 8 sites as well as time-lagged observations from 6, 12, 18, 24, 36, 48 and 60 h in the past"; "The RF2 dataset extends the RF1 data by adding precipitation forecast information for each of the 8 sites"; "over 1 year of hourly observations (> 9000 h) collected from September 2011 to September 2012".
- SEL-11 does not apply: the target is the series' own value 48 h later with its lags as inputs; the added weather forecasts do not change that. 9,125 rows x 576 features + 8 targets (Mulan table).
- Siblings and duplicates: `rf1_river_flow` (same rows and targets, fewer features, `No`); `camels_hydrological_signatures` is another task. Not in the ScoringBench multivariate set (no `dataset_mulan_rf2` folder in multitarget_datasets at 6293f47). Mulan collection (Spyromitros-Xioufis et al. 2016); flows from the US National Weather Service, as the OpenML text says.
- Better data: none found (data scout, 2026-12-18): flow 48 h ahead is forecasting by construction; the nearest non-forecasting hydrology record is `camels_hydrological_signatures`.
- Reject check (AI, 2026-12-18): stands. SEL-10 (Must) on the source's own words (https://www.openml.org/d/41484): the series' own future value from its own lags; SEL-11 does not apply.
