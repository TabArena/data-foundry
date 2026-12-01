---
unique_name: serum_nmr_chronic_fatigue
name: MTBLS161
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Tiny Data
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '2015'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ebi.ac.uk/metabolights/MTBLS161
- https://github.com/CIMCB/MetabComparisonBinaryML
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: ME/CFS patients against healthy controls from 29 serum NMR metabolites of 59 women; tiny and a pathway study, not a diagnostic.
- Source: Armstrong, McGregor, Lewis, Butt and Gooley (Bio21, University of Melbourne), "Metabolic profiling reveals anomalous energy metabolism and oxidative stress pathways in chronic fatigue syndrome patients", Metabolomics 2015 (doi 10.1007/s11306-015-0816-5); MetaboLights MTBLS161, released 8 June 2015. As published: 34 women with ME/CFS (Canadian consensus criteria) and 25 controls after excluding males and people over 60, 1D 1H-NMR at 800 MHz, 29 serum metabolites by Chenomx (30 in urine).
- Use case: the paper's aim is mechanism (energy metabolism, oxidative stress), not a diagnostic; a blood test for ME/CFS is our reading, fit approximate. Collection: `Samples: No Time Dimension`, one row per woman, diagnosis made before sampling; type `Experimental Results` (SPLIT-34).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] a new patient of the kind the data contains, [EXP.repeated] one row per participant; open: none for the verdict.
- Siblings and duplicates: `serum_gcms_lung_cancer`, `serum_lcms_postmenopausal_hormone_use`, `serum_nmr_chronic_fatigue`, `urine_lcms_sex_sacurine`, `urine_nmr_gastric_cancer` and `saliva_gcms_periodontal_debridement` are the same ten-dataset collection (Mendez et al. 2019); `prism_stool_metabolomics_cd_vs_uc` another metabolomics case-control table. No draft PR holds any of them. External collections: TabBioMed (item 43, tasks #46 to #53), the CIMCB notebooks. The same MetaboLights study also holds urine for the same women (not a second row set here).
- Better data: none found (no search beyond the paper's list).
- Papers and pages: Armstrong et al. 2015; Mendez et al. 2019; TabBioMed task #48 (5-fold outer CV, ROC-AUC).
- Metric: Mendez et al. 2019 compare the algorithms by the AUC of the ROC curve ("For binary classification the best performance indicator is the receiver operator characteristic (ROC) curve", reduced to AUCtrain and AUCtest), on a stratified 2:1 train/test split with 5-fold cross-validation x 10 Monte Carlo repartitions for the hyperparameters and 100 bootstrap resamples; R2 and Q2 only tune hyperparameters. TabBioMed also scores ROC-AUC. Deliberate (the paper's one performance indicator, MET-5); inputs none (MET-1, MET-6).
- Risks for /add-dataset: `Too Small` (TP-5): 59 rows, 25 controls, 5 per fold; 29 features of which many are correlated metabolites.
- Priority: gap 0, use case 0 (a mechanism study), source + (a paper, MetaboLights), shape - (59 rows): 1.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- MTBLS161: binary; 59 x 29; domain Metabolomics. A serum 1H-NMR dataset consisting of 29 named metabolites. We compare ME/CFS (Class=1) vs. HC (Class=0) using the serum dataset; access: open; the paper's use: TabBioMed task #48: 5-fold outer CV (paper default for n <= 500); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: 59 samples x 29 metabolites; tiny n.
