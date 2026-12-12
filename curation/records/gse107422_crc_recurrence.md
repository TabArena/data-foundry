---
unique_name: gse107422_crc_recurrence
name: 'GSE107422: systemic recurrence after colorectal cancer resection (tumour tissue)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2019'
collection_period: Unknown
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE107422
- https://pubmed.ncbi.nlm.nih.gov/31578316/
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of 110 resected primary colorectal cancers (Asan Medical Center) with systemic recurrence (38 yes, 72 no); a real post-surgery risk question, but tiny and wide, no follow-up time or horizon on GEO, and GeneICL kept 80 of the 110 for reasons it does not give.
- Source: Kim, Kim, Kim, ..., Kim and Kim, "A prognostic index based on an eleven gene signature to predict systemic recurrences in colorectal cancer", Exp Mol Med 51(10):1-12, 2019 (doi 10.1038/s12276-019-0319-y, PMID 31578316; KRIBB and Asan Medical Center, Seoul); GEO GSE107422 (public 2019-10-29, Illumina HiSeq 2000, GPL11154; `GSE107422_RAW.tar`). As published (series matrix header, read 2026-12-01): 110 samples "primary colorectal cancer AMC-R<n>", characteristics age, gender, "systemic recurrence: Yes" 38 / "No" 72; no stage, treatment, follow-up time or date. The paper profiled 130 patients and validated on two public cohorts (n = 795). GeneICL Table 3: "GSE107422 80 cls Systemic recurrence from colorectal cancer resection tissue". GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: after resection, the surgeon or oncologist decides on adjuvant chemotherapy and follow-up intensity from the recurrence risk (abstract: a "surrogate diagnostic tool for identifying high-risk CRC patients and for predicting the worst responding patients for adjuvant chemotherapy"); fit approximate (no horizon: a recurrence at any time of an unknown follow-up). Collection: `Samples: Over Time` (patients operated over years), `Time: Lost` (no date; whether the AMC-R numbers follow surgery order is unchecked), `Target: Varying Delay` (recurrence during follow-up); type `Clinical Study`.
- Split: leaf [L-FORCED.random] because [CLI.meets] later patients at the same hospital, [CLI.dated] no date in the raw rows, [ORDER.order] no recorded order (the sample number unchecked), [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] for a person (an agent answers no), [FORCED.groups] one row per patient and no periods; open: whether the AMC-R numbers order the patients, and an `AssumedStationaryRelation` for a person.
- Siblings and duplicates: GeneICL's other GEO tasks of this run (`gse107995_tb_progression` ... `gse316750_prostate_bcr`), `early_sepsis_mortality_transcriptome` (`TBD -> 2nd Tier`, 1) and `target_pediatric_relapse_transcriptome` (`TBD -> Yes`, 2) from the earlier GeneICL item; `gse39582_colon_cancer_mmr_cin` (`TBD -> Yes`, 2; colon cancer, another target), `tcga_coad_molecular_subtype`, `phlame_colorectal_cancer_metagenome`. No other record holds GSE107422. External collections: GeneICL.
- Better data: GSE39582 (Marisa et al., PLoS Med 2013, CIT program, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE39582): 585 colon cancer samples (Affymetrix U133Plus2) with `rfs.event` and `rfs.delay`, stage and adjuvant chemotherapy per sample, against 110 here; older and an array, but five times the patients with a recurrence time; its record `gse39582_colon_cancer_mmr_cin` holds another target (MMR/CIN).
- Papers and pages: Kim et al. 2019; Ha et al., Sci Rep 2024 (PMID 38816545; peritoneal metastases, reuses the cohort); GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper evaluates its index by Kaplan-Meier, log-rank and Cox hazard ratios, no classification metric; GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `roc_auc` (MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` risk (38 recurrences, about 7 per test fold; TP-5); no follow-up time, so a non-recurrence may be short follow-up (USE-5); why GeneICL has 80 of 110 (check its code); about 20,000 genes from raw counts, normalised per sample (LEAK-30); the selection on TabPFN-3's score.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (approximate fit), source + (GEO with a peer-reviewed paper), shape 0 (110 patients), risk - (no horizon or follow-up, better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE107422: systemic recurrence after colorectal cancer resection (tumour tissue): systemic recurrence after colorectal cancer resection (tumour tissue); binary; n=80 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
