---
unique_name: tahoe100m_single_cell_perturbation
name: tahoe_cell_name_500 / tahoe_cell_name_5000 / tahoe_cell_name_1000
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Many features
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2025'
domain: biology & life sciences
problem_type: Multiclass Classification
source_links:
- https://huggingface.co/datasets/tahoebio/Tahoe-100M
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: identify which of 50 cancer cell lines a cell is from its expression (TabBioMed subsamples 21,426 of Tahoe-100M's 100 million cells), a large and open source, but the label is a design fact the lab already holds and the task has no decision.
- Source: Zhang et al. (Tahoe Therapeutics, with the Arc Institute), "Tahoe-100M: A Giga-Scale Single-Cell Perturbation Atlas for Context-Dependent Gene Function and Cellular Modeling", bioRxiv 2025; https://huggingface.co/datasets/tahoebio/Tahoe-100M (CC0-1.0). As published: 100 million transcriptomes of 50 cancer cell lines under about 1,100 drug-concentration treatments on 14 plates; tables expression_data (95.6M rows, genes and counts, drug, sample, cell_line_id, plate, moa-fine), obs_metadata, cell, drug and gene metadata.
- Use case: none in the source (the atlas supports perturbation modelling); cell-line authentication or mix-up detection is our reading, fit approximate; TabBioMed's other tasks on it are worse still (G2/M score is computed from the same genes, the plate is a batch label, so those two are not candidates). Collection: `Samples: No Time Dimension` (a designed screen), cells of one well, drug and cell line recur; type `Experimental Results` (SPLIT-34).
- Split: leaf L-EXP.item or L-EXP.random depending on the answer of [EXP.meets]; open: whether the model meets new cells of the 50 known lines (then a held-out well or plate is the group, `Timeless`) or new cell lines (not a classification task); the Mosaic platform pools lines per well and assigns each cell its line from genotype (to check), so the label may be computed from the same reads.
- Siblings and duplicates: `cell_model_passports_creammist_ic50` (cell-line drug response, bulk), `tabula_muris_senis_kidney_celltype`; the three cell-name tasks (500, 1,000, 5,000 genes) are one task with a different column count, not three records (PROV-4); no record of the Tahoe tables themselves.
- Better data: none found; the source is the full set from which TabBioMed subsamples (a larger cut of the same source, PROV-6).
- Papers and pages: the bioRxiv preprint and the Hugging Face card; TabBioMed tasks #36, #39, #41 (70/15/15, log loss).
- Metric: none found (the preprint defines no classification task; looked at the card and the preprint's title and abstract), so the fallback; TabBioMed scores log loss.
- Risks for /add-dataset: label demultiplexed from the data (SEL-4 reading); 62k-gene sparse counts, pearson-residual selection must use training rows only (CLEAN-7); cells of one well leak across a random split (SPLIT-9); size (429 GB for the full source, so a row budget and a sampling rule); streaming from Hugging Face.
- Priority: gap + (multiclass thin), use case 0, source + (Tahoe, CC0), shape 0 (all-count, 5,000 columns after selection), risk - (label from design, no decision): 2.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- tahoe_cell_name_500: multiclass (50 classes); 21426 x 500; domain Single-Cell. Single-cell RNA-seq data from the Tahoe-100M dataset (ARC Institute, 2025). Cells are subsampled; gene selection uses training cells only, preserving raw UMI counts. Task: classify cancer cell-line identity. Method: pearson_residuals (genes selected on training cells), Dim: 500; access: open (CC0); the paper's use: TabBioMed task #36: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq of drug-perturbed cancer cell lines (Tahoe-100M, 100M cells); subsampled 21k-28k cells; the three cell_name tasks differ only in gene count (500/1000/5000).
- tahoe_cell_name_5000: multiclass (50 classes); 21426 x 5000; domain Single-Cell. Single-cell RNA-seq data from the Tahoe-100M dataset (ARC Institute, 2025). Cells are subsampled; gene selection uses training cells only, preserving raw UMI counts. Task: classify cancer cell-line identity. Method: pearson_residuals (genes selected on training cells), Dim: 5000; access: open (CC0); the paper's use: TabBioMed task #39: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq of drug-perturbed cancer cell lines (Tahoe-100M, 100M cells); subsampled 21k-28k cells; the three cell_name tasks differ only in gene count (500/1000/5000).
- tahoe_cell_name_1000: multiclass (50 classes); 21426 x 1000; domain Single-Cell. Single-cell RNA-seq data from the Tahoe-100M dataset (ARC Institute, 2025). Cells are subsampled; gene selection uses training cells only, preserving raw UMI counts. Task: classify cancer cell-line identity. Method: pearson_residuals (genes selected on training cells), Dim: 1000; access: open (CC0); the paper's use: TabBioMed task #41: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq of drug-perturbed cancer cell lines (Tahoe-100M, 100M cells); subsampled 21k-28k cells; the three cell_name tasks differ only in gene count (500/1000/5000).
- tahoe_g2m_score: regression; 21426 x 5000; domain Single-Cell. Single-cell RNA-seq data from the Tahoe-100M dataset (ARC Institute, 2025). Cells are subsampled; gene selection uses training cells only, preserving raw UMI counts. Task: reconstruct the source expression-derived G2/M score (regression). Method: pearson_residuals (genes selected on training cells), Dim: 5000; access: open (CC0); the paper's use: TabBioMed task #44: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric MSE; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq of drug-perturbed cancer cell lines (Tahoe-100M, 100M cells); subsampled 21k-28k cells; the three cell_name tasks differ only in gene count (500/1000/5000). Target is an expression-derived score (computed from the same genes: circular).
- tahoe_batch_integration_14plates: multiclass (14 classes); 28000 x 5000; domain Single-Cell. Single-cell RNA-seq data from the Tahoe-100M dataset (ARC Institute, 2025). A random subsample of cells and genes is used for tractability. Task: Batch integration across 14plates. Genes selected by pearson_residuals on training cells; access: open (CC0); the paper's use: TabBioMed task #45: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell RNA-seq of drug-perturbed cancer cell lines (Tahoe-100M, 100M cells); subsampled 21k-28k cells; the three cell_name tasks differ only in gene count (500/1000/5000). Target is the plate (batch) label, a technical artefact rather than a use case.
