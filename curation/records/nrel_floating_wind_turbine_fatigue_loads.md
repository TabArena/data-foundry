---
unique_name: nrel_floating_wind_turbine_fatigue_loads
name: Floating offshore wind turbine fatigue DELs (NREL FAST, OC3 Hywind)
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
- https://doi.org/10.1002/we.1870
- https://github.com/paulcon/as-data-sets/tree/main/energy/Offshore_Wind_Turbine_Fatigue
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_nrel_fowt_fatigue_del
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): fatigue damage-equivalent loads from NREL FAST runs of a floating turbine, rows a subset of a 500,000-sample Monte Carlo design; no measured row.
- Source's words: Zenodo 24174068: "FAST simulations run at the National Renewable Energy Laboratory"; the rows are "a subset of the 500,000 Monte Carlo samples of the paper's 5-input study" (https://zenodo.org/records/24174068).
- Use case: a designer replacing a solver call by a surrogate. The repo's precedents (`energy_efficiency`, `qm9`, `ship_d_hull_drag`) reject such emulator sets: the inputs are set by a design, not drawn from a population, and the target is what the solver computes (SEL-3: no observed outcome). The reject check of 2026-12-02 confirmed the quote at the source.
- Siblings and duplicates: no other record carries this source (grep by ids, DOIs, authors and target names); found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_nrel_fowt_fatigue_del`, family `multi_output_sim`, source `zenodo:24174068`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 50000 rows, 5 features, 7 targets (rf4_RootMxc1, rf4_RootMyc1, rf4_TwrBsMxt, rf4_TwrBsMyt, rf4_Anch1Ten, rf4_Anch2Ten, rf4_Anch3Ten); licence: CC BY 4.0.
