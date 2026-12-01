---
unique_name: nhamcs_ed_death_after_triage
name: NHAMCS ED death after triage
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Class-dependent Recording
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Survey
original_source: GOV Website
collection_period: 2014-2022
domain: medical & healthcare
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Datasets/NHAMCS/
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/readme2022.txt
- https://ftp.cdc.gov/pub/Health_Statistics/NCHS/Dataset_Documentation/NHAMCS/doc22-ed-508.pdf
v2_path: datasets/_dev/tabarena-v0pt2/nhamcs_ed_death_after_triage/dataset.py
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

- Use case: once the triage nurse has assigned the level, a model refines the patient's risk of dying from the same triage-time items, to flag patients the level under-calls (a clinical decision correction task; USE-6: the level is the nurse's own estimate, made before the outcome). Published triage models take this outcome against the ESI as reference: Raita et al. 2019 (critical care, ICU admission or in-hospital death, on NHAMCS 2007-2015). Fit approximate: hospital status is abstracted only for patients admitted to this hospital, so the 2,066 task visits transferred to a non-psychiatric hospital and the 1,066 transferred to a psychiatric hospital count as alive unchecked (corrected 2026-11-30 from 2,943), and deaths after an ED discharge are not seen. Collection: visits over 2014-2022, each with its year and month (VYEAR, VMONTH) and arrival time; the outcome arrives at ED disposition or hospital discharge, after a varying stay; hospitals contribute about 100 visits a year each and stay in the sample across years; type `Survey`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the use case predicts for later ED visits (SUR.meets: the population at a later round), the year is recorded (ORDER.order) and nine yearly rounds give three test windows or more (ORDER.windows); open: HOSPCODE ships ("A unique code assigned to all the records from a particular hospital", 1-188 in 2022) but "Hospital codes are randomly assigned each year", so a hospital cannot be followed across years and recurs unseen between training and test years; about 45 deaths per year after the USE-7 drop below (enough per window to check, SPLIT-14); the 2020-2022 pandemic years.
- Siblings and duplicates: `nhamcs_ed_hospitalization` (`TBD -> Yes`, priority 3; same files, hospital admission at triage): a distinct task on a shared source, no duplicate (PROV-7); `mimic_iv_ed_triage` (`TBD -> Yes`, priority 4; one Boston hospital, credentialed access); `curial_covid_ed_triage`, `crash2_trauma_early_death` (other emergency tasks); `breast_cancer_prediction` (`No (Retired)`, `Trivial`, 2026-11-30): the precedent for an expert's read as input, where no model beat the read's category rates on log loss. External collections: none found.
- Better data: `mimic_iv_ed_triage` (MIMIC-IV-ED, PhysioNet, credentialed; about 425k ED stays of one Boston hospital, 2011-2019, ESI acuity and triage vitals): MIMIC-IV's date of death comes from the state death registry, so deaths after an ED discharge are seen (to check whether ED-only patients are linked); and `danish_ed_triage_30day_mortality` (Kristensen and Iversen, Dryad doi:10.5061/dryad.m2bq5, 2017; 5,371 and 5,738 ED patients of Nordsjælland University Hospital with a full triage blood panel, 2009-10 and 2013, 518 deaths; triage (HAPT, then DEPT; fast-track patients excluded) and eight blood tests): 30-day death from the Civil Registration System for every patient, discharged ones too; the source reports ROC AUC 0.63 for triage alone and 0.91 with the blood tests, age and sex (2013); smaller and older. Found by the data scout of 2026-11-30.
- Papers and pages: Raita, Goto, Faridi, Brown, Camargo, Hasegawa, Crit Care 23:64, 2019 (doi 10.1186/s13054-019-2351-7; abstract): critical care 2.1% of 135,470 adult visits, deep network ROC AUC 0.86 against 0.74 for the ESI reference; 2022 codebook and readme (read 2026-11-30).
- Metric: none set by the source (NCHS publishes estimates, not a prediction task); Raita et al. report the AUC and decision curves, two criteria (MET-5), so the fallback `roc_auc`; log loss also reported, as the measure of whether a model beats the level's rates (TP-4, as on `breast_cancer_prediction`); inputs none (the survey weights ship but are for national estimates, not for scoring).
- Evidence (one-off test, 2026-11-30): a baseline that predicts each triage level's training-fold death rate against logistic regression, LightGBM and a random forest, 3 folds x 5-10 repeats, paired per fold. Log loss 27-31% below the level's rates; ROC AUC 0.95-0.96 against 0.81, on every fold; ROC AUC within level 0.88-0.93 in levels 1-3. 216 deaths had a reason for visit of cardiac arrest (58370) or unconscious on arrival (58400); without those 1,316 visits: 418 deaths, log loss 21-22% below, LightGBM ROC AUC 0.944 against 0.777. These runs kept the visits without a triage level as a level of their own.
- Risks for /add-dataset: visits without a usable triage level (51,246, 226 deaths) lack the input the task corrects and leave the task rows (USE-7): 115,731 visits and 408 deaths remain, 321 of them in levels 1-2, so rerun the comparison on them; keep only triage-time items (drop diagnoses, tests, procedures, medications, providers, waiting and visit times, disposition items; LEAK-10, USE-3); the cardiac-arrest and unconscious reasons for visit are known at triage and stay inputs, but say how much they carry; transfers alive unchecked and deaths after discharge unseen (USE-5, fit approximate); children and adults in one task, or adults only as Raita et al.; hospitals recur across years without a stable code (SPLIT-9); a death-or-ICU target (Raita et al.) would give more events, a separate choice; the terms allow statistical analysis and forbid identification and linkage (no criterion against a benchmark use, EV-4).
- Priority: gap 0 (medical & healthcare 40 accepted, binary not thin), use case + (published triage models name the actor and the decision, with the ESI level as reference), source + (NCHS, codebook per year), shape + (166,977 visits over nine years, mixed types, dated rounds), risk - (a third of visits leave under USE-7, few deaths per year, post-triage columns to drop), better data found - (MIMIC-IV-ED and the Danish cohort).

Created 2026-11-30 as a sibling task of `nhamcs_ed_hospitalization` on the same NHAMCS ED public-use files: death in the ED or in hospital, with the triage nurse's immediacy level as an input (a clinical decision correction task).

CC (2026-11-30, Andrej): the visits transferred to another or a psychiatric hospital leave the task as outcome unknown (review issue 1, option B); the chronic-condition boxes stay (issue 2, option A).

**Assessment (AI, 2026-11-30):** applied issue 1 B: 3,128 transfers dropped, 112,603 visits and 408 deaths; TP-4 after the drop 22-33% below the triage level's rates (logistic regression, 2019-2022). Issue 4 opened from the horizon note (half-year windows, 9 splits).

CC (2026-11-30, Andrej): five one-year test windows, 2018-2022, the 2018 window by exception (review issue 3, option B; issue 4, option A; horizon option B, one-year windows plus 2018, which the curator prefers over signing off A).

**Exception to SPLIT-14 (2026-11-30, Andrej):** the 2018 window trains on 49.996% of the visits (56,298 of 112,603), 4 short of half. Fact: the only other window before the pandemic, beside 2019; the 2020-2022 windows carry a doubled death rate. Serves P4: a split that mirrors the application, testing the years before the pandemic as well as the pandemic years a deployed model met; half-year windows, which would reach nine splits without an exception, were declined to keep a whole survey year and its deaths together.

CC (2026-11-30, Andrej): the declared horizon (one survey year per window, no gap, five windows 2018-2022 with 2018 by exception; option B, not a sign-off of A) is checked.

CC (2026-12-01, Andrej): the declared split (five yearly windows, 2018-2022) is checked and kept.

CC (2026-12-01, Andrej): the declared metric (log loss from context) is checked and kept.

CC (2026-12-01, Andrej): verdict ship; every review issue resolved.

**Assessment (AI, 2026-11-30):** review panel (full): ship after changes; disputed: USE-5 (transfers kept as alive), LEAK-13 and LEAK-10 (the chronic-condition block); for the curator: issues 1-3, H. Applied: zero vital signs outside arrest and vitals typed into the wrong field set to missing (CLEAN-11), substance misuse added as the 22nd chronic box (CLEAN-12), metric log_loss from context instead of the roc_auc fallback (MET-1, MET-8), target stated as death in the ED or in this hospital (USE-5); an untuned logistic regression beats each triage level's death rate by 22-32% in log loss on the four test years (16-23% without the 903 arrest and unconscious visits). Priority 2: gap 0, use case 0 (fit approximate: deaths after a transfer or discharge unseen), source +, shape +, risk - (43-59 deaths per test window, the transfers and chronic block open, better data found).

## Review

**Outcome:** added. 115,731 visits with a triage level to US emergency departments sampled by NCHS's NHAMCS survey in 2014-2022, target death in the ED or in this hospital (408 deaths, 0.35%), inputs the triage-time items with the nurse's level; four yearly test windows 2019-2022, metric log loss. The panel recommends shipping after changes. Applied in the definition: zero vital signs outside arrest and vitals typed into the wrong field set to missing, the 22nd chronic box (substance misuse) added, log loss declared (for your metric mark), the target restated as death in the ED or in this hospital with the transfers named, and the notes and splits comment corrected. Not applied, waiting for your decision: adding 2018 as a fifth test window (issue 3, recommended), dropping the transfers (issue 1) or the chronic block (issue 2), both not recommended, and the horizon sign-off (H). Validity: no leak found (the task gamer could not beat noise, the post-triage items are not read); the arrest and unconscious reasons for visit stay inputs. Value: an untuned logistic regression beats each level's own death rate by 22-32% in log loss (16-23% without the 903 arrest and unconscious visits), unlike `breast_cancer_prediction`. Re-run after the changes: the leak probe finds no test row with a copy in training and a single missing-value flag at ROC AUC 0.63 at most (pain scale; all the flags together 0.66); the task probe on log loss puts the linear model first (34% below the class share, ahead of it on every window) and flags `no_spread` (the untuned tree models overfit the rare deaths; a note, not a verdict). Risks: 43-59 deaths per test window, three of the four windows in the pandemic years, deaths after a transfer or discharge unseen. `dataset check`: 0 errors, 3 warnings (a year or month value that is near-pure because deaths are rare, 9 distinct years, 4 of 9 target splits), 2 infos. Not built.

**Main points:** Keep the transferred patients as survivors with the restated target (issue 1)? Keep the chronic-condition boxes (issue 2)? Add 2018 as a fifth test window by exception (issue 3)? Sign off the horizon (one survey year, no gap; issue H). Metric box: the definition now declares `log_loss` from context, changed from the builder's `roc_auc` fallback, because the task refines the level's own risk, which log loss scores and a ranking does not, and the pooled ROC AUC is carried by level 1 and the arrests; mark it or ask for the fallback back.

**Record judgment:** valid, a clinical decision correction task on a national survey with a codebook per year. The record's `collection_period` is set to 2014-2022 (the years read; the survey runs since 1992) and its transfer count to the definition's 2,066 (to non-psychiatric hospitals) plus 1,066 (to psychiatric hospitals). The screening's use-case line said published triage models refine the ESI level; they are compared against it, and the definition says so. The record gets the `Class-dependent Recording` marker for the missing vital signs (kept as recorded, with the note the rule asks for).

**Horizon:**

* **Verdict:** keep one survey year per window with no gap (medium confidence: the source is silent on how a deployed triage model is refitted, so the yearly refit is our assumption; the test frame is issue 3).
* **Length:** one survey year, NHAMCS's sampling round: each sampled hospital reports the visits of one 4-week period of the year, so a shorter window holds other hospitals and another season rather than later visits of the same ones, and a half-year window would hold 21-33 deaths[^h12][^h17]. The month ships as an input and orders the visits within a year, so the year is not the only time key; the yearly length is argued from the round, not forced by the data. This sets the dataset apart from the six definitions resized to shorter windows on 2026-11-18 to 11-20[^hres].
* **Gap:** none. The label is known at the department or hospital discharge, days to weeks after the visit, against windows of a year; December admissions resolving after the cutoff are a handful (not measured). This assumes the department trains on its own records; a model built from the public files would wait for NCHS's release, about two years (not checked), which option E models[^h10].
* **Time frame:** the source's data 2014-2022 (2012-2013 lack 17 of the 22 chronic boxes and the fourth and fifth reasons for visit; before 2012 the level was imputed). The test frame 2019-2022 is ours: 2014-2018 train only, because a 2018 window trains on 49.98% of the rows, 22 under the half floor[^h14]. The newest year is complete (16,025 raw visits in 2022 against 16,207 in 2021, all 12 months).
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | One year, 2019-2022, no gap | Each year 2019-2022 tested on every earlier year | 4: 2019 13,559 visits / 43 deaths, 2020 9,587 / 47, 2021 10,471 / 57, 2022 10,164 / 59; train 91.2% down to 62.2% | the survey's round; every window above the half floor | only 2019 before the pandemic |
  | B | A plus 2018 (implemented) | As A with a fifth window | 5: adds 2018 14,106 / 45; trains on 49.98% | two pre-pandemic test years | needs your exception (issue 3) |
  | C | B plus 2017 | As B with a sixth window | 6: adds 2017 12,157 / 30; trains on 39.48% | three pre-pandemic years | a deep exception; 30 deaths |
  | D | Two-year windows | 2017-18, 2019-20, 2021-22 | 3: 26,263 / 75, 23,146 / 90, 20,635 / 116; lowest train 39.48% | more deaths per window | wider than a yearly refit; needs an exception |
  | E | One year with a one-year gap | Each year tested on the years up to two before it | 4: as A; 2019 then trains on 49.98% | the position of a public-file user | 2019 needs your exception; the release lag is not checked |
  | F | Half-years | 2018 H2 to 2022 H2 | 9: about 4,300-7,500 visits / 21-33 deaths each; lowest train 56.6% | reaches the target of 9 splits | noise-sized windows; splits seasons and the hospitals' 4-week periods |

* **Recommendation:** A for the length and the gap: the round is the survey's own unit and the label arrives within weeks; the frame question (adding 2018) is issue 3. **Decision:** sign off A, or change to B, C, D, E or F?

**Notes for the AI:** A is `Temporal(on="year", splits=TemporalSplits(window=1, unit="unique", n_windows=4), horizon=1, horizon_unit="years")`. B and C: `n_windows=5` or `6` plus the exception (issue 3's notes). D: `window=2, n_windows=3` and an exception for the 2017-18 window. E: add a one-year gap to `Temporal` and an exception for 2019. F: needs a year-month time column built from `year` and `month` and `n_windows=9`. On any change rewrite `splits_comment` and `task_summary.split`, re-run `dataset check`, `dataset windows` and the task probe.

[^h12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor predicts, the refit cadence); the curator signs off the horizon and the test windows of every new temporal dataset.
[^h17]: **SPLIT-17** (Should): windows that get too small are widened; a window holds at least 33 scored units.
[^hres]: Earlier calls: kickstarter, ieee, sberbank, mercedes, wine_quality and alfa_battle_2_0_task_2 were resized to shorter windows (2026-11-18 to 11-20, Andrej: "the one-year length was our convention"); `nhanes_dxa_body_fat` kept its survey cycle as "the finest time" (2026-11-26).
[^h10]: **SPLIT-10** (Should): when a label is known only some time after its row, a model refit at a window's start knows only the rows whose label had arrived; simulate that with a gap.
[^h14]: **SPLIT-14** (Must): at least 3 windows, each training on at least half of the data; a window under half is the curator's exception for that dataset, down to 30%.

   **Andrej (2026-11-30, change):** Option B: A plus 2018. I don't want to sign off, I am actually in favor of B.

   **Resolved (2026-11-30, Andrej):** B: one-year windows, no gap, with 2018 as a fifth window by exception (issue 3), not a sign-off of A. After the transfers left (issue 1), 2018 holds 13,734 visits and 45 deaths and trains on 49.996%; the definition has `n_windows=5`.

**Issues for the curator:**

1. **Keep the patients transferred to another hospital as survivors, with the target stated as death in the ED or in this hospital?**

   * **Problem:**
     - Hospital status is recorded only for patients admitted to this hospital, so 2,066 visits transferred to a non-psychiatric hospital and 1,066 transferred to a psychiatric hospital count as alive, though some of them die after the transfer.
     - The 917 admitted visits whose hospital status is unknown are dropped as having no outcome, while the transfers are kept, which reads like treating one unknown two ways.
     - The definition now states the target as death in the ED or in this hospital, under which a transfer's outcome is known (left this hospital alive), so the question is whether that narrower target is the one to ship.
   * **Effect on the task:** transfers out are often the sickest patients of small departments (heart attacks, strokes, major trauma sent to a tertiary centre), so their "alive" labels sit in levels 1-2, where the model's score is earned; dropping them would filter on a disposition the triage desk cannot know.
   * **Experiments:** none of the 2,066 transfers is coded dead, and transfers fall from 271 in 2014 to 125 in 2022 (more deaths seen in later years). Transfers by level and the score with transfers dropped were not run.
   * **Consistency:** the 917 unknown statuses follow `cirrhosis` and `heart_failure_followup_survival` (unknown outcomes dropped)[^t1]; the transfers are set apart only by the restated target.
   * **Panel:** the advocate: the stated target is known for every transfer and dropping them uses a post-triage event the deployed model cannot apply; the critic: the use case is about dying, not leaving alive, so the transfers carry wrong labels in the rows that drive the score.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the restated target (implemented) | 3,132 transfers stay as alive; the target and fit note say death in the ED or in this hospital | no filter on a post-triage event; every row the triage desk sees | some deaths among the sickest labelled alive; the target is narrower than the use case |
     | B | Drop the transfers | 2,066 (and the 1,066 psychiatric) transfers leave the task as outcome unknown, as the 917 | one rule for every unknown death | filters on a disposition decided after triage; the deployed model meets these patients |

   * **Recommendation:** A, keep with the restated target: under it the label is known for every transfer, and option B selects rows on what happened after triage. **Decision:** A or B?

   **Notes for the AI:** on B, read `TRANPSYC` in `OUTCOME_ITEMS`, drop rows with `TRANOTH == 1` (and `TRANPSYC == 1` if the curator includes them) in step 2 of `_clean`, rewrite the row and fit text, the target bullet and the counts, and re-run `dataset check`, the leak and task probes and the TP-4 baseline (the triage-level rates against untuned models on the four windows).

   [^t1]: **USE-5** (Must): predict what the actor would act on, and check how the source built its label. Precedents: `cirrhosis` (2026-10-14) and `heart_failure_followup_survival` (2026-10-21) drop rows whose outcome is unknown.

   **Andrej (2026-11-30, change):** Option B: Drop the transfers. Even though the deployed model meets the patients, if they are transferred soon after admission, they are less important than others. Also, keeping them skews the distribution due to censoring. Dropping the patients does not lose too much since we still have >100K rows.

   **Resolved (2026-11-30, Andrej):** B: the 2,066 visits transferred to another hospital and the 1,066 to a psychiatric hospital (3,128 in all, 4 coded both) leave the task as outcome unknown, like the 917 admitted visits of unknown status; the psychiatric transfers go too, as the same reason holds (their later death is not recorded either). None of them died in the department, so all 408 deaths stay: 112,603 visits. Transfers were mostly levels 2-3 (1,197 and 1,492 visits). Consistent with `cirrhosis` and `heart_failure_followup_survival` (unknown outcomes dropped) and `diabetes_130_us` (encounters whose outcome a later disposition hides removed). After the drop, TP-4 holds: logistic regression 22-33% below the level's rates on log loss in 2019-2022 (15-25% without the arrest visits), ROC AUC 0.94-0.98 against 0.84-0.89. `dataset check` 0 errors, the same 3 warnings as before; leak probe: no copies; task probe: linear beats the dummy on every window.

2. **Keep the 22 chronic-condition boxes and their count as inputs?**

   * **Problem:**
     - The chronic conditions are abstracted by Census staff from the whole visit record, so a long stay may chart more conditions than the triage nurse holds[^c1].
     - "None" is recorded for 33% of the deaths in the department and 8% of the deaths in hospital, and admitted patients carry one to two more conditions than discharged ones of the same level and age.
     - Measured with and without the block, the score barely moves and its gain does not follow the documentation, so the block looks harmless but may not be held at triage in this form.
   * **Effect on the task:** if the boxes were filled after triage by what happened, they would tell deaths in hospital from survivors in a way the triage desk cannot; the measurement shows no such gain.
   * **Experiments:** untuned logistic regression and LightGBM (three seeds averaged), the four test years, with and without the 21 boxes and the count, measured before substance misuse was added as the 22nd box and before the vitals were cleaned, and not re-run on the current table; log loss lower is better, ROC AUC higher is better:

     | Year | Model | Log loss with | Log loss without | ROC AUC with | ROC AUC without | ED deaths vs survivors, with / without | Hospital deaths vs survivors, with / without |
     |---|---|---|---|---|---|---|---|
     | 2019 | LR | .0108 | .0108 | .974 | .978 | .995 / .995 | .961 / .967 |
     | 2019 | LightGBM | .0119 | .0118 | .958 | .957 | .997 / .998 | .932 / .930 |
     | 2020 | LR | .0202 | .0198 | .943 | .947 | .902 / .916 | .960 / .960 |
     | 2020 | LightGBM | .0238 | .0235 | .938 | .935 | .906 / .908 | .951 / .947 |
     | 2021 | LR | .0202 | .0202 | .938 | .938 | .941 / .948 | .936 / .932 |
     | 2021 | LightGBM | .0238 | .0236 | .931 | .928 | .944 / .951 | .924 / .917 |
     | 2022 | LR | .0227 | .0227 | .939 | .938 | .954 / .944 | .932 / .935 |
     | 2022 | LightGBM | .0250 | .0253 | .921 | .915 | .917 / .911 | .923 / .916 |

   * **Background:** the "none" share follows the length of the visit, not the outcome: 33% of the deaths in the department with or without an arrest reason, 34.5% of the arrest survivors; short visits chart fewer conditions.
   * **Panel:** the advocate: the block brings no gain, so there is nothing for the label to leak through; the critic: if the gain came from documentation the rule asks to harmonise or drop, not to note, and dropping costs nothing.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with a note (implemented) | 22 boxes and the count stay; the note gives the measurement | the history a triage nurse often has; measured harmless | not certain the triage desk holds it in this form |
     | B | Drop the block | 22 boxes and `n_chronic_conditions` leave | removes the doubt; costs no score | loses the history a deployed model may have; 23 fewer inputs |

   * **Recommendation:** A, keep with the note: the block (measured with 21 boxes) changes log loss by 2% or less and its gain does not track the documentation; B is a safe alternative if you prefer no doubt. **Decision:** A or B?

   **Notes for the AI:** on B, remove `CHRONIC`, `NOCHRON` and `TOTCHRON` from `TRIAGE_ITEMS`, the masking and `keep`, drop the chronic and drift bullets' block text, update `task_summary.known`, and re-run `dataset check`, the leak and task probes and the TP-4 baseline.

   [^c1]: **LEAK-13** (Must): class-specific recording conventions are harmonised; **LEAK-10** (Must): a feature holds only what existed at the prediction point.

   **Andrej (2026-11-30, as implemented):** (no note)

   **Resolved (2026-11-30, Andrej):** A: the 22 chronic-condition boxes and their count stay as inputs, with the note.

3. **Add 2018 as a fifth test window by exception to the half-of-the-data floor?**

   * **Problem:**
     - Three of the four test windows are the pandemic years 2020-2022, when the death rate nearly doubles and fewer patients are transferred out; only 2019 tests the years before.
     - A 2018 window would train on 49.98% of the rows (57,844 of 115,731), 22 rows under the floor, so it needs your exception[^w1].
   * **Effect on the task:** with one pre-pandemic window, the ranking of models before the pandemic rests on 43 deaths; a second pre-pandemic window adds 45.
   * **Experiments:** untuned LightGBM ROC AUC 0.959 in 2019 against 0.916-0.939 in 2020-2022; the level's own rates 0.884 against 0.840-0.862 (builder's runs; the window sizes are in the horizon block).
   * **Consistency:** follows `hotel_booking_demand`, whose window trains on 48.3% by exception[^w2]; the register already counts exceptions to this rule on five datasets, and this would add one.
   * **Panel:** the advocate and the critic both back adding 2018.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Four windows (implemented) | 2019-2022, every window above the floor | no exception | one pre-pandemic test year |
     | B | Add 2018 by exception | five windows, 2018 trains on 49.98% | two pre-pandemic test years, 45 more test deaths | an exception, 22 rows under the floor |

   * **Recommendation:** B, add 2018: the shortfall is 22 rows and both sides of the panel back it. **Decision:** A or B?

   **Notes for the AI:** on B, set `n_windows=5` in `TemporalSplits`, rewrite the splits comment (five windows, the exception), add the record line `**Exception to SPLIT-14 (<date>, <curator>):** the 2018 window trains on 49.98% of the rows (57,844 of 115,731), 22 short of half; it is the second test year before the pandemic. Serves P<k>: ...` and the same case in the Cases table of SPLIT-14 in `splits.md`, then re-run `dataset check` and `dataset windows`.

   [^w1]: **SPLIT-14** (Must): at least 3 windows, each training on at least half of the data; a window under half is the curator's exception, down to 30%. **SPLIT-15** (Should for the older windows): aim at the SPLIT-33 count of splits.
   [^w2]: `hotel_booking_demand`: a window training on 48.3% kept by the curator's exception.

   **Answer (AI, 2026-11-30):**
   * **Changed numbers:** after the transfers left (issue 1), a 2018 window trains on 49.996% of the rows (56,298 of 112,603), 4 rows under the floor, not 22.
   * **Related:** half-year windows (issue 4, B) would give two pre-pandemic windows without an exception and settle this issue.

   **Andrej (2026-11-30, change):** Option B: Add 2018 by exception.

   **Resolved (2026-11-30, Andrej):** B: five yearly windows, 2018-2022; the 2018 window trains on 49.996% of the visits (56,298 of 112,603), 4 short of half, by exception; the four others on 62.2% to 91.2%. `n_windows=5`, the splits comment and the accepted `splits_train_under_half` warning carry the reason; TP-4 on 2018: logistic regression 25.6% below the level's rates (ROC AUC 0.979 against 0.903). `dataset check` 0 errors; task probe: linear beats the dummy on 5 of 5 windows.

4. **Test windows of one survey year or of half a year?**

   * **Problem:**
     - The horizon of one survey year is our assumption: the source says nothing on how often a triage model is refitted.
     - One-year windows give 4 splits against the 9 the split protocol aims at[^h2]; half-year windows would give 9.
   * **How the data were collected:** NHAMCS draws a new national sample of hospitals each year, and each sampled emergency department reports the visits of one randomly assigned 4-week period of that year, abstracted from the visit records of that period. The public file dates a visit by year, month and weekday; it has no day. So a year is the survey's sampling round, not a wave dated after the fact. The month is in the file, so half-year windows can be cut; the two halves of a year hold different hospitals of that year's sample.
   * **Why whole years were chosen:** to keep each window one complete sampling round and enough deaths per window (43-59 a year against 21-33 a half-year)[^h3].
   * **Experiments:** the comparison with the triage levels (untuned logistic regression and LightGBM against each level's training death rate, log loss; after the transfers left).

     | Windows | Splits | Test deaths per window | Train share of the first window | LR log loss below the level's rates | LightGBM |
     |---|---|---|---|---|---|
     | one year, 2019-2022 (implemented) | 4 | 43-59 (206 in all) | 61.7% | 22-33% (SD 5.5) | 9-25% |
     | half a year, 2018-H2 to 2022-H2 | 9 | 21-33 (229 in all) | 56.6% | 9-41% (SD 8.7), below the rates in 9 of 9 | -21% to +36% (worse than the rates in 2 of 9) |

   * **Effect on the task:** half-years reach the 9 splits, test 2018-H2 and 2019-H1 before the pandemic (two pre-pandemic windows, which issue 3 asks for by exception), and train on the newest half-year each time. Each window's score rests on about 25 deaths, so single windows swing more (one LightGBM window 21% worse than the rates); the mean over 9 windows is about as stable as over 4.
   * **Consistency:** the horizon is the curator's call[^h1]; wider windows are preferred where small ones make the score noise[^h3]; the older windows aim at the split protocol's count[^h2].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | One-year windows (implemented) | 4 windows, 2019-2022 | one sampling round per window; 43-59 deaths each | 4 splits; one pre-pandemic window |
     | B | Half-year windows | `half_year` time column from year and month (or `month` order), 9 windows of 6 months, 2018-H2 to 2022-H2, horizon 6 months | 9 splits; two pre-pandemic windows without an exception (issue 3 becomes moot); a refit every 6 months is plausible | 21-33 deaths per window, noisier single windows[^h3]; the halves split a sampling round, so seasons alternate between windows |

   * **Recommendation:** B, medium confidence: it reaches the split count and the second pre-pandemic window without an exception, and the noise per window is spread over 9 windows. **Decision:** A or B? (B settles issue 3.)

   **Andrej (2026-11-30, horizon, discuss):** Since the one year is our assumption, we could easily reduce to half year and get the required no. of splits. Was the data collected in survey waves with the date retrospectively, or what is the reason for using whole years?

   **Notes for the AI:** On B: add a `half_year` column (year + 0.5 for months 7-12) as the time column, not a feature (the year and month stay inputs as now), `Temporal(on="half_year", splits=TemporalSplits(window=1, unit="unique", n_windows=9), horizon=6, horizon_unit="months")` or the equivalent the API takes; rewrite `splits_comment` (why half-years, the 9 windows, 56.6% first train share) and the `split` summary; close issue 3 as superseded by this decision; re-run `dataset check`, `dataset windows` and the time and leak probes. Evidence script: the add run's TP-4 script with half-year windows, one LightGBM seed.

   [^h1]: **SPLIT-12** (Should): the horizon is a human judgment from the source; the curator signs off on the horizon and the test windows.
   [^h2]: **SPLIT-33** (Should) and **SPLIT-15**: 9 splits for a table of this size; a temporal task aims at that count and accepts fewer with the reason.
   [^h3]: **SPLIT-17** (Should): widen windows that get too small; where windows near the floor make each window's score noise, use wider windows and fewer splits.

   **Andrej (2026-11-30, as implemented):** In this case we go with one year windows, to get enough positives and also to keep a full year survey together as test data, reflecting the data collection process (side note: not the use case, but still is reasonable to avoid specifics introduced in new surveys stretching over windows). Horizon: Option B, A plus 2018.

   **Resolved (2026-11-30, Andrej):** A: one-year windows, plus the 2018 window of issue 3 (horizon option B). The splits comment gives the reason: a window keeps one whole survey year, enough deaths and a year's sample together.

**Review panel:** ship after changes (mediator). Claim audit: 24 claims, 20 hold, 3 refuted (all fixed; the third, two more unlabelled 2014 values, was cosmetic and its code comment now names them), 1 untested (the chronic block, measured by the mediator). Blind review: include with changes; main concerns the rare positives per test year and the metric. Task gamer: could not game the task (best attack +0.0015 ROC AUC, within noise). Debate: agreed on no leak, not trivial, the row filters, log loss and the 2018 window; disputed: the transfers (issue 1) and the chronic block (issue 2). Full panel, 11 agents and two rebuttal turns. The blind reviewer and the task gamer ran as general-purpose agents told to stay in their folders, since the custom agents and the gamer's guard were not loaded in this session; reading the codebook PDF loaded a repository CLAUDE.md into the blind reviewer's context, which it says it did not use, and its report cites no rule or curation note, so it was kept.

<details><summary>Claim audit</summary>

**Claim auditor (NHAMCS), 2026-11-30 — 24 claims: 20 hold, 3 refuted, 1 untested; raw recount (codebook doc22-ed-508.pdf)**
Holds: 167,945; 51 DOA + 917 admitted unknown (no overlap; HDSTAT -8/-9 only when ADMITHOS=1) (USE-5); no-triage drop 51,246/226 (-8 34,267/125, 7 7,010/30, -9 5,417/50, 0 4,552/21) (USE-7); 115,731 / 408 (138 ED, 271 hospital, 1 both in 2016; HDSTAT=2 never without ADMITHOS=1); deaths/yr 45,43,39,30,45,43,47,57,59, rate 0.266-0.581%; 2,066 transfers alive, 0 deaths (271->125/yr); IMMEDR "NOT imputed" since 2012, 27.8% nonresponse verbatim; "Hospital codes are randomly assigned each year" verbatim (SPLIT-9); HR 998 (79), DBP 998 (30) -> missing (codebook Doppler/palpated); zeros HR 20, SBP 8, SpO2 64 within ranges (also 13 DBP and 27 RR zeros kept, unmentioned); NOCHRON 2 (840) -> boxes missing; temp 84.0-109.9 F; age top-coded 94 (259); arrest 105/87, unconscious 810/72, 903 visits 144 deaths (LEAK-4, SEL-5); TP-4 re-read 20.8-31.3%, 0.939-0.974 vs 0.840-0.884; without 903: 14.0-23.9%, 0.908-0.968 vs 0.757-0.854; 19 exact repeats (38 rows); obesity 5.05% vs 8.39% of all rows; sleep apnoea 1.3%->3.6%, CKD 1.9%->4.2%; children 25,283/10; 2018 window 0.49981 (57,844), 2017 0.39477 (SPLIT-33); test windows 43, 47, 57, 59 positives, ROC AUC computable (MET-2); readme terms lines 16, 29, 85.
Refuted: 1. "the same 21 boxes in every year 2014-2022" — SUBSTAB (substance abuse or dependence) is a 22nd box every year: marked on 8,198 task visits (7.1%), 6.1%->9.2%; shipped boxes minus n_chronic_conditions = -1 on exactly those rows (side channel). Fix: add SUBSTAB as substance_abuse, fix comment, rebuild. (Should; FE / USE-3)
2. Value labels agree 2014-2022 "but for the wording of two levels" — also EPISODE 1/2 in 2014 and SEEN72 -7 unlabelled in 2014; no data effect (all decoded with 2022 words). (cosmetic)
3. Use case "refines the level as published triage models do against the ESI level (Raita 2019)" — overstated: Raita's models leave ESI out of inputs; ESI is the reference. Fix: "as published triage models are compared against the ESI level" or cite a source feeding the level in. (USE-6)
Partly: metric reason: Raita abstract names AUC and net benefit (decision curves) + under/over-triage counts; NRI not in abstract; fallback stands (MET-1, MET-5).
Untested: chronic conditions known at triage (boxes may be filled from chart during visit) (LEAK-10): column auditor.
Side: 21 boxes ship as categorical 0.0/1.0 not decoded No/Yes; TRANOTH = non-psychiatric hospital: another 1,066 visits to psychiatric hospital also count alive unchecked (not in the 2,066); record collection_period 1992-2022 vs 2014-2022.

</details>

<details><summary>Column audit</summary>

**Column auditor (NHAMCS), 2026-11-30 — codebook + Stata labels 2014-2022**
Files: nothing missing (no 2023 ED file; 2012-13 and earlier out with reasons; post-triage items out).
Columns fine: year, month, day_of_week, arrival_hour (HHMM->hours); triage_level ordinal 1-5, 0/7/-8/-9 dropped (USE-6, USE-7); demographics (proxies missing, top code 94); arrived_by_ambulance, ambulance_transfer_from_hospital (-7 = not arrived by ambulance level); expected_payer 8 levels (untested caveat: billing updatable after visit); vitals "Initial vital signs", 998 -> missing, zeros kept (field swaps: problem 3); pain_scale; seen_in_this_ed_last_72h (wording changed 2016; 2014-15 "...and discharged?": note); episode; reason_for_visit_1..5 arrival complaints (one "Dead on arrival" RFV is a 2020 survivor, harmless; LEAK-4 checked).
Problems: 1. SUBSTAB left out but counted (Should, CLEAN-12): 22nd box every year; TOTCHRON = 21 boxes + SUBSTAB in 100% of rows (21 alone 90.2-94.3%); note "same 21 boxes" wrong; SUBSTAB Yes 8,198 task rows (5.5-9.2%/yr, 27 deaths). Fix: read SUBSTAB as substance_misuse (NOCHRON masking), correct note. ETOHAB label "Alcohol abuse" (2014) vs "misuse, abuse, or dependence" (2015+): note.
2. Chronic conditions recorded differently by what happened (question, LEAK-13 / Class-dependent Recording): Census FRs abstracted from the visit record ("All record abstraction was done by Census FRs"); longer stays more documentation. "None" share: died in ED 33%, died in hospital 8.5%; age 65+ & level 1-2: died ED 21%, died hospital 5%, admitted survived 4%. Same level/age: admitted ~1-2 more conditions than discharged (level 5, 65-79: 4.06 vs 1.91). Real comorbidity vs documentation inseparable; blurs death classes, inflates admitted; not held in the same form at triage. Options A keep + note + score without chronic block / B drop 22 boxes + count, measure cost / C keep only n_chronic_conditions. Settle by score with/without block on the 4 windows (no models fitted).
3. Impossible vitals from field swaps (CLEAN-11, low): RR >80: 227 rows (3 deaths), values 96-123 with normal SpO2 (oximetry typed into RR); SpO2 1-49: 239 rows (5 deaths), mostly equals RR (16, 17, 20). Fix: RR >90 -> missing; SpO2 1-49 -> missing when equal to RR; or keep with note. Arrest zeros stay (RR 0: 27 rows, 11 deaths).
4. Drift note understates: most chronic boxes step up in 2020 (hypertension 25% -> 29.5%, depression 11% -> 14.6%, hyperlipidemia 9.6% -> 13.2%; mean count 1.19 -> 1.48); Emergent 9.8% -> 15.6%; self-pay 10.9% -> 5.1% (2022): describe as a 2020 case-mix step.
Clean: dtype probe 6 false positives; no unlabelled decoded values; no residual negative codes; SBP never < DBP; NOCHRON 2 masking right (840; TOTCHRON -9 exactly there); no post-triage item read; missingness stable per year (pain 19% -> 29%, never one-sided).

</details>

<details><summary>Split audit</summary>

**Split auditor (NHAMCS), 2026-11-30 — verdict right with notes (no models; scores from builder)**
Tree (SPLIT-36): Survey -> SUR.meets (later round) -> ORDER.order yes (year; year+month gives month order) -> ORDER.windows yes -> ORDER.small no -> L-ORDER.windows (= definition). Adding 2018 = a SPLIT-14 exception, same leaf.
Checks: time column = visit year, prediction at triage (USE-3); no inputs issued ahead; newest period complete (2022 16,025 raw visits vs 2021 16,207, 12 months, highest death rate 0.58%); labels known at ED/hospital discharge (days-weeks) vs yearly windows: gap 0 holds (Dec admissions resolving after cutoff: handful, unmeasured); floor training shares 91.2/82.2/73.9/62.2%; 2018 49.98% (57,844, 22 short), 2017 39.48%; test 9,587-13,559 rows, 43-59 deaths; window count target 9, reached 4 (floor); feature drift low (PSI 0.034-0.082, mostly month and ethnicity); hospital codes redrawn yearly, not inputs; 132-226 hospitals/yr; all task deaths in 24-41 hospitals.
Pandemic shift real: death rate all visits 0.31-0.35% (2014-19) vs 0.48-0.56% (2020-22); visits without triage level 27-30% vs 35-36%; admitted 8-11% vs 12-13%; transfers fell to 1.23% in 2022 (fewer transfers = more deaths seen: observation change inside newest window).
Problems: 1. Three of four windows pandemic; only 2019 pre-pandemic (Should, SPLIT-15): LightGBM 0.959 (2019) vs 0.916-0.939 (2020-22); level baseline 0.884 vs 0.840-0.862; pre-pandemic ranking rests on 43 deaths. Mildest fix: add 2018 by exception (B: 22 rows under floor, +45 deaths). 2. Splits comment calls the year the only time key: VMONTH + year orders by month; argue yearly length instead: survey year is NHAMCS's sampling round (each hospital reports one 4-week period), shorter windows hold different hospitals and season; half-year windows 21-33 deaths (SPLIT-17). Reword. 3. Source silent on horizon/refit (SPLIT-12): state assumption: one-year window, yearly refit from the annual round; gap 0 assumes actor trains on own records; a model from public files faces NCHS release lag (~2 years, unchecked) = one-year gap (option E).
Horizon: one-year window right; length/refit one survey year (assumption); gap 0 (label delay days-weeks; own records assumed); frame 2019-2022 (2014-18 training-only by floor; 2014 first year with all chronic items).
Options: A (implemented) yearly 2019-22: 4 windows, lowest train 62.2%, 13,559/43, 9,587/47, 10,471/57, 10,164/59; no exception; 3 of 4 pandemic. B A+2018: 5, 49.98%, adds 14,106/45; exception 22 rows; 2 pre-pandemic. C B+2017: 6, 39.48%, adds 12,157/30; deep exception; noisy. D 2-year windows 2017-18/2019-20/2021-22: 3, 39.48%, 26,263/75, 23,146/90, 20,635/116; exception; wider than refit. E yearly with 1-year gap: 3+1, 62.2% (2019 49.98%), keeps 3 above floor; 2019 needs exception. F half-year 2018H2-2022H2: 9, 56.6%, ~4,300-7,500 rows / 21-33 deaths; noise-sized, seasonal; needs year-month time column. (Not rec.) Feb-Jan years: 5, 51.4%, 9,144-14,328 / 44-62; moves the cut; newest window 11 months.
Recommendation: B with a curator CC line; fallback A. C, D, F add noise not coverage.
Not found: near copies/recent-label shortcut; season-shaped windows; time on risk/weights; no hospital id shipped.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner (NHAMCS), 2026-11-30 — no models**
Fit: approximate. Inputs are the triage desk's; keeping the nurse's level as input right (USE-6). Target death is a proxy for time-critical illness; deaths after transfer/discharge unseen (USE-5, USE-8).
1. Most deaths are not preventable under-triage: 271 of 408 in hospital, often days later (comorbidity, cancer, comfort care); 144 (35%) arrest/unconscious, almost all level 1. The use case's cases: deaths in levels 3-5 = 87 over nine years (screening counts, before year filter), only 10 in levels 4-5. Pooled AUC 0.94-0.97 mostly measures level 1 and arrests. Expert change: critical outcome (ICU or death; Raita 2019, KATE, e-triage), ~2% events; = draft issue 3 (separate task); caveat ICU depends partly on the level.
2. Transfers count alive: 2,066 unchecked; transfers out are disproportionately sickest (STEMI, stroke, trauma to tertiary), noise piles in levels 1-2 at small EDs. Options A keep + note; B leave transfers out as unknown outcome (consistent with the 917 admitted unknowns); C note only. Leans B; cost: filter on a post-triage event the deployed model cannot apply: curator weighs.
3. Missing input: mental status (AVPU/GCS), strongest triage predictor, only via "unconscious" RFV; weight and point-of-care glucose absent. Weakens, does not invalidate.
4. Pandemic years: 3 of 4 windows 2020-22 (higher deaths, fewer transfers); accept and note.
5. Children pooled: 25,283 visits, 10 deaths; age is input; adults-only would match Raita; low priority.
6. Ethics low: race and payer known at registration, legitimate; tools increasingly leave them out; note, don't drop.
Row/test: one row = one triage decision; earlier-years train / later test matches deployment; redrawn hospital codes are what deployment meets.
Would not use on this evidence: arrests carry the headline AUC; wants calibration/discrimination within levels 2-3, alert rate at a staffable threshold, a target matching action.
Metric: partly. ROC AUC threshold-free (MET-8) but rewards ranking obvious arrests. Declare log_loss instead (proper rule; refine a risk estimate; MET-1, MET-8; precedents gusto_i_mi_mortality, heart_disease; matches TP-4). Within-level AUC would score under-calls (level as scoring column, MET-2) but 0-3 deaths in levels 4-5 per window. PR AUC not justified by imbalance alone (MET-9).
Rules: USE-1, USE-5, USE-6, USE-8, MET-1, MET-2, MET-8, MET-9.

</details>

<details><summary>Blind reviewer</summary>

**Blind reviewer (NHAMCS), 2026-11-30 — clean room only (note: reading the codebook PDF auto-loaded a repository CLAUDE.md into its context; it says it did not use it; it cites no rule ID or curation note, so kept)**
Verdict: include with changes; real triage-time risk task, clear signal; target undocumented, ~a fifth of positives near-certain, too few positives per test year.
1. Rare positives, noisy test scores: 408 of 115,731 (0.35%); test years 2019-2022 hold 43, 47, 57, 59 deaths; LightGBM AP 0.52, 0.22, 0.35, 0.37; ROC AUC near ceiling 0.92-0.96 vs triage alone 0.89-0.91. Change: score log loss or AP rather than ROC AUC; consider pooling windows (e.g. 2020-22) so each holds >100 positives.
2. Target definition not stated in task.md: DOA, DIEDED, HDSTAT (-8 not available, 2 dead); 0.35% fits "died in ED or in hospital, DOA excluded"; if unknown HDSTAT coded No, some deaths labelled survivors. Change: write the exact rule, say how unknown HDSTAT handled, drop unknown outcomes. (The definition does drop them: task.md lacks it.)
3. Cardiac arrest makes part trivial: 105 arrest rows, 87 died (83%) = 21% of positives; 55% of arrest deaths have no vitals (CPR on arrival, near DOA); not a leak; without arrest and unconscious rows AUC still 0.89-0.94. Change: consider excluding arrest-on-arrival or document.
4. Rows selected by recorded triage: IMMEDR unimputed, 27.8% item nonresponse in 2022, codes for no triage / ED does not triage: about a quarter or more dropped; source warns about combining years for trending. Change: keep with "not triaged/unknown" or document the filter.
5. Death rate drifts: 0.25-0.32% 2014-19 vs 0.49-0.58% 2020-22 (COVID + nonresponse; ESA response 40.2% in 2022); Emergent share 9.8% -> 15.6%; temporal split right; 2019 easier; note.
6. Preparation: HR 0 (20 rows), RR 0 (27) fit arrests but RR up to 150 implausible: clip/NaN; vitals missing in ~20% of deaths vs 3% survivors: legitimate signal; n_chronic_conditions = sum of 21 flags (redundant, harmless); reason_for_visit_1..5 ~700 levels each; comorbidity flags float 0/1 could be categorical; 19 identical-feature rows negligible; no weight (PATWT not needed): correct.
Task and evaluation sound; features triage-time; no post-triage leak; year split matches deployment; hospitals recur = deployment.
Could not check: raw files / target reproduction; DOA removal; unknown HDSTAT coding; exact windows (assumed 2019-22).

</details>

<details><summary>Task gamer</summary>

**Task gamer (NHAMCS), 2026-11-30 — participant kit only**
Verdict: could not game; every attack within seed/noise (~±0.01 AUC per split, ±0.003 on mean of 4).
Honest: untuned LightGBM 3 seeds 0.916-0.970 per split, mean 0.9334-0.9350; + random column 0.9358-0.9365; regularized 3 seeds averaged 0.9231/0.9185/0.9408/0.9468, mean 0.9323. Test windows 43-59 deaths.
Exploits: none beat noise; best +0.0015 (row position). Flaws hurting honest model: train last 3 years only 0.9378 / 2020+ only 0.9376: within noise. Drift: death rate ~doubles from 2020 (0.25-0.32% vs 0.49-0.58%).
Nothing found: formats (vitals whole numbers; temperature decimals flat 0.21-0.32%; off-grid arrival times all missing, 2 deaths in 1,769; format features 0.9338). Missing values alone AUC 0.664 (vitals missing 30% of deaths vs 3.6%; pain missing 54% vs 23%; vitals 0 ~2% deaths vs ~0.01% survivors; adding counts 0.9327 vs 0.9323): signal, not exploit (arrest patients cannot have vitals); settles if NHAMCS fills triage vitals later from chart. Row order: sorted by year; within-year position AUC 0.41-0.56 (hospital order); as feature 0.9315/0.9338; neighbour averages 0.9301; next-row agreement ~0.50. Copies: 19 exact duplicates; no test row has an exact copy in its training set. Train+test statistics: frequency of vitals/age 0.9362 (noise); train-vs-test classifier 0.63-0.65 driven by RFV (new COVID codes) and month = drift; year constant within window; dropping year 0.9330. Single features: triage alone 0.84-0.87; triage + ambulance rule 0.85-0.93; arrest/CPR/unconscious RFV + triage 0.84-0.91; 69 of 80 first-reason cardiac arrest died, 4/4 CPR died: easy signal at triage, not a leak. No post-outcome column. No weight, no global scaling.
Web: 2022 readme silent on death coding, DOA, missing triage, file order (in PDF, not read).
Could not check: whether died counts DOA (it does not: definition excludes DOA); whether no-triage rows dropped (yes, by USE-7); whether triage vitals recorded at triage.

</details>

<details><summary>Precedent checker</summary>

**Precedent checker (NHAMCS), 2026-11-30 — register 6,140 decisions; siblings nhamcs_ed_hospitalization, mimic_iv_ed_triage have no curator decision**
Consistent: triage level as input (USE-6) vs breast_cancer_prediction (expert read valid input, 2026-10-15 and 11-29/30; retired Trivial because log loss matched category rates and within-category AUC 0.53-0.66; here log loss 21-31% below, within-level AUC 0.79-0.97, stated); arrest/unconscious RFV kept (arrival complaints, gain reported with and without 903 visits; LEAK-4, SEL-5); no-triage rows dropped (USE-7 Must; bias_correction_r, 100 m taxi; ljubljana_primary_tumor set apart: tissue type not the corrected input); admitted unknown-status dropped (cirrhosis 2026-10-14, heart_failure_followup 2026-10-21); unweighted ROC AUC fallback (nhanes_dxa_body_fat, Andrej 2026-11-26); hospitals recur across train/test years (wisconsin 97.6% recur, temporal kept); children+adults pooled (no precedent; info).
Departure 1 (no written reason): one-year windows while VMONTH ships. 2026-11-18..20 Andrej resized six definitions under the half floor to shorter windows reaching 9 splits ("the one-year length was our convention"): kickstarter half-years, ieee three weeks, sberbank one month, mercedes 233 cars, wine_quality 292 wines, alfa_battle_2_0_task_2. Under-half kept only where nothing shorter: hotel_booking_demand, nhanes_dxa_body_fat ("the cycle is the finest time"), anes_voting_2026. Rough count: half-year windows 2018 H2 - 2022 H2 = 9 windows, each training > half. Options: a yearly as exception (rare deaths 30-59/yr; half-year 15-30 deaths noisy; whole year covers seasons) / b half-year or quarterly by year+month, all > half (follows resizes; few deaths, seasons split) / c yearly + 2018 exception (as hotel 48.3%) / d amend SPLIT-15 for rare events. Rec: a if rare deaths accepted as distinguishing, else b. Rules SPLIT-14, 15, 33.
Departure 2: 917 admitted unknown dropped but 2,066 transfers kept as "alive unchecked" though equally unknown; "in this hospital" text makes them formally correct, but use case/fit are about death in general. Options: a keep as No with "death in this hospital" target (approximate) / b drop like the 917 / c flag as input. Rec b, or a with explicit target wording (USE-5).
Minor: zero vitals — gusto set zero pulse/BP to missing in Killip I (CLEAN-11); here HR 0 (20), SBP 0 (8), SpO2 0 (64) kept as "patients in arrest" without cross-check vs arrest RFV, level, other vitals; 64 oximetry zeros a lot: run the crosstab.
Drift: none; register flags SPLIT-14 for amendment (exceptions on 5 datasets); option c adds one.

</details>

<details><summary>Advocate</summary>

**Advocate opening brief (NHAMCS): ship after definition-level fixes**
1. No leak, every input held at triage (LEAK-10, USE-3): post-triage items out (column auditor); gamer could not game (best +0.0015, row position); no test row with exact copy in training; blind: no post-triage leak; arrest/unconscious RFV are arrival complaints (LEAK-4, SEL-5); without the 903, LR 0.91-0.97 vs level 0.76-0.85.
2. Not trivial vs the nurse's level (TP-4; level as input USE-6): LR log loss 21-31% below each level's death rate; within-level AUC 0.79-0.97 in levels 1-3; unlike breast_cancer_prediction (log loss matched, within-category 0.53-0.66).
3. Row filters follow Must rules and precedent: 51,246 no-triage visits out (USE-7); 917 unknown + 51 DOA out (USE-5; cirrhosis 2026-10-14, heart_failure 2026-10-21); claims recounted exactly (20/24 hold).
4. Split matches deployment (SPLIT-36, SPLIT-15): L-ORDER.windows; windows train >= 62.2%; newest complete; gap 0; PSI 0.034-0.082. One-year windows: survey year = sampling round, each hospital one 4-week period; half-years hold different hospitals/seasons, 21-33 deaths (option F noise-sized): like nhanes_dxa_body_fat ("the cycle is the finest time"), not the six resizes (precedent option a). Pandemic concern: add 2018 as curator exception (option B; 22 rows short; +45 deaths; hotel_booking_demand 48.3%).
5. Real problems fixed in definition (remedy ladder): SUBSTAB 22nd box (CLEAN-12; -1 on its 8,198 rows): read as substance_misuse, fix comment; field-swap vitals (CLEAN-11): RR >90 missing, SpO2 1-49 missing when = RR, arrest zeros stay; Raita wording (USE-6) "compared against the ESI level"; drift note 2020 case-mix step.
6. Transfers: keep as No, state target exactly (USE-5; precedent option a): 2,066 left this hospital alive (known), 917 dropped have no outcome; target says "died in the department or before discharge from it"; fit approximate; dropping filters on a post-triage event. Fix: one sentence in target and fit_reason.
7. Weighing calls not blockers: chronic block (LEAK-13): run with/without on 4 windows; option A keep + note + report score; B drop only if gain rests on it. Metric: ROC AUC fallback follows nhanes_dxa_body_fat (2026-11-26); log loss one-line change (gusto, heart_disease; matches TP-4). Death-or-ICU separate task; adults-only low priority.
Concessions: 43-59 positives per window; headline AUC leans on arrests; misses deaths after discharge/transfer: notes or curator choices.

</details>

<details><summary>Critic</summary>

**Critic opening brief (NHAMCS): ship only after changes; not exclusion**
1. Target treats the same unknown outcome two ways (USE-5 Must): 917 admitted unknown dropped, 2,066 transfers kept as alive (equally unknown); transfers disproportionately sickest (STEMI, stroke, trauma) -> false "alive" in levels 1-2 at small EDs; further 1,066 transfers to psychiatric hospitals also alive unchecked; precedent departure 2 option b. Remedy: drop transfers like the 917; if kept, target = "death in this hospital" with gap note.
2. Chronic boxes may be recorded differently by outcome (LEAK-13, LEAK-10 Must): Census staff fill from visit record, not triage form; "None" 33% of died-in-ED vs 8.5% died-in-hospital; same level/age admitted carry 1-2 more conditions (level 5, 65-79: 4.06 vs 1.91); blurs death classes; not held in this form at triage. Remedy: score with/without 22 boxes on 4 windows; drop if gain tracks documentation, else keep with note.
3. SUBSTAB missing but counted (CLEAN-12 Should): 8,198 rows (7.1%, 27 deaths); n_chronic minus boxes = -1 there (side channel); "same 21 boxes" false. Remedy: add substance_abuse with NOCHRON masking, fix comment, rebuild.
4. ROC AUC rewards ranking obvious arrests, not refining the level (MET-1 Must, MET-8 Should): pooled 0.92-0.97 carried by level 1 + arrests (35% of deaths in 903 visits); only 87 deaths in levels 3-5 over nine years; TP-4 case rests on log loss; heart_disease precedent (2026-11-29); DP and blind ask for probability metric. Remedy: declare log_loss.
5. Three of four windows pandemic (SPLIT-15 Should): only 2019 pre-pandemic (43 deaths); LightGBM 0.959 (2019) vs 0.916-0.939; death rate ~doubles; splits comment wrongly calls year the only time key (VMONTH ships); one-year windows undocumented departure from 11-18..20 resizes. Remedy: add 2018 by exception (49.98%, 22 rows under; +45 deaths; option B) with curator CC; reword comment to argue yearly length (survey round; half-years 21-33 deaths).
6. Implausible vitals from swapped fields (CLEAN-11 Should): RR 96-123 with normal SpO2 (227 rows); SpO2 1-49 mostly = RR (239); 64 oximetry zeros kept as arrest but never cross-tabbed vs arrest RFV (gusto set comparable zeros missing). Remedy: RR >90 missing; SpO2 1-49 = RR missing; run zeros-vs-arrest crosstab, keep only supported zeros.
7. Text claims not matching data (USE-6; record-definition drift): record says Raita "refines the level" (refuted: ESI only reference); record 2,943 transfers vs definition 2,066; collection_period 1992-2022 vs 2014-2022; drift note understates 2020 step (hypertension 25% -> 29.5%, self-pay 10.9% -> 5.1%). Remedy: correct.
Not argued: arrests as inputs (LEAK-4, SEL-5; TP-4 margin holds without them); children pooled; death-or-ICU separate task.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal (NHAMCS)**
Verdict agreed (ship after changes). Disputes transfers; chronic boxes only on default until test runs.
1. Transfers disputed: not "equally unknown": the 917 have HDSTAT -8/-9 (target missing); for transfers the defined target ("died in the department or before discharge from it") is known (left alive; 0 deaths among 2,066). Dropping filters on post-triage disposition the deployed model cannot apply (DP names the cost). USE-5 asks for a known target. Concedes fallback: say "death in this hospital" outright, gap note, count 1,066 psychiatric transfers in it (keep with note; no row change); dropping anyway = curator weighing, not a Must.
2. Chronic boxes: agree test (with/without 22 boxes on 4 windows); "None" shares confounded (ED deaths mostly arrests with short stays, nothing charted: 55% of arrest deaths without vitals); LEAK-13 needs gain to follow documentation; keep until test points to drop.
3. SUBSTAB conceded (CLEAN-12).
4. Metric conceded: log loss (MET-1, MET-8; TP-4 measure; heart_disease closer than nhanes_dxa). Correction: margin not carried by arrests alone: within-level AUC 0.79-0.97 levels 1-3; log loss 14-24% better without the 903.
5. Split conceded: 2018 by exception (option B) with curator CC; reword comment (survey-year length; SPLIT-15, SPLIT-17).
6. Vitals conceded with zero check: RR >90 missing; SpO2 1-49 = RR missing (CLEAN-11); crosstab 64 oximetry zeros vs arrest RFV, level, other vitals; keep supported, rest missing (as gusto).
7. Text conceded: Raita wording (USE-6); reconcile record 2,943 vs definition 2,066 transfers (1,066 psychiatric may explain part: check); collection_period 2014-2022; 2020 case-mix step.
All conceded changes are definition fixes; task and signal remain.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal (NHAMCS)**
Concedes: 1 no leak; 2 not trivial (TP-4; unlike breast); 3 row filters (USE-7, DOA, 917 USE-5); 4 split (yearly argued by survey round as nhanes_dxa; 2018 by exception option B; comment reworded) settles own point 5; 5 definition fixes (SUBSTAB, swapped vitals, Raita, drift) settle points 3 and 7, but oximetry zeros still unchecked (64 vs arrest RFV/level/vitals; gusto set comparable zeros missing; CLEAN-11): run crosstab, keep only supported zeros.
Disputes: 6 Transfers (USE-5 Must): use case is flagging under-called patients at risk of dying, not leaving alive; transfers are sickest (STEMI, stroke, trauma) -> wrong labels in levels 1-2 rows that drive the score; keeping them as No uses the same post-triage event inside the label; dropping unknown outcomes is what the definition does for the 917 (cirrhosis, heart_failure precedents); 1,066 psychiatric transfers unaddressed. Ask: option b drop; fallback a only with target "death in this hospital" and fit note naming 2,066 + 1,066.
7a Chronic block (LEAK-13 Must): agree test decides; disputes "weighing call": evidence exists ("None" 33% died-in-ED vs 8.5% died-in-hospital; admitted 1-2 more conditions at same level/age); if gain from documentation, LEAK-13 requires harmonise-or-drop, not a note.
7b Metric (MET-1 Must, MET-8): nhanes_dxa precedent concerns weighting, not AUC vs log loss; headline AUC leans on arrests (conceded); TP-4 rests on log loss; heart_disease closer. Ask: log_loss.
Agrees: deaths per window note; arrest share reported. No new facts.

</details>

<details><summary>Mediator</summary>

**Mediator (NHAMCS), 2026-11-30 — rows rebuilt from the raw files equal the shipped table: 115,731 / 408**
Judgment record: Verdict ship after changes. Validity: SEL holds; USE-1 holds (approximate); USE-5 holds once target says "death in this hospital"; USE-6, USE-7 hold; LEAK-10 holds; LEAK-4/LEAK-37 arrest RFV kept, note matches measurement; LEAK-13 chronic block measured: no gain (keep with note); SPLIT-14/15 hold with 4 windows (2018 exception for curator). Value: TP-4 margin (log loss 21-31% lower, within-level AUC 0.79-0.97); 43-59 deaths per test window. Quality: CLEAN-11 zero and field-swapped vitals to fix; CLEAN-12 SUBSTAB to add. Weighed: source +, use case +, few positives -, pandemic-heavy windows -. For the curator: transfers, chronic block (A/B), 2018 exception.
Exp 1 chronic block (21 boxes + count) with/without (LR; LGBM mean 3 seeds): log loss / AUC / AUC ED deaths vs survivors / AUC hospital deaths vs survivors:
2019 LR .0108/.0108, .974/.978, .995/.995, .961/.967; LGBM .0119/.0118, .958/.957, .997/.998, .932/.930
2020 LR .0202/.0198, .943/.947, .902/.916, .960/.960; LGBM .0238/.0235, .938/.935, .906/.908, .951/.947
2021 LR .0202/.0202, .938/.938, .941/.948, .936/.932; LGBM .0238/.0236, .931/.928, .944/.951, .924/.917
2022 LR .0227/.0227, .939/.938, .954/.944, .932/.935; LGBM .0250/.0253, .921/.915, .917/.911, .923/.916
Block changes log loss <= ±2%, AUC <= 0.007, often favouring drop; gain doesn't follow documentation (ED-death AUC mostly higher without; LGBM +0.002..+0.008 on hospital deaths); "None" share follows the visit (33% ED deaths with or without arrest RFV, 34.5% arrest survivors, vs 8% hospital deaths): short visits fewer conditions charted; models don't exploit it.
Exp 2 zero vitals: SpO2 0 (64): 9 level 1 or arrest RFV (7 died); other 55 levels 2-5, all survived, 34 normal HR and BP. HR 0 (20): 10 supported / 10 not. RR 0 (27): 13 / 14. DBP 0 (13): 8 / 5. SBP 0 (8): all supported (level 1). Every death with a zero vital is level 1 or arrest RFV and died in ED. 2018 cluster: consecutive young psychiatric visits with HR, RR, SpO2 all 0 and BP missing = "not taken" coded 0. Arrest-RFV visits (903): SpO2 positive 805, missing 92, zero 6: arrest usually shown by missing vitals, not zeros.
Changes now: 1 zero vitals (CLEAN-11): 0 -> missing unless level Immediate or arrest RFV (55 SpO2, 10 HR, 14 RR, 5 DBP; none a death); correct note (gusto precedent). 2 field swaps: RR >90 missing; SpO2 1-49 = RR missing. 3 SUBSTAB as substance_misuse with NOCHRON masking; fix "same 21 boxes" (n_chronic minus boxes -1 on 8,198 rows). 4 Metric log_loss (MET-1, MET-8): both sides agree after rebuttals; TP-4 rests on log loss; headline AUC leans on arrests; heart_disease precedent (nhanes_dxa was about weighting). 5 Target text (USE-5): "death in the ED or in this hospital"; fit note names 2,066 transfers to other hospitals + 1,066 to psychiatric hospitals counted alive. 6 Wording (USE-6): "as published triage models are compared against the ESI level". 7 Splits comment (SPLIT-12, SPLIT-17): yearly length from survey round (one 4-week period per hospital; half-years 21-33 deaths); don't call year the only time key (VMONTH ships). 8 Notes: drift = 2020 case-mix step (hypertension 25% -> 29.5%, self-pay 10.9% -> 5.1%); missing vitals AUC 0.66 alone (30% deaths vs 3.6% survivors), natural, write once as "Classes recorded differently" note; chronic block numbers. 9 Record (not edited): collection_period -> 2014-2022; fix 2,943 vs 2,066 transfers.
Issues for curator: 1 Transfers (USE-5 Must; validity): with "this hospital" target neither fallback breaks the Must; weighing call. Critic: sickest patients, noise in level 1-2 rows; 917 unknowns dropped (cirrhosis, heart_failure). Advocate: target known (left alive; 0 deaths among 2,066); dropping filters on post-triage disposition. Settles: transfers by level and scores with transfers dropped (not run). Lean keep with restated target.
2 Chronic block (LEAK-13): measured no gain, none following documentation; option A keep with note (rec.) / B drop (costs nothing; removes doubt boxes not held at triage: LEAK-10, Census abstraction).
3 2018 window (SPLIT-14 Must exception, SPLIT-15 Should): trains on 49.98%, 22 rows under floor; needs CC line; both sides back option B (second pre-pandemic test year); precedent hotel_booking_demand 48.3%.
4 Separate tasks (low): death-or-ICU (Raita), adults only.
Agreed facts / Horizon: 167,945 - 51 DOA - 917 unknown - 51,246 no level = 115,731 / 408 (138 ED, 270 hospital, + one 2016 visit coded both); arrest/unconscious 903 visits hold 144 deaths; TP-4 without them 14-24%; hospital codes redrawn yearly. Horizon: window one survey year, step one year (yearly refit assumed; source silent); gap 0 (labels days-weeks; NCHS ~2-year release lag unchecked; option E models it); period data 2014-2022, test frame 2019-2022 (A) or 2018-2022 (B).
Window options: A (built) 2019-2022 (4), lowest train 62.2% (91.2/82.2/73.9/62.2), 13,559/43, 9,587/47, 10,471/57, 10,164/59; B A+2018 (5), 49.98%, adds 14,106/45, exception; C B+2017 (6), 39.48%, adds 12,157/30; D three 2-year windows, 39.48%, 26,263/75, 23,146/90, 20,635/116; E yearly with 1-year gap, 2019 needs exception; F half-years (9), 56.6%, 21-33 deaths each, not recommended.
Gamer exploits mapped (none beat noise; best +0.0015): row position LEAK-6 no gain; number format LEAK-13/probe 17 none; missing vitals (0.66) LEAK-13/LEAK-40 known to builder, not in notes: add note (change 8); zero vitals CLEAN-11 known, note refuted (change 1); arrest RFV + level (69/80 died) LEAK-4/LEAK-37/SEL-5 known, size matches; train-vs-test 0.63-0.65 SPLIT-15 drift known; 19 duplicates LEAK-16 known, kept with note.
Consistency: followed breast (TP-4 margin sets apart), cirrhosis/heart_failure (unknown dropped), gusto (zero vitals), nhanes_dxa (survey round finest unit), hotel_booking (2018 exception model). Departure from 11-18..20 resizes: set apart by survey round and 21-33 deaths per half-year (splits comment must say). Departure transfers vs 917: set apart by target known under "this hospital" wording; else issue 1.

</details>
