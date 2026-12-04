---
unique_name: bolted_plate_natural_frequencies
name: Natural frequencies of a steel plate with six bolted supports (ANSYS FEM)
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
- https://doi.org/10.17632/m75jxsgv5g.1
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_plate_bolted_natural_frequencies
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 128 ANSYS modal analyses of a bolted steel plate, no modal test; no measured row.
- Source's words: Mendeley Data m75jxsgv5g (v1): "finite element simulation results"; the first three natural frequencies "were obtained using ANSYS Workbench" (https://data.mendeley.com/datasets/m75jxsgv5g/1).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_plate_bolted_natural_frequencies`, family `multi_output_sim`, source `mendeley:m75jxsgv5g.1`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 128 rows, 12 features, 3 targets (Mode 1 [Hz], Mode 2 [Hz], Mode 31 [Hz]); licence: CC BY 4.0.
