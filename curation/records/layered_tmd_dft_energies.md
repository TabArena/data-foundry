---
unique_name: layered_tmd_dft_energies
name: Layered-material split potentials (WSe2 / MoS2)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2026'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/jornada-group/mlips_split_data
- https://doi.org/10.5281/zenodo.20128126
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/georgaras_accurate_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the target is a DFT energy and force computed for model atomic structures (WSe2 monolayer and MoS2/WSe2 bilayer cells), simulated physics, and the input is 3D coordinates.
- Source: Georgaras et al., "Accurate, transferable, and verifiable machine-learned interatomic potentials for layered materials", Nature Communications 2026 (doi 10.1038/s41467-026-74482-2); data https://github.com/jornada-group/mlips_split_data and Zenodo 10.5281/zenodo.20128126 (extxyz files). As published (task README): intralayer 27-atom WSe2 cells (500 train, 494 test), interlayer 12-atom MoS2/WSe2 cells (972 train, 3,039 test), energies and forces from DFT, periodic in two directions.
- Why out: "Target: source DFT energy in eV"; computed labels for generated structures are simulated data that has its own benchmarks (SEL-16, PROV-3); coordinates in a periodic cell are not a table (SEL-12 second reading).
- Siblings and duplicates: `qm9`, `qm8`, `mp_formation_energies`, `oqmd`, `nomad_structure` (all `No`, `AHDS`) are the precedents for DFT labels; `md22_dha_energies`, `metal_cluster_atomization_energy`, `carbon_chain_dft_energies` are the other DFT records of this run.
- Better data: none sought (simulated physics).
- Metric: energy RMSE in meV per atom (task README, "Primary Metric: neg_energy_rmse_meV_per_atom"); not needed for the verdict.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Layered-material split potentials (WSe2 / MoS2): Intralayer and interlayer energies/forces from atomic structures; regression; 994 and 4,011 cells; access: open; the paper's use: georgaras_accurate_2026: author train/test files; energy RMSE meV/atom; DL 9.6 vs 212; remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data.
