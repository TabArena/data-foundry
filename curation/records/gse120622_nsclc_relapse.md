---
unique_name: gse120622_nsclc_relapse
name: 'GSE120622: relapse of NSCLC from surgical tumour'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2020'
collection_period: 1994-2011
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE120622
- https://pubmed.ncbi.nlm.nih.gov/32629386/
- https://github.com/BoevaLab/GeneICL
- http://arxiv.org/abs/2610.08694
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: RNA-seq of 81 resected non-small cell lung cancers (National Taiwan University Hospital) with surgery dates 1994-2011, relapse and death with times; a real post-surgery question with dated rows, but about 80 patients and relapse without a fixed horizon.
- Source: Lu, Lin, ..., Yu and Tsai, "Fucosyltransferase 4 shapes oncogenic glycoproteome to drive metastasis of lung adenocarcinoma", EBioMedicine 57:102846, 2020 (doi 10.1016/j.ebiom.2020.102846, PMID 32629386; National Taiwan University Hospital); GEO GSE120622 (public 2020-07-15; `GSE120622_normalized_count.txt.gz`, `GSE120622_FPKM_A549_CL10.csv.gz`). As published (series matrices, read 2026-12-01): 4 cell-line samples (GPL18573) and 100 tissue samples (GPL20301): 81 lung cancer, 19 adjacent lung. Tumour characteristics: date of birth, gender, `op.date` (1994 1, 1996 5, 1998 1, 2000 6, 2001-2007 62, 2008 4, 2011 2), T, N, M, stage, histology (adenocarcinoma 43, squamous 34, other), death event and time (months), `relapse.event.1` (1: 36, 0: 40, missing 5) and relapse time; the fields shift by one position in a few samples. GeneICL Table 3: "GSE120622 80 cls Non-Small cell lung cancer (surgical tumor) relapse". GeneICL kept only GEO tasks that TabPFN-3 could predict (Section 4: excluded "because their target was unpredictable (AUROC <= 0.55 or Spearman rho <= 0.1 with TabPFN-3)"), so the task was chosen on a TFM's own score (EV, a selection on the outcome of one model family).
- Use case: after resection, the thoracic oncologist decides on adjuvant therapy and surveillance from the relapse risk (the paper names FUT4 "a prognostic predictor"; no actor named); fit approximate (no horizon). Collection: `Samples: Over Time`, `Time: Dated` (`op.date` per patient), `Target: Varying Delay` (relapse during follow-up); type `Dated Event Log` (a clinical set whose rows record a date, SPLIT-34 rule 3).
- Split: leaf [L-ORDER.windows] because [LOG.meets] later patients after the data, [ORDER.order] the surgery date recorded; open: [ORDER.windows] (about 80 patients over 1994-2011, most from 2001-2007, may not hold three windows with a relapse-maturity gap; then [ORDER.exception] or the forced step for a person) and [ORDER.small] (a small table, a person's sign-off).
- Siblings and duplicates: `lung_adenocarcinoma_metastasis`, `lung_cancer_epithelial_genexp` (`Yes`, a wide expression precedent), `tcga_lung_histology`, `lung_carcinoma_subtype_expression`, `ncctg_lung_cancer_survival`, `va_lung_cancer_trial_survival` (other sources and targets); no other record holds GSE120622. External collections: GeneICL.
- Better data: GSE31210 (Okayama et al., Cancer Res 2012, National Cancer Center Tokyo, https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE31210): 226 stage I-II lung adenocarcinomas (Affymetrix, 246 samples) with "relapse" and "days before relapse/censor", and a flag for incomplete resection or adjuvant therapy; about three times the patients, adenocarcinoma only, an array; no record.
- Papers and pages: Lu et al. 2020; GEO lists a second PubMed id (33846331, not read); GeneICL (arXiv 2610.08694, 2026).
- Metric: the paper reports survival associations (Kaplan-Meier, Cox), no classification metric; GeneICL scores classification by AUROC, AUPRC and balanced accuracy and regression by Pearson, Spearman and R2 side by side (Section 4, "Evaluation protocol"), with no one deciding criterion; so the fallback `roc_auc` (MET-5, MET-8); inputs none.
- Risks for /add-dataset: `Too Small` risk (36 relapses, about 7 per fold, fewer per window; TP-5, TP-9); relapse without a fixed horizon and later surgeries with shorter follow-up (USE-5, SPLIT-9); the death fields are outcomes (LEAK-10); date of birth is an identifier, kept only as age at surgery; fields shifted in a few samples (parse by key, not position); the 19 normal and 4 cell-line samples leave; the normalised count file (LEAK-30); the selection on TabPFN-3's score.
- Priority: gap 0 (medical & healthcare and binary are not thin), use case 0 (no actor named), source + (EBioMedicine with GEO), shape 0 (81 patients, though dated), risk - (no horizon; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE120622: relapse of NSCLC from surgical tumour: relapse of NSCLC from surgical tumour; binary; n=80 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations). Tiny n.
