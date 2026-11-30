---
unique_name: international_stroke_trial_outcome
name: 'The International Stroke Trial (IST) database: six-month outcome'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Dated Event Log
original_source: Other
year: '2011'
collection_period: 1991-1996
domain: medical & healthcare
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1186/1745-6215-12-101
- https://doi.org/10.7488/ds/104
- https://datashare.ed.ac.uk/handle/10283/128
- https://doi.org/10.1186/1745-6215-13-24
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: re-screened as a clinical decision correction task, death or dependency at six months with the clinician's stroke classification (Oxfordshire subtype) and conscious level at randomisation as inputs; models beat their category rates by 12-14% log loss on every fold, but these are graded exam findings rather than a decision, and the subtype is built from deficit items that are features too.
- Source: IST-1 corrected file on Edinburgh DataShare (doi 10.7488/ds/104; 19,435 x 112), ODC-By licence (read from DataShare's licence text through an archived copy; DataShare refuses automated access); Sandercock et al., Trials 12:101, 2011 (PMC3104487), correction Trials 13:24, 2012. Variable list: "RDATE Year and month of randomisation (yyyy-mm)", "RCONSC Conscious state at randomisation (F - fully alert, D - drowsy, U - unconscious)", "STYPE Stroke subtype (TACS/PACS/POCS/LACS/OTH=other)", "RVISINF Infarct visible on CT (Y/N)", RDEF1-8 deficits "(Y/N/C=can't assess)", HOSPNUM, OCCODE. Outcome "collected by postal questionnaire mailed directly to the patient", in Italy "by telephone interview of the patient by a trained researcher, blinded to treatment allocation"; 99% follow-up.
- Task as tested (one-off test, 2026-11-30): target dead or dependent at six months (OCCODE 1-2 against 3-4), 150 unknown outcomes left out: 19,285 patients, 12,125 positive. The record keeps four classes (CC 2026-11-02); the correction comparison was run on the binary target only.
- Use case: at admission, after the clinician has classified the stroke and graded consciousness, a model refines the six-month prognosis from the randomisation form, to inform the family and plan rehabilitation (USE-6: the classification and grading are the clinician's, made before the outcome); fit approximate: the assessment is an exam grading, not a treatment decision, and LACS forces fully alert, so subtype and conscious level are partly coded from the feature items; care without thrombolysis (1991-1996). Collection: patients randomised over 1991-1996 with the month recorded; the outcome at a fixed six months; hospitals recur (467 in 36 countries per the earlier block); type `Dated Event Log` (a clinical set whose rows record a date, SPLIT-34).
- Split: leaf L-PLACE.groups (Grouped, `UnseenGroup` on hospital or country) because the use case meets other hospitals (LOG.meets) and the file names many (PLACE.several); open: the same hospitals' later patients (LOG.meets: cases after the data, then windows on RDATE, L-ORDER.windows), and whether small hospitals need pooling by country.
- Siblings and duplicates: `international_stroke_trial` (`No`, `Duplicate`, PROV-6; the binary framing of this file); this run's correction tasks `nhamcs_ed_death_after_triage`, `cbis_ddsm`; `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30). External collections: none found.
- Better data: none open and larger (data scout of 2026-11-30): IST-3 (Edinburgh DataShare, doi:10.7488/ds/1350) needs an application and is smaller (about 3,000 patients, NIHSS at baseline, unverified); HeadSOAR (Dryad) is a small thrombectomy trial; VISTA and the NINDS rt-PA trial need applications.
- Papers and pages: Sandercock et al. 2011 (Table 2); the trial report (Lancet 1997).
- Metric: none set by the source for prognosis, so the fallback (`log_loss` for four classes, `roc_auc` binary; MET-1, MET-8); log loss also against the category rates (TP-4); inputs: HOSPNUM or COUNTRY as the group, which ship.
- Evidence (one-off test, 2026-11-30): a baseline that predicts each subtype x conscious-level category's training-fold rate (12 categories occur) against logistic regression, LightGBM and a random forest, 3 folds x 10 repeats, paired per fold: log loss 12.4-14.4% below, on all 30 folds; ROC AUC 0.81-0.82 against 0.70; within category 0.67-0.85. Conscious level alone as the baseline: 16.2-17.9%.
- Risks for /add-dataset: the subtype is derived from RDEF items that are features, so the "assessment" partly repeats them (say so, or ablate); keep only randomisation variables and drop EXPDD, EXPD6, EXPD14 (model predictions, LEAK-27) and the 14-day and follow-up forms (LEAK-10); the pilot phase (984 patients) lacks RATRIAL and prior aspirin (RASP3); RVISINF is N for patients without CT (check against RCT); two or four classes (CC 2026-11-02 keeps four); dated care (`Outdated` as a note).
- Priority: gap + (multiclass thin, as the record ships four classes), use case 0 (the source names uses, not a decision; the correction framing is the curation's), source + (a Trials data paper with the variable list, open licence), shape + (19,285 patients, mixed types, hospital groups and dates), risk - (assessment built from feature items, dated care).

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: the International Stroke Trial database (19,435 acute-stroke patients randomised 1991-1996, an open data paper) with the six-month outcome in four classes and the variables at randomisation; the four classes are another framing of the trial's primary outcome that `international_stroke_trial` records as a binary target from the same file, and the care is dated.
- Source: Sandercock, Niewada, Członkowska and the IST Collaborative Group, "The International Stroke Trial database", Trials 12:101 (2011, https://doi.org/10.1186/1745-6215-12-101; full text read via Europe PMC, PMC3104487), correction in Trials 13:24 (2012, https://doi.org/10.1186/1745-6215-13-24); data on Edinburgh DataShare (https://doi.org/10.7488/ds/104; the DataShare page answered 403 on 2026-10-31). As published: "19 435 patients with acute stroke, with 99% complete follow-up"; one row per patient with the randomisation variables (HOSPNUM, RDELAY, RCONSC, SEX, AGE, RSLEEP, RATRIAL, RCT, RVISINF, blood pressure, deficits, stroke subtype, the allocated treatments), the 14-day or discharge data, the six-month data, COUNTRY and CNTRYNUM, and three predicted probabilities (EXPDD, EXPD6, EXPD14); target OCCODE "Six month outcome (1-dead/2-dependent/3-not recovered/4-recovered/0 or 9 - missing status".
- Use case: a stroke physician estimates the six-month prognosis at admission to inform the family, plan rehabilitation or select patients for a trial; the data paper offers the data for "planning further trials, for sample size calculations and for novel secondary analyses", no decision; fit approximate ("none of the patients received thrombolytic therapy"); regime grouped by hospital or country (467 hospitals in 36 countries per the run's Assessment), since a model serves new hospitals (SPLIT-3, to decide).
- Siblings and duplicates: `international_stroke_trial` (unscreened, screen_64, from the curator's Zotero collection): the same file with death or dependency at six months (OCCODE 1-2 against 3-4) as target, a framing of the same signal (PROV-6, CLEAN-18), so the curator keeps one record and picks two or four classes; `stroke_prediction` (`No`, SEL-7) and the other stroke records are other data. External collections: none found.
- Better data: no new search; found through the gap scout for multiclass tasks.
- Papers and pages: Sandercock et al. 2011 (Table 2, the variable list); the trial report (IST Collaborative Group, Lancet 1997); the 2012 correction.
- Metric: none found for prognosis (the data paper names uses, not a metric; the trial compared the share dead or dependent between arms), so the fallback `log_loss` for four classes, `roc_auc` for the binary framing (MET-1, MET-8). Inputs: none.
- Risks for /add-dataset: keep only the randomisation variables; the 14-day, discharge, compliance, cause-of-death and follow-up columns are post-outcome and go (LEAK); EXPDD, EXPD6 and EXPD14 are model predictions of the outcome whose fit the variable list does not describe, so they go (LEAK-27 if kept); the allocated treatments are known at randomisation and stay; OCCODE 0 or 9 rows go; take the corrected file (Trials 13:24); the dated care belongs in the fit reason.
- Priority: gap + (multiclass is thin), use case 0 (no source names a decision), source + (a Trials data paper with the variable list), shape + (19,435 patients, mixed types, hospital and country groups), risk - (another framing of the file `international_stroke_trial` records; prediction columns to drop).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for multiclass tasks.
- as published: 19,435 acute stroke patients from 467 hospitals in 36 countries, randomised 1991-1996, 99% follow-up; about 110 variables at randomisation (age, sex, consciousness, deficits, stroke subtype, atrial ...; target: OCCODE, six-month outcome: dead, dependent, not recovered, recovered (0/9 missing); access: open.
- Why: A large trial database published for secondary analyses (CC BY), with a clinical four-class ordinal outcome; drop the 14-day outcome columns and the shipped predicted probabilities of death/dependence (EXPDD, EXPD6, EXPD14), a model output. Dated care (no thrombolysis): name it in the fit
- Adds: A medical multiclass prognosis task with a grouped structure (hospital, country) and mixed categorical and numeric features

**Assessment (AI, 2026-10-31):** cleanup flag of the data-scouting run: the same IST file, a 4-class and a binary framing of one outcome (`international_stroke_trial`; PROV-6). The curator keeps one, or both as distinct tasks.

CC (2026-11-02, Lennart): raised from `nci_aids_antiviral_screen`'s review as the collection's other open
multiclass-against-binary framing (flagged 2026-10-31), now that the NCI screen ships the binary target: "it is fine
and does not matter too much, either priority is fine". No change; the framing stays as the record has it.
