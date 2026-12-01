---
unique_name: copd_chinese_population_snps
name: Chronic Obstructive Pulmonary Disorder (COPD), Kaggle mexwell (from github Physicist91/copd-ml)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
decision_markers:
- Selection Bias
- Class-dependent Recording
tags:
- AI-Filled (Verify)
- Clinical Study
- 'Samples: Over Time'
- 'Time: Lost'
collections:
- https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1
original_source: Github
collection_period: Jan 2017 - Dec 2017
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1186/s12967-020-02312-0
- https://github.com/weilan-yuan/COPD_machine-learning
- https://github.com/Physicist91/copd-ml
- https://www.kaggle.com/datasets/mexwell/chronic-obstructive-pulmonary-disorder-copd
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: a real but tiny case-control table of 633 Chinese adults (COPD by GOLD criteria) with five clinical features and nine SNPs, whose SNPs ship as odds ratios fitted on the paper's training rows and whose recruitment site, shipped as a city air-quality index, nearly gives the class away.
- Source: Ma, Wu, Zhang, ..., Tang, Jia, "Comparison and development of machine learning tools for the prediction of chronic obstructive pulmonary disease in the Chinese population", J Transl Med 18:146 (2020), doi 10.1186/s12967-020-02312-0 (PMC7110698); data in the authors' repository github.com/weilan-yuan/COPD_machine-learning (created 2019-10-08; paper, Methods: "All the input data and sample output folders were uploaded to GitHub"; contents not listed, the API refused unauthenticated calls). The Kaggle page (mexwell, 2024, licence "other") copies github.com/Physicist91/copd-ml (2021, no licence), whose `finalalldata.csv` (preview read 2026-12-01) holds 633 rows x 17 columns: uid, label (COPD 441 / control 192), sex, age, bmi, smoke, location (the city's AQCI, 7 values), nine SNPs (rs10007052, rs8192288, rs20541, rs12922394, rs2910164, rs161976, rs473892, rs159497, rs9296092) and `class` (the paper's train 393 / validate 240).
- Use case: the paper's: identify people at risk of COPD early, before spirometry (Background: "It is necessary to establish a risk model to predict COPD development"); actor a clinician or screening programme, decision whom to refer for lung-function testing; fit approximate (cases are diagnosed patients and controls recruited apart, `Selection Bias`); collection `Samples: Over Time` (recruited January to December 2017, paper, Study population), `Time: Lost` (no date per row), label with the features (diagnosis at recruitment); type `Clinical Study` (seven hospitals' case series, no date per row).
- Split: leaf [L-FORCED.random] (`ForcedIIDFromTemporal`) because [CLI.meets] later patients at the same clinics, [CLI.dated] no date per row, the order lost, and one row per person; open: [CLI.meets] could read another hospital ([L-PLACE.groups] by city), but the paper says "only control subjects and no COPD patients were collected from the Shanghai area; no control subjects were recruited from Jincheng" (Discussion, limitations), so site groups hold one class.
- Siblings and duplicates: none (grep copd, pulmonary: `lung_cancer`, `thoracic_surgery_one_year_survival` are other tasks). External collections: the Zotero paper's healthcare benchmark (medRxiv 2026.11.23.26368797) and the Kaggle copy.
- Better data: none found in a quick look (Kaggle, GitHub, Zenodo for public COPD tables with clinical and genetic features; COPDGene and UK Biobank are controlled access with spirometry, another kind of study; NHANES spirometry years could carry a clinical-only COPD task, not checked).
- Papers and pages: Ma et al. 2020 (the data's paper; six models, XGBoost AU-ROC 0.94 on training, KNN and LR best on validation); the Physicist91 repository README ("location as a surrogate feature" for air quality, the top predictor); the Zotero paper (one of 20 health datasets, full sample).
- Metric: the paper reports AU-ROC, AU-PRC, sensitivity, specificity, accuracy, F1, MCC, PPV and NPV side by side (Abstract, Methods), no single ranked criterion, so the fallback for binary classification (MET-1, MET-5); inputs none.
- Risks for /add-dataset: SNP columns are odds ratios per genotype computed with PLINK on the 393 training rows' labels and mapped to the validation rows, missing genotypes "assigned the average OR value" (Methods, "Model construction in the training set"): a supervised encoding fit on labelled rows (LEAK-27); each OR value maps one to one to a genotype, so recode them as categories and check the means imputed per set; `location` (AQCI per city) stands for the recruitment centre, which carries the class (AQCI 4.63: 61 controls, 0 cases; 7.78: 0 controls, 15 cases; Class-dependent Recording, LEAK-13); controls younger (mean 50.8 against 68.9 years) and fewer smokers (37% against 75%), so age carries much of the signal; `uid` prefixes (copdcase, copdcontrol, BT...) give the label away (drop); `class` is the paper's split, no feature; 633 rows (`Too Small` risk, TP-5).
- Priority: gap 0 (medical, binary: not thin), use case 0 (the paper names early COPD risk screening, but the case-control fit is approximate), source + (a journal paper documents recruitment and genotyping, authors' repository), shape 0 (633 rows, 15 features), risk - (supervised SNP encoding, site confounded with the class). Year: the paper's 2020; the authors' repository dates from 2019-10-08, but when it first held the rows was not checked (PROV-9), so `year` is left empty.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 47: "Tabular Foundation AI Models in Healthcare: A WHO-Inspired Benchmark for Responsible AI and Trustworthiness" (https://www.medrxiv.org/content/10.64898/2026.11.23.26368797v1).
- Chronic Obstructive Pulmonary Disorder (COPD), Kaggle mexwell (from github Physicist91/copd-ml): binary: COPD; 630 rows (paper; natural ratio 192:438), clinical, location/air quality and SNP features; access: open (Kaggle 'other' licence; origin is a paper's supplementary); the paper's use: Full sample; remarks: Original source is the J Transl Med 2020 paper's data; the repo notes location (air quality) as top predictor.
