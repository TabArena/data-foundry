---
unique_name: urine_nmr_gastric_cancer
name: ST001047
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2016'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?StudyID=ST001047
- https://github.com/CIMCB/MetabComparisonBinaryML
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: urinary 1H-NMR metabolites separating 43 gastric cancer patients from 40 healthy controls (the source's AUC 0.95 with three metabolites); a diagnostic aim and a peer-reviewed source, but 83 rows and the benign-disease group dropped.
- Source: Chan, Mercier, Schiller, Bailey, Robbins, Eurich, Sawyer and Broadhurst (University of Alberta), "1H-NMR urinary metabolomic profiling for diagnosis of gastric cancer", Br J Cancer 114(1):59-62 (2016, doi 10.1038/bjc.2015.414); Metabolomics Workbench ST001047 (submitted 2018-09-03, released 2018-10-10; DOI 10.21228/M8B10B). As published: midstream urine of 43 gastric cancer, 40 benign gastric disease and 40 matched healthy controls (QC samples too), 77 reproducible metabolites in the paper; the Workbench sheet holds 149 peaks, TabBioMed keeps 52 (QC_RSD under 20% and under 10% missing) and drops the benign group.
- Use case: stated in the title: "for diagnosis of gastric cancer", an early-detection urine test; the realistic comparison includes benign gastric disease, which this table drops, so the fit is approximate. Collection: `Samples: No Time Dimension` (biobanked urine at -80 C, no row date), target (biopsy-confirmed diagnosis) known at sampling; type `Experimental Results` (SPLIT-34).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] a new patient of the kind the data contains, [EXP.repeated] one row per participant; open: none for the verdict.
- Siblings and duplicates: `serum_gcms_lung_cancer`, `serum_lcms_postmenopausal_hormone_use`, `serum_nmr_chronic_fatigue`, `urine_lcms_sex_sacurine`, `urine_nmr_gastric_cancer` and `saliva_gcms_periodontal_debridement` are the same ten-dataset collection (Mendez et al. 2019); `prism_stool_metabolomics_cd_vs_uc` another metabolomics case-control table. No draft PR holds any of them. External collections: TabBioMed (item 43, tasks #46 to #53), the CIMCB notebooks.
- Better data: none found.
- Papers and pages: Chan et al. 2016; Mendez et al. 2019 (the table has 149 peaks, 83 samples); TabBioMed task #52 (5 stratified outer folds, 3 inner, ROC-AUC, log1p features).
- Metric: Mendez et al. 2019 compare the algorithms by the AUC of the ROC curve ("For binary classification the best performance indicator is the receiver operator characteristic (ROC) curve", reduced to AUCtrain and AUCtest), on a stratified 2:1 train/test split with 5-fold cross-validation x 10 Monte Carlo repartitions for the hyperparameters and 100 bootstrap resamples; R2 and Q2 only tune hyperparameters. TabBioMed also scores ROC-AUC. Deliberate (the paper's one performance indicator, MET-5); inputs none (MET-1, MET-6). The source's own measure is the AUC of a LASSO model (0.95).
- Risks for /add-dataset: `Too Small` (TP-5): about 8 controls per fold; the three-class design (benign) reduced to two (use case, SEL-3); the feature filter uses QC samples and missingness over all rows if done before the split (CLEAN-7); the 52 or 149 peaks.
- Priority: gap 0, use case + (diagnosis named), source + (BJC, Workbench), shape - (83 rows): 2.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- ST001047: binary; 83 x 52; domain Metabolomics. Urinary NMR classification of gastric cancer (GC=1; 43 samples) versus healthy controls (HE=0; 40 samples). Retain 52 of 149 source features using the CIMCB workflow criteria QC_RSD < 20% and Perc_missing < 10% from the supplied Peak sheet. Benign and quality-control samples are excluded. Feature values are log1p transformed; missing measurements are preserved for training-fitted preprocessing. Th; access: open; the paper's use: TabBioMed task #52: five stratified outer folds and three inner folds are retained; primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: 83 samples x 52 features; tiny n.
