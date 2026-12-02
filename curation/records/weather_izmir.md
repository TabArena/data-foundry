---
unique_name: weather_izmir
name: weather_izmir
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- 2nd Tier / Scientific Discovery
collections:
- ScoringBench (univariate)
year: older than 2000
required_split:
- Random (IID)
- Temporal (NON-IID)
source_links:
- https://www.openml.org/search?type=data&id=42369
- https://sci2s.ugr.es/keel/dataset.php?cod=78
type_adapter_id: curation-record-v1
---

## Comments

Imported from the TabArena curation workbook.

TabArena curation verdict: Scientific Discovery.

weather information of Izmir from 01/01/1994 to 31/12/1997. From given features, the goal is to predict the mean temperature. Min and max temperature are features as well - hence, not a real task, and if we would design it to be real, it would be temporal

Potential issue: temporal, not a real task

Lennart: not a predictive task

Andrej: Not a predictive task
