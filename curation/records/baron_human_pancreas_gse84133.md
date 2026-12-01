---
unique_name: baron_human_pancreas_gse84133
name: Human pancreas single-cell atlas (Baron et al. 2016, GSE84133)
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
original_source: Other
year: '2016'
domain: biology & life sciences
problem_type: Multiclass Classification
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE84133
- https://doi.org/10.1016/j.cels.2016.08.011
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: droplet single-cell RNA-seq of pancreatic islet cells from four human donors with a cell-type label per cell, a standard annotation benchmark and several times the cells of the Muraro set; the labels still come from clustering the same expression, so the task recovers a clustering; found as better data for `muraro_human_pancreas_celltype`.
- Source: Baron, Veres, Wolock, ..., Yanai, "A Single-Cell Transcriptomic Map of the Human and Mouse Pancreas Reveals Inter- and Intra-cell Population Structure", Cell Systems 3(4):346-360, 2016; GEO GSE84133, public 2016-09-26 (inDrop; Veres and Baron as contributors): "the transcriptomes of over 12,000 individual pancreatic cells from four human donors and two strains of mice. Cells could be divided into 15 clusters". As published: `GSE84133_RAW.tar` of six CSVs, `human1` to `human4` and `mouse1`, `mouse2` (`*_umifm_counts.csv.gz`); preview of `human1` (2026-12-01): columns `barcode`, `assigned_cluster`, then about 20,125 gene counts; the human cell count (the sibling's note says about 8,500) and the class list were not counted.
- Use case: a lab annotates the cells of a new pancreas sample against an atlas; fit approximate, because the label is the authors' clustering (`assigned_cluster`) of the same expression. Collection: cells of four donors in one study, no time (`Samples: No Time Dimension`), many cells per donor (`Entities: Recur`); type `Experimental Results`.
- Split: leaf [L-EXP.item] (Grouped · `Timeless`, the donor) because a new donor is the use ([EXP.meets] a new item) and the experiment holds many cells per donor ([EXP.repeated] yes); open: four donors are too few for the enough-groups check (then L-FORCED), and whether the use case is cross-study annotation (Place step).
- Siblings and duplicates: `muraro_human_pancreas_celltype` (found for; CEL-Seq2, 2,119 cells, four other donors), `tabula_muris_senis_kidney_celltype`, `hnoca_neural_organoid_celltype` (same task kind); no other record holds GSE84133 (grep; none in the draft PR records). External collections: a common scRNA annotation benchmark set (scRNA-seq method papers); not checked per paper.
- Better data: found as better data for `muraro_human_pancreas_celltype`. Second hit named there: Segerstolpe et al., Cell Metabolism 2016 (E-MTAB-5061, Smart-seq2; healthy and type 2 diabetes donors, about 2,200 cells of 10 donors from memory, not verified), which has no record.
- Papers and pages: Baron et al. 2016 (the GEO page and a file preview read, the paper not).
- Metric: none found (an atlas paper), so the fallback `log_loss` (MET-1, MET-8); inputs the donor for grouping (the file name carries it).
- Risks for /add-dataset: labels from clustering of the features, a circular label (LEAK-27, a sibling risk as for Muraro); donor batch effects (LEAK-15); rare classes with a handful of cells (TP-5); normalisation fitted over all cells (LEAK-30); mouse files to drop; per-cell rows from four donors give a thin group count.
- Priority: gap + (multiclass is thin), use case 0 (approximate), source + (Cell Systems, GEO), shape 0 (many cells, four donors), risk - (label from clustering).

**Assessment (AI, 2026-12-01):** a candidate from the screening of the curator's Zotero collection "Data Sources - Domain Benchmarks", not screened yet. Found as better data for `muraro_human_pancreas_celltype`: about 8,500 human pancreas cells from 4 donors, inDrop (from memory, not checked); Segerstolpe 2016 (E-MTAB-5061) is a second hit.
