---
unique_name: mouse_gastrulation_atlas_stage
name: sc_gastrulation_stage
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2019'
domain: biology & life sciences
problem_type: Regression
source_links:
- https://doi.org/10.6084/m9.figshare.14627496.v1
- https://doi.org/10.1038/s41586-019-0933-9
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: regress the embryonic collection day (E6.5 to E8.5) of a mouse cell from its transcriptome, from a well-documented Nature atlas; the task is real (staging cells, embryo models against the atlas) but the use case is a research one and the benchmark has no single-cell precedent yet.
- Source: Pijuan-Sala et al., "A single-cell molecular map of mouse gastrulation and early organogenesis", Nature 566:490 (Feb 2019, doi 10.1038/s41586-019-0933-9): "the transcriptional profiles of 116,312 single cells from mouse embryos collected at nine sequential time points ranging from 6.5 to 8.5 days post-fertilization". The record's Figshare link (doi 10.6084/m9.figshare.14627496, 2021-08-24, CC BY 4.0) is `gastrulation.h5ad` (4.7 GB) of "Perspectives in RNA velocity" (Bergen et al.), a processed copy with spliced and unspliced counts, not the atlas deposit. As published: cells x genes counts with per-cell `stage`, `sample`, `pool` and cell-type annotations; TabBioMed subsamples 10,000 cells and 10,000 genes (Pearson-residual variance on training cells).
- Use case: a developmental biologist places the cells of an unlabelled sample (an embryo model, a perturbed embryo) on the atlas's timeline; the target is the recorded collection day, not inferred pseudotime; fit approximate. Collection: embryos collected at nine stages, one moment per embryo, no time axis a model meets in use (`Samples: No Time Dimension`); cells of an embryo and of a pool recur (`Entities: Recur`); the stage is recorded with the cell. Type Experimental Results.
- Split: leaf L-EXP.item (Grouped, `Timeless`, the embryo pool) because [EXP.meets] reads a new embryo of the kind the data contains and [EXP.repeated] finds many cells per embryo and pool; open: whether `pool` or `sample` is the unit, and the enough-groups count in the h5ad (TabBioMed's embryo-pool-disjoint 7,000/1,500/1,500).
- Siblings and duplicates: `tabula_muris_senis_kidney_celltype` and `hnoca_neural_organoid_celltype` (single-cell tasks of the same TabBioMed item); `neurips2021_bmmc_modality_prediction`; none holds this atlas (grep on gastrulation, Pijuan). External collections: TabBioMed task #38.
- Better data: none found (the atlas holds 116,312 cells of which TabBioMed keeps 10,000: the add stage takes the fuller set; sci-RNA-seq atlases of later stages, Cao et al. 2019, are another stage range, not the same task).
- Papers and pages: Pijuan-Sala 2019 (abstract read); the Figshare file cites "Perspectives in RNA velocity" (doi 10.1101/2020.12.21.423773) for the processed copy; TabBioMed.
- Metric: none found in the atlas paper; TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression); inputs: the pool or embryo id for the group split (ships in `obs`).
- Risks for /add-dataset: a 4.7 GB h5ad, sparse counts and a 10,000 x 10,000 table (many features, memory); size of a fair subsample; embryo and pool ids as groups (LEAK-17, LEAK-19); cell-type and `sample` columns carry the stage and must not be features (LEAK-10); a processed Bergen copy rather than the original deposit (PROV-1); normalisation fitted on all cells would leak (LEAK-30).
- Priority: gap 0, use case 0 (approximate), source + (Nature atlas, CC BY), shape + (large, wide, grouped), risk - (sparse counts, size, label proxies).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- sc_gastrulation_stage: regression; 10000 x 10000; domain Single-Cell. Mouse gastrulation collection-day regression (Pijuan-Sala et al., 2019): predict recorded embryonic day E6.5–E8.5 from expression, not inferred pseudotime. 10,000 cells with embryo-pool-disjoint 7,000/1,500/1,500 train/validation/test partitions. Select 10,000 nonconstant genes by analytic Pearson residual variance on training cells only. Sample, pool, stage and cell-type annotations are not predi; access: open (CC-BY-4.0); the paper's use: TabBioMed task #38: 10,000 cells with embryo-pool-disjoint 7,000/1,500/1,500 train/validation/test partitions; primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq (Pijuan-Sala 2019 via scVelo), 10,000 cells subsampled x 10,000 genes; regression of embryonic day; embryo-pool-disjoint split.
