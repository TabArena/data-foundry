---
unique_name: cosmx_liver_zonation
name: SpatialCorpus-110M CosMx human liver
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- Experimental Results
collections:
- https://arxiv.org/abs/2610.40700
original_source: Company
collection_period: Unknown
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: Other
source_links:
- https://huggingface.co/datasets/theislab/SpatialCorpus-110M
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/tejadalapuerta_nicheformer_2025
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, SEL-4): the six zone labels are the vendor's neighbourhood clusters ("Based on analysis of each cell's 200 closest neighbors, six distinct well-defined neighborhood clusters"), a label from unsupervised learning, on one tissue section of one donor.
- Source: NanoString (now Bruker Spatial Biology), CosMx SMI Human Liver FFPE Dataset, 1000-plex Universal Cell Characterization panel; one normal liver section (male, 35) and one HCC section (female, 65): https://www.brukerspatialbiology.com/products/cosmx-spatial-molecular-imager/ffpe-dataset/human-liver-rna-ffpe-dataset/; redistributed in SpatialCorpus-110M (https://huggingface.co/datasets/theislab/SpatialCorpus-110M) as `nanostring_cosmx_human_liver.h5ad`: 793,318 cells x 999 genes, the healthy section 332,877 cells in 301 fields of view.
- Why out: the target is a cluster of each cell's spatial neighbourhood (SEL-4, as brca_breast_cancer's PAM50 and the expression subtypes), not an observed outcome or an expert annotation; and all cells come from one section of one donor, so a split by field of view tests other parts of the same tissue. No decision is made from a dissociated cell's zone call (USE-2 would be the next question).
- Siblings and duplicates: none in curation/records/ (grep CosMx, Nicheformer, zonation).
- Papers and pages: Nicheformer (Tejada-Lapuerta et al., Nature Methods 2025, doi 10.1038/s41592-025-02814-z; bioRxiv 2024.04.15.589472); reused in https://arxiv.org/abs/2610.40700, task tejadalapuerta_nicheformer_2025 (field-of-view split, 25 test fields).
- Metric: macro F1 over the six zones (Nicheformer, Suppl. Fig. 5F; the baselines task README).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- SpatialCorpus-110M CosMx human liver: Liver zone (6 classes) of a cell from 999-gene expression; multiclass; 332,877 healthy cells, 301 FOVs; access: open (7 GB object); the paper's use: tejadalapuerta_nicheformer_2025: field-of-view split; macro F1; DL 0.527; remarks: Single-cell expression (wide, sparse); one donor; grouped by field of view.
