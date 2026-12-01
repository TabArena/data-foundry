---
unique_name: hnoca_neural_organoid_celltype
name: hnoca_cells30
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Unknown'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2024'
collection_period: Unknown
domain: biology & life sciences
required_split:
- Grouped (NON-IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://zenodo.org/records/14161275
- https://doi.org/10.1038/s41586-024-08172-8
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: the cell-type annotation (30 most frequent classes of level 4) of 100,000 cells of the Human Neural Organoid Cell Atlas, split by publication and cell line, 22,000 genes; a real out-of-lab generalisation task, but the labels are assigned from marker genes of the cells' own expression by the atlas builders, the objection of the `glioblastoma` retirement, and the source file is 18.7 GB.
- Source: He, Dony, Fleck et al., "An integrated transcriptomic cell atlas of human neural organoids", Nature (2024, https://doi.org/10.1038/s41586-024-08172-8): 36 single-cell datasets from 26 protocols integrated into one atlas (about 1.7 million cells; the Human Cell Atlas page: "harmonize cell type annotations by incorporating reference data sets from the developing human brain"); data on Zenodo 14161275 (CC BY 4.0, version 2 of 2025-03-11: `hnoca_cleanedmeta.h5ad` 18.7 GB, `hnoca_extended.h5ad` 20.2 GB, `disease_atlas.h5ad` 2.2 GB). The paper's Methods were not readable here (PMC and Nature pages blocked); the HNOCA tools page says its `snapseed` annotates "using manually defined sets of marker genes for individual cell types or cell type hierarchies", and the atlas integration (scPoli) is label-aware on those annotations. As built by TabBioMed: 100,000 cells (70,000 / 15,000 / 15,000 after class-stratified subsampling), 22,000 genes by Pearson-residual variance on training cells, log(1 + CPM), publication-cell-line connected components held out together; the target `annot_level_4_rev2`.
- Use case: a lab that grows neural organoids and sequences them annotates the cell types of its own new dataset against the atlas (the atlas's stated reference-mapping use); fit approximate (a reference classifier trained on other labs' published cells). Collection: cells of 36 datasets, no per-cell date (`Samples: Unknown`); many cells per donor, organoid and publication (`Entities: Recur`); type `Experimental Results` (closed experiments by laboratories).
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, the publication) because [EXP.meets] another laboratory, [PLACE.several] yes (27 publications; TabBioMed's grouping is publication and cell line); open: the enough-groups check, groups of very unequal size, and the class balance of held-out publications.
- Siblings and duplicates: single-cell records of this run (`muraro_human_pancreas_celltype`, `tabula_muris_senis_kidney_celltype`, `mouse_gastrulation_atlas_stage`, same TabBioMed item, screened in other batches); `neurips2021_bmmc_modality_prediction` (`TBD -> 2nd Tier`, priority 2). No other record of HNOCA (grep hnoca, organoid). External collections: TabBioMed (task #43, log loss).
- Better data: none found (the atlas is the largest organoid collection; its own `extended` file adds 6 datasets, the same task on more cells, version rather than better data, PROV-6).
- Papers and pages: He et al. 2024; HNOCA-tools (https://github.com/devsystemslab/HNOCA-tools); the Human Cell Atlas page https://data.humancellatlas.org/hca-bio-networks/organoid/atlases/organoid-neural-v1-0; TabBioMed (arXiv 2611.23779).
- Metric: none found for the atlas (the paper is not a classifier benchmark; abstract and tools page checked, Methods not read); TabBioMed's log loss is its own choice; inputs none (the publication group for the split ships as a split role).
- Risks for /add-dataset: the label is derived from the expression by marker-gene annotation and label-aware integration (`No Good Target / Scientific Discovery` precedent: `glioblastoma`, Lennart 2026-10-12, "labels that come from unsupervised learning are not a real predictive task"; the curator decides whether marker-based annotation is that), `annot_level_4_rev2` looks like a second revision of the level-4 annotation, and how it was made was not read; 18.7 GB source and 100,000 x 22,000 dense cells (row budget; `Many features`); gene selection on training cells only (CLEAN-7); batch effects of publication make classes of rare publications unlearnable.
- Priority: gap + (single-cell, grouped by lab), use case + (reference mapping), source + (Nature atlas), shape - (very wide, 18.7 GB), risk - (derived label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- hnoca_cells30: multiclass (30 classes); 100000 x 22000; domain Single-Cell. Single-cell RNA-seq of human neural organoids from the HNOCA atlas (27 publications). Task: predict the HNOCA harmonized level-4 cell-type annotation (annot_level_4_rev2) among its 30 most frequent classes. The split is donor- and publication-disjoint: groups are connected components of the publication-cell line graph and are assigned to train/val/test (train: Bhaduri, 2020; Fiorenzano, 2021; Flec; access: open (CC-BY-4.0); the paper's use: TabBioMed task #43: The split is donor- and publication-disjoint: groups are connected components of the publication-cell line graph and are assigned to train/val/test (train: Bhaduri, 2020; Fiorenzano, 2021; Fleck, 2022; Huang, 2021; Kanto; primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell atlas of 27 publications; 100,000 cells x 22,000 genes; publication/cell-line disjoint split. Very wide and large.
