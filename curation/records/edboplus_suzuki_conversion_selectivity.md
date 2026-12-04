---
unique_name: edboplus_suzuki_conversion_selectivity
name: 'EDBO+ Suzuki-Miyaura coupling benchmark: conversion and selectivity'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Tiny Data
collections:
- ScoringBench (multivariate)
original_source: Github
year: '2022'
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/doyle-lab-ucla/edboplus/blob/main/LICENSE
- https://doi.org/10.1021/jacs.2c08592
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_edboplus_suzuki_conv_sel
- https://github.com/doyle-lab-ucla/edboplus/blob/main/examples/publication/Suzuki/data/dataset_B1.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages, papers and a preview of the files, NOT from a full inspection of the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: 352 runs of one Suzuki-Miyaura coupling on a condition grid (11 ligands x 8 bases x 4 solvents x 2 ligand loadings, half of the 704 cells), with conversion and selectivity; published as an optimisation benchmark, not a prediction task, tiny, and much smaller than the Suzuki HTE set we already hold.
- Source: Garrido Torres, Lau, Anchuri, Stevens, Tabora, Li, Borovika, Adams and Doyle, "A Multi-Objective Active Learning Platform and Web App for Reaction Optimization", J. Am. Chem. Soc. (2022, doi 10.1021/jacs.2c08592); data in the EDBO+ repository (MIT), `examples/publication/Suzuki/data/dataset_B1.csv` (previewed 2026-12-02: 352 rows; columns ligand, base, solvent, ligand_equivalent, objective_conversion, objective_selectivity, in %); `dataset_B2`/`B3` are the same reactions with DFT and Mordred descriptors.
- Use case: a process chemist chooses reaction conditions; the source replays the grid to test Bayesian optimisation (`1_run_ohe.py`: objectives conversion and selectivity, both maximised, budget 30); predicting held-out cells of one reaction's grid fits approximately; collection: a designed experiment, no time (`Samples: No Time Dimension`); type Experimental Results.
- Split: leaf [L-EXP.random] because [EXP.meets] a new condition combination of the kinds the grid holds and [EXP.repeated] one row per combination; open: an unseen ligand or base would be [L-EXP.kind], which the use case may prefer.
- Siblings and duplicates: not the same data as `suzuki_miyaura_hte_yields` (`TBD -> Yes`, 3; Perera et al. 2018, 5,760 Pfizer flow-screen yields over 15 substrate pairs), `olympus_experimental_datasets` (its 'suzuki' set is a 247-run flow campaign of Häse et al.), `buchwald_hartwig_yields`, `pfizer_hte_39k`, `pfizer_hitea_reaction_yield`, `ord_reaction_yields` (other HTE releases; grep edbo, jacs.2c08592, selectivity found none of these rows). External collections: ScoringBench (multivariate).
- Better data: for the reaction-condition-to-outcome task, `suzuki_miyaura_hte_yields` (5,760 reactions, 2018, yield 0-1, 12 ligands x 8 bases x 4 solvents over 15 substrate pairs) is larger and already has a record; it lacks selectivity.
- Papers and pages: the JACS paper; the EDBO+ repository and web app.
- Metric: none for prediction: the source scores optimisation runs (hypervolume and best values found over the budget, `1_run_ohe.py`), so the fallback `rmse` (MET-1).
- Risks for /add-dataset: `Multi-target` (one target per dataset; nantucket_sound_sea_duck_aerial_survey_counts precedent); selectivity is a ratio computed from the same LC readings as conversion (check whether yield = conversion x selectivity makes either derivable); one reaction only, so the task tests a 4-factor grid; 352 rows (`Tiny Data`).
- Priority: gap 0 (chemistry 17), use case 0 (an optimisation replay, approximate), source + (JACS paper, repository), shape 0 (352 rows, 4 features), risk - (multi-target; better data held).

Candidate from the `multitarget_datasets` collection (folder `dataset_edboplus_suzuki_conv_sel`, family `tabular`, source `github:doyle-lab-ucla/edboplus/examples/publication/Suzuki/data/dataset_B1.csv`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 352 rows, 4 features, 2 targets (objective_conversion, objective_selectivity); licence: MIT (repository LICENSE).
