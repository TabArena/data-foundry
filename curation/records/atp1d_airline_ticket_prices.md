---
unique_name: atp1d_airline_ticket_prices
name: Airline ticket prices, next day (Mulan atp1d, OpenML copy)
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
collections:
- ScoringBench (multivariate)
domain: business & marketing
problem_type: Regression
source_links:
- https://www.openml.org/d/41550
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_mulan_atp1d
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`Time-series (Forecasting)`, SEL-10): the next-day minimum price of each flight preference, predicted from the same series' current and lagged prices; 337 rows against 411 features.
- Evidence: OpenML 41550 (https://www.openml.org/d/41550): "The rows are a sequence of time-ordered observations over several days"; the target is "the next day (ATP1D) price"; the inputs are prices "for the current day, previous day, and two days previous".
- SEL-11 does not apply: its price is a fixed task; here the target is the series' own next value, with lagged targets as inputs. Mulan collection (Spyromitros-Xioufis et al., Mach Learn 104:55-98, 2016, https://doi.org/10.1007/s10994-016-5546-z).
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_mulan_atp1d`, family `tabular`, source `openml:41550`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 337 rows, 411 features, 6 targets (LBL_ALLminpA_fut_001, LBL_ALLminp0_fut_001, LBL_aDLminpA_fut_001, LBL_aCOminpA_fut_001, LBL_aFLminpA_fut_001, LBL_aUAminpA_fut_001); licence: Public (OpenML 'licence' field).
