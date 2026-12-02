---
unique_name: abalone
name: abalone
checked_by:
- Lennart
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
collections:
- TabArena Reject
- TabSTAR
- ScoringBench (univariate)
source_links:
- https://www.openml.org/d/42726
- https://doi.org/10.24432/C55C7W
source_row: 387
type_adapter_id: curation-record-v1
---

## Comments

CC: "Task might include arithmetic combinations of the inputs. Might have been preprocessed already (numerical values scaled). NNs perform best; missing values removed (sometimes for good reason)

After post-hoc: Deterministic. The larger part of the samples follows a deterministic function. The authors were only able to determine the age (target) using the method described in the metadata. For ~60% the samples follow a deterministic function derived from biological research.

- abalone: Deterministic. The larger part of the samples follows a deterministic function. The authors were only able to determine the age (target) using the method described in the metadata. For ~60% the samples follow a deterministic function derived from biological research."

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found better data for the same task: `ices_datras_fish_age` (TBD -> Yes, priority 2). Each is screened in its own record; this record's verdict stays the curator's.

## Reference

Original owners of database: Marine Resources Division Marine Research Laboratories - Taroona Department of Primary Industry and Fisheries, Tasmania GPO Box 619F, Hobart, Tasmania 7001, Australia
