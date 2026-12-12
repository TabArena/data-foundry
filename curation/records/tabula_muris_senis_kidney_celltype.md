---
unique_name: tabula_muris_senis_kidney_celltype
name: sc_muris_celltype / sc_muris_age
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Non-IID (Grouped)
- Many features
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2020'
domain: biology & life sciences
problem_type: Multiclass Classification
source_links:
- https://doi.org/10.6084/m9.figshare.12654728
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 1,817 kidney cells of the Tabula Muris Senis Smart-seq2 atlas, either their annotated cell type (9 classes) or the mouse's age (3, 18, 24 months) from 16,000 expression columns; a fine source and multiclass is a thin type, but the annotation comes from clustering of the same expression and no decision rests on either label.
- Source: the Tabula Muris Consortium, "A single-cell transcriptomic atlas characterizes ageing tissues in the mouse", Nature 583:590-595 (2020, doi 10.1038/s41586-020-2496-1); data objects https://doi.org/10.6084/m9.figshare.12654728 (GEO GSE132042). As published: FACS-sorted cells in plates with Smart-seq2, mice of 3, 18 and 24 months (16 C57BL/6JN mice over all tissues), annotated by cell ontology; the TabBioMed table is the kidney subset, 1,817 cells x 16,472 genes (16,436 for age).
- Use case: none in the source (an atlas); cell-type annotation of new cells is the field's task, but here the labels were assigned by clustering expression and known marker genes, so a model reproduces the pipeline (SEL-4 reading, a curator's call); fit approximate. Age is a mouse-level label: all cells of one mouse share it. Collection: `Samples: No Time Dimension` (a designed atlas, ages are a design factor), cells of one mouse recur; type `Experimental Results` (SPLIT-34).
- Split: leaf L-EXP.item (Grouped · `Timeless`, the mouse) because [EXP.meets] a new mouse's cells, [EXP.repeated] several cells per mouse; open: how many mice hold the kidney cells (age classes with 2 to 4 mice each would leave too few groups: `Too Small`, TP-5), whether FACS plates are the safer group.
- Siblings and duplicates: the other TabBioMed single-cell records of this run (`muraro_human_pancreas_celltype`, `mouse_gastrulation_atlas_stage`, `hnoca_neural_organoid_celltype`, same question of cell-type labels), `tahoe100m_single_cell_perturbation` (another source). The two TabBioMed tasks (cell type #37, age #42) are one record: same cells, two targets (PROV-7).
- Better data: none found; the full atlas has other tissues and the 10x droplet kidney (more cells, a different platform), which would be a larger cut of the same source (PROV-6).
- Papers and pages: Nature 2020; the figshare objects; TabBioMed tasks #37 and #42 (70/15/15, log loss).
- Metric: none found for these labels (the atlas paper defines no prediction task; looked at the paper, the figshare record's title, TabBioMed), so the fallback; TabBioMed uses log loss.
- Risks for /add-dataset: circular cell-type label (SEL-4); mouse grouping with few mice (SPLIT-9, TP-5); 16k near-sparse count columns (a preprocessing choice that must be fit on training rows only, CLEAN-7); download size of the figshare object.
- Priority: gap + (multiclass thin), use case 0, source + (Nature, figshare), shape 0 (wide, grouped by mouse), risk - (circular label): 2.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- sc_muris_celltype: multiclass (9 classes); 1817 x 16472; domain Single-Cell. Classify nine released kidney cell-type annotations from Tabula Muris Senis Smart-seq2 expression; access: open (figshare); the paper's use: TabBioMed task #37: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq (Smart-seq2, kidney), 1,817 cells x 16,472 genes; cell-type annotation from clustering of the same expression (possible circularity).
- sc_muris_age: multiclass (3 classes); 1817 x 16436; domain Single-Cell. Classify recorded mouse age (3, 18 or 24 months) from kidney Smart-seq2 expression in Tabula Muris Senis; access: open (figshare); the paper's use: TabBioMed task #42: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Same cells as sc_muris_celltype; target is the mouse age (3/18/24 months); cells of one mouse are grouped.
