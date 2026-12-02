---
unique_name: bng_breasttumor
name: BNG(breastTumor)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
collections:
- ScoringBench (univariate)
year: '?'
required_split:
- '?'
source_links:
- https://www.openml.org/search?type=data&id=1201
type_adapter_id: curation-record-v1
---

## Comments

Imported from the TabArena curation workbook.

TabArena curation verdict: Tiny data.

see above - Original dataset has only 286 samples

Potential issue: simulated, missing source information, data streams

Lennart: simulated data streams without source information

Andrej: too small

`BNG_*` = OpenML Bayesian Network Generator output, i.e. a synthetically generated dataset — excluded as artificial/simulated rather than for size.
