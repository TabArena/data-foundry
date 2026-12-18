---
unique_name: andro_andromeda_water_quality
name: Andromeda water quality, 6 parameters 48 h ahead (Mulan andro)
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
- Tiny Data
domain: environmental science & climate
problem_type: Regression
source_links:
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://www.openml.org/d/41549
- https://www.openml.org/d/41474
- https://doi.org/10.1016/j.knosys.2008.03.005
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `No` (`Time-series (Forecasting)`, SEL-10): six sea-water quality variables of one sensor network predicted days ahead from their own values of the 5 previous days; 49 rows.
- Evidence: OpenML 41549 (https://www.openml.org/d/41549, also 41474, the same text): "concerns the prediction of future values for six water quality variables (temperature, pH, conductivity, salinity, oxygen, turbidity) in Thermaikos Gulf"; "features attributes correspond to the values of the six water quality variables up to 5 days in the past ... we predict the values of each variable 6 days ahead". Hatzikos et al. 2008 (Knowledge-Based Systems 21(6):471-478, doi 10.1016/j.knosys.2008.03.005), abstract: "predicting future values for a number of water quality variables, based on measurements from under-water sensors".
- Note: the record's name says "48 h ahead"; the source says a lead of 5 days ("6 days ahead"). Collection: daily averages of 9-second readings of one network; the lag windows chain consecutive days, so the order can be rebuilt (`Time: Inferred`); a companion paper of the same group places the Andromeda data in July and early August 2004 (not checked for this table, so `collection_period` left empty).
- Siblings and duplicates: no other record of Andromeda, Thermaikos or OpenML 41474/41549. Not in the ScoringBench multivariate set (no `dataset_mulan_andro` folder at 6293f47). Mulan collection (Spyromitros-Xioufis et al. 2016).
- Better data: none found (data scout, 2026-12-18): BODC/EDMED, SeaDataNet and EMODnet hold Thermaikos Gulf CTD and bottle casts, no tabular prediction set.
- Reject check (AI, 2026-12-18): stands. SEL-10 (Must) on the source's own words (https://www.openml.org/d/41549): the series' own future value from its own lags; SEL-11 does not apply.
