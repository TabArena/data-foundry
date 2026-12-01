---
unique_name: gtex_telomere_length
name: 'GTEx v10: telomere length'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2610.08694
original_source: GOV Website
year: '2020'
domain: biology & life sciences
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://storage.googleapis.com/adult-gtex/bulk-gex/v10/rna-seq/GTEx_Analysis_v10_RNASeQCv2.4.2_gene_reads.gct.gz
- https://gtexportal.org/
- https://storage.googleapis.com/egtex/telomeres/telomere-length-data/GTEX_TL_visualization_data_10-15-2019.csv
- https://doi.org/10.1126/science.aaz6876
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, SEL-3, USE-2): relative telomere length measured on post-mortem GTEx tissue samples, published to describe the determinants of telomere length in healthy tissues; no actor decides anything from a tissue's telomere length predicted by its expression, and the donors are deceased.
- Source: Demanelis, ..., Pierce et al., "Determinants of telomere length across human tissues", Science 2020 (doi 10.1126/science.aaz6876, PMID 32913074, PMC8108546), with the GTEx Consortium; the data on the GTEx portal's eGTEx bucket, `egtex/telomeres/telomere-length-data/GTEX_TL_visualization_data_10-15-2019.csv` (open; read 2026-12-01): 6,391 rows, columns `Sample.ID.for.Public.Release`, `CollaboratorSampleID`, `CollaboratorParticipantID` (952 donors), `Container` (121 plates), `TissueSiteDetail` (48 tissues), `TQImean` (relative telomere length, Luminex). Expression from GTEx v10 RNA-seq (open), joined by the tissue sample id; the paper had 3,885 samples with both, GeneICL 3,940 (v10). So the earlier note that the label source was unclear or controlled is resolved: it is open.
- Use case: none. The abstract: "Here, we characterize variability in TLs from 6391 tissue samples ... We describe differences across tissue types, positive correlation among tissue types, and associations with age and ancestry ... Our results provide the foundational knowledge regarding TL in healthy tissues that is needed to interpret epidemiological studies of TL and human health." A discovery study of post-mortem donors; telomere length would be measured, not predicted from a tissue's transcriptome, and no decision follows from it (SEL-3, USE-2). Collection: banked post-mortem specimens measured once (`Samples: No Time Dimension`); several tissues per donor (`Entities: Recur`). Type Experimental Results.
- Siblings and duplicates: `promoterai_gtex_promoter_variants` (another GTEx use, another task); no other telomere record. External collections: GeneICL (Bohl et al., arXiv 2610.08694, 2026: "GTEx 3940 reg Telomere length from multi-tissue samples").
- Papers and pages: Demanelis et al. 2020 (abstract and data statement read: "Luminex TL measurement, RNA-seq gene expression, and eQTL summary statistic data are available on the GTEx Portal"); GeneICL 2026.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GTEx v10: telomere length: telomere length from multi-tissue RNA-seq; regression; n=3,940; access: open for expression; telomere length phenotype source unclear (GTEx subject phenotypes are partly dbGaP-protected); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Several tissues per donor: needs donor grouping. Where the telomere length labels come from is not stated (likely Demanelis et al. 2020, possibly controlled).
