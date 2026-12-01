---
unique_name: gse3143_breast_cancer_gene_expression
name: gse3143
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Too Small
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Lost'
- 'Target: Varying Delay'
- Clinical Study
- Tiny Data
- Many features
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Other
year: '2006'
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cran.r-project.org/package=survJamda.data
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE3143
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survJamda.data/man/gse3143pheno.html
- https://doi.org/10.1038/nature04296
- https://doi.org/10.1371/journal.pone.0007431
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 158 breast tumours of the Duke series GSE3143 (Bild et al. 2006) on Affymetrix HG-U95Av2 with an ER level and overall survival, repackaged for a merging study; real, but tiny, one clinical column, and SCAN-B holds the task on 3,273 patients.
- Source: Bild, Yao, Chang et al. (Duke), "Oncogenic pathway signatures in human cancers as a guide to targeted therapies", Nature 439:353-357 (2006); GEO GSE3143 "Breast Cancer Dataset" (public 2005-11-07, 158 samples, GPL8300, PMID 16273092). The tabular copy is `gse3143` and `gse3143pheno` in survJamda.data: the phenotype table has "158 observations on the following 4 variables" (TTBNO, ERlev, Status 0 = alive / 1 = dead, Survival_Time in months); expression on the HG-U95Av2 genes (Dening et al.: P = 8,491 after filters). From Yasrebi, Sperisen, Praz and Bucher, "Can survival prediction be improved by merging gene expression data sets?", PLoS ONE 4(10):e7431 (2009), doi 10.1371/journal.pone.0007431, which merged eight breast cancer series (GSE1456, GSE1992, GSE2034, GSE2990, GSE3143, GSE4335, GSE4922 and the van de Vijver set, 1,324 samples on cDNA, Agilent and Affymetrix arrays). Dening et al. count 68% censored.
- Use case: at diagnosis the oncologist estimates the patient's survival from the tumour's expression and ER level (genomic risk scores for adjuvant therapy); our reading, the source built pathway signatures, so fit approximate. Collection `Samples: Over Time`, `Time: Lost`, `Target: Varying Delay`; one row per tumour; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per patient ships) → Order and windows step: ORDER.order no (the order is lost) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's reason, open) → otherwise FORCED.groups no key → L-FORCED.random; open: FORCED.reason, and the deaths per test fold under a fixed horizon (TP-5).
- Siblings and duplicates: `gse1992_breast_cancer_gene_expression` and `gse4335_breast_cancer_gene_expression` (this run, the other survJamda.data series); other breast expression cohorts of this run (`vant_veer_breast_cancer_gene_expression`, `nki_70_gene_breast_cancer`, `dutch_breast_cancer_gene_expression_dbcd`). No other GSE3143 record (grep on GSE3143, Bild). External collections: SurvSet, survJamda.data.
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96058 (SCAN-B, Brueffer et al. 2018, Lund University; 3,273 Swedish breast cancer patients, 3,409 RNA-seq samples, with age, tumour size, nodes, ER, PgR, HER2, Ki67, grade, treatment and `overall survival days`/`event` in the series matrix, previewed) against the 100-160 patients here: the same task (survival after primary breast cancer from the tumour's expression and clinical status at diagnosis), about 20 times the patients and two decades newer; already proposed as better data on `gse81538_breast_ki67`, so the main session may hold its record already. Existing records of the task: `tcga_brca_2y_survival_omics` (`TBD -> 2nd Tier`, about 950 TCGA patients), `metabric_breast_cancer_clinical` (`TBD -> Yes`, the METABRIC clinical table; its expression is on cBioPortal).
- Papers and pages: https://rdrr.io/cran/survJamda.data/man/gse3143pheno.html; Bild et al. 2006; Yasrebi et al. 2009; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: Yasrebi et al. 2009 score "time dependent Receiver-Operator Characteristic Area Under the Curve (ROC-AUC)" at the maximum time point, follow-up limited to 10 years, and a hazard ratio: the paper's main measure, close to `roc_auc` on a fixed-horizon target (MET-5); Dening et al. score Antolini's C-index, IBS, MAE-PO and X-CAL, several measures (MET-5); so `roc_auc` on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: about 50 deaths in 158 tumours, fewer before a horizon (`Too Small`, TP-5); one clinical column beside thousands of probes (`Many features`); Status and Survival_Time are the outcome (LEAK-10); a 1990s-2000s microarray cohort (`Outdated`, SEL-18, a note).
- Priority: gap 0, use case 0 (our reading), source + (a Nature paper, GEO, the documented package), shape - (158 tumours, one clinical input), risk - (Too Small likely; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- gse3143: survival (right-censored time-to-event); paper N=158, P=8491 after one-hot/filters, 68% censored; domain Omics; original: survJamda.data::gse3143, GEO GSE3143 breast cancer microarray (Yasrebi et al. 2009 merge study); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n gene expression; tiny n.
