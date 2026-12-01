---
unique_name: ecloudbind_pdbbind_affinity
name: E-CloudBind protein-ligand complexes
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
collection_period: Unknown
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://doi.org/10.6084/m9.figshare.30343492
- https://github.com/Liuyujian0408/DPI
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/liu_electron_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): binding affinity from 3D ligand and pocket structures (mol2, sdf, pdb files turned into electron clouds); a structure task, and its labels are PDBbind's.
- Source: Liu et al., E-CloudBind, Nature Communications 2026 (doi 10.1038/s41467-026-74196-5); data figshare 10.6084/m9.figshare.30343492, code https://github.com/Liuyujian0408/DPI; PDBbind complexes in ten folds (about 11,600 training, 1,300 validation) and the 285 complexes of CASF-2016 as test.
- Why out: the inputs are 3D structures (SEL-12); the labels are PDBbind's measured affinities, so a tabular version would be the PDBbind index itself, which this deposit does not add to.
- Siblings and duplicates: `pdbbind_cleansplit_affinity` and `psichic_pdbbind2020_affinity` (the same PDBbind complexes, other cuts, from the same baselines paper, not screened yet); this record adds no data beyond them (PROV-4/PROV-6 would apply if the modality did not).
- Papers and pages: the E-CloudBind paper; reused in https://arxiv.org/abs/2610.40700, task liu_electron_2026.
- Metric: MAE on pK (Pearson, RMSE secondary), the task README; CASF-2016's scoring power is Pearson R.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- E-CloudBind protein-ligand complexes: Binding affinity from ligand and pocket structures; regression; PDBbind-derived, 285 test complexes; access: open; the paper's use: liu_electron_2026: ten released folds, CASF test; MAE; DL 0.92 vs 1.77; remarks: 3D structures; overlaps the other PDBbind entries.
