---
unique_name: u3a_cold_region_building_design
name: 'U3A (university for the elderly) building design in cold regions: 19 design variables vs 12 daylight/comfort/load objectives'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- Multi-target
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- ScoringBench (multivariate)
original_source: Other
collection_period: Not applicable (generated)
domain: environmental science & climate
problem_type: Regression
source_links:
- https://data.mendeley.com/datasets/3yjtdm3bc4/1
- https://doi.org/10.17632/3yjtdm3bc4.1
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_u3a_cold_region_design_12obj
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): a 1,900-case building-performance simulation over 19 design variables and 12 objectives, published with surrogate-training scripts; same kind as `energy_efficiency` (`No`, AHDS); no measured row.
- Source's words: Mendeley Data 3yjtdm3bc4 (v1): "The repository includes: (1) the 1,900-case simulation dataset, (2) definitions of the 19 design variables and 12 performance objectives, (3) scripts for training and evaluating the 12 ANN surrogate models" (https://data.mendeley.com/datasets/3yjtdm3bc4/1).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_u3a_cold_region_design_12obj`, family `multi_output_sim`, source `mendeley:3yjtdm3bc4.1`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 1897 rows, 19 features, 12 targets (o1, o2, o3, o4, o5, o6, o7, o8 ...); licence: CC BY 4.0.
