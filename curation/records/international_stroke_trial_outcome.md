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
- Split: leaf L-PLACE.groups (Grouped, `UnseenGroup` on hospital or country) because the use case meets other hospitals (LOG.meets) and the file names many (PLACE.several); open: the same hospitals' later patients (LOG.meets: cases after the data, then windows on RDATE, L-ORDER.windows), and whether small hospitals need pooling by country.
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

## Review

**Outcome:** added. 19,285 patients of the International Stroke Trial (1991-1996, 464 hospitals in 36 countries) with the six-month outcome in four ordered classes, from the randomisation form only, held out by whole hospitals and scored with log loss; the AI recommends shipping it after the changes below, which are applied. Verdict: ship after changes. Validity: SEL-3 holds (ODC-By); SEL-18 triggered, `Outdated` added as a note (care before thrombolysis and thrombectomy, no NIHSS); USE-1 holds (approximate fit); USE-5 holds only with a note (the three non-death classes are self-reported and their shares vary by country; issue 1); USE-8 triggered, fixed in the text (question, subtype note, missing predictors); LEAK-10 and LEAK-27 hold (only the randomisation form; the trial's predicted probabilities dropped); the split by hospital (leaf L-PLACE.groups, `UnseenGroup`) holds, a new country untested as an accepted warning (SPLIT-32); PROV-6 holds (one record for the file). Value: TP-4 and TP-11 hold (7.9-9.8% log loss over the subtype x consciousness rates on 9 of 9 folds; dead-or-dependent ROC AUC 0.815 against the trial's own prediction 0.788); MET-1 and MET-8, log loss as the fallback, every fold scorable (smallest class 877 rows). Quality: CLEAN-14 fixed (`local_weekday` numeric); CLEAN-22 holds (the local time columns and the subtype stay). Weighed: size +, real clinical use +, dated care -, non-death classes vary by country -. For the curator: issue 1, a weighing call (four classes or dead-or-dependent).

**Main points:** Keep four classes with the note that only death means the same in every country, or score the trial's primary outcome, dead or dependent (issue 1)? A human step outside the issues: the DOI 10.7488/ds/104 resolves to the DataShare handle 10283/128, while the archived item with the files is 10283/124, which DataShare refuses to automated requests; check in a browser which handle the record's `source_links` should list.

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

**Review panel:** ship after changes (mediator). Claim audit: 27 claims, 22 hold, 3 refuted (wording, fixed), 2 untested (the follow-up method and the article's licence, marked as not re-read). Blind review: include with small changes; main concern the outcome measured differently by country. Task gamer: could not game the task (hospital aggregates gain 0.0001 tuned, within noise). Debate: agreed on every text and type change, the hospital split and the metric; disputed: USE-5, four classes or dead-or-dependent (issue 1).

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
