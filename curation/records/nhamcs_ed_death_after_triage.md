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

CC (2026-12-01, Lennart): late "Cardiac arrest" reasons below level Immediate stay inputs, with a note (review issue 6, option A, confirming Andrej's decision).

CC (2026-12-01, Lennart): no gap; the actor is the department training on its own records (review issue 7, option A, confirming Andrej's decision).

CC (2026-12-01, Lennart): a sixth test window, 2017, by a second exception (review issue 8, option B); changes Andrej's decision of 2026-11-30 on the horizon (option B, five windows 2018-2022). Six one-year windows 2017-2022; a seventh, 2016, would train on 27.7%, under 30%.

**Exception to SPLIT-14 (2026-12-01, Lennart):** the 2017 window trains on 39.49% of the rows (44,467 of 112,603); it is the third test year before the pandemic. Fact: the 30% floor allows it, and a death count is no stop (SPLIT-16), as `anes_voting_2026` (down to 40.0%) and `nhanes_dxa_body_fat` (a fifth cycle at 43.6%) took every round the floor allows. Serves P4: a split that mirrors the application, with less of the mean score resting on the three pandemic years.

CC (2026-12-01, Lennart): the agreed corrections applied, rows 1-5 and 7-10 (review issue 9, option A), written for the six windows of issue 8; row 6 waits on issue 5.

CC (2026-12-01, Lennart): Transfers: dropped here as outcome unknown, since NHAMCS has no source label for a patient after a transfer (USE-5); crash2_trauma_early_death labels transfers No because its trial protocol fixes the endpoint (death in hospital within 28 days).

CC (2026-12-01, Lennart): Sibling candidate, open: ICU admission or death (Raita et al. 2019; ADMIT 1, critical care unit), about 5 times the events, 94-99 a year at levels 3-5 (2019, 2022); a separate task, not a re-target of this one, since ICU admission is decided after triage.

**Assessment (AI, 2026-12-01):** applied issues 6 A, 7 A, 8 B and 9 A (rows 1-5, 7-10) in the definition. Six windows 2017-2022 (11,831 / 13,734 / 13,172 / 9,302 / 10,152 / 9,945 rows, 30 / 45 / 43 / 47 / 57 / 59 deaths; training shares 39.49%, 49.997%, 62.2%-91.2%). Cleaning: "Cardiopulmonary resuscitation" (16 visits, 15 deaths) joins the arrest reasons, the three truncated reason labels take their code (17 codes), 9 temperatures of 107.4-109.9 F (no death) set missing, the transfer filter no longer reads the label (no row changes); rows and deaths unchanged (112,603, 408). TP-4 on the six windows: logistic regression 19-33% below each level's rates in log loss (C=1 to 0.1), 10-21% below a level x arrest table, 6-22% below a level x arrest x ambulance table, 13-28% without the 845 arrest visits; ROC AUC 0.94-0.98 against 0.84-0.90; default LightGBM worse than the level's rates by 51-360%, a regularised one (min 200 rows per leaf) 4-26% better, not the 21-36% the second round reported. Level 1 and the arrest visits (1.6-2.7% of the test rows) earn 31-71% of the logistic regression's gain. Chronic block, six windows: log loss -0.6% to +6.4% with it at C=1 (worse in 5 of 6), -1.3% to +2.2% at C=0.1 (worse in 2 of 6). Task probe (6 of 6 splits): no flag, logistic regression 0.0176 against 0.0216 for the level alone and 0.0278 for the class share. Leak probe: no test row with a copy in training, the pain-scale missing flag at ROC AUC 0.63 at most; the all-features model reads 0.91 (0.82 for the definition before these changes, on five or six windows; which change moves it was not found, the truncated labels not), still below the task probe's logistic regression (0.954). `dataset check`: 0 errors, 3 warnings (year values near-pure, 9 distinct years, 6 of 9 target splits), 2 infos; README regenerated, checksum v2:9c2beafe. Source year set to 2017, the first publication of the oldest file read (2014 file, April 2017 on CDC's server), as on nhanes_dxa_body_fat.

CC (2026-12-01, Lennart): the chronic-condition boxes leave the inputs (review issue 5, option B; changes Andrej's decision of 2026-11-30 on issue 2, option A): the 22 boxes and their count are `NonFeature` under LEAK-10, since no source places them at the triage desk and the codebook says they are abstracted from the medical record. Issue 9's row 6 is applied for B.

**Assessment (AI, 2026-12-01):** issue 5 B applied: 27 inputs instead of 50, rows and deaths unchanged (112,603, 408). TP-4 on six windows without the block: logistic regression 21-33% below each level's rates in log loss (C=1 to 0.1; with the block 19-33%), 11-22% below a level x arrest table, 8-24% below a level x arrest x ambulance table, 14-27% without the 845 arrest visits; ROC AUC 0.94-0.98 against 0.84-0.90; default LightGBM 55-256% worse than the level's rates, regularised 6-27% better; level 1 and the arrest visits earn 32-69% of the gain. Task probe (6 of 6 splits): no flag, logistic regression 0.0174 (0.0176 with the block), level alone 0.0220, class share 0.0278. Leak probe: no copies, all features 0.848, pain-scale missing flag 0.63. `dataset check`: 0 errors, 3 warnings (year values near-pure, 9 distinct years, 6 of 9 splits), 1 info (19 duplicate rows; 18 with the block); the rare-rate-shift info on the chronic boxes is gone. README regenerated, checksum v2:a0d69288.

## Review

**Outcome:** added. Second round (2026-12-01): Lennart added 2017 as a sixth test window (2017-2022), confirmed issues 6 and 7 and applied the agreed corrections; issue 5 is settled: the 22 chronic-condition boxes and their count leave the inputs (B, LEAK-10); nothing is open. The rest of this outcome is as of the first round. 112,603 visits with a triage level to US emergency departments sampled by NCHS's NHAMCS survey in 2014-2022, target death in the ED or in this hospital (408 deaths, 0.36%), inputs the triage-time items with the nurse's level; five yearly test windows 2018-2022, metric log loss. The panel recommends shipping after changes. Applied in the definition: zero vital signs outside arrest and vitals typed into the wrong field set to missing, the 22nd chronic box (substance misuse) added, log loss declared (for your metric mark), the target restated as death in the ED or in this hospital, and the notes and splits comment corrected. Decided by Andrej on 2026-11-30 and applied: the 3,128 transfers dropped as outcome unknown (issue 1), the chronic block kept (issue 2), 2018 added as a fifth window by exception (issue 3, H), one-year windows (issue 4). Validity: no leak found (the task gamer could not beat noise, the post-triage items are not read); the arrest and unconscious reasons for visit stay inputs. Value: a logistic regression beats each level's own death rate by 17-33% in log loss on the five windows (11-26% without the 842 arrest and unconscious visits; second-round claim audit), unlike `breast_cancer_prediction`. Re-run after the changes: the leak probe finds no test row with a copy in training and a single missing-value flag at ROC AUC 0.63 at most (pain scale; all the flags together 0.66); the task probe on log loss, five windows, flags nothing (logistic regression 0.0189 against 0.0232 for the level alone and 0.0298 for the class share). Risks: 43-59 deaths per test window, three of the five windows in the pandemic years, deaths after a transfer or discharge unseen. `dataset check` (second round): 0 errors, 4 warnings (year values near-pure because deaths are rare, 9 distinct years, 5 of 9 target splits, `raw_files_changed` from the stale README), 2 infos. Not built. Second round (2026-12-01): issues 5 to 9 are open.

**Main points:** Keep the transferred patients as survivors with the restated target (issue 1)? Keep the chronic-condition boxes (issue 2)? Add 2018 as a fifth test window by exception (issue 3)? Sign off the horizon (one survey year, no gap; issue H). Metric box: the definition now declares `log_loss` from context, changed from the builder's `roc_auc` fallback, because the task refines the level's own risk, which log loss scores and a ranking does not, and the pooled ROC AUC is carried by level 1 and the arrests; mark it or ask for the fallback back. Second round (2026-12-01, for Lennart): issues 5 to 9 (the chronic block with a kept-leak note or dropped; late arrest codes; the actor behind the no-gap horizon; a sixth window, 2017; the agreed corrections).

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

5. **Keep the chronic-condition boxes with a kept-leak note, or drop them?**

   * **Problem:**
     - Census staff fill the 22 chronic-condition boxes from the whole visit record, and within the same triage level and age band an admitted survivor is far less often marked "none" than a discharged one, while every death in hospital (271 of 408) was an admitted visit.
     - Issue 2 kept the block because its effect was measured at 2% or less and did not follow the documentation; on today's table the effect is up to 4%, mostly in favour of dropping, and no measurement shows a gain.
     - A score shows whether the block helps a model, not whether its recording changed after the outcome, so keeping it now needs a note that gives the admission table, or the block goes[^r5a].
   * **Reopens:** Issue 2, settled by Andrej on 2026-11-30 as option A (the 22 boxes and their count stay, with the note); keeping the block without a note on how its recording follows admission no longer stands.
   * **Background:** The codebook says "All record abstraction was done by Census FRs" (field representatives) and that from 2012 they "abstracted data from medical records for nearly all sampled visits", so the boxes come from the visit's whole chart, not only the triage form. Part of the gap between admitted and discharged patients is real illness, and no test on this table separates the two. Raita et al. 2019, the triage-model paper on NHAMCS, count comorbidities among the inputs a triage desk has.
   * **Effect on the task:** If the boxes carried the admission, a model could tell deaths in hospital from survivors with information the triage desk lacks; measured, the block gives no gain today, so the risk is a channel a stronger model might find, not a score that is inflated now.
   * **Experiments:** share of visits marked "none", by outcome, within triage level and age band (column auditor, the 112,603 task rows; "-": not reported by the column auditor, whose report leaves it unexplained; these level and age cells hold few deaths in all, 9, 18 and 0 on the definition's frame):

     | Level, age | Admitted, alive | Not admitted, alive | Died in hospital | Died in the ED |
     |---|---|---|---|---|
     | 2, 18-44 | 22.9% | 42.1% | - | - |
     | 3, 45-64 | 12.9% | 28.3% | - | - |
     | 4, 45-64 | 13.8% | 36.7% | - | - |
     | 1, 45-64 | 8.7% | 33.7% | 5.9% | 31.0% |
     | 1, 65+ | 4.5% | 12.2% | 9.1% | 19.6% |

     The block with and without, recorded in issue 2 against this round (log loss, lower is better; logistic regression unless named; five yearly windows 2018-2022 in this round):

     | Measure | Recorded (issue 2, 2026-11-30) | This round | Source |
     |---|---|---|---|
     | Log loss change with the block | 2% or less (four windows, 21 boxes, before the vitals cleaning, 115,731 rows) | +2.6%, +1.4%, +2.4%, -0.2%, +1.8% (worse with the block in 4 of 5 windows) | devil's advocate |
     | Largest log loss change | 2% | 4.1% (2020, C=1, better without); 3.5% at C=0.1 | claim auditor |
     | ROC AUC change | 0.007 or less | -0.008 to +0.002; up to 0.009 (2018) | devil's advocate; claim auditor |
     | Cost of removing the block, regularised LightGBM | not measured | 0.00005 (0.01791 without, 0.01786 with) | task gamer |

   * **Consistency:** Keeping inputs of uncertain timing with no measured gain follows `pips2_clinician_survival_predictions` (blood results drawn up to 72 hours after entry, kept; Andrej, 2026-11-30); it is set apart from `wild_type_attr_cardiac_amyloidosis` (retired 2026-11-26), whose undated codes were the diagnosis's own history[^r5b].
   * **Panel:** The fresh column auditor leans to dropping, the domain practitioner accepts the boxes as the triage history Raita uses, and the task gamer found nothing to exploit; the devil's advocate rates the decision as standing with stale numbers; the critic holds that the note is required because a score shows gain, not a change in recording, and the advocate conceded that and would not fight a drop; the mediator reopens it as a weighing call.
   * **Reflection:** Evidence misread and not re-run: "no gain, so no leak" answered whether the block helps the score, not the rule's test of whether the recording did not change, and the 2% was measured before the transfer drop, the 2018 window and the vitals cleaning changed the table.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with a kept-leak note (implemented) | the 22 boxes and `n_chronic_conditions` stay, as now; a new "Potential leak, kept on purpose" note gives the admission table and the measured effect (issue 9, row 6) | the history a triage nurse often has, as Raita treat it; follows pips2; no measured gain to remove | a block whose recording follows admission ships; the note, not the data, answers the rule |
     | B | Drop the block | the 22 boxes and `n_chronic_conditions` leave (23 columns) | removes the doubt; costs no score (logistic regression is better without in 4 of 5 windows); the stronger remedy | loses a history a deployed model may hold; 23 fewer inputs |

   * **Recommendation:** A, low confidence (the mediator's): it follows pips2, the block was measured before deciding as the rule asks, and the measured effect is nil; B is safe, costs nothing, and neither side of the debate would fight it. **Decision:** A or B?

   **Notes for the AI:** On A: apply row 6 of issue 9 and nothing else. On B: in `dataset.py` remove `*CHRONIC` and `"NOCHRON"` from `TRIAGE_ITEMS` (and `"TOTCHRON"` wherever it is read), the `**CHRONIC` and `TOTCHRON` renames, the `blank_history` masking, the chronic columns and `n_chronic_conditions` from `keep` and from the categorical list; drop the "Chronic conditions" bullet, the chronic part of the "Feature drift" bullet and the NOCHRON sentence of the codes bullet; remove "chronic conditions" from `task_summary.known`; skip row 6 of issue 9; re-run `dataset check`, the leak and task probes and the TP-4 baseline (logistic regression against each level's training death rate, five windows), regenerate the README, and add a `CC` line naming issue 5 B.

   [^r5a]: **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target away; out are attributes looked up after the outcome, unless the data shows they did not change. **LEAK-13** (Must): class-specific recording conventions are harmonised; first measure how much the fix removes.
   [^r5b]: `pips2_clinician_survival_predictions` (Andrej, 2026-11-30): blood results of uncertain timing kept; `wild_type_attr_cardiac_amyloidosis` (retired 2026-11-26). LEAK-13 keeps with a note also on `ljubljana_primary_tumor`, `biogeographical_ancestry_prediction` and `hepatitis_c_prediction`.

   **Lennart (2026-12-01, as implemented):** Option A.

   **Consistency check (AI, 2026-12-01):**
   - A keeps a LEAK-10 doubt[^c5a] because the boxes add nothing measurable, and cites `pips2_clinician_survival_predictions` (blood results of uncertain timing, kept) as its precedent; but the same day PiPS2 moves its landmark to day 4 (its issue 6, B), because a doubt on a Must rule counts whatever the gain.
   - A fact can set the two apart, yet neither record states it: in PiPS2 the dates show bloods drawn after the prediction point; for NHAMCS, no source read so far puts the boxes at the triage desk. Raita et al. 2019 (Crit Care 23:64, Methods, "Predictors") include "routinely available information at ED triage settings", among them "patient comorbidities", but their comorbidities are "30 Elixhauser comorbidity measures using the data of the International Classification of Diseases, Ninth Version, Clinical Modification (ICD-9-CM) codes", the visit's coded diagnoses, not these boxes. The 2022 codebook lists the boxes under "DOES PATIENT HAVE:" (page 42, items 61-84) without saying where on the chart they come from, and says that from 2012 "data collection agents abstracted data from medical records for nearly all sampled visits" (page 103). The ED Patient Record Form itself was not read.
   - The question: (a) keep the boxes, with a source that places them at the triage desk written into the notes as the fact that sets the case apart (none found yet); or (b) nothing sets it apart, so drop the boxes (option B of this issue).

   [^c5a]: **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target away.

   **Lennart (2026-12-01, as implemented):** Agree.

   **Answer (AI, 2026-12-01):**
   - Asked: the mark keeps the boxes (as implemented), and "Agree" answers the consistency check, whose two branches lead to different results; which one is meant?
   - No source read so far places the boxes at the triage desk, so branch (a) has no fact to rest on yet.

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, as a recorded exception (implemented) | the boxes stay; an `Exception to LEAK-10 (2026-12-01, Lennart)` line says no source places them at triage and that they add 6% or less to log loss | no change to the task | an exception to a Must rule without a fact that sets the case apart; PiPS2 moved its landmark on a similar doubt |
     | B | Drop the boxes | the 22 chronic-condition boxes leave the features (`NonFeature`, the reason above) | follows LEAK-10 and the PiPS2 call of the same day | loses inputs a triage nurse may well know, at a cost of under 6% |

   - **Recommendation:** B, as the same day's PiPS2 call; A if you read the boxes as history the patient reports at triage. **Decision:** A or B?

   **Lennart (2026-12-01, B):** Reply (B): Drop the boxes

   **Resolved (2026-12-01, Lennart):** B, changing Andrej's decision of 2026-11-30 (issue 2, A): the 22 chronic-condition boxes and `n_chronic_conditions` are declared `NonFeature` with the LEAK-10 reason (no source places them at the triage desk; the codebook says they are abstracted from the medical record), 50 inputs become 27; issue 9's row 6 is written for B as the notes' "Potential leak, removed" bullet with the admission table and the measured effect.

6. **Keep "Cardiac arrest" as an input when it is a late reason for visit below level Immediate?**

   * **Problem:**
     - The reasons for visit are coded from the abstracted record, and 14 visits below level Immediate (the most urgent of the five triage levels) carry "Cardiac arrest" as a reason, 8 of them deaths, 4 of them (2 deaths) in the fourth or fifth position.
     - Such a code may record an arrest that happened after triage, which the triage desk could not know[^r6a].
     - The data cannot show when the code was entered, and the effect is a handful of deaths.
   * **Background:** Examples from the column auditor: a walk-in at level Emergent with chest pain, shortness of breath, weakness and a fast heartbeat, and "Cardiac arrest" as the fifth reason, who died; an Urgent visit with ischaemic heart disease and the arrest fifth, who died. The arrest reasons as a whole stay inputs as what the patient arrives with (the first round's decision, not reopened).
   * **Effect on the task:** If these codes postdate triage, a model learns that a late arrest code below Immediate means death, which a deployed model would not see at triage; on 14 visits the effect on the score is small.
   * **Experiments:** counts on the 112,603 task rows (column auditor; positions 4-5 recounted on the definition's frame for this issue); not measured in the first round, and no score was run:

     | Group | Visits | Deaths |
     |---|---|---|
     | "Cardiac arrest" as a reason, level below Immediate | 14 | 8 |
     | of them, in reason position 4 or 5 | 4 | 2 |
     | Any arrest reason or resuscitation in position 4 or 5, level below Immediate (what B blanks) | 92 | 2 |
     | "Cardiopulmonary resuscitation" as a reason (all by ambulance, 15 at Immediate) | 16 | 15 |

   * **Panel:** Raised by the fresh column auditor; the critic proposes a note or blanking them; the advocate calls a note the mildest step; the mediator recommends the note, as both sides do.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, with a note (implemented) | the codes stay, as now; a new note in the reasons-for-visit bullet names the 14 visits and that their timing is unknown | no guess about timing the data cannot show; the effect is tiny | a few codes may postdate triage |
     | B | Blank late arrest codes | the arrest and resuscitation codes in reason positions 4-5 become missing when the level is not Immediate (92 visits, 2 deaths: 4 "Cardiac arrest" visits with 2 deaths and 88 "Unconscious on arrival" visits with none) | removes the possible late codes | a guess about timing; also removes true arrival complaints listed late, mostly unconscious arrivals |

   * **Recommendation:** A (the mediator's, which both sides propose): the timing cannot be shown from the data, and the effect is tiny. **Decision:** A or B?

   **Notes for the AI:** On A: in the reasons-for-visit bullet of `curation_comments` add "14 visits below level Immediate carry 'Cardiac arrest' as a reason (8 deaths), 4 of them (2 deaths) in the fourth or fifth position; the reasons are coded from the abstracted record, so some may record an arrest after triage; kept, as the timing cannot be shown (review issue 6, A)." On B: in `_clean`, after the reasons are decoded and before the zero-vital step, set `reason_for_visit_4` and `reason_for_visit_5` to missing where the value is in `ARREST_RFV` (with "Cardiopulmonary resuscitation" added, issue 9 row 7) and `triage_level != "Immediate"`; write the bullet with the count blanked; re-run `dataset check` and the leak and task probes.

   [^r6a]: **LEAK-10** (Must): a feature holds only what existed at the prediction point and never gives the target away.

   **Lennart (2026-12-01, as implemented):** Option A.

   **Resolved (2026-12-01, Lennart):** A, confirming Andrej's decision: the late "Cardiac arrest" codes stay inputs, and the reasons-for-visit bullet of the notes names the 14 visits below level Immediate (8 deaths; 4 in the fourth or fifth position, 2 deaths) and that their timing cannot be shown.

7. **Who trains the model: the department on its own records (no gap), or someone building from the public files (a one-year gap)?**

   * **Problem:**
     - The horizon has no gap because it assumes the department trains on its own records, while a model built from the public NHAMCS files waits for NCHS's release, about two years, which a one-year gap would simulate[^r7a].
     - Andrej chose the horizon row with yearly windows, no gap and 2018 over the row with a one-year gap, but gave his reason only for the windows, not for the gap[^r7c].
     - The triage level, first vital signs, arrival mode, age and payer are in any department's records, but the coded reasons for visit and the abstracted chronic boxes exist only in the survey.
   * **Reopens:** The horizon (H), resolved by Andrej on 2026-11-30 as option B (one-year windows, no gap, with 2018); only the gap is reopened, the windows stand.
   * **Background:** The label is known at the department or hospital discharge, days to weeks after the visit, so the department itself needs no gap; about 1-2 deaths a year are still unresolved when a window starts (split auditor). The release lag of about two years is in the notes as "not checked".
   * **Effect on the task:** With a gap each window's model trains on data a year older; scores worsen a little, the 2018 window is lost, and 2019 needs the same 4-row exception the 2018 window has now. The ranking of logistic regression against LightGBM does not change.
   * **Experiments:** logistic regression (C=0.05, one-hot) and LightGBM (400 trees, learning rate 0.02, 15 leaves, at least 100 rows per leaf), unweighted, log loss (lower is better), one fit per window (split auditor):

     | Option | Windows | Mean log loss, LR / LightGBM | On 2019-2022, LR / LightGBM | LR beats LightGBM | Recorded (horizon option E) |
     |---|---|---|---|---|---|
     | No gap (implemented) | 5 (2018 by exception) | 0.01738 / 0.01799 | 0.01866 / 0.01940 | 4 of 5 | - |
     | One-year gap | 4 (2019 by exception) | 0.01898 / 0.02053 | 0.01898 / 0.02053 (+1.7% / +5.8%) | 4 of 4 | not measured |

   * **Consistency:** No earlier call on the actor behind a gap was found by the precedent checker; the horizon and the gap are the curator's sign-off for a new temporal dataset[^r7b].
   * **Panel:** The fresh split auditor ranks this first: the inputs are survey items, so the curator should name the actor; the devil's advocate rates no gap as standing as a declared assumption; the advocate holds that the public file stands in for any department's triage record; the critic answers that the coded reasons and the chronic boxes exist only in the survey, and conceded no gap as a declared assumption; the mediator recommends A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | The department, no gap (implemented) | five windows as now; the horizon text names the actor and quotes the gap's cost (issue 9, row 1) | the triage desk's decision, with the survey standing in for its records; keeps the 2018 window | assumes records the survey only approximates (coded reasons, abstracted history) |
     | B | A public-file model, one-year gap | each window trains on the years up to two before it; 4 windows 2019-2022, 2019 by exception | the position of anyone who builds from the NHAMCS files | loses the 2018 window; 2019 needs an exception; models a lag not checked against NCHS's release dates |

   * **Recommendation:** A (the mediator's): the task is the triage desk's decision, and the survey stands in for its records. **Decision:** A or B?

   **Notes for the AI:** On A: apply row 1 of issue 9 (the actor and the measured cost in `splits_comment`). On B: add a one-year gap to `Temporal` (the API's gap argument, as on the other gapped definitions), keep `n_windows` so the windows are 2019-2022 (4) and check with `dataset windows`; rewrite the `splits_train_under_half` reason for the 2019 window (49.996%, 56,298 of 112,603; the second pre-pandemic window is gone), `splits_comment` (the actor, the release lag, the gap) and `task_summary.split`; add a `CC` line; re-run `dataset check`, `dataset windows`, the task probe and the TP-4 baseline.

   [^r7a]: **SPLIT-10** (Should): when a label is known only some time after its row, a model refit at a window's start knows only the rows whose label had arrived; simulate that with a gap.
   [^r7c]: Horizon, Andrej (2026-11-30, change): "Option B: A plus 2018. I don't want to sign off, I am actually in favor of B."
   [^r7b]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor predicts, the refit cadence); the curator signs off the horizon and the test windows of every new temporal dataset.

   **Lennart (2026-12-01, as implemented):** Option A.

   **Resolved (2026-12-01, Lennart):** A, confirming Andrej's decision: no gap, the actor is the department; the splits comment names the actor and the cost of a one-year gap (logistic regression +1.7%, LightGBM +5.8% in log loss on 2019-2022, and the 2018 window lost).

8. **Add 2017 as a sixth test window, or write down what stops it?**

   * **Problem:**
     - The splits comment says "a sixth, 2017, would train on 39.5%", which names no stop, since a window that trains on 30% to 50% of the data is the curator's call[^r8a].
     - Both earlier calls on repeated survey rounds went under half to add rounds (`anes_voting_2026` down to 40.0%, `nhanes_dxa_body_fat` a fifth cycle at 43.6%), and the reason 2018 was added, a second year before the pandemic, covers 2017 too[^r8b].
     - Five of the nine target splits are reached, and three of the five test windows are pandemic years.
   * **Reopens:** The horizon (H), resolved by Andrej on 2026-11-30 as option B (one-year windows, no gap, with 2018 by exception); option C, B plus 2017, was declined without a stated stop.
   * **Background:** The split protocol aims at 9 splits for a table of this size and asks the splits comment to name what stops more windows. A window's training share is the share of all rows in the years before it. Few deaths in a window are part of the task and no reason to change the split, so 2017's 30 deaths are no stop[^r8c].
   * **Effect on the task:** A sixth window adds a third pre-pandemic test year of 11,831 visits and 30 deaths, so less of the mean score rests on the pandemic years; that window's model sees 39.5% of the history.
   * **Experiments:** window sizes on the 112,603 task rows; recorded in the horizon block (before the transfer drop) against this round:

     | Test year | Rows | Deaths | Training share | Recorded (horizon block) | Source |
     |---|---|---|---|---|---|
     | 2016 | 13,309 | 39 | 27.7% (under the 30% minimum) | not listed | precedent checker |
     | 2017 | 11,831 | 30 | 39.49% | 12,157 visits, 30 deaths, 39.48% (option C) | precedent checker; claim auditor |
     | 2018 | 13,734 | 45 | 49.996% (the exception) | 13,734, 45, 49.996% (issue 3) | claim auditor |
     | 2019-2022 | 9,302-13,172 | 43-59 | 62.2%-91.2% | as now | split auditor |

     No model was scored on a 2017 window.
   * **Consistency:** Five windows depart from `anes_voting_2026` and `nhanes_dxa_body_fat` without a fact that sets the case apart; the 2018 exception itself follows them and `ieee_fraud_detection`, `mercedes_benz_greener_manufacturing` and `maps_router_eta_1m`[^r8b].
   * **Panel:** The precedent checker raised the departure; the split auditor read the comment's stop as correct; the advocate offered the stop "fewest deaths, and no kind of period that 2018 and 2019 lack"; the critic answered that a death count is no stop under the rule both sides apply to half-years, so only "no new kind of period" can stop it; the mediator recommends adding 2017 for consistency.
   * **Reflection:** A weighing the evidence now tips: the horizon table gave 2017 the cons "a deep exception; 30 deaths", but a death count is no reason to change the split, and the window is within the curator's 30%-50% range, so the decline rested on no fact that sets this case apart from anes and nhanes.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Five windows, with the stop written down (implemented) | the five windows stay; `splits_comment` names the stop "2017 adds no kind of period that 2018 and 2019 lack"; `splits_dimensions_off_protocol` accepted with that reason | no change to the split; no second exception | departs from anes and nhanes, which took the windows the 30% floor allows |
     | B | Add 2017 | `n_windows=6`, a second exception at 39.5%; the stop becomes "2016 would train on 27.7%, under 30%" | follows anes and nhanes; three pre-pandemic test years; 6 of 9 splits | a window on 39.5% of the rows; a second exception on this dataset |

   * **Recommendation:** B (the mediator's), for consistency with anes and nhanes, which took every window the 30% floor allows; A's stop ("no new kind of period") is a fact those two did not use, so A departs from them unless you hold it sets this case apart. **Decision:** A or B?

   **Notes for the AI:** On A: in `splits_comment` replace "a sixth, 2017, would train on 39.5%." with "a sixth, 2017, would train on 39.5% and adds no kind of period that 2018 and 2019 lack (curator, <date>, review issue 8, A)."; add `"splits_dimensions_off_protocol"` to `accepted_check_warnings` with the same reason and the count (5 of 9). On B: `TemporalSplits(window=1, unit="unique", n_windows=6)`; extend the `splits_train_under_half` reason with "and the 2017 window on 39.49% (44,467 of 112,603), the third year before the pandemic (curator, <date>)"; in `splits_comment` replace the 2017 sentence with "the sixth, 2017, trains on 39.5% by the same exception; a seventh, 2016, would train on 27.7%, under the 30% minimum"; add the record line `**Exception to SPLIT-14 (<date>, <curator>):** the 2017 window trains on 39.49% of the rows (44,467 of 112,603); it is the third test year before the pandemic. Serves P4: ...` through the store API, and leave the Cases row of SPLIT-14 in `splits.md` to the main session; re-run `dataset check`, `dataset windows`, the task probe and the TP-4 baseline on the 2017 window.

   [^r8a]: **SPLIT-14** (Must; amended 2026-11-08 and 2026-11-11, Lennart): every window trains on at least 50%; a window under 50% is the curator's exception, down to 30%. **SPLIT-15** (Must for the newest window, Should for the others): the windows aim at the split protocol's count (SPLIT-33, here 9); fewer are accepted, and the splits comment names the target, the count reached and what stops more windows; the length follows SPLIT-12 and is never shortened to reach the count.
   [^r8b]: `anes_voting_2026` (Lennart, 2026-11-11, issue 1 A: down to 40.0% to reach nine); `nhanes_dxa_body_fat` (Lennart, 2026-11-29, second round, issue 6 B: a fifth cycle at 43.6%, stopped by a sixth at 28.7%); `ieee_fraud_detection` (38.9%), `mercedes_benz_greener_manufacturing` (31.5%), `maps_router_eta_1m` (44.8%).
   [^r8c]: **SPLIT-16** (Must): few positives in a test window are part of the task, not a reason to change the split.

   **Lennart (2026-12-01, B):** Option B: Add 2017.

   **Resolved (2026-12-01, Lennart):** B, changing Andrej's decision of 2026-11-30 (horizon option B): six one-year windows 2017-2022 (`n_windows=6`), the 2017 window on 39.49% of the rows (44,467 of 112,603, 30 deaths) by a second exception to SPLIT-14 as amended 2026-11-11; the splits comment now stops at 2016, which would train on 27.7%, under 30%.

9. **Apply the agreed corrections?**

   * **Problem:**
     - The second round found stale numbers, two refuted claims, wrong citations, cleaning gaps and missing notes in the definition and the record, which both sides of the debate agree to fix.
     - None changes the rows, the target, the split or the metric (row 7 changes a few feature values), and the mediator calls each a change to make with no decision.
   * **Background:** A definition states only what holds and its numbers come from the shipped table[^r9a]; the cleaning rows follow the rules on impossible values and on decoding codes into their words[^r9b]; the transfer filter row follows the rule that unrecorded rows are found by a rule that does not read the label[^r9c].
   * **Changes:**

     | Row | Change | Source |
     |---|---|---|
     | 1 | `splits_comment`: drop the half-year "21-33 deaths" reason and its citation; rest the one-year length on the annual sampling round and the assumed yearly refit; quote the paired comparison (years and half-years separate the two models alike); name the actor (issue 7) and the cost of a one-year gap (LR +1.7%, LightGBM +5.8%); the 2017 sentence follows issue 8 | mediator, split auditor, devil's advocate, advocate, critic |
     | 2 | Metric reason: give the measured share (level 1 and the arrest visits, about 2% of the test rows, earn 34-72% of the logistic regression's log-loss gain); add Raita's decision curves (net benefit needs calibrated probabilities) as the source fact; drop "as on heart_disease and gusto_i_mi_mortality"; say ROC AUC also shows the gain over the level | devil's advocate, domain practitioner, precedent checker, claim auditor |
     | 3 | `fit_reason`: state the pooled scope and that only 7-16 deaths a year fall in levels 3-5 | domain practitioner, critic |
     | 4 | Stale and refuted numbers: default LightGBM loses to the level's rates (51-336%), a regularised one gains 21-36%; "22-33%" becomes "17-33% (LR, C=1 to 0.1)" with the stronger baselines (15-20% against level x arrest, 8-15% against level x arrest x ambulance); today's task probe flags nothing; recounts on the 112,603 rows; the chronic "2% or less" becomes "4% or less, mostly in favour of dropping"; the source's year, given as 2016 though the files read run 2014-2022, set by the house convention for a multi-year release | claim auditor, devil's advocate, column auditor |
     | 5 | Transfer filter: remove the label clause `& (df["DIEDED"] != 1)` (it removes no row); soften "mislabels the sickest" to the measured risks | precedent checker, devil's advocate, advocate, critic |
     | 6 | Chronic block: a "Potential leak, kept on purpose" note with the admission table and the measured effect (moot if issue 5 is B) | column auditor, critic, mediator |
     | 7 | Cleaning: add "Cardiopulmonary resuscitation" to `ARREST_RFV`; prefix the code on the three truncated reason labels that merge 17 codes; set the 9 temperatures of 107.4-109.9 F to missing; document the partial missing-share steps, Doppler in 2021-22, the 2016 wording change of the 72-hour item and the sex imputed for 0.1% | column auditor |
     | 8 | README: regenerate it from the nine 2014-2022 files (clears `raw_files_changed`; the checksum moves) | claim auditor, column auditor, devil's advocate |
     | 9 | Precedent line: write in this record (and, for the main session, in `crash2_trauma_early_death`) the fact that sets the two transfer decisions apart | precedent checker, advocate, critic |
     | 10 | Sibling task: record ICU admission or death (Raita's outcome) as an open candidate, not a separate choice left aside; not a re-target, since ICU admission is decided after triage | domain practitioner, advocate, critic |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Apply all | rows 1-10 in `dataset.py`, its README and the record (row 9's crash2 line by the main session) | the definition states only what holds; both sides of the debate agree | none found |
     | B | Apply all but named rows | as A without the rows the note names | lets the curator hold back a row | a row held back keeps a stale or wrong statement |
     | C | Leave as is (implemented) | no change | none found | the definition keeps a refuted claim, stale numbers and a filter that reads the label |

   * **Recommendation:** A (the mediator's): every row is a fact or a number both sides confirmed, and none changes the task. **Decision:** A, B (which rows to leave) or C?

   **Notes for the AI:** All edits in `datasets/_dev/tabarena-v0pt2/nhamcs_ed_death_after_triage/dataset.py`, then regenerate its README and re-run `dataset check` and the task probe; record lines through the store API, with a `CC` line naming the decision. Row 1: in `splits_comment` replace "so a shorter window holds other hospitals and another season rather than later visits of the same ones, and a half-year window would hold 21-33 deaths (SPLIT-17)." with "so a shorter window holds other hospitals and another season rather than later visits of the same ones."; replace "Half-year windows were weighed and declined (Andrej, 2026-11-30): a window keeps one whole survey year, enough deaths, and a year's sample together." with "Half-year windows were weighed and declined (Andrej, 2026-11-30): a window keeps one whole survey year and a year's sample together, and on a paired comparison of logistic regression against LightGBM years and half-years separate the two alike (paired t 2.07 against 1.29 with one pair of settings, 2.46 against 2.55 with another), so the round and the yearly refit decide (SPLIT-12)."; after "(not checked)" add "; the actor is the department (review issue 7, A); a one-year gap would cost logistic regression 1.7% and LightGBM 5.8% in log loss on 2019-2022 and remove the 2018 window"; the 2017 sentence as issue 8 decides. Row 2: in the metric reason replace "(TP-4 is measured on it: 22-33% below the level's rates); the pooled ROC AUC (0.94-0.98) is carried by level 1 and the 903 arrest and unconscious visits, which hold 35% of the deaths. Log loss, a strictly proper rule, scores calibration and discrimination together (MET-1, MET-8), as on heart_disease and gusto_i_mi_mortality." with "(TP-4 is measured on it: 17-33% below the level's rates); Raita's decision curves score net benefit, which needs calibrated probabilities. ROC AUC also shows the gain over the level (0.94-0.98 against 0.84-0.90), but both scores lean on level 1 and the arrest visits: about 2% of the test rows, they earn 34-72% of the logistic regression's log-loss gain (2018-2022). Log loss, a strictly proper rule, scores calibration and discrimination together (MET-1, MET-8)." Row 3: append to `fit_reason` "The score pools every level: level 1 and the arrest visits earn much of it, and only 7-16 deaths a year fall in levels 3-5, where under-triage is decided." Row 4: replace "Untuned LightGBM gains less (9-25%, and on rare positives without the 903 visits loses on one year)." with "Default LightGBM loses to the level's rates on log loss by 51-336% every year; a regularised one (400 trees, learning rate 0.02, 15 leaves, at least 200 rows per leaf) gains 21-36%."; "log loss 22-33%" becomes "log loss 17-33% (logistic regression, C=1 to 0.1; 15-20% below a level x arrest-reason table, 8-15% below a level x arrest x ambulance table)"; replace the "Note: the task probe ..." bullet with "Note: the task probe on log loss, five windows, flags nothing: logistic regression 0.0189, the triage level alone 0.0232, random forest 0.0220, LightGBM 0.0279, the class share 0.0298."; recounts: "903 visits hold 144 of the 408 deaths" becomes "842 visits hold 144", "87 of the 105 cardiac-arrest visits" becomes "87 of the 100", "72 of the 810 unconscious ones" becomes "72 of the 754", "of the 903 arrest visits, 92 have no oximetry, 6 a zero" recounted on the 842, "79 task visits" (heart rate 998) becomes 73, "NOCHRON 2, 840 visits" becomes 826, "(259 visits)" at age 94 becomes 249, "8,198 task visits" of substance misuse becomes 7,811 (recount its deaths and yearly share), children "25,283 visits" becomes 24,753 (recount the deaths), "19 rows repeat ... 38 rows share" becomes 18 and 36, and recount the zero-vital and field-swap counts on the 112,603 rows; in the chronic bullet "changes log loss by 2% or less and ROC AUC by 0.007 or less" becomes "changes log loss by 4% or less and ROC AUC by 0.009 or less, mostly in favour of dropping it (five windows, logistic regression)"; the source `year="2016"` and the bibtex year: use the year the house convention takes for a multi-year release (the newest file read, 2022, unless the convention says otherwise). Row 5: on the `transferred = ...` line of `_clean` delete `& (df["DIEDED"] != 1)`, and the same clause on the `unknown_status = ...` line (checked on the 167,945 raw rows: none of the 917 admitted visits of unknown status died in the department, so that clause removes no row; on the transfer line it keeps 2 raw transfers coded dead in the department, both without a triage level, which leave the task anyway); in the target bullet replace "and keeping them as alive mislabels the sickest" with "transfers carry a model risk of 0.5-1.6% against 0.3-0.5% for the other visits, and keeping or dropping them moves the score by under one point". Row 6 (only if issue 5 is A): replace "Kept, with the drop for the curator (review)." with "Potential leak, kept on purpose: the share marked 'none' follows admission within level and age (level 3, age 45-64: 12.9% of admitted survivors, 28.3% of discharged survivors; level 4, 45-64: 13.8% against 36.7%), and every death in hospital was admitted; the block gives no gain (logistic regression better without it in 4 of 5 windows; a regularised LightGBM loses 0.00005 without it); kept as the triage history Raita et al. use (review issue 5, A)." Row 7: add "Cardiopulmonary resuscitation" (the decoded label exactly as the data has it) to `ARREST_RFV` and name it in the reasons bullet (16 visits, 15 deaths); for the three truncated labels "Limitation of movement, stiffness of ...", "Other and unspecified symptoms refera..." and "Infection, inflammation, swelling of ..." prefix the RVC code to the words ("19003 Limitation of movement, ...") so each code keeps its own level; set `temperature_f` of 107 F or more to missing (9 visits, none died, above the codebook's reported range 89.6-105.6) and say so in the codes bullet; add a bullet on the partial missing-share steps (pain scale 19-20% to 25-29% from 2017, ethnicity about 22% to 10-12% from 2020, race 19-21% to 11-17%, heart rate 998 mostly in 2021-22, 57 of 73), the 72-hour item read "...and discharged" in 2014-2015, and sex imputed by NCHS for 0.1% of visits. Row 8: regenerate the README from the nine files of `_load_raw`, with the ed2012 and ed2013 zips out of the folder, and record the new checksum. Row 9: in this record's `## Comments` a `CC` line: "Transfers: dropped here as outcome unknown, since NHAMCS has no source label for a patient after a transfer (USE-5); crash2_trauma_early_death labels transfers No because its trial protocol fixes the endpoint (death in hospital within 28 days)." The matching line in `crash2_trauma_early_death` is for the main session. Row 10: in `## Comments` a `CC` line: "Sibling candidate, open: ICU admission or death (Raita et al. 2019; ADMIT 1, critical care unit), about 5 times the events, 94-99 a year at levels 3-5 (2019, 2022); a separate task, not a re-target of this one, since ICU admission is decided after triage."

   [^r9a]: **EV-1** (Must): facts before rules; a statement is checked against the data it describes.
   [^r9b]: **CLEAN-11** (Should): impossible values become missing and the row stays. **CLEAN-12** (Should): a code whose codebook says in words what it means is decoded into those words.
   [^r9c]: **LEAK-25** (Must; amended 2026-10-21, Lennart): "no event" mixed with "not recorded" is recovered when the unrecorded rows are located by a rule that does not read the label, and dropped.

   **Lennart (2026-12-01, A):** Option A: Apply all.

   **Resolved (2026-12-01, Lennart):** A: rows 1-5 and 7-10 applied in the definition, the README and this record, written for the six windows of issue 8 B (the TP-4 and metric numbers measured again on 2017-2022). Row 6 waits on issue 5, still open; row 9's line in `crash2_trauma_early_death` is left to the main session.

**Review panel:** ship after changes (second-round mediator, 2026-12-01). Second round: the transfer drop, the 2018 exception, the one-year windows and log loss stand, and no gap stands as a declared assumption whose actor goes to the curator (issue 7); keeping the chronic block without a note no longer stands (issue 5); late arrest codes (issue 6) and a sixth window in 2017 (issue 8) go to the curator; the corrections both sides agree on are issue 9. Claim audit: the main claim holds; the untuned LightGBM gain and the chronic block's size refuted, about ten counts stale after the transfer drop (issue 9). Blind review: include with changes; main concern 43-59 deaths per test window. Task gamer: barely gameable (best gain 0.00016 log loss, from the test year's own death rate). ship after changes (mediator). Claim audit: 24 claims, 20 hold, 3 refuted (all fixed; the third, two more unlabelled 2014 values, was cosmetic and its code comment now names them), 1 untested (the chronic block, measured by the mediator). Blind review: include with changes; main concerns the rare positives per test year and the metric. Task gamer: could not game the task (best attack +0.0015 ROC AUC, within noise). Debate: agreed on no leak, not trivial, the row filters, log loss and the 2018 window; disputed: the transfers (issue 1) and the chronic block (issue 2). Full panel, 11 agents and two rebuttal turns. The blind reviewer and the task gamer ran as general-purpose agents told to stay in their folders, since the custom agents and the gamer's guard were not loaded in this session; reading the codebook PDF loaded a repository CLAUDE.md into the blind reviewer's context, which it says it did not use, and its report cites no rule or curation note, so it was kept.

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

<details><summary>Second round 2026-12-01: Mediator</summary>

**Mediator: nhamcs_ed_death_after_triage (second round, 2026-12-01)**

I read every report (both opening briefs, both rebuttals, the devil's advocate and all seven phase-A reports), the decisions on trial, `dataset check`, the principles and the splits, metric and filter parts of `dataset.py`. I ran one experiment, on the window dispute.

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL holds; USE-5 holds (fit approximate; death is a narrow proxy for critical-care need, the ICU-or-death
  sibling to be recorded); USE-7 holds (untriaged visits dropped); LEAK-25 holds for the transfer drop (D1 stands; the
  label clause in the filter goes); LEAK-10/LEAK-13 triggered weakly by the chronic block (recording follows
  admission; measured gain is nil or negative), kept with a note or dropped (issue 1); SPLIT-12/14/15 hold with one
  recorded exception (2018); SPLIT-15's stop for 2017 is not named (issue 2); SPLIT-10 no-gap rests on a declared actor
  (issue 3).
Value: TP-4 holds with margin (LR 17-33% below the level's rates; 8-15% below a level x arrest x ambulance table;
  12-22% without level 1 and the arrest visits). MET-8 log loss stands; its reason needs the measured shares.
Quality: CLEAN-11/12 fixes (truncated RFV labels, temperatures of 107 F or more, CPR code), notes on missing-share steps.
Weighed: source + (official NCHS survey), size + (112,603 rows), events per window - (43-59; 7-16 at levels 3-5),
  pandemic drift (a real shift, three of five windows).
For the curator: issue 1 (chronic block, a weighing on LEAK-10), issue 2 (2017 window, a precedent departure), issue 3
  (the actor behind the no-gap horizon), issue 4 (late arrest codes, small).
```

**Past decisions**

| Decision | Ruling | What was tried |
|---|---|---|
| D1 drop the 3,128 transfers | **stands** | The devil's advocate and the claim auditor ran the settling test. LR margin is 24.9% with the transfers dropped and 23.9% with them kept; ROC AUC 0.955 against 0.953. LEAK-25 allows the drop. The reason "mislabels the sickest" is overstated (LR risk of a transfer 0.5-1.6% against 0.3-0.5% for the rest), so that wording changes. |
| D2 keep the chronic block | **reopen** (issue 1) | The "≤2%" does not reproduce (up to 4.1%, mostly in favour of dropping). The column auditor's admission table is new evidence. Keeping it with no note no longer stands, and both sides agree on that. |
| D3 2018 under the floor | **stands** | The share was recounted: 56,298 / 112,603 = 49.996%. The exception is inside SPLIT-14's range, with a CC line and a named fact. |
| D4 one-year windows | **stands** (not weakened; see the experiment below) | The paired comparison gives no edge to half-years. Only the SPLIT-17 citation falls, and that is a text fix. |
| D5 one year, no gap | **stands as a declared assumption**; the actor goes to issue 3 | The split auditor measured option C: a 1-year gap costs LR +1.7% and LightGBM +5.8%, and the 2018 window is lost. |
| D6 log loss | **stands** | Every report keeps it. Its reason overstates the contrast with ROC AUC: level 1 and the arrest visits also earn 34-72% of the log-loss gain. That is a text fix. |

**The decisive experiment: half-year or one-year windows**

The two measurements do not contradict each other. They use different model settings and measure different things. The devil's advocate measured the paired LR-minus-LightGBM gap. The split auditor measured the per-window spread. I recomputed the paired statistic from the split auditor's per-window table (LR C=0.05; LightGBM 400 trees, lr 0.02, 15 leaves, min_child 100):

| Design | Source (settings) | LR − LightGBM, pts | Paired t | LR ahead | SE of the mean LR gain |
|---|---|---|---|---|---|
| Years (5) | devil's advocate (his regularised LGBM) | 4.2 | 2.46 | 4/5 | 2.7 |
| Half-years (9) | devil's advocate | 4.7 | 2.55 | 8/9 | 3.3 |
| Years (5) | split auditor's table, recomputed | 2.4 | **2.07** | 4/5 | 1.9 |
| Half-years (9, from 2018H2) | split auditor's table, recomputed | 3.6 | **1.29** | 6/9 | 2.7 |
| Half-years (10, from 2018H1) | split auditor's table, recomputed | 3.1 | 1.23 | 6/10 | 2.5 |

What the experiment shows:
- **With one pair of models the designs tie.** With the other, years separate the models better.
- **The mean LR gain is more precise with years** under both settings.
- **The spread differs, as the split auditor found.** Per-window SD is 4.3 points for years against 7.8-8.0 for half-years, and LightGBM falls below the level's rates in 2022H2 under both settings.

So the devil's "weakened" rests on one setting and does not hold. With no edge to half-years, SPLIT-15 ("never shortened to reach the count") and the survey-round argument (SPLIT-12) decide, and D4 stands. The critic withdrew B after the rebuttals, and I agree.

**Changes to make now (no decision needed)**

1. **Splits comment (SPLIT-12, SPLIT-16, SPLIT-17).**
   - Drop the SPLIT-17 citation and the "21-33 deaths" reason. Rest the length on the annual sampling round and the assumed yearly refit.
   - Quote the paired comparison above.
   - Name the actor and the measured cost of a 1-year gap: LR +1.7%, LightGBM +5.8%.
   - The 2017 sentence follows issue 2.
2. **Metric reason (MET-5, MET-8).**
   - Give the measured share: level 1 and the arrest visits are about 2% of the test rows and earn 34-72% of LR's log-loss gain.
   - Add the source fact: Raita's decision curves (net benefit) need calibrated probabilities.
   - Stop leaning on "as on heart_disease and gusto". Their deciding fact (calibration in the source) does not hold here.
   - Note that ROC AUC also shows the gain over the level.
3. **`fit_reason` (USE-1, MET-1).** State the pooled scope and that only 7-16 deaths a year fall in levels 3-5.
4. **Refuted or stale numbers (EV-1).**
   - Untuned LightGBM does not gain 9-25%. It loses to the level's rates by 51-336%; a regularised one gains 21-36% (state the settings).
   - "22-33%" becomes "17-33% (LR, C=1 to 0.1)". Add the stronger baselines: 15-20% against level × arrest, 8-15% against level × arrest × ambulance.
   - Today's task probe flags nothing on five windows: LR 0.0189 against the level alone at 0.0232.
   - Recount on the 112,603 rows: 842 arrest visits holding 144 deaths (not 903); 24,753 children; 18 exact duplicates (36 sharing all features); 826 NOCHRON-blank; 249 at age 94; 7,811 substance misuse; 73 Doppler 998.
   - Chronic block "≤2%" becomes "≤4%, mostly in favour of dropping".
   - Fix the source year "2016".
5. **Transfer filter (LEAK-25).** Remove `& (df["DIEDED"] != 1)` (the transfer filter in `_clean`). It removes no rows, but the rule wants a filter that does not read the label. Soften D1's "mislabels the sickest" to the measured risks.
6. **Chronic block note (LEAK-13, LEAK-15; moot if issue 1 drops the block).** Add a `Potential leak, kept on purpose:` note with the column auditor's table, for example "none" in 12.9% of admitted survivors against 28.3% of discharged survivors at level 3, age 45-64. Add the measured effect (≤4%, better without the block in 4 of 5 windows).
7. **Cleaning (P7).**
   - Add "Cardiopulmonary resuscitation" to `ARREST_RFV` and the notes (16 visits, 15 deaths; no data change today).
   - Prefix the RVC code on the three truncated labels that merge 17 codes (CLEAN-12).
   - Set the 9 temperatures of 107.4-109.9 F to missing; none died, and they are outside the codebook's range (CLEAN-11).
   - Document the partial missing-share steps (pain scale, ethnicity, race), Doppler concentrated in 2021-22, the 2016 SEEN72 wording change (CLEAN-21) and sex imputed for 0.1% of visits.
8. **README.** Regenerate it from the nine 2014-2022 zips. This clears `raw_files_changed`; the checksum moves.
9. **Precedent line (consistency).** In this record and in crash2_trauma_early_death, write the fact that separates them. CRASH-2's protocol fixes the endpoint, so a living transfer is No by the source's label. NHAMCS has no source label, so an unknown death leaves the task (USE-5). Both sides and the precedent checker agree.
10. **Sibling task (USE-5).** Replace "not taken up, low priority" with an open candidate: ICU-or-death (Raita's outcome; `ADMIT`=1). It has about 5x the events, 94-99 a year at levels 3-5. Both sides reject it as a re-target, because ICU admission is a post-triage clinical decision. It is not a condition for shipping.

**Issues for the curator, ranked**

**1. Chronic-condition block: keep it with the note, or drop the 23 columns? (P4, LEAK-10 and LEAK-13, Must; reopens D2, Andrej 2026-11-30, keep)**
- **Problem:** Census staff abstract the boxes from the whole visit record, and how fully they are filled follows admission. Every in-hospital death (271 of 408) was admitted.
- **Effect:** none measurable on the score. The block makes LR worse in 4 of 5 windows (by up to 2.6-4.1%), and removing it costs the task gamer's model 0.00005.
- **Critic's best evidence:** the admission table. LEAK-10 asks whether the data "did not change", and a score cannot show that.
- **Advocate's best evidence:** zero or negative gain. Raita treats comorbidities as triage inputs. Precedent: pips2 (timing uncertain, kept).
- **Options:** (a) keep with the note from change 6 (implemented, with the note added); (b) drop the block and `n_chronic_conditions`.
- **Recommendation:** (a), low confidence, because it follows pips2 and LEAK-13's "measure first", and the measured effect is nil. (b) is safe, costs nothing, and is the higher rung of the remedy ladder; neither side would fight it.
- **Decision:** a or b.

**2. A sixth window, 2017 at 39.5% training share, or a named stop? (P4, SPLIT-15 Should; new, from the precedent checker)**
- **Problem:** "a sixth, 2017, would train on 39.5%" names no stop. SPLIT-14 leaves 30-50% to the curator.
- **Effect:** 6 of the 9 target splits instead of 5, and a third pre-pandemic year (11,831 visits, 30 deaths).
- **For adding:** both of Lennart's survey-round precedents went under half to add rounds (anes_voting_2026 at 40.0%, nhanes_dxa_body_fat at 43.6%). The 2018 exception's own reason (test the years before the pandemic) covers 2017.
- **For stopping:** 2017 adds no kind of period that 2018 and 2019 lack, and it would be a second exception. Its 30 deaths are no stop: SPLIT-16 says few positives are part of the task.
- **Options:** (a) five windows, with the stop "adds no new kind of period" written down and `splits_dimensions_off_protocol` accepted; (b) add 2017 (`n_windows=6`, a second exception, the stop "2016 at 27.7%, under 30%"); (c) amend SPLIT-14/15 so a window under half is taken only when it adds a kind of period the others lack (this reopens anes).
- **Recommendation:** (b), for consistency with anes and nhanes. Take (a) only with a stated stop that sets this case apart.
- **Decision:** a, b or c.

**3. Who is the actor behind the no-gap horizon? (P4, SPLIT-10 and SPLIT-12, Should; D5, Andrej 2026-11-30, "not a sign-off of A")**
- **Problem:** the comment assumes the department trains on its own records. A model built from the public NHAMCS files waits about two years for the release.
- **Effect:** a 1-year gap (option C) costs LR +1.7% and LightGBM +5.8%, removes the 2018 window, and needs the same 4-row exception for 2019. The model ranking does not change.
- **Advocate's best evidence:** the level, first vitals, arrival mode, age, payer and the 72-hour revisit are standard triage-record fields; the public file is a proxy for those records.
- **Critic's best evidence:** the coded reasons for visit and the abstracted chronic boxes exist only in the survey.
- **Options:** (a) the department, no gap (implemented), with the cost quoted per change 1; (b) a public-file model, with a 1-year gap and 4 windows.
- **Recommendation:** (a). The task is the triage desk's decision, and the survey stands in for its records.
- **Decision:** a or b.

**4. Arrest codes in reason positions 4-5 below Immediate (P4, LEAK-10, Must; small; new, from the column auditor)**
- **Problem:** 14 visits (8 deaths) carry "Cardiac arrest" as a late reason at levels 2-3. These codes may have been entered after triage.
- **Effect:** a handful of deaths; not measured.
- **Options:** (a) keep with a note; (b) blank arrest and CPR codes in positions 4-5 when the level is not Immediate.
- **Recommendation:** (a), as both sides propose. The timing cannot be shown from the data, and the effect is tiny.
- **Decision:** a or b.

**Task gamer's exploits, mapped**

| Exploit | Rule | Known? | Gain against the note |
|---|---|---|---|
| Oracle test-year death rate | LEAK-24 (drift, not censoring) | Known: the definition names the rise from 0.3% to 0.5-0.6%. There is no `Potential leak` note, and none is needed. | 0.00016, at the noise level (±0.0002). Not an issue. |
| Zero vitals mean p = 0.99 | LEAK-13 (`Class-dependent Recording` marker) | Known: the cleaning keeps zeros at Immediate and arrest visits as signal | 0.00007, noise. Not an issue. |
| Rows selected by transfer and unknown status | USE-5, LEAK-25 (D1) | Known | Under 1 point either way. Not an issue. |

**Agreed facts**
- 112,603 visits and 408 deaths (0.36%). The 2022 label rebuilds exactly from raw: 59 deaths, and 9,865 matched rows agree 100%.
- TP-4 holds against every baseline tried, with level 1 and the arrests in or out.
- No row copies across the split. No hospital or patient leak: a hospital-year grouped split scores like IID.
- Labels still open at a year cut: about 1-2 deaths per cut.
- The temporal split changes the conclusion. LR wins 4 of 5 temporal windows; LightGBM wins 6 of 9 IID folds.
- Untuned default LightGBM loses to the level's rates on log loss.
- Transfers: 3,128, none died in the ED. Dropping or keeping them moves the score by under 1 point.
- The chronic block gives no gain on today's table.
- Level 1 and the arrest visits earn 34-72% of LR's log-loss gain.
- 7-16 deaths a year at levels 3-5.
- 2018 trains on 49.996%; 2017 would train on 39.49%, 2016 on 27.7%.
- A 1-year gap costs LR +1.7%.
- `year` as an input has no effect: 0.01738 against 0.01739.
- 2022 is the last NHAMCS year, and no release file is missing.

**Consistency with precedent** (from the precedent checker)
- D1 follows LEAK-25 and the cirrhosis and MUSIC drops. Framingham (LEAK-22) does not apply. crash2 is set apart by its trial endpoint (change 9).
- D3 follows anes, nhanes, ieee_fraud_detection, mercedes and maps_router. The register's `exception_to_must` and `amendment_due` flags for SPLIT-14 are false positives: the amended rule provides for this exception.
- D4 follows nhanes and anes (one round per window).
- The five-window stop departs from anes and nhanes without a fact (issue 2).
- D2's keep matches pips2; issue 1 keeps that precedent unless Lennart drops the block.
- D6 departs from the roc_auc fallback with a reason of another kind than on heart_disease and gusto (change 2 supplies a source fact).

**Points that span datasets (for the knowledge skills, not issues)**
1. **SPLIT-17:** "noise" should be judged on paired model comparisons across all windows, with more than one model pair, not on deaths or spread per window. On this dataset the verdict flipped with the model settings (t 2.55 against 2.46, and 1.29 against 2.07).
2. **MET-8 / MET-11:** this is the fourth binary log loss from context on a clinical risk refinement within a week (heart_disease, gusto, danish_ed_triage, nhamcs). The precedent checker suggests an amendment instead of more separate context calls.
3. **SPLIT-14 / SPLIT-15:** when should a window under half be added? This is issue 2's option c, and it would settle anes against nhanes.
4. **USE-5 / LEAK-25:** for transfers out, the source's own endpoint decides (label No), and with no source label they are dropped as unknown (crash2 against nhamcs).

</details>

<details><summary>Second round 2026-12-01: Devil's advocate</summary>

**Devil's advocate: nhamcs_ed_death_after_triage (second round, 2026-12-01)**

I built today's table and a copy that keeps the transfers. All models are untuned logistic regression (LR), a regularised LightGBM and the level-rate baseline (each triage level's death rate on the training side). They run on the declared five yearly windows 2018-2022 unless a line says otherwise. Default LightGBM overfits the rare deaths badly (log loss 0.026-0.083, worse than the level rates), so its numbers are not used.

**Part 1: problems nobody raised**

1. **Log loss is carried by level 1 and the arrest visits too (value; MET-1, MET-8).** The metric's reason says the pooled ROC AUC "is carried by level 1 and the 903 arrest and unconscious visits", which implies log loss is not. Test: of LR's pooled log-loss gain over the level rates, the visits at level 1 or with an arrest reason (about 2% of the test rows) earn 35%, 72%, 49%, 55% and 34% (2018-2022). The cases the use case is about are deaths at levels 3-5, and they number 7, 8, 9, 16 and 15 per window.
   - Effect: the task is not trivial (see the TP-4 row below), but much of what log loss ranks is how well a model handles arrests.
   - Options: (a) keep log loss and correct the reason to give these shares (pro: still the right score for refining the level's risk; con: none); (b) go back to ROC AUC (con: worse on the same ground); (c) drop the arrest visits (con: they are real triage patients, and SEL-5 / LEAK-4 kept them).
   - Recommendation: (a).
   - Reflection: nobody measured the claim for the chosen metric, only for the one it replaced.
2. **Stale text in the definition (quality).**
   - The curation note says the task probe "flags `no_spread`". Today's probe flags nothing: linear beats random forest by +0.021, paired SE 0.010. The quoted numbers also come from four windows, not five.
   - The chronic-block bullet and issue 2's table were measured with 21 boxes, before the vitals cleaning, on 115,731 rows. Today's numbers are under D2 below.
   - Fix: rewrite both bullets.
   - Reflection: the numbers were not re-run after decisions D1 and D3 changed the table.
3. **The README lists raw files the definition does not read (quality).** It lists `ed2012-stata.zip` and `ed2013-stata.zip` (lines 13-14 and 201-202). `dataset check` warns `raw_files_changed`, and nothing in the review addresses that warning. Fix: regenerate the README from the nine files read (2014-2022).

Looked at and found sound:
- **TP-4 against a stronger rule.** I used a rate table over level × arrest reason × ambulance arrival instead of the level alone. LR still beats it by 13.6%, 8.4%, 14.9%, 14.3% and 13.2% on every window. Not trivial.
- **TP-4 without the easy rows.** Leaving out level 1 and the arrest visits, LR beats the level rates by 22%, 17%, 12%, 19% and 18%. Within level 2 the margin is 13-27%; within level 3 it is 7-28%, on 6-16 deaths.
- **Psychiatric transfers.** All 1,066 were dropped, 637 of them at level 2. They are part of the score test under D1, which moves nothing.
- **Hospitals cut by a half-year boundary.** If the windows were half-years, a hospital's 4-week reporting period could fall on both sides of the June/July cut. This happens for 8 of 172 hospitals in 2019 (828 rows) and 4 of 151 in 2021 (272 rows). Small.
- **Every test window trains on at least half the data except 2018.** The 2018 train share is 0.5000 (56,298 of 112,603), as recorded.

**Part 2: the decisions on trial**

| Decision | Who and when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| D1 drop the 3,128 transfers | Andrej, 11-30, against the AI's and mediator's lean | Drops rows on a disposition made after triage (LEAK-22, framingham). Discharge home is also an unseen later death but is kept as No, so "one rule for every unknown death" is not what the definition does. "Mislabels the sickest" was not measured. | The settling test nobody ran: transfers by level, and the score with transfers kept or dropped in train and in test | Transfers: Immediate 94, Emergent 1,197, Urgent 1,492, Semi-urgent 289, Nonurgent 56. Share of each level transferred: 6.8% (level 1), 8.1% (level 2), 2.7% (level 3). LR risk of a transfer 0.5-1.6% against 0.3-0.5% for the rest, so higher but not "the sickest". Expected deaths among transfers 1.5-5.2 per window, against 43-59 test deaths. LR margin over the level rates 24.9% with transfers dropped, 23.9% with them kept; ROC AUC 0.955 against 0.953 | **stands**: the effect is under 1 point either way. LEAK-25 allows dropping rows found by a rule that does not read the label. The "sickest" reason is overstated | USE-5, LEAK-22, LEAK-25 |
| D2 keep the 22 chronic boxes and their count | Andrej, 11-30 | Census staff abstract the boxes from the whole visit record (LEAK-10, LEAK-13), and dropping them costs nothing | Re-run on today's table (22 boxes, after the vitals cleaning, five windows) | Recorded: log loss changes by 2% or less. Mine (LR): log loss with the block +2.6%, +1.4%, +2.4%, -0.2%, +1.8%, so the block makes it worse in 4 of 5 windows. ROC AUC changes -0.008 to +0.002. No gain, so no documentation signal is being used | **stands** (the numbers in the text need updating) | LEAK-13, LEAK-10 |
| D3 2018 window by exception (49.996%) | Andrej, 11-30; advocate and critic agreed | It is needed only because D4 turned down the windows that make it unnecessary | Train share recounted | 56,298 / 112,603 = 0.5000, as recorded | **stands** on its own; depends on D4 | SPLIT-14 |
| D4 one-year windows, not half-years | Andrej, 11-30, against the AI's B | The text says half-years make each window's score noise (21-33 deaths). The actual question is whether they separate models less well. Half-years would give 9 splits with no exception and follow the six definitions resized to shorter windows on 11-18..20 | LR against a regularised LightGBM, paired per window, in both designs | LR minus LightGBM, years: +4.2 points (paired SE 1.7, t 2.46, LR ahead 5 of 5... 4 of 5). Half-years: +4.7 points (SE 1.9, t 2.55, LR ahead 8 of 9). LR margin over the level rates 24.9 (SE 2.7) against 25.9 (SE 3.3). LightGBM below the level rates on 1 of 9 half-years, 0 of 5 years | **weakened** | SPLIT-12, 14, 15, 17, 33 |
| D5 horizon one year, no gap | Andrej, 11-30 | A model built from the public files waits for NCHS's release of about two years, which would mean a one-year gap (option E) | Not tested: the release lag is still not checked | n/a | **stands** as a declared assumption (the department trains on its own records) | SPLIT-10, SPLIT-12 |
| D6 log loss | Andrej, 12-01 | The source reports ROC AUC | Share of LR's log-loss gain earned on level 1 or arrest rows | 34-72% (Part 1, item 1) | **stands**; the reason's contrast with ROC AUC is overstated | MET-1, MET-8 |
| Unargued: TP-4, the task not trivial | AI and panel | Too easy, or carried by level 1 and the arrests | Leave out level 1 and arrests; use a level × arrest × ambulance table as the baseline | 12-22% without them; 8-15% below the table | **stands** | TP-4 |
| Unargued: drop the visits with no triage level, the dead-on-arrival visits and the 917 admitted with unknown status | builder and panel | The dropped visits hold 226 of 634 deaths | None beyond the panel's | n/a | **stands** (USE-7 is a Must) | USE-7, USE-5 |

**D4, weakened.**
- **The case:** whole years were kept for "enough positives" and "a full year survey together". My test shows half-year windows rank the two models as clearly as years (t 2.55 against 2.46) and do so on 9 windows. That removes the stated basis for the noise argument. Half-years also need no SPLIT-14 exception (the first window trains on 56.6%), so D3 would no longer be needed. They also reach the SPLIT-33 target of 9 splits and match the six definitions Andrej resized on 11-18..20.
- **The other side:** the survey-round argument still holds partly. The two halves of a year are different hospitals of the same yearly sample, and 4-8 hospitals a year straddle the cut. Andrej's point that a survey's own quirks should not spread across windows is weak, because a half-year never mixes two survey years.
- **Options:**
  - A (as decided): five yearly windows plus the 2018 exception. Pro: one sampling round per window. Con: only 5 of 9 splits, and needs an exception.
  - B: nine half-year windows, 2018-H2 to 2022-H2, with a `half_year` time column. Pro: 9 splits, no exception, D3 becomes moot, model comparison as stable. Con: 21-33 deaths per window, and a few hospitals' 4-week periods are cut in two.
- **Recommendation:** B, medium confidence. A remains defensible as the curator's weighing call.
- **Reflection:** a weighing call that the evidence now tips the other way. "Noise" was judged from deaths per window and from the spread of single windows, not from how well paired model comparisons separate. SPLIT-17 ("where windows near that make each window's score noise, use wider windows") should say that noise is measured on the paired comparison of models across all windows, not on single windows.

</details>

<details><summary>Second round 2026-12-01: Claim audit</summary>

**Claim audit: nhamcs_ed_death_after_triage (fresh panel, phase A, 2026-12-01)**

Every test ran on the definition's own frame and split plan. I did not read the record's review or the decisions on trial.

**Bottom line.** The main claim survives. The models beat the triage level on every test year, against stronger baselines than the level alone, with or without the transfers. I could not reproduce the LightGBM numbers, and about ten counts in the notes are from the table before the transfers were dropped. Nothing I found is a leak or a validity failure.

**Measured TP-4 margins (log loss gain over the baseline's per-window training rates, test years 2018-2022)**

| baseline | LR C=1 (sklearn default) | LR C=0.1 | regularised LightGBM | default LightGBM |
|---|---|---|---|---|
| level rate | 16.9 / 25.9 / 31.9 / 29.0 / 22.9% (2020 is the low year) | 22.0-32.9% | 21.4-36.4% | -51% to -336% (loses every year) |
| level × arrest reason | 15.2-20.0% | | | |
| level × arrest × ambulance × age band | 8.9-25.8% | | | |
| level rate, arrest visits left out | 11.0-26.1% | | | |

| ROC AUC by year | 2018 | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|---|
| level rate | 0.903 | 0.887 | 0.866 | 0.843 | 0.844 |
| LR | 0.976 | 0.965 | 0.941 | 0.948 | 0.943 |
| level, no arrest visits | 0.869 | 0.844 | 0.858 | 0.762 | 0.783 |
| LR, no arrest visits | 0.968 | 0.961 | 0.933 | 0.926 | 0.920 |
| LR within Immediate / Emergent / Urgent | 0.94/0.90/0.95 | 0.93/0.93/0.79 | 0.83/0.81/0.86 | 0.98/0.88/0.88 | 0.85/0.88/0.87 |

- "Regularised LightGBM" means lr 0.02, 400 trees, min_child_samples 200, 15 leaves. "Default LightGBM" means default settings, with native categoricals and with integer codes, over three seeds.
- With the transfers kept as survivors (115,731 rows): LR gain over the level is 19.8-32.2% and AUC is 0.943-0.976.

**Claim table**

| claim | source | test | result | evidence | rule |
|---|---|---|---|---|---|
| 13/14 Target counts and deaths per year | CC | recount on the shipped frame | holds | 408 deaths (138 in the ED, 271 in hospital, 1 both); per year 45/43/39/30/45/43/47/57/59; 0.272% in 2014, 0.593% in 2022 | USE-5 |
| 16/89 Transfers | CC, PR | recount from raw | holds | 3,128 (2,066 TRANOTH, 1,066 TRANPSYC, 4 both); 0 died in the ED; by level 94/1,197/1,492/289/56 | USE-5 |
| 17/18/19/60 Filter counts | CC, Screening | recount from raw | holds | 167,945 raw; 51 DOA; 917 HDSTAT -8/-9 among admitted (443+474); 166,977 left, 634 deaths; IMMEDR -8 34,267/125, 7 7,010/30, -9 5,417/50, 0 4,552/21; 115,731/408 before the transfers left; HDSTAT is never 2 outside ADMITHOS=1 | USE-7 |
| 25/44/67/77/88 LR 22-33% below the level's rates, five years | CC, metric reason, PR | TP-4 re-fit (table above) | holds, but depends on settings | 22.0-32.9% at C=0.1; 16.9-31.9% at sklearn's default C=1 (2020 16.9%) | TP-4 |
| 25 ROC AUC 0.94-0.98 vs 0.84-0.90; within levels 1-3 0.78-0.99 | CC | same | holds | 0.941-0.976 vs 0.843-0.903; within-level 0.79-0.98 | TP-4 |
| 25 Without the 903 visits: 15-25%, AUC 0.92-0.97 vs 0.76-0.86 | CC | same, with the 842 arrest visits of today's table left out | holds in part | AUC 0.920-0.968 vs 0.762-0.869 holds; the gain is 11.0-26.1% at C=1 (14.5-24.6% vs level × arrest) | TP-4 |
| 26 Untuned LightGBM gains 9-25% | CC | default LGBMClassifier, two encodings, three seeds; the task probe | **refuted** | default LightGBM loses to the level's rates by 51-336% in log loss every year (AUC 0.80-0.94). The repo's own task probe agrees: lightgbm mean log loss 0.0279 against triage_level alone 0.0232. A regularised LightGBM gains 21-36% | TP-4, EV-1 |
| 81 2018: LR 25.6%, AUC 0.979 vs 0.903 | Record | same | holds | 25.9% (C=1), 27.3% (C=0.1); 0.976 vs 0.903 | TP-4 |
| 82 LightGBM 2019 AUC 0.959; level 0.884 vs 0.840-0.862 | Record | same | level part holds; LightGBM settings-dependent | level 0.887 vs 0.843-0.866; LightGBM 2019 is 0.907 default, 0.981 regularised | — |
| 40/72 Task probe: no_spread; LR 0.0202, level 0.0245, LGBM 0.0282, RF 0.0282, share 0.0306; LR 34% below the share | CC, Record | today's task probe | **stale** | 5 windows now: LR 0.01892, single feature (triage_level, 5 of 5) 0.02320, RF 0.02197, LGBM 0.02786, dummy 0.02980; LR 36.5% below; flags: **none** (no_spread no longer fires) | EV |
| 24/44/71 903 arrest/unconscious visits hold 144 deaths | CC, metric reason | recount on 112,603 rows | **stale** | 842 visits, 144 deaths; cardiac arrest 100 visits/87 deaths (not 105/87); unconscious 754/72 (not 810); cardiopulmonary 6/5; respiratory 3/1; DOA reason 1/0 | — |
| 32/33/34/41/42 Counts "of task visits" | CC | recount | **stale** (they are from the 115,731 table) | NOCHRON-blank boxes 826 (not 840); age 94: 249 (not 259); substance_misuse 7,811 (not 8,198); children 24,753 (not 25,283); exact duplicates 18 (not 19), sharing all features 36 (not 38); the check's info also says 18 | — |
| 36 Chronic block changes log loss by ≤2%, AUC by ≤0.007 | CC | LR with/without the 23 chronic columns, five years, C=1 and C=0.1 | **refuted on size, holds in direction** | log loss changes up to 4.1% (2020, C=1, better without); 3.5% (2020, C=0.1); AUC up to 0.009 (2018). It is still mostly in favour of dropping, so the "kept, with the drop for the curator" framing stands | LEAK-10, LEAK-13 |
| 38 Missing values alone ROC AUC 0.66 | CC | LR on vitals and pain missing flags, forward windows | holds in substance | 0.656-0.745 per year. Outside the arrest and level-1 visits: 0.56-0.62, and any vital missing is 12.9% for deaths vs 14.9% for survivors. So the class-dependent blanks sit in the arrest and level-1 visits, as the notes explain | LEAK-13 |
| 47/52/56/80 Five yearly windows; 2018 trains on 49.996% | splits | split plan | holds | test years 2018-2022, train ends the year before; train sizes 56,298/70,032/83,204/92,506/102,658 of 112,603; 2017 window would be 39.49% | SPLIT-14, SPLIT-33 |
| 49/83 Half-year windows hold 21-33 deaths; 43-59 per year | SC, Record | recount | holds | 2018-H1 to 2022-H2: 22, 23, 21, 22, 24, 23, 31, 26, 33, 26; per test year 43-59 | SPLIT-17 |
| 53 Death rate rises from 0.3% to 0.5-0.6% | SC | recount | holds | 0.328/0.326 then 0.505/0.561/0.593%; leak probe 13 calls it a rise, z +4.9/+5.4, drift, not censoring | LEAK-24 |
| 63 Raita 2019: 135,470 adult visits, critical care 2.1%, DNN AUC 0.86 vs 0.74 for ESI | Screening, metric | paper abstract (PMC6387562) | holds | Same figures. Their outcome is ICU admission or in-hospital death (adults, NHAMCS 2007-2015), a wider target than ours. Their inputs include comorbidities, which supports the chronic block as a triage-time input | MET-5 |
| 43/45 Metric: log_loss from context, ROC AUC the fallback; unweighted | metric | MET-5/MET-8 text; task probe scores the declared metric on all 5 folds | holds | No unique source metric; a strictly proper rule is allowed by MET-8. It is computable on every fold (43-59 positives; the declared log loss is scored per split in `probes/task`). The reason overstates one point: ROC AUC also shows the gain over the level (0.84-0.90 vs 0.94-0.98) | MET-1, MET-2, MET-5, MET-8 |
| implied: no row copies across the split | — | leak probe | holds | 0.0% of the 56,305 test rows have an exact feature copy in training | LEAK |
| implied: transfer drop does not shape the result | — | TP-4 with the transfers kept | holds | Kept as survivors: LR gain 19.8-32.2%, AUC 0.943-0.976. Transfers are 2.2-3.1% of each test year (mean predicted risk 0.5-1.7%) and would be scored by a deployed model; this mismatch is documented | USE-5 |
| 91 `dataset check`: three warnings | PR | today's `check.txt` | **stale** | 4 warnings. The 4th is `raw_files_changed`: the committed README lists ed2012/ed2013 zips the definition no longer reads, and regenerating moves the checksum from v2:6c0adfe4… to v2:7412d7fb… (README diff) | process |
| 9 Source year "2016" | sources | read | questionable | The files span 2014-2022; 2016 is neither the first nor the last year | PROV |
| 29/31 Zero-vital and field-swap counts | CC | — | not tested | Probably also from the 115,731 table (same pattern as above) | — |
| 78 Admitted patients carry more conditions | Record | — | not tested | It is covered by the drop test (claim 36): the block barely moves the score | LEAK-13 |

**Refuted and stale claims, most serious first** (none is a Must-level validity failure)

1. **Claim 26, untuned LightGBM gains 9-25% (TP-4 evidence, refuted).** Default LightGBM loses to the level's own rates every year, by 51-336% in log loss, and the repo's own task probe agrees (0.0279 against 0.0232 for the level alone). The TP-4 verdict does not change: LR and a lightly regularised LightGBM (21-36%) both beat the level on all five years. *What it changes:* the notes cite tree-model evidence that is not reproducible as written. Benchmark users should know that a default GBDT fails on this table on log loss: 0.4% positives and about 700-level reason-for-visit categoricals. *Mildest fix:* restate the bullet as "default LightGBM loses to the level's rates on log loss (−51% to −336%); a lightly regularised one gains 21-36%", and name the settings.
2. **Claims 25/44/67/77/88, the 22-33% range (holds, but depends on settings).** It reproduces only with an L2-regularised LR at C=0.1. At sklearn's default it is 16.9-31.9%. Against a stronger triage-desk baseline (level × arrest reason) the gain is 15-20%. Against level × arrest × ambulance × age band it is 9-26%, still positive every year. *Fix:* quote "17-33% (LR, C=1 to 0.1)" and add the level × arrest baseline (15-20%), which answers "is the task more than the level and these reasons" directly.
3. **Claim 40/72, the task probe line (stale).** Today's five-window probe does not flag `no_spread`. LR is 0.0189 against 0.0232 for the level alone and 0.0298 for the share (36.5%). *Fix:* replace the bullet with today's numbers, or delete it.
4. **Count staleness after the transfer drop (claims 24, 32, 33, 34, 41, 42, and "903" in the metric reason and TP-4 bullet).** The notes say model numbers are on 115,731 rows "unless stated", but these counts are called task visits. *Fix:* recount on 112,603 rows (842 arrest visits holding 144 deaths, and the rest as in the table). The 35% of deaths figure is unchanged.
5. **Claim 36, chronic block "≤2%" (refuted on size).** The effect is up to 4.1% in log loss (2020, better without the block) and 0.009 in AUC. The direction claim and the "kept, drop is the curator's call" framing stand. *Fix:* say "≤4%".
6. **Claim 91, check warnings, and the README (process).** The check now gives 4 warnings, and the committed README is stale (2012/2013 zips listed, checksum moves on regeneration). *Fix:* regenerate the README on the branch. `raw_files_changed` is harmless: 2012/2013 are no longer read.

**Not tested:** the zero-vital and field-swap counts (claims 29-31, likely stale like the other counts); whether the expected payer (PAYTYPER) is finalised after triage (a codebook question; no test here would separate it); the HDSTAT abstraction timing (claim 15); and the two-year NCHS release lag (claim 54, the notes already say "not checked").

**Sources**
- [Raita et al. 2019, Crit Care 23:64 (PMC6387562)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6387562)
- [Critical Care PDF](https://ccforum.biomedcentral.com/track/pdf/10.1186/s13054-019-2351-7)

</details>

<details><summary>Second round 2026-12-01: Column audit</summary>

**Column audit: nhamcs_ed_death_after_triage (fresh panel, phase A)**

I worked from the definition, the README, the record's front matter and `## Comments`, the 2022 codebook (doc22-ed-508.pdf), `dataset check` and the probes, on the definition's frame (112,603 rows by 51 columns, 408 deaths). I did not read the record's review or the decisions on trial.

**Files of the release**

The CDC Stata folder (listed today) holds ED files for 1992 to 2022. The codebook says 2022 was the last NHAMCS year (p. 6: "2022 was the last year of NHAMCS data collection"), so no newer file exists. `_load_raw` reads all nine files for 2014-2022. `curation_comments` gives a reason for each year left out: 2012-2013 lack 17 of the chronic boxes and RFV4-5, and before 2012 the triage level was imputed. No file is missing without a reason.

One housekeeping item. The committed README still lists the hashes of ed2012 and ed2013. It was generated while those zips sat in the warehouse, and `files=("*-stata.zip",)` matches them, which is why `raw_files_changed` fires. Regenerate the README from the nine files.

**Column table**

| column | meaning (codebook) | known at prediction (triage)? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| year | survey year | yes (visit date) | int, time key and also a feature; it dates the visit, not the label | fine | – |
| month | VMONTH, 1-12 | yes | int, a cycle shipped as a number | fine | CLEAN-14 cycle rule |
| day_of_week | VDAYR, 1 = Sunday to 7 = Saturday | yes | int8, a cycle shipped as a number | fine | CLEAN-14 cycle rule |
| arrival_hour | ARRTIME HHMM, -9 blank | yes | float hours; -9 becomes missing (1,726 rows) | fine | CLEAN-10 |
| triage_level | IMMEDR, 1 Immediate to 5 Nonurgent | yes (the nurse's estimate, USE-6) | ordered category in codebook order; codes 0, 7, -8 and -9 take the row out of the task (USE-7) | fine | CLEAN-14, USE-7 |
| age_years | AGE in years, 0 = under 1, top-coded at 94 | yes | int, no missing; NCHS imputes 0.01% | fine | – |
| sex | SEX | yes | category; NCHS imputes 0.1% by hot deck on the primary diagnosis, which comes after triage. Negligible | fine (note) | – |
| ethnicity | ETHUN, unimputed, -9 becomes missing | yes | category. Missing share steps from 22-24% (2014-15, 2017-18) to 10-12% (2020-22) | fine; partial missing step to document | step 4 |
| race | RACEUN, unimputed, -9 becomes missing | yes | nominal category; the dtype probe flag `ordinal_like`/`open_end` is wrong because race has no order. Missing 19-21% falls to 11-17% | fine; partial step | CLEAN-14 |
| residence | RESIDNCE, -9 and -8 become missing | yes | category. Missing in 4.9% of deaths against 1.9% of survivors (thin charts on arrest patients) | fine; belongs with the class-dependent recording note | LEAK-13 note |
| arrived_by_ambulance | ARREMS | yes | category Yes/No | fine | – |
| ambulance_transfer_from_hospital | AMBTRANSFER: if arrived by ambulance, transferred from another hospital or urgent care? -7 means not by ambulance | yes | category with -7 kept as a level (it repeats ARREMS). Missing in 9.1% of deaths against 2.6% of survivors overall, but 10.8% against 12.9% within ambulance arrivals, so the gap comes from the ambulance share | fine | – |
| expected_payer | PAYTYPER, hierarchy recode, -9 and -8 become missing | yes (registration) | category | fine | – |
| temperature_f | TEMPF, implied decimal | yes (initial vital sign) | float. 9 visits read 107.4-109.9 F, none died, mostly normal heart rate; one is a nonurgent psychiatric visit at 109.9. The 2022 reported range is 89.6-105.6 | cleaning question | CLEAN-11 |
| heart_rate | PULSE, 998 = Doppler | yes | float; 998 becomes missing (73 task visits, the comment says 79), zeros outside arrest become missing | fine (note) | CLEAN-10/11 |
| respiratory_rate | RESPR | yes | float; values above 90 become missing (oximetry typed into the field) | fine | CLEAN-11 |
| systolic_bp | BPSYS | yes | float; zeros outside arrest become missing | fine | CLEAN-11 |
| diastolic_bp | BPDIAS, 998 = palpated or Doppler | yes | float; 998 becomes missing (30 visits, 0 deaths) | fine | CLEAN-10 |
| pulse_oximetry_pct | POPCT | yes | float; zeros outside arrest and the 1-49 copies of the respiratory rate become missing | fine | CLEAN-11 |
| pain_scale | PAINSCALE 0-10, -9 and -8 become missing | yes | float (a number scale with words only at its ends). Missing 19-20% (2014-16) rises to 25-29% (2017-22) as the -8 "unknown" share goes from 17% to 25% | fine; partial step | step 4 |
| seen_in_this_ed_last_72h | SEEN72 | yes | category. The wording changed in 2016: in 2012-2015 it read "...and discharged", which touches only the 2014-15 training rows | fine (note) | CLEAN-21 |
| episode | EPISODE, initial or follow-up | yes | category | fine | – |
| reason_for_visit_1..5 | RFV1-5, the patient's complaint, coded by RVC from the abstracted record | mostly yes (arrival complaint). A few arrest codes look entered after triage, see problem 2 | category, 605-721 levels. The decoding is lossy: 17 codes collapse into 3 truncated labels, see problem 3 | cleaning problem; small leak question | CLEAN-12; LEAK-10 |
| 22 chronic boxes (alcohol_misuse … substance_misuse) | "Does patient have": ETOHAB … SUBSTAB | uncertain: Census field representatives abstract them after the visit from the medical record, and how fully they are filled follows the visit's course | category 0/1; when NOCHRON = 2 (826 task rows) they become missing; values are only 0 and 1 | question, leaning to drop | LEAK-10, LEAK-13 |
| n_chronic_conditions | TOTCHRON, -9 when the whole item is blank | as for the boxes | float. It equals the sum of the 22 boxes on every row (0 mismatches); max 13 | same as the boxes | LEAK-10 |
| died (target) | DIEDED, or HDSTAT = 2 | – | category No/Yes | – | – |

The dtype probe flagged six columns: race and reason_for_visit_1..5. All six are nominal and correctly categorical, so there is no cleaning problem there. The ordinal check also passes: triage_level is in codebook order (Immediate to Nonurgent), and its unknown codes remove the row instead of becoming a level.

**Problems, ranked**

1. **P4, LEAK-10 and LEAK-13, the chronic-condition block (22 boxes plus n_chronic_conditions). Question for the curator, leaning to drop.**
   - The codebook says "All record abstraction was done by Census FRs" (p. 9) and, from 2012, "data collection agents abstracted data from medical records for nearly all sampled visits" (p. 103). The boxes are read from the whole visit record, not from the triage form.
   - Test: the share marked "none" by outcome group, within triage level and age band:

     | level, age | admitted, alive | not admitted, alive | died in hospital | died in ED |
     |---|---|---|---|---|
     | 2, 18-44 | 22.9% | 42.1% | – | – |
     | 3, 45-64 | 12.9% | 28.3% | – | – |
     | 4, 45-64 | 13.8% | 36.7% | – | – |
     | 1, 45-64 | 8.7% | 33.7% | 5.9% | 31.0% |
     | 1, 65+ | 4.5% | 12.2% | 9.1% | 19.6% |

   - Admitted visits get a fuller history. Every in-hospital death (271 of the 408) is an admitted visit, so a block that tracks admission is a channel to the label. Deaths in the ED, with short charts, look like the discharged survivors.
   - Some of the gap is real comorbidity, and this test cannot separate the two.
   - Strength: weak. The definition's own measurement says the block moves log loss by 2% or less and is often better dropped. LEAK-10 says "attributes looked up after the outcome" go unless the data shows they did not change, and here the data shows recording follows the visit's course.
   - Mildest remedy: drop the 23 columns, which costs nothing by Andrej's numbers. The alternative is to keep them with a "Potential leak, kept on purpose:" note giving the table above.

2. **P4, LEAK-10, arrest codes among the reasons for visit. Small question.**
   - Reasons are coded from the abstracted record. Some "Cardiac arrest" entries look like events after triage: 14 cardiac-arrest visits sit below Immediate, 8 of them deaths.
   - Examples: row 84764 walked in at Emergent with chest pain, shortness of breath, weakness and increased heartbeat, and "Cardiac arrest" as the 5th reason; died. Row 72754 is Urgent with ischemic heart disease and the arrest 5th; died. Rows 75254 and 65916 also list the arrest 4th or 5th.
   - "Cardiopulmonary resuscitation" (16 visits, 15 deaths, all by ambulance, 15 at Immediate) is a near-label reason that `curation_comments` and `ARREST_RFV` do not name. It has no effect on the zero-vital rule today, because those 15 visits are Immediate anyway.
   - Strength: tiny, a handful of deaths.
   - Remedy: name CPR beside the 903 arrest and unconscious visits in the notes and add it to `ARREST_RFV` for consistency. Then either keep the late-position arrest codes with a note, or blank arrest codes in positions 4-5 when the level is not Immediate, which is the curator's call.

3. **P7, CLEAN-12, lossy decoding of the reasons for visit. Cleaning problem.**
   - The Stata value labels are truncated at about 40 characters (99 of 769 labels end in "..."), so the code-to-word map is not one-to-one. 796 codes in use become 782 words:
     - 'Limitation of movement, stiffness of ...' covers 12 codes (19003 … 19703, different body sites): 380 visits.
     - 'Other and unspecified symptoms refera...' covers 13350, 13650 and 16150 (eye, ear, digestive): 676 visits, 2 deaths.
     - 'Infection, inflammation, swelling of ...' covers 13401 and 17002: 117 visits.
   - This contradicts the implied claim that the words keep each code's meaning.
   - Remedy: decode from the codebook's tabular list (Appendix II), or prefix the RVC code to the label for these three collisions.

4. **P7, step 4, partial missing-share steps that `dataset check` does not flag. Document them.**
   - pain_scale: 19-20% missing to 25-29% from 2017.
   - ethnicity: about 22% to 10-12% from 2020.
   - race: 19-21% to 11-17%.
   - Pulse 998 (Doppler) is concentrated in 2021-22 (57 of 73).
   - None of these is a leak. Name them in `curation_comments` next to the 2020 case-mix step.

5. **P7, CLEAN-11, implausible temperatures. Question.**
   - 9 visits read 107.4-109.9 F (two at 109.9 in 2020, one in a nonurgent psychiatric visit). None died, and most have normal heart rates. The codebook's reported range is 89.6-105.6.
   - Remedy: set values of 107 F or more to missing, or keep them with a note.

6. **P7, notes only.**
   - SEEN72's wording change in 2016 (CLEAN-21).
   - Sex imputed for 0.1% of visits from the post-triage diagnosis.
   - Count drift against the comments: heart-rate 998 is 73 task visits, not 79; exact duplicates are 18 by check.txt, not 19.

**Check warnings answered**

- `dataset_pure_feature_value`: year and month values at 99.7% "No" against 99.6% overall is the base rate, not a leak.
- `splits_feature_rare_rate_shift` (obesity, OSA, CKD, ESRD, HPE): this matches the case-mix step from 2020 already described. Obesity's box label also changed to "Obesity (BMI >=30)", a change of recording. It falls under problem 1 if the block stays.
- `splits_feature_missing_in_test` did not fire. The partial steps it misses are in problem 4.

**What holds**

- No column is recorded after the outcome in the plain sense. The definition reads only triage-time items, and the disposition, diagnosis, test, time and weight items are all left out.
- The proxy codes match the codebook item by item.
- TOTCHRON is consistent with the boxes on every row.
- The ordinal order is correct.
- No file of the release is missing.

</details>

<details><summary>Second round 2026-12-01: Split audit</summary>

**Split auditor, fresh panel (phase A): `nhamcs_ed_death_after_triage`**

**Verdict: right with notes.** Five yearly windows from 2018 to 2022 with an expanding train side are the right regime and the right leaf. The model checks support the choice: under the temporal split the models rank the other way round than under IID or hospital-grouped splits, so the time split is not a formality. There are three things for the curator. Two concern the horizon argument in `splits_comment` (a misapplied SPLIT-17 reason, and a release-lag gap that was assumed away). The third is a minor input note. There is no blocking problem.

**Tree walk (SPLIT-36)**

| Question | Answer and what it reads | Next |
|---|---|---|
| Collection type | `Survey` (record tag; NHAMCS is a national probability sample of ED visits) | SUR.meets |
| SUR.meets | The surveyed population at a later round. The use case scores later triaged visits at US EDs, the survey's population; the year records the round. | Order and windows step, time key `year` |
| ORDER.order | Yes. VYEAR and VMONTH are recorded; every year has all 12 months . | ORDER.windows |
| ORDER.windows | Yes. Windows of one year (assumed, see the horizon section) give 4 windows at 50% train or more (2019 to 2022 at 62.2%, 73.9%, 82.2%, 91.2%). | ORDER.small |
| ORDER.small | No. The table is large (112,603 rows) and has 4 or more windows. | **L-ORDER.windows** |

- **The leaf matches.** I reach `L-ORDER.windows`. That is the definition's `split_leaf` and its `splits_comment`, and it is what ships: `Temporal(on="year")` with 5 windows.
- **The 2018 window is a SPLIT-14 floor exception.** It is an exception inside the leaf, not `L-ORDER.exception`, because three windows exist without it. Andrej's CC line is in the record (2026-11-30).
- **A question for the curator: does the place step apply?** split_tree's rule says a use case that meets both another place and a later time takes the place step. A deployed ED is usually not one of the roughly 150 to 230 sampled hospitals a year.
  - I read the use case as the national ED population at a later round, which is what the survey stands for.
  - The place step could not hold hospitals out across years anyway. Hospital codes are re-drawn every year, and no design key follows a hospital: CSTRATM×CPSUM recurs in only 40 of 754 keys, and EDWT×CSTRATM×CPSUM in 0 of 984.
  - A hospital-year grouped split scores like IID (below). So nothing measured points to a place effect.
  - I raise it only so the curator confirms SUR.meets = later round. It is not a different leaf.

**How the data was collected, against the record**
- **One row is one sampled ED visit.** The time column `year` is the visit year, which is the prediction point (triage). No input is issued ahead of it, and there is no time-on-risk weight.
- **Each hospital reports one 4-week period, and hospitals rotate in panels.** CDC says each hospital is surveyed about once every 15 months. So hospitals recur across years, unlinkable by code.
  - Measured: 226, 204, 186, 169, 182, 171, 132, 150 and 147 hospitals a year (2014 to 2022), about 68 to 77 visits per hospital-year.
- **Is hospital recurrence a leak?** No, on two tests:
  - Deaths do cluster in hospital-years: 260 death pairs observed, against 144.7 ± 17.4 when deaths are shuffled within each year (p < 0.002). But shuffling within year × triage level gives 413 ± 61, so the triage-level mix explains the clustering, with no residual hospital effect.
  - Splitting by hospital-year scores like IID (LR log loss 0.01346 against 0.01337).
- **Patient repeats (LEAK-42/43/44): no entity leak.** There is no patient id across hospitals or years. The hidden-groups probe finds no entity-like key with hits, and only 0.2% of rows sit in near-copy clusters, none across the split. A label cannot be carried forward because death is terminal.
- **Labels in flight at a year cut: negligible.** Admissions in December with a hospital stay of more than 7 days are 106 rows with 12 deaths over all years. More than 14 days: 28 rows, 4 deaths. That is about 1 to 2 deaths per cut, so `label_known_by` is not needed.
- **The newest period is complete.** 2022 has 9,945 rows against 10,152 in 2021 (98%), all 12 months, and a death rate of 0.593% against 0.561%. There is no sign of a download cut or of dropped open outcomes; outcomes are abstracted before release.
- **The pandemic years are drift, not a recording cut.** From 2020 the hospitals and rows drop, and the death rate in levels 2 to 5 more than doubles (0.15 to 0.21% before, 0.36 to 0.40% after). That is a real shift a deployed model meets. Three of the five test windows lie in it.

**Windows, floor and count (SPLIT-14, SPLIT-15)**

| Window | Train share | Test rows | Deaths | LR log-loss gain vs level rates | LightGBM gain |
|---|---|---|---|---|---|
| 2022 | 0.912 | 9,945 | 59 | 20.9% | 21.1% |
| 2021 | 0.822 | 10,152 | 57 | 28.2% | 21.7% |
| 2020 | 0.739 | 9,302 | 47 | 22.4% | 19.5% |
| 2019 | 0.622 | 13,172 | 43 | 31.5% | 28.9% |
| 2018 | **0.49996** (exception) | 13,734 | 45 | 25.2% | 24.7% |

- **Windows under half:** only 2018, at 49.996% (56,298 of 112,603), 4 rows short. The reason given is that it is the second window before the pandemic, beside 2019. The statistics bear this out: its target rate is 0.33%, like 2019, and it adds a pre-pandemic year. The main session raises it as an issue, as required. The curator's CC line exists.
- **Least test window:** 9,302 rows. The metric scores rows, so every window is far above 33 scored units.
- **The SPLIT-15 target is 9 splits** (two thirds of the rows is 75k, which is under 250k, so 3 repeats). 5 are reached.
  - What stops more windows: the one-year length and the floor. 2017 would train on 39.5% (a second exception); 2016 on 27.7%, below 30%.
  - The comment names the target, the count and the stop correctly.
- **`dataset windows` candidates:** the newest window is chosen. The choice walks back from 2022, which the one-year length and the floor force (no other years are eligible). No model score decided it. Drift PSI max is 0.034 to 0.082, mostly month and ethnicity.

**Horizon (for the `**Horizon:**` block)**
- **What the source states:** nothing on refit cadence, horizon or gap. NCHS publishes estimates. The only source-given structure is the annual survey round and the 4-week reporting period per hospital.
- **Our assumptions:** a yearly refit, one survey year per window, and no gap.
- **Time frame:** 2014 to 2022. Earlier years differ: 2012 and 2013 lack 17 chronic-condition boxes, and before 2012 the triage level was imputed. The windows cover the last two pre-pandemic years and the three pandemic years.

All rows below use LR (C=0.05, one-hot) and LightGBM (400 trees, lr 0.02, 15 leaves, min_child 100), unweighted, against each level's training death rate.

| Option | Length | Gap | Windows at 50% train or more | With exception | Test window rows / deaths | Mean log loss LR / LGBM | Per-window LR gain range | LR beats LGBM |
|---|---|---|---|---|---|---|---|---|
| **A (implemented)** | 1 year | none | 4 (2019 to 2022) | 5 (2018 at 49.996%) | 9,302 to 13,734 / 43 to 59 | 0.01738 / 0.01799 | 20.9% to 31.5% | 4 of 5 |
| B | half year | none | 9 (2018H2 to 2022H2), meets the target | 10 (2018H1 at 49.996%) | 4,161 to 7,462 / 21 to 33 | 0.01756 / 0.01843 | 8.6% to 37.5% (LGBM −4.5% to 45.4%) | 6 of 10 |
| C | 1 year | 1 year (public-release lag) | 3 (2020 to 2022) | 4 (2019 at 49.996%) | 9,302 to 13,172 / 43 to 59 | 0.01898 / 0.02053 | 20.4% to 28.4% | 4 of 4 |
| D | 2 years | none | 2 (2021-22 at 82.2%, 2019-20 at 62.2%) | 3 (2017-18 at 39.5%) | not run | n/a | n/a | n/a |

For reference, the non-temporal splits:

| Split | Mean log loss LR / LGBM | LR beats LGBM |
|---|---|---|
| Hospital-year grouped 3×3 | 0.01346 / 0.01333 | 3 of 9 |
| IID 3×3 | 0.01337 / 0.01314 | 3 of 9 |

- **Recommendation: keep A.** One window per annual survey round matches the yearly refit we assume, keeps whole rounds, and gives stable per-window comparisons.
  - B reaches the count without an exception, but its windows swing widely: in 2022H2 LightGBM loses to the level rates (−4.5%).
  - D falls below three windows without an exception.
- **The temporal split changes the conclusion.** Under IID or grouped splits LightGBM wins 6 of 9 folds. Under temporal windows LR wins 4 of 5. The scores also differ: 0.0174 temporal against 0.0134 IID. So declining IID is justified by the measurement, not only by the rule.

**Problems, ranked by principles.md**

1. **The release-lag gap is assumed away** (P4 honest evaluation, use-case fit; SPLIT-10 data-snapshot/planning gap, SPLIT-12).
   - Evidence: `splits_comment` itself says a model built from the public files "would wait for NCHS's release, about two years (not checked)". It assumes instead that "the department trains on its own records". But the inputs are NHAMCS's abstracted survey items, which only exist as the public file. A department's own record system would look different.
   - Measured cost of a 1-year gap (option C, on the same 4 windows 2019 to 2022): LR 0.01866 to 0.01898 (+1.7%), LightGBM 0.01940 to 0.02053 (+5.8%). It also costs the 2018 window, and 2019 then needs the same 4-row exception.
   - Mildest remedy: no re-split. The curator states which actor the use case has (a public-file model, implying a gap, or a department's own records, implying none). The `splits_comment` and the Horizon block then carry that choice and the measured cost. If the actor is a public-file model, set a 1-year gap with 4 windows (option C).
2. **The `splits_comment` declines half-year windows with a misapplied rule** (P4; SPLIT-17, SPLIT-16, SPLIT-12).
   - Evidence: it cites SPLIT-17 for "21-33 deaths" per half-year window. SPLIT-17 counts scored units, which here are rows, and half-year windows hold 4,161 to 7,462. SPLIT-16 says few positives in a window "are part of the task, not a reason to change the split".
   - The valid reason is the use case: an assumed yearly refit on the annual survey round (SPLIT-12). Measured noise supports it as a secondary point: LR gain spread 8.6% to 37.5% for half-years against 20.9% to 31.5% for years.
   - Mildest remedy: reword the comment to rest the one-year length on the round and the refit assumption, quote the measured spread, and drop the SPLIT-17 citation. The split stays.
3. **The 2018 window sits under the SPLIT-14 floor by 4 rows** (P4; SPLIT-14).
   - Evidence: train share 49.996%. The CC line and `accepted_check_warnings` exist, and the reason (a second pre-pandemic year) holds in the statistics: a 0.33% death rate like 2019, against 0.51 to 0.59% in 2020 to 2022.
   - Remedy: none beyond raising it as the issue SPLIT-14 requires. Without 2018, four windows remain and three of them are pandemic years.
4. **Minor: `year` is a model input as well as the time key** (a note).
   - Every test year lies outside the training range. Measured effect is nil: LR 0.01738 with `year` against 0.01739 without; LightGBM 0.01799 against 0.01796.
   - Mildest remedy: none needed; mention it in the notes, or drop `year` from the features if the house rule prefers.

**Not problems (checked)**
- The time column is the prediction point.
- No input is issued ahead of the time column.
- The newest period is complete.
- No training rows have labels unknown at the cut beyond about 2 deaths per cut.
- There is no season-shaped test window: every window holds all 12 months.
- Hidden groups and near copies: none across the split.
- Hospital recurrence across years is consistent with the known-population regime and shows no measurable effect.

Sources:
- [NAMCS and NHAMCS Scope and Sample Design (CDC archive)](https://archive.cdc.gov/www_cdc_gov/nchs/ahcd/ahcd_scope.htm)
- [NAMCS and NHAMCS Estimation Procedures (CDC archive)](https://archive.cdc.gov/www_cdc_gov/nchs/ahcd/ahcd_estimation_procedures.htm)
- [Sample Text for Describing NHAMCS in Research Article (CDC)](https://Www.Cdc.gov/nchs/data/ahcd/Sample_Text_for_Describing_NHAMCS_in_Research_Article.pdf)
- [About the Ambulatory Health Care Surveys (CDC)](https://www.cdc.gov/nchs/ahcd/about_ahcd.htm)

</details>

<details><summary>Second round 2026-12-01: Domain practitioner</summary>

**Use-case critic: `nhamcs_ed_death_after_triage`** (fresh panel, phase A; I did not read the record's review or the decisions on trial)

**Fit: approximate (I agree with the declared fit).** The inputs are what a triage desk holds and the level is the nurse's own estimate (USE-6). But the target is a narrow stand-in for what triage acts on. It counts in-ED or in-hospital death only, leaves out transfers and does not see deaths after discharge (USE-5, USE-8). It also gives only 7-16 deaths a year in levels 3-5, which is where under-triage, the decision this task corrects, actually happens.

**Answering as the ED triage nurse / ED quality lead**

1. **Inputs at the prediction point (USE-3).** At triage I do hold the level, the first vitals, the pain score, the chief complaint (the coded reasons for visit), arrival by ambulance or transfer, age, sex, the time, a visit in the last 72 h (from the EHR) and usually the payer and residence from registration. Chronic conditions are taken as the triage history, which is how Raita et al. treat them ("comorbidities" among the triage-available predictors), so I accept them. The record's own caveat (LEAK-10/13: they are abstracted from the whole chart, and "none" is recorded for 33% of in-ED deaths) still stands. Things I would always have that are missing: mental status or GCS, and the free-text complaint. NHAMCS does not record them, so this is a limitation of the source, not a curation error. I would not use race or ethnicity in a deployed triage tool, but they are legitimate inputs here. The survey weights, hospital codes and every post-triage item are correctly excluded.
2. **Target.** Death is a proxy. At triage I act on "does this patient need critical care / a higher level now", not on "will they die in this hospital". ESI is built around stability and resource need. The published NHAMCS triage model (Raita et al. 2019) uses exactly that: the critical care outcome, defined as direct ICU admission or in-hospital death. NHAMCS has the item for it: `ADMIT` = 1 "Critical care unit". I measured this on the raw files:

   | Year (rows with level 1-5, not DOA) | Deaths (this target) | ICU admission | ICU or death | ICU-or-death in levels 3-5 |
   |---|---|---|---|---|
   | 2019 (13,595) | 43 | 213 | 242 | 94 |
   | 2022 (10,203) | 59 | 237 | 269 | 99 |

   Read from the 2019 and 2022 raw files, before the transfer and unknown-status filters.

   The critical-care target has about 5x the events, and about 6-12x the events in the levels where under-triage happens. I would want a probability, so the proba prediction type is right.
3. **Row, unit and test data.** One row is one triaged visit, which is my unit of decision. Whole held-out survey years, trained on the past, are what I would face (SPLIT logic in `splits_comment`). Two caveats. Hospitals recur under re-drawn codes, which is fine for a deployed model. A model built from the public files would wait about 2 years for NCHS's release (the notes already say this). Pooling children and adults follows the scale and is acceptable.
4. **Would I use it?** I would trust it for flagging if it lifted risk within levels 2-5. I measured this with the participant kit's splits, a C=0.05 logistic regression and my own encoding. On levels 2-5 without arrest reasons, ROC AUC is 0.82-0.94, against 0.75-0.85 for the level's rate. Within levels 3-5 it is 0.78-0.92, but on only 7-16 deaths per test year. Three things make me distrust it:
   - **Few events where the decision lives.** With 7-16 deaths per year in levels 3-5, a benchmark score there is noise-dominated.
   - **The level-1 and arrest visits.** These patients are already treated immediately, and a model gets credit for them. On log loss, level 1 is 1-2% of the test rows but holds 11-20% of the model's log loss. In 4 of 5 years it accounts for 42-61% of the model's gain over the level's rates: 2018 58%, 2019 61%, 2021 61%, 2022 42%, 2020 -4%.
   - **The pandemic step** in case mix and death rate from 2020.
5. **Metric: partly.** Log loss is a strictly proper rule on the probability that refines the level's rate (MET-1, MET-8), and that is the right family. ROC AUC, the fallback, is worse: the pooled AUC is carried by level 1 and the arrest visits, as the definition itself argues. But the pooled log loss pays a model largely for refining risk among level-1 patients, and nobody can under-triage a level-1 patient. So it only partly scores the decision of flagging the patients the level under-calls (MET-1, the unit acted on). No source fixes a threshold, cost or k (Raita report AUC plus decision curves over a range of thresholds), so MET-6 and MET-7 give no hard-decision metric, and MET-9 gives no reason for AUPRC. **The metric I would use: still `log_loss`, but on the critical-care target (ICU or death), with level-1 rows out of the task or at least the level-1 share of the score reported.** The target change is what makes the metric score my decision; swapping the metric alone would not.

**Gaps between the dataset and the real decision, ranked by how much they change the task**

1. **Target too narrow and too rare (USE-5).** Triage acts on critical-care need, not in-hospital death alone. The ICU-or-death target (Raita's primary outcome, `ADMIT`=1) has about 5x the events and about 94-99 events a year in levels 3-5 instead of 7-16. This changes both what is predicted and how stable the benchmark is.
2. **Level-1 rows (MET-1, USE-1).** They cannot be under-triaged, yet they carry 42-61% of the log-loss gain in 4 of 5 windows. The decision is the correction in levels 2-5. Dropping level 1 from the task rows (in the spirit of USE-7: the decision does not exist for them), or declaring the pooled scope explicitly, would align the score with the decision.
3. **Outcome blind spots (USE-5, USE-8).** Transfers are dropped (3,128 rows) and deaths after discharge are unseen. These are inherent to NHAMCS and correctly named in `fit_reason`.
4. **The chronic block's timing (LEAK-10/13).** It is plausibly held at triage, as Raita treat it, but it is abstracted from the whole chart. Its effect is small by the record's own measurement (log loss changes by 2% or less).
5. **Release lag and pandemic drift.** These are named in the notes and are minor for the task.

**What a domain expert would change**
- Switch the target to Raita's critical care outcome (ICU admission or death in ED/hospital). Alternatively, ship it as a sibling task beside `nhamcs_ed_hospitalization`.
- Restrict to adults, as Raita do, or keep the pooled ages and say why. The paediatric rows have 10 deaths in 25,283 visits and add almost nothing.
- Evaluate the correction where it matters: levels 2-5, with under-triage counts at a clinically chosen threshold reported as evidence, not as the metric (MET-7 forbids inventing a threshold).
- Note that Raita used ESI as the reference model, not an input. Making the level an input here is a legitimate refinement framing (USE-6), not a mismatch.

**Sources**
- Rules: USE-1, 3, 5, 6, 7, 8 and MET-1, 5, 6, 7, 8, 9
- Raita et al. 2019, Crit Care 23:64 (abstract, via search: adults 18+, NHAMCS 2007-2015, critical care outcome = direct ICU admission or in-hospital death, 2.1%; ESI logistic model as the reference; DNN AUC 0.86 vs 0.74): [PMC6387562](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6387562/), [ccforum PDF](https://ccforum.biomedcentral.com/track/pdf/10.1186/s13054-019-2351-7). The full text was not reachable (redirect / browser check), so the subgroup details were not checked.

</details>

<details><summary>Second round 2026-12-01: Blind review</summary>

**Verdict: include with changes.** This is a real, honest triage-time mortality task built from genuine NHAMCS data. But each test window has only about 45–59 deaths, so the per-split scores are too noisy to separate methods. Pool the test windows (or make them larger) and write down the label definition before it goes in.

**What the task is**
- It predicts whether a US emergency department (ED) visit ends in death after triage. That is a real triage and early-warning use (in the spirit of ESI, NEWS, or "who needs a resus bay").
- Every feature is known at triage or registration: arrival time, triage level, demographics, ambulance arrival, payer, first vitals, up to 5 reasons for visit, the chronic-condition checklist, and "seen in the last 72h".
- No diagnosis, test, treatment, disposition, length of stay or wait-time column is present.
- I rebuilt the label from the raw 2022 public file (ed2022, fixed-width, using field positions from doc22-ed-508.pdf). Among visits triaged 1–5 and not DOA, deaths = DIEDED (died in ED) + HDSTAT=2 (died in hospital after admission) = **59**. That exactly matches the 59 positives for 2022 in data.parquet.
- So the label is "died in ED or during the admission", with dead-on-arrival visits excluded. The target is sensible and the data is real.

**Concerns, most to least serious**

1. **Too few positives per test window to score reliably.**
   - There are 408 positives in 112,603 rows (0.36%). The per-year counts for the likely test years 2018–2022 are 45 / 43 / 47 / 57 / 59.
   - LightGBM with an expanding window gets AUC 0.970 / 0.960 / 0.941 / 0.938 / 0.918 and AP 0.33 / 0.48 / 0.23 / 0.41 / 0.37.
   - A bootstrap on 2022 gives SD 0.021 for AUC and 0.065 for AP. The LightGBM-minus-logistic AUC gap is 0.005 ± 0.016.
   - Model differences therefore sit well inside the noise of a single window.
   - Change: aggregate predictions across windows before scoring, or use 2–3 wider windows. Prefer log-loss or AP over AUC.

2. **The task is close to saturated by a handful of features.**
   - Triage level alone gives AUC 0.84–0.90. Death rates by triage level are 12.5% (Immediate), 1.2% (Emergent), 0.14% (Urgent) and about 0.02–0.07% for the two lowest levels.
   - A 4-feature logistic regression (triage, age, ambulance, cardiac-arrest/unconscious reason for visit) reaches AUC 0.914–0.971, within about 0.01–0.02 of LightGBM.
   - "Cardiac arrest" as the first reason for visit accounts for 69 of the 408 deaths. Patients arriving in arrest are deaths after triage, not DOA, so this is not leakage, but it is an easy signal.
   - There is still real headroom in AP (0.30 vs 0.40 in some years), so it is worth benchmarking, but the room to tell methods apart is small.

3. **Drift and the COVID years.** The death rate roughly doubles from about 0.3% (2014–2019) to 0.51–0.59% (2020–2022). Nonresponse adjustments also changed: the docs say "Nonresponse adjustments were made in 2020, 2021, and 2022". The temporal split is the right design, but calibration-sensitive metrics will be driven by this shift. Say so in the task notes.

4. **Selection by triage availability.**
   - In raw 2022, only 10,207 of 16,025 visits have triage level 1–5. The others are blank, unknown, "no triage", or EDs without nursing triage. The dropped groups held 32 of the 92 deaths that year.
   - The codebook says IMMEDR "is NOT imputed" since 2012. Restricting to triaged visits fits the use case, but document it.
   - About 220 further 2022 rows are dropped (10,164 → 9,945) for a reason I could not identify.

5. **Label gaps (minor).**
   - In-hospital death is recorded only for "admit to this hospital". Patients transferred to another hospital, or admitted through the observation unit, are counted as survivors even if they died.
   - In 2022, 51 admitted visits had HDSTAT blank or unknown. They appear to have been dropped rather than set to alive, since the counts match. Document both points.

6. **Preparation details (minor).**
   - Types are sensible: categories for the reason-for-visit fields (600–720 levels each, high cardinality, fine).
   - Doppler/palpation codes (998) were removed. True zeros (HR 0, SBP 0, SpO2 0) are kept; they are legitimate in cardiac arrest, and all 8 SpO2=0 rows died.
   - The chronic-condition flags are float 0/1 with 0.7% missing. Age tops out at 94.
   - `n_chronic_conditions` is derived from the flags (redundant but harmless). `year` is a feature, which is acceptable in an expanding-window setup.
   - 18 rows are duplicates on features alone (negligible).
   - No survey weight is used. NHAMCS says PATWT is "REQUIRED to produce national estimates", but that is for population estimates, not for training a predictor, so leaving it out is right. task.md names no weight column.

**What I could not check**
- I only rebuilt 2022 from raw. The other years' labels and the exact row filters are unverified, and the early years' layouts and DOA handling may differ.
- Whether the ED reason-for-visit coding stays consistent across years.
- The exact boundaries of the 5 test windows (task.md gives only "temporal on year, 5 windows"). I assumed one year each, 2018–2022.

</details>

<details><summary>Second round 2026-12-01: Task gamer</summary>

This task can barely be gamed. The only gain from information a deployed model would lack is the test window's own death rate. Used as an oracle, it improves log loss by 0.00016 on average (0.01779 to 0.01763), and an honest recalibration already gets most of the way there. The larger differences come from honest modelling: regularising the model, dropping `year` and recalibrating to the latest year.

Data: 112,603 visits, 408 deaths (0.36%). Each test window is one year (2018 to 2022), trained on all earlier years. The death rate rises from 0.25–0.33% in 2014–2019 to 0.51–0.59% in 2020–2022.

**Baselines** (mean log loss over the 5 splits; lower is better):
- Untuned default LightGBM: 0.05615. It overfits badly at this positive rate.
- Mildly constrained LightGBM (200 trees, lr 0.05, 15 leaves), the baseline the exploits are compared to: 0.02304 (per split 0.02817 / 0.02788 / 0.02809 / 0.01384 / 0.01722).
- Better honest model (regularised LightGBM without `year`, 3 seeds, logit shift to the last training year's death rate): **0.01779**.
- Predicting the training prior for everyone: 0.022 to 0.037 depending on the split.
- Noise check, adding a column of random numbers: ±0.0003 around the baseline; 0.01778 to 0.01785 around the better honest model (per split up to ±0.0002).

**Exploits ranked by gain**

| # | Exploit | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Shift predictions so their mean equals the test window's true death rate | 0.01779 (better honest, last-year recalibration); 0.02304 (baseline) | 0.01763; 0.02155 | vs better honest: 0.0000 to 0.00056 (largest on 2020), mean 0.00016. vs baseline: 0.0006 to 0.0029, mean 0.0015, but last-year recalibration alone already gives 0.0013 of that | No. The test year's death rate is known only afterwards | None needed. The gain is small and comes from a real shift in the death rate from 2020 |
| 2 | Rule: any vital sign equal to 0 means p = 0.99 | 0.01779 | 0.01772 | 0 on 4 splits, 0.00034 on 2020; mean 0.00007, at the noise level | Yes, if the value is a first vital sign taken at triage (no pulse means arrest on arrival). The 35 rows with a zero heart rate, systolic pressure, breathing rate or oxygen reading all died | No fix. It is signal |

**Flaws that hurt an honest model**

| What is wrong | Honest choice | Baseline | Honest score | Fix to the task |
|---|---|---|---|---|
| The death rate in training (about 0.3%) is much lower than in the 2020–2022 test windows (0.5–0.6%). `year` as a feature extrapolates badly, and an untuned model overfits 408 positives | Drop `year`, regularise, shift the logit to the last training year's death rate | 0.02304 | 0.01779 (dropping `year` alone: 0.02250; recalibration alone: 0.02177) | Not a task flaw, just drift. It is worth knowing that the default untuned LightGBM scores 0.056, far worse than predicting the prior |

**Findings**
- **Oracle death rate (#1).** The death rate in 2020–2022 is about double that of 2014–2019, and the composition of the test windows shifts as well. A train-versus-test classifier reaches AUC 0.64, almost entirely through reason-for-visit codes such as COVID-19. A model trained on pooled years underestimates deaths in the later windows. Shifting to the last training year's rate captures nearly all of the oracle's gain, so the remaining exploitable gap is 0.00016. No change to the task is needed.
- **Zero vitals (#2).** Only 0 to 2 such rows per test window. They are pulseless or apnoeic patients at triage, so this is legitimate signal.

**Source comparison.** I downloaded the public 2022 Stata file from the CDC FTP `stata` folder.
- **Label:** `died` equals DIEDED (died in the ED) or HDSTAT = 2 (died in hospital). 9,865 of the 9,945 kit rows for 2022 match a source row uniquely, and the labels agree 100%. So looking rows up in the published file works.
- **Rows kept:** the kit's row count and death count (9,945 rows, 59 deaths) are reproduced by keeping triage levels 1–5 and dropping three groups:
  - admitted patients whose hospital outcome is unknown (HDSTAT −8/−9);
  - patients dead on arrival (DOA);
  - patients transferred to another hospital or a psychiatric facility.
- Dropping transfers and unknown outcomes means a row's presence depends on what happened after triage. A deployed model would also see these patients. No feature exposes this selection, so it cannot be exploited, but test performance only covers patients who were not transferred.
- Survey weights, disposition, waiting time and length of stay are all absent. No column from after the prediction point survived.

**Attacks that found nothing**
All scores are means over the 5 splits.

| Attack | Result |
|---|---|
| Row order (shuffled within each year) | Correlation of label with position −0.003 to 0.016; next-row label agreement among deaths 0–2%; no trend by position |
| Exact copies of test rows in training (all features except year) | 0 in every split |
| Format-only model (missing-value indicators plus year) | 0.02801, worse than the baseline's 0.02304 |
| Missing vitals | Signal at triage (30% of deaths lack temperature). An added count of missing vitals: 0.02318 vs 0.02304 |
| Arrival time | 98.5% of values are whole minutes; minute multiples of 5 do not differ in death rate (0.0034 vs 0.0037) |
| Decimals of the vitals | Only temperature has decimals; whole-degree temperatures have death rate 0.0033 vs 0.0025 otherwise, which is small |
| Count encodings over train and test together | 0.02281, inside the noise |
| Training only on the last 2, 3 or 4 years | 0.02735 / 0.02540 / 0.02454, all worse |
| Log-linear trend of the yearly death rate | 0.02183, about the same as last-year recalibration |
| Comorbidity block | Removing it costs only 0.00005 (0.01791 vs 0.01786). Prevalences rise smoothly over the years, with no zero-filled years |
| Single features | Triage level 0.02320 and first reason for visit 0.02313 come closest; nothing comes near the full model |
| Strong reasons for visit | "Cardiac arrest" (69 of 76 died) and "CPR" are triage-time information, so signal |
| Sample weight | The task has none |
| Columns scaled or transformed over all rows | None; vitals are raw |
| Web search for leaks | The nearest work, Raita et al. 2019 (NHAMCS triage prediction), reports no leak; there are no competition or "magic feature" threads for this data |

**What I could not check**
- I compared only the 2022 source file with the kit. I assume the same filters were applied in 2014–2021.
- I could not extract text from the 2022 PDF documentation (no PDF tool here), so whether "initial vital signs" are always taken at triage in NHAMCS is not confirmed. It matters only for the zero-vital rows.

</details>

<details><summary>Second round 2026-12-01: Precedents</summary>

**Consistency check, nhamcs_ed_death_after_triage (fresh panel, phase A, 2026-12-01)**

I read `dataset.py`, the record's front matter and `## Comments` (not the review or the decisions on trial), `dataset check`, the decision register and the sibling records and definitions. The yearly counts come from one pass over the clean-room table, with no models.

**Summary**

| Decision | Result | Closest precedents |
|---|---|---|
| Transfers dropped as outcome unknown | Consistent with LEAK-25 and with the lost-to-follow-up drops. It goes the other way from crash2_trauma_early_death, where transfers are labelled No. The fact that separates the two is evident (crash2 follows the trial's own endpoint) but is written in neither record. | LEAK-25 as amended 2026-10-21 (Lennart; caracas, account_debt, fraud_detection): rows located by a rule that does not read the label, then dropped. cirrhosis_patient_survival_prediction (5 lost to follow-up dropped). music_sudden_cardiac_death (11 lost to follow-up dropped). Opposite: crash2_trauma_early_death (1,296 to 1,388 transfers labelled No, Andrej, 2026-11-30). |
| 2018 window at 49.996% as an exception to SPLIT-14 | Consistent: a recorded exception inside SPLIT-14's own range down to 30%, with a CC line and the fact named. | anes_voting_2026 (Lennart, 2026-11-11, down to 40.0%), nhanes_dxa_body_fat (Lennart, 2026-11-29, 43.6%), ieee_fraud_detection (38.9%), mercedes_benz_greener_manufacturing (31.5%), maps_router_eta_1m (44.8%) |
| Five windows, with no sixth window in 2017 at 39.5% | **Departs without a reason** from SPLIT-15 and from the curator precedents on survey rounds. Prompt 1 below. | anes_voting_2026, nhanes_dxa_body_fat |
| One-year windows (half-year declined) | Consistent with SPLIT-15 (the length follows SPLIT-12 and is never shortened to reach the count) and SPLIT-17. | nhanes_dxa_body_fat (one survey cycle per window), anes_voting_2026 (one election per window) |
| Log loss from context | Departs from the roc_auc fallback with a stated reason. The reason is a different kind from the one Lennart accepted on heart_disease and gusto. See the note below. | heart_disease and gusto_i_mi_mortality (Lennart, 2026-11-29), danish_ed_triage_30day_mortality and pips2_clinician_survival_predictions (Andrej, 2026-11-30), seismic_bumps (Andrej, 2026-11-20: roc_auc kept) |
| Post-triage items left out | Consistent with LEAK-10 and USE-3. | gossis_icu_hospital_mortality (first-24h items only), the screening notes of nhamcs_ed_hospitalization and mimic_iv_ed_triage |
| Chronic-condition boxes kept, `Class-dependent Recording` kept | Consistent. | pips2_clinician_survival_predictions (blood drawn up to 72 h after entry, kept; Andrej, 2026-11-30); LEAK-13 keeps: ljubljana_primary_tumor, biogeographical_ancestry_prediction, hepatitis_c_prediction; crash2_trauma_early_death (missing vitals go with 42-46% mortality, "signal, not a leak") |

**1. Transfers dropped (CC Andrej, 2026-11-30)**

- **Follows:** LEAK-25 as amended on 2026-10-21. That amendment counts unrecorded rows that are found by a rule that does not read the label, and then dropped, as recovered. TRANOTH and TRANPSYC are disposition items. The rule also matches the same definition's drop of 917 admitted visits with unknown status, and the cirrhosis and MUSIC drops of patients lost to follow-up.
- **Not a LEAK-22 case:** the framingham precedent (Lennart, 2026-10-22: keep a competing event as No, because dropping it selects the cohort on the future) concerns a label that is known. Here the label is not known, so framingham does not apply.
- **Nit, no change in the result:** the filter reads the label (`& (df["DIEDED"] != 1)`, the transfer filter in `_clean`). The comments say none of the transfers died in the department, so the clause removes nothing. It still sits uneasily with LEAK-25's "a rule that does not read the label".
- **Opposite pair:** crash2_trauma_early_death labels "transferred to other hospital" as No. Its record says "Those are the trial's own definitions (in-hospital death within 28 days)". That issue was never raised to a curator, and Andrej settled crash2's other issues on the same day. The nhamcs reason ("one rule for every unknown death; keeping them as alive mislabels the sickest") would apply to crash2's transfers just as well. The evident fact that sets the two apart is that CRASH-2's trial protocol fixes the endpoint, while NHAMCS has no source label (USE-5). Neither record says so. Prompt 2.

**2. The 2018 window under half (Exception to SPLIT-14, Andrej, 2026-11-30)**

- **Follows:** SPLIT-14 as amended 2026-11-11 leaves a window between 30% and 50% to the curator, with a CC line. The exception names its fact (the second year before the pandemic) and the principle it serves (P4). The reason is of the kind SPLIT-14's "Why" lists ("windows that added years, seasons, events or test rows the newest windows lack").
- **Register flags:** the `exception_to_must SPLIT-14` and `amendment_due SPLIT-14` flags are false positives for this case. The amended rule itself provides for this exception, and the six exceptions since 2026-11-11 (anes, ieee, maps_router, mercedes, nhanes, nhamcs) apply that wording rather than depart from it.

**3. Five windows instead of six (departs without a reason)**

Yearly counts from the clean-room parquet (112,603 rows). The training share is the share of all rows in the years before the window.

| Test year | Rows | Deaths | Training share |
|---|---|---|---|
| 2016 | 13,309 | 39 | 27.7% (under the 30% minimum) |
| 2017 | 11,831 | 30 | **39.5%** (inside the curator's range) |
| 2018 | 13,734 | 45 | 49.996% (the exception) |
| 2019 to 2022 | 9,302 to 13,172 | 43 to 59 | 62.2% to 91.2% |

- SPLIT-15 sets a target of 9 splits. Here 5 are reached, and the splits comment has to name "what stops more windows". It gives "a sixth, 2017, would train on 39.5%", but 39.5% is no stop under SPLIT-14: the curator's range runs down to 30%.
- Both curator precedents on repeated survey rounds went below half to add windows:
  - anes_voting_2026 (Lennart, 2026-11-11) went down to 40.0% "nine is the count a random split of this size gets".
  - nhanes_dxa_body_fat (Lennart, second round, 2026-11-29) added a fifth cycle at 43.6% to Andrej's four. Its stated stop was a sixth cycle at 28.7%, under the 30% minimum.
- The exception's own reason (test the years before the pandemic) argues for 2017 as well.
- `splits_dimensions_off_protocol` is not in `accepted_check_warnings`. nhanes accepted the same warning with its stop.

**4. One-year windows**

Consistent. The survey year is NHAMCS's sampling round, and the comments say each hospital reports one 4-week period, so a shorter window would mostly change which hospitals are in it. SPLIT-15 says the length is never shortened to reach the count, and nhanes and anes use one round per window.

A point for the split auditor, not a consistency finding: the no-gap argument assumes "the department trains on its own records". The training rows, though, are a national sample of many departments, and a model built from the public files waits about two years for the release. The comments note this but did not check it.

**5. Metric: log loss from context**

- **Departs with a stated reason.** Raita et al. report ROC AUC, net benefit and under- and over-triage counts. Under MET-5 and MET-8 that is the roc_auc fallback, the path of the 2026-10-21 tension row (gallstone_disease, ljubljana_breast_cancer).
- **Lennart's two acceptances rest on a fact in the source:**
  - heart_disease: Detrano's reliability measure and the miscalibration at new hospitals it found.
  - gusto_i_mi_mortality: "the case study's own sentence that the c statistic misses calibration is the fact that sets this case apart".
- **Andrej's siblings also cite calibration in the source:** danish_ed_triage_30day_mortality (Brier score and calibration plots) and pips2_clinician_survival_predictions (Brier and IPA; three bands, so log loss is the multiclass fallback anyway).
- **NHAMCS's source scores no calibration.** Its reason comes from the task: "beats each level's own death rate", the TP-4 framing. It also cites heart_disease and gusto with "as on", although their deciding fact does not hold here.
- **Best candidate for a source fact:** Raita's decision curves. Net benefit at a threshold probability depends on calibrated probabilities.
- **Different from seismic_bumps:** there, all of log loss's gain was each window's level. Here, the gain over each triage level's own rate is measured within each window (22-33%).
- **Caveat shared with seismic_bumps:** the death rate roughly doubles from 2018 to 2022 (0.33% to 0.59%), so the window scores carry the rate.
- **Not a departure without a reason, so no prompt.** I suggest adding the fact (net benefit, or the refinement of a reference risk) to the metric reason, so the case does not read as resting on the calibration precedents.
- **Pattern:** this is the fourth binary log loss from context on a clinical risk task in a week (heart_disease, gusto, danish, nhamcs). seismic_bumps on 2026-11-20 called such a choice "the first". It may be time to write this into MET-8 or MET-11 as an amendment rather than a run of separate context calls.

**6. Post-triage items left out, chronic block kept**

- **Left out:** waits, diagnostics, procedures, medications, providers, later vitals, diagnoses and the injury items coded from them, dispositions, the stay and the survey design. This follows LEAK-10 and USE-3, and gossis' first-24-hours cut, and matches the risks the screening named for nhamcs_ed_hospitalization and mimic_iv_ed_triage.
- **Chronic boxes kept (CC 2026-11-30, issue 2 A):** a condition the patient already had, whose recording time is uncertain, and which measures at about zero gain (2% or less in log loss). This matches pips2's blood results of uncertain timing (Andrej, same day). It is unlike wild_type_attr_cardiac_amyloidosis (retired 2026-11-26), where the undated codes were the diagnosis's own history.
- **Missing vitals kept as signal:** matches crash2.

No drift is visible: Andrej's SPLIT-14, LEAK-13 and MET decisions from 2026-11-20 to 2026-12-01 run the same way. No third exception of one reason is pending beyond the MET pattern above.

**Prompts for the curator**

1. **Should a sixth window, 2017 at 39.5% training share, join the five yearly windows, or does a fact stop it?**

   * **Problem:**
     - SPLIT-15 aims at 9 splits and asks the splits comment to name what stops more windows; "a sixth, 2017, would train on 39.5%" names no stop, since SPLIT-14 leaves 30% to 50% to the curator (note s15) (note s14).
     - anes_voting_2026 (Lennart, 2026-11-11, down to 40.0% to reach nine) and nhanes_dxa_body_fat (Lennart, 2026-11-29, a fifth cycle at 43.6% added in the second round) went under half to add survey rounds (note p1).
     - The 2018 exception's own reason, more years before the pandemic, applies to 2017 too, which holds 11,831 visits and 30 deaths.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Keep five windows and name the fact that stops the sixth (AI's best guess: 2017's 30 deaths are the fewest of any year, and a third year before the pandemic adds no kind of period that 2018 and 2019 lack) | Rewords the splits comment and accepts `splits_dimensions_off_protocol` with that stop | No change to the split; the stop is written down | Departs from anes, which went to 40% only to reach the count |
     | b | Add 2017 as a sixth window (implemented: five) | `n_windows=6`, a second exception under half, and the warning accepted with "2016 would train on 27.7%, under the 30% minimum" | Follows anes and nhanes; one more split toward 9; three years before the pandemic | A window on 39.5% of the rows and 30 deaths |
     | c | Treat this as a rule question: under-half windows only when they add a kind of period the others lack | An amendment of SPLIT-15 or SPLIT-14 | Settles anes against nhanes for good | Reopens anes_voting_2026 |

   * **Recommendation:** b, because both curator precedents on survey rounds took the windows the 30% floor allows, and 2017 is the next year of the reason 2018 was taken for. Take a if 30 deaths is the stop you mean. **Decision:** a, b or c?

   Note s15: **SPLIT-15** (Must for the newest window, Should for the others): the windows aim at SPLIT-33's count; fewer are accepted, and the splits comment names the target, the count reached and what stops more windows.
   Note s14: **SPLIT-14** (Must; amended 2026-11-08 and 2026-11-11, Lennart): every window trains on at least 50%; a window under 50% is the curator's exception, down to 30%.
   Note p1: anes_voting_2026 (Lennart, 2026-11-11, issue 1 A); nhanes_dxa_body_fat (Lennart, 2026-11-29, second round, issue 6 B); splits.md Cases rows for SPLIT-14.

2. **What sets nhamcs's dropped transfers apart from crash2's transfers labelled No, decided the same day?**

   * **Problem:**
     - nhamcs drops 3,128 transferred visits as outcome unknown, because "keeping them as alive mislabels the sickest" (note l25).
     - crash2_trauma_early_death labels 1,296 to 1,388 transferred patients No without a curator's issue, citing the trial's definition (note u5).
     - Neither record names the fact that separates the two.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | a | Record the distinguishing fact (AI's best guess: CRASH-2's protocol fixes the endpoint as death in hospital within 28 days, so a living transfer is No by the source's own label, USE-5; NHAMCS has no source label, so an unknown death leaves the task) (implemented in both) | A line in each record | Both decisions stand, each with its reason | crash2's label still counts some later deaths as No |
     | b | Treat crash2 like nhamcs | Reopens crash2: transfers dropped as outcome unknown | One rule for every unknown death | Departs from the trial's own endpoint, which published models use |
     | c | Treat nhamcs like crash2 | Transfers back as No | Same handling across the clinical correction family | Reverses the curator's issue 1 B on nhamcs |

   * **Recommendation:** a, because the source's own endpoint is a real difference under USE-5 and both definitions stay as they are. **Decision:** a, b or c?

   Note l25: **LEAK-25** (Must; amended 2026-10-21, Lennart): "no event" mixed with "not recorded" is recovered when the unrecorded rows are located by a rule that does not read the label, and dropped.
   Note u5: **USE-5** (Must): predict what the actor would act on; check how the source built its label before accepting it.

</details>

<details><summary>Second round 2026-12-01: Advocate</summary>

**Advocate, opening brief: nhamcs_ed_death_after_triage (second round, 2026-12-01)**

I read the definition (through the reports and `dataset check`), the decisions on trial, the claims, the principles, the SPLIT-12/14/15/16/17 and LEAK-13/25 rule texts and all eight reports. I ran no new experiment.

**1. The dataset belongs in the benchmark. It is a real task, it is not trivial and it does not leak (P3, P4, P6; TP-4 Must, LEAK Musts).**
- **The label is real.** The blind reviewer rebuilt 2022 from the raw file and got 59 deaths, the same 59 as the table. The task gamer matched 9,865 of the 9,945 rows for 2022 and the labels agree 100%.
- **TP-4 holds against stronger baselines than any earlier round used.**
  - LR beats the level's rates on every test year: 16.9-31.9% at C=1 and 22.0-32.9% at C=0.1 (claim auditor).
  - Against a rate table over level × arrest reason × ambulance, LR still wins by 8.4-14.9% on all five windows (devil's advocate).
  - With level 1 and the arrest visits left out, it wins by 12-22%. Within levels 2-5 without arrests, ROC AUC is 0.82-0.94 against 0.75-0.85 for the level (domain practitioner).
- **Nothing to game.**
  - The test-year death rate used as an oracle gains 0.00016 log loss (task gamer).
  - No test row has a copy in training.
  - Hospital recurrence shows no residual effect: a hospital-year grouped split scores like IID, 0.01346 against 0.01337 (split auditor).
- **What this answers:** the blind reviewer's "close to saturated" worry. The Must is met with margin, and TP-4 needs proof before a dataset is called `Trivial`.

**2. D1, dropping the 3,128 transfers, stands (LEAK-25 Must as amended 2026-10-21; USE-5).**
- **The settling experiment has now been run** (devil's advocate). The LR margin over the level is 24.9% with transfers dropped and 23.9% with them kept. ROC AUC is 0.955 against 0.953. The claim auditor gets 19.8-32.2% with them kept. Either way the effect is under one point.
- **The rule allows the drop.** LEAK-25 recovers "unrecorded rows located by a rule that does not read the label, and dropped". The precedents are cirrhosis and music_sudden_cardiac_death. Framingham (LEAK-22) concerns a known label, so it does not apply (precedent checker).
- **What I concede:**
  - Andrej's reason "mislabels the sickest" is overstated. Transfers carry an LR risk of 0.5-1.6%, against 0.3-0.5% for the other visits.
  - The `DIEDED != 1` clause in the filter reads the label, though it removes nothing. Remove it.
  - Write in both records the fact that sets crash2 apart: crash2 follows the trial's own endpoint, and NHAMCS has no source label. This is option a of the precedent checker's prompt 2.
- **No decision follows from these.**

**3. D4 (one-year windows) and D3 (2018 under the floor) stand (SPLIT-12 and SPLIT-15 Should; SPLIT-14 Must as amended).**
- **The independent split auditor recommends keeping A.**
  - Half-year windows swing from 8.6% to 37.5% in LR gain, against 20.9-31.5% for one-year windows.
  - LightGBM loses to the level's rates in 2022-H2.
  - The survey year is NHAMCS's sampling round. The precedent is nhanes_dxa_body_fat (Lennart, one survey cycle per window).
- **The devil's advocate's own test is a tie, not a reason to switch.** Paired t is 2.55 for half-years and 2.46 for years. SPLIT-15 says the length follows SPLIT-12 and is "never shortened to reach the count". With separation equal, the use-case argument (a yearly round, a yearly refit) decides.
- **D3:**
  - 2018 trains on 49.996%, 4 rows under half. That is inside SPLIT-14's 30-50% range for a curator's exception.
  - It is the only other pre-pandemic window: a 0.33% death rate like 2019, against 0.51-0.59% in 2020-2022.
  - The devil's advocate, the split auditor and the precedent checker all find it sound.
- **What I concede:**
  - The splits comment wrongly cites SPLIT-17 for "21-33 deaths". SPLIT-17 counts scored units, which here are rows, and SPLIT-16 says few positives are "part of the task". The mildest fix is to rest the length on the round and the refit, and to quote the measured spreads.
  - The comment's "2017 would train on 39.5%" names no stop.
- **Mildest fix for 2017:** write down the real stop and accept `splits_dimensions_off_protocol`. The stop is that 2017 has the fewest deaths (30) and adds no kind of period that 2018 and 2019 lack. Adding 2017 (the precedent checker's option b) also keeps the dataset. That is Lennart's weighing call, not a defect.

**4. D2, keeping the chronic block, stands (LEAK-13 and LEAK-10 Must, which say to first measure what the fix removes).**
- **The block feeds the models nothing.**
  - On today's table (22 boxes, after the vitals cleaning, five windows), it makes LR worse in 4 of 5 windows, by up to 2.6% (devil's advocate). The claim auditor finds up to 4.1%.
  - Removing it costs the gamer's model 0.00005.
  - If the gaps in the column auditor's admission table were carrying the label, the block would help the score. It hurts it. LEAK-13 asks for a measurement first, and the measurement finds nothing to fix.
- **The block belongs at triage.** Raita et al. treat comorbidities as triage-available inputs (claim auditor, domain practitioner). The precedent is pips2 (blood results of uncertain timing kept).
- **What I concede:**
  - The "≤2%" in the text is stale. Write "≤4%, mostly in favour of dropping".
  - Add the column auditor's table as the note.
  - Dropping the block remains a safe alternative for Lennart. It is not required.

**5. D6 (log loss) stands, and the target stays death (MET-8 Should; USE-5 Must).**
- **Every report keeps log loss.** That includes the devil's advocate ("stands"), the domain practitioner ("still `log_loss`") and the claim auditor ("holds"). ROC AUC is no better on the critics' own ground, since it too is carried by level 1 and the arrests.
- **What I concede:**
  - The reason should give the measured shares. Level 1 and the arrest visits earn 34-72% of the log-loss gain.
  - It should add a source fact: Raita's decision curves use net benefit, which needs calibrated probabilities. Its "as on heart_disease and gusto" leans on a calibration fact this source does not state (precedent checker).
- **Against re-targeting to ICU admission or death:**
  - The family is defined by "an outcome checked independently" of the clinician's assessment. Admission to a critical-care unit is a disposition the ED's clinicians decide after triage, partly from the same acuity. Death does not depend on that decision.
  - The first panel already listed ICU-or-death as a separate task, and Lennart can open it as a sibling.
- **Against dropping level 1:** a level-1 death is still a risk the level sets, and nothing makes it unscorable. The mildest step is to report level 1's share of the score in the notes.

**6. D5 (no gap) stands as a declared assumption (SPLIT-12 Should: the source is silent, so the assumption is written down).**
- **Why the assumption fits.** The inputs are standard triage items: ESI level, first vitals, chief complaint, arrival mode. Any ED's own records hold them. The public file stands in for those records, not for the actor.
- **The measured cost of a 1-year gap is small and changes no ranking** (split auditor, option C): LR +1.7%, and LR still beats LightGBM in 4 of 4 windows. The gap would also cost the 2018 window.
- **What I concede:** the Horizon block should name the actor and quote this cost. That is wording.

**7. Text fixes I concede. None needs a decision.**
- **Claim 26 is refuted.** Default LightGBM loses to the level's rates by 51-336%. A regularised one gains 21-36%. Restate the claim with the settings.
- **The 22-33% range** becomes "17-33% (LR, C=1 to 0.1)". Add the level × arrest baseline.
- **The task probe line is stale.** On five windows it flags nothing. LR is 0.0189 and the level alone 0.0232.
- **Counts:** recount on the 112,603 rows (842 arrest visits, not 903; and the others in the claim auditor's table).
- **README:** regenerate it from the nine zips (`raw_files_changed`).
- **Source year:** fix "2016".
- **Cleaning, each cheap and safe at P7** (column auditor):
  - Add "Cardiopulmonary resuscitation" to `ARREST_RFV` and name it in the notes.
  - Prefix the code on the three truncated reason-for-visit labels that merge codes. CLEAN-12 is a cleaning rule, so this does not touch validity.
  - Set temperatures of 107 F or more to missing, or note them.
  - Note the partial missing-share steps (pain, ethnicity, race).

**Verdict I argue for:** ship after the text and cleaning changes above. D1-D6 stand. The two calls left for Lennart, neither a defect:
- add 2017 as a sixth window, or name its stop;
- the release-lag gap: the department as the actor, as declared, or a public-file model, which would need a 1-year gap.

</details>

<details><summary>Second round 2026-12-01: Critic</summary>

**Critic, opening brief: nhamcs_ed_death_after_triage (second round, 2026-12-01)**

I do not argue for exclusion. The task is real, it is not trivial (TP-4 holds against a level × arrest × ambulance table: LR still gains 8-15%; without level 1 and the arrest visits the gain is 12-22%, devil's advocate), and no leak strong enough to sink it was found. I concede D1 (dropping the transfers moves the score by under 1 point), D3 (the 2018 exception) and D6 (log loss as the family). What follows are the changes the past decisions missed. The most fundamental come first.

**1. The target is narrower and rarer than the decision it serves (P3, USE-5 Must)**
- Problem: at triage the nurse acts on the need for critical care, not on death in this hospital. The source paper (Raita 2019, NHAMCS) scores "ICU admission or in-hospital death". NHAMCS records ICU admission (`ADMIT` = 1, "Critical care unit").
- Effect: the decision this task corrects is under-triage at levels 3-5, and the death target gives only 7-16 events a year there. ICU-or-death gives 94-99 a year in levels 3-5 and about 5x the events overall (domain practitioner, raw 2019 and 2022: 242 and 269 events against 43 and 59 deaths). The benchmark score at the place where the decision is made is mostly noise.
- Evidence: the domain practitioner, gaps 1-2 and the table; the record's "not taken up, low priority" line on death-or-ICU.
- Remedy (mildest that works): re-target this definition to Raita's critical-care outcome, or add it as a sibling task and keep this one with `fit="approximate"` naming the gap. Con to weigh: ICU admission is partly a clinician's and hospital's decision, so the label carries capacity variation. The curator decides between the two. Either beats leaving the item filed as "low priority".

**2. The chronic block: LEAK-10 puts the burden on keeping it, and the data does not meet it (P4, LEAK-10 Must, LEAK-13 Must)**
- Problem: Census field staff abstract the 22 boxes plus `n_chronic_conditions` from the whole visit record. LEAK-10 removes "attributes looked up after the outcome, unless the data shows they did not change". The data shows the opposite: recording follows the visit's course. Within level × age, "none" is recorded for 12.9% of admitted survivors against 28.3% of discharged survivors (level 3, 45-64), and for 13.8% against 36.7% (level 4, 45-64). Every one of the 271 in-hospital deaths was admitted.
- Effect: a column that tracks admission is a route to the label. Part of the gap is real comorbidity, and this test cannot separate the two.
- Evidence: the column auditor, problem 1. Today's table: the block makes LR log loss worse in 4 of 5 windows, by up to 2.6% (devil's advocate) and up to 4.1% in 2020 (claim auditor). Task gamer: removing it costs 0.00005.
- Remedy: drop the 23 columns. By every measurement this costs nothing, and it settles a Must instead of leaving it to a note. D2's "keep" rested on "no gain, so no leak". With a column that hurts the score, that inference is weak. Second choice: keep it with a "Potential leak, kept on purpose:" note that gives the table above. Either way, "≤2%" becomes "≤4%".

**3. The pooled log loss mostly pays for level 1 and arrest visits, which cannot be under-triaged (P6, MET-1 Must)**
- Problem: the metric reason says pooled ROC AUC "is carried by level 1 and the 903 arrest visits", which implies log loss is not. Measured: visits at level 1 or with an arrest reason are about 2% of the test rows but earn 34-72% of LR's log-loss gain (devil's advocate, 2018-2022). Level 1 alone earns 42-61% of the gain in 4 of 5 windows (domain practitioner).
- Effect: much of what the score ranks is arrest handling, not the correction the use case names.
- Remedy (mildest): correct the reason to give these shares, and declare the pooled scope in `fit_reason`. Dropping level 1 from the rows stays an option for the curator; I do not ask for it. Point 1 would also ease this.

**4. The split comment declines half-years on a misread rule, and 2017 has no named stop (P4, SPLIT-17, SPLIT-16, SPLIT-15 Should)**
- Problem 1: the comment cites SPLIT-17 for "21-33 deaths" per half-year. SPLIT-17 counts scored units, which here are rows (4,161-7,462 per half-year). SPLIT-16 says few positives "are part of the task, not a reason to change the split". On the paired model comparison, half-years separate LR from LightGBM as well as years do: t = 2.55 on 9 windows against t = 2.46 on 5. They also need no exception (devil's advocate).
- Disputed fact: the split auditor finds the half-year per-window gains swing more (8.6-37.5% against 20.9-31.5%) and recommends A.
- Problem 2: "2017 would train on 39.5%" is no stop under SPLIT-14 (30-50% is the curator's range). Both of Lennart's survey-round precedents went under half to add rounds: anes_voting_2026 at 40.0% and nhanes_dxa_body_fat at 43.6% (precedent checker, prompt 1).
- Remedy (mildest): keep the yearly windows if the curator wants them, but rest the length on the survey round and the yearly refit (SPLIT-12), drop the SPLIT-17 citation, and either add 2017 as a sixth window or name the fact that stops it. The other option is B (9 half-years, D3 moot), the AI's original recommendation, which the paired test no longer contradicts.

**5. The no-gap horizon assumes an actor the inputs do not fit (P4, SPLIT-10 / SPLIT-12 Should)**
- Problem: `splits_comment` assumes "the department trains on its own records". The inputs, though, are NHAMCS's abstracted survey items, which exist only as the public file, and that file arrives about two years late (the comment's own "not checked").
- Effect: a one-year gap (option C) costs LR 1.7% and LightGBM 5.8% in log loss and takes away the 2018 window (split auditor, problem 1).
- Remedy: no re-split by default. The curator names the actor. The splits comment and Horizon block then state that choice and the measured cost, with option C if the actor is a model built from the public file.

**6. Refuted and stale statements in the definition (evidence quality; EV-1, process)**
- "Untuned LightGBM gains 9-25%" is refuted. Default LightGBM loses to the level's rates by 51-336% every year, and the repo's own task probe agrees (0.0279 against 0.0232). Benchmark users need the true statement and the settings that work (claim auditor, item 1).
- "22-33%" holds only at C=0.1. At C=1 it is 17-32%.
- The task-probe line ("no_spread") is stale: today nothing is flagged.
- Several counts come from the 115,731-row table: 903 → 842 arrest visits, 25,283 → 24,753 children, duplicates 19 → 18, substance misuse 8,198 → 7,811, Doppler 998 79 → 73.
- The committed README lists the ed2012 and ed2013 zips, so `raw_files_changed` fires and the checksum moves.
- The transfer filter reads the label (`DIEDED != 1` in the transfer filter). It removes nothing, but it conflicts with LEAK-25's "a rule that does not read the label".
- Neither this record nor crash2 names the fact that sets this definition's transfer drop apart from crash2's "transferred = No" (precedent checker, prompt 2).
- Remedy: rewrite these bullets with today's numbers, remove the label clause, add one line on crash2 (its trial endpoint), and regenerate the README.

**7. Cleaning (P7, CLEAN-12 Should, CLEAN-11; quality only)**
- The RFV decoding is lossy: 17 codes collapse into 3 truncated labels, for example 12 body-site codes under "Limitation of movement, stiffness of ..." (380 visits). Remedy: prefix the RVC code for the collisions, or decode from Appendix II.
- "Cardiopulmonary resuscitation" (16 visits, 15 deaths) is missing from `ARREST_RFV` and the notes. Remedy: add it.
- 9 temperatures of 107.4-109.9 F fall outside the codebook's range. Remedy: blank them or add a note.
- Arrest codes in reason positions 4-5 below Immediate (14 visits, 8 deaths) may have been entered after triage. Remedy: a note, or the curator's call on blanking them.
- The partial missing-share steps (pain scale, ethnicity, race) go undocumented. Remedy: document them.
- None of this is a reason to exclude.

</details>

<details><summary>Second round 2026-12-01: Advocate rebuttal</summary>

**Advocate, rebuttal: nhamcs_ed_death_after_triage (second round, 2026-12-01)**

The critic and I agree on more than half of the case. We both say ship. We agree that TP-4 holds, that no leak sinks the task, and that D1, D3 and D6 stand. We agree on all the text fixes and the cleaning (critic 6 and 7, my point 7). Three points are still open: the target (1), the chronic block (2) and the half-year windows (4). I ran no new experiment.

**Critic 1, re-target to ICU-or-death: I dispute the re-target and concede the sibling.**
- **The family requires an outcome checked independently of the clinician's assessment.**
  - Admission to a critical-care unit is a disposition the ED's doctors decide after triage. They decide it partly from the same acuity the nurse's level records.
  - So in a task where the level is an input, an ICU label partly encodes a downstream clinical decision. Death does not.
  - The critic names this con himself ("capacity variation").
- **USE-5 is met as it stands.** Death is what under-triage costs, and the fit is already declared `approximate`.
- **The noise claim is not measured.** "Mostly noise at levels 3-5" counts events but tests nothing. The measured within-level margins are positive in every window:
  - LR beats the level by 13-27% within level 2 and 7-28% within level 3 (devil's advocate).
  - Within levels 3-5, ROC AUC is 0.78-0.92 (domain practitioner).
- **What I concede:**
  - Add ICU-or-death as a sibling task, using Raita's outcome. The first panel already listed it.
  - Name the 7-16 deaths a year at levels 3-5 in `fit_reason`.
- **What follows:** the remedy ladder picks the sibling over a re-target. The re-target changes this task's meaning, and no refuted fact calls for it.

**Critic 2, drop the chronic block: I concede part of this.**
- **What I concede:**
  - LEAK-10 (Must) excludes "attributes looked up after the outcome, unless the data shows they did not change".
  - The column auditor's table shows that recording follows the visit's course: "none" for 12.9% of admitted survivors against 28.3% of discharged ones at level 3, age 45-64.
  - D2's step from "no gain" to "no leak" does not meet the rule's wording.
- **What I still hold:**
  - The rule's purpose is that a feature "never gives the target away". Every measurement shows the block gives nothing away: LR log loss is worse with it in 4 of 5 windows (devil's advocate), and removing it costs the task gamer's LightGBM 0.00005.
  - Raita treats comorbidities as triage-time inputs.
- **What follows:** keeping the block with no note no longer stands. Two options remain, and either keeps the dataset:
  - drop the 23 columns, which costs nothing;
  - keep them with a "Potential leak, kept on purpose:" note that gives the table.
- **The call is Lennart's.** I would not fight a drop. Either way "≤2%" becomes "≤4%".

**Critic 3, the pooled log loss is carried by level 1 and the arrests: I concede.** Put the 34-72% shares in the metric reason and declare the pooled scope in `fit_reason`. Neither of us asks to drop level 1, so no decision follows.

**Critic 4, the windows: I concede the wording and 2017, and dispute switching to half-years.**
- **What I concede:**
  - The SPLIT-17 citation is wrong, and SPLIT-16 says few positives are "part of the task". Rest the length on the survey round and the yearly refit (SPLIT-12).
  - "2017 at 39.5%" names no stop. Lennart either adds 2017 or names a stop.
- **What I dispute:** that the paired test reopens B.
  - The paired test is a tie (t 2.55 against 2.46). A tie does not favour shorter windows.
  - SPLIT-15 says the length follows SPLIT-12 and is "never shortened to reach the count".
  - With separation equal, the use case decides: one sampling round per window, as in nhanes_dxa_body_fat (Lennart).
  - Half-year windows also swing more per window, 8.6-37.5% against 20.9-31.5%, and LightGBM falls below the level's rates in 2022-H2 (split auditor).
- **What follows:** D4 stands as a weighing call on a tie. It has not been weakened into a fall.

**Critic 5, the actor behind the no-gap horizon: I accept the remedy and dispute the premise.**
- **The remedy:** Lennart names the actor, and the Horizon block quotes the measured cost, +1.7% for LR. I agree.
- **The premise:** "the inputs exist only as the public file" is not right. ESI level, first vitals, chief complaint, arrival mode, age, payer and the 72-hour revisit are standard triage-record fields in any ED's records. NHAMCS's abstraction is a proxy for those records. So the department as the actor fits the inputs, and no gap is a coherent default.

**Critic 6, stale and refuted statements: I concede all of them.** They are the same fixes as my point 7:
- LightGBM restated with its settings;
- the 17-33% range;
- today's task-probe line;
- recounts on 112,603 rows;
- the README regenerated;
- the label clause removed;
- the crash2 line added.

**Critic 7, cleaning: I concede all of it.** Each fix is cheap and safe at P7. For the arrest codes in reason positions 4-5, a note is the mildest step. Blanking them is the curator's call, since these are 8 deaths.

**Where the debate ends:**
- **Ship after changes.** The changes are the text fixes and the cleaning.
- **Open for Lennart:**
  1. The chronic block: drop it, or keep it with the note.
  2. 2017: add it as a sixth window, or name the stop.
  3. The actor behind the horizon: the department (no gap) or a model built from the public file (option C).
  4. Whether to add ICU-or-death as a sibling task.
- **D1, D3, D5 and D6 stand.** D4 stands as a weighing call. D2 holds only with the note or a drop.

</details>

<details><summary>Second round 2026-12-01: Critic rebuttal</summary>

**Critic, rebuttal: nhamcs_ed_death_after_triage (second round, 2026-12-01)**

The two sides now differ on one point: whether the chronic block may ship without a note. Everything else is conceded or comes down to wording.

**1. Real task, not trivial, no leak: concede.** I never argued exclusion. The TP-4 margins hold against the level × arrest × ambulance table (8.4-14.9%) and without level 1 and the arrest visits (12-22%).

**2. D1, the transfer drop: concede.** The settling test was run and the effect is under one point either way (devil's advocate). Agreed fixes, none needing a decision:
- Remove the `DIEDED != 1` clause.
- Add the crash2 line (the trial's own endpoint against no source label).
- Soften "mislabels the sickest".

**3. D3 and D4, the windows: concede, with the agreed fixes.** The paired test is a tie (t 2.55 on half-years against 2.46 on years). With a tie, SPLIT-12 lets the yearly round and the yearly refit decide, and the split auditor's wider half-year spread (8.6-37.5% against 20.9-31.5%) leans the same way. I withdraw B as a request. What still needs doing:
- Rewrite the splits comment without the SPLIT-17 citation. The advocate agrees.
- 2017 stays a call for Lennart. Either add it (the precedents anes 40.0% and nhanes 43.6%) or name its stop and accept `splits_dimensions_off_protocol`. The advocate's stop ("fewest deaths, 30") is weak. SPLIT-16 says few positives "are part of the task, not a reason to change the split", which is the same rule the advocate concedes against the half-year argument. If 2017 is left out, the stop must be "adds no kind of period that 2018 and 2019 lack", not the death count.

**4. D2, the chronic block: partly concede, partly dispute.**
- I concede that the measurement finds no gain. The block makes LR worse in 4 of 5 windows, and removing it costs the gamer's model 0.00005. So it does no harm to the score, and keeping it with a note is acceptable. I drop "drop" as a requirement.
- I dispute the advocate's inference that "it hurts the score, so it carries no label". LEAK-10's test is "unless the data shows they did not change". A score shows gain, not change in recording. The column auditor's table shows recording follows admission: within level × age, "none" is recorded for 12.9% of admitted survivors against 28.3% of discharged survivors (level 3, 45-64). The check's `splits_feature_rare_rate_shift` on obesity and CKD also shows the block drifting. That is a second reason a carried signal could fail to show as gain in a forward split.
- So the note is required, not optional:
  - A "Potential leak, kept on purpose:" note with that table, and "≤4%, mostly in favour of dropping".
  - Dropping stays Lennart's safe alternative.
- Rule: LEAK-10 (Must). The note is how this keep meets it. Without the note, D2 does not stand.

**5. D6 and the target: concede on the target, agree on the metric.**
- I concede that ICU-or-death should not replace this target. Admission to a critical-care unit is decided by clinicians after triage, partly from the same acuity. That would put a clinician's assessment inside the label, which breaks this family's own premise ("an outcome checked independently"). USE-5 is better served by a sibling task than by a re-target.
- I still ask for two notes:
  - `fit_reason` should say that only 7-16 deaths a year fall in levels 3-5, where under-triage is decided.
  - The sibling task should be recorded as an open candidate, not as "low priority, not taken up".
- Agreed: log loss stays. The reason gives the 34-72% level-1/arrest share and Raita's net benefit as the source fact. Level 1 stays in the rows, and its share of the score goes in the notes.

**6. D5, no gap: concede, as a declared assumption.**
- One correction. "Any ED's own records hold them" is true of the level, the vitals and the arrival mode. It is not true of the RVC-coded reasons for visit or the chronic boxes abstracted by Census staff, which exist only in the survey.
- The cost of a gap is small (LR +1.7%, no ranking change), so the remedy stays wording: the Horizon block names the actor and quotes the cost. Lennart chooses the actor.

**7. Text and cleaning fixes: agree in full.** These are the same list as my point 6 and point 7, plus the "2016" source year.

**Where this leaves the case.** Ship after the changes both sides agree on. Three things still need Lennart's decision:
1. The chronic block, kept with the required note or dropped.
2. 2017: added, or stopped for a reason other than its death count.
3. The release-lag actor.

The ICU-or-death sibling task is a candidate to record, not a condition for shipping.

</details>
