---
unique_name: gse1992_breast_cancer_gene_expression
name: gse1992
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
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE1992
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survJamda.data/man/gse1992pheno.html
- https://doi.org/10.1186/1471-2164-7-96
- https://doi.org/10.1371/journal.pone.0007431
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 124 breast tumours of the UNC series GSE1992 (Hu et al. 2006) with 15,528 genes on Agilent arrays, five clinical columns and relapse-free and overall survival, repackaged for a merging study; a real cohort, but tiny for a fixed-horizon survival label, p >> n, and SCAN-B holds the task on 3,273 patients.
- Source: Hu, Fan, Oh et al. (UNC), "The molecular portraits of breast tumors are conserved across microarray platforms", BMC Genomics 7:96 (2006); GEO GSE1992 (public 2005-12-08, 170 samples on three Agilent/UNC platforms GPL885, GPL887, GPL1390, PMID 16643655). The tabular copy is `gse1992` and `gse1992pheno` in the R package survJamda.data (Yasrebi, v1.0.2; archived on CRAN 2024-03-24): expression "124 observations on the 15528 numeric variables" (probes mapped to genes via CleanEx, September 2007), and a phenotype table of 124 rows x 24 variables taken from the UNC supplement (Age, ER, Node status, Grade, Size in four bands, RFS event and months, OS event and months, the SSP and Hoadley subtype calls, array ids). Two tables joined by array. From Yasrebi, Sperisen, Praz and Bucher, "Can survival prediction be improved by merging gene expression data sets?", PLoS ONE 4(10):e7431 (2009), doi 10.1371/journal.pone.0007431, which merged eight breast cancer series (GSE1456, GSE1992, GSE2034, GSE2990, GSE3143, GSE4335, GSE4922 and the van de Vijver set, 1,324 samples on cDNA, Agilent and Affymetrix arrays). Dening et al. count 72% censored.
- Use case: at diagnosis the oncologist estimates the patient's risk of death or relapse from the tumour's expression profile and clinical status, to decide on adjuvant therapy (the use of genomic risk scores); our reading, the sources study subtypes and signature merging, so fit approximate. Collection `Samples: Over Time` (tumours collected over years by several UNC studies), `Time: Lost` (no dates ship), `Target: Varying Delay` (follow-up to death, relapse or last contact); one row per tumour; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per patient ships) → Order and windows step: ORDER.order no (the order is lost) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's reason, open) → otherwise FORCED.groups no key → L-FORCED.random; open: FORCED.reason, whether the three array platforms are a group (a batch effect that a random split hides), and the events per test fold under a fixed horizon (TP-5).
- Siblings and duplicates: `gse3143_breast_cancer_gene_expression` and `gse4335_breast_cancer_gene_expression` (this run, the other two series of survJamda.data, other patients); `gse10893_breast_cancer_subtype` (`No`, SEL-4: UNC samples labelled by PAM50; the pheno file cites the later UNC papers, so some arrays may reappear there, not checked); `norway_stanford_breast_cancer_gene_expression`, `vant_veer_breast_cancer_gene_expression`, `nki_70_gene_breast_cancer`, `dutch_breast_cancer_gene_expression_dbcd` (this run, other cohorts). External collections: SurvSet (Drysdale 2022, arXiv 2203.03094), survJamda.data.
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96058 (SCAN-B, Brueffer et al. 2018, Lund University; 3,273 Swedish breast cancer patients, 3,409 RNA-seq samples, with age, tumour size, nodes, ER, PgR, HER2, Ki67, grade, treatment and `overall survival days`/`event` in the series matrix, previewed) against the 100-160 patients here: the same task (survival after primary breast cancer from the tumour's expression and clinical status at diagnosis), about 20 times the patients and two decades newer; already proposed as better data on `gse81538_breast_ki67`, so the main session may hold its record already. Existing records of the task: `tcga_brca_2y_survival_omics` (`TBD -> 2nd Tier`, about 950 TCGA patients), `metabric_breast_cancer_clinical` (`TBD -> Yes`, the METABRIC clinical table; its expression is on cBioPortal).
- Papers and pages: https://rdrr.io/cran/survJamda.data/man/gse1992pheno.html; Hu et al. 2006; Yasrebi et al. 2009; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: Yasrebi et al. 2009 score "time dependent Receiver-Operator Characteristic Area Under the Curve (ROC-AUC)" at the maximum time point, follow-up limited to 10 years, and a hazard ratio: the paper's main measure, close to `roc_auc` on a fixed-horizon target (MET-5); Dening et al. score Antolini's C-index, IBS, MAE-PO and X-CAL, several measures (MET-5); so `roc_auc` on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: about 35 deaths (72% censored of 124), fewer before a 5-year horizon (`Too Small`, TP-5); 15,528 genes on 124 rows (`Many features`); the SSP and Hoadley subtype columns are expression-derived calls (SEL-4 as targets; as inputs a recomputation of the same profile); RFS and OS columns are the outcome (LEAK-10); arrays from three platforms and nine papers; a 2000s microarray cohort (`Outdated`, SEL-18, a note).
- Priority: gap 0 (medical, binary are not thin), use case 0 (our reading), source + (a paper, GEO and the documented package), shape - (124 tumours), risk - (Too Small likely; better data found for the task).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- gse1992: survival (right-censored time-to-event); paper N=123, P=15500 after one-hot/filters, 72% censored; domain Omics; original: survJamda.data::gse1992, GEO GSE1992 breast cancer microarray (Yasrebi et al. 2009 merge study); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n gene expression; tiny n.
