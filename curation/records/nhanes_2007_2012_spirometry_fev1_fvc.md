---
unique_name: nhanes_2007_2012_spirometry_fev1_fvc
name: 'NHANES 2007-2012 spirometry: FEV1 and FVC from sex, age, height and weight (refined dataset of Zavorsky 2024)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Inferred'
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2024'
collection_period: 2007-2012
domain: medical & healthcare
problem_type: Regression
original_data_state: One Table
source_links:
- https://data.mendeley.com/datasets/dwjykg3xww/1
- https://doi.org/10.1016/j.dib.2024.111062
- https://doi.org/10.1016/j.rmed.2024.107836
- https://doi.org/10.17632/dwjykg3xww.1
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_nhanes_2007_2012_spirometry
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2: a real measured target (baseline FEV1 and FVC in litres) for a real clinical use (spirometry reference equations, the predicted value a patient's test is compared with), but only four inputs (sex, age, height, weight), published equations (GLI) that a model may not beat, and two targets that the source fits one by one; the multi-target form follows the `nantucket_sound_sea_duck_aerial_survey_counts` precedent (2nd Tier, one target per dataset).
- Source: G. S. Zavorsky, "A refined spirometry dataset for comparing segmented (piecewise) linear models to that of GAMLSS", Data in Brief 57:111062 (2024), doi 10.1016/j.dib.2024.111062; data on Mendeley Data doi 10.17632/dwjykg3xww.1 (16 Sept 2024, CC BY 4.0; the NCHS data user agreement applies to the underlying NHANES files). As published: one CSV, 16,596 participants aged 6-80 of NHANES 2007-2012 (from 31,451) with grade A or B spirometry, 73 columns (SEQN, sex, race, age, height, weight, BMI, FEV1, FVC, FEV1/FVC, PEF, FEF25-75, and z-scores, limits of normal and classifications derived from the targets). The page does not restrict the sample to healthy never-smokers ("only includes participants who met the minimum technical quality standards for spirometry maneuvers").
- Use case: a pulmonary function lab compares a patient's measured FEV1 and FVC with the value predicted from sex, age and height (and the lower limit of normal) to call a test normal, obstructive or restrictive; fit approximate: reference equations are fitted on healthy never-smokers, this sample is everyone with acceptable spirometry. The source's purpose is methodological ("simpler methods, such as simple linear regression" match GAMLSS). Collection: one exam per participant over three 2-year cycles, the cycle readable only from the SEQN ranges (`Time: Inferred`), the targets measured at the same exam; type `Survey`.
- Split: leaf [L-FILL.random] (Random · `RetrospectiveFillIn`) because [SUR.meets] the equations serve people like the respondents, inside the surveyed population, one row per person; open: whether the curator prefers later respondents (cycle from SEQN, Order and windows step) and whether race enters (GLI-Global 2023 dropped it; the collection drops it).
- Siblings and duplicates: `nhanes_asthma_feno_spirometry` (`No`, SEL-7: the same SPX exam with a past asthma diagnosis as target; a distinct task, PROV-7); `nhanes_dxa_body_fat` and the other NHANES records are other targets on the same survey (PROV-7). No record of this Mendeley file or of the gamlss2 package's `SpirometryUS` (NHANES 2007-2012 spirometry, https://gamlss-dev.github.io/gamlss2/man/SpirometryUS.html), a likely second copy of the same exams. External collections: ScoringBench (multivariate).
- Better data: none found (looked at the NHANES SPX pages 2007-2012, the gamlss2 data, GLI: the GLI-2012 and GLI-Global pooled data are not public; NHANES III 1988-94 spirometry is older and of the same survey). The raw NHANES SPX files are the same exams (a version, PROV-6) with smoking and respiratory history to select a healthy reference sample.
- Papers and pages: Zavorsky 2024, Data in Brief (Sec. 4: "Reference equations for FEV1, FVC, and the FEV1/FVC ratio were developed using three modeling techniques"); Zavorsky 2024, Respiratory Medicine 107836 ("Debunking the GAMLSS myth"); Hankinson et al. 1999 (NHANES III reference equations).
- Metric: none ranked as one criterion; the papers compare the models' fit and the agreement of the lower limits of normal (one of several); fallback `rmse` per target.
- Risks for /add-dataset: TP-4 `Trivial` (GLI or Hankinson equations, not fitted here, may match the best models on four inputs); the healthy subset (smoking, respiratory disease in other NHANES files) changes what the target means; FEV1/FVC and the derived z-scores and classifications must stay out (they are functions of the targets); age stored in quarter-years.
- Priority: gap 0 (medical & healthcare 40), use case + (reference equations, a decision made on every spirometry test), source + (Data in Brief paper, NHANES documentation), shape 0 (16,596 rows but four inputs), risk - (published equations may match the models).

Candidate from the `multitarget_datasets` collection (folder `dataset_nhanes_2007_2012_spirometry`, family `tabular`, source `mendeley:dwjykg3xww.1`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 16596 rows, 4 features, 2 targets (Baseline_FEV1_L, Baseline_FVC_L); licence: CC BY 4.0 (refined dataset, Mendeley Data dwjykg3xww.1); underlying NHANES data: NCHS Data User Agreement applies.
