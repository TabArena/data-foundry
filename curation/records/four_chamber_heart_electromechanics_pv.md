---
unique_name: four_chamber_heart_electromechanics_pv
name: Four-chamber heart electromechanics pressure-volume features (Strocchi et al. 2023)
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
domain: biology & life sciences
problem_type: Regression
source_links:
- https://zenodo.org/records/7405335
- https://doi.org/10.1371/journal.pcbi.1011257
- https://github.com/paulcon/as-data-sets/tree/a463bb39f4b7602c697a0cb2d3465259a8ef8a50/biomedical_cardiovascular/Four_Chamber_Heart_Electromechanics
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_asds_fourchamber_heart_pv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 407 runs of a 3D-0D four-chamber heart electromechanics model; the pressure-volume features are simulator outputs, no patient values; no measured row.
- Source's words: Strocchi et al. 2023, Zenodo 7405335: "the folder fourchamber contains the samples generated with a 3D-0D four-chamber electromechanics model" (https://zenodo.org/records/7405335).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_asds_fourchamber_heart_pv`, family `multi_output_sim`, source `github:paulcon/as-data-sets@a463bb3/biomedical_cardiovascular/Four_Chamber_Heart_Electromechanics`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 407 rows, 45 features, 20 targets (EDV_LV, EDP_LV, ESV_LV, pmax_LV, dpdt_max_LV, dpdt_min_LV, EDV_RV, EDP_RV ...); licence: CC BY 4.0 (Zenodo 10.5281/zenodo.7405335).
