---
unique_name: perovskite_trpl_plqy_kinetics
name: Joint TrPL-PLQY perovskite carrier kinetics profiles
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Multi-target
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2026'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://github.com/GGBooooooond/Resolving-non-unique-recombination-kinetics-in-perovskites-via-joint-TrPL-PLQY-deep-learning
- https://doi.org/10.5281/zenodo.21804545
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/chen_resolving_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): all 200,000 rows are simulator output: the six targets are parameters drawn log-uniformly and the 401 inputs the rate-equation solution for them, so the task inverts a deterministic simulator.
- Source: Chen et al., "Resolving carrier kinetics in perovskite through deep-learning-assisted photoluminescence analysis", Nature Communications 2026 (doi 10.1038/s41467-026-77052-8); code and data github.com/GGBooooooond/Resolving-non-unique-recombination-kinetics-in-perovskites-via-joint-TrPL-PLQY-deep-learning, archived at Zenodo 10.5281/zenodo.21804545 (`TrPL+PLQY.xlsx`, 833 MB). As published: 200,000 rows, columns the six parameters (gamma_ec, gamma_hc, N_T, gamma_eh, gamma_ee, gamma_Aug) then N0 and 200 TrPL and 200 PLQY points; the authors split 80/20 at random (seed 42).
- Why out: the README: "simulated" profiles, "inverting a physically grounded simulator", "deterministic simulator"; the paper validates the simulator on four measured films only. Simulated rows are out (SEL-16, PROV-3).
- Use case: a photovoltaics researcher reads recombination channels off a measured TrPL and PLQY curve instead of a slow per-sample fit; fit approximate, since the training rows are simulated; collection: generated, no time; type Experimental Results (a designed, generated set).
- Siblings and duplicates: `perovskite_database_solar_cells` and `perovskite_solar_cell_database` (device records of the Perovskite Database, measured, other task); no TrPL record (grep trpl, plqy). External collections: none.
- Better data: not searched (the data are simulated by design).
- Papers and pages: Chen et al. 2026 (the paper that published the data); the benchmark task `chen_resolving_2026` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: mean R2 over the six parameters on the held-out 20%, the paper's model selection measure (Supplementary Table 4), the deep-learning model 0.962.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Joint TrPL-PLQY perovskite carrier kinetics profiles: Six kinetic parameters from a 401-value TrPL+PLQY profile; multi-output regression; 200,000 profiles; access: open; the paper's use: chen_resolving_2026: 80/20 random split; mean R2 over the six parameters; DL 0.962; remarks: Simulated: labels are the parameters that generated each profile (inverse problem of a simulator).
