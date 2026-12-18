---
unique_name: atp7d_airline_ticket_prices
name: Airline ticket prices, minimum over the next 7 days (Mulan atp7d, OpenML copy)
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
- 'Time: Inferred'
domain: business & marketing
problem_type: Regression
source_links:
- https://www.openml.org/d/41551
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://arxiv.org/abs/1211.6581
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `No` (`Time-series (Forecasting)`, SEL-10): the minimum price over the next 7 days of each of 6 flight preferences, predicted from the same series' current and lagged prices; 296 rows against 411 features. Same source and construction as `atp1d_airline_ticket_prices` (`No`, SEL-10, 2026-12-02), only the horizon differs.
- Evidence: OpenML 41551 (https://www.openml.org/d/41551): "The rows are a sequence of time-ordered observations over several days"; the target is the "minimum price observed over the next 7 days (ATP7D)"; the inputs are "the minimum price, mean price, and number of quotes ... for the current day, previous day, and two days previous".
- SEL-11 does not apply: the target is the series' own future value, with lagged targets as inputs (as for atp1d). Collection facts: time-ordered rows per the source (`Time: Inferred`), one row per observation date and departure date pair; type Panel Data as for atp1d.
- Siblings and duplicates: `atp1d_airline_ticket_prices` (next-day horizon, same features, `No`); no other record of atp7d or OpenML 41551. Not in the ScoringBench multivariate set (no `dataset_mulan_atp7d` folder in multitarget_datasets at 6293f47). Mulan multi-target regression collection (Spyromitros-Xioufis et al., Mach Learn 104:55-98, 2016, doi 10.1007/s10994-016-5546-z); data built by Groves and Gini (2015), as the OpenML text says.
- Better data: none for this framing (data scout, 2026-12-18); for a non-forecasting fare task it found `expedia_us_flight_prices_2022` (Kaggle dilwong/flightprices, Expedia quotes, Apr-Oct 2022) and `dot_consumer_airfare_report_city_pairs` (US DOT, city pair x quarter, 1996-2026), each screened in its own record; neither changes this verdict.
- Reject check (AI, 2026-12-18): stands. SEL-10 (Must) on the source's own words (https://www.openml.org/d/41551): the series' own future value from its own lags; SEL-11 does not apply.
