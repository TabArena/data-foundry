---
unique_name: gse81538_breast_ki67
name: 'GSE81538: Ki67 proliferation index from breast cancer (SCAN-B)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Many features
- 'Samples: Over Time'
- 'Time: Lost'
- Clinical Study
collections:
- https://arxiv.org/abs/2610.08694
original_source: Other
year: '2018'
domain: medical & healthcare
problem_type: Regression
source_links:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81538
- https://doi.org/10.1200/PO.17.00135
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: tumour RNA-seq of 405 primary breast cancers of the Swedish SCAN-B study with a three-pathologist consensus Ki67 index, the training cohort of RNA-seq classifiers meant to stand in for the routine biomarkers; the label is read from the same tumour, and SCAN-B's 3,273-patient cohort holds a routine Ki67 status.
- Source: Brueffer, Vallon-Christersson, ..., Saal, "Clinical Value of RNA Sequencing-Based Classifiers for Prediction of the Five Conventional Breast Cancer Biomarkers: A Report From the Population-Based Multicenter Sweden Cancerome Analysis Network-Breast Initiative", JCO Precis Oncol 2018 (doi 10.1200/PO.17.00135, PMID 32913985); GEO GSE81538 (SubSeries of GSE81540), public 2018-03-12, gene and transcript FPKM files; raw reads withheld ("Due to the patient consent, Swedish law ..."). As published (series matrix): 405 tumours with each pathologist's readings and the consensus for ER, PgR, HER2 (IHC and SISH), Ki67 (`ki67 consensus`, 15 distinct percentages) and NHG, and the PAM50 subtype. GeneICL n = 405 (Ki67 as regression).
- Use case: the source's own: a molecular pathology lab reports the five biomarkers that "are used to determine prognosis and treatment" from RNA-seq instead of IHC ("Classification error rates for RNA-seq-based classifiers ... generally were equivalent to conventional histopathology"); the oncologist acts on Ki67 high or low for adjuvant chemotherapy; fit approximate (the source classifies, GeneICL regresses the percentage). Collection: SCAN-B patients enrolled over time, no date per sample (`Samples: Over Time`, `Time: Lost`); the label exists with the tumour (no target tag). Type Clinical Study.
- Split: leaf L-FORCED.random (Random · `ForcedIIDFromTemporal`) because [CLI.meets] is later patients, [CLI.dated] no, [ORDER.order] no order (sample titles T1-T405 not checked as one), [FORCED.test] nothing measurable, [FORCED.reason] and [FORCED.risk] answered no, [FORCED.groups] no repeated unit; open: the SCAN-B hospital of each tumour (not in the matrix).
- Siblings and duplicates: no other GSE81538 or SCAN-B record; breast records `gse10893_breast_cancer_subtype` (`No`, SEL-4, PAM50) and `tcga_brca_2y_survival_omics`; the PAM50 column here is the rejected kind of label (SEL-4) and not the target. External collections: GeneICL (n = 405).
- Better data: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96058 (the same study's validation cohort, 3,273 patients, 3,409 samples): routine clinical `ki67 status` (binary, 1,387 non-missing in the first series matrix) with ER, PgR, HER2, NHG and overall survival, against 405 here with a finer consensus label; a version of the same source (PROV-6), the curator's choice.
- Papers and pages: Brueffer et al. 2018 (GEO summary read); Brueffer 2020 and Dahlgren 2021 use the same data; GeneICL 2026.
- Metric: agreement statistics (kappa) against histopathology for classifiers of each biomarker (GEO summary); for Ki67 as a percentage none, so the fallback `rmse` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: a label read from the same specimen and settled in routine before the profile (USE-1: the use case stands only as a replacement assay; a reviewer may call it a cross-check of a known label); Ki67 as a percentage or as high/low at the Swedish cut-off (USE-5); the other biomarker readings and the PAM50 call must not enter (LEAK-10, SEL-4); the FPKM values are per sample (no LEAK-30), the transformed file to check; GeneICL kept a GEO cohort only if TabPFN-3 reached AUROC > 0.55 or Spearman > 0.1 on it (Appendix A), a selection on a TFM's own result.
- Priority: gap 0, use case 0 (approximate), source + (JCO PO paper, GEO), shape 0 (405 tumours), risk - (better data found, USE-1 doubt).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 21: "GeneICL: A Tabular Foundation Model for Bulk Transcriptomics" (https://arxiv.org/abs/2610.08694).
- GSE81538: Ki67 proliferation index from breast cancer (SCAN-B): Ki67 proliferation index from breast cancer (SCAN-B); regression; n=405 x ~20,021 genes; access: open (GEO); the paper's use: 5-fold CV (stratified; grouped by patient where replicates), AUROC/AUPRC/balanced accuracy (cls) or Pearson/Spearman/R2 (reg); log1p-CPM over 20,021 genes, standardize + 90%-variance PCA per fold; remarks: Bulk RNA-seq/array, n << p (~20k genes); GEO series, table built by the paper (labels from GEO sample annotations).
