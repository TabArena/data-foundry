---
unique_name: rf1_river_flow
name: River flow 48 h ahead at 8 sites of the Mississippi (Mulan rf1, OpenML copy)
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
collections:
- ScoringBench (multivariate)
collection_period: 2011-09 to 2012-09
domain: environmental science & climate
problem_type: Regression
source_links:
- https://www.openml.org/d/41483
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_mulan_rf1
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Time-series (Forecasting)`, SEL-10): river flow 48 h ahead at 8 Mississippi sites from the same sites' lagged flows.
- Evidence: OpenML 41483 (https://www.openml.org/d/41483): "prediction of river network flows for 48 h in the future ... the most recent observation for each of the 8 sites as well as time-lagged observations from 6, 12, 18, 24, 36, 48 and 60 h in the past"; "hourly observations ... collected from September 2011 to September 2012".
- Siblings: `camels_hydrological_signatures` predicts catchment signatures from attributes, another task. Mulan collection (Spyromitros-Xioufis et al. 2016).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_mulan_rf1`, family `tabular`, source `openml:41483`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 9125 rows, 64 features, 8 targets (CHSI2_48H__0, NASI2_48H__0, EADM7_48H__0, SCLM7_48H__0, CLKM7_48H__0, VALI2_48H__0, NAPM7_48H__0, DLDI4_48H__0); licence: Public (OpenML 'licence' field).
