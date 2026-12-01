---
unique_name: international_stroke_trial_outcome
name: 'The International Stroke Trial (IST) database: six-month outcome'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Outdated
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
v2_path: datasets/_dev/tabarena-v0pt2/international_stroke_trial_outcome/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: re-screened as a clinical decision correction task, death or dependency at six months with the clinician's stroke classification (Oxfordshire subtype) and conscious level at randomisation as inputs; models beat their category rates by 12-14% log loss on every fold, but these are graded exam findings rather than a decision, and the subtype is built from deficit items that are features too.
- Source: IST-1 corrected file on Edinburgh DataShare (doi 10.7488/ds/104; 19,435 x 112), ODC-By licence (read from DataShare's licence text through an archived copy; DataShare refuses automated access); Sandercock et al., Trials 12:101, 2011 (PMC3104487), correction Trials 13:24, 2012. Variable list: "RDATE Date of randomisation", "RCONSC Conscious state at randomisation (F - fully alert, D - drowsy, U - unconscious)", "STYPE Stroke subtype (TACS/PACS/POCS/LACS/OTH=other)", "RVISINF Infarct visible on CT (Y/N)", RDEF1-8 deficits "(Y/N/C=can't assess)", HOSPNUM, OCCODE. Outcome "collected by postal questionnaire mailed directly to the patient", in Italy "by telephone interview of the patient by a trained researcher, blinded to treatment allocation"; 99% follow-up.
- Task as tested (one-off test, 2026-11-30): target dead or dependent at six months (OCCODE 1-2 against 3-4), 150 unknown outcomes left out: 19,285 patients, 12,125 positive. The record keeps four classes (CC 2026-11-02); the correction comparison was run on the binary target only.
- Use case: at admission, after the clinician has classified the stroke and graded consciousness, a model refines the six-month prognosis from the randomisation form, to inform the family and plan rehabilitation (USE-6: the classification and grading are the clinician's, made before the outcome); fit approximate: the assessment is an exam grading, not a treatment decision, and LACS forces fully alert, so subtype and conscious level are partly coded from the feature items; care without thrombolysis (1991-1996). Collection: patients randomised over 1991-1996 with the month recorded; the outcome at a fixed six months; hospitals recur (466 in the file, 464 with an outcome, in 36 countries); type `Dated Event Log` (a clinical set whose rows record a date, SPLIT-34).
- Split: leaf L-PLACE.groups (Grouped, `UnseenGroup` on hospital or country) because the use case meets other hospitals (LOG.meets) and the file names many (PLACE.several); the same hospitals' later patients are untested, as the tree's rule for a new place and a later time takes the place step; open: whether small hospitals need pooling by country.
- Siblings and duplicates: `international_stroke_trial` (`No`, `Duplicate`, PROV-6; the binary framing of this file); this run's correction tasks `nhamcs_ed_death_after_triage`, `cbis_ddsm`; `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30). External collections: none found.
- Better data: none open and larger (data scout of 2026-11-30): IST-3 (Edinburgh DataShare, doi:10.7488/ds/1350) needs an application and is smaller (about 3,000 patients, NIHSS at baseline, unverified); HeadSOAR (Dryad) is a small thrombectomy trial; VISTA and the NINDS rt-PA trial need applications.
- Papers and pages: Sandercock et al. 2011 (Table 2); the trial report (Lancet 1997).
- Metric: none set by the source for prognosis, so the fallback (`log_loss` for four classes, `roc_auc` binary; MET-1, MET-8); log loss also against the category rates (TP-4); inputs: HOSPNUM or COUNTRY as the group, which ship.
- Evidence (one-off test, 2026-11-30): a baseline that predicts each subtype x conscious-level category's training-fold rate (12 categories occur) against logistic regression, LightGBM and a random forest, 3 folds x 10 repeats, paired per fold: log loss 12.4-14.4% below, on all 30 folds; ROC AUC 0.81-0.82 against 0.70; within category 0.67-0.85. Conscious level alone as the baseline: 16.2-17.9%.
- Risks for /add-dataset: the subtype is derived from RDEF items that are features, so the "assessment" partly repeats them (say so, or ablate); keep only randomisation variables and drop EXPDD, EXPD6, EXPD14 (model predictions, LEAK-27) and the 14-day and follow-up forms (LEAK-10); the pilot phase (984 patients) lacks RATRIAL and prior aspirin (RASP3); RVISINF is N for patients without CT (check against RCT); two or four classes (CC 2026-11-02 keeps four); dated care (`Outdated` as a note).
- Priority: gap + (multiclass thin, as the record ships four classes), use case 0 (the source names uses, not a decision; the correction framing is the curation's), source + (a Trials data paper with the variable list, open licence), shape + (19,285 patients, mixed types, hospital groups and dates), risk - (assessment built from feature items, dated care).

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 3: the International Stroke Trial database (19,435 acute-stroke patients randomised 1991-1996, an open data paper) with the six-month outcome in four classes and the variables at randomisation; the four classes are another framing of the trial's primary outcome that `international_stroke_trial` records as a binary target from the same file, and the care is dated.
- Source: Sandercock, Niewada, Członkowska and the IST Collaborative Group, "The International Stroke Trial database", Trials 12:101 (2011, https://doi.org/10.1186/1745-6215-12-101; full text read via Europe PMC, PMC3104487), correction in Trials 13:24 (2012, https://doi.org/10.1186/1745-6215-13-24); data on Edinburgh DataShare (https://doi.org/10.7488/ds/104; the DataShare page answered 403 on 2026-10-31). As published: "19 435 patients with acute stroke, with 99% complete follow-up"; one row per patient with the randomisation variables (HOSPNUM, RDELAY, RCONSC, SEX, AGE, RSLEEP, RATRIAL, RCT, RVISINF, blood pressure, deficits, stroke subtype, the allocated treatments), the 14-day or discharge data, the six-month data, COUNTRY and CNTRYNUM, and three predicted probabilities (EXPDD, EXPD6, EXPD14); target OCCODE "Six month outcome (1-dead/2-dependent/3-not recovered/4-recovered/8 or 9 – missing status" (the file codes a missing status 0 or 9).
- Use case: a stroke physician estimates the six-month prognosis at admission to inform the family, plan rehabilitation or select patients for a trial; the data paper offers the data for "planning further trials, for sample size calculations and for novel secondary analyses", no decision; fit approximate ("none of the patients received thrombolytic therapy"); regime grouped by hospital or country (467 hospitals in 36 countries per the run's Assessment; 466 in the file, 464 with an outcome, counted 2026-11-30), since a model serves new hospitals (SPLIT-3, to decide).
- Siblings and duplicates: `international_stroke_trial` (unscreened, screen_64, from the curator's Zotero collection): the same file with death or dependency at six months (OCCODE 1-2 against 3-4) as target, a framing of the same signal (PROV-6, CLEAN-18), so the curator keeps one record and picks two or four classes; `stroke_prediction` (`No`, SEL-7) and the other stroke records are other data. External collections: none found.
- Better data: no new search; found through the gap scout for multiclass tasks.
- Papers and pages: Sandercock et al. 2011 (Table 2, the variable list); the trial report (IST Collaborative Group, Lancet 1997); the 2012 correction.
- Metric: none found for prognosis (the data paper names uses, not a metric; the trial compared the share dead or dependent between arms), so the fallback `log_loss` for four classes, `roc_auc` for the binary framing (MET-1, MET-8). Inputs: none.
- Risks for /add-dataset: keep only the randomisation variables; the 14-day, discharge, compliance, cause-of-death and follow-up columns are post-outcome and go (LEAK); EXPDD, EXPD6 and EXPD14 are model predictions of the outcome whose fit the variable list does not describe, so they go (LEAK-27 if kept); the allocated treatments are known at randomisation and stay; OCCODE 0 or 9 rows go; take the corrected file (Trials 13:24); the dated care belongs in the fit reason.
- Priority: gap + (multiclass is thin), use case 0 (no source names a decision), source + (a Trials data paper with the variable list), shape + (19,435 patients, mixed types, hospital and country groups), risk - (another framing of the file `international_stroke_trial` records; prediction columns to drop).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for multiclass tasks.
- as published: 19,435 acute stroke patients from 467 hospitals (466 in the file, counted 2026-11-30) in 36 countries, randomised 1991-1996, 99% follow-up; about 110 variables at randomisation (age, sex, consciousness, deficits, stroke subtype, atrial ...; target: OCCODE, six-month outcome: dead, dependent, not recovered, recovered (0/9 missing); access: open.
- Why: A large trial database published for secondary analyses (CC BY), with a clinical four-class ordinal outcome; drop the 14-day outcome columns and the shipped predicted probabilities of death/dependence (EXPDD, EXPD6, EXPD14), a model output. Dated care (no thrombolysis): name it in the fit
- Adds: A medical multiclass prognosis task with a grouped structure (hospital, country) and mixed categorical and numeric features

**Assessment (AI, 2026-10-31):** cleanup flag of the data-scouting run: the same IST file, a 4-class and a binary framing of one outcome (`international_stroke_trial`; PROV-6). The curator keeps one, or both as distinct tasks.

CC (2026-11-02, Lennart): raised from `nci_aids_antiviral_screen`'s review as the collection's other open
multiclass-against-binary framing (flagged 2026-10-31), now that the NCI screen ships the binary target: "it is fine
and does not matter too much, either priority is fine". No change; the framing stays as the record has it.

CC (2026-11-30, Andrej): the declared split (whole hospitals held out, 3 repeats of 3 folds) is checked and kept.

CC (2026-11-30, Andrej): the declared metric (log loss, the multiclass fallback) is checked and kept.

CC (2026-11-30, Andrej): three outcome classes, dead, dependent and independent, with the country kept and its possible answering habit accepted as a risk of the approximate fit (review issue 1, option C).

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: USE-5 (four classes or dead-or-dependent: the three non-death classes are the patient's postal answer and their shares vary by country, which the country feature, worth about 0.03 log loss, may encode); for the curator: issue 1. Applied without a decision: the question says "clinically suspected acute stroke" (about 600 haemorrhages and 420 non-strokes among the patients), the subtype is noted as computed by the randomisation program (98.7% predictable from the deficits and consciousness, kept), `fit_reason` names the missing pre-stroke dependency, living alone and severity score and the self-reported classes, `predicted` gives the country shares, the split and time basis name a hospital in a new country as untested (country-held-out log loss 1.181 against 1.113, SPLIT-32), `local_weekday` numeric with a trial-artefact note (CLEAN-14), `hospital` out of the categorical list, smaller notes (the duplicate pair, OCCODE 2 with 421 recovered, the follow-up method and article licence not re-read), and `Outdated` added as a note (SEL-18: before thrombolysis and thrombectomy, no NIHSS). Priority 3: gap +, use case 0, source +, shape +, risk - (gap: multiclass is thin among the accepted definitions; use case 0: the source names uses, not a decision, and the fit is approximate; risk: three of the four classes partly measure each country's follow-up, issue 1).

CC (2026-12-01, Lennart): second round: keeps Andrej's decision of 2026-11-30 on `country` (review issue 2, option C):
`country` stays a feature, with the extended note on its worth, where it sits and its share of the lead over a simple
clinical model.

CC (2026-12-01, Lennart): the second round's agreed corrections are all applied (review issue 3, option B): the
`use_case` (the program computes the subtype; hospitals outside the trial), the trial's selection in `row` and
`fit_reason`, the Target convention (IST's dead or dependent with death split out, roughly modified Rankin 6 / 3-5 /
0-2), the paper's own quote in `grouping.definition`, the corrected numbers, the imputed dependent labels, the trial
arms and EXPDD notes, the date reading in `time_basis`, and the Anomaly bullet deleted. The dataset is plain
multiclass prognosis, not a clinical decision correction task: the subtype x consciousness baseline is an exam lookup,
not a clinician's estimate (the screening lines of 2026-11-30 stay as written). The tag `Entities: Recur` stays; the
recurring entity is the hospital, a group.

**Assessment (AI, 2026-12-01):** applied issue 3 with the second round's measurements (no new measurement; the rows,
split and metric are unchanged): `country` worth 0.0212 tuned (0.8628 with, 0.8840 without, 9 of 9), 0.0170 of it on
dependent against independent and 0.0033 on dead against alive, 0.020 of the 0.032 lead over a 10-input logistic
regression, 0.009 (kNN) to 0.023 (MLP) by family; the other inputs name the country at 33.1-34.5% against 32.4%;
unseen-country share of a fold's test rows 0.6-4.9% (mean 2.4%); countries held out 0.89-0.93; month worth 0.0004.
Re-run after the edits: `dataset check` 0 errors, 0 warnings, 1 info (dates unused by the split); leak probe 0.0%
exact copies across 9 splits; task probe (5 of 9 splits) linear beats the dummy on every split, log loss 0.862 against
1.069, no flags.

## Review

**Outcome:** added. Second round (2026-12-01): issue 1 was settled as three classes; issues 2 and 3 were settled by Lennart on 2026-12-01 (`country` kept, the corrections applied). 19,285 patients of the International Stroke Trial (1991-1996, 464 hospitals in 36 countries) with the six-month outcome in three ordered classes (dead, dependent, independent), from the randomisation form only, held out by whole hospitals and scored with log loss; the AI recommends shipping it after the changes below, which are applied. Verdict: ship after changes. Validity: SEL-3 holds (ODC-By); SEL-18 triggered, `Outdated` added as a note (care before thrombolysis and thrombectomy, no NIHSS); USE-1 holds (approximate fit); USE-5 holds only with a note (the three non-death classes are self-reported and their shares vary by country; issue 1); USE-8 triggered, fixed in the text (question, subtype note, missing predictors); LEAK-10 and LEAK-27 hold (only the randomisation form; the trial's predicted probabilities dropped); the split by hospital (leaf L-PLACE.groups, `UnseenGroup`) holds, a new country untested as an accepted warning (SPLIT-32); PROV-6 holds (one record for the file). Value: TP-4 and TP-11 hold (7.9-9.8% log loss over the subtype x consciousness rates on 9 of 9 folds; dead-or-dependent ROC AUC 0.815 against the trial's own prediction 0.788); MET-1 and MET-8, log loss as the fallback, every fold scorable (smallest class 877 rows). Quality: CLEAN-14 fixed (`local_weekday` numeric); CLEAN-22 holds (the local time columns and the subtype stay). Weighed: size +, real clinical use +, dated care -, non-death classes vary by country -. For the curator: issue 1, a weighing call (four classes or dead-or-dependent).

**Main points:** Keep four classes with the note that only death means the same in every country, or score the trial's primary outcome, dead or dependent (issue 1)? A human step outside the issues: the DOI 10.7488/ds/104 resolves to the DataShare handle 10283/128, while the archived item with the files is 10283/124, which DataShare refuses to automated requests; check in a browser which handle the record's `source_links` should list. Second round (2026-12-01, for Lennart): issues 2 and 3 (keep `country` as a feature; agreed corrections).

**Issues for the curator:**

1. **Four outcome classes, or dead-or-dependent?**

   * **Problem:**
     - Only death is measured the same way in every country: dependent, not recovered and recovered are the patient's own answer to a postal questionnaire (a telephone interview in Italy), and their shares vary widely by country.
     - The model uses the country (worth about 0.03 log loss), so part of what it learns may be how each country's patients answered the questionnaire rather than how they fared, and most of its errors fall between dependent and not recovered.
     - The curator kept four classes before this was measured[^cc]; the alternative is the trial's primary outcome, dead or dependent against the rest.
   * **Background:** The corrected file has no column for the follow-up method (the codebook lists one, the file does not), so the effect of the method cannot be separated from case mix; postal countries such as Sweden, the Netherlands and Spain have as many "not recovered" answers as Italy's telephone interviews. The definition now says all this in `predicted` and `fit_reason`, with the shares below[^use5].
   * **Effect on the task:** With four classes, a method is rewarded for learning each country's answering habit, which a hospital in a new country would not share; dead or dependent keeps a single boundary, dependent against not recovered, which is the one whose shares move most between countries (see the table below) and where most errors fall, so it removes the not-recovered-against-recovered habit but not the largest one.
   * **Experiments:** outcome shares per country (the 19,285 shipped patients, five largest contrasts), and LightGBM on the shipped 3 x 3 hospital folds (log loss lower is better; ROC AUC higher is better).

     | Country (follow-up) | Patients | Dead | Dependent | Not recovered | Recovered |
     |---|---|---|---|---|---|
     | UK (post) | 6,252 | 27% | 52% | 11% | 10% |
     | Italy (telephone) | 3,437 | 19% | 38% | 27% | 16% |
     | Poland (post) | 755 | 30% | 24% | 21% | 26% |
     | Netherlands (post) | 713 | 18% | 36% | 27% | 19% |
     | Sweden (post) | 630 | 12% | 29% | 35% | 23% |

     | Model | Four-class log loss | Dead-or-dependent ROC AUC |
     |---|---|---|
     | prior (class shares) | 1.323 | 0.5 |
     | subtype x consciousness rates | 7.9-9.8% higher than LightGBM (9 of 9 folds) | 0.703 |
     | the trial's own prediction (EXPDD, likely fitted on these rows) | | 0.788 |
     | LightGBM, all features | 1.113 | 0.815 |
     | LightGBM without `country` | 1.1536 (worse on 9 of 9) | |

   * **Consistency:** `nci_aids_antiviral_screen` was made binary to follow the field's default use of its labels[^nci]; for stroke the field's default is dead or dependent, the trial's primary outcome, which this record's own call set apart before the country effect was measured. The four-class choice matches the record as kept.
   * **Panel:** the critic holds that a target whose three non-death classes shift with national follow-up habits is a known gap of a Must rule that needs the curator's call, now that the country effect is measured; the advocate holds that the mechanism is untested (postal countries vary as much as Italy, part may be case mix) and the curator already chose four classes; both recommend A, and the mediator ruled that the rule holds with the note.
   * **Unknown:** the follow-up method per country (from the trial report, Lancet 1997, or the protocol) would show how much of the country effect is measurement.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Four classes with the note (implemented) | target `six_month_outcome` as recorded, log loss; `predicted` and `fit_reason` name the self-report and the country shares | the finer outcome a family and a rehabilitation plan use; the curator's earlier call; a multiclass task, which the benchmark lacks | three of four classes partly measure how each country answered; most errors sit on the least reliable boundary |
     | B | Dead or dependent | binary target (dead or dependent against not recovered or recovered), ROC AUC or log loss by the fallback | the trial's primary outcome and the field's default; drops the not-recovered against recovered distinction, also self-reported | loses the multiclass task; keeps the boundary that moves most between countries and holds most errors (dependent against not recovered) |

     Ruled out by the panel: dropping `country` (worse on 9 of 9 folds, and the labels stay as they are).
   * **Recommendation:** A: with the note the label ships as an approximate fit naming its gap, as the rule allows, and the finer classes are what the use case acts on; B follows the field's default, but its one boundary is the one that varies most by country, so it does not remove the country effect. **Decision:** A or B?

   **Notes for the AI:** on B, in `_clean` map `six_month_outcome` 1-2 to "dead or dependent" and 3-4 to "independent", set `problem_type = "binary_classification"`, choose the positive class "dead or dependent", rewrite `question`, `predicted` and the target bullet of `curation_comments` (the shares then 63% positive), keep the metric as the fallback (`roc_auc` for a binary target, or log loss, per the metric rules), set the record's `problem_type` to `Binary Classification`, re-run `dataset check` and the task, leak and group probes; the sibling record `international_stroke_trial` (`No`, `Duplicate`) stays retired, as this record keeps the file.

   [^cc]: Lennart, 2026-11-02, on this record: "it is fine and does not matter too much, either priority is fine".
   [^use5]: **USE-5** (Must): predict what the actor would act on; check how the source built its label; a label whose construction cannot be checked may ship with `fit="approximate"` and a note naming the gap. Principle P3 (a real use case: the real-world target).
   [^nci]: `nci_aids_antiviral_screen`, Lennart, 2026-11-02: binary "following the default usage of the field".

   **Andrej (2026-11-30, discuss):** I feel like there must be more options than that or that we need more background information on why countries differ or how we could align this more. For example the distinction of dependent and not recovered, how is it made? Is dead or dependent the only harmonization we can make?

   **Answer (AI, 2026-11-30):**
   * **Asked:** how dependent and not recovered are told apart, why countries differ, and which other harmonisations exist.
   * **How the classes are made:** the six-month form records two yes/no answers besides death, "Dependent at 6 month follow-up" (`FDENNIS`) and "Fully recovered at 6 month follow-up" (`FRECOVER`). The file shows how the outcome code is built from them. Dead comes first; then dependent whenever the patient answers dependent (7,274 also not recovered, 420 who also say fully recovered); then, for independent patients, not recovered (3,800) or recovered (3,289). So dependent against not recovered is the dependency question, and not recovered against recovered is the recovery question, asked of independent patients only. I could not retrieve the questionnaire's exact wording (the IST-1 report pages were not readable), and the method per country is missing from the file (`FMETHOD` is in the codebook only); Italy used telephone interviews, the others post.
   * **Why countries differ, measured:** the boundaries differ in how much the patient's own data predicts them, and in how much the country adds (LightGBM on 3 x 3 hospital folds, log loss).

     | Target | Rows | Model gain over class shares | Country's share of that gain |
     |---|---|---|---|
     | dead (vs alive) | 19,285 | 19.7% | 3.0% |
     | dependent (vs independent), the alive | 15,044 | 17.8% | 20.6% |
     | not recovered (vs recovered), the alive independent | 7,160 | 1.1% | more than all of it: without the country the model is worse than the shares (log loss 0.698 against 0.691; with it 0.683) |
     | at home (vs care home, other), the alive | 14,890 | 20.1% | 20.7% |
     | four classes | 19,285 | 15.1% | 13.4% |
     | three classes (dead, dependent, independent) | 19,285 | 18.7% | 10.8% |
     | dead or dependent | 19,285 | 23.2% | 11.3% |

   * **What it shows:** death is measured alike everywhere (the country adds 3% of the model's gain). The dependency answer is predicted well from the patient but also carries a country effect (a fifth). The recovery answer is barely predictable from the patient (1.1% better than its shares); without the country the model does worse than the shares, so the country is the only input that helps. That boundary is mostly how each country answered, not how the patient fared. Place of residence is no cleaner: whether a dependent patient lives in a care home follows each country's care system.
   * **Options (A and B as above):**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Four classes (implemented) | as now | the finest outcome | its fourth class rests on the recovery answer, which the patient's data barely predicts and the country mostly decides |
     | B | Dead or dependent | binary, 63% positive | the trial's primary outcome | drops the dead against dependent order; the dependency boundary's country effect stays |
     | C | Three classes: dead, dependent, independent | merges not recovered with recovered; ordered multiclass | drops only the boundary the patient's data cannot predict; keeps a multiclass, ordered task; the highest model gain of the multiclass versions (18.7%) and the lowest country share (10.8%) | the dependency boundary's country effect stays (named in the note); not a published endpoint by itself, though it is the trial's two outcomes nested |
     | D | Dead at six months | binary, 22% positive | the one outcome measured alike in every country | loses the functional outcome a family and a rehabilitation plan act on |

   * **Recommendation:** C: it drops the one boundary that mostly measures the country (the recovery answer) and keeps the functional outcome and the multiclass, ordered task; D if only outcomes measured alike everywhere should ship. **Decision:** A, B, C or D?

   **Notes for the AI:** On C: map `six_month_outcome` 1 to "dead", 2 to "dependent", 3-4 to "independent" in `_clean` (decode labels and the ordered categories), keep `multiclass_classification` and log loss; rewrite `question`, `predicted`, the target bullet of `curation_comments` (the shares then dead 22%, dependent 41%, independent 37%) and `fit_reason` (the dependency answer's country effect); re-run `dataset check` and the probes. On D: binary `dead_at_six_months` from OCCODE 1 (FDEAD Y with OCCODE 2 stays dependent, as the source codes it), metric as the fallback. Evidence: LightGBM 300 trees, 15 leaves, 3 repeats of 3 hospital-grouped folds; country's share = (log loss without country - with) / (prior - with); above 100% when the model without the country is worse than the prior.

   **Andrej (2026-11-30, discuss):** (no note)

   **Answer (AI, 2026-11-30):**
   * **Asked:** the issue is marked discuss without a note.
   * **Open:** options A-D and the recommendation (C, three classes) stand as in the answer above; a note says what is still unclear, or a mark settles it.

   **Andrej (2026-11-30, discuss):** This is a tough choice, what would be the most representative task, aligned with the use case, where no model can exploit information about the data collection process?

   **Answer (AI, 2026-11-30):**
   * **Asked:** the most representative task for the use case in which no model can exploit how the data were collected.
   * **Where the collection process enters:** only the non-death answers depend on how each country followed up (post, or telephone in Italy). A model exploits that through `country`: it is worth 3% of the model's gain for death, 21% for dependency and twice the gain for recovery.
   * **Without `country`, the habit cannot be read from the other inputs:** the remaining features name a patient's country at 35.4% accuracy against 32.4% for always guessing the UK (hospital-grouped folds, 36 countries). Dropping `country` therefore removes the habit from what a model can use. The labels still vary by country, as test noise, not as a lookup.
   * **Options (A-D as above):**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | D | Dead at six months | binary, `country` kept | the one outcome measured alike everywhere; nothing about collection to exploit; the country's 3% is care and case mix | loses the functional outcome (dependency) a family and a rehabilitation plan act on |
     | F | Three classes, `country` as a non-feature | dead, dependent, independent; `country` dropped as a recording proxy | the functional outcome the use case needs; no input carries the follow-up habit (35.4% against 32.4%) | loses the country's real case-mix signal (three-class log loss 0.867 to 0.889, 2.5%); dependency labels stay noisier by country |

   * **Recommendation:** F, medium confidence: the most representative of the use case, and no model can exploit the collection process. D is the strict choice if a label measured alike everywhere matters more than the functional outcome. **Decision:** A, B, C, D or F?

   **Notes for the AI:** On F: as C (three classes), and add `NonFeature("country", "proxy", "the follow-up method (post, or telephone in Italy) and each country's answering habit for the non-death classes; not recoverable from the other inputs, 35.4% against 32.4%")`; rewrite `fit_reason` and the country bullet. Evidence: LightGBM, 3 hospital-grouped folds, country from the other features.

   **Andrej (2026-11-30, discuss):** Dropping the country does not sound like a good solution here since it just may lead to models exploiting this information implicitly. Also, would a better alternative be to accept the country differences as real differences across countries?

   **Answer (AI, 2026-11-30):**
   * **Asked:** whether dropping `country` invites implicit exploitation, and whether to accept the country differences as real instead.
   * **Implicit exploitation, measured:** without `country`, the other inputs name a patient's country at 35.4% accuracy against 32.4% for always guessing the UK. Little is left to exploit, so F would not lead models to the country by another route. Its cost is the real case-mix and care signal that `country` also carries.
   * **Accepting the differences as real** works where the answer depends on the patient. It fits the dependency answer: the patient's data predicts it well (17.8% better than its shares), and the country adds a fifth, which may be care, case mix or answering habit. It does not fit the recovery answer: the patient's data predicts it only 1.1% better than its shares, and the country explains more than everything else. That boundary records how each country answered, not how its patients fared.
   * **What follows:** C, three classes (dead, dependent, independent) with `country` kept, accepts the country differences as real where they can be. It drops only the boundary that is mostly the collection process. A keeps that boundary; F and D are no longer needed.
   * **Recommendation:** C: three classes, `country` kept as a feature, the dependency boundary's country share named in `fit_reason` as accepted. **Decision:** A, B, C, D or F?

   **Andrej (2026-11-30, discuss):** In this case we go with C and accept the risk of partially modeling answering habits, which is enough for an approximate fit of the tasks since most of the signal is clearly carried by patient signal, while the country signal may or may not be influenced by the data collection process and whatever we do is based on assumptions anyway.

   **Resolved (2026-11-30, Andrej):** C: three ordered classes, dead (22%), dependent (41%) and independent (37%, OCCODE 3 and 4 merged), with `country` kept as a feature; the risk that the country partly encodes the dependency answer's habit is accepted and named in `fit_reason` (approximate fit). LightGBM log loss 0.867 under the hospital folds, 10.0-12.1% below the outcome shares of each subtype and consciousness level (9 of 9 folds); `country` worth 0.022 (worse without on 9 of 9); whole countries held out 0.926. `dataset check` 0 errors, 0 warnings; leak probe: no copies; task probe: linear beats the dummy on every split.

2. **Keep `country` as a feature, or make it a non-feature?**

   * **Problem:**
     - The dependency answer, the boundary the three classes keep, is the patient's own postal answer, and it varies between countries far more than death does; most of what `country` is worth sits on that boundary.
     - `country` makes up about two thirds of the lead the best models hold over a simple 10-input clinical model, and it changes the order of some methods in the middle of the field.
     - Andrej kept `country` (issue 1, C), accepting that it may partly encode answering habits because most of the signal is the patient's; the new measures show that most of its worth sits on the self-reported dependency boundary and that it carries two thirds of the best models' lead, which the earlier numbers did not show.
   * **Reopens:** Issue 1, settled by Andrej on 2026-11-30 as option C (three ordered classes, `country` kept as a feature). The merge of not recovered and recovered stands; only keeping `country` is reopened.
   * **Background:** The six-month outcome was a postal questionnaire to the patient, a telephone interview in Italy; the file has no column for the follow-up method (the codebook lists one). Overdispersion below is how much more the outcome shares of countries (or hospitals) spread than a model without `country` expects, where 1 means no extra spread. Inside the UK the dependency answer also spreads between hospitals far more than death does, while Italy's interviews by trained researchers spread little, which points to local follow-up practice; this is circumstantial, as the method is not in the file. A new hospital's country is known at admission, so `country` is a legitimate input by the rule on inputs[^use6].
   * **Effect on the task:** With `country` kept, part of how the benchmark ranks methods is how well a method uses one 36-level column whose effect sits on a self-reported boundary, which may be care and case mix or each country's answering habit. Without it, the labels still vary by country, as noise every method faces alike, and every method loses the case-mix and care signal the column also carries.
   * **Experiments:** three ordered classes, log loss (lower is better), the shipped 3 x 3 hospital folds; recorded numbers from issue 1 against this round's.

     | Measure | Recorded (issue 1, 2026-11-30) | This round | Source |
     |---|---|---|---|
     | `country` worth, LightGBM | 0.022 (0.867 with, 0.889 without) | 0.0212 tuned (0.8628 with, 0.8840 without), worse without on 9 of 9 | devil's advocate |
     | Other inputs name the country (always guessing the UK: 32.4%) | 35.4% | 33.1-34.5% | claim auditor |
     | How country-bound the dependency boundary is (different measures) | `country` 20.6% of the model's gain over the shares | overdispersion across countries 33.3, against 13.7 for recovery and 9.6 for death | devil's advocate |
     | Where `country`'s worth sits | not measured | 0.0170 on dependent against independent, 0.0033 on dead against alive (84% dependency) | devil's advocate |
     | `country`'s share of the lead over a 10-input logistic regression (age, consciousness, 8 deficits; 0.8936) | not measured | 0.020 of 0.032 | devil's advocate |
     | Overdispersion across UK hospitals (at least 40 patients) | not measured | dependency 11.5, death 1.7; Italian hospitals, dependency 2.9 | devil's advocate |

     Does `country` reorder methods? Six families, one untuned configuration each, with and without `country` (the mediator's experiment; the first three rows reuse the devil's advocate's runs):

     | Family | With `country` | Without | Worth | Worse without | Rank with | Rank without |
     |---|---|---|---|---|---|---|
     | LightGBM, country as integer code | 0.8623 | 0.8840 | 0.0217 | 9 of 9 | 1 | 2 (tie) |
     | Linear (one-hot) | 0.8624 | 0.8827 | 0.0203 | 9 of 9 | 2 | 1 |
     | LightGBM tuned, native categorical | 0.8628 | 0.8840 | 0.0212 | 9 of 9 | 3 | 2 (tie) |
     | MLP (one-hot) | 0.8680 | 0.8908 | 0.0228 | 9 of 9 | 4 | 5 |
     | Random forest (one-hot) | 0.8698 | 0.8865 | 0.0166 | 9 of 9 | 5 | 4 |
     | kNN (one-hot) | 0.8988 | 0.9081 | 0.0093 | 9 of 9 | 6 | 6 |

     The top three stay within 0.0005 of each other either way; `country` swaps the MLP and the random forest and narrows kNN's gap to the leaders; per-split rank agreement (Kendall tau) averages 0.69. With one configuration per family, part of the swap may be tuning.
   * **Consistency:** Keeping a place that a new hospital also knows at admission follows early_learning_predictors and ai4d_lab_tanzania_tourism (Lennart, 2026-11-05) and economic_well_being_prediction_challenge (Andrej, 2026-11-24). Dropping it would follow early_learning_predictors' `id_enumerator`, left out because it carried how the label was collected[^elp]; whether that fact applies here is not measured. Keeping a label whose meaning varies with a note follows diabetes_3 and chicago_traffic_crashes[^use5].
   * **Panel:** The fresh panel's column and split auditors and the task gamer found `country` a legitimate input known at admission; the devil's advocate rated the decision weakened (the dependency boundary is the most country-bound of all); the critic argued for F, no longer pressing dead only; the advocate conceded that Andrej's reason against F falls but defended C on the rule on inputs; the mediator reopened it as a weighing call and ran the six-family test, which refutes both the advocate's "does not reorder" and the critic's withdrawn "rankings largely track `country`".
   * **Reflection:** Evidence was missing: the earlier answers measured `country`'s share of each boundary's gain over the class shares, which hid the size of the dependency boundary's spread between countries and never asked how much of the margin between methods `country` carries. The objection Andrej first raised against F, that models would find the country through the other inputs, had already been answered before his call (35.4% against 32.4%) and is confirmed now (33.1-34.5%); his call rested on accepting the risk, which the new numbers make larger than it looked.
   * **Unknown:** The follow-up method and its timing per country (the trial report, Lancet 1997, or the protocol), or the country gain with Italy left out and with Italy against the rest, would show how much of the country effect is the follow-up rather than case mix and care.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | C | Keep `country` with an extended note (implemented) | three classes, `country` a feature; `fit_reason` and the notes say its worth, that it sits mostly on the dependency boundary, its share of the lead over a simple clinical model and that its worth differs by method | keeps an input a new hospital has at admission; keeps about 0.02 log loss of case-mix and care signal (9 of 9 splits); dropping it would leave the label noise in place anyway | about two thirds of the lead over a simple clinical model rests on one column whose effect sits on the self-reported boundary; swaps MLP and random forest |
     | F | `country` as a non-feature | three classes, `country` dropped as a proxy of how the outcome was collected | no input carries a country's answering habit (the other inputs name the country barely better than guessing); the ranking of methods rests on the patient's data | drops an input known at admission, a departure that needs a fact setting the case apart; costs about 0.01 to 0.02 log loss for every family; labels still vary by country |
     | D | Dead at six months | binary target from the six-month death, `country` kept | the one outcome measured alike in every country (`country` worth 0.0033 on it) | loses the dependency outcome a family and a rehabilitation plan act on; loses the multiclass task |

   * **Recommendation:** C with the extended note (the mediator's): the rules keep an input known at admission, the reordering the six-family test found is small and in the middle of the field, and the case for F rests on a mechanism nobody has measured. **Decision:** C, F or D?

   **Notes for the AI:** On C: nothing beyond row 8 of issue 3 (the extended `country` note). On F: in `dataset.py` add `NonFeature("country", "proxy", "each country's follow-up (post, or telephone in Italy) and answering habit for the dependency answer; the other inputs name the country at 33.1-34.5% against 32.4% for always guessing the UK")`, take `country` out of the `categorical` list, rewrite `known` (no country), `fit_reason` (no country feature; the labels still vary by country), the Target bullet's last sentence and the `hospital`/`country` bullet of `curation_comments`; re-run `dataset check` and the task, leak and group probes, then regenerate the README. On D: binary `dead_at_six_months` from OCCODE 1 (OCCODE 2 with FDEAD Y stays alive at six months, as the source codes it), metric as the fallback, rewrite `question`, `predicted` and the Target bullet, set the record's `problem_type` to `Binary Classification`. To settle the unknown without the paper: tuned LightGBM on the shipped 9 hospital folds, three classes, log loss; the worth of `country` with Italy's patients left out, and the worth of an Italy flag in place of `country`; if the flag holds most of the worth, the follow-up method explains it.

   [^use6]: **USE-6** (Must): anything known at the prediction point is a legitimate input; dropping it changes the task.
   [^use5]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it; check how the source built its label; a label that cannot be fully checked may ship with `fit="approximate"` and a note naming the gap. **USE-8** (Must): the approximate fit covers "a label definition the sources do not settle"; the mediator would rest the note on it here, as the label's construction is documented and only its variation by country is open. Set apart from xente_fraud_detection_challenge (Lennart, 2026-11-04), whose label followed a review threshold on a shipped input.
   [^elp]: early_learning_predictors (Lennart, 2026-11-05): the place kept as a feature under a grouped split, the enumerator dropped as a column that carries how the label was collected.

   **Lennart (2026-12-01, C):** Option C: keep `country` with an extended note (as implemented).

   **Resolved (2026-12-01, Lennart):** C: `country` stays a feature, Andrej's decision of 2026-11-30 confirmed. The extended note (its worth, 84% of it on the dependency boundary, its share of the lead over a simple clinical model, its worth by method) went into `fit_reason` and the Target bullet with issue 3's row 8.

3. **Apply the agreed corrections?**

   * **Problem:**
     - The second round found wrong facts, stale numbers, a false quote and a missing note in the definition and the record that both sides of the debate agree to fix.
     - None changes the rows, the split or the metric, and the mediator calls each a change to make with no decision.
     - Two rows change how the dataset is described: the randomisation program computes the stroke subtype (the physician does not classify it), and the dataset is a plain prognosis task, not a clinical decision correction task, so it neither fills PR #169's gap for correction tasks nor replaces `breast_cancer_prediction`.
   * **Background:** The wrong facts break the rule that a definition states only what holds[^ev2]; the use case, selection and target convention points follow the rules on fit and on targets built by a convention[^use8][^tp7].
   * **Reflection:** Evidence misread: the first panel found the subtype program-computed and fixed the notes, but the `use_case` sentence kept "classified the stroke"; the screening of 2026-11-30 read the subtype and consciousness rates as a clinician's estimate, which made the dataset look like a correction task.
   * **Changes:**

     | Row | Change | Source |
     |---|---|---|
     | 1 | `use_case`: the physician examines the patient and grades consciousness; the randomisation program computes the subtype (not "classified the stroke"); add that the model serves hospitals outside the trial | devil's advocate, critic, split auditor |
     | 2 | Drop the "clinical decision correction" framing in the record; ship as plain multiclass prognosis (the subtype x consciousness baseline is an exam lookup, not a clinician's estimate; age, consciousness and deficits give 96% of the model's gain) | devil's advocate, domain practitioner, critic |
     | 3 | Target bullet: name the convention, IST's primary outcome dead or dependent (Sandercock et al. 2011) with death split out, which roughly matches modified Rankin 6 / 3-5 / 0-2; keep the 1.1% recovery-boundary measurement as support | precedent checker, critic |
     | 4 | Name the trial's selection in `fit_reason` and `row`: ischaemic strokes with no clear indication for or against aspirin or heparin | domain practitioner, critic |
     | 5 | `grouping.definition`: replace the quote, which is not in Sandercock et al. 2011, with the paper's own line; close the record's open `Split:` item by the tree's rule for a new place and a later time | claim auditor, split auditor |
     | 6 | Unseen-country share of a fold's test rows: "1-5% (2.4% on average)" instead of "1-3%" | claim auditor, split auditor |
     | 7 | Countries held out: "0.89-0.93 depending on where the UK falls" instead of 0.926 | claim auditor |
     | 8 | As issue 2 decides: on C, extend the `country` note in `fit_reason` and the notes; on F, the same numbers become the reason it is a non-feature: worth about 0.02 log loss, about 84% of it on the dependency boundary, about 0.020 of the 0.032 lead over a 10-input clinical model, may partly encode each country's follow-up habit, worth 0.009 (kNN) to 0.023 (MLP) by method; and 35.4% becomes 33.1-34.5% | mediator, devil's advocate, claim auditor |
     | 9 | Delete the Anomaly bullet: the paper gives 1991-1996 with the pilot in 1991-1993, not 1992-1996 | claim auditor |
     | 10 | Worth-benchmarking wording: "LightGBM's loss 10-12% below the rates', 9 of 9 folds" instead of "10.0-12.1% higher" | claim auditor |
     | 11 | The four-class ablations become three-class: dropping the subtype raises log loss by 0.0002, dropping the local time lowers it by 0.0006 (both within noise) | claim auditor, column auditor |
     | 12 | Poland's independent share 47%, not 46% | claim auditor |
     | 13 | Note that 157 "dependent" labels (0.8%) are the source's imputation: 128 deaths on days 184-567 and 29 unknown dependency answers | claim auditor, devil's advocate |
     | 14 | Record tag `Entities: Recur`: what recurs is the hospital, a group; keep the tag with a comment line that the recurring entity is the hospital | split auditor |
     | 15 | Trial arms kept, with one sentence that they are trial allocations with no counterpart outside the trial (worth +0.0002) | column auditor, critic |
     | 16 | Optional: name EXPDD as the trial's own baseline formula (dead-or-dependent ROC AUC 0.788 against 0.816) | domain practitioner |
     | 17 | `time_basis` records the date reading: the month is worth 0.0004 log loss, and the class shares drift little (independent 33% in 1993, 41% in 1996) | split auditor |
     | 18 | Regenerate the README and re-run `dataset check` | mediator |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave as is (implemented) | no change | none found | the definition keeps a false fact, a false quote and stale numbers |
     | B | Apply all | rows 1-18 in `dataset.py`, its README and the record | the definition states only what holds; both sides of the debate agree | none found |
     | C | Apply all but named rows | as B without the rows the note names (row 16 is optional) | lets the curator hold back a row | a row held back keeps a wrong or stale statement |

   * **Recommendation:** B (the mediator's): every row is a fact or a number both sides confirmed, and none changes the task. **Decision:** A, B or C (which rows to leave)?

   **Notes for the AI:** All edits in `datasets/_dev/tabarena-v0pt2/international_stroke_trial_outcome/dataset.py`, then regenerate its README and re-run `dataset check`; record fields and comment lines through the store API, with a `CC` line naming the decision. Row 1: `use_case` = "At admission, once the stroke physician has examined the patient and graded consciousness (the randomisation program computes the stroke subtype from the form), a model refines the six-month prognosis for patients at hospitals outside the trial, to inform the family, plan rehabilitation and discharge, or select patients for a trial." Row 2: in the record, a dated `CC` or Assessment line that the dataset is plain multiclass prognosis, not a clinical decision correction task (the baseline is an exam lookup); leave the dated screening lines as they are. Row 3: in the Target bullet, after "dead or dependent is the trial's primary outcome", add "the three classes are that outcome with death split out (Sandercock et al. 2011), roughly the modified Rankin bands 6, 3-5 and 0-2", and say the recovery measurement supports the merge. Row 4: add to `fit_reason` "the trial enrolled only patients with no clear indication for, or contraindication to, aspirin or heparin" and to `row` "with a suspected ischaemic stroke and no clear indication for or against the trial drugs". Row 5: replace the quoted sentence in `grouping.definition` with the paper's line "the least biased assessment of the patient characteristics is that recorded at baseline, before randomisation"; in the record's `Split:` line replace the "open: the same hospitals' later patients ..." clause with "the same hospitals' later patients are untested, as the tree's rule for a new place and a later time takes the place step". Row 6: the `time_basis` text "only 1-3%" becomes "only 1-5% (2.4% on average)". Row 7: "0.926 against 0.867" becomes "0.89-0.93 against 0.867, depending on where the UK falls" in `split` and `time_basis`. Row 8: append to `fit_reason` and the Target bullet's country sentence the five points, and "35.4% against 32.4%" becomes "33.1-34.5% against 32.4%". Row 9: delete the bullet starting "Anomaly: the data paper gives the trial period as 1992-1996". Row 10: "(10.0-12.1% higher, 9 of 9 folds)" becomes "(LightGBM's loss 10-12% below the rates', 9 of 9 folds)". Row 11: "dropping all three cost 0.0009 log loss on the four classes" becomes "dropping them lowered log loss by 0.0006 on the three classes", and "dropping it changed log loss by 0.0004 on the four classes" becomes "by +0.0002 on the three classes". Row 12: "Poland 30/24/46%" becomes "30/24/47%" in `predicted` and the Target bullet. Row 13: in the Target bullet after the 128 sentence, "with 29 whose dependency answer is unknown (FDENNIS U), 157 dependent labels (0.8%) are the source's imputation; the 128 died on days 184-567". Row 14: in the front matter, keep `Entities: Recur` with a comment line that the recurring entity is the hospital. Row 15: in the trial-drug bullet, add "a trial allocation with no counterpart outside the trial; dropping both changes log loss by +0.0002". Row 16: in the EXPDD bullet, add "the trial's own baseline formula: dead-or-dependent ROC AUC 0.788 against 0.816 for LightGBM on the hospital folds". Row 17: in `time_basis`, after "so the split does not weigh the dates", add "(the month is worth 0.0004 log loss, and the independent share drifts from 33% in 1993 to 41% in 1996)".

   [^ev2]: **EV-2** (Must): a claim is checked against its source before it is written; a false statement is removed.
   [^use8]: **USE-8** (Must): the fit names its gaps, the selection among them; **SPLIT-32** (Should): the source or the use case names the transfer the split stands for.
   [^tp7]: **TP-7** (Must) and **CLEAN-17** (Should): a target built from the source's classes follows an established convention of the field, and the merge is tested; precedents nci_aids_antiviral_screen and sarcoma (Lennart).

   **Lennart (2026-12-01, B):** Option B: Apply all.

   **Resolved (2026-12-01, Lennart):** B: rows 1-18 applied, row 8 in its option-C form (issue 2). `dataset.py` has the corrected `use_case`, the trial's selection in `row` and `fit_reason`, the Target convention, the paper's own quote in `grouping.definition`, the corrected numbers and the new notes; the Anomaly bullet is gone; the record's `Split:` clause and `Entities: Recur` comment and the plain-prognosis framing are in its comments. README regenerated; `dataset check` 0 errors, 0 warnings.

**Review panel:** ship after changes (second-round mediator, 2026-12-01). Second round: of the past decisions only keeping `country` is reopened, as a weighing call (issue 2); the three-class merge, the hospital split, the metric and the dropped columns stand. Two statements fall, that the physician classified the stroke and the screening's clinical decision correction framing; their fixes and the other text corrections both sides agreed are issue 3. Fresh panel: no validity claim refuted, the blind reviewer would include it, the task gamer found nothing beyond noise. First round: ship after changes (mediator). Claim audit: 27 claims, 22 hold, 3 refuted (wording, fixed), 2 untested (the follow-up method and the article's licence, marked as not re-read). Blind review: include with small changes; main concern the outcome measured differently by country. Task gamer: could not game the task (hospital aggregates gain 0.0001 tuned, within noise). Debate: agreed on every text and type change, the hospital split and the metric; disputed: USE-5, four classes or dead-or-dependent (issue 1).

<details><summary>Claim audit</summary>

**Claim auditor (IST), 2026-11-30 — 27 claims: 22 hold, 3 refuted (wording), 2 untested**

Holds: raw 19,435 x 112, OCCODE 0 (97) / 9 (53) dropped -> 19,285; shares 21.99/40.88/20.04/17.09; 466 hospitals, 464 with outcome, 36 countries, 1-524 per hospital, each in one country; RVISINF N for 6,410 of 6,411 no-CT (6,373 with outcome); pilot first 984 (rows 0-983), Jan 1991-Mar 1993, no AF/aspirin, 344 lack heparin (all pilot), H 245 all pilot; 99 local-time codes 348 (346 in shipped frame); hospital vs first month Spearman 0.91; LACS 4657/4657 alert, TACS 696 with 2 and 3942 with 3 of face/arm/leg; OCCODE 2 includes 128 FDEAD Y (also 421 OCCODE 2 with FRECOVER Y: dependent overrides recovered); hours 1-48; paper "conducted between 1992 and 1996" vs file Jan 1991-May 1996; EXPDD etc. undescribed model (LEAK-27); codebook quotes verbatim; all other columns post-randomisation (27 features; LEAK-10); licence ODC-By; metric fallback (paper names none; MET-1, MET-8); computable every fold (9/9 hold all 4 classes, smallest class 877, dummy 1.313-1.332; MET-2); test hospitals unseen (0 overlap, 23-32 countries per test fold); all features known at prediction; 0% copies; fit approximate (judgment).

Refuted: #9 subtype "partly repeats" deficits — understated: GBM predicts subtype from 8 deficits + consciousness at 98.7% (majority 40.4%); drop costs -0.0004 (CLEAN-18). #11 duplicate pair "matches on everything except hospital and month" — 0 match after dropping only hospital+month; needs also local hour/minute/weekday. #17 question "after an acute ischaemic stroke" — 1,010 rows with outcome have final diagnosis haemorrhagic or not a stroke, 983 unknown; keeping them right (entry on clinical diagnosis).

Untested: #19 article CC BY (local PDF has no licence page); #20 follow-up postal/phone in Italy/blinded (FMETHOD in codebook but not in corrected file; Lancet 1997 not read).

Concern #25: target means the same in every row? Country worth 0.024-0.030 log loss (LR, 3 folds); gaps on dependent/not recovered/recovered (self-report): UK dependent 51.8% obs vs 43.9% predicted without country; Poland dependent 23.8% vs 41.0%, recovered 26.0% vs 17.2%; Sweden recovered + not recovered 23.3% + 34.9%; Italy dependent 38.0%. Country shared train/test (hospital grouping): model learns country grading habits; unseen country gets no help. Mechanism untestable. Remedy: note (~0.03 log loss, may encode assessment); stronger (curator): drop country or score dead-or-dependent.

Fixes: subtype "nearly determined by (98.7%)" in notes and fit_reason; question "clinically diagnosed acute stroke"; duplicate note differs in hospital, month and local time; mark #19/#20 "per the record, not re-read" or read once.

Minor record-only: screening quotes RDATE as "(yyyy-mm)", codebook says "Date of randomisation"; record quotes OCCODE "0 or 9", codebook "8 or 9".

</details>

<details><summary>Column audit</summary>

**Column auditor (IST), 2026-11-30**

Loaded via probes.inputs.from_definition: 19,285 rows, 27 features, hospital as group. _load_raw reads IST_corrected.csv only; curation_comments gives a reason per file left out (IST_data superseded by erratum, tab copy, docs). DataShare list 403. Corrected file has no follow-up method column (FMETHOD/FSOURCE in codebook, not in file): Italy phone vs postal not testable at row level.

Columns all fine except: hospital group only; conscious_level ordinal; AF/aspirin missing 981 = pilot (indicator AUC 0.502); heparin_within_24h missing 342; infarct_visible_on_ct missing where no CT (6,373) right fix; deficits unordered with "can't assess" own level (214 of 259 unconscious); randomisation_month datetime %Y-%m 1991-01..1996-05; local_hour/minute 99 -> missing (348); trial_heparin ordinal, pilot H (244, 1991-93) merged into medium; target ordered, 0/9 dropped.

Leaks: none; all post-randomisation columns, EXPDD/EXPD6/EXPD14, form dates out; RTIME not in file; missing indicators AUC 0.500-0.529 follow the pilot period.

Problems: 1. stroke_subtype is computed by the randomisation program, not written by the physician: grouping by 8 deficits + consciousness, 18,660 patients sit in groups of >=2 and none contains two subtypes (without consciousness 3 groups / 4,801 rows mixed). The curation_comments bullet ("the physician's classification ... records both on the form") is refuted; fit_reason ("built from the deficit items") right. Not a leak; drop changes log loss -0.0004. Fix: correct note (program-derived), keep; dropping as redundant (CLEAN-22) curator's choice. (Should)

2. local_weekday should be numeric (CLEAN-14 cycle rule; dtype probe numeric_levels); counts suggest 1 = Sunday, 7 = Saturday (1751, 2050 vs 2943-3314); note the Oxford-time estimate. (Should)

3. country and outcome measurement: Italy phone (not recovered 26.7%) vs UK post 10.6%, but Sweden 34.9%, Netherlands 27.3%, Spain 27.2% (postal) as high: not Italy-specific; no method column. Country+month+time 0.028. Not a leak. Note that country also stands for how the outcome was assessed (repeats builder draft issue 1).

4. task_summary wording: "acute ischaemic stroke" -> "suspected acute ischaemic stroke" (final diagnosis haemorrhagic 599, not stroke 420; 538 of 599 haemorrhagic had no CT before randomisation).

</details>

<details><summary>Split audit</summary>

**Split auditor (IST), 2026-11-30**

Verdict: split right, with notes. Hospital-grouped 3x3 (464 hospitals, 148-161 test hospitals per fold) fits; country grouping worse and uneven: a candidate for a second view, not a replacement.

Tree: from Dated Event Log; LOG.meets: hospitals the trial did not include -> place step; PLACE.several yes (464 hospitals, 36 countries) -> L-PLACE.groups = split_leaf, UnseenGroup, shipped grouping (heart_disease, gossis same path). Same hospitals' later patients (L-ORDER.windows) correctly named untested; the tree's rule (new place + later time -> place step) settles it.

Measured (LightGBM log loss, mean folds):

| split | folds | test rows | log loss (sd) | prior | all features gain | without country+time | without month |
|---|---|---|---|---|---|---|---|
| hospital (shipped) | 9 | 6,428 | 1.113 (0.007) | 1.323 | 15.9% | 13.8% | 1.113 |
| IID stratified | 9 | 6,428 | 1.104 (0.008) | 1.323 | 16.5% | 13.9% | 1.105 |
| country (3 seeds) | 9 | 6,428 | 1.181 (0.027) | 1.356 | 12.9% | 13.6% (1.172) | 1.187 |
| temporal 3 windows last half | 3 | 3,215 | 1.121 (0.008) | 1.334 | 15.9% | 13.4% | 1.119 |
| temporal, test at hospitals new at cut | 3 | 320 | 1.162 (0.026) | 1.372 | 15.3% | 12.8% | 1.160 |

(time cols = month, local hour, minute, weekday)

Findings: 1. New country untested and the score depends on it: only 55-207 test rows per fold (1-3%) from a country absent in training; country+time cols worth 0.028 under hospital split but cost 0.009 under country grouping; score 1.181, 4x spread; UK 32% of rows. SPLIT-32, SPLIT-3. Remedy: keep hospital split; add to time basis and splits_comment that a hospital in a country outside the trial is untested (country-held-out 1.181 vs 1.113). Ties to draft issue 1 (Italian phone follow-up): column auditor / curator question.

2. Month adds nothing under any split (±0.0005); target drifts a little (recovered 13.6% in 1993 vs 20.5% in 1996) but temporal windows ~ hospital folds (1.121 vs 1.113); hospital folds train on later patients, outcome fixed at 6 months, no open labels: no leak. meta_time_present_unused fine.

3. Raw-file order drift (p 1.2e-33, size 0.077) irrelevant; `hospital` is NOT a feature (rank corr 0.91 with first month).

4. True group id (HOSPNUM): no pooling needed; 118 hospitals <10 patients (551 rows, 2.9%); median 23 patients over 21 months; grouped vs IID gap 0.009 log loss / 0.006 AUC.

5. No hidden groups beyond hospital; time probe's block repetition weak (7 of 38 windows, closeness 0.03 vs 0.01); one near pair; no patient id, each patient randomised once.

6. For claim auditor: record says 467 hospitals; file has 466; 464 with outcome; definition uses 464.

No change to split; text addition: name a new country as untested with the country-held-out score.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner (IST), 2026-11-30**

Fit: approximate. Form timing and blinded 6-month follow-up mirror a real admission prognosis (USE-1, USE-3); missing prior function and a severity score; outcome classes other than dead depend on country; 1990s care, trial entrants (fit_reason names that).

Gaps: 1. Pre-stroke dependency (prior mRS), living alone, NIHSS/GCS missing (only 8 yes/no deficits + 3-level consciousness); cannot be fixed; name in fit_reason (USE-8). 2. Non-death classes partly a reporting habit by country (USE-5): UK .27/.52/.11/.10, Poland .30/.24/.21/.26, Sweden .12/.29/.35/.23 (dead/dependent/not recovered/recovered); self-reported by post (phone in Italy); fits the 0.028 country/time gain; decisions rest on dead or dead-or-dependent; 4 classes stand under Lennart CC 2026-11-02 (note, not change). 3. `question` says "acute ischaemic stroke" but patients were randomised as suspected stroke, often pre-CT; final diagnosis haemorrhage 597, not stroke 413, indeterminate 983; reword to "suspected acute stroke". 4. Trial artefacts: allocated aspirin/heparin harmless (-0.0001); randomisation_month, local hour/minute/weekday have no prognostic meaning, cannot extrapolate: ablate time vs country; country legitimate but partly encodes measurement. 5. Median delay 19 h, 16% within 6 h, thrombolysis 14 patients: pre-reperfusion prognosis (named). 6. Subtype vs deficits: not a gap (USE-6), subtype adds -0.0004.

Unit/split: one row = one prognosis; hospital hold-out = new unit (USE-10); later patients at known hospital untested.

Would use for dead / dead-or-dependent if calibrated; EXPDD AUC 0.788 vs model 0.815; distrust recovered vs not recovered and country/calendar reliance.

Changes: reword question; name missing prior-function/severity in fit_reason; note self-report/country variation; ablate time vs country, drop time-of-day/month if they carry signal.

Metric: log loss is proper, per patient (MET-1, MET-8); no threshold (MET-6/7); but treats 4 classes as unordered; prefers ranked probability score (none in metrics.md), else log loss on dead-or-dependent; keep log loss over AUC (calibration; heart_disease, gusto precedents; MET-8/11).

No model fitted.

</details>

<details><summary>Blind reviewer</summary>

**Blind reviewer (IST), 2026-11-30 — opened no file outside the clean room**

Verdict: include with small changes; real prognosis task, moderate signal, no leakage, hospital grouping sensible.

1. Outcome measured differently by country, country is a feature: postal questionnaire, phone in Italy; "not recovered"/"dependent" self-reported and adjacent; UK dependent 52% / not recovered 11%; USA 32% / 46% / dead 4%; Finland not recovered 48%, dead 6%. LightGBM GroupKFold(3) by hospital: log loss 1.118 vs prior 1.323, OvR AUC 0.744; without country 1.144 / 0.724; country alone 1.290 / 0.600. Most errors dependent vs not recovered (1,825 not-recovered predicted dependent). Change: document; optionally ordinal or binary dead-or-dependent variant (AUC 0.814).

2. `hospital` integer id left among features (grouping key; unseen in test): drop from features, keep for split (1.1167 vs 1.118).

3. `randomisation_month` stored as datetime64: many pipelines fail or drop it: convert to months since 1991-01 or drop.

4. local_minute (and hour/weekday) noise, not leakage; trial arms legitimate, add almost nothing (1.1182 without); 1990s care, no thrombolysis.

5. Missing values structural and plausible: infarct_visible_on_ct NaN exactly when no CT (6,373 rows); AF / aspirin NaN in 981 rows each (pilot not coded); "can't assess" own category; ranges plausible; no duplicates; no weight.

Fine: no 14-day/follow-up variables; 464 hospitals (median 23, max 524).

Could not check: DataShare record and the correction (Trials 13:24) behind login; handling of 0/9 codes beyond count; corrected release used; follow-up outside UK/Italy; raw column mapping.

</details>

<details><summary>Task gamer</summary>

**Task gamer (IST), 2026-11-30**

Verdict: could not game. Honest: prior 1.3230; untuned LightGBM 1.1284 (1.1205-1.1403); tuned (800 trees, lr 0.01, 15 leaves, min_child 100, colsample 0.7) 1.1113. Noise floor (random column): mean -0.0005..+0.0009, single splits ±0.0035.

Exploit 1: hospital-level aggregates over all rows incl. test (size, mean age/BP/delay/month, case-mix shares, first month): 1.1252 untuned (gain 0.0033, -0.0033..+0.0080); tuned 1.1113 (gain 0.0001, within noise). Deployed model lacks it. Fix: none needed; optionally drop `hospital` from data.parquet. Size alone / size+start month worse (+0.0026 / +0.0018); case mix 0.0000.

Flaws hurting honest model: none; tuning gains 0.017 on every split.

Signals a deployed model has: "can't assess" deficit count tracks severity (format/missingness features 1.2713 vs prior 1.3230; dead 15% with 0 codes vs 58% with >=4); NA flags carry little (1-4 points). Country worth 0.025 (drop -> 1.1536, worse 9/9): not recovered UK 10.6%, Sweden 34.9%, Italy 26.7%; dependent UK 51.8%, Poland 23.8%: probably follow-up assessment differences as much as patients; to settle find per-country 6-month method.

Nothing found: row order (flat deciles; next-row agreement 0.2857 vs 0.2848; position -0.0001); copies (0 duplicate feature rows); formats (round BP/hours/ages within 1-2 points); time columns (drop costs 0.0009, noise); post-prediction columns none; no global transforms; no weight.

Web: PMC3104487 (19,435; OCCODE 0/9 missing -> 19,285 consistent); pilot 984 no AF (981 NAs); 2012 correction PMC3320519 concerns event dates (absent); heparin H harmonised; no leak threads.

Could not check: per-country 6-month method; distribution of the 150 dropped rows; subgroup gains.

</details>

<details><summary>Precedent checker</summary>

**Precedent checker (IST), 2026-11-30**

Read: definition, record, builder report, register (6,138 decisions), siblings, Cases tables TP-4, TP-11, USE-6, PROV-6, SEL-14, SEL-18. No models.

1. Keep this record; sibling international_stroke_trial No/Duplicate (PROV-6): consistent (cleanup flag 2026-10-31; Lennart CC 2026-11-02 keeps one record, four classes).

2. Four ordered classes, log loss fallback (MET-1, MET-8): consistent with written reason. Tension: nci_aids_antiviral_screen made binary "following the default usage of the field" (Lennart CC 2026-11-02, MET-4); here the default would be dead-or-dependent; IST's CC 2026-11-02 (Lennart: "it is fine and does not matter too much") sets it apart; no reflection prompt.

3. Clinician grading as input (USE-6, TP-4): consistent. gusto keeps Killip (Andrej 2026-11-26); breast_cancer_prediction treated BI-RADS read as valid input (SEL-14; Lennart 2026-10-15, confirmed 2026-11-30); hepatitis_survival_prediction kept physician_prognosis (Andrej 2026-11-10). 2_month_survival_rate_prediction dropped physicians' estimates (USE-6, 2026-10-26) but there the source set the model beside the physician; IST names no such task. Apart from retired breast (read rates matched LightGBM log loss 0.0263 vs 0.0261, model ahead 17/30): here models beat subtype x consciousness rates by 7.9-9.8% on 9/9 folds; TP-4 step 1 met (Six Simple Variables needs prior independence and living alone, absent; from memory). TP-11: EXPDD 0.788 vs 0.815, in line.

4. Trial arms as inputs: consistent (gusto keeps tx, Andrej 2026-11-25). Gap: GUSTO checked baseline balance by arm (found ttr changed by treatment); IST has no counterpart; IST baseline is pre-randomisation by design: a nicety.

5. Hospital-grouped split, UnseenGroup, L-PLACE.groups: consistent (heart_disease by hospital, Andrej 2026-10-21; gusto by region because no hospital id). Country stays an input (new hospital's country known). "Later period at known hospital untested" is inherent: an acceptance next to the decision, not a new issue.

6. EXPDD/EXPD6/EXPD14 dropped (LEAK-27), 14-day and 6-month columns dropped (LEAK-10): consistent.

7. No `Outdated` marker: DEPARTS without written reason. gusto (Yes, Andrej 2026-11-26) carries Outdated for 1990-93 care; also cirrhosis_patient_survival_prediction (2026-10-15, 11-05), heart_disease (2026-10-21), question on bcsc_risk_estimation (2026-11-27); the 2026-11-30 screening said "dated care (Outdated as a note)". Options: a no marker (relation holds, only absolute risk moved; same argument applies to GUSTO which got it) / b Outdated as a note (SEL-18) naming what replaced the care (thrombolysis, thrombectomy, NIHSS). Recommendation b.

Drift: none found; no third exception; no amendment due.

</details>

<details><summary>Advocate</summary>

**Advocate opening brief (IST): ship with text fixes only**

1. No leaks, cannot be gamed: randomisation-form inputs only (LEAK-10), EXPDD etc. out (LEAK-27); leak probe clean (best single 0.618 age, NA <= 0.529, no copies); gamer 0.0001 vs tuned (noise ±0.0035); blind "include with small changes".

2. Split right (L-PLACE.groups, UnseenGroup; heart_disease): hospital 1.113, IID 1.104, later windows 1.121; month adds nothing (±0.0005); new country untested (country-held-out 1.181): accepted note in split text (SPLIT-32), not an issue.

3. Real signal (TP-4, TP-11): 15.9% over prior; beats subtype x consciousness rates 7.9-9.8% on 9/9; dead-or-dependent AUC 0.815 vs EXPDD 0.788; all classes every fold, smallest 877 (MET-2).

4. Metric fits: log loss fallback (MET-1, MET-8); RPS not in metrics.md.

5. Country/self-report: concede class mix varies (UK dependent 51.8% vs Poland 23.8%; Sweden not recovered 34.9%); country worth 0.025-0.028; but known at prediction, not a leak; dropping costs 0.025 (9/9) and leaves labels; not just Italy (Sweden, NL, Spain postal); 4 classes = curator decision (Lennart CC 2026-11-02); targets as recorded. Fix: note country partly stands for assessment (USE-5); dead-or-dependent a curator option.

6. Subtype: program-derived (98.7%), redundant not a leak (-0.0004): fix wording, keep; CLEAN-22 drop = curator's choice.

7. Accept now: question -> "suspected acute stroke" (599 haemorrhage, 420 not stroke); duplicate note also differs in local time; local_weekday numeric (CLEAN-14); Outdated as a note naming thrombolysis, thrombectomy, NIHSS (SEL-18; gusto Andrej 2026-11-26); fit_reason names missing pre-stroke dependency and severity score (USE-8).

Provenance: ODC-By; DataShare 403 is access not licence (Wayback same sha256); claims 22 hold / 3 wording / 2 untested; none blocks.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal (IST)**

Agree on every remedy; nobody asks to exclude or change target/split/metric.

1. Country: facts and remedy conceded (name in predicted and fit_reason with UK .27/.52/.11/.10, Poland .30/.24/.21/.26, Sweden .12/.29/.35/.23, ~0.03); accepts curator item (a) four classes + note (rec.) / (b) dead-or-dependent (0.814). Disputes rating it a Must failure (USE-5): mechanism untested (no method column; postal Sweden/NL/Spain like phone Italy; part may be case mix); curator chose four classes (Lennart CC 2026-11-02); both land on (a): strength label changes no decision.

2. Wrong facts conceded (suspected acute stroke; subtype program-derived 98.7%, kept -0.0004).

3. Missing core predictors in fit_reason conceded (prior mRS/pre-stroke dependency, living alone, NIHSS/GCS; USE-8).

4. Outdated note conceded (gusto, cirrhosis, heart_disease; SEL-18).

5. New country untested conceded: time basis + split text, 1.181 vs 1.113 (SPLIT-32), accepted warning not issue.

6. local_weekday numeric conceded (CLEAN-14); local time columns kept with trial-artefact note conceded. Disputes `hospital` reaching features: Grouping(on="hospital"); from_definition gives 27 features with hospital as group; split auditor confirms; `hospital` sits in _feature_types categorical (line 256) only setting dtype; kit artefact; gamer worst case 0.0001. Mildest fix: remove hospital from the categorical list (tidying).

7. Smaller claims conceded: duplicate pair also differs in local hour/minute/weekday; OCCODE 2 add 421 FRECOVER Y; mark follow-up method and article CC BY not re-read or read; 467 vs 466/464 record-only.

Leaves: ship after text fixes 2-7 with one curator item (issue 1, (a) rec.). No new facts; no second round.

</details>

<details><summary>Critic</summary>

**Critic opening brief (IST): ship only after changes; no exclusion point**

1. Target not the same in every country for 3 of 4 classes (USE-5, Must): only dead measured identically; UK .27/.52/.11/.10, Poland .30/.24/.21/.26, Sweden .12/.29/.35/.23; country worth 0.025-0.030 (drop -> 1.1536, 9/9); most errors dependent vs not recovered; no method column. No target change asked (Lennart CC 2026-11-02). Remedy: name it in `predicted` and `fit_reason` with per-country shares and 0.03 gain; curator decision item: (a) four classes + note (rec.) or (b) dead-or-dependent (AUC 0.814).

2. Two stated facts wrong (USE-8 Must): question "acute ischaemic stroke" -> "suspected acute stroke" (~600 haemorrhage, ~420 not stroke); curation_comments "physician's classification" refuted: subtype program-derived (no deficit+consciousness group with two subtypes; 18,660 in groups >=2; GBM 98.7%): say "program-derived, nearly determined by deficits and consciousness"; keep (0.0004).

3. fit_reason omits missing core predictors (USE-8 Must): pre-stroke dependency/prior mRS, living alone, NIHSS/GCS: name them.

4. Outdated marker missing against precedent (SEL-18 Should): gusto (Andrej 2026-11-26), cirrhosis, heart_disease; pre-thrombolysis (14 thrombolysed), pre-thrombectomy; screening said "Outdated as a note"; add with what replaced the care.

5. Split text omits untested new country (SPLIT-32): 1-3% test rows per fold from absent countries; country-held-out 1.181 vs 1.113, 4x spread; keep hospital split, add to time_basis/split text.

6. Feature types (CLEAN-14 Should): local_weekday numeric (1 = Sunday likely; local-day estimate); `hospital` listed categorical in _feature_types and reaches the participant kit: ensure it ships only as group column; local hour/minute/weekday no prognostic meaning (drop 0.0009) but CLEAN-22 bars dropping for that: keep with a trial-artefact note.

7. Smaller wrong claims: duplicate pair also differs in local hour/minute/weekday; OCCODE 2 also includes 421 FRECOVER Y besides 128 dead; follow-up method (Lancet 1997) and article CC BY not re-read: mark or read; record 467 hospitals vs file 466 / 464 with outcome (record-only).

Concedes: no leak; trial arms and month legitimate; hospital grouping right; log loss fallback acceptable; hospital aggregates gain nothing.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal (IST)**

Verdict agreed: ship after text and type fixes; nothing excluded; no target change.

Conceded: advocate 1 (no leak/not gameable: 0.618, gamer 0.0001 vs ±0.0035); 3 (signal 7.9-9.8% 9/9; 0.815 vs 0.788); 4 (log loss fallback; RPS absent); 2 + own 5 (new country untested is an acceptance in split/time_basis text with 1.181 vs 1.113, SPLIT-32, not a new item); 6 (subtype program-derived 98.7%, fix wording, keep; drop curator's choice); 7 (suspected acute stroke, duplicate note, local_weekday numeric, Outdated note SEL-18, missing prior function/severity in fit_reason USE-8). Own point 6 `hospital` withdrawn: group column, container drops it; kit artefact.

Open: 1. Country/self-report: substance agreed (USE-5 note); disputes that "targets as recorded" settles it: USE-5 (Must) asks how the label was built; non-death classes shift with assessment habit = known gap needing a curator item: (a) four classes + note (rec.) or (b) dead-or-dependent; Lennart CC 2026-11-02 was on binary vs four classes, before this measurement (country ~0.03; UK not recovered 10.6% vs Sweden 34.9%): new evidence for the curator. 2. Unaddressed: OCCODE 2 also 421 FRECOVER Y besides 128 dead (fix note); follow-up method and article CC BY not re-read (mark or read). Text fixes, not blockers. 3. Local hour/minute/weekday: short trial-artefact note; stay as features (CLEAN-22). "None blocks" agreed.

</details>

<details><summary>Mediator</summary>

**Mediator (IST), 2026-11-30 — no experiment (no fact disputed)**

Judgment record: Verdict ship after changes. Validity: SEL-3 holds (ODC-By); SEL-18 triggered: Outdated as a note (gusto, cirrhosis, heart_disease). USE-1 holds (approximate). USE-5 holds only with a note (non-death classes self-reported, graded differently by country; issue 1). USE-8 triggered: wrong question, wrong subtype note, incomplete fit_reason (fixed in text). LEAK-10, LEAK-27 hold. SPLIT grouped by hospital, L-PLACE.groups, UnseenGroup holds; SPLIT-32 new country untested = accepted warning. PROV-6 holds. Value: TP-4, TP-11 hold (7.9-9.8% over subtype x consciousness 9/9; 0.815 vs EXPDD 0.788); MET-1/MET-8 log_loss fallback; every fold scorable (smallest 877). Quality: CLEAN-14 local_weekday numeric; CLEAN-22 local time columns and subtype stay. Weighed: size +, real clinical use +, dated care -, non-death classes vary by country -. For the curator: issue 1.

Changes now (no decision): 1 question -> "after a clinically suspected acute stroke" (~600 haemorrhage, ~420 not stroke, 983 unknown among outcomes) (USE-8). 2 subtype note: computed by the randomisation program (no deficit+consciousness group with two subtypes; GBM 98.7%); keep column (0.0004; not exact copy) (USE-8, EV-2). 3 fit_reason names missing prior mRS, living alone, NIHSS/GCS (USE-8). 4 predicted + fit_reason: dependent/not recovered/recovered from postal self-report (phone in Italy), shares vary by country (UK .27/.52/.11/.10; Poland .30/.24/.21/.26; Sweden .12/.29/.35/.23); country worth ~0.025-0.03, may encode assessment (USE-5). 5 split text + time basis: hospital in a country outside the trial untested (country-held-out 1.181 vs 1.113; 1-3% test rows from absent countries) — acceptance (SPLIT-32). 6 local_weekday numeric (cycle, probably 1 = Sunday, estimated day); one-line note local hour/minute/weekday are trial artefacts, kept (CLEAN-14, CLEAN-22). 7 remove `hospital` from _feature_types categorical (tidying; gamer worst case 0.0001). 8 small notes: duplicate pair also differs in local hour/minute/weekday; OCCODE 2 also holds 421 FRECOVER Y besides 128 dead; mark follow-up method (Lancet 1997) and article CC BY "per the record, not re-read" or read once. 9 Outdated as a note (SEL-18; gusto Andrej 2026-11-26) naming thrombolysis, thrombectomy, NIHSS. 10 record-only: 467 hospitals -> 466 in file / 464 with outcome; missing codes "8 or 9" not "0 or 9"; RDATE "Date of randomisation" not "(yyyy-mm)"; source_links handle 10283/128 vs files on 10283/124: browser check (human step).

Issue 1 for the curator: four classes or dead-or-dependent (P3, USE-5 Must; MET-4). Problem: only dead means the same everywhere; others shift with national follow-up habits; most errors dependent vs not recovered; no method column. Critic: country shares; country 0.025-0.030 (drop -> 1.1536, 9/9); Lennart CC 2026-11-02 predates measurement. Advocate: same high not-recovered in postal countries (Sweden 34.9%, NL 27.3%, Spain 27.2%), part may be case mix; curator chose four classes ("it is fine and does not matter too much"). Ruling: with change 4 (fit approximate + note naming the gap) the Must holds; framing is a weighing call. Options (a) four classes with note (both sides rec.) / (b) dead-or-dependent binary (AUC 0.814; trial primary; field default cf. nci_aids_antiviral_screen). Ruled out: dropping country. Would settle: per-country follow-up method (Lancet 1997 or protocol). No second issue (subtype drop changes no decision).

Gamer exploits mapped: hospital aggregates over all rows — LEAK-30 + grouping, new, 0.0001 tuned, none (change 7); can't-assess count — LEAK-10 holds, real signal, known (C level kept on purpose); country encodes assessment — USE-5, new to definition (builder issue 1), 0.025, issue 1 + change 4. Definition has no "Potential leak, kept on purpose" notes; only accepted warning meta_time_present_unused (info).

Agreed facts: 19,285 of 19,435 (150 OCCODE 0/9); 464 hospitals, 36 countries; 27 features; 22/41/20/17; no leaks (age 0.618, NA <= 0.529, no copies); hospital 1.113, IID 1.104, temporal 1.121, country-held-out 1.181; month ±0.0005; 15.9% over prior; trial drugs -0.0001, subtype -0.0004; RVISINF fixed (6,410 of 6,411); pilot AF/aspirin missing no signal (0.502); ODC-By, Wayback same sha256; claims 22/3/2.

Consistency: followed hospital grouping (heart_disease), trial arms + clinician grading as inputs (gusto, hepatitis_survival_prediction), EXPDD out (LEAK-27), one record (PROV-6). Corrected departure: Outdated (change 9). Tension with nci_aids_antiviral_screen (binary field default): new evidence -> issue 1 asks again. No drift, no third exception, no amendment.

</details>

<details><summary>Second round 2026-12-01: Mediator</summary>

**Mediator: international_stroke_trial_outcome (second round, 2026-12-01)**

I read every report, both briefs, both rebuttals, the decisions on trial, the record's review and the `dataset check` output, and I ran the decisive experiment.

**Judgment record**

```text
Verdict: ship after changes (text only); one weighing call for Lennart.
Validity: SEL-3 holds; SEL-18 `Outdated` as a note stands; USE-3 holds; USE-5 holds approximate with a note (rest it on
  USE-8, "a label definition the sources do not settle", not on diabetes_3's undocumented-construction route); USE-6
  holds for `country`; USE-8 triggered three times, all fixed in text (`use_case` "physician classified" is false;
  trial selection not named; no hospital transfer named in `use_case`); LEAK-10, LEAK-27 hold (EXPDD R² 0.998 from the
  form); SPLIT-3/SPLIT-32/SPLIT-33 hold (L-PLACE.groups reached independently; stationary reading flat
  +0.0013 ± 0.0054 vs floor 0.0019); PROV-6 holds.
Value: TP-4 holds (LightGBM 9.9-12.2% below subtype x consciousness rates, 9/9); TP-11 holds (beats EXPD 0.862 vs
  0.8945, 9/9); TP-7 met in substance, convention to be written (text); MET-1/MET-8 log loss fallback holds.
Quality: stale four-class ablations, a false Anomaly bullet, a misattributed quote and wrong ranges: fix.
Weighed: size +, real prognosis use +, beats the field's formula +, dated care -, dependency answer varies by country -.
For the curator: issue 1, a weighing call (C, `country` kept with a note, against F, `country` a non-feature).
```

**The decisive experiment: does `country` reorder methods?**

Setup: the shipped 9 hospital folds, three classes, log loss, thread caps of 2. The first three rows reuse the devil's advocate's t3 runs. kNN (k=150), MLP (128-64, early stopping), random forest and LightGBM with `country` as an integer code are new. Every family uses one configuration and none was tuned.

| Family | With `country` | Without | Worth | Worse without | Rank with | Rank without |
|---|---|---|---|---|---|---|
| LightGBM, country as int code | 0.8623 | 0.8840 | 0.0217 | 9/9 | 1 | 2 (tie) |
| Linear (one-hot) | 0.8624 | 0.8827 | 0.0203 | 9/9 | 2 | 1 |
| LightGBM tuned, native categorical | 0.8628 | 0.8840 | 0.0212 | 9/9 | 3 | 2 (tie) |
| MLP (one-hot) | 0.8680 | 0.8908 | 0.0228 | 9/9 | 4 | 5 |
| Random forest (one-hot) | 0.8698 | 0.8865 | 0.0166 | 9/9 | 5 | 4 |
| kNN (one-hot) | 0.8988 | 0.9081 | 0.0093 | 9/9 | 6 | 6 |

What it shows:
- **`country` is worth something to every family (9/9 folds each), but not the same amount.** The worth ranges from 0.009 to 0.023. The advocate's "lifts every method together" holds for the three leaders, not in general.
- **It reorders one pair.** With `country`, the MLP is ahead of the random forest (6/9 folds, mean 0.0018). Without it, the forest is ahead (8/9 folds, mean 0.0043).
- **It changes how far kNN trails.** kNN's distance to the leaders is 0.036 with `country` and 0.025 without.
- **It does not change the top three,** which sit within 0.0005 of each other either way.
- **Per-split rank agreement with and without `country`** (Kendall tau over the 6 families) averages 0.69, ranging from 0.14 to 0.97.
- **Caveat:** each family has one configuration, so part of the MLP/RF swap may be tuning.

Verdict on the disputed fact: the critic's withdrawn claim that rankings "largely track `country`" is not supported, because the leaders do not move. The advocate's claim that it "does not reorder" is also refuted. `country` changes the spread of the middle and bottom families by up to about 0.01, about the size of the gaps between them. So the third-family test does not settle issue 1, but it changes what the note must say.

**Blind reviewer vs column auditor on `hospital`: both are right about what they saw.**
- The clean-room `data.parquet` has 29 columns, including `hospital` as int64. Its `task.json` lists `hospital` under `group_columns`. The blind reviewer, who never saw the definition, read it as a feature ("28 features").
- The definition excludes it: `feature_cols` has 27 columns and no `hospital`, and `dataset.py` line 216 says "the group column, never a feature".
- No change is needed. The first panel's critic had withdrawn the same point.

**Changes to make now (no decision needed)**

1. **Reword `use_case`** (USE-8, Must, a wrong fact). Remove "the stroke physician has … classified the stroke". Say instead that the physician examines and grades consciousness, and the randomisation program computes the subtype. Also add the clause that the model serves hospitals outside the trial (SPLIT-32).
2. **Drop the "clinical decision correction" framing** in the record's screening and assessment (USE-6 does not apply: the baseline is an exam lookup, not a clinician's estimate). Ship the dataset as plain multiclass prognosis. The PR-level consequence, that this dataset does not fill #169's correction gap or replace `breast_cancer_prediction`, is information for Lennart, not an issue.
3. **Write the convention into the Target bullet** (TP-7, Must; CLEAN-17): IST's primary outcome, dead or dependent (Sandercock 2011), with death split out, which roughly matches mRS 6 / 3-5 / 0-2. Keep the 1.2% recovery-boundary measurement as support. Precedents: nci_aids_antiviral_screen and sarcoma.
4. **Name the trial selection in `fit_reason`, and in `row` too** (USE-8, Must): ischaemic strokes with no clear indication for or against aspirin or heparin.
5. **Replace the quote in `grouping.definition`** (EV-2). Its text is not in Sandercock 2011. Drop it, or use the paper's own line ("the least biased assessment of the patient characteristics is that recorded at baseline"). Close the record's open `Split:` item (L-ORDER.windows) by citing the tree's both-place-and-time rule.
6. **Fix numbers and text** (EV-2):
   - unseen-country share: "1-5% (2.4% on average)";
   - country held out: "0.89-0.93 depending on where the UK falls";
   - delete the Anomaly bullet ("1992-1996" is false; the paper says 1991-1996 with the pilot in 1991-1993);
   - TP-4 wording: "LightGBM's loss 10-12% below the rates', 9 of 9";
   - the stale "four classes" ablations become three-class (subtype +0.0002, time -0.0006);
   - Poland 46 → 47;
   - footnote that 157 "dependent" labels (0.8%) are the source's imputation: 128 deaths on days 184-567 and 29 FDENNIS U;
   - `Entities: Recur`: note that what recurs is the hospital (a group), or drop the tag;
   - the "35.4% against 32.4%" country-recovery figure is 33.1-34.5% on re-measure.
7. **Trial arms:** keep both, with one sentence in `known` or `fit_reason` that they are trial allocations with no counterpart outside the trial. Worth +0.0002; follows gusto `tx` and cirrhosis `Drug`. The column auditor offered "drop" as an equal option, but both debaters and the precedents agree on keep.
8. **`country` note in `fit_reason` and the README, whatever issue 1 decides.** Both sides agreed to the first three items; the last is new from the experiment:
   - `country` is worth about 0.02 log loss;
   - about 84% of that sits on the dependency boundary;
   - it is about 0.020 of the 0.032 lead over a 10-input clinical regression;
   - it may partly encode each country's follow-up habit;
   - its worth differs by method (0.009 for kNN to 0.023 for an MLP).
9. **Optional:** name EXPDD in the notes as the trial's own baseline formula (AUC 0.788 against 0.816), as the practitioner suggested.
10. **Regenerate the README** (`readme.diff` already adds the new "A score counts only from a model fitted on each split's training rows" line) and re-run `dataset check`.

**Past decisions**

| Decision | Ruling | Basis |
|---|---|---|
| Issue 1, C (three classes, `country` kept), Andrej 2026-11-30 | **reopen** (weighing) | Andrej's one stated reason against F ("implicit exploitation") falls: the other inputs name the country at 33.1-34.5% against 32.4% for always guessing the UK. The three-class merge itself stands. |
| Merging OCCODE 3+4 | stands | Recovery boundary 1.2% over its shares; `country` alone 0.6807 beats all features 0.6823 |
| Hospital-grouped split, `UnseenGroup` 3x3 | stands | Tree walk reached independently; IID gap 0.006; stationary reading flat |
| Log loss fallback | stands | MET-8; no ordinal metric exists in metrics.md |
| 150 rows dropped; 128 late deaths kept as dependent | stands | All 128 died on days 184-567 |
| Post-randomisation columns and EXPD* left out | stands | LEAK-10, LEAK-27; EXPDD R² 0.998 |
| Subtype, time columns, trial arms kept | stands | CLEAN-22, USE-6; the numbers are stale (change 6) |
| `use_case` "physician classified the stroke" | **falls** | The subtype is program-computed: 0 of 18,660 keyed groups hold two subtypes, 99.7% predictable |
| "Clinical decision correction" framing | **falls** | The baseline is an exam lookup; age + consciousness + deficits gives 96% of the gain |
| `Outdated` as a note | stands | SEL-18 |

**Issues for the curator**

**1. Keep `country` as a feature (C) or make it a non-feature (F)?** (P3; USE-5 against USE-6, both Must; a weighing call.)
- **Problem:**
  - The dependency answer is a postal self-report (by telephone in Italy).
  - Across countries it is overdispersed 33.3, against 13.7 for recovery and 9.6 for death.
  - About 84% of `country`'s worth sits on that boundary.
  - Whether the country effect is case mix and care or answering habit cannot be measured: FMETHOD is not in the file, and the Lancet 1997 report has not been read.
- **Effect:**
  - `country` is about 0.020 of the 0.032 lead the best models hold over a 10-input clinical regression.
  - Across six families its worth ranges from 0.009 to 0.023. It swaps MLP and random forest and narrows kNN's gap by about 0.01. It leaves the top three unchanged.
- **Not a rank conflict.**
  - USE-6 makes `country` a legitimate input, because a new hospital's country is known at admission. Precedents agree: early_learning_predictors and ai4d_lab_tanzania_tourism (Lennart), economic_well_being (Andrej).
  - USE-5 holds via the approximate note.
  - Neither Must forces F. F would be a departure from USE-6 that needs a fact setting the case apart: "the feature also carries how the label was collected", as early_learning_predictors' dropped `id_enumerator` did.
  - Whether that fact applies is unmeasured, so this is a weighing call. It goes to Lennart and is not settled by rank.
- **Best evidence for C** (advocate):
  - `country` is a real place known at prediction.
  - F leaves the label noise in place.
  - Within-UK hospitals are also overdispersed (11.5), and no input captures that.
  - F costs 0.022, 9/9 folds.
- **Best evidence for F** (critic and devil's advocate):
  - The country effect sits on the self-reported boundary, not on death (0.0033).
  - Dropping `country` removes the habit rather than hiding it (33-34.5% vs 32.4%).
  - `country` changes the spread between some families.
- **Options:**
  - **C, implemented:** keep, with the extended note (change 8).
  - **F:** `NonFeature("country", "proxy", …)`, rewrite `fit_reason`.
  - **D:** dead only. Neither side presses it, and USE-5's "at the resolution they act on it" goes against it.
- **What would settle it:** the follow-up method and its timing per country (Lancet 1997 or the protocol), or the country gain with Italy left out against Italy versus the rest.
- **Recommendation:** C with the extended note. The rules favour keeping an input known at prediction. The reorder the test found is in the middle of the field and small, and F's case rests on a mechanism nobody has measured.
- **Reflection:** the earlier answers measured `country`'s share of each boundary's gain over the class shares. Nobody measured the absolute dispersion or its share of the margin between methods, and Andrej's stated reason against F did not reproduce. The choice now rests on USE-6 instead.

There is no second issue. TP-7, the trial arms and the correction framing are agreed text changes (changes 2, 3 and 7).

**Task gamer's exploits** (the definition has no `Potential leak, kept on purpose:` notes and no accepted warnings beyond the info `meta_time_present_unused`):
- **Hospital-level feature averages:** LEAK-33/grouping; known from round 1 (0.0001), now +0.0009 (range -0.0035 to +0.0043). Within the noise of a random column (±0.0003 to 0.0007 on the mean), so not an issue.
- **Format flags** (BP, age or minute rounded; missing flags): LEAK-10 holds, CLEAN-11 digit preference as recorded. New, +0.0004, within noise; a deployed model sees the same form. Not an issue.

**Agreed facts**
- 19,285 rows, 464 hospitals (1-524 patients each), 36 countries, one country per hospital.
- 27 features, all from the randomisation form; `hospital` is the group only.
- Target matches raw OCCODE on 100% of rows: 22/41/37%; 150 OCCODE 0/9 rows dropped.
- No copies across splits; rows shuffled; no exploit beyond noise.
- `country` worth 0.020-0.022 for LightGBM and linear, 9/9 folds. On three classes the subtype and time columns are within noise and the trial arms are worth +0.0002.
- TP-4 9.9-12.2% below the rates on 9/9 folds; beats EXPD 0.862 vs 0.8945 on 9/9.
- Unseen-country test rows 0.6-4.9% per fold; country held out 0.89-0.93.
- The Anomaly bullet and the `grouping.definition` quote are false.

**Consistency with precedent**
- **`country` kept under a hospital group:** follows early_learning_predictors, ai4d_lab_tanzania_tourism and economic_well_being. F would need the `id_enumerator` fact; the curator decides whether it applies.
- **Hospital vs region:** gusto_i_mi_mortality holds out regions; IST is set apart because GUSTO has no hospital key.
- **Label kept as approximate:** diabetes_3 and chicago_traffic_crashes. The note should cite USE-8, since the label's construction here is documented and only the country variation is open. Set apart from xente.
- **Class merge:** nci_aids_antiviral_screen and sarcoma, once the convention is written in (change 3).
- **Trial arms:** gusto `tx` and cirrhosis `Drug`.
- **Metric:** biogeographical_ancestry_prediction.
- No recommendation departs from a precedent. No drift in Andrej's USE-5 calls.

**For the knowledge skills (span datasets, not issues)**
- **USE-5 amendment (proposed):** when a label's meaning varies by site and a feature names the site, measure the feature's absolute dispersion by boundary and its effect on the spread between methods (at least three families) before accepting the approximate note. Also say whether a documented label that varies by site falls under USE-5's approximate route or USE-8.
- **metrics.md gap:** there is no ordinal proper score (ranked probability score) for ordered multiclass targets. The practitioner preferred it, and on this data it ranks models much as log loss does (0.150 vs 0.202).

</details>

<details><summary>Second round 2026-12-01: Devil's advocate</summary>

**Devil's advocate: international_stroke_trial_outcome (second round, 2026-12-01)**

I reran everything on the shipped frame and the shipped 9 hospital folds. My frame matches raw OCCODE on 100% of rows.

**Bottom line:** The one debated decision (issue 1, option C) is weakened. Every measure I ran puts the dependency boundary it kept as the most country-bound boundary of all. Two more problems were missed:
- **The method gap is mostly `country`.** About two-thirds of the full models' lead over a simple 10-input clinical model comes from `country`, the column suspected of carrying how each country answered the follow-up.
- **This is not a "clinical decision correction" task.** The TP-4 baseline is not a clinician's assessment.

The split, the metric, the dropped rows and the columns left out all stand.

**Part 1: overlooked problems (confirmed)**

**O1. The methods' lead over a simple clinical model is mostly `country` (P3/USE-5 into P6). Nobody asked.**
- **Test (t2, t3; log loss, 9 folds, three classes):**

| Model | Log loss |
|---|---|
| Class shares | 1.0678 |
| Consciousness rates | 0.9937 |
| Subtype x consciousness rates (TP-4 baseline) | 0.9646 |
| Logistic regression (LR) on age + subtype + consciousness | 0.9178 |
| LR on age + consciousness + 8 deficit flags (10 inputs) | 0.8936 |
| The trial's own EXPD6/EXPDD as three classes | 0.8945 |
| Linear, all features except `country` | 0.8827 |
| Linear, all features | 0.8624 |
| Tuned LightGBM, all features | 0.8628 |
| Tuned LightGBM without `country` | 0.8840 |

- **What it means:** the best models lead the 10-input LR by 0.032. Of that, 0.020 is `country`; LightGBM is worse without it on 9 of 9 folds, and so is linear.
- **Where `country` helps (t6, chain-rule split of the log loss):** 0.0170 of its worth is on the dependent-vs-independent boundary and 0.0033 on dead-vs-alive (84% dependency; worse without on 9 of 9).
- **Effect on the task:** method rankings on this dataset will largely track how a method uses a 36-level column whose effect sits on the self-reported boundary.
- **Reflection:** a question nobody asked. The review measured `country`'s share of the gain over the class shares (about 10%), never its share of the margin between methods, which is what a benchmark ranks on.

**O2. The TP-4 baseline is not a clinician's assessment, so this dataset does not fill the "clinical decision correction" gap (P2/P3, USE-8).**
- The subtype is computed by the randomisation program. No group of patients with the same deficits and consciousness holds two subtypes, and a model predicts it at 98.7% (column audit, kept in the notes). Consciousness is a 3-level exam grade. Neither is a decision or an outcome estimate, unlike a triage level (`nhamcs_ed_death_after_triage`) or a survival estimate (`support_physician_survival_estimate`).
- **The baseline adds little:** subtype x consciousness reaches 57% of the untuned LightGBM's gain over the class shares. Adding age gives 83%; age + consciousness + deficits gives 96%. The "correction" is ordinary prognosis from exam items.
- **Wrong fact in the definition:** `use_case` and the README still say the model works "once the stroke physician has … classified the stroke". The curation notes say the program did. This contradicts the definition's own notes (USE-8, Must, a wrong fact).
- The 2026-11-30 screening said the same ("graded exam findings rather than a decision"), and nothing acted on it.
- **Options:**
  - (a) Ship as a plain multiclass prognosis task. Fix `use_case` (no physician classification), and stop counting it toward the correction gap or as a replacement for `breast_cancer_prediction`. Pro: true to the data. Con: the PR's gap-filling claim shrinks.
  - (b) Keep the framing. Con: it rests on a wrong fact.
- **Recommendation:** (a).
- **Reflection:** evidence read but not acted on. The program-derived subtype was found and the notes were fixed, but the framing that depends on it was not revisited.

**O3. The dependency answer also varies between hospitals inside the UK (t4). New fact, supports O1.**
- Overdispersion of observed against expected (model without `country`) across UK hospitals with at least 40 patients:
  - dependency: 11.5;
  - death: 1.7;
  - Italian hospitals (telephone interviews by trained researchers): dependency 2.9.
- The UK alone is +12.7 points more dependent than predicted (z = +19).
- This is circumstantial (EV-6), since the follow-up method and source columns are not in the file. But it points to local follow-up practice on the postal boundary. Within-country this is noise; across countries it is something a model can learn.

**Gaps I looked at and found sound**
- **Deaths after six months:** the 128 OCCODE 2 patients with FDEAD Y all died after day 183 (day 184–567, t1). Of all 129 deaths after day 183, the source codes 128 as dependent and 1 as dead, so the rule is consistent (dead = within about 6 months). The note could say "all died after day 183". One oddity: a Dutch patient is OCCODE 2 with a discharge-form death on day 8 but follow-up FDEAD N and dependent Y. Negligible.
- **Dropped rows (OCCODE 0/9):** no follow-up answers at all (FDEAD missing or U). Dropping them is right.
- **Follow-up timing by country:** median day 182–205 in the 10 largest countries. No country-specific timing artefact.
- **Trial's own prediction (TP-11) for three classes:** EXPD6/EXPDD scores 0.8945 against the best model's 0.862. Methods win on 9 of 9 folds by 0.033 (3.9%), even though EXPD may be fitted on these rows.
- **The data paper (PMC3104487, re-read):** postal questionnaire, Italy by telephone and blinded. The primary outcome is "dead or dependent". It names no three-class endpoint and does not describe the EXPD model. FMETHOD and FSOURCE are absent from the file (confirmed against the header).
- **DOI:** `https://doi.org/10.7488/ds/104` redirects (302) to handle 10283/128. The files are on 10283/124. DataShare and the Wayback Machine were unreachable to me, so this stays a human browser check.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| Issue 1: three classes (C), `country` kept | Andrej, 2026-11-30 (AI went A→C→F→C) | It drops the smaller country artefact (recovery) and keeps the larger one (dependency); D or F are cleaner | Overdispersion by boundary across countries (t4); `country` worth by boundary (t6); share of the method margin (t3) | "Dependency 17.8% gain, country 20.6% of it" vs overdispersion: dependency 33.3, recovery 13.7, death 9.6; 84% of `country`'s 0.020 is on dependency; `country` = 0.020 of the 0.032 margin | **weakened** | USE-5 (Must), P3 |
| Three classes as an endpoint ("not published") | AI con in issue 1 | — | Paper re-read | Primary = dead or dependent; three classes = that outcome plus death, nested. The con is minor | stands | USE-5 |
| `country` kept as a feature (vs F) | Andrej, 2026-11-30 | Same as issue 1 | t3 | 0.867/0.889 recorded; 0.8628/0.8840 tuned LightGBM, 0.8624/0.8827 linear (9/9) | weakened (part of issue 1) | USE-5 |
| TP-4 passed against subtype x consciousness | AI/Andrej | The baseline is not a clinician's call; a simple clinical model is closer | t2/t3 | 10.0–12.1% recorded vs 7.0–10.9% (untuned LightGBM) and 12.0% (best); 10-input LR 3.8% behind best, 9/9 | stands for TP-4 (methods beat it); the framing falls (O2) | TP-4, USE-8 |
| `use_case` text: "physician … classified the stroke" | applied 2026-11-30 | The subtype is program-computed | Notes and column audit | — | **falls** | USE-8 (Must) |
| Hospital-grouped split, `UnseenGroup` | Andrej CC 2026-11-30 "checked and kept" | Country held out, or temporal | Probes: grouped vs IID gap 0.006 AUC; country held out 0.926 stated in the text | — | stands | SPLIT-3, SPLIT-32 |
| Log loss fallback, unordered | Andrej CC 2026-11-30 | Ranked probability score for ordered classes | metrics.md has no ordinal metric | — | stands | MET-1, MET-8 |
| 150 rows without outcome dropped; 128 late deaths kept as dependent | definition | — | t1, t1b | Counts match; all 128 died after day 183 | stands (sharpen the note) | USE-5 |
| Post-randomisation columns and EXPD* left out | definition | — | Header vs codebook | — | stands | LEAK-10, LEAK-27 |
| Subtype, local time and month kept | definition | Ablation numbers are four-class | Notes check | The notes still cite "0.0004 on the four classes" and "0.0009 … on the four classes" | stands, numbers stale | CLEAN-22, EV-8 |
| `Outdated` as a note | panel | — | — | — | stands | SEL-18 |

**Issue 1 in full (weakened)**

- **Case against:** C was justified as "drop the boundary that mostly measures the country, keep the one the patient explains". That reasoning uses the country's share of each boundary's model gain. Measured directly, the dependency boundary carries the largest unexplained country deviation of any boundary (overdispersion 33, against 14 for recovery and 10 for death). It carries 84% of what `country` is worth, and `country` makes up most of the margin that separates methods (O1). The panel's own point, that this boundary "moves most between countries", was never answered by C.
- **Options:**
  - **C, as decided:** three classes with `country`. Pro: the functional outcome, multiclass, ordered. Con: a large part of the method differences rests on a country-specific self-report.
  - **F:** three classes, `country` not a feature. Pro: no input carries the habit. Con: costs about 0.020 of real case-mix signal, and the labels stay noisy by country. Andrej's worry about implicit exploitation rests on the AI's 35.4% vs 32.4% country-recovery figure, which I did not rerun.
  - **D:** dead at six months, binary. Pro: the only boundary measured the same everywhere (`country` worth 0.0033). Con: loses dependency, which the use case acts on, and the multiclass task.
  - **A (four classes) or B (dead or dependent):** both keep the dependency boundary. A also adds the recovery noise. Neither fixes the problem.
- **Recommendation:** reopen issue 1 for Lennart as F against C, with D as the strict choice. If C stays, the README should say that most of the gap between methods comes from `country`.
- **Reflection:** the earlier answers measured each boundary's "country share of the model's gain over the shares". That normaliser hides a large site artefact on a boundary the patient also predicts well. Evidence was missing: nobody ran the absolute dispersion test or measured `country`'s share of the margin between methods. USE-5 also misled. It allows `fit="approximate"` with a note when a label's construction "cannot be checked". This case needs it to also say: when a label's meaning varies by site and a feature names the site, measure how much of the method spread that feature carries before accepting the note.

**`use_case` wording (falls)**
- **Evidence:** the notes say the subtype is program-computed; `use_case` says the physician "classified the stroke". It contradicts the definition's own notes.
- **Fix:** reword `use_case` and the fit text. This should follow O2(a).
- **Reflection:** the panel fixed the notes but not the task summary.

**Small fixes (no decision needed)**
- Rerun or replace the stale four-class ablation numbers (subtype 0.0004, local time 0.0009) in `curation_comments`.
- Sharpen the late-death note: all 128 died on day 184–567.
- The DOI handle (10283/128 vs 10283/124) remains a human browser check.

</details>

<details><summary>Second round 2026-12-01: Claim audit</summary>

**Claim audit: international_stroke_trial_outcome (fresh panel, phase A, 2026-12-01)**

Tests ran on today's definition, loaded through `data_foundry.probes.inputs.from_definition(raw=True)`: 19,285 rows and the shipped 3 x 3 hospital splits. The paper was read in its Europe PMC full text (Sandercock 2011). Every model was LightGBM (300 trees, 15 leaves) with thread caps. I did not read the record's review or the decisions on trial.

**Verdict on validity.** No validity claim is refuted. What the shipped data predicts from is known at the prediction point, no row is a copy across the split, the target is the source's OCCODE, and the metric is computable and justified. What I refuted is wording, a range and two statements about the paper.

**Results**

| # | claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|---|
| 3, 14 | 19,285 patients, 464 hospitals (1-524), 36 countries, one country per hospital | task_summary.row, grouping | counts on df and raw | holds | 19,285; 464 (raw 466); sizes 1-524; at most 1 country per hospital (raw too) | EV-2 |
| 5 | 22/41/37% | predicted | value_counts | holds | 22.0/40.9/37.1 | |
| 6, 68 | country shares | predicted, issue 1 | crosstab on raw OCCODE | holds (Poland rounding) | UK 27.4/51.8/20.8; Poland 29.5/23.8/46.7 (written 46, rounds to 47); Sweden 12.4/29.4/58.2; the four-class rows for UK, Italy, Poland, Netherlands and Sweden all match | |
| 4, 29 | follow-up by post, telephone in Italy, blinded, 99% complete | predicted | full text of the paper | holds | "collected by postal questionnaire mailed directly to the patient, or (in Italy) by telephone interview ... blinded to treatment allocation"; "over 99% complete follow-up" | |
| 4, 6 (implied) | every non-death class is the patient's own answer | predicted, fit_reason | crosstab OCCODE x FDEAD/FDENNIS | qualified | 157 OCCODE-2 rows (0.8%) have no dependency answer: 128 have FDEAD Y with death dates on days 184-567 (after six months) and FDENNIS missing; 29 have FDENNIS U. The trial imputed "dependent" for them | USE-1, Weigh |
| 7, 21 | the features are known at the prediction point | known, curation | column audit against the codebook; leak probe | holds | only randomisation-form columns ship; no exact or near copies across 9 splits (leak.log); `hours_since_onset` runs 1-48 | LEAK-10 |
| 9, 18 | country held out scores 0.926 against 0.867 | split, time_basis | LightGBM, two country-to-fold assignments, 3 x 3 | direction holds, magnitude not reproduced | hospital split 0.859; country held out 0.898 (random assignment) and 0.891 (GroupKFold); folds range 0.844-0.983 depending on where the UK lands | SPLIT-32 |
| 17 | only 1-3% of a fold's test rows come from a country absent from its training rows | time_basis | share on the shipped splits | **refuted (range)** | 0.6-4.9% per fold, mean 2.4%; rep 1 fold 1 is 4.86% | EV-2 |
| 15 | months Jan 1991 to May 1996 | time_basis | min and max | holds | 1991-01 to 1996-05 | |
| 22, 66, 69 | EXPDD left out; ROC AUC 0.788 | curation | AUC; regress EXPDD on the shipped features | holds, and more | AUC 0.7878; EXPDD is a near-exact function of the randomisation features (out-of-fold R² 0.998), so it is a baseline prognostic score. Leaving it out is right | LEAK-27 |
| 24 | OCCODE 0 (97) and 9 (53) dropped | curation | raw counts | holds | 97 and 53 | |
| 25, 31 | dependence takes precedence; 421 recovered patients sit in OCCODE 2 | curation | crosstab | holds | OCCODE 2 x FRECOVER Y = 421; FDENNIS Y = 7,727 | |
| 26, 72 | the recovery answer is 1.1% better than its shares, and country explains more than everything else | curation | binary LightGBM among alive independent patients (7,160), hospital folds | holds | gain 1.2%; country alone 0.6807 beats all features 0.6823 and the shares 0.6908 | USE-5 |
| 27, 72 | the dependency answer is 17.8% better than its shares; country adds a fifth of that gain | curation | the same, among the alive (15,044) | holds | 18.4%; country's share of the gain 19.2% | |
| 72 | dead: 19.7% gain, country 3.0% of it | issue 1 | the same | holds | 20.3% / 2.6% | |
| 28, 76, 77 | LightGBM 0.867; subtype x consciousness rates 0.965; class shares 1.067; "10.0-12.1% higher", 9 of 9 | curation, PR body | the same models on the shipped folds | holds (wording) | LightGBM 0.859, rates 0.965, shares 1.068. LightGBM is 9.9-12.2% below the rates (as a share of the rates' loss), 9 of 9. The rates are 11.0-13.9% *higher* than LightGBM, so "higher" with 10.0-12.1% mixes the two denominators | TP-4 |
| 33, 75 | country is worth 0.02 log loss; worse without it on 9 of 9 | curation | drop `country` | holds | 0.859 against 0.881 (+0.022), worse on 9 of 9 | |
| 34, 74, 79 | without `country`, the other inputs name the country at 35.4% against 32.4% for the UK | curation | LightGBM classifier for 36 countries, hospital folds | holds | 33.1% with all inputs, 34.5% without the time columns; UK share 32.4% | |
| 35, 51 | RVISINF is N for 6,410 of 6,411 patients without a CT; 6,373 of them have an outcome | curation, Decision | crosstab | holds | RCT N: N 6,410, Y 1; 6,373 set missing in df | CLEAN |
| 36 | pilot: 984 lack AF and aspirin (Jan 1991-Mar 1993); 344 lack heparin | curation | raw counts and dates | holds | 984/984/344, all 344 inside the pilot; the pilot runs 1991-01 to 1993-03 | |
| 37, 38 | 348 patients with time 99; weekday counts | curation | counts | holds | raw 348 (346 in df); df weekday 1 = 1,751, 7 = 2,050, others 2,943-3,314 | |
| 39, 45 | dropping the time columns or the subtype is within noise | curation | three-class ablation, 9 folds | holds, stale | time -0.0006 (SD 0.0013); subtype +0.0002 (SD 0.0009). README lines 213 and 216 still say "four classes" | CLEAN |
| 41 | 466/464 hospitals; rank correlation 0.91 | curation | Spearman | holds | 0.910 | |
| 44 | the subtype is computed from the deficits and consciousness (98.7%); every LACS is alert; every TACS has 2-3 of face, arm, leg | curation | groups by key; HistGB on one-hot | holds, understated | 18,660 patients share a key and no group holds 2 subtypes; 5-fold accuracy 99.7%; LACS 4,616/4,616 fully alert; TACS 3 deficits 3,914, 2 deficits 690 | |
| 47 | one pair differs only in hospital, month and time | curation | duplicates without the time columns | holds | hospitals 15 and 351, both ITAL, 1994-01 and 1995-11, age 83, female, both dead | LEAK |
| 49, 63 | 14 thrombolysed; about 600 haemorrhages, 420 non-strokes | curation, Assessment | counts | holds | DTHROMB Y 14; DDIAGHA Y 599; DNOSTRK Y 420 | |
| 50 | "the data paper gives the trial period as 1992-1996" | curation, Anomaly bullet | full-text search of PMC3104487 | **refuted** | the paper reads "conducted between 1991 and 1996 (including the pilot phase between 1991 and 1993)"; "1992" does not occur in the text | PROV / EV-2 |
| 19 | quote "The large sample and its international (Table 1) nature gave the prospect of producing results of wide relevance" (Sandercock et al. 2011) | grouping.definition | full-text search | **refuted (attribution)** | neither "wide relevance" nor "gave the prospect" occurs in the 2011 article; its Table 1 is the country code list | EV / writing |
| 12, 13, 67 | ODC-By; CC BY article; 403; checksums; DOI handle 128 | sources, download | sha256, curl, license_text | holds | all three checksums match; DataShare returns 403; the DOI redirects to handle 10283/128; license_text says ODC-By; the article is CC BY 2.0 | |
| 52 | metric: log loss fallback; the source names no prediction metric | metric | read the paper; score a dummy on every fold with the declared scorer | holds | paper's aims: "planning further trials, for sample size calculations and for novel secondary analyses", no metric. Dummy on 9/9 folds: 1.059-1.075; 147-164 hospitals per test fold; smallest class 1,149-1,595 per fold; no inputs or weights needed | MET-1, MET-2, MET-8 |
| 55, 57, 58 | 12,125 positive; 467 hospitals per paper; 99% | record | counts; paper | holds | 4,241 + 7,884 = 12,125; "467 hospitals in 36 countries" | |
| 53, 81 | 0 errors, 1 info; probes clean | check | check.txt and probe logs | holds | 0/0/1; leak 0.0% copies; linear beats the dummy on 100% of splits (+19.4%) | |
| 56, 29 (Lancet), 54, 64, 65, 70, 71 | IST-3 size; Lancet 1997 details; binary screening; four-class figures; Spain; 7,274/420 | record | not run | untested | 56 and the Lancet 1997 report: not opened. 64/65: four-class figures superseded by the three-class target. 71: in OCCODE 2, FRECOVER N is 7,286 and Y 421, near 7,274/420; the exact subset was not matched | |

**Refuted and qualified claims, ranked (validity first)**

1. **Implied: every non-death class is the patient's answer (claims 4 and 6; USE-1, Weigh, low).** 157 "dependent" labels (0.8%) are imputed. 128 of them died after six months (day 184-567) with no dependency answer, and 29 answered U. Changes: a footnote to "the patient's own answer". Mildest remedy: one sentence in the Target bullet. Keep the source's code, as the definition already does for the 128.
2. **Claim 17, the unseen-country share (SPLIT-32 evidence, Should-level text).** The measured range is 0.6-4.9% per fold, not 1-3%. Changes: a number in `time_basis`, not the decision. Remedy: write "1-5% (mean 2.4%)".
3. **Claims 9 and 18, country held out 0.926 (SPLIT-32).** The direction reproduces: country folds are worse than hospital folds. The size depends on which fold holds the UK: my means are 0.891 and 0.898, and folds range 0.844-0.983. Changes: the strength of "the score does not stand for a new country", not the split. Remedy: give it as a range ("0.89-0.93 depending on how countries fall into folds") or name the assignment.
4. **Claim 50, the Anomaly bullet (PROV, writing).** False. The paper gives 1991-1996 with the pilot in 1991-1993, which matches the file. Remedy: delete the bullet.
5. **Claim 19, the quote in `grouping.definition`.** It is not in Sandercock et al. 2011. Remedy: cite its true source (probably the Lancet 1997 report; I could not check) or drop the quote. The paper does have a usable line: "the least biased assessment of the patient characteristics is that recorded at baseline, before randomisation".
6. **Claim 28, wording.** "10.0-12.1% higher" pairs "higher" with the denominator of "below". Remedy: "LightGBM's loss is 10-12% below the rates' (9 of 9)".
7. **README lines 213 and 216, stale "four classes".** Re-measured on three classes, both ablations stay within noise (-0.0006 and +0.0002). Remedy: change "four" to "three" and update the numbers.
8. **Claim 6, Poland rounding.** 46.7% is written as 46. Remedy: write 47, or leave it.

Nothing found against: the hospital split, the feature set at the prediction point, the target and merging OCCODE 3/4 (the recovery answer follows country more than the patient, confirmed), and the log loss fallback, which is scorable on every fold.

**Untested:** claim 56 (IST-3 size and access), the details attributed to the Lancet 1997 report, the binary screening numbers (54), the superseded four-class figures (64, 65), Spain's not-recovered share (70) and the exact 7,274/420 split (71).

</details>

<details><summary>Second round 2026-12-01: Column audit</summary>

**Column audit: international_stroke_trial_outcome (fresh panel, phase A)**

**Verdict.** I found no leak and no cleaning problem that needs a change. Every one of the 27 features comes from the IST randomisation form ("Randomisation data" block of IST_variables.csv), so each is known at the prediction point. The hospital is the group column and is excluded from the features (checked through `inputs.from_definition`: `feature_cols` has 27 columns and no `hospital`). The dtypes probe flags 0 of 26 columns. `check.txt` gives 0 errors and 0 warnings, with one info (`meta_time_present_unused`, randomisation_month), and that one is right. What I would raise is two use-case questions (P3), both weak, and a few notes.

**Release files against `_load_raw`**

The archived DataShare item page (Wayback 2024 snapshot; the live page returns 403) lists 17 files. `_load_raw` reads only IST_corrected.csv. For every other file, either `curation_comments` gives a reason or the file is documentation:

| File | Status |
|---|---|
| IST_corrected.csv | read |
| IST_corrected.txt | the tab-delimited copy of the same data; reason given |
| IST dataset supp1 (1) trials 2011.csv | the original version with the date errors; reason given ("superseded") |
| IST version 2 additional commentary (.pdf/.doc/.docx) | documentation. I read it: it lists 13 date variables corrected in v2, all on the dropped 14-day or 6-month forms. Nothing affects the shipped columns |
| IST_variables.csv / .pdf | the codebook |
| IST_database_paper.*, IST data 1745-6215-12-101 trials 2011.pdf, IST-1_protocol.pdf | papers and protocol |
| license.txt, license_text, SDA_link.htm, DataShare_curator_preservation_action_ISTv2.txt | licence, a link page, and a note on the 2021 .doc to .docx conversion |

No file holding more rows or more features was left out. Finding: none.

**Columns**

Missing shares and levels below are from the cleaned frame (19,285 rows). "By year" means the shares grouped by the year of `randomisation_month`.

| column | meaning (codebook) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| hospital | HOSPNUM, hospital number | yes; group id, not a feature | int64; 464 groups, each in exactly one country (max 1 country per hospital) | fine (split metadata) | LEAK-33 |
| hours_since_onset | RDELAY, hours from stroke to randomisation | yes | int, 1 to 48 (the eligibility window); 0% missing | fine | |
| conscious_level | RCONSC, F/D/U | yes | ordered unconscious < drowsy < fully alert, the clinical direction; 259/4,217/14,809 | fine | CLEAN-14 |
| sex | SEX, M/F | yes | category | fine | |
| age | AGE in years | yes | int, 16 to 99; 2 rows under 18 and 39 under 30, which is plausible for stroke | fine | |
| symptoms_on_waking | RSLEEP, Y/N | yes | yes/no | fine | |
| atrial_fibrillation | RATRIAL, Y/N, "not coded for pilot phase - 984 patients" | yes | yes/no; 5.1% missing, 100% in 1991-92, 3.8% in 1993, 0 after | fine (note: structural pilot gap, not temporal split) | |
| ct_before_randomisation | RCT, Y/N | yes | yes/no; share "no" 37% in 1991 down to 30% in 1996 | fine | |
| infarct_visible_on_ct | RVISINF, Y/N | yes | made missing where RCT = N (33.0%, the 6,373 unscanned). The missing indicator alone scores AUC 0.528 (leak probe), which is the CT decision itself. Share "yes" among scanned patients drifts from 61% (1991) to 50% (1993-96) | fine; repair correct | CLEAN-10, LEAK-25 avoided |
| heparin_within_24h | RHEP24, Y/N | yes (prior treatment) | 1.8% missing (342 pilot rows): 100% in 1991, 11.8% in 1992, 0 after | fine | |
| aspirin_within_3d | RASP3, Y/N | yes | 5.1% missing (pilot), the same pattern as AF | fine | |
| systolic_bp | RSBP, mmHg | yes | int, 70 to 295; 3 rows below 80 and 15 above 260, all possible in acute stroke; 85% end in 0 (digit preference, as recorded) | fine | CLEAN-11 n/a |
| deficit_face … deficit_other (8 columns) | RDEF1-8, Y/N/C (C = can't assess) | yes | three-level category; "can't assess" kept as its own level, which is right. Hemianopia "can't assess" is 83% of unconscious patients against 11% of alert ones, a genuine bedside signal | fine | CLEAN-12 |
| stroke_subtype | STYPE, TACS/PACS/POCS/LACS/other | yes (computed by the randomisation program from deficits and consciousness, per the comments) | category | fine; a near-deterministic derived column, kept as documented | LEAK-37 |
| randomisation_month | RDATE, month-year in Polish abbreviations | yes | datetime %Y-%m, 1991-01 to 1996-05; parse checked (assert) | fine. The info check is correct; the split is grouped (UnseenGroup) | SPLIT-32 info |
| local_hour, local_minute | HOURLOCAL/MINLOCAL, local time of randomisation | yes | 99 made missing (1.8%), 100% missing in 1991, 12.5% in 1992, 0 after | fine; trial artefacts with no prognostic meaning | CLEAN-10 |
| local_weekday | DAYLOCAL, "estimate of local day of week", 1-7 unnamed | yes | int, kept numeric as a cycle | fine | CLEAN-14 cycle rule |
| trial_aspirin | RXASP, trial aspirin allocated | yes (set by the randomisation) | yes/no, 50/50 | question (P3, weak), see problem 1 | USE-6 |
| trial_heparin | RXHEP, M/L/N, pilot H = M | yes | ordered none < low < medium; the 245 pilot H rows merged into medium, 50/25/25 every year | question (P3, weak), see problem 1 | CLEAN-14 |
| country | COUNTRY, abbreviation (CNTRYNUM left out as a copy) | yes | category, 36 levels | fine as a column; a fit question, see problem 2 | LEAK-37 |
| six_month_outcome (target) | OCCODE 1-4, with 0/9 missing | 6-month follow-up | ordered dead < dependent < independent (3 + 4 merged); 150 rows with 0/9 dropped | fine, see note 3 | LEAK-4, CLEAN-15, CLEAN-17, CLEAN-25 |

Other checks:
- **Rows are shuffled.** Spearman correlation of row position with month is 0.002 and with hospital 0.005, which meets CLEAN-23.
- **No outcome-caused missingness among the features.** The only large missing block, the infarct on CT, follows the CT decision.
- **None of the arrival patterns found.** No extraction window, overwritten row, outcome-cut length, end-of-event stand-in, later lookup, lagged target or whole-release fit (SPLIT-32).
- **Partial step changes are all pilot-phase.** AF, prior aspirin, prior heparin and local time go from 100% missing to 0% between 1991 and 1993 (pilot through March 1993). Under a hospital split this is a missing block, not a test-window artefact. No feature starts or stops being recorded after 1993.

**Problems, ranked (principles.md)**

1. **P3, question for the curator (weak): the allocated trial drugs as inputs.** `trial_aspirin` and `trial_heparin` are a random allocation that exists only inside the trial. The stated use case is a prognosis at a hospital not in the trial, to inform the family or select patients for a trial. In that setting the allocation either does not exist yet (trial selection) or would be the treatment actually planned, which today is aspirin for almost everyone and heparin for almost no one. They are not a leak: they are known at randomisation, which is the prediction point (LEAK-37).
   - Measured worth: dropping both changes LightGBM log loss by +0.0002 ± 0.0001 (worse in 6 of 9 folds; 3 repeats × 3 GroupKFold on hospital; `ablate.py`).
   - Outcome shares by arm differ by at most 1.4 points (dead 22.5% without aspirin against 21.5% with).
   - Mildest remedy: keep with one sentence in `known`/`fit_reason` saying they are trial allocations with no counterpart outside the trial. Dropping them is equally cheap and costs nothing measurable. The curator picks.

2. **P3/P4, a fit question already disclosed: country partly encodes how the outcome was measured.** Dependency is self-reported by post (by telephone in Italy), and the shares vary widely (dead/dependent/independent: UK 27/52/21% of 6,252; Sweden 12/29/58% of 630; Argentina 23/25/52%). Dropping country costs +0.022 ± 0.0008 log loss, worse in 9 of 9 folds, which reproduces the definition's 0.867 against 0.889.
   - It is not a column leak, since a new hospital's country is known. It is a recording-convention effect, in the spirit of LEAK-15, carried by a feature that matters.
   - The definition already discloses it and sets fit "approximate". I have nothing to add except that the number reproduces. Remedy: keep with the note, as is.

3. **Target integrity: confirmed, no change.**
   - OCCODE against FDEAD: OCCODE 1 has 4,241 patients, all FDEAD Y.
   - The 128 OCCODE 2 patients with FDEAD Y all died after six months: FDEADD 184 to 567 days, median 210 (days since randomisation, per the v2 commentary). So "dependent" for them is correct at the 6-month point, and the comments' "not necessarily within 6 months" is accurate.
   - One OCCODE 1 patient has a death at 579 days. The follow-up was presumably late (FU2_DONE runs up to 833 days). It is a single row; leave it.
   - The 150 dropped rows (OCCODE 0/9) look like the rest at randomisation (RCONSC F/D/U 75/25/1% against 77/22/1%). They cluster by country (Argentina 26, India 23), which is a small, documented censoring effect.
   - The 3+4 merge was tested against the source's four classes, as LEAK-4 requires, according to the comments (the recovery boundary is 1.1% better than the class shares).

4. **P7, note only: time-of-randomisation columns are noise.** Dropping `randomisation_month`, `local_hour`, `local_minute` and `local_weekday` together improves log loss by 0.0007 ± 0.0003 (better in 6 of 9 folds). The comments already call them trial artefacts kept as known at the prediction point; I agree with keeping them (CLEAN-22: columns do not leave for low worth).

5. **P7, note only: `local_weekday` coding.** The weekday is coded 1-7 with no names in the codebook. The guess "1 = Sunday" is flagged as a guess, and the column stays numeric per the CLEAN-14 cycle rule. Nothing to change.

No leak, no cleaning problem, no dtype finding. The one open item for the curator is problem 1 (keep the trial allocations with a note, or drop them).

</details>

<details><summary>Second round 2026-12-01: Split audit</summary>

**Split audit: `international_stroke_trial_outcome` (fresh panel, phase A; I did not read the record's review or the decisions on trial)**

**Verdict: right, with notes.** Whole hospitals are held out (`Grouping(on="hospital")`, `UnseenGroup`, 3 repeats x 3 folds). That is the leaf I reach on my own walk of the tree, and the measurements back it. None of the notes asks for a re-split. Two of them are corrections to the wording of the time basis or the record, and one is a question for the curator about who states the transfer.

**The tree walk (split_tree.md, SPLIT-36)**

| Step | Answer and what it rests on | Leads to |
|---|---|---|
| Collection type | The record says `Dated Event Log`. This is a trial whose raw rows record RDATE, so the Clinical study branch reaches the same type through `[CLI.dated]` = yes. | Dated event log |
| `[LOG.meets]` | The use case meets both another hospital (the question says "at a hospital the model has not seen") and later patients (today's care). split_tree.md says: "A use case that meets both another place and a later time takes the place step; its time basis names the later time as untested." | Place step |
| `[PLACE.several]` | Yes. There are 464 hospitals with an outcome, each in exactly one country (measured: at most 1 country per hospital). Every test fold holds 147-164 hospitals and every class: the smallest class count in a test fold is 1,149. | **L-PLACE.groups** |

- My leaf is **L-PLACE.groups**. It matches `split_leaf = "L-PLACE.groups"`, the `UnseenGroup` time basis, and the shipped split.
- The leaf is not forced, and it is not a leaf without examples (it has three).
- No question lacked a fitting answer.
- The repeats follow SPLIT-33: the scored unit is the row, labels are per sample, and the training side holds 12,147-13,563 rows. That falls in the band from 2,500 to 250,000, so 3 x 3 is correct.

**Checks with numbers**

| Check | Result | Source |
|---|---|---|
| Shipped hospital folds, LightGBM (regularised) | Log loss 0.861 mean (0.848-0.871) against 1.068 for the class shares | exp1.py |
| Grouped against IID gap | +0.006 skill (IID 0.758-0.763, grouped 0.753-0.756) | probes/group |
| Hidden groups | No hits; near copies 0.0% of rows. Country: gap +0.089 skill (random 0.511, grouped 0.423) | probes/hidden-groups |
| Holding out whole countries, LightGBM, GroupKFold on country | 0.928 (one fold holds the UK and scores 1.024) against 0.861. This confirms the definition's 0.926 against 0.867 | my run |
| Test rows whose country is absent from training | 0.6% to 4.9% per fold (mean 2.4%) | my run |
| Value of `randomisation_month` as a feature | Log loss 0.8613 with it, 0.8617 without | exp1.py |
| Raw order | Row position against month: Spearman 0.85. The order drift the time probe flagged (p 3.9e-28, size 0.077) is the randomisation order, i.e. time. It does not matter to a random group k-fold | my run, probes/time |
| Outcome shares by year (dead / dependent / independent) | 1993: 23/43/33%; 1994: 22/41/37%; 1995: 22/40/38%; 1996: 20/39/41%. The independent share rises a little | my run |
| Rough stationary-relation reading (see below) | Gap 0.0013 ± 0.0054 against a floor of 0.0019 | exp2.py |
| Outcomes missing by year (raw OCCODE 0 or 9) | 1991-94: 36 of about 10,200 (0.35%). 1995: 73 of 6,554 (1.1%). 1996: 41 of 2,675 (1.5%) | raw file |

How the stationary-relation reading was run (exp2.py):
- The tested periods were the newest three half-years: 1995H1, 1995H2 and 1996H1.
- In each period, half the hospitals formed the test half, and their rows were removed from every training side.
- A forward model trained on earlier rows; a contemporaneous model trained on the same number of rows, taken from the period's other half and filled up with earlier rows.
- I used one model family (regularised LightGBM) and 5 seeds.

| Period | Mean gap | SD | Floor |
|---|---|---|---|
| 1995H1 | -0.0018 | 0.0073 | 0.0020 |
| 1995H2 | +0.0023 | 0.0015 | 0.0017 |
| 1996H1 | +0.0034 | 0.0051 | 0.0020 |
| All 15 | +0.0013 | 0.0054 | 0.0019 |

By SPLIT-32's thresholds this reads flat: no mean gap is above two SDs, and two SDs stay within ten floors. It is only a partial reading, because it used one family and no TabPFN.

**Problems and notes, ranked by principles.md**

1. **P4 / P3: who states the transfer (SPLIT-32, "The source or the use case names the transfer; a group column alone does not make one"). For the curator.**
   - The time basis quotes Sandercock et al. 2011, that the trial's size and international design "gave the prospect of producing results of wide relevance". That sentence is about how far the trial's results generalise. It does not say a model is moved to a new hospital.
   - `use_case` itself names no hospital. The new hospital appears only in `question` and in the time basis. So the transfer comes from the curation, not from the source.
   - In my view the reading is defensible: a prognosis model built from a 36-country trial would be used at hospitals outside it, and later. The tree's both-place-and-time rule then sends it to the place step.
   - The alternative leaf, L-ORDER.windows on the month (known hospitals, later patients), is still listed as "open" on the record's screening `Split:` line.
   - The numbers say the choice barely changes the score. The hospital gap is 0.006 skill, and forward-in-time against same-period is +0.0013 log loss, under the floor. So this is not a split error.
   - Mildest remedy: add one clause to `use_case` saying the model serves hospitals outside the derivation data (or another hospital's admissions), and close the "open" item on the record's `Split:` line by citing the both-place-and-time rule.

2. **P4 (SPLIT-32), wording: the time basis understates how many test rows come from countries missing in training.** It says "only 1-3% of a fold's test rows come from a country absent from its training rows". I measure 0.6-4.9% per fold, with a mean of 2.4% (folds 1/1: 4.9%, 0/2: 3.4%, 2/0: 3.0%). Mildest remedy: write "1-5% (2.4% on average)". The country-held-out figure the same sentence gives (0.926 against 0.867) reproduces: I get 0.928.

3. **P4 (SPLIT-32), the time basis could carry its measurement.** It says the split "does not weigh the dates", but it gives no reading. The raw file is ordered by time (rho 0.85), and the time probe's `time_column` / `order_drift` flags come from that order. My single-family reading above is flat. The month feature is worth 0.0004 log loss. The class shares move only slightly, with independent rising from 33% in 1993 to 41% in 1996.
   - Mildest remedy: add one sentence to the time basis with this reading, so a reviewer sees that the dates were looked at.
   - That still leaves "a later period at a known hospital" untested, as the line already says. The real untested step is 1990s care to today's, which no window inside 1991-1996 can test, and the definition already says so.

4. **P4 (SPLIT-32 collection facts), record tag: `Entities: Recur` names the wrong thing.**
   - Patients do not recur: one row per patient, no duplicate rows, and only one pair matches on every randomisation value except the hospital and the time fields.
   - What recurs is the hospital, which split_tree.md's "Words" section calls a group, not a unit.
   - This does not change the leaf, because the place step decides here and not the unit check. It may send a later reader toward patient-level entity checks that do not apply.
   - Mildest remedy: the curator either keeps the tag with a note that the recurring entity is the hospital (a group), or drops it.

5. **Note, not a split problem: missing outcomes cluster in the last period.** Of the 150 patients without an outcome, 114 were randomised in 1995-96 (1.1-1.5% of those years, against 0.35% before). They are dropped, which is correct, and under a split by hospital this does not bias the test side. If a temporal variant is ever built, the newest window loses a little more follow-up than the earlier ones. Rows per month near the end of the trial (455-589 for Jan-May 1996, against 531-667 for Aug-Dec 1995) show no download cut; recruitment simply ended in May 1996.

**Checks that found nothing**
- **Group id.** HOSPNUM is a real hospital id from the source, not a cluster or a hash. Each hospital lies in one country. No group-level feature is left in: `hospital` is excluded from the features, and `country` is a legitimate input because a new hospital's country is known.
- **What one prediction is.** One patient, with no context from other rows (`context="none"`) and no aggregation. This fits a prognosis made at admission.
- **Prediction point.** `randomisation_month` is the month of randomisation, which is the prediction moment (USE-3 holds). The target is fixed at six months after it, and the trial is closed, so no label was still open when the data was cut.
- **Hidden groups and near copies.** None (probes/hidden-groups: 0 hits, 0 near-copy clusters at a similarity of 0.8 or above). The only candidate is the country, and it is handled as an untested transfer in the time basis.
- **Fold balance.** Each test fold holds 5,722-7,138 rows and 147-164 hospitals, and every class appears with at least 1,149 rows.

</details>

<details><summary>Second round 2026-12-01: Domain practitioner</summary>

**Use-case reviewer, fresh panel (phase A): `international_stroke_trial_outcome`**

I read today's `dataset.py`, the README's Metric block, the record's front matter and `## Comments` (not the review, not the decisions on trial), `use_case.md` and `metrics.md`. I also read the data paper (PMC3104487) and the literature on Counsell's six-simple-variable model, and ran one check of my own (below). I edited no repository file.

**Fit: approximate (agree).** I am a stroke physician on the admission ward, and I would make this prognosis from these inputs in this form. But the care is from before thrombolysis, the form lacks the two inputs I always have (pre-stroke dependency and NIHSS), the cohort is trial-selected, and "dependent" is a postal self-report whose share varies by country (USE-8: several named gaps, none of them fatal).

**My check: the trial's own prognosis column (EXPDD) against a model on the shipped features** (LightGBM, 5 GroupKFold folds by hospital, all 19,285 rows; one run, not repeated)

| quantity | value |
|---|---|
| R² of EXPDD predicted from the shipped features (hospital folds) | 0.998 |
| EXPDD, ROC AUC for dead-or-dependent | 0.788 |
| EXPDD, binary log loss (class share 0.660) | 0.531 |
| LightGBM, AUC for dead-or-dependent (sum of the two class probabilities) | 0.816 |
| LightGBM, binary log loss | 0.502 |
| LightGBM, 3-class log loss | 0.860 (the record has 0.867 on 3x3 folds) |
| LightGBM, AUC for death only | 0.801 |
| ranked probability score: model / class shares | 0.150 / 0.202 |

What this means for the use case:
- EXPDD is almost exactly a function of the randomisation form (R² 0.998). It is a baseline prognostic formula, not a hidden leak, and dropping it loses no information. If it was fit on these same outcomes (LEAK-27, as the notes say), dropping it is right.
- A model on the shipped features beats the trial's own formula (AUC 0.816 against 0.788) on unseen hospitals. As the actor, that is the "worth using" test I would run first, and it passes.
- The level matches the literature: the SSV model gets AUC 0.82 for independent survival in IST-3 and 0.79 to 0.84 elsewhere. Those authors judged that level "probably not accurate enough for decision-making in individual patients", though fine for stratifying trial patients. A tool with real headroom left, so a benchmark can still separate methods.

**1. Inputs at the prediction point (USE-3, USE-6)**
- I have all of them on admission: age, sex, hours since onset, symptoms on waking, consciousness, the deficits, blood pressure, atrial fibrillation, prior aspirin or heparin, the CT and the country.
- The subtype is mine in practice (the OCSP classification). Here the randomisation program computed it from the deficits (98.7% predictable, per the notes). That is harmless, but it weakens the "clinician's assessment as input" framing PR #169 builds on: no clinician judgement is being corrected (USE-6 does not apply). For the family conversation, the use case stands on its own as a plain prognosis.
- The allocated trial drugs are known. Outside a trial, though, "medium-dose heparin, 12,500 IU twice daily" is no treatment I would choose. In deployment that column means "what I prescribe", which is fine, but the medium dose is a trial artefact.
- I would not have, or would not use: local hour, minute and weekday (trial bookkeeping, no prognostic meaning, kept as noise), and the randomisation month (a calendar 1991-1996 a new patient never falls in; under the hospital split it may pick up pilot-period effects).
- I would always have, and the dataset lacks:
  - pre-stroke dependency (pre-stroke mRS) and living alone, two of Counsell's six variables and among the strongest predictors;
  - NIHSS or its parts: ability to walk, verbal GCS;
  - glucose, diabetes, previous stroke;
  - today, also thrombolysis or thrombectomy eligibility and vessel imaging.

  The fit reason names the dependency, the severity score and dated care.

**2. Target (USE-5)**
- Dead / dependent / independent is close to what I tell a family and what a rehabilitation planner acts on. It roughly matches mRS 6 / 3-5 / 0-2, the stroke field's standard split, and dead-or-dependent is the trial's primary outcome.
- The proxy problem is "dependent": a patient's yes/no answer by post (by phone in Italy). Its share swings by country (UK 52% against Poland 24%, per `predicted`). Death is the only class that means the same everywhere.
- I want probabilities of each class, not a class label: "about a 1 in 4 chance of death, 4 in 10 dependent".
- Merging "not recovered" and "recovered" is right for me. I don't act on that boundary, and the notes show it mostly follows the country's answering habit.

**3. Row and test data (USE-10, USE-11)**
- One row is one patient at admission, one prognosis: the right unit.
- The test is patients at hospitals unseen in training, but from the same trial, the same countries and the same years. What I would actually face is next year's patients at my own hospital, under modern care.
- The hospital split is a fair stand-in for "a new hospital adopts the tool" (UnseenGroup). Two gaps the definition names: a new country (log loss 0.926 against 0.867) and a later period. A third it does not name: trial selection. IST enrolled only ischaemic strokes with no clear indication for, or contraindication to, aspirin or heparin (data paper), so the sickest and the clearest cases are partly missing. `fit_reason` and `row` do not mention this selection. USE-8 says a selection the setting does not share must be named. Smaller than the dating gap.

**4. Would I use it?**
- As a clinical tool: no. It is 1990s care, without pre-stroke mRS and NIHSS, and the literature already calls AUC ~0.8 too weak for individual decisions.
- As a benchmark of "prognosis from an admission form at a new hospital": yes, and I trust it. The inputs are clean of post-randomisation data, the outcome was assessed blinded, follow-up is 99%, and the model beats the trial's own formula on unseen hospitals.
- I distrust two things: the "dependent" class as a cross-country quantity, and the country feature (0.02 log loss), which may partly encode how each country answered the questionnaire.

**5. Metric: yes.**
- `log_loss` (fallback, MET-8) is a strictly proper rule on the class probabilities I want, scored per patient, which is the unit I act on (MET-1).
- No source fixes a threshold, cost or k, so no threshold metric applies (MET-6, MET-7). AUPRC has no case here (MET-9).
- The one thing missing for me is the order of the classes. Log loss charges "dead" for an independent patient no more than "dependent". My own pick would be the ranked probability score: strictly proper, it respects dead < dependent < independent, and it matches the ordinal "shift" analyses stroke trials use. Under MET-10, a new kind of score adds diversity. It is not in the library as far as I can find: `metrics.md` has no ordinal metric and `src/` has no implementation. On these data RPS separates the model from the class shares clearly (0.150 against 0.202), so both metrics would rank models much the same way.
- Not a blocker: log loss is an acceptable choice for this decision.

**Gaps, ranked by how much they change the task**
1. Dated care (before thrombolysis and thrombectomy, no NIHSS), and pre-stroke dependency and living alone missing: today's prognosis uses different inputs and a different outcome distribution. Named in `fit_reason`.
2. "Dependent" is a postal self-report whose meaning varies by country, and the country feature may encode it. Named and accepted.
3. Trial selection (ischaemic only, clinician uncertain about antithrombotics) is not named in `fit_reason` or `row` (USE-8, selection bias). Worth a clause.
4. The test stands for a new hospital in the same era and countries, not my next patients. Named in `split`.
5. Trial artefacts kept as features (local hour, minute and weekday; the medium heparin dose; the randomisation month). Little signal, as measured in the notes; mostly noise.
6. The "correction" framing of PR #169 does not hold for this dataset: subtype and consciousness are a computed classification and an exam grade, not a clinician's estimate (USE-6 does not apply). The `use_case` text already reads as a plain prognosis, which is the honest framing.

**What a stroke clinician or prognosis researcher would change**
- Name the trial selection in `fit_reason`, and ideally in `row`.
- Consider the ranked probability score as the declared metric, or at least note it as the ordinal alternative (MET-10, diversity).
- Name EXPDD in the notes as the trial's own baseline formula (R² 0.998 from the form; AUC 0.788 against 0.816 for LightGBM), not only as a LEAK-27 risk. It documents that the task beats the field's tool.
- Leave the local time fields as they are. No change needed for the 3-class target or the hospital split.

**Sources**
- Sandercock et al., The International Stroke Trial database, Trials 12:101, 2011: https://pmc.ncbi.nlm.nih.gov/articles/PMC3104487/ (inclusion "no clear indication for, or clear contraindication to, aspirin or subcutaneous heparin"; EXPDD "Predicted probability of death/dependence at 6 month", model not named)
- Six-simple-variable model validations: https://pmc.ncbi.nlm.nih.gov/articles/PMC2095598 , https://www.rdm.ox.ac.uk/publications/870508 , https://pmc.ncbi.nlm.nih.gov/articles/PMC4881958 , https://latam-cl.demo.elsevierpure.com/en/publications/external-validation-of-a-six-simple-variable-model-of-stroke-outc
- Rules cited: USE-3, USE-5, USE-6, USE-8, USE-10, USE-11, MET-1, MET-6, MET-7, MET-8, MET-9, MET-10, LEAK-27.

</details>

<details><summary>Second round 2026-12-01: Blind review</summary>

**Verdict:** I would include this dataset with one small change: keep `hospital` as the grouping key for the split but drop it from the features. It is a real, honest prognosis task with clear signal and no leakage I could find.

**What the task is.** This is the International Stroke Trial (IST, 1991–96). It has 19,285 of the 19,435 randomised acute stroke patients, from 464 of 467 hospitals in 36 countries. The roughly 150 missing rows are presumably the patients with no 6-month follow-up. The source says "99% complete follow-up", which fits. The target is the 6-month outcome, coded in the source as OCCODE: 1 dead, 2 dependent, 3 not recovered, 4 recovered. Here it has 3 classes: dead 4,241, dependent 7,884, independent 7,160. So codes 3 and 4 have been merged into "independent", which is the trial's own primary split of death or dependency.

All 28 features are recorded on the randomisation form, within 48 h of onset. They cover age, sex, consciousness level, deficits, stroke subtype, AF, CT, blood pressure, delay since onset, country, time of randomisation, and the randomised aspirin and heparin arms. This is the standard setting for an early stroke prognosis model, such as the IST-derived "six simple variables" models. Clinicians use such a model at admission to inform patients and families, to stratify patients, and to adjust for case mix. It is a real use.

**Checks that passed:**
- **Leakage:** none found. None of the 14-day, discharge, final-diagnosis, recurrence or cause-of-death variables in the source are included. The treatment arms are known at randomisation, and on their own they score no better than the class prior: log-loss 1.068 vs 1.067, AUC 0.49.
- **Duplicates:** 0 exact duplicate rows, and 0 duplicate feature rows.
- **Grouped split:** each hospital lies inside a single country, so splitting by hospital is a sensible test of "a new centre in a known country".
- **Signal:** LightGBM with 3-fold GroupKFold on hospital:
  - all features: log-loss 0.864 vs prior 1.067, accuracy 0.589, macro one-vs-rest AUC 0.763
  - age and consciousness level only: 0.946
  - site and time only: 1.040
  - randomisation-time and admin columns only: 1.080, i.e. no signal
  
  So the signal is clinical, not administrative. The task is not trivial and has headroom.
- **Plausible values:** age 16–99 (the source notes it is rounded), systolic BP 70–295, delay 1–48 h, treatment arms balanced 1:1 and 1:1:1 as the design requires.
- **Missing values are structural and documented:**
  - `infarct_visible_on_ct` is NaN exactly when there was no CT before randomisation (6,373 rows).
  - AF and prior aspirin are NaN for 981 rows. This matches the source: "not coded for pilot phase – 984 patients".
  - The heparin dose code differed between the pilot phase (H) and the main trial (M). Here it appears as a single "medium dose" level, which looks right.
- **Erratum:** the 2012 correction concerns date-of-event variables such as days to death and last contact. None of them are used here.
- **Weight column:** none is labelled, which is fine.

**Concerns, most serious first:**

1. **`hospital` is an int64 feature and also the grouping key** (medium–low). Under the grouped split, every test hospital ID is unseen, so the column can only add noise or a spurious ordinal pattern. In my runs dropping it changed nothing (0.8636 with it, 0.8635 without). **Change:** drop it from the features and keep it only to define the groups, or at least declare it categorical. Groups are very unequal (1 to 524 rows; UK hospitals are large), so fold sizes will vary somewhat. That is acceptable.

2. **The outcome was measured differently across countries** (low, but worth recording). Outcomes were collected "by postal questionnaire … or by telephone interview by a blinded researcher in Italy". The dependency rates differ a lot by country: UK 52% dependent and 21% independent, Italy 38% and 43%, Sweden 29% and 58%. Part of the label therefore reflects how it was measured, and `country` partly stands in for that. This is a property of the real data, not a defect, so no change is needed. Do not read country effects as clinical.

3. **The data are old** (low). They come from 1991–96, before thrombolysis was routine, so absolute risks are not current. That is fine for benchmarking methods.

4. **Low-value columns** (cosmetic). `local_minute` and `local_weekday` are noise. `local_weekday` is an int coded 1–7, which is fine as it is. `randomisation_month` is a datetime, so check that the harness turns it into a number. "can't assess" is kept as its own level in the deficit columns, which is correct, because it carries information about severity (it is linked to unconsciousness).

**What I could not check:**
- I could not open the Edinburgh DataShare files (doi 10.7488/ds/104), so I could not compare row by row with the raw CSV. That means I could not confirm:
  - that the 150 dropped rows are exactly the OCCODE 0/9 (missing) rows
  - that codes 3 and 4 were merged and not mislabelled
  - which version, original or corrected, was used. The corrected variables are not used here, so this does not matter.
- I could not see how the 9 splits are actually generated.

Sources:
- [The International Stroke Trial database (PMC3104487)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3104487/)
- [Erratum, Trials 13:24](https://trialsjournal.biomedcentral.com/articles/10.1186/1745-6215-13-24)
- [Erratum (PMC3320519)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3320519)

</details>

<details><summary>Second round 2026-12-01: Task gamer</summary>

**Verdict**
I found no exploitable flaw in this task: every attack I ran scored within the noise of a random extra column (about ±0.0005 mean log loss).

**Baseline** (LightGBM on `features()`, 9 hospital-grouped splits, log loss, lower is better):
- Untuned: 0.87339.
- Lightly tuned (learning rate 0.03, 300 trees, 15 leaves, min child 50, colsample 0.7): **0.85946**, per split 0.846 to 0.867. Every gain below is measured against this.
- Prior only: 1.0678.
- **Noise:** I added a column of random numbers three times. The scores were 0.85980, 0.85975 and 0.86012, so a random column moves the mean by 0.0003 to 0.0007.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Hospital-level averages of the features: size, mean age, CT rate, share of rounded BP, first month (uses the group column, so an upper bound only) | `hospital_ub.py` | 0.85946 | 0.85852 | +0.0009 (−0.0035..+0.0043) | No: the task gives a model no group context. The gain is within noise. | None needed |
| 2 | Format flags: BP, age or minute a multiple of 5 or 10, plus missing-value flags | `attacks.py` | 0.85946 | 0.85903 | +0.0004 (−0.0010..+0.0014) | Yes: they describe how the entry form was filled in. Within noise. | None needed |

Neither is a real exploit: both gains are no larger than a random column's spread.

**Rounded blood pressure.** BP readings that are not a multiple of 5 come with more dependent and dead outcomes (independent 0.318 against 0.375). This reflects the hospital and how it recorded BP. A deployed model sees the same form, so it is signal, and LightGBM already gets it from `systolic_bp`. The format flags alone score 1.0660 against the prior's 1.0678.

**Hospital averages.** Even using the forbidden group column, the mix of patients in a hospital adds about 0.001. So rebuilding hospitals from the features (for example country × month) has nothing to recover.

**Flaws that hurt an honest model**
I could not show any.
- **Dropping 9 weak columns** (local time, month, hours since onset, symptoms on waking, aspirin/heparin before entry, CT done) scored 0.85887, +0.0006 (−0.0008..+0.0028). That is a modelling choice and within noise, not a flaw in the task.
- **Training without the pilot-phase rows** (atrial fibrillation missing) made it worse: 0.86093, −0.0015.

**Attacks that found nothing**
- **Row order:** the rows are shuffled.
  - Outcome rates by row decile are flat (dead 0.21 to 0.23).
  - Neighbouring rows share a label 0.356 of the time, against 0.353 by chance.
  - Hospital and month are not sorted.
- **Copies across the split:**
  - No two rows have the same features.
  - The nearest training row (standardised one-hot features) is never closer than 0.67. Its label matches the test row 46% of the time, about what the class mix gives, so there are no near copies.
  - Each patient appears once, so there is no later record of the same patient.
- **Counts over all rows:** counts by country, country × month and month over training and test together scored 0.85979 (−0.0003).
- **Test-set makeup:** the share of a country-month's rows that fall on the same side of the split scored 0.86352 (−0.0041; it overfits).
- **Missing values:**
  - Atrial fibrillation, prior aspirin and time of day are missing together: these are the pilot-phase patients.
  - The CT infarct field is missing when no CT was done.
  - The outcome rates in these groups are close to the overall rates, so none of this is a leak.
- **Columns from after the prediction point:** none.
  - The strongest single features are conscious level (0.994), hemianopia and visuospatial deficit (0.997–0.998, through the "can't assess" level that marks severe patients), age and stroke subtype (1.005).
  - Removing one feature at a time costs most for age (0.040), country (0.022) and conscious level (0.013).
  - All of these are on the randomisation form. Country is strong but a legitimate entry feature.
  - The trial treatment, assigned at randomisation, carries almost nothing (0.0001 to 0.0002).
- **Transforms over all rows:** no column is scaled over the whole table; all values are raw.
- **Training weight:** the task has none.

**The kit compared with the published data**
- The kit has 19,285 rows. The published database has 19,435 patients with 99% complete follow-up, so the 150 rows without a 6-month outcome were dropped. A deployed model could not use those rows either.
- All columns recorded after randomisation (14-day events, dates of death and follow-up) are absent.
- `randomisation_month` is cut to the month.
- **Looking the rows up in the source file:** not checked. The Edinburgh download refuses automated clients ("Access denied due to suspected bot/crawler activity").

**What I could not check**
- **Matching rows to the source file:** blocked download, as above.
- **Whether follow-up was assessed differently by country:** if so, country would partly carry how the outcome was measured. Country is still known at randomisation, so a deployed model would have it either way.

Sources:
- [The International Stroke Trial database (PMC3104487)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3104487)
- [Erratum on the corrected dataset (PMC3320519)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3320519)
- [RESIDE IST reference (outcome codes)](https://hehta.github.io/RESIDE/reference/IST.html)

</details>

<details><summary>Second round 2026-12-01: Precedents</summary>

**Precedent checker, international_stroke_trial_outcome (fresh panel, phase A, 2026-12-01)**

I read the definition, its README check output, the record's front matter and `## Comments` (not the review, not the decisions on trial), the register (`register.json`: this record shows up in one flag only, `opposite_outcomes` on USE-5, through Andrej's resolved issue of 2026-11-30), and the precedents below. I ran no models; every number is quoted from the definition or the precedent named.

**Verdicts**

| Decision | Verdict | Closest precedents |
|---|---|---|
| 1. Three classes: OCCODE 3 (not recovered) and 4 (recovered) merged into `independent` | Matches the precedents in substance; **departs on how it is written**: TP-7 (Must) and CLEAN-17 ask for an established convention, and the definition gives a measurement in its place | nci_aids_antiviral_screen (CLEAN-17, Lennart, 2026-11-02), sarcoma (Lennart, 2026-10-22), audiology_diagnosis (TP-7, 2026-10-06; retired 2026-11-05) |
| 2. Label kept although dependency is a self-reported postal answer that varies by country (USE-5) | Consistent: departs with a stated reason | diabetes_3 (Lennart, 2026-10-21), chicago_traffic_crashes (Lennart, 2026-11-05) kept as approximate; set apart from xente_fraud_detection_challenge (`No`, Lennart, 2026-11-04) |
| 3. `country` kept as a feature, `hospital` the group | Consistent | early_learning_predictors (ward, municipality, district, province kept with facility the group; Lennart, 2026-11-05), economic_well_being_prediction_challenge (country an input, Andrej, 2026-11-24), ai4d_lab_tanzania_tourism (country a feature new rows keep, SPLIT-4, Lennart, 2026-11-05) |
| 4. Hospital-grouped split (`L-PLACE.groups`, `UnseenGroup`), dates not weighed | Consistent | heart_disease, gossis_icu_hospital_mortality (leaf examples); crash2_trauma_early_death (Andrej, 2026-11-30: windows rejected because the use case is another hospital); gusto_i_mi_mortality (regions; set apart, see below) |
| 5. `log_loss`, origin fallback | Consistent | MET-8 and MET-11 (multiclass falls back to log loss; biogeographical_ancestry_prediction, Lennart, 2026-10-21) |
| 6. Allocated trial arms (`trial_aspirin`, `trial_heparin`) as features | Consistent | gusto_i_mi_mortality `tx` (Andrej, 2026-11-25), cirrhosis_patient_survival_prediction `Drug`; crash2 (issue C, option a, kept cirrhosis unchallenged) |

No departure would break a higher-ranked Must. No drift: Andrej's other resolved USE-5 calls in the register (diabetes_130_us 2026-11-11, seer_renal_cell_carcinoma 2026-11-25, crash2 2026-11-30 keep; wild_type_attr_cardiac_amyloidosis 2026-11-26 exclude) each rest on facts of their own and none points the other way on the same mechanism. No third exception of one kind.

**1. The class merge (TP-7 Must, CLEAN-17 Should, USE-5)**

- What the definition says: the merge rests on a measurement. Against its class shares, the recovery answer (FRECOVER) gains only 1.1% under LightGBM on hospital folds, and the country explains more than everything else, so "that boundary records how each country answered". It also says "dead or dependent is the trial's primary outcome". The code comment says the same: "curator's decision, 2026-11-30".
- The precedents name a convention of the field before they merge. nci_aids_antiviral_screen cites four independent releases that define the merged target (CLEAN-17 Cases, Lennart, 2026-11-02). sarcoma merged MFS and UPS because the TCGA study treats them as one spectrum and so does the methylation classifier (Koelsche et al. 2021) (Lennart, 2026-10-22). audiology_diagnosis's own three-class merge was replaced by the field's split (TP-7 Cases, 2026-10-06).
- The facts likely meet TP-7: dead / dependent / independent is the trial's primary outcome (dead or dependent against independent) with death split out, and it matches the usual stroke trichotomy. But the definition does not call this the convention. Its stated reason is our own measurement, which is the kind of reason TP-7 does not accept on its own ("a label merge made from names" is "our own invention", task_probes.md).
- The rest of TP-7: "run the leak probes on the source's labels too". `probes/leak.log` covers the three-class target. I did not read the record's Review to see whether the four-class labels were probed in round 1.
- Also worth showing the curator: on 2026-11-02 Lennart left the record at four classes ("it is fine and does not matter too much", about two classes against four). Andrej's change to three classes on 2026-11-30 does not reverse that call, since the target stays multiclass. Still, it changes a state another curator had looked at.

Prompt for the curator, in the issue format:

> **Is the three-class outcome the field's convention (TP-7), or our own merge recorded as a Should exception?**
>
> **Problem:**
> - TP-7 (Must) lets a definition build its target only "by an established convention", and CLEAN-17 merges classes only that way. The definition's reason for merging OCCODE 3 and 4 is our own measurement (the recovery answer is 1.1% better than its shares, and the country explains more).
> - Every merge the precedents kept names the field's convention: nci_aids_antiviral_screen (four releases, Lennart, 2026-11-02) and sarcoma (TCGA spectrum and the methylation classifier's class, Lennart, 2026-10-22). audiology_diagnosis's own merge was replaced (2026-10-06).
> - The facts probably support a convention: dead or dependent is IST's primary outcome, and dead / dependent / independent is the usual stroke trichotomy. Neither the notes nor `CODE_LABELS` say so, and the trial report is "not re-read".
>
> | Option | What | Pro | Con |
> |---|---|---|---|
> | a | Write the convention into the target bullet: IST's primary outcome (dead or dependent) with death split out, cited from the trial report or the data paper once re-read; the measurement stays as supporting evidence (TP-7 applied) | Matches nci_aids_antiviral_screen and sarcoma; no change to the data | Needs the trial report read to quote it |
> | b | Keep the reason as it is (our own measurement) | No work | The definition builds its target on its own measurement, which TP-7 does not allow as a Must; it sets a precedent for merging by a probe result |
> | c | Go back to four classes, the source's code | Matches the source exactly | Brings back a class boundary the definition measures as mostly the country's answering habit (USE-5) |
>
> **Recommendation:** a.
>
> [^1]: TP-7, CLEAN-17, USE-5.

**2. The self-reported label (USE-5)**

The `opposite_outcomes` flag on USE-5 pairs this keep with four excludes. The closest is xente_fraud_detection_challenge (`No`, `Data Quality Issue`, Lennart, 2026-11-04). There a label followed a review step applied above an amount the model can see (109 of 110 rows at 500k-1M fraud against 16 of 149 just below), so a 0 meant "not reviewed". The fact that sets IST apart is written down and measured: the boundary that follows the country (recovered) is merged away, and the one kept (dependent) follows the patient's data, 17.8% better than its shares, with the country adding a fifth of that gain. IST is kept as approximate with the gap named, like diabetes_3 (Lennart, 2026-10-21) and chicago_traffic_crashes (Lennart, 2026-11-05). The other excludes (regensburg_pediatric_appendicitis, wild_type_attr_cardiac_amyloidosis) are about other mechanisms. Consistent.

Also noted: OCCODE 2 includes 128 patients the follow-up form records as dead and 421 recorded as recovered. They are kept on the source's code, and the notes say so, which USE-5's "check how the source built its label" asks for.

**3. `country` as a feature under a hospital split**

- The precedents keep a place a new unit also has. early_learning_predictors keeps the ward, municipality, district and province while grouping by facility: "a place a new facility has too" (Lennart, 2026-11-05). economic_well_being_prediction_challenge keeps the country as an input (option D, Andrej, 2026-11-24). ai4d_lab_tanzania_tourism_classification_challenge: "country is a feature, not an entity to hold out" (SPLIT-4, Lennart, 2026-11-05). IST's reason is the same: "a new hospital's country is known".
- A pair to show the curator, though it is not a departure: early_learning_predictors drops `id_enumerator`, the assessor's id, as "a control variable of the data collection ... although it is predictive and explains noise in the target". IST's country partly does the same job: it carries the follow-up method (a telephone interview in Italy, postal elsewhere) and each country's answering habit. The fact that sets it apart is stated: the country is also a real place, with its own case mix and care, which a new hospital has. Measured: 0.867 log loss with it against 0.889 without, three classes. The other inputs name a patient's country no better than the largest-country rate (35.4% against 32.4%). The definition does not split the 0.02 between follow-up method and place. If the curator wants that settled, the test is the country gain with Italy left out, or Italy against the rest. Not required by any rule.

**4. The split**

- The record type is `Dated Event Log`, and LOG.meets offers both the place step and "cases after the data". The time basis picks place and says why the dates are not used: the step from 1990s care to today's "is not one a window inside 1991-1996 can test". That follows the Tensions row "Temporal against grouped: one regime, the one the use case implies" (Lennart, 2026-10-12), and Andrej's crash2 call of 2026-11-30, where temporal windows "answer the later-time question; the use case's is another hospital".
- The `meta_time_present_unused` info in `check.txt` is answered by the time basis.
- Pair with gusto_i_mi_mortality (Andrej, 2026-11-25), also a multinational acute-care trial with a prognosis at admission. It holds out whole regions (16), the coarsest place in the file. IST holds out hospitals, the finest, and keeps the country as a feature, although holding out whole countries costs 0.926 against 0.867 log loss. The fact that sets them apart: GUSTO's file has no hospital key (`grpl`/`grps` are groups "cut to a minimum number of events for validation studies", dropped). A published case study validates GUSTO across US and non-US, and its region folds score like random folds. No rule picks a level among nested places, and IST's time basis names a new country as untested. Consistent. If a model meant for any hospital worldwide is the use case, choosing between country and hospital is a decision that could become a rule; there is no precedent either way yet.

**5. Metric**

`log_loss` with origin fallback is consistent with MET-11. The "context" origin applies only when "the default would score the wrong thing", and for a multiclass task the default is already log loss. MET-11 prefers log loss over a multiclass ROC AUC (biogeographical_ancestry_prediction, Lennart, 2026-10-21).

The sibling pips2_clinician_survival_predictions (same PR, 2026-11-30) declares the same metric with origin context. It is set apart by its sources, which score the calibration of the probabilities (Brier, IPA), as gusto_i_mi_mortality's and heart_disease's do. IST's sources score no prognosis at all.

No rule or precedent asks for an order-aware score on an ordered target, so this is not a departure. It is a gap the curator may want to know about.

**6. The trial arms**

Same as gusto_i_mi_mortality, where `tx` is kept because "the arm was randomised and known at enrolment ... a model with it gives the risk under each regimen" (Andrej, 2026-11-25), and cirrhosis_patient_survival_prediction (`Drug`, the 1970s trial arm, kept and named in the fit). In crash2 the arm is withheld by the release, and the review kept the wording that would have challenged cirrhosis out (issue C, option a). Consistent.

One difference in evidence: gusto and cirrhosis measure the arm's weight on the data (gusto: ROC AUC drops 0.000 to 0.002 without it; cirrhosis: event rate 0.317 against 0.347). IST only cites the trial's "small effects (Lancet 1997)". An optional one-line ablation would bring it in line. No rule asks for it.

**Summary**

One prompt for the curator: decision 1, write the convention the three-class target rests on (TP-7, a Must). Everything else follows a named precedent, or departs with a fact written in the definition. Worth showing but not flagged: the early_learning_predictors `id_enumerator` pair (decision 3) and the gusto_i_mi_mortality region-against-hospital pair (decision 4).

</details>

<details><summary>Second round 2026-12-01: Advocate</summary>

**Advocate, opening brief: international_stroke_trial_outcome (second round, 2026-12-01)**

I argued from the claim, column and split audits, the domain practitioner, the blind reviewer, the precedent checker and the devil's advocate. The task gamer's report was not in.

**Position:** ship with option C as Andrej decided: three classes, with `country` kept as a feature. The changes below are text only. Every validity check came back clean. What the panel found wrong is wording, stale numbers and the PR's "correction" framing. None of it is the data, the split or the target.

**1. The validity core reproduces on every independent check (P4 and P3, all Must).**
- **Evidence:** only randomisation-form columns ship. The leak probe finds 0.0% copies across all 9 splits. `hours_since_onset` runs 1-48.
- EXPDD is a near-exact function of the shipped inputs (out-of-fold R² 0.998, claim auditor and domain practitioner), so leaving it out loses nothing and keeps LEAK-27.
- The target matches raw OCCODE on 100% of rows (devil's advocate). The 150 dropped rows have no follow-up answers. The 128 late deaths all died on days 184-567, so "dependent" is right at six months.
- `hospital` is not a feature: `feature_cols` has 27 columns and no `hospital` (column auditor). This answers the blind reviewer's one change.
- The blind reviewer, working without our notes, would include the dataset: "a real, honest prognosis task with clear signal and no leakage I could find".
- **Rules:** LEAK-10, LEAK-27, USE-3 and USE-7 hold. Nothing ranked above them is in question.

**2. The split stands, reached independently (P4: SPLIT-3, SPLIT-32, SPLIT-33; Tensions row "Temporal against grouped").**
- **Evidence:** the split auditor walked the tree on its own and reached L-PLACE.groups. Every test fold holds 147-164 hospitals and at least 1,149 rows of each class.
- Forward-in-time scores against same-period scores differ by +0.0013 ± 0.0054, against a floor of 0.0019: flat.
- The country held out reproduces at 0.928 against 0.861 (split auditor). The precedents agree: crash2 (Andrej, 2026-11-30) and the Tensions row (Lennart, 2026-10-12).
- **Conceded, text only:**
  - The unseen-country share is 0.6-4.9% per fold, not "1-3%". Write "1-5%, 2.4% on average".
  - Give 0.926 as a range (the claim auditor gets 0.891-0.898 depending on where the UK falls).
  - Add one clause to `use_case` saying the model serves hospitals outside the derivation data.
  - Close the "open" item on the record's `Split:` line by citing the place-and-time rule.

**3. Issue 1, three classes, is the right target (P3: USE-5 Must; TP-7 Must met in substance).**
- **Evidence:** the boundary it merges is the one with no patient signal. The recovery answer gains 1.2% over its shares, and `country` alone (0.6807) beats all features (0.6823) (claim auditor, reproduced).
- The boundary it keeps is the one the actor acts on. The practitioner calls dead / dependent / independent "close to what I tell a family and what a rehabilitation planner acts on". It roughly matches mRS 6 / 3-5 / 0-2, the field's standard split, and "dead or dependent" is IST's primary outcome.
- USE-5 asks to "predict what the actor would act on, at the resolution they act on it". Option D (dead only) drops the boundary the use case acts on. Even the devil's advocate lists that as D's cost.
- **Conceded (precedent checker, TP-7):** the definition gives a measurement as its reason where TP-7 wants a convention. Mildest remedy, option (a): write the convention (the trial's primary outcome with death split out, the mRS trichotomy) into the Target bullet and keep the measurement as support. The data does not change.
- **Why it outranks the critic's objection:** the objection is not that the label is wrong. It is that one boundary is noisy by country, and USE-5's own route for that is `fit="approximate"` with the gap named. Precedents: diabetes_3 (Lennart, 2026-10-21) and chicago_traffic_crashes (Lennart, 2026-11-05). The precedent checker found IST set apart from the one exclude (xente) by a written, measured fact.
- The earlier curator call is respected: Lennart's CC of 2026-11-02 accepted either framing, and C stays multiclass.

**4. Keeping `country` (rather than option F) is consistent and does not distort the ranking of methods (P4; P6 by evidence).**
- **Evidence:** a new hospital's country is known at admission. Precedents keep a place a new unit also has: early_learning_predictors (Lennart, 2026-11-05), ai4d_lab_tanzania_tourism (Lennart, 2026-11-05), economic_well_being_prediction_challenge (Andrej, 2026-11-24).
- The devil's advocate's O1 is that `country` makes up 0.020 of the 0.032 lead over a 10-input logistic regression. But its own table shows `country` is worth almost the same to linear (0.8827 to 0.8624, 0.0203) and to tuned LightGBM (0.8840 to 0.8628, 0.0212). It moves the level of all capable methods together. It does not reorder them.
- Without `country`, both methods still beat the 10-input model by about 0.010.
- F removes the country from the inputs, not from the labels: the noise stays in the target as error no model can reduce, and F costs 0.022 of real signal (9 of 9 folds).
- The devil's advocate's O3 shows the dependency answer also varies between hospitals inside the UK (overdispersion 11.5). `country` cannot encode that, so most of the noise is label noise every method faces equally, not a shortcut.
- **Mildest remedy:** keep `country` and add one sentence to `fit_reason`: `country` is worth about 0.020 log loss, mostly on the dependency boundary, and its effect may partly reflect each country's follow-up habit. This is the devil's advocate's own fallback ("If C stays, the README should say...").

**5. The dataset is worth benchmarking and beats the field's own tool (P6: TP-4, TP-11).**
- **Evidence:** LightGBM's loss is 9.9-12.2% below the subtype x consciousness rates, on 9 of 9 folds (claim auditor).
- On unseen hospitals it beats the trial's own prognosis column: three classes 0.862 against 0.8945 (9 of 9), dead-or-dependent ROC AUC 0.816 against 0.788.
- The level matches published external validations of the six-simple-variable model (AUC 0.79-0.84), which leaves headroom. The linear model beats the dummy on 100% of splits.
- **Conceded (devil's advocate O2, USE-8 Must, a wrong fact):** the subtype is computed by the program, so `use_case` must not say the physician "classified the stroke". The dataset does not fill PR #169's "clinical decision correction" gap.
- **Why it outranks the objection:** these are independent questions. The framing was the PR's claim, not a rule this dataset fails. The practitioner says the use case "stands on its own as a plain prognosis". Remedy: reword `use_case` and ship it as a plain multiclass prognosis (devil's advocate option a).

**6. The metric, the trial arms and the kept columns stand (P6 and P7: MET-8, MET-11, CLEAN-22, USE-6).**
- **Metric:** log loss is the multiclass fallback (consistent with biogeographical_ancestry_prediction). The ranked probability score is not in the library, and the practitioner measures that it would rank models much the same (0.150 against 0.202) and calls log loss "acceptable".
- **Trial arms:** dropping both costs +0.0002, and they follow gusto_i_mi_mortality's `tx` and cirrhosis's `Drug`.
- **Subtype and time columns:** re-measured on three classes, both are within noise (subtype +0.0002, time -0.0006). Keeping them is CLEAN-22.
- **Change:** update the two stale "four classes" figures.

**7. Text fixes I concede outright (P5 and P7, writing; none touches the data).**
- Delete the false "Anomaly" bullet: the paper says 1991-1996, pilot 1991-1993.
- Replace the quote in `grouping.definition`, which is not in Sandercock 2011. The paper's own line works: "the least biased assessment of the patient characteristics is that recorded at baseline".
- Fix "10.0-12.1% higher" to "10-12% below the rates' loss".
- Note that 157 "dependent" labels (0.8%) are imputed by the source: 128 late deaths and 29 FDENNIS U.
- Name the trial selection (ischaemic strokes only, no clear indication for or against the trial drugs) in `fit_reason` (USE-8).
- Poland 46 → 47.
- Fix or drop the `Entities: Recur` tag (it is hospitals, not patients, that recur).
- Rerun the README check.

**Judgment record:**
```text
Verdict: ship after changes (text only).
Validity: LEAK-10, LEAK-27, USE-3 hold; USE-5 holds approximate with the country note; USE-8 triggered (wrong
  "physician classified" fact), fixed by rewording; TP-7 met in substance, convention to be written; SPLIT-3/32 hold.
Value: TP-4 passes 9/9; beats the trial's EXPD on 9/9.
Quality: stale four-class ablations, false Anomaly bullet, misattributed quote: fix.
For the curator: issue 1 stands as C; the reopen case (F or D) rests on label noise that F does not remove and D
  removes only by dropping the boundary the actor acts on.
```

</details>

<details><summary>Second round 2026-12-01: Critic</summary>

**Critic, opening brief: international_stroke_trial_outcome (second round, 2026-12-01)**

My position is to ship only after changes. None of the reports finds a leak, a split error or a value failure. The split, the metric, the dropped rows and the columns left out stand, and I do not argue them. What I contest is the issue-1 decision and the definition's text. The points below go validity first, then Must before Should.

**1. Issue 1 (option C) keeps the target boundary that depends most on the country, and `country` makes up most of the gap between methods (P3, USE-5 Must; weighing call).**
- **Problem:**
  - C was justified by "country's share of each boundary's gain over the class shares". That measure is normalised, and it hides how much of the dependency boundary's variation comes from the site.
  - Measured directly in the devil's advocate's t4 and t6, the dependency boundary has the largest country overdispersion: 33.3, against 13.7 for recovery and 9.6 for death.
  - 84% of what `country` is worth sits on dependent vs independent (0.0170 of about 0.020). Only 0.0033 sits on dead vs alive.
  - Within the UK the dependency answer is overdispersed across hospitals (11.5, against 1.7 for death), and the UK is 12.7 points more dependent than predicted (z = +19). Italy's telephone interviews give 2.9. This is circumstantial (EV-6), but it points to how the follow-up was collected, not to the patient.
- **Effect on the real task:** the best models lead a 10-input clinical logistic regression by 0.032 log loss, and 0.020 of that is `country` (worse without it on 9 of 9 folds, both LightGBM and linear). Method rankings here will largely track how a method uses one 36-level column whose effect sits on a self-reported boundary. Nobody measured `country`'s share of the gap between methods before C was taken.
- **The objection to F does not hold up.** Andrej rejected F because the remaining features could stand in for the country ("implicit exploitation"). The claim auditor re-measured this: without `country`, the other inputs name the country at 33.1-34.5%, against 32.4% for always guessing the UK. Dropping `country` therefore removes the habit rather than hiding it.
- **Remedy (mildest):** reopen issue 1 for Lennart as F (three classes, `country` not a feature) against C, with D (dead at six months) as the strict choice. If C stays, `fit_reason` and the README must say that most of the gap between methods comes from `country`. Exclusion is not on the table: the boundary still carries real patient signal (18.4% over its shares).

**2. The written reason for the class merge is our own measurement, not a convention (P6, TP-7 Must; CLEAN-17 Should).**
- **Problem:** the target bullet merges OCCODE 3 and 4 because "the recovery answer is 1.1% better than its shares". TP-7 lets a definition build its target only "by an established convention", and CLEAN-17 says the same. Every kept precedent names the field's convention: nci_aids_antiviral_screen and sarcoma (both Lennart). audiology_diagnosis's own merge was replaced. The 2026-11-30 AI turn conceded the three-class outcome is "not a published endpoint by itself".
- **Evidence (precedent checker; devil's advocate re-read the data paper):**
  - The data paper's primary outcome is "dead or dependent".
  - Dead / dependent / independent is that outcome with death split out.
  - The practitioner maps it to the stroke field's mRS 6 / 3-5 / 0-2.
  - So the convention exists but is not cited.
- **Remedy:** fix the definition text. Cite the convention (Sandercock 2011's primary outcome, and the Lancet 1997 report once read) and keep the measurement as supporting evidence. No data change.

**3. `use_case` states a wrong fact, and the record carries a "clinical decision correction" framing that does not hold (P3, USE-8 Must; USE-6).**
- **Problem:** `use_case` (dataset.py line 109, README line 77) says the model works "once the stroke physician has … classified the stroke". The definition's own notes and `fit_reason` say the subtype is computed by the randomisation program. No group with the same deficits and consciousness holds two subtypes, and the subtype is predicted at 98.7-99.7%.
- The record's screening calls this a "clinical decision correction task". That screening itself noted these are "graded exam findings rather than a decision".
- **Effect:** the TP-4 baseline (subtype x consciousness rates) is a lookup on exam items, not a clinician's estimate. Age plus consciousness plus deficits reaches 96% of the model's gain. USE-6 ("the model refines the estimate") does not apply. The value is not in doubt: models beat the trial's own EXPD formula (0.8945 against 0.862, 9 of 9 folds).
- **Remedy:**
  - Reword `use_case` so the physician examines and grades consciousness, and the subtype is computed from the form.
  - Drop the correction framing in the record and do not count this dataset toward the correction gap.
  - Ship it as plain multiclass prognosis.

**4. The trial's selection is not named (P3, USE-8 Must, selection clause).**
- **Problem:** IST enrolled only patients with "no clear indication for, or clear contraindication to, aspirin or subcutaneous heparin" (data paper, quoted by the practitioner). The stated setting, any admission at a hospital outside the trial, does not share that selection. USE-8 says "either way `fit_reason` names the selection". Neither `row` nor `fit_reason` does.
- **Remedy:** add one clause to `fit_reason`, and ideally to `row`. The fit stays approximate.

**5. The place transfer rests on a misattributed quote (P4, SPLIT-32 Should; EV-2 Must for the false text).**
- **Problem:**
  - `grouping.definition` (dataset.py line 240) quotes Sandercock et al. 2011: "gave the prospect of producing results of wide relevance". The claim auditor searched the full text, and neither phrase occurs.
  - Even if the sentence were real, it is about generalising the trial's results, not about moving a model to a new hospital (split auditor).
  - SPLIT-32 says "the source or the use case names the transfer". `use_case` names no hospital. The new hospital appears only in `question` and the time basis.
- **Effect:** the leaf (L-PLACE.groups) is right on the tree's both-place-and-time rule, and the hospital-vs-IID gap is small (0.006 AUC). The split stays. The stated reason for it is unsupported.
- **Remedy:**
  - Drop the quote or cite its true source.
  - Add a clause to `use_case` naming hospitals outside the trial.
  - Close the record's "open" `Split:` item (L-ORDER.windows) by citing the both-place-and-time rule.

**6. Wrong or stale numbers and text (EV-2 Must for false statements; otherwise writing and quality).** No decision is needed for any of these.
- **Unseen-country share:** "1-3%" of a fold's test rows come from a country absent from training. Measured 0.6-4.9% per fold (mean 2.4%) by both the claim auditor and the split auditor. Write "1-5% (mean 2.4%)".
- **Country held out:** 0.926 depends on which fold gets the UK. Re-measured 0.891, 0.898 and 0.928. Give it as a range ("0.89-0.93") or name the assignment.
- **Anomaly bullet (line 222):** "the data paper gives the trial period as 1992-1996" is false. The paper says 1991-1996, with the pilot in 1991-1993. Delete the bullet.
- **TP-4 wording:** "10.0-12.1% higher" pairs "higher" with the denominator of "below". Rewrite as "LightGBM's loss 10-12% below the rates', 9 of 9".
- **Stale ablations:** the subtype (0.0004) and local time (0.0009) results are still quoted "on the four classes" in dataset.py lines 214 and 217 and README lines 213 and 216. Re-measured on three classes: +0.0002 and -0.0006, within noise.
- **Imputed labels:** 157 "dependent" labels (0.8%) are not the patient's answer. 128 are deaths on days 184-567 and 29 are FDENNIS U. Add a footnote to "the patient's own answer".
- **Poland:** 46.7% is written as 46. Write 47.
- **Record tag:** `Entities: Recur` names the hospital, which is a group, not a recurring patient. Note it or drop it.
- Regenerate the README after these changes.

**7. The trial-only inputs need a sentence (P3, USE-6 / USE-8; weak, note only).**
- **Problem:** `trial_aspirin` and `trial_heparin` are a random allocation that exists only inside the trial. Medium-dose heparin is no treatment outside it.
- **Evidence:** dropping both is worth +0.0002 (column auditor). The precedents (gusto `tx`, cirrhosis `Drug`) keep the arm.
- **Remedy:** keep both, with one sentence in `known` or `fit_reason`. This is not a reason to drop them.

**Conceded upfront:** the hospital split (SPLIT-33 repeats correct, stationary-relation reading flat), log loss as the fallback (a ranked probability score is not in metrics.md, so there is no departure), the 150 dropped rows, the post-randomisation and EXPD columns left out (EXPD is R² 0.998 from the form), and the `Outdated` note.

**Judgment record (critic):**
- **Verdict:** ship after changes.
- **Validity:** USE-5 is a weighing call to reopen (C vs F, D strict; point 1). TP-7 text fix (point 2). USE-8 wrong fact and missing selection, both fixed in text (points 3 and 4). SPLIT-32 reason rests on a misattributed quote; the split itself holds (point 5).
- **Value:** TP-4 holds, but as plain prognosis, not correction.
- **Quality:** stale and wrong numbers (point 6).

</details>

<details><summary>Second round 2026-12-01: Advocate rebuttal</summary>

**Advocate's rebuttal: international_stroke_trial_outcome (second round, 2026-12-01)**

The critic and I agree on six of seven points. Our only real difference is point 1: should issue 1 be reopened as F (drop `country` as a feature) against C (keep it)? I concede that Andrej's stated reason for rejecting F does not hold. I still defend C, on a Must rule that F would have to depart from.

**1. Issue 1, C against F: partly conceded, the rest disputed.**

- **Conceded: the "implicit exploitation" reason against F falls.** Without `country`, the other inputs guess a patient's country right 33.1-34.5% of the time, against 32.4% for always guessing the UK (claim auditor). So dropping `country` would remove the country habit from the inputs rather than hide it. Andrej's one stated reason against F does not reproduce. The choice is therefore a genuine weighing call. I do not claim it is settled.

- **Disputed: "method rankings will largely track how a method uses `country`".** The devil's advocate's own table contradicts this.
  - Dropping `country` costs a linear model 0.0203 (0.8624 to 0.8827) and tuned LightGBM 0.0212 (0.8628 to 0.8840).
  - Two very different model families gain the same amount, so `country` lifts the level of every capable method together. It does not reorder them.
  - Without `country`, both still beat the 10-input clinical regression by about 0.010.
  - The critic's "two-thirds of the gap" is a gap to a hand-picked baseline. It is not a spread between the methods the benchmark ranks.
  - What the evidence does support is disclosure, and I accept it. See the remedy below.

- **Disputed: F fixes the problem.**
  - The noise is in the label, not in an input. Under F the dependency boundary is just as overdispersed by country (33.3). Every method then meets it as error no model can remove.
  - The critic's point on UK hospitals (overdispersion 11.5 inside one country) shows that much of this noise varies within a country. `country` cannot carry that part under C either.
  - F removes about 0.022 of signal (worse without `country` on 9 of 9 folds). Part of that is real place: the country's case mix and care, which a new hospital also has. The size of that part is unmeasured on both sides.

- **The rule that decides: USE-6 (Must), "anything known at the prediction point is a legitimate input".** A new hospital's country is known at admission.
  - The column auditor rules out a column leak (LEAK-15 spirit, "not a column leak").
  - The precedents keep the place a new unit also has: early_learning_predictors and ai4d_lab_tanzania_tourism (Lennart, 2026-11-05), and economic_well_being_prediction_challenge (Andrej, 2026-11-24).
  - To drop `country`, F needs a fact that sets this case apart. The nearest one is early_learning_predictors, which dropped its assessor id. That id was only a control column of the data collection. A country is also a real place.

- **Mildest remedy, which I concede:** keep C, and state in `fit_reason` and the README that:
  - `country` is worth about 0.020 log loss, 84% of it on the dependency boundary;
  - it makes up most of the lead over a 10-input clinical model;
  - it may partly encode each country's follow-up habit.
- **What I ask the mediator to record:** C stands with this note. F is a defensible alternative only if Lennart treats the follow-up habit as the fact that sets the case apart from USE-6. D (dead only) is ruled out by USE-5's "at the resolution they act on it": the dependency boundary is what the family and the rehabilitation planner act on (domain practitioner).

**2. TP-7, the convention is not cited: conceded.** This is the precedent checker's option (a). Cite IST's primary outcome, dead or dependent, with death split out (Sandercock 2011), and the mRS 6 / 3-5 / 0-2 split, and keep the measurement as support. This is a text change. It makes the definition meet the Must; the data does not change.

**3. `use_case` states a wrong fact, and the "correction" framing does not hold: conceded.** This is USE-8 (Must), a wrong fact, fixed by rewording: the physician examines and grades consciousness; the program computes the subtype. Drop the correction framing in the record and ship the dataset as plain prognosis. The dataset's value does not depend on that framing: it beats the trial's own EXPD formula on 9 of 9 folds (0.862 against 0.8945).

**4. The trial selection is not named: conceded.** USE-8 asks that `fit_reason` name a selection the setting does not share. Add one clause to `fit_reason`, and ideally to `row`. The fit stays approximate.

**5. The misattributed quote and the transfer wording: conceded.**
- Drop the quote. The paper's real line can replace it: "the least biased assessment of the patient characteristics is that recorded at baseline".
- Add the clause about hospitals outside the trial to `use_case`.
- Close the open `Split:` item by citing the tree's both-place-and-time rule.
- The split itself stands on the tree walk, which reached L-PLACE.groups independently. The quote was never what the split rested on, so its loss changes no decision.

**6. Stale and wrong numbers: conceded, all of them.** They need no decision: change them and regenerate the README.

**7. The trial-only drug inputs: conceded as a note.** Keep both arms, with one sentence in `known` or `fit_reason`. This follows gusto_i_mi_mortality's `tx` and cirrhosis's `Drug`. Dropping both is worth only +0.0002.

**Where we end up:**
- Both sides say ship after text changes.
- The one weighing call for Lennart is C (kept, with the `country` note) against F.
- My recommendation is C. USE-6 is the deciding rule, the equal gains across model families show `country` does not reorder methods, and F leaves the label noise in place.
- Andrej's own reason against F falls. The decision stands on these grounds instead.

</details>

<details><summary>Second round 2026-12-01: Critic rebuttal</summary>

**Critic, rebuttal: international_stroke_trial_outcome (second round, 2026-12-01)**

We now disagree only on issue 1, and less than before. The advocate concedes every one of my text fixes. Its point 4 weakens my main claim about `country`, and I concede that part. One factual premise on each side is still open. I add no new points.

**Advocate 1, the validity core reproduces: conceded.** The leak and target checks, EXPDD, the dropped rows, the late deaths and `hospital` not being a feature are all reproduced by more than one report. I raised none of them.

**Advocate 2, the split stands: conceded.** The advocate accepts my point 5 remedies: the `use_case` clause, closing the `Split:` item and replacing the quote (its point 7). It also accepts my point 6 numbers: 1-5% (mean 2.4%) and 0.926 given as a range.

**Advocate 3, three classes are the right target; TP-7 is met in substance: partly conceded.**
- **Conceded:**
  - Merging recovery is right (1.2% gain; `country` alone 0.6807 beats all features at 0.6823).
  - Dead / dependent / independent is what the actor acts on.
  - TP-7 remedy (a), writing the convention in, is enough. I never argued for D as the recommendation.
- **Disputed, as a fact for the record:** diabetes_3 does not cover this case under USE-5's approximate route. That route is for a label whose construction "is undocumented … and cannot be checked" (USE-5 text). Here the construction is documented: a postal yes/no answer. What we lack is how far it differs by country, because FMETHOD is not in the file.
- The note is still the right remedy. It should rest on USE-8 ("a label definition the sources do not settle"), not on diabetes_3.

**Advocate 4, keeping `country` does not reorder methods: conceded in part, disputed in part.**
- **Conceded:** the devil's advocate's own table shows `country` is worth almost the same to the two families tested: 0.0203 to linear and 0.0212 to tuned LightGBM. My brief said method rankings "will largely track how a method uses `country`". No measurement shows that for these two families.
  - I withdraw it as a measured effect. It is untested for methods that handle a 36-level categorical worse.
  - The cheap decisive test is a third family, such as kNN or an MLP with one-hot encoding, with and without `country`.
- **Disputed: "F costs 0.022 of real signal".** That the 0.022 is real case mix rather than answering habit is exactly what nobody has shown (EV-6; FMETHOD is absent).
  - The measured facts lean the other way: 84% of `country`'s worth sits on the self-reported dependency boundary, and 0.0033 on death, which is measured the same everywhere.
  - The advocate's "noise stays in the labels under F" is true, but it is not a cost. Noise no input can reach is the same for every method. A feature that lets a model learn each country's habit rewards learning how the follow-up was collected.
- **Disputed: O3 shows "most of the noise is label noise every method faces equally".** The within-UK overdispersion (11.5) and the across-country deviation (33.3 on dependency) are both present. The first does not cancel the second, and the second is what `country` carries.
- **Where that leaves it:** C with the note is an acceptable outcome. I no longer ask that F be recommended. Two facts were not before Andrej, though:
  - The dependency boundary has the largest country deviation of all boundaries (33.3 against 13.7 for recovery and 9.6 for death).
  - Country's share of the margin over a simple clinical model is 0.020 of 0.032.

  So issue 1 should go to Lennart as a reopen in which C is still an option, alongside F. This surfaces the facts and does not override his call (principles, "Arguing a call").
- **Agreed remedy whatever is decided:** add a sentence to `fit_reason` and the README:
  - `country` is worth about 0.02 log loss;
  - mostly on the dependency boundary;
  - it is most of the lead over a 10-input clinical model;
  - it may partly encode the follow-up habit.

**Advocate 5, worth benchmarking; the correction framing goes: conceded.** This matches my point 3. Reword `use_case` and ship as plain prognosis. Value holds: the model beats EXPD on 9 of 9 folds.

**Advocate 6, metric, trial arms and kept columns: conceded.** That includes the note on the trial arms (my point 7) and updating the stale four-class figures.

**Advocate 7, text fixes: conceded.** This list covers my points 4 and 6: the selection clause in `fit_reason`, the Anomaly bullet, the quote, the TP-4 wording, the 157 imputed labels, Poland, `Entities: Recur` and the README regeneration.

**What is left for the mediator:**
- **Issue 1:** reopen as a weighing call, C (with the `country` note) against F. I no longer press D.
- **Cheap experiment if wanted:** the third-family test of whether `country` reorders methods. It settles whether the advocate's "does not reorder" holds beyond the two families tested.

Everything else is changes both sides agree on, with no decision needed.

</details>
