---
unique_name: urine_lcms_sex_sacurine
name: MTBLS404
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
- https://www.ebi.ac.uk/metabolights/MTBLS404
- https://github.com/CIMCB/MetabComparisonBinaryML
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: the sex of 184 adults from 120 urine LC-MS metabolites (the Sacurine cohort); a documented teaching dataset, but the label is a known attribute with no decision to support.
- Source: Thevenot, Roux, Xu, Ezan and Junot (CEA Saclay), "Analysis of the human adult urinary metabolome variations with age, body mass index and gender", J Proteome Res 2015 (doi 10.1021/acs.jproteome.5b00354); MetaboLights MTBLS404, released 20 January 2017. As published: 183 or 184 adults (employees of the CEA centre), untargeted UHPLC-LTQ-Orbitrap negative mode, nine weeks of collection and two analytical batches; the Sacurine variables are age, BMI and gender plus the metabolite intensities (120 named after filtering).
- Use case: none (sex is recorded at recruitment; the paper tests which metabolites differ); fit none by the source, a forensic or quality-control reading is ours (USE-1). Collection: `Samples: No Time Dimension` (collected over nine weeks, no date per row released); type `Experimental Results` (SPLIT-34).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] a new patient of the kind the data contains, [EXP.repeated] one row per participant; open: the two analytical batches and nine collection weeks as a group key.
- Siblings and duplicates: `serum_gcms_lung_cancer`, `serum_lcms_postmenopausal_hormone_use`, `serum_nmr_chronic_fatigue`, `urine_lcms_sex_sacurine`, `urine_nmr_gastric_cancer` and `saliva_gcms_periodontal_debridement` are the same ten-dataset collection (Mendez et al. 2019); `prism_stool_metabolomics_cd_vs_uc` another metabolomics case-control table. No draft PR holds any of them. External collections: TabBioMed (item 43, tasks #46 to #53), the CIMCB notebooks. The same cohort is a classic teaching set (R package ropls "sacurine"); no record of it here.
- Better data: none found.
- Papers and pages: Thevenot et al. 2015; Mendez et al. 2019; TabBioMed task #51 (5-fold outer CV, ROC-AUC).
- Metric: Mendez et al. 2019 compare the algorithms by the AUC of the ROC curve ("For binary classification the best performance indicator is the receiver operator characteristic (ROC) curve", reduced to AUCtrain and AUCtest), on a stratified 2:1 train/test split with 5-fold cross-validation x 10 Monte Carlo repartitions for the hyperparameters and 100 bootstrap resamples; R2 and Q2 only tune hyperparameters. TabBioMed also scores ROC-AUC. Deliberate (the paper's one performance indicator, MET-5); inputs none (MET-1, MET-6).
- Risks for /add-dataset: a convenience label (SEL-3, USE-1), likely near-saturated by a handful of steroid sulfate peaks (a `Trivial` probe, TP-4); 184 rows, 83 of the minority class, 16 per fold; the cohort is one site.
- Priority: gap 0, use case 0, source + (a paper, MetaboLights), shape - (184 rows), risk - (no decision, likely trivial): 1.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- MTBLS404: binary; 184 x 120; domain Metabolomics. A urine LC-MS dataset consisting of 120 named metabolites. We compare males (Class=1) and females (Class=0); access: open; the paper's use: TabBioMed task #51: 5-fold outer CV (paper default for n <= 500); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: Sacurine cohort, 184 samples x 120 metabolites; sex as target (a convenience label).
