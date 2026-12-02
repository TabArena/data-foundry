---
unique_name: cts_variable_stiffness_cylinder_buckling
name: 'Continuous-tow-shearing variable-stiffness cylinders DOE: mass, critical buckling load, Koiter b-factor'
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
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://zenodo.org/records/6468687
- https://doi.org/10.5281/zenodo.6468687
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_cts_cylinder_buckling_doe
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): a 2,000-point Latin-hypercube design of variable-stiffness cylinders; buckling load and knock-down factor come from Koiter's asymptotic analysis; no measured row.
- Source's words: Zenodo 6468687: "The DOE consist of 2000 points created with Latin Hyper-cube Sampling"; the critical buckling load and b-factor are "obtained with Koiter's asymptotic approach" (https://zenodo.org/records/6468687).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_cts_cylinder_buckling_doe`, family `multi_output_sim`, source `zenodo:6468687`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 2000 rows, 5 features, 3 targets (mass, Pcr, b_factor); licence: CC-BY-4.0.
