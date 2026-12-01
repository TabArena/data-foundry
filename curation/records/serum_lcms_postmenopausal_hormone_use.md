---
unique_name: serum_lcms_postmenopausal_hormone_use
name: MTBLS136
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- Many features
collections:
- https://arxiv.org/abs/2611.23779
original_source: Other
year: '? (2018)'
domain: medical & healthcare
problem_type: Binary Classification
source_links:
- https://www.ebi.ac.uk/metabolights/MTBLS136
- https://github.com/CIMCB/MetabComparisonBinaryML
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: separating estrogen plus progestin users from estrogen-only users by serum LC-MS metabolites (668 women) is an exposure check with no decision attached; a real signal is likely (the published regimens differ in 65 metabolites) but the use case is ours.
- Source: MetaboLights MTBLS136, "Serum metabolomic profiles associated with postmenopausal hormone use" (Q Exactive LC-MS), published as Stevens et al., Metabolomics 2018 (the reference Mendez, Reinke and Broadhurst, "A comparative evaluation of the generalised predictive ability of eight machine learning algorithms across ten clinical metabolomics data sets for binary classification", Metabolomics 15:150 (2019, doi 10.1007/s11306-019-1612-4, https://pmc.ncbi.nlm.nih.gov/articles/PMC6856029), with its notebooks https://github.com/CIMCB/MetabComparisonBinaryML give); the paper compared 781 named metabolites in 667 nonusers, 332 estrogen-only and 337 estrogen plus progestin users and found 65 that differ between the two regimens. As published: 668 women (337 E+P, 331 E-only) and 689 peaks in Mendez et al., 915 columns (949 metabolites by the TabBioMed catalogue) in TabBioMed.
- Use case: none in the source (the study is an association study of the metabolome); a lab check of hormone-therapy regimen or adherence is our reading, fit approximate. Collection: `Samples: No Time Dimension` (blood banked, no date per row), the label the participants' reported use, type `Experimental Results` (SPLIT-34).
- Split: leaf L-EXP.random (Random · `Timeless`) because [EXP.meets] a new patient of the kind the data contains, [EXP.repeated] one row per participant; open: the cohort and analytical batch structure (MetaboLights assay files), whether women recur.
- Siblings and duplicates: `serum_gcms_lung_cancer`, `serum_lcms_postmenopausal_hormone_use`, `serum_nmr_chronic_fatigue`, `urine_lcms_sex_sacurine`, `urine_nmr_gastric_cancer` and `saliva_gcms_periodontal_debridement` are the same ten-dataset collection (Mendez et al. 2019); `prism_stool_metabolomics_cd_vs_uc` another metabolomics case-control table. No draft PR holds any of them. External collections: TabBioMed (item 43, tasks #46 to #53), the CIMCB notebooks. Not a duplicate.
- Better data: none found (MetaboLights page was too large to fetch in full; no bigger public table of the same label looked for).
- Papers and pages: Stevens et al. 2018 (not read); Mendez et al. 2019; TabBioMed task #53 (70/15/15 split, ROC-AUC).
- Metric: Mendez et al. 2019 compare the algorithms by the AUC of the ROC curve ("For binary classification the best performance indicator is the receiver operator characteristic (ROC) curve", reduced to AUCtrain and AUCtest), on a stratified 2:1 train/test split with 5-fold cross-validation x 10 Monte Carlo repartitions for the hyperparameters and 100 bootstrap resamples; R2 and Q2 only tune hyperparameters. TabBioMed also scores ROC-AUC. Deliberate (the paper's one performance indicator, MET-5); inputs none (MET-1, MET-6).
- Risks for /add-dataset: no decision for the target (USE-1); peak counts differ between sources (689, 915, 949), so check which table is meant; batch effects between plates (SPLIT-9); the MetaboLights page names no data licence in the part read (EV-4).
- Priority: gap 0, use case 0, source + (MetaboLights, a paper), shape 0 (668 rows, mostly numeric peaks), risk - (no decision, which table).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 43: "TabBioMed: A Large-Scale Benchmark for Biomedical Tabular Learning" (https://arxiv.org/abs/2611.23779).
- MTBLS136: binary; 668 x 915; domain Metabolomics. A serum LC-MS dataset consisting of 949 named metabolites. We compare estrogen plus progestin (E+P; Class=1) vs. estrogen-only (E; Class=0); access: open; the paper's use: TabBioMed task #53: 70/15/15 fixed split or source split (paper default for n > 500; not stated per dataset); primary metric ROC-AUC; 21-23 models default + HPO (per-dataset scores in the repo, not extracted); remarks: 668 samples x 915 metabolites; E+P vs E-only hormone therapy.
