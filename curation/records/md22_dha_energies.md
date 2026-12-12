---
unique_name: md22_dha_energies
name: MD22 DHA trajectory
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
original_source: Website
year: '2023'
collection_period: Not applicable (generated)
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- http://www.quantum-machine.org/gdml/
- https://doi.org/10.5281/zenodo.18390311
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/caruso_extending_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): 69,753 frames of one simulated molecule (docosahexaenoic acid, 56 atoms) with computed energies and forces, so the rows are one molecular-dynamics trajectory, not independent measurements, and the labels are a quantum-chemistry calculation.
- Source: MD22 (Chmiela et al., Science Advances 2023, an ab initio molecular dynamics benchmark; recalled, not re-read) at http://www.quantum-machine.org/gdml/; the use is Caruso et al., "Extending the range of graph neural networks with global encodings" (RANGE), Nature Communications 2026 (doi 10.1038/s41467-026-69715-3), with four split seeds on Zenodo 10.5281/zenodo.18390311. As published (task README): positions `R`, atomic numbers `z`, energy `E`, forces `F`; 48,827 author-training, 17,233 validation and 3,693 test frames per seed.
- Why out: the energy of a molecule's frame is computed physics; simulated trajectories with their own benchmarks are out (SEL-16), and one 56-atom molecule's coordinates are not a tabular feature set (SEL-12 second reading); the frames of one trajectory are also highly autocorrelated (a leak under any random split).
- Siblings and duplicates: `qm9`, `qm7_atomization_energy` (`No`, `AHDS`) precedents; `layered_tmd_dft_energies`, `metal_cluster_atomization_energy` of this run.
- Better data: none sought (simulated physics).
- Metric: energy MAE in kcal/mol (task README, "mae_energy", the first metric column of the paper's Table 1); not needed for the verdict.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- MD22 DHA trajectory: Total energy (and forces) of one 56-atom molecule from atomic positions; regression; 69,753 configurations; access: open; the paper's use: caruso_extending_2026: four author seeds, 3,693 test frames; energy MAE kcal/mol; DL 0.11 vs 7.74; remarks: Labels are computed (DFT / simulation), not measured; screen as simulated data. 3D coordinates of a single molecule.
