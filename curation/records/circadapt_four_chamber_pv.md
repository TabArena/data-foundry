---
unique_name: circadapt_four_chamber_pv
name: CircAdapt four-chamber pressure-volume features (Strocchi et al. 2023 GPE training set)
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
- https://doi.org/10.5281/zenodo.7405335
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_strocchi_circadapt_pv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 630 runs of the CircAdapt ODE circulation model, the training set of the authors' Gaussian-process emulators; no measured row.
- Source's words: Zenodo 7405335: the CircAdapt folder "contains the training dataset for the GPEs to predict four-chamber pressure and volume features with the CircAdapt ODE model" (https://zenodo.org/records/7405335).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_strocchi_circadapt_pv`, family `multi_output_sim`, source `zenodo:7405335/CircAdapt`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 630 rows, 21 features, 26 targets (EDV,lv, EDP,lv, pEndIVC,lv, pMax,lv, ESV,lv, pEndEj,lv, EDV,rv, EDP,rv ...); licence: CC BY 4.0.
