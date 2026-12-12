---
unique_name: metal_cluster_atomization_energy
name: GA-DFT transition-metal cluster database (CTEN)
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
original_source: Other
year: '2026'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.5281/zenodo.21768805
- https://github.com/IridiumLINCH-SK/iccas-cluster-cten
- https://doi.org/10.5281/zenodo.21783478
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/li_exploring_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the 93,007 clusters and their average atomization energies are computed by the authors' genetic-algorithm-assisted DFT workflow, so the target is simulated physics; the composition-only input makes the table look tabular, but its label is a calculation that a model only imitates.
- Source: Li et al., "Exploring the chemical space of transition-metal cluster thermodynamics via automated first-principles calculations and machine learning", Nature Communications 2026 (doi 10.1038/s41467-026-77099-7); GA-DFT database Zenodo 10.5281/zenodo.21768805 (CC BY 4.0, 37.7 MB), code and split https://github.com/IridiumLINCH-SK/iccas-cluster-cten (MIT; Zenodo 10.5281/zenodo.21783478). As published (task README): `cluster` (composition string with charge, e.g. `La1Ru2Ni1S1O2-`) and `AEPA` (average atomization energy, eV per atom); atom counts of 30 d-block metals and C, N, O, S; charge 0, -1 or +1; train, validation and test CSVs, test of 1,500 four-metal clusters.
- Why out: "The labels are DFT quantities"; computed labels for generated cluster structures (the genetic algorithm proposes them) are out (SEL-16, PROV-3). Only the paper's 36 experimentally characterised clusters are measured, too few to form a dataset.
- Siblings and duplicates: `carbon_chain_dft_energies` (this run), `qm9`, `mp_formation_energies`, `oqmd` (all `No`, `AHDS`) are the precedents; `layered_tmd_dft_energies`, `md22_dha_energies` of this run.
- Better data: none sought (simulated physics).
- Metric: MAE in meV per atom (task README, "negated mean absolute error"; the paper reports the MAE); not needed for the verdict.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- GA-DFT transition-metal cluster database (CTEN): Average atomization energy from composition and charge; regression; 93,007 clusters, 1,500 test; access: open; the paper's use: li_exploring_2026: author test set of 4-metal clusters; MAE meV/atom; DL 41 vs 913; remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data. Composition-only inputs make it table-like.
