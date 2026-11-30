---
unique_name: nhamcs_ed_death_after_triage
name: NHAMCS ED death after triage
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Survey
original_source: GOV Website
collection_period: 1992-2022
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHAMCS/
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/readme2022.txt
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/doc22-ed-508.pdf
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset and a one-off test on the public files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 2: death in the ED or in hospital after an ED visit, with the triage nurse's immediacy level as an input, on NCHS's national ED survey; unlike `breast_cancer_prediction` (retired as `Trivial`, 2026-11-30), models beat the triage level's own death rates clearly on log loss and rank patients well inside each level.
- Source: NCHS, National Hospital Ambulatory Medical Care Survey, ED public-use files, one per year 1992-2022 (ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHAMCS/; codebook doc22-ed-508.pdf). As published: one row per sampled ED visit, items for triage (IMMEDR, initial vitals, pain scale, reasons for visit, arrival by ambulance, seen in the last 72 hours), work-up and disposition (DIEDED "Died in ED", DOA, ADMITHOS, TRANOTH), and for admitted patients the hospital discharge status (HDSTAT: 1 alive, 2 dead, -7 not admitted, -8 unknown). IMMEDR: "Immediacy with which patient should be seen (Based on PRF Item Triage Level)", 1 immediate to 5 nonurgent, plus -9 blank, -8 unknown, 0 "no triage" reported, 7 ED without nursing triage; imputed in 2009-2011, "Since 2012, this item is NOT imputed" (2022 codebook), 27.8% item nonresponse in 2022. Terms (readme2022.txt): "Use the data in this dataset for statistical reporting and analysis only", no attempt to identify persons or establishments, no linkage; weights "REQUIRED to produce national estimates".
- Task as tested (one-off test, 2026-11-30; 2014-2022, Stata files, IMMEDR, DIEDED, DOA and HDSTAT coded the same in every year): target died in the ED (DIEDED) or in hospital (HDSTAT = 2); 51 dead-on-arrival visits and 917 admitted visits with unknown hospital status left out: 166,977 visits, 634 deaths (237 in the ED, 398 in hospital); adults 130,245, children 36,732.

  | Triage level | Visits | Deaths |
  |---|---|---|
  | 1 immediate | 1,385 | 161 |
  | 2 emergent | 14,779 | 160 |
  | 3 urgent | 56,067 | 77 |
  | 4 semi-urgent | 37,287 | 6 |
  | 5 nonurgent | 6,213 | 4 |
  | none (unknown, blank, no nursing triage) | 51,246 | 226 |

- Use case: once the triage nurse has assigned the level, a model refines the patient's risk of dying from the same triage-time items, to flag patients the level under-calls (a clinical decision correction task; USE-6: the level is the nurse's own estimate, made before the outcome). Published triage models take this outcome against the ESI as reference: Raita et al. 2019 (critical care, ICU admission or in-hospital death, on NHAMCS 2007-2015). Fit approximate: hospital status is abstracted only for patients admitted to this hospital, so 2,943 transfers to another hospital count as alive unchecked, and deaths after an ED discharge are not seen. Collection: visits over 2014-2022, each with its year and month (VYEAR, VMONTH) and arrival time; the outcome arrives at ED disposition or hospital discharge, after a varying stay; hospitals contribute about 100 visits a year each and stay in the sample across years; type `Survey`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the use case predicts for later ED visits (SUR.meets: the population at a later round), the year is recorded (ORDER.order) and nine yearly rounds give three test windows or more (ORDER.windows); open: HOSPCODE ships ("A unique code assigned to all the records from a particular hospital", 1-188 in 2022) but "Hospital codes are randomly assigned each year", so a hospital cannot be followed across years and recurs unseen between training and test years; about 45 deaths per year after the USE-7 drop below (enough per window to check, SPLIT-14); the 2020-2022 pandemic years.
- Siblings and duplicates: `nhamcs_ed_hospitalization` (`TBD -> Yes`, priority 3; same files, hospital admission at triage): a distinct task on a shared source, no duplicate (PROV-7); `mimic_iv_ed_triage` (`TBD -> Yes`, priority 4; one Boston hospital, credentialed access); `curial_covid_ed_triage`, `crash2_trauma_early_death` (other emergency tasks); `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30): the precedent for an expert's read as input, where no model beat the read's category rates on log loss. External collections: none found.
- Better data: `mimic_iv_ed_triage` (MIMIC-IV-ED, PhysioNet, credentialed; about 425k ED stays of one Boston hospital, 2011-2019, ESI acuity and triage vitals): MIMIC-IV's date of death comes from the state death registry, so deaths after an ED discharge are seen (to check whether ED-only patients are linked); and `danish_ed_triage_30day_mortality` (Kristensen and Iversen, Dryad doi:10.5061/dryad.m2bq5, 2017; 5,371 and 5,738 ED patients of Nordsjælland University Hospital with a full triage blood panel, 2009-10 and 2013, 518 deaths; triage (HAPT, then DEPT; fast-track patients excluded) and eight blood tests): 30-day death from the Civil Registration System for every patient, discharged ones too; the source reports ROC AUC 0.63 for triage alone and 0.91 with the blood tests, age and sex (2013); smaller and older. Found by the data scout of 2026-11-30.
- Papers and pages: Raita, Goto, Faridi, Brown, Camargo, Hasegawa, Crit Care 23:64, 2019 (doi 10.1186/s13054-019-2351-7; abstract): critical care 2.1% of 135,470 adult visits, deep network ROC AUC 0.86 against 0.74 for the ESI reference; 2022 codebook and readme (read 2026-11-30).
- Metric: none set by the source (NCHS publishes estimates, not a prediction task); Raita et al. report the AUC and decision curves, two criteria (MET-5), so the fallback `roc_auc`; log loss also reported, as the measure of whether a model beats the level's rates (TP-4, as on `breast_cancer_prediction`); inputs none (the survey weights ship but are for national estimates, not for scoring).
- Evidence (one-off test, 2026-11-30): a baseline that predicts each triage level's training-fold death rate against logistic regression, LightGBM and a random forest, 3 folds x 5-10 repeats, paired per fold. Log loss 27-31% below the level's rates; ROC AUC 0.95-0.96 against 0.81, on every fold; ROC AUC within level 0.88-0.93 in levels 1-3. 216 deaths had a reason for visit of cardiac arrest (58370) or unconscious on arrival (58400); without those 1,316 visits: 418 deaths, log loss 21-22% below, LightGBM ROC AUC 0.944 against 0.777. These runs kept the visits without a triage level as a level of their own.
- Risks for /add-dataset: visits without a usable triage level (51,246, 226 deaths) lack the input the task corrects and leave the task rows (USE-7): 115,731 visits and 408 deaths remain, 321 of them in levels 1-2, so rerun the comparison on them; keep only triage-time items (drop diagnoses, tests, procedures, medications, providers, waiting and visit times, disposition items; LEAK-10, USE-3); the cardiac-arrest and unconscious reasons for visit are known at triage and stay inputs, but say how much they carry; transfers alive unchecked and deaths after discharge unseen (USE-5, fit approximate); children and adults in one task, or adults only as Raita et al.; hospitals recur across years without a stable code (SPLIT-9); a death-or-ICU target (Raita et al.) would give more events, a separate choice; the terms allow statistical analysis and forbid identification and linkage (no criterion against a benchmark use, EV-4).
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case + (published triage models name the actor and the decision, with the ESI level as reference), source + (NCHS, codebook per year), shape + (166,977 visits over nine years, mixed types, dated rounds), risk - (a third of visits leave under USE-7, few deaths per year, post-triage columns to drop), better data found - (MIMIC-IV-ED and the Danish cohort).

Created 2026-11-30 as a sibling task of `nhamcs_ed_hospitalization` on the same NHAMCS ED public-use files: death in the ED or in hospital, with the triage nurse's immediacy level as an input (a clinical decision correction task).
