---
unique_name: pdbbind_cleansplit_affinity
name: PDBbind CleanSplit + CASF-2016 (GEMS)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Expanding Science Catalogue
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2025'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://zenodo.org/records/17190227
- https://github.com/camlab-ethz/GEMS
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/graber_resolving_2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the input is a protein-ligand interaction graph of a 3D complex (node and edge tensors plus language-model embeddings), not a table; the same PDBbind affinities are held by `psichic_pdbbind2020_affinity` as a sequence and a SMILES string.
- Source: Graber et al., "Resolving data bias improves generalization in binding affinity prediction", Nature Machine Intelligence 2025 (doi 10.1038/s42256-025-01124-5); PDBbind CleanSplit (PDBbind filtered for overlap with CASF-2016) and the GEMS graph neural network, Zenodo deposit 17190227, code github.com/camlab-ethz/GEMS. As published: 16,491 graph-ready training and validation complexes (five author folds) and 282 CASF-2016 test complexes (285 in the paper), target pK = -log10(Ki/Kd/IC50); underlying PDBbind needs its own licence.
- Why out: the README: the task reads a "protein-ligand interaction graph"; the five precomputed graph files are about 5 GB. A graph neural network on a structure is the tool; flattening complexes to a table is our own engineering (SEL-12, SEL-13).
- Use case: a medicinal chemist ranks docked or designed ligands for a target by predicted affinity; the paper's point is a split without leakage between PDBbind and CASF; fit approximate; collection: PDBbind complexes enter by structure deposit year, no date in the graph files; type Expanding Science Catalogue.
- Siblings and duplicates: `psichic_pdbbind2020_affinity` (same PDBbind affinities as sequence + SMILES, written as `TBD -> 2nd Tier` in this run), `ecloudbind_pdbbind_affinity` (PDBbind complexes, another derivative), `tdc_bindingdb_patent_affinity`: PDBbind data counted once, no separate duplicate ruling (PROV-4). External collections: none found.
- Better data: the same PDBbind affinities as sequence + SMILES (`psichic_pdbbind2020_affinity`) or BindingDB-based pooled potency (`papyrus_bioactivity`, `tdc_bindingdb_patent_affinity`) are the tabular-closer readings.
- Papers and pages: Graber et al. 2025 (CleanSplit, GEMS); the benchmark task `graber_resolving_2025` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: RMSE in pK on CASF-2016, GEMS mean 1.308 over five folds, one of RMSE, MAE, Pearson, Spearman in the packaged task.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- PDBbind CleanSplit + CASF-2016 (GEMS): Binding affinity (pK) of protein-ligand complexes from graphs with precomputed embeddings; regression; 16,491 train complexes, 282 CASF-2016 test; access: open deposit (PDBbind itself requires registration); the paper's use: graber_resolving_2025: five released folds; RMSE; DL 1.308 vs 2.17; remarks: Structure graphs, not a table; PDBbind licence applies to the underlying data.
