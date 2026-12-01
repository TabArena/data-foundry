---
unique_name: gse4335_breast_cancer_gene_expression
name: gse4335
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
year: '2003'
domain: medical & healthcare
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://cran.r-project.org/package=survJamda.data
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE4335
- https://github.com/ErikinBC/SurvSet
- https://rdrr.io/cran/survJamda.data/man/gse4335pheno.html
- https://doi.org/10.1073/pnas.0932692100
- https://doi.org/10.1371/journal.pone.0007431
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the 115 Norway/Stanford breast tumours of Sørlie et al. 2003 (GEO GSE4335, cDNA arrays) with clinical columns and survival, repackaged for a merging study; real, but tiny, the same tumours as `norway_stanford_breast_cancer_gene_expression` (a duplicate pair, PROV-4), and SCAN-B holds the task on 3,273 patients.
- Source: Sørlie, Tibshirani, Parker et al., "Repeated observation of breast tumor subtypes in independent gene expression data sets", PNAS 100(14):8418-8423 (2003); GEO GSE4335 "Norway/Stanford Breast Tumors" (public 2006-03-07, 122 samples: "A total of 115 malignant breast tumors and 7 benign tissues", seven Stanford cDNA platforms, PMID 12829800). The tabular copy is `gse4335` and `gse4335pheno` in survJamda.data: the phenotype table has "115 observations on the following 17 variables", from the Stanford supplement (SupplTable2.xls); expression after filters P = 12,769 (Dening et al.). From Yasrebi, Sperisen, Praz and Bucher, "Can survival prediction be improved by merging gene expression data sets?", PLoS ONE 4(10):e7431 (2009), doi 10.1371/journal.pone.0007431, which merged eight breast cancer series (GSE1456, GSE1992, GSE2034, GSE2990, GSE3143, GSE4335, GSE4922 and the van de Vijver set, 1,324 samples on cDNA, Agilent and Affymetrix arrays). Dening et al. count 66% censored.
- Use case: at diagnosis the oncologist estimates the patient's survival from expression and clinical status; our reading, the source studies subtypes, fit approximate. Collection `Samples: Over Time` (tumours of several Norwegian and US cohorts), `Time: Lost`, `Target: Varying Delay`; one row per tumour; type `Clinical Study`.
- Split: CLI.meets "later patients at the same clinic" → CLI.dated no (no date per patient ships) → Order and windows step: ORDER.order no (the order is lost) → Forced step: FORCED.test nothing measurable → FORCED.reason (a person's reason, open) → otherwise FORCED.groups no key → L-FORCED.random; open: FORCED.reason, whether the source cohorts (the Norwegian doxorubicin and tamoxifen series, the Stanford series) are groups, and the deaths per test fold (TP-5).
- Siblings and duplicates: `norway_stanford_breast_cancer_gene_expression` (this run, unscreened when read): "NSBCD ... Sørlie et al. 2003 PNAS, via C. Reddy", N = 115, P = 549, the same 115 tumours with the intrinsic gene subset; one of the two should be `Duplicate` (PROV-4), and this one holds the full gene set and the clinical columns (SurvSet: gse4335 n = 115 with 6 factors and 12,795 numeric, NSBCD n = 115 with 549 numeric); `gse1992_breast_cancer_gene_expression`, `gse3143_breast_cancer_gene_expression` (this run, other series). External collections: SurvSet (both copies), survJamda.data.
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96058 (SCAN-B, Brueffer et al. 2018, Lund University; 3,273 Swedish breast cancer patients, 3,409 RNA-seq samples, with age, tumour size, nodes, ER, PgR, HER2, Ki67, grade, treatment and `overall survival days`/`event` in the series matrix, previewed) against the 100-160 patients here: the same task (survival after primary breast cancer from the tumour's expression and clinical status at diagnosis), about 20 times the patients and two decades newer; already proposed as better data on `gse81538_breast_ki67`, so the main session may hold its record already. Existing records of the task: `tcga_brca_2y_survival_omics` (`TBD -> 2nd Tier`, about 950 TCGA patients), `metabric_breast_cancer_clinical` (`TBD -> Yes`, the METABRIC clinical table; its expression is on cBioPortal).
- Papers and pages: https://rdrr.io/cran/survJamda.data/man/gse4335pheno.html; Sørlie et al. 2003; Yasrebi et al. 2009; SurvSet; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42), SurvSet tier 1.
- Metric: Yasrebi et al. 2009 score "time dependent Receiver-Operator Characteristic Area Under the Curve (ROC-AUC)" at the maximum time point, follow-up limited to 10 years, and a hazard ratio: the paper's main measure, close to `roc_auc` on a fixed-horizon target (MET-5); Dening et al. score Antolini's C-index, IBS, MAE-PO and X-CAL, several measures (MET-5); so `roc_auc` on death within a fixed horizon (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the duplicate with `norway_stanford_breast_cancer_gene_expression` (PROV-4); about 39 deaths in 115 tumours (`Too Small`, TP-5); thousands of probes from seven cDNA platforms; the 17 phenotype columns not read one by one (treatment and subtype columns to check, USE-4, SEL-4); survival columns are the outcome (LEAK-10); `Outdated` (SEL-18, a note).
- Priority: gap 0, use case 0 (our reading), source + (PNAS, GEO, the documented package), shape - (115 tumours), risk - (Too Small likely; duplicate pair; better data found).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- gse4335: survival (right-censored time-to-event); paper N=113, P=12769 after one-hot/filters, 66% censored; domain Omics; original: survJamda.data::gse4335, GEO GSE4335 breast cancer microarray (Yasrebi et al. 2009 merge study); access: open; the paper's use: SurvSet (tier 1); 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: p >> n gene expression; tiny n.
