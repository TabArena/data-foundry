---
unique_name: courtemanche_atrial_cell_model_biomarkers
name: Courtemanche human atrial cell model, Stage 1 design (Coveney & Clayton 2020)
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
- https://figshare.com/articles/dataset/Design_data_for_sensitivity_analysis_of_human_atrial_myocyte_models/11309756
- https://doi.org/10.3389/fphys.2020.00364
- https://doi.org/10.15131/shef.data.11309756.v1
- https://github.com/paulcon/as-data-sets/tree/a463bb39f4b7602c697a0cb2d3465259a8ef8a50/biomedical_cardiovascular/Atrial_Cell_Models_Courtemanche_Maleckar
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_asds_courtemanche_atrial_biomarkers
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): inputs of the Courtemanche atrial cell model drawn by a Latin hypercube, outputs the action-potential biomarkers the model computes; an emulator training set; no measured row.
- Source's words: Coveney and Clayton, "Sensitivity and Uncertainty Analysis of Two Human Atrial Cardiac Cell Models Using Gaussian Process Emulators", Front Physiol 11:364, 2020 (https://doi.org/10.3389/fphys.2020.00364): "we generated design data from 300 runs of each cell model"; "For each simulator run, a different set of inputs was generated using an optimized Latin hyper-cube design". The deposit (https://doi.org/10.15131/shef.data.11309756.v1): "Input files contain samples of inputs ... Output files contain corresponding outputs".
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_asds_courtemanche_atrial_biomarkers`, family `multi_output_sim`, source `github:paulcon/as-data-sets@a463bb3/biomedical_cardiovascular/Atrial_Cell_Models_Courtemanche_Maleckar`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 295 rows, 20 features, 11 targets (dVdt_max, Vmax, V20, V40, V60, V80, APD50, APD90 ...); licence: CC BY 4.0.
