---
unique_name: piezoelectric_quad_finger_harvester
name: Quad-Finger piezoelectric energy harvester COMSOL dataset (Approach II)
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
- https://doi.org/10.1080/15376494.2026.2700000
- https://tandf.figshare.com/articles/dataset/Single-_and_multi-output_data-driven_surrogate_modelling_for_design_optimization_of_multi-DOF_piezoelectric_energy_harvesters/33065044
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_piezo_quadfinger_harvester
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): peak powers of a piezoelectric harvester computed by a finite-element model over a grid of geometries; no measured row.
- Source's words: figshare 33065044: "Datasets are generated from an experimentally validated finite element (FE) model and used to train three ensemble regression algorithms"; the workbook holds only Inputs (L1-L4, d1-d3, R) and Outputs (P1-P4, Ptot).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_piezo_quadfinger_harvester`, family `multi_output_sim`, source `figshare:33065044/files/66900739`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 5460 rows, 8 features, 4 targets (P1, P2, P3, P4); licence: CC BY 4.0.
