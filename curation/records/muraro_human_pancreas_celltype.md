---
unique_name: muraro_human_pancreas_celltype
name: sc_muraro_celltype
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
year: '2016'
domain: biology & life sciences
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE85241
- https://doi.org/10.1016/j.cels.2016.09.002
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: eight pancreas cell types of 2,119 single cells (CEL-Seq2) from four donors, a standard cell-annotation benchmark, but the labels come from clustering the same expression and larger pancreas sets exist.
- Source: Muraro et al., "A Single-Cell Transcriptome Atlas of the Human Pancreas", Cell Systems 3:385 (2016, doi 10.1016/j.cels.2016.09.002); GEO GSE85241 (public 2016-10-04): "we developed an automated single-cell sequencing platform to sequence the transcriptome of thousands of single pancreatic cells from deceased organ donors, allowing in silico purification of all main pancreatic cell types". As published: counts of about 19,000 genes (CEL-Seq2 with ERCC and UMI) for about 2,100 cells in 32 sample plates of four donors; cell-type labels per cell (acinar, alpha, beta, delta, ductal, endothelial, mesenchymal, PP, epsilon). TabBioMed: 2,119 x 18,508, the three epsilon cells dropped.
- Use case: a lab annotates the cells of a new pancreas sample against an atlas (cell-type annotation); fit approximate: the label is the authors' clustering (RaceID) of the same expression, so the task recovers a clustering. Collection: cells of four donors, no time (`Samples: No Time Dimension`), many cells per donor and plate (`Entities: Recur`). Type Experimental Results.
- Split: leaf L-EXP.item (Grouped, `Timeless`, the donor) because [EXP.meets] reads a new donor and [EXP.repeated] finds many cells per donor; open: four donors are likely too few for the enough-groups check (then plate groups, or L-FORCED), and the use case may be cross-study (Place step).
- Siblings and duplicates: `tabula_muris_senis_kidney_celltype` and `hnoca_neural_organoid_celltype` (same TabBioMed item, same task kind); no record of GSE85241 (grep on Muraro, GSE85241). External collections: TabBioMed task #40 (also a common benchmark set of scRNA annotation tools).
- Better data: Baron et al., Cell Systems 2016 (GEO GSE84133, inDrop, about 8,500 human pancreas cells of four donors) and Segerstolpe et al., Cell Metab 2016 (E-MTAB-5061, Smart-seq2, healthy and type 2 diabetes donors): same task and organ, more cells or donors; no record yet.
- Papers and pages: Muraro et al. 2016 and the GEO page (read); TabBioMed (arXiv 2611.23779).
- Metric: none found in the source (an atlas paper); TabBioMed (arXiv 2611.23779, the Zotero item 43, sec. 4 and the released catalog) fixes one metric per problem type for all 94 tasks: ROC-AUC (binary), log loss (multiclass), MSE (regression); inputs the donor or plate for grouping (in the GEO sample annotation).
- Risks for /add-dataset: labels from clustering of the features (circular, a sibling risk as for the Tabula Muris item); donor and plate batch effects (LEAK-15); normalisation fitted on all cells (LEAK-30); the 3 epsilon cells make a class too small (TP-5, dropped by TabBioMed).
- Priority: gap + (multiclass is thin), use case 0 (approximate), source + (Cell Systems, GEO), shape 0 (2,119 cells), risk - (better data found, label from clustering).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- sc_muraro_celltype: multiclass (8 classes); 2119 x 18508; domain Single-Cell. Classify eight released human pancreas cell-type annotations from Muraro et al. CEL-Seq2 expression; exclude the three epsilon cells; access: open; the paper's use: TabBioMed task #40: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric log loss; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Single-cell CEL-Seq2, 2,119 cells x 18,508 genes from 4 donors; annotation from clustering.
