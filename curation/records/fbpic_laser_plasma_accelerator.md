---
unique_name: fbpic_laser_plasma_accelerator
name: Laser-plasma accelerator FBPIC multi-objective multi-fidelity simulations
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
domain: physics & astronomy
problem_type: Regression
source_links:
- https://zenodo.org/records/7565882
- https://doi.org/10.1103/PhysRevResearch.5.013063
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_fbpic_lpa_multiobjective
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 2,443 particle-in-cell simulations of a laser wakefield accelerator, inputs chosen by a Bayesian optimiser; no measured row.
- Source's words: Zenodo 7565882: "The dataset consists of 2443 FBPIC particle-in-cell simulations of a laser wakefield accelerator that were selected using a Bayesian optimizer." (https://zenodo.org/records/7565882)
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_fbpic_lpa_multiobjective`, family `multi_output_sim`, source `zenodo:7565882`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 2443 rows, 5 features, 3 targets (total_charge, neg_distance_median_to_target_energy, neg_bandwidth); licence: CC BY 4.0.
