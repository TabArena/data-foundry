---
unique_name: nhanes_hypertension_lifestyle
name: NHANES 2017-March 2020 pre-pandemic (hypertension phenotype)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- Survey
collections:
- https://arxiv.org/abs/2611.19302
original_source: GOV Website
collection_period: Jan 2017 - Mar 2020
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2017-2020
- '# paper code (MIT): builds the table from the NHANES modules'
- https://github.com/urielbenymon/nhanes-lifestyle-hypertension
- https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2017/DataFiles/P_BPXO.htm
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: hypertension status of about 8,000 NHANES adults from demographic, anthropometric and lifestyle answers, a real public survey with a documented construction, but the paper's primary label counts people already on antihypertensive drugs (a known diagnosis, SEL-7), and the measured blood pressure it predicts is itself the cheap screening test, so the decision the prediction serves is thin.
- Source: CDC/NCHS continuous NHANES, the 2017-March 2020 pre-pandemic public-use files (P_ prefix: P_DEMO, P_BPXO oscillometric blood pressure, P_BPQ, P_BMX, P_PAQ, P_ALQ, P_SMQ, P_SLQ; joined on `SEQN`), which merge the 2017-2018 cycle with the part of 2019-2020 collected before the pandemic stopped field work. The task as published: Benymon U, "Does Lifestyle Information Improve Hypertension Prediction? A Leakage-Controlled Evaluation on NHANES", arXiv 2611.19302 (14 Nov 2026), code at github.com/urielbenymon/nhanes-lifestyle-hypertension (MIT, builds the table from the modules). Section 2: "Of 15,560 initial participants, 8,965 met this criterion [adults 18+ interviewed and examined], and 8,024 additionally had a valid oscillometric blood pressure reading"; primary label Phenotype B, "positive if measured blood pressure meets this threshold [130/80, averaged over up to three readings] or the participant reports currently taking antihypertensive medication (4,311/8,024, 53.7%)", of which "903 ... have normal measured blood pressure"; Phenotype A, measured only, 3,408/8,024 (42.5%); Phenotype C adds a self-reported diagnosis (4,555). Baseline features: age, sex, race/ethnicity, education, income-to-poverty ratio, weight, height, BMI, waist (Appendix A); the lifestyle arm adds 11 predictors derived from 26 activity, alcohol, smoking and sleep items.
- Use case: the paper's framing is "identifying who is at risk from readily available information" (Introduction), i.e. a screening programme choosing whom to examine; fit approximate: a cuff reading is cheaper than the interview, so the prediction replaces the measurement rather than preceding a decision; a cleaner framing is undiagnosed hypertension (adults never told and not on medication, label the measured 130/80, as `nhanes_undiagnosed_diabetes` built for HbA1c) or incident hypertension in a cohort, neither of which this paper ships. Collection `Samples: Over Time`, `Time: Dated` by survey cycle across NHANES releases (inside this merged release no round is marked and the exam month is published only as a six-month half, so the release alone holds no usable order); the target is read at the same exam as the anthropometrics; respondents do not recur across cycles; type `Survey` (SPLIT-34).
- Split: leaf L-ORDER.windows (Temporal · windows on the survey cycle) when built over the NHANES cycles, because [SUR.meets] the surveyed population at a later round and [ORDER.order] yes (the cycle is recorded per release) with about eleven cycles 1999-2023 for [ORDER.windows]; open: on the 2017-March 2020 release alone there is one round, so the walk ends in the Forced step (no order inside the release); whether the blood-pressure protocol change (auscultatory BPX up to 2017-2018, oscillometric BPXO from 2017 on) allows pooling cycles; the paper's one stratified 90/10 split is a habit (SPLIT-5).
- Siblings and duplicates: `hypertension` (TableShift's BRFSS hypertension, `No`, Duplicate) is another source; `hrsa_uds_hypertension_control` (`TBD -> 2nd Tier`) is a health-centre rate, another task; the NHANES siblings `nhanes_undiagnosed_diabetes` (no verdict, CC 2026-10-15 asked for it), `nhanes_ckd_screening` (`TBD -> Yes`, priority 3), `nhanes_cvd_mortality` and the other NHANES records predict other targets from the same survey (PROV-7); none has hypertension as its target (grep "hypertension", "blood pressure", "BPXO" over the records and the draft-PR records, 2026-12-01). External collections: none found.
- Better data: no other source found (a web search for public incident-hypertension or hypertension-screening data, 2026-12-01: the Korean NHIS-NSC and Japanese JMDC cohorts of a 2024 JMIR study are by application, CHARLS by registration and without an incident-hypertension release); the origin itself holds the same task for every NHANES cycle 1999-2023 (tens of thousands of adults instead of 8,024), the version to build from rather than another record (PROV-6, PROV-8).
- Papers and pages: the NHANES 2017-March 2020 page (https://wwwn.cdc.gov/nchs/nhanes/continuousnhanes/default.aspx?Cycle=2017-2020) and its module documentation; Benymon 2026 (above); Whelton et al. 2018 (the ACC/AHA 130/80 threshold); cross-sectional NHANES hypertension models in the literature (e.g. a CatBoost AUC of 0.804, PMC12622732), not read.
- Metric: ROC-AUC, the paper's selection and headline criterion ("Hyperparameters were selected via 5-fold stratified cross-validation ... scored by ROC-AUC"; "ROC-AUC and PR-AUC are reported", Section 2), deliberate for this paper (MET-5); `roc_auc`; inputs none (the survey weights ship but the paper uses none).
- Risks for /add-dataset: the target (SEL-7, USE-2): Phenotype B and C include a known diagnosis (medication, self-report), so the task should be re-targeted to measured blood pressure among the undiagnosed and untreated, or the medication users dropped; blood pressure readings and BPQ answers leave the features (LEAK-10); several modules to join per cycle and a protocol change in the BP exam (BPX to BPXO); skip-pattern answers become structural zeros the paper derives (keep the raw items or document the derivation, CLEAN); survey weights not used for scoring (a note).
- Priority: gap 0 (medical, binary and temporal are not thin), use case 0 (the paper names a screening aim, not an actor whose decision the prediction serves), source + (NCHS documentation and a paper with code), shape + (8,024 adults with mixed features, more over the cycles), risk - (a label that includes a known diagnosis; a constructed target).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 37: "Does Lifestyle Information Improve Hypertension Prediction? A Leakage-Controlled Evaluation on NHANES" (https://arxiv.org/abs/2611.19302).
- NHANES 2017-March 2020 pre-pandemic (hypertension phenotype): binary: hypertension (Phenotype B: measured >=130/80 averaged over up to 3 oscillometric readings, or on antihypertensive medication; 53.7% positive; Phenotype A measured only, 42.5%) from demographic/SES + anthropometric predictors, optionally + 11 lifestyle predictors (activity, alcohol, smoking, sleep); 8,024 adults; access: open (CDC NCHS public-use files); the paper's use: One stratified 90/10 split (7,221 / 803), 5-fold CV tuning; held-out ROC-AUC about 0.80-0.81 for the baseline arm; lifestyle block adds no detectable AUC; remarks: Derived table the paper builds by joining NHANES modules (demographics, BPX/BPXO, BPQ, body measures, PAQ, ALQ, SMQ, SLQ); survey weights ignored. Label partly from medication use (a known diagnosis), so the use case is screening. Related records only: hypertension (TableShift BRFSS hypertension; 'No', Duplicate), hrsa_uds_hypertension_control (TBD -> 2nd Tier), and the other NHANES records (e.g. nhanes_ckd_screening, nhanes_cvd_mortality: TBD -> Yes; nhanes_undiagnosed_diabetes).
