---
unique_name: large_scale_wave_energy_farm
name: Large-scale Wave Energy Farm
checked_by:
- Andrej
suggestion: TBD -> Yes
tags:
- Larger IID Data
collections:
- TabArena Reject
original_source: UCI
year: '2023'
domain: Other
required_split:
- '?'
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.24432/C5GG7Q
source_row: 598
type_adapter_id: curation-record-v1
---

## Comments

CC: "The dataset includes 4 CSV files for 49 and 100 wave energy converters based on Perth and Sydney wave scenarios. The main goal is predicting the total power output of the wave farm based on the coordination of WECs (X1, Y1, X2, Y2,..., Xn, Yn). Unclear whether this is a tabular task or time-series and whether it is better to use all data together or as single tasks; used for optimization and not a predictive task for any kind of model (if shall be usable as surrogate)"
It seems as if the samples are configurations, not time stamps. This would make it a tabular task, but it might be tricky to design a good data split, since random splits could lead to less diverse configurations than what would actually be relevant at test time.
Could require domain-specific split or something group-based.

**Assessment (AI, 2026-12-02):** the data is simulated; recommend `No` with `AHDS (Artifical/Handmade/Deterministic/Simulated)` (SEL-16), as its sibling `wave_energy` (`No`, Lennart); the curator has the call.
- Power is simulator output: the UCI page (https://archive.ics.uci.edu/dataset/882) says the set was "created to develop a fast and effective surrogate model" because of "the expensive calculations required to account for hydrodynamic interactions between wave energy converters"; the paper (Neshat et al., GECCO 2020, https://arxiv.org/abs/2003.09594, Sec. 3) models "a fully submerged spherical buoy of 5 m radius" and computes the farm's power from its equation of motion. Only the wave climates (Perth, Sydney) are real.
- Layouts come from optimiser runs, not real farms: the 16-buoy sibling (UCI 494) says "The results are derived from several popular and successful Evolutionary optimization methods"; in the four files, 44,597 of 63,602 rows (70%) repeat a layout exactly, and most coordinates sit on the 50 m grid the paper's methods use. A random split would put the same layouts on both sides.
- The case for keeping it: a surrogate for an expensive simulator is a real use, and the simulator output is then the true target. No record keeps a simulated target on that ground (no exception to SEL-16 exists), and `wave_energy` was rejected for the same simulator.

## Reference

Neshat, Mehdi, et al. "Optimisation of large wave farms using a multi-strategy evolutionary framework." Proceedings of the 2020 genetic and evolutionary computation conference. 2020.
