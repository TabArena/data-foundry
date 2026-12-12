---
unique_name: serum_gcms_lung_cancer
name: ST000369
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
collection_period: 2010-2014
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.metabolomicsworkbench.org/data/DRCCMetadata.php?StudyID=ST000369
- https://github.com/CIMCB/MetabComparisonBinaryML
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: serum GC-MS metabolite profiles of 80 people, lung adenocarcinoma against healthy controls, from a source that states the diagnostic aim; 80 rows make it `Too Small` territory and the verdict needs the task's own folds.
- Source: Fiehn lab (UC Davis West Coast Metabolomics Center), "Investigation of metabolomic blood biomarkers for detection of adenocarcinoma lung cancer (part II)", Metabolomics Workbench ST000369 (project PR000293; released 2016-04-03; DOI 10.21228/M85P57), linked to Fahrmann et al., Cancer Epidemiol Biomarkers Prev 2015. As published: untargeted GC-TOF MS of serum and plasma of the same patients, a training set ADC1 (52 cases, 31 controls) and an independent set ADC2 (43 and 43); the 80-row, 181-peak table (49 cases, 31 controls) is the one Mendez, Reinke and Broadhurst, "A comparative evaluation of the generalised predictive ability of eight machine learning algorithms across ten clinical metabolomics data sets for binary classification", Metabolomics 15:150 (2019, doi 10.1007/s11306-019-1612-4, https://pmc.ncbi.nlm.nih.gov/articles/PMC6856029), with its notebooks https://github.com/CIMCB/MetabComparisonBinaryML use as one of ten datasets.
- Use case: the study's stated aim is "metabolite classifiers that could complement low-dose CT screening": a clinician deciding whom to refer after a blood draw; fit approximate (the source's ADC1/ADC2 sets, a table of 181 peak intensities, no clinical covariates). Collection: `Samples: No Time Dimension` (participants recruited 2010 to 2014 at UC Davis clinics, no per-row date released), target (the diagnosis) known at recruitment, features measured on the banked sample; type `Experimental Results` (banked specimens measured by one laboratory protocol, SPLIT-34).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] a new patient of the kind the data contains, [EXP.repeated] one row per participant; open: whether the ADC1/ADC2 recruitment sets are two batches a model meets in use (then L-PLACE.groups), and which 80 of the 83 ADC1 plus 86 ADC2 serum samples the 80-row table keeps.
- Siblings and duplicates: `serum_gcms_lung_cancer`, `serum_lcms_postmenopausal_hormone_use`, `serum_nmr_chronic_fatigue`, `urine_lcms_sex_sacurine`, `urine_nmr_gastric_cancer` and `saliva_gcms_periodontal_debridement` are the same ten-dataset collection (Mendez et al. 2019); `prism_stool_metabolomics_cd_vs_uc` another metabolomics case-control table. No draft PR holds any of them. External collections: TabBioMed (item 43, tasks #46 to #53), the CIMCB notebooks. Not a duplicate of any (PROV-4).
- Better data: none found (looked at the Workbench page and the ten datasets of Mendez et al.; no larger open lung-cancer serum cohort screened in this quick look).
- Papers and pages: Metabolomics Workbench ST000369; Fahrmann et al. 2015 (named by the study's protocol file; not read); Mendez et al. 2019; TabBioMed (arXiv 2611.23779) task #47 (5-fold outer CV, ROC-AUC).
- Metric: Mendez et al. 2019 compare the algorithms by the AUC of the ROC curve ("For binary classification the best performance indicator is the receiver operator characteristic (ROC) curve", reduced to AUCtrain and AUCtest), on a stratified 2:1 train/test split with 5-fold cross-validation x 10 Monte Carlo repartitions for the hyperparameters and 100 bootstrap resamples; R2 and Q2 only tune hyperparameters. TabBioMed also scores ROC-AUC. Deliberate (the paper's one performance indicator, MET-5); inputs none (MET-1, MET-6).
- Risks for /add-dataset: `Too Small` (TP-5): 80 rows, 31 controls, about 6 of a class per fold in 5-fold CV; serum and plasma of one patient in the same study (keep one, SPLIT-9); the label merges adenocarcinoma and adenosquamous carcinoma in the TabBioMed version, the Workbench page says adenocarcinoma only; no data licence stated on the page (EV-4).
- Priority: gap 0, use case + (aim stated), source + (Workbench, Fiehn lab, peer-reviewed), shape - (80 rows, tiny; risk of `Too Small`).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- ST000369: binary; 80 x 181; domain Metabolomics. A serum GC-MS dataset consisting of 181 named metabolites. We compare lung cancer (adenocarcinoma and adenosquamous carcinoma; Class=1) vs. healthy controls (Class=0); access: open; the paper's use: TabBioMed task #47: 5-fold outer CV (paper default for n <= 500); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: 80 samples x 181 metabolites; tiny n.
