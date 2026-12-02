---
unique_name: sulfur_debutanizer
name: SULFUR / debutanizer
checked_by:
- Lennart
suggestion: TBD -> Yes
decision_markers:
- Wrong Domain / Source Modality
- Time-series (Regression)
tags:
- New IID
- Non-IID (Temporal)
collections:
- TabSTAR
- TabArena Reject
- ScoringBench (univariate)
source_links:
- https://www.openml.org/search?type=data&id=44145
- https://www.openml.org/search?type=data&sort=runs&id=23516&status=active
source_row: 604
type_adapter_id: curation-record-v1
---

## Comments

Time series dataset, both from the same source. Check if duplicate or unique datasets

(https://www.sciencedirect.com/science/article/pii/S0967066104000899?casa_token=WKPCkXH-9vsAAAAA:OB7RKY2AJXv0d-A9rZuBztPpuFV2B8IlXSeIpix0CISbZoUPCasyhd6U2l79Fu7Sb0j8pig6qw -)

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found a related task: `mining_flotation_silica_quality` (TBD -> Yes, priority 2). Each is screened in its own record; this record's verdict stays the curator's.

## Reference

Fortuna, L., Graziani, S., Rizzo, A., Xibilia, M.G. "Soft Sensors for Monitoring and Control of Industrial Processes" (Springer 2007)
