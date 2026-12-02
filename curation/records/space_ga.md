---
unique_name: space_ga
name: space_ga
checked_by:
- Lennart
suggestion: TBD -> 2nd Tier
decision_markers:
- Data Quality Issue
- No Good Target (yet)
tags:
- 2nd Tier / Scientific Discovery
collections:
- TabArena Reject
- TabSTAR
- ScoringBench (univariate)
source_links:
- https://www.openml.org/d/507
source_row: 461
type_adapter_id: curation-record-v1
---

## Comments

CC: "3,107 observations on U.S. county votes cast in the 1980 presidential election. Spatial data. Pop is already part of the target. NNs likely have a favorable bias. Cannot use for prediction as given on OpenML - Indeed, on TabRepo NNs were best. Leak and task definition without leak questionable / at most a spatial look-up task"
