---
unique_name: carbon_chain_dft_energies
name: 4G-HDNNP carbon-chain dataset
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2020'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://zenodo.org/records/17130729
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/frank_machine_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16; also `Wrong Domain / Source Modality`, SEL-12): 10,019 C10H2 and C10H3+ chain geometries whose energies and forces are electronic-structure (DFT) calculations, a deterministic function of the atom positions, used to train machine-learned interatomic potentials, which have their own benchmarks; the inputs are 3-D coordinates, not a table.
- Source: Ko, Finkler, Goedecker and Behler 2020 (arXiv 2009.06484; Nature Communications 2021; data Materials Cloud 2020.137, 2020-11-04, keyword DFT): the 4G-HDNNP "is in excellent agreement with electronic structure calculations"; re-deposited as `carbon_chain_preprocessed.npz` in Zenodo 17130729 (2025-09-16) by Frank et al., "Machine learning global atomic representations with Euclidean fast attention" (Nature Machine Intelligence 2026).
- As built by automatic-baselines (frank_machine_2026): positions (N x 3), atomic numbers and charge per structure, energy in eV as the target, forces as auxiliary labels; RMSE in meV/atom, MP+EFA 0.254.
- Siblings: `md22_dha_energies`, `gen2_opt_conformer_energies`, `layered_tmd_dft_energies`, `metal_cluster_atomization_energy` (other computed-energy records).
- Better data: not searched (out of scope).
- Papers and pages: Ko et al. 2021; Frank et al. 2026; arXiv 2610.40700.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- 4G-HDNNP carbon-chain dataset: Energy (eV) of C12/C13 chains from positions; regression; 10,019 structures; access: open; the paper's use: frank_machine_2026: seed-0 split (1,019 test); RMSE; DL 0.254 vs 11.2; remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data.
