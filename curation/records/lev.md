---
unique_name: lev
name: LEV
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- 2nd Tier / Scientific Discovery
collections:
- ScoringBench (univariate)
year: '?'
required_split:
- Random (IID)
- Grouped (NON-IID)
source_links:
- https://www.openml.org/search?type=data&id=1029
type_adapter_id: curation-record-v1
---

## Comments

Imported from the TabArena curation workbook.

TabArena curation verdict: Scientific Discovery.

lecture evaluations of MBA courses; unclear if same lecture is multiple times or if we have evaluations of several students for the same lecurer; as rating is only observed when features are observed, this does not seem to be a predictive task. Four features and all possible combinations are in the dataset (repeatedly)

Potential issue: grouped data, non-predictive task, trivial

Lennart: not a predictive task with the given data

Andrej: Trivial as all feature combinations are in the data
