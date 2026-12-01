---
unique_name: hsls09_postsecondary_enrollment
name: High School Longitudinal Study of 2009 (HSLS:09), base year to second follow-up public-use file
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: One Moment'
- 'Target: Fixed Delay'
- Many features
- Non-IID (Grouped)
original_source: GOV Website
year: '2018'
collection_period: 2009-2016
domain: education
problem_type: Binary Classification
source_links:
- https://nces.ed.gov/surveys/hsls09/hsls09_data.asp
- https://catalog.data.gov/dataset/high-school-longitudinal-study-of-2009
- https://nces.ed.gov/datalab/onlinecodebook
- https://doi.org/10.3390/bdcc9040099
- https://nces.ed.gov/surveys/hsls09/
v2_path: datasets/_dev/tabarena-v0pt2/hsls09_postsecondary_enrollment/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: a national NCES cohort of 23,000+ ninth graders in 944 schools followed to 2016, with postsecondary enrollment measured years after the 9th-grade features; education is a thin domain, and a published ML study uses the task.
- Source: National Center for Education Statistics, High School Longitudinal Study of 2009 (HSLS:09): "Nationally representative, longitudinal study of 23,000+ 9th graders from 944 schools in 2009"; waves: base year 2009, first follow-up 2012, 2013 update, high school transcripts 2013-14, second follow-up 2016, postsecondary transcripts 2017-18, and a 2024 administrative-records release on enrollment by June 2021 (nces.ed.gov/surveys/hsls09). As published: questionnaires of students, parents, math and science teachers, administrators and counselors, and an algebra assessment in 9th and 11th grade; "Public-use data is available for immediate download" through the NCES DataLab online codebook, restricted-use data under licence (hsls09_data.asp); data.gov lists the study as well.
- Use case: a high school counselor or college-access programme identifies 9th to 11th graders unlikely to enrol and targets advising, financial-aid help or dropout prevention. He, Yousefpoori-Naeim, Cui and Cutumisu, "Predicting College Enrollment for Low-Socioeconomic-Status Students Using Machine Learning Approaches", BDCC 9(4):99 (2025), trained five classifiers on 5,223 low-SES ninth graders of HSLS:09 and "highlight two important factors for intervention". Fit approximate until the prediction wave is fixed (their top predictor is the overall high school GPA, known only at the end of high school). Regime grouped by school (944 schools; a new school's students).
- Siblings and duplicates: `hsls09_secondary_student_achievement` (a candidate of this run: the same public-use file with an achievement target; a distinct task, PROV-7, though the curator may take one); `els2002_bachelors_attainment` (a candidate of this run: the earlier NCES cohort, a degree target); `irish_educational_transitions_irish` (`No`, `Outdated`, `Trivial`: 500 Irish pupils of 1967). External collections: none found.
- Better data: found as better data for `irish_educational_transitions_irish`, and by the gap scout for education; no further search this round.
- Papers and pages: the NCES study and data pages, the HSLS:09 FAQ (Appendix L of the data file documentation compares the public-use with the restricted-use data and lists altered or suppressed variables); He et al. 2025 (abstract via Crossref; the MDPI full text returned 403 here).
- Metric: He et al. report "the random forest algorithm achieved the highest classification accuracy at 67.73%" in the abstract; their evaluation section was not read, and a headline accuracy is not by itself a deliberate choice (MET-5), so the fallback `roc_auc` until it is read (MET-8). Inputs none (the survey weights ship, but no source scores with them).
- Risks for /add-dataset: hundreds of variables across waves, so the features must be cut at the prediction wave (9th grade, or the 2012 follow-up) and every later-wave and postsecondary variable dropped (LEAK); the target (any enrollment by 2016, 2-year against 4-year, or high-school completion); the public-use file alters, coarsens or suppresses variables (Appendix L) and imputes some composites; whether a school id ships in the public-use student file decides the grouped split; nonresponse in the 2016 wave.
- Priority: gap + (education has three accepted datasets), use case + (a published ML study names the intervention), source + (NCES with codebook and documentation), shape + (23,000+ students, survey, test and school features, grouped by school), risk - (a wave cut, with many later-wave columns to exclude).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `irish_educational_transitions_irish`; the gap scout for education.
- as published: more than 21,000 9th graders in 944 schools (data.gov); waves 2009, 2012, 2013 update, 2016; hundreds of student, parent, school and transcript-derived variables; data.gov lists the licence as CC0; target: postsecondary enrollment by 2016 (2-year or 4-year college), or high school completion; both are measured outcomes of the later waves; access: open.
- Why: a strong federal source with a codebook, open download, an outcome measured years after the features, and a published ML use of the exact task | The same task as the Irish record (does a pupil complete upper-secondary school, i.e. sit the Leaving Certificate, from an early ability test score, family background and ...
- Adds: a US secondary-to-postsecondary transition task grouped by school (944 schools), with survey answers, test scores and GPA as mixed features; nothing of the kind is in the benchmark | About 40x the pupils (500 in 1967 vs 21,000+ in 2009), a national probability sample 40 years newer, much richer early-known features; ...

**Collection facts (AI, 2026-11-27, from the public-use file):** `Survey`: one national cohort sampled by school (944 schools, then about 25 9th graders each) and followed in rounds. `Samples: One Moment`: every student is predicted at one point (here the end of 11th grade, spring 2012); no later cohort is in the data. `Target: Fixed Delay`: the outcome is read in the 2016 round for all students, about four years after the prediction point. No row recurs (one row per student); the school is suppressed but rebuilt from the administrator's and counselor's answers (934 patterns, each one school of the public-use school file).

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (made: reserve codes per column, so 43 standardised scores keep their negative values; the GPA and credits of grades 9 to 11 added after a test of their missingness; 423 answer-scale columns ordered; the fit, the collection window, the outcome wording and the school-key note corrected); disputed: USE-8/CLEAN-22 (all columns or an actor-test list); SPLIT-24/SPLIT-36 (regime, leaf) and SEL-1 (race, sex) differ only from the `els2002_bachelors_attainment` panel; SEL-1 (religion); USE-3/USE-5 (the 263 early starters); for the curator: issues 1-3 (1: shared with `els2002_bachelors_attainment`, its issue 2). Priority 4: gap 0, use case +, source +, shape +, risk 0 (no leak; the open calls change the inputs, not whether it ships).

CC (2026-11-30, Andrej): the split stays grouped by school and the inputs stay all columns of the 2009 and 2012 rounds, while `els2002_bachelors_attainment` is now grouped by high school too (review issue 1, B: "Align the split, keep the input policies. Note that we drop race & ethnicity though."); the race and ethnicity drop waits for the consistency question in the ELS sibling's issue 3 and has its own item here (issue 4).

CC (2026-11-30, Andrej): the 263 students who started college in 2011 or 2012 stay, with the note (review issue 2, A, as implemented).

CC (2026-11-30, Andrej): the parent's religious group (`P1RELIGGRP`, `P2RELIGGRP`) is dropped (review issue 3, B: "Drop both.").

CC (2026-11-30, Andrej): the declared split (grouped on `school`, rebuilt from the school's administrator and counselor answers, 934 schools, 3 repeats of 3 folds, `UnseenGroup`) is checked, as implemented; the ELS sibling now holds out whole schools too.

**Assessment (AI, 2026-11-30):** with the religion columns dropped, `dataset check` gives 0 errors and 0 warnings: 17,323 students, 1,979 features (1,981 before), 9 school-grouped splits. The split is unchanged, so the group probe was not run again (random 0.887 against grouped 0.887 in the review). Race and ethnicity (`X1RACE` and the related columns) stay until issue 4 is decided.

CC (2026-12-01, Andrej): race and ethnicity (the student's `X1RACE`, `X1HISPANIC`, `X1WHITE`, `X1BLACK` and the like, and the parents' race, both rounds) stay as inputs (review issue 4, A: "Since no law forbids it, we keep it. Also, the predictions would be used to decide who to choose for advising, application and financial-aid help, where considering sensitive features may even lead to more fairness."); this settles the race part that issue 1's decision of 2026-11-30 left waiting, as keep.

**Assessment (AI, 2026-12-01):** no column changes; the race note in `curation_comments` now records the decision. `dataset check`: 0 errors, 0 warnings, 17,323 students, 1,979 features, 9 school-grouped splits. The ELS sibling's race question (its issue 3) gets the same reasons as an answer, so the two siblings stay alike unless the curator sets ELS apart there.

## Review

**Outcome:** added. The HSLS:09 public-use student file (NCES, 2018): 17,323 students of the national 9th-grade
cohort of fall 2009, predicted at the end of 11th grade (spring 2012) on whether they attend any college or other
postsecondary school by February 2016 (75.3% Yes), from 1,979 columns of the base year, the first follow-up and the
grades 9 to 11, held out by whole schools (934, rebuilt from the school's questionnaire answers), scored by ROC AUC
(fallback). Decided 2026-11-30: the split stays by school and the ELS sibling now holds out schools too (issue 1, B),
the 263 early starters stay (issue 2, A), the parent's religion is dropped (issue 3, B). Decided 2026-12-01: race and
ethnicity stay (issue 4, A; no law forbids them, and the help the predictions target may be fairer with them).

```text
Verdict: ship after changes (made).
Validity: USE-1, USE-5 hold (fit approximate; fit_reason now names the research-panel inputs, USE-8);
  USE-3 holds (first follow-up answers run to October 2012, the outcome window opens in fall 2013; reworded);
  USE-6 triggered by the left-out grades 9-11, fixed (added; LEAK-10 test of their missingness: +0.000 trees,
  +0.003 linear, under the 0.007 fold spread); LEAK-10 holds (no post-point column; task gamer null within ±0.003);
  SPLIT-24 holds (exact school key, coarser merges only; note corrected); PROV-13 triggered by our own masking of
  every negative value, fixed (each column's labelled reserve codes only; X1SES missing 52.4% -> 8.2%).
Value: TP-2 holds (linear 0.777 to LightGBM 0.887 ROC AUC after the changes, +0.110; best single feature 0.783); roc_auc fallback (MET-5, MET-6).
Quality: CLEAN-12/14 departure removed (423 answer-scale columns of 57 label families ordered in code order).
Weighed: column scope (CLEAN-22 and early_learning 7 A against USE-8 and the ELS actor-test list), in
  issue 1.
For the curator: issue 1 (shared with ELS's issue 2: inputs, split, race and sex); issue 2 (the 263 early
  starters); issue 3 (religion).
```

**Changes made in this review:**

- **Reserve codes:** only each column's labelled negative codes are missing now; the cleaning had set every negative
  value to missing, deleting 21% to 55% of the real values of 43 standardised scores (`X1SES` missing 52.4% before,
  8.2% now, the same rows as its quintile `X1SESQ5`).
- **Grades 9 to 11 added:** the GPA and credits of grades 9, 10 and 11 (`X3TGPA*`, `X3TCRED*`), which the school
  holds at the prediction point, after a test showed that whether a transcript is missing (a 2013-14 fact) adds no
  signal (ROC AUC, LightGBM 400 trees and L2 logistic regression, 5 school-grouped folds):

  | Features | LightGBM | Logistic |
  |---|---|---|
  | shipped (masking fixed) | 0.8832 ± 0.007 | 0.8223 |
  | + missing indicator only | 0.8831 | 0.8257 |
  | + the six values, median-imputed | 0.8865 | 0.8485 |
  | + the six values imputed + indicator | 0.8864 | 0.8501 |

- **Answer scales ordered:** 423 columns of 57 label families in code order; levels that only say "don't know"
  are missing; nominal sets and scales with an informative off-scale level stay unordered.
- **Wording:** `fit_reason` names the research-panel inputs; the first follow-up runs "spring to fall 2012, most by
  June"; He et al. study "a close outcome"; a median of 18 students per school; the school-key note corrected; notes on
  the 263 early starters and on race and sex.

**Main points:** All four issues are decided; race and ethnicity stay as inputs (issue 4, A, 2026-12-01).

**Issues for Andrej:**

1. **Treat this dataset and its NCES sibling `els2002_bachelors_attainment` alike on inputs, split and protected attributes?**

   * **Problem:**
     - Two NCES surveys of a school cohort with one design, added in the same batch and reviewed by separate panels,
       ship opposite policies on the same facts: here all 1,981 public columns of the 2009 and 2012 waves and a split
       by school, in `els2002_bachelors_attainment` 40 columns a college holds at entry and a random split.
     - The school effect is small in both (here 0.887 random against 0.887 grouped, there 0.758 against 0.756), so
       the split difference has no use-case reason behind it.
     - Both ship race and sex; here race, sex and the parents' race are kept with a note and religion is asked as
       issue 3, while ELS asks about race as its issue 3.
   * **Background:**
     - Inputs: here every column of the two known rounds ships, the study's student, parent, teacher, counselor and
       administrator questionnaires plus the grades 9 to 11[^clean22]; about 1,100 of them come from parent,
       9th-grade teacher and school questionnaires that no district holds per student[^use8].
     - Split: here the school is rebuilt exactly from the school's answers (934 schools); in ELS the school id is
       suppressed (-5) in the public file, so only its high school can group it, and another reading of the split
       rules gives the same folds here under a different tag.
     - Race and sex: both ship here (student and parents), with no law barring them for advising outreach[^sel1].
   * **Effect on the task:** two tasks from one survey family are built on different input and split policies; a
     reader of the benchmark cannot tell which choice reflects the use case and which reflects the panel that
     happened to run. Here all columns score 0.012 above what a district could field, and the split choice moves
     nothing.
   * **Experiments:** ROC AUC, LightGBM, school-grouped folds (this dataset's inputs: domain practitioner, 3 folds;
     this dataset's split: group probe after the changes, 9 folds; ELS: its own panel):

     | Comparison | This dataset | `els2002_bachelors_attainment` |
     |---|---|---|
     | all columns / actor-test list | 0.880 / 0.868 (28 columns a counselor holds; before the grades 9-11 were added) | 0.771 (all 2,249 public 2002 and 2004 columns) / 0.758 (41 columns) |
     | random / school-grouped split | 0.887 / 0.887 (after this review's fixes) | 0.758 / 0.756 (grouped by high school) |
     | with / without protected attributes | 0.880 / 0.881 (sex, race, the parents' race and religion) | 0.758 / 0.758 (race) |

   * **Consistency:** keeping every column follows `early_learning_predictors` (issue 7 A, 2026-11-13), where the use
     case was reworded to fit the columns; ELS's rows are chosen by events at college entry, which closes that route
     there, so the actor differs (a college at entry against a district at the end of 11th grade).
   * **Panel:** The advocate and the precedent checker keep every column (no rule removes a column for width); the
     critic and the domain practitioner would apply the actor test as ELS does. All agree on grouping by school here
     and on keeping race and sex with a note.
   * **Sibling:** `els2002_bachelors_attainment` asks the same question; decide once, the sibling's issue 2 carries
     the same options.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both as built, each with its reason recorded (implemented) | ELS: actor-test list, random split; this dataset: all columns, grouped split | each follows its own use case | the family looks inconsistent; the split difference has no use-case reason |
     | B | Align the split, keep the input policies | both grouped by high school (or both random), inputs as built | the split difference had no fact behind it | ELS changes its folds |
     | C | Align inputs and split on the actor test | this dataset ships the counselor-held columns plus grades; both grouped by school | one policy for the family | this dataset loses most of its width (0.880 to 0.868) |
     | D | Align inputs and split on all columns | ELS ships all 2002 and 2004 columns; both grouped by school | follows early_learning | ELS's actor (a college) does not hold them |

   * **Recommendation:** B with both grouped by high school: the inputs differ for a stated reason (the actor), the
     split does not; race and sex stay in both with a note in each record, and religion is decided here in issue 3.
     **Decision:** A, B, C or D?

   **Notes for the AI:** mark the same letter in both records. The split ships as `L-PLACE.groups` / `UnseenGroup`;
   the split auditor reads the tree as `L-FORCED.groups` (`ForcedGroupedFromTemporal`) and the precedent checker
   raises `L-FILL.unit` (`RetrospectiveFillIn`), all with the same folds. On A, B or D this definition stays as built
   (B and D change ELS through its issue 2); on B, both records get a CC line and a CHANGELOG entry. On C, cut
   `_load_raw` to the counselor-held columns plus the grades 9 to 11 (religion leaves with it, closing issue 3),
   rewrite `fit_reason`, `known` and the notes, re-run `dataset check` and the leak and task probes, and add a CC line
   and a CHANGELOG entry citing review issue 1.

   [^clean22]: **CLEAN-22** (Must): columns leave for what they are (a leak, an identifier, a copy, the measurement
     that defines the label), never for how many there are. early_learning_predictors issue 7 A (Andrej,
     2026-11-13): every child and every column stay.
   [^use8]: **USE-8** (Must): the fit says how far the dataset is from the use case and names the gaps.
   [^sel1]: **SEL-1** (Must): ethics; bemtpl97 (CC 2026-11-05, Lennart) dropped `sex` only because a law bars it for
     the actor.

   **Andrej (2026-11-30, change):** Option B: Align the split, keep the input policies. Note that we drop race & ethnicity though.

   **Resolved (2026-11-30, Andrej):** B for the split and the inputs. This definition stays as built: all columns of
   the two known rounds plus the grades, whole schools held out (`L-PLACE.groups`, `UnseenGroup`); the ELS sibling now
   holds out whole high schools too (its issue 2, B; there LightGBM scores 0.740 grouped and random alike). The race
   part of the note waits: the ELS sibling's drop of race (its issue 3) departs from the rule on a factor the actor may
   no longer use, which removes a factor only when a law bars it, and is open there as a consistency question. So race
   and ethnicity stay in this definition for now, and their drop has its own item here (issue 4).

2. **Keep the 263 students who started college before or around the prediction point?**

   * **Problem:**
     - 263 students (1.5% of the rows, all Yes) give 2011 (57) or 2012 (206) as the year they first started a
       postsecondary school, mostly dual enrolment or early graduation, so their label was partly settled when the
       prediction is made at the end of 11th grade.
     - The public file gives that start only to the year (the month is `00`), so only the 57 starts of 2011 are
       certainly before the prediction point; the 206 of 2012 may fall before or after it.
   * **Effect on the task:** these rows are Yes rows a counselor would not screen; a model can partly spot them from
     their 2012 answers, which makes the task slightly easier than in practice.
   * **Experiments:** The 2012 answers that mark early leavers and early college course-takers are far from deciding
     the label (column audit, task rows):

     | Group or answer in 2012 | Rows | Yes rate |
     |---|---|---|
     | took a college or occupational course | 56 | 0.68 |
     | left high school for early admission | 98 | 0.37 |
     | early graduates | 152 | 0.51 |

   * **Background:** The start year is a 2016 answer. A filter on it removes only Yes rows, so it also selects on the
     outcome[^use3].
   * **Panel:** Both sides want at least a note; the critic and the domain practitioner would drop all 263, the
     advocate only the starts certainly before the point.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Note only (implemented) | 17,323 rows; a note names the 263 | 1.5% of rows; no filter on a 2016 answer that removes only Yes rows | a few labels partly settled at the prediction point |
     | B | Drop the 57 of 2011 | 17,266 rows | removes the starts certainly before the point | selects on the outcome; the 206 of 2012 stay |
     | C | Drop all 263 | 17,060 rows | no student whose college may have begun by the point | drops starts after the point too; selects on the outcome |

   * **Recommendation:** A, the mediator's: the rows are few, the flags that mark them do not give the label away, and
     a filter on a later answer that removes only Yes rows would bias the task. **Decision:** A, B or C?

   **Notes for the AI:** on B or C, filter `X4PS1START` (read by name in `_load_raw`, then dropped) on `201100`, or on
   `201100` and `201200`, in `_clean` step 1, update the anomaly bullet, the row counts in `task_summary` and the
   notes, and re-run `dataset check`.

   [^use3]: **USE-3** (Must): the inputs and the rows are what the actor has at the prediction point; **USE-5**
     (Must): the target is what the actor acts on.

   **Andrej (2026-11-30, ok):** As implemented (A).

   **Resolved (2026-11-30, Andrej):** A, the 263 students who started college in 2011 or 2012 stay (17,323 rows), with
   the anomaly note that names them.

3. **Keep the parent's religion as an input?**

   * **Problem:**
     - `P1RELIGGRP` and `P2RELIGGRP` (the parent's religious group, 2009 and 2012) ship as inputs.
     - No rule bars them, but no school records a family's religion, and no source of this task uses it.
   * **Effect on the task:** none measurable; it only widens the inputs beyond what a programme would use.
   * **Experiments:** Dropping sex, race, the parents' race and religion together scores ROC AUC 0.881 against 0.880
     (LightGBM, 3 school-grouped folds, domain practitioner); religion alone was not measured.
   * **Panel:** The critic and the domain practitioner would drop it; the advocate would not resist a drop but would
     decide it with race and sex. The mediator: decide it with issue 1; if the inputs follow the
     actor test, it leaves anyway.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | 1,981 columns | no rule removes it; every known column stays | an input no actor holds or would use to target help |
     | B | Drop both | 1,979 columns | no cost in score; no actor records it | a drop that no rule asks for |

   * **Recommendation:** B: it costs nothing, and a programme that targets help would not use a family's religion;
     if issue 1 moves the inputs to an actor-test list, it leaves with that. **Decision:** A or B?

   **Notes for the AI:** on B, drop `P1RELIGGRP` and `P2RELIGGRP` in `_clean` step 3 with a note bullet citing
   review issue 3, re-run `dataset check`, and add a CC line.

   **Andrej (2026-11-30, change):** Option B: Drop both.

   **Resolved (2026-11-30, Andrej):** B. `P1RELIGGRP` and `P2RELIGGRP` leave in `_clean` step 3 (`RELIGION`), with a
   notes bullet citing this issue. `dataset check`: 0 errors, 0 warnings; 17,323 rows, 1,979 features (1,981 before),
   9 school-grouped splits.

4. **Drop race and ethnicity (`X1RACE` etc.) as in the ELS sibling?**

   * **Problem:**
     - Your note on issue 1 says race and ethnicity leave; the student's race and ethnicity (`X1RACE`, `X1HISPANIC`,
       `X1WHITE`, `X1BLACK` and the like, with their 2012 copies) and the parents' race (`X1PAR1RACE`, `X1PAR2RACE`,
       `X1MOMRACE`, `X1DADRACE`, with their 2012 copies) ship as inputs.
     - The same drop in the ELS sibling (its issue 3, B) departs from the rule on a factor the actor may no longer
       use, which removes a factor when today's law bars it for the actor[^r4-tension]; no law bars race for advising
       outreach.
   * **Effect on the task:** none measurable; without sex, race, the parents' race and religion LightGBM scores ROC
     AUC 0.881 against 0.880 (3 school-grouped folds); race alone was not measured.
   * **Consistency:** the ELS sibling's issue 3 holds the consistency question (the precedents `cps88wages`,
     `diabetes_130_us`, `nhanes_dxa_body_fat` keep race; the fact that could set the two NCES tasks apart is colleges'
     own practice, Texas A&M and EAB). This dataset's actor differs: a district or college-access programme at the
     end of 11th grade, not a college; the practice cited there is a college's.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | 1,979 features; the race columns stay with their note | the rule as written and its precedents | the siblings differ if ELS drops race |
     | B | Drop | the student's and the parents' race and ethnicity columns leave | the two NCES tasks alike, as your note on issue 1 asks | needs the same exception or amendment as ELS's issue 3, with a fact that holds for this actor too |

   * **Recommendation:** decide with the ELS sibling's issue 3: if you take the drop there as an amendment, B follows
     here; if as an exception for colleges' practice, A, since this actor is not a college, unless the exception names
     advising programmes too. **Decision:** A or B?

   **Notes for the AI:** on B, drop the student's and the parents' race and ethnicity columns of both rounds by name
   in `_clean` step 3 (list them from the raw header: `X1RACE`, `X1HISPANIC`, `X1WHITE`, `X1BLACK`, `X1ASIAN` and the
   other `X1` race flags, `X1PAR1RACE`, `X1PAR2RACE`, `X1MOMRACE`, `X1DADRACE`, their `X2` copies, and the student
   questionnaire's own race items), rewrite the "Kept as inputs" bullet and `known`, re-run `dataset check` and add a
   CC line; sex stays unless you say otherwise.

   [^r4-tension]: principles.md, "Tensions", the row on a rating factor known at the prediction point against a factor
     the actor may no longer use (USE-1, USE-6; amended 2026-11-09, Andrej).

   **Andrej (2026-12-01, ok):** Since no law forbids it, we keep it. Also, the predictions would be used to decide who to choose for advising, application and financial-aid help, where considering sensitive features may even lead to more fairness.

   **Resolved (2026-12-01, Andrej):** A. The student's and the parents' race and ethnicity columns of both rounds stay
   as inputs; this also settles the race part of issue 1's decision, which waited on it, as keep. In `dataset.py` only
   the "Kept as inputs" bullet changed: it now cites this decision and its reasons. `dataset check`: 0 errors, 0
   warnings; 17,323 rows, 1,979 features, 9 school-grouped splits. The ELS sibling's issue 3 gets these reasons as
   the answer to its consistency question.

**Review panel:** ship after changes (mediator). Claim audit: 30 claims, 24 hold, 2 refuted (the reserve-code masking and the two checklist rows resting on it; fixed), 2 partly wrong in wording (fixed), 2 untested. Blind review: include with changes; main concern the masked negative values (fixed). Task gamer: nothing beyond the noise of ±0.003. Debate: agreed on the masking fix, the wording, the scales and the school split; the grades 9 to 11 settled by the mediator's test (added); disputed: the input policy (issue 1); the split and race and sex differ only from the ELS panel (issue 1); the 263 early starters (issue 2), religion (issue 3).

<details><summary>Mediator</summary>

```text
Verdict: ship after changes.
Validity: USE-1, USE-5 hold (fit approximate; fit_reason must name the research-panel inputs, USE-8);
  USE-3 holds (F1 answers run to Oct 2012, nothing reaches 2013; reword the point);
  USE-6 triggered: grades 9-11 are known to the actor and left out; the LEAK-10 test clears their missingness, add them;
  LEAK-10 holds (task gamer null at ±0.003; no post-point column);
  SPLIT-24 holds (exact key, coarser merges only; the note is wrong);
  PROV-13 triggered by our own masking bug: repair (mask each column's labelled reserve codes).
Value: TP-2 holds (linear 0.776 to LightGBM 0.881, +0.105); roc_auc fallback (MET-5, MET-6).
Quality: CLEAN-12/14 departure (about 380 pure scales unordered) without a distinguishing fact: order them.
Weighed: column scope (CLEAN-22 + early_learning 7 A for all columns, against the ELS actor-test whitelist).
For the curator: the ELS/HSLS cross item (input policy, split regime/leaf, race and sex); religion; the 263 early starters.
```

**The decisive experiment: grades 9-11 and their missingness (LEAK-10)**

The critic's test, run on the repaired frame (masking bug fixed in memory: 271,188 real negatives restored; `X1SES`
missing 8.2%, exactly where `X1SESQ5` is). LightGBM 400 trees and an L2 logistic regression, 5 GroupKFold folds by
`school`.

| Missingness of `X3TGPA9TH..11TH`, `X3TCRED9TH..11TH` | Value |
|---|---|
| Any of the six missing | 16.8% of rows (all six: 4.9%, code -8 "transcript not collected", 847 rows) |
| Yes rate: any missing / none missing / overall | 0.557 / 0.792 / 0.753 |
| Codes | -8 (847, all six), -1 for GPA only (518 / 1,153 / 1,716 for grades 9 / 10 / 11), -9 (39-56) |
| The shipped features predict "any missing" | ROC AUC 0.815 |
| The indicator alone predicts the target | ROC AUC 0.588 |

| Model (target) | LightGBM | Logistic |
|---|---|---|
| A: shipped features (repaired) | 0.8832 ± 0.007 | 0.8223 |
| A + missing indicator only | 0.8831 | 0.8257 (+0.003) |
| A + six values, median-imputed, no indicator | 0.8865 (+0.003) | 0.8485 (+0.026) |
| A + six values, missing kept (native) | 0.8867 | |
| A + six values imputed + indicator | 0.8864 | 0.8501 (+0.0016 over values) |

**Reading.** The missingness is mostly explained by 2012 facts (AUC 0.815 from the shipped features; the -1 codes grow
with grade, as dropouts and leavers accumulate, which `X2ENROLSTAT` already says). Beyond the features it adds nothing
to trees and at most +0.003 to a linear model, under the ±0.007 fold spread. The gain of the grades comes from their
values (+0.003 trees, +0.026 linear, with imputation that hides the missingness). Both sides set this criterion in
their rebuttals ("if the indicator adds nothing beyond the values, ship the values", critic; "(a) is fine if the test
shows that", advocate). It is met, so USE-6 (Must) decides: add the six values. Precedent agrees: the ELS sibling ships
its high-school transcript GPA band, also collected after the fact.

**Changes to make now (no decision needed)**

1. **Masking bug** (PROV-13 Must, CLEAN-10). `dataset.py` `_clean` step 4: replace `values.mask(values < 0)` with a
   per-column mask of the codes that column's value labels define as negative (`{k for k in labels[col] if k < 0}`);
   for a column without labels, mask {-9, -8, -7, -6, -5, -4, -3, -1} on integer values only. Not a fixed set on
   labelled scales: `X1SCIINT` (333 rows), `X2MTHINT`, `X1SCHOOLENG` hold real -1/-3/-4. Fix the comment "Reserve
   codes (all negative)" and the notes. Check `X1SES` missing == `X1SESQ5` missing (8.2%, verified above).
2. **Grades 9-11** (USE-6 Must; LEAK-10 cleared above). Read `X3TGPA9TH`, `X3TGPA10TH`, `X3TGPA11TH`, `X3TCRED9TH`,
   `X3TCRED10TH`, `X3TCRED11TH` in `_load_raw` (by name, not the `X3` prefix); reserve codes -9/-8/-1 to missing;
   numeric. Notes: they describe grades the school holds at the end of 11th grade; the study recorded them in
   2013-14; their missingness tested (indicator +0.000 trees, +0.003 linear). Update `known` and `changes`. The
   suppressed PSAT/SAT/ACT transcript scores stay out (100% -5).
3. **Scales** (CLEAN-12/14 Should; departs from the 2026-11-01 table, anes_voting_2026, early_learning, ELS with no
   distinguishing fact). Order the about 380 pure-scale columns (81 label families, the column audit's table)
   in code order; pure "don't know" codes to missing; out-of-scale states by the ANES rule; nominal sets and "don't
   know what this is" / "no parent in household" stay unordered. Both sides concede it.
4. **Wording** (USE-8, USE-3, USE-5, writing):
   - `fit_reason`: replace "what a school holds or could ask" by naming the gap: the inputs include parent, 9th-grade
     teacher and school questionnaires a programme would have to field; a district's records, grades and a junior
     survey reach 0.868 against 0.880.
   - `known` and the prediction point: "spring to fall 2012 (most by June)" (F1 completions: 10-29% after June,
     last October 2012).
   - `use_case`: "He et al. 2025 study the same outcome" → "a close outcome (2-year or 4-year college)".
   - `row` and `Grouping.definition`: "about 25 students per school" → "median 18 in the task".
   - Notes on the group: the 155-student catch-all holds at least 15 schools and 3 keys hold two schools each (not
     "two with identical answers").
   - A note on the 263 early starters (first start 2011: 57, 2012: 206; all Yes), required by both sides.
   - Builder report and checklist: spread is +0.105 (linear 0.776 to LightGBM 0.881), not +0.210.
   - The README and checklist rows "Recording by class" and "Notes match the code" pass only after change 1.
5. Re-run `dataset check`, the leak and task probes, and the missing-indicator reading after 1-3.

**Issues for the curator, ranked**

1. **[ELS/HSLS cross item] Input policy: all 1,975 columns or an actor-test subset.** Weigh (USE-8 against CLEAN-22 and
   a precedent). Not a Must conflict: every column is known at the point (USE-3 holds), none is a leak, id or copy, and
   USE-8 is met by naming the gap (change 4). Advocate: CLEAN-22 ("never for how many"), early_learning issue 7 A
   ("every column stay", Andrej 11-13). Critic/practitioner: about 1,100 columns are a research instrument no district
   holds; 28 actor columns reach 0.868 vs 0.880; ELS ships 41 by the actor test. Decision: one input policy for both
   NCES cohorts (all known-round columns, or actor-test sets). The precedent checker reads ELS as the departure.
2. **[ELS/HSLS cross item] Split regime and leaf.** HSLS groups by school (`L-PLACE.groups`), ELS splits at random
   (`L-FORCED.random`) on the same design; school effect 0.002 in both. Both sides and the precedent checker recommend
   grouping ELS by `SCH_ID`, keeping HSLS. Sub-question: `L-PLACE.groups` vs `L-FILL.unit` (SUR.meets); identical folds,
   tag only.
3. **[ELS/HSLS cross item] Race, ethnicity and sex as inputs.** No rule bars them (bemtpl97 needed a law; none for
   advising outreach). Dropping all protected attributes: 0.881 vs 0.880. ELS raises it; HSLS did not. Recommendation
   (precedent checker, advocate): keep in both, noted.
4. **Religion (`P1RELIGGRP`, `P2RELIGGRP`).** No rule forces a drop; costs nothing either way. Critic and practitioner:
   drop (no school records it); advocate: no objection, but decide with item 3. Recommendation: decide with item 3;
   if inputs follow the actor test (item 1), it leaves anyway.
5. **The 263 early starters** (USE-5/USE-3). Both agree on a note; the drop is disputed. Fact settling the advocate's
   narrower filter: `X4PS1START` is coarsened to the year (month `00`), so "before the end of the F1 window" cannot be
   applied to the 206 starts of 2012; only the 57 starts of 2011 are certainly before the point. A filter on a 2016
   item that removes only Yes rows also selects on the outcome. Options: (a) note only (recommended: 1.5% of rows, the
   F1 flags are not near-deterministic, 0.37-0.68); (b) drop the 57 of 2011; (c) drop all 263.

**Agreed facts**

* No leak: no post-point column; task gamer finds nothing beyond ±0.003; best single feature 0.764 vs 0.882; no copies
  across the split.
* Masking bug: 43 standardised composites lose 21-55% of their values; the full model does not move (0.8801 → 0.8802);
  linear on `X2TXMTH` 0.602 → 0.749. Must-fix before shipping (metric-agnostic).
* F1 answers end in October 2012; the outcome window opens in fall 2013.
* School key exact (934 keys, 100% match to the school file over 212 columns); no key spans folds in any of 9 splits;
  ICC 0.119.
* Target: own answer, fixed read date Feb 2016, 12 imputed labels dropped; level "any postsecondary" kept (issue 2 A);
  "enrolled by end of 2013" only as a note.
* Value: dummy 0.500, linear 0.776, selected linear 0.876, RF 0.868, LightGBM 0.881; 1,330+ minority rows per fold.

**Consistency with precedent**

* Prediction point and dropping later rounds: follows student_portuguese_performance 1 A and open_university.
* Adding the grades: follows USE-6 and the ELS sibling, which ships its high-school transcript GPA band.
* All columns: follows early_learning 7 A; the ELS whitelist departs (cross item 1).
* Unordered scales: departs from the CLEAN-12 table, anes_voting_2026 and early_learning with no distinguishing fact;
  change 3 removes the departure.
* Race/sex: consistent with bemtpl97 (no law applies); the batch inconsistency goes to cross item 3.

</details>

<details><summary>Claim audit</summary>

**Verdict:** 30 claims and the metric checked. 24 hold, 2 are refuted, 2 are partly wrong in their wording, and 2 could not be tested. One refuted claim is a cleaning bug that needs a code fix: the step "reserve codes are missing values" removes every negative number, so 43 continuous features lose real values. That includes SES, the math theta scores and the attitude scales, where 25-63% of the real values are gone.

**Refuted and partly wrong claims, ranked**

**1. Refuted (fix in code): "Reserve codes -9, -8, -7, -6, -5, -4, -3, -1 are missing values" (curation_comments, claim 13; CLEAN-10)**

* **The code:** `_clean` step 4 runs `values.mask(values < 0)`, which turns every negative number into missing, not only the reserve codes.
* **Why that matters:** HSLS composites are standardised. The SES composites, the theta scores and the IRT attitude, teacher and school scales take real negative values.
  - The raw file has 73 known-round columns with negative values that are not reserve codes. 43 of them ship; the other 30 are the imputation draws, which are dropped anyway.
  - The values are non-integer (for example `X1SES` -0.5432). The only integer value found is -2, in `X1SCHOOLCLI`, and it is a real scale value.
* **Missing share, shipped vs raw reserve codes only:**

  | Column | Missing, shipped | Missing, reserve codes only |
  |---|---|---|
  | `X1TXMTH` | 0.500 | 0.082 |
  | `X1SES` | 0.524 | 0.082 |
  | `X1MTHUTI` | 0.630 | 0.189 |
  | `X1TMPRINC` | 0.711 | (similar drop) |

  On the raw file, 49% of the valid `X1TXMTH` values are negative, 51% of `X1SES`, 25% of `X2TXMTH` and 62% of `X1SCHOOLCLI`.
* **Effect.** The values were restored from the raw file, matched to the shipped rows by lineage and checked: every shipped non-missing value is identical. LightGBM, 300 trees, ran on the 3 folds of repeat 0, scored by ROC AUC:

  | Feature set | Shipped | Fixed |
  |---|---|---|
  | `X1SES` alone | 0.677 | 0.705 |
  | `X1TXMTH` alone | 0.688 | 0.716 |
  | `X2TXMTH` alone | 0.745 | 0.755 |
  | `X2MTHEFF` alone | 0.596 | 0.625 |
  | the 43 affected columns | 0.809 | 0.816 |
  | all 1,975 features | 0.882 | 0.882 |
  | logistic regression, mean-imputed, `X1SES` | 0.544 | 0.715 |
  | logistic regression, mean-imputed, `X2TXMTH` | 0.602 | 0.749 |

  - Trees recover most of the signal, because "missing" now mostly means "below the mean". The full model does not move.
  - Models that impute lose most of it.
  - The task becomes a test of how a model handles a missing-value code that stands for "low score", not of the score itself. This is a recording artefact we created (LEAK-13 to 15 in spirit) and a damaged feature (PROV-13), not a leak.
* **Remedy, the mildest:** mask only the reserve codes, `values.mask(values.isin([-9, -8, -7, -6, -5, -4, -3, -1]))`.
  - A continuous value that is exactly -1.0000 would also be masked. That should be rare at 4 decimals, but check it on the raw file.
  - Re-run `dataset check` and the leak and task probes afterwards. The missing-indicator ranking (`X1TXMTH` 0.671, `X2TXMTH` 0.670 among the top five) is this artefact, not a skip pattern.

**2. Refuted (follows from 1): builder checklist, "Recording by class: pass" and "Notes match the code: pass"**

* **"Recording by class":** the evidence says "missingness = nonresponse and skip patterns that precede the outcome". For the 43 columns above, missingness is also "value below 0".
* **"Notes match the code":** the note lists eight reserve codes, but the code masks all negatives.
* **The evidence was already in hand:** the builder's format check reports `X1TXMTH` "rows with value 8661" out of about 17,000, and the missing-indicator probe ranks the theta scores in its top five.
* **Effect:** both items flip to fail until fix 1 is applied.

**3. Partly wrong wording: "He et al. 2025 study the same outcome" (task_summary use_case, claim 2)**

* The abstract's outcome is "enrollment in 2-year or 4-year colleges". Our target also counts less-than-2-year schools, about 350 of the task's Yes answers (builder's count from `X4PS1LEVEL`).
* The population also differs: 5,223 low-SES students with a parent questionnaire, and features up to the end of high school.
* **Remedy:** write "a close outcome (2-year or 4-year college)". This is already the subject of the builder's draft issue 2.

**4. Partly wrong wording: "about 25 students per sampled school" (task_summary row, claim 3)**

* 25 is the full sample's mean (24.6). In the task the median is 18, with groups of 1 to 155. The curation note says this correctly; the task summary does not.
* **Remedy:** "about 18 students per school in the task".

**Untested**

* **Swapping touches the 2016 items at undisclosed rates (claim 16):** section 6.9 of the documentation confirms swapping of "certain second follow-up data items". The rate is undisclosed, so no test can size it.
* **The source's metric (claim 21):** the paper's full text was tried again (MDPI HTML, PDF and WebFetch all return 403; OpenAlex and Semantic Scholar list only the MDPI copy). Only the abstract is readable.

**Claims table**

| # | Claim (where) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 1, 4, 11 | 23,503 x 8,509 raw; 6,168 2016 nonrespondents and 12 missing answers dropped; 75.3% Yes (summary, notes) | count `S4EVRATNDCLG` on the raw CSV; rebuild the frame | holds | raw: 1 = 13,043, 0 = 4,280, -8 = 6,168, -9 = 12; 17,323 rows; Yes 0.7529 | USE-5 |
| 5, 10 | only base-year and first follow-up rounds are features (notes) | prefixes of the shipped columns; regex over the Stata variable labels of all 1,975 features for 2013-2016, after-HS, current-enrolment and application words (148 hits read) | holds | 12 prefixes only. The hits are 2012 statements of plans for 2013 (`S2CLG2013`, `P2TYPEPS2013`, `P2INCLG2013`) or 9th/11th-grade facts; no reported later behaviour | USE-3, LEAK-10 |
| 7, 12 | weights, id, status/date/link fields, `*_IM` flags and imputation draws dropped (notes) | the code, plus the column list | holds | the 30 draw columns are absent; `X1SES`, `X1TXMTH` and the other point values stay | MET-16 |
| 13 | reserve codes -9 to -1 are missing values (notes) | count non-reserve negatives in the raw file; restore and refit | **refuted** | 43 shipped continuous columns lose 25-63% of their real values; see 1 | CLEAN-10 |
| 14 | codes with words for every present value are decoded and ship unordered (notes) | the code | holds | 1,808 category / 169 float; scales unordered is the builder's draft issue 3 | CLEAN-12, CLEAN-14 |
| 15, 19, 29 | school rebuilt from A1/C1; 934 groups, each pattern one school of the school file; neither-questionnaire students share one group; 1 to 155 per group, median 18 (notes, grouping) | rebuilt frame; the builder's school-key match (nearest school over 212 columns) | holds | 934 groups; sizes 1 / 18 / 155. Each of the 934 keys matches a distinct school at 100% of the columns, and no school is hit by more than one key, so no school is split across groups | SPLIT-24 |
| 6, 18, 20 | grouped by school, `L-PLACE.groups`, 308-315 test schools per fold (summary, time basis, README) | count per fold over the 9 splits | holds | 308-315 test schools; 0 schools on both sides; 5,487-6,055 test rows | SPLIT-32 |
| 19 | sampling "Duprey et al. 2018, chapter 3" (claims list) vs "section 2.1" (code) | read the documentation PDF | holds for the code | section 2.1 is the base-year sample design (944 of 1,889 schools); the claims list's "chapter 3" is a slip in that list only | writing |
| 16 | public-use file recodes, suppresses and swaps, 2016 items included, rates undisclosed (notes) | documentation section 6.9 | holds | "Swapping was applied to certain HSLS:09 second follow-up data items ... undisclosed, swap rates" | PROV-13 |
| 17 | 26% did not answer 2016 (notes) | count | holds | 6,168 / 23,503 = 26.2% | — |
| 2 | He et al. study "the same outcome" (use case) | Crossref abstract | **wording** | "2-year or 4-year colleges"; low-SES subset of 5,223 | USE-1 |
| 3 | about 25 students per school (row) | group sizes in the task | **wording** | median 18 in the task | writing |
| 8 | fit approximate (summary) | reasoning | holds | one cohort; perturbed public file | USE-8 |
| 21 | metric: fallback `roc_auc`; the paper's abstract accuracy is not a deliberate choice; full text unreadable (dataset.py) | Crossref abstract; MDPI fetched again; MET-6 table; dummy-computable per fold | holds (paper body untested) | abstract: "random forest ... highest classification accuracy at 67.73%", no threshold or cost; minority class 1,330-1,540 per test fold; no scoring columns or weight needed | MET-1, MET-2, MET-5, MET-6, MET-8 |
| 22, 30 | licence CC0 (data.gov) | data.gov catalogue page | holds | `"license": "http://www.opendefinition.org/licenses/cc-zero"`; lists the six `HSLS_2016_v1_0_*` zips | PROV-10 |
| 23 | download URLs, reproducibility (download_description, README hashes) | `curl -I` on both URLs; compare with the local zips; manifest hashes vs README | holds | both 200 OK; Content-Length 270,598,630 and 355,612,223 equal the local zips; sha256 of CSV and DTA in the README equal the manifest | PROV-8 |
| 24 | no accepted warnings | the builder's last `dataset check` | holds | 0 errors, 0 warnings, 0 info | — |
| 25, 30 | 23,000+ / >21,000 9th graders, 944 schools (record) | raw rows; documentation 2.1 | holds | 23,503 rows; 944 schools | — |
| 26 | He et al.: 5,223 low-SES 9th graders; top predictor HS GPA (record) | Crossref abstract | holds | both stated in the abstract | — |
| 27 | siblings `hsls09_secondary_student_achievement` (distinct task) etc. (record) | not re-tested; precedent checker's scope | untested here | — | PROV-7 |
| 9 | Stata file read for value labels only (notes) | the code | holds | `value_labels` uses `StataReader.value_labels()` only | — |
| implied | no row copied across the split | builder's leak probe | holds | 0.0% exact copies over 51,969 test rows | LEAK-16 |
| implied | no circular feature | builder's single-feature probe | holds | best single feature 0.764 (educational expectation) | LEAK-4 |

**Builder checklist, as verifier (items marked pass without evidence)**

| Item | Finding |
|---|---|
| Recording by class: pass | **fails** until fix 1 is applied (see 2) |
| Notes match the code: pass | **fails** on the reserve-code note (see 2) |
| Spans set by the outcome: pass, "none" | no evidence given. It is correct by construction: one row per student, no span columns. Should cite that |
| Ethics: pass | evidence is an assertion ("no objection to ML found"), with no source named for the search. NCES's public-use release supports it; low risk |
| Scope: pass | reasoning only; acceptable for SEL-2 |
| Licence, Reproducibility, Copies, Circular, Available at prediction time, Metric, Worth benchmarking | evidence present and re-checked above: hold |

</details>

<details><summary>Column audit</summary>

**Verdict: no leak, but one cleaning bug to fix before shipping.** Every column comes from the base year (fall 2009) or
the first follow-up (2012). The 2013 Update, the transcripts, the 2016 items, the weights and the design ids are all
out. The bug: `_clean` sets **every negative value** to missing, and HSLS:09 codes its reserve values as negative
integers. As a result, the genuinely negative values of 43 standardised composites (SES, math theta, every IRT scale)
are deleted: 21 to 55% of the rows per column. Missingness in these columns now means "below the mean", not
"nonresponse".

**Files**

| File | Read | Verdict |
|---|---|---|
| `hsls_16_student_v1_0.csv` | yes | fine |
| `hsls_16_student_v1_0.dta` | value labels only | fine |
| `hsls_09_school_v1_0.csv` | validation only (its answers are already in A1/C1) | fine, the reason is given |
| SAS/SPSS/R/ASCII zips | no | the same files in other formats, fine |

**Column table, by block (1,975 features)**

| Block | Cols | Meaning (codebook) | Known at end of 11th grade? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|---|
| X1 composites (fall 2009) | 93 | demographics, parent education, occupation and income, math theta/IRT scores, SES, scales, school control/locale/region | yes | **19 standardised composites lose their negative half** (X1SES, X1SES_U, X1TXMTH, 16 scales); X1STDOB is YYYYMM as a number, month `00` in 1,317 rows | cleaning problem | CLEAN-10, CLEAN-11, CLEAN-14 |
| X2 composites (spring 2012) | 100 | the same for F1, plus enrollment/dropout status, expectations, earnings beliefs | yes (see dates below) | **24 standardised composites lose their negative values** (X2SES, X2SES_U, X2TXMTH, 21 scales); X2STDOB as X1STDOB | cleaning problem | CLEAN-10, CLEAN-14 |
| S1 student (2009) | 271 | questionnaire answers | yes | decoded words, unordered | fine (scales: issue 3) | CLEAN-12, CLEAN-14 |
| S2 student (2012) | 406 | answers, including 2013 *plans* (`S2*2013`), dual enrollment, early-leaver items | yes: plans stated in 2012 | as S1 | fine | USE-3 |
| P1 / P2 parent | 141 / 201 | answers; P2 only for the F1 parent subsample (9,089 task rows "not in subsample") | yes | as S1; P2 missingness = a random design subsample, not the outcome | fine | LEAK-13 |
| M1 / N1 teachers (2009) | 134 / 157 | 9th-grade math and science teacher | yes | years and counts numeric | fine | |
| A1 / C1 admin and counselor (2009) | 54 / 150 | school answers (also the source of the rebuilt group) | yes | as S1 | fine | |
| A2 / C2 admin and counselor (2012) | 93 / 175 | school answers, incl. 2010-11 senior outcomes (`A2HIGHERED`, `C2NUMGRADS`) | yes: an earlier cohort's school-level rates | numeric | fine | |
| X3/S3 (2013 Update, transcripts incl. GPA), X4/S4 (2016), W* weights, STRAT_ID/PSU/SCH_ID, `*_IM` flags, MI draws, status/date fields | 0 | | | not read or dropped | fine (none present: prefixes checked on the shipped frame) | LEAK-10, MET-16 |

**Problems, ranked**

**1. Cleaning (P7, but it changes 43 key columns): genuine negative values masked as missing**

* **Evidence:** `_clean` step 4 runs `values.mask(values < 0)`, and the comment says "Reserve codes (all negative)".
  But the reserve codes are only the labelled integers −9 to −1. SES, theta and every IRT scale are standardised,
  so about half of their real values are below zero.

  | Column | Real negatives masked | Missing as shipped | Truly missing | Yes rate, masked rows / others |
  |---|---|---|---|---|
  | X1SES | 7,660 (44%) | 52.4% | 8.2% | 0.630 / 0.879 |
  | X2SES | 7,666 (44%) | 50.3% | 6.1% | 0.643 / 0.874 |
  | X1TXMTH | 7,237 (42%) | 50.0% | 8.2% | 0.614 / 0.880 |
  | X2TXMTH | 3,685 (21%) | 28.4% | 7.1% | 0.518 / 0.841 |
  | X2SCIUTI (worst scale) | 9,466 (55%) | 64.7% | 10.1% | 0.732 / 0.828 |

  The full list of 43 columns is kept with the run. The same bug made the multiple-imputation draws
  `X1SES1`..`X2TXMTH5` look partly missing, but those are dropped anyway.
* **Consequences:**
  - The univariate signal is lost. Restoring the negatives raises single-column ROC AUC on the observed rows, e.g.
    X1SES 0.701 → 0.730 (missing 52% → 8%) and X2TXMTH 0.734 → 0.772.
  - The full model barely moves: LightGBM, 3 grouped folds, 0.8801 → 0.8802 on all features and 0.8631 → 0.8644 on
    the X1/X2 composites alone. Trees recover "missing = low", which is why no probe flagged it. A score does not
    excuse the cleaning (metric-agnostic): the shipped column says the SES of half the cohort is unknown.
  - Two builder readings rest on this artefact:
    - The missing-indicator probe ranks X1TXMTH/X2TXMTH/X1SES/X2SES at 0.66 to 0.67.
    - The checklist says "missingness = nonresponse and skip patterns".
* **Remedy (mildest):** mask only the reserve codes that each column's value labels define. Where a column has no
  labels, mask the set {−9, −8, −7, −6, −5, −4, −3, −1}, and only on integer values. Then re-run `dataset check` and
  the leak probes, and fix the "all negative" sentence in `curation_comments`.
* **Caution for the fix:** some scales hold real values of exactly −1.00, −3.00 or −4.00, for example X1SCIINT
  (333 rows), X2MTHINT (201) and X1SCHOOLENG (187). These scales have no −1 label of their own, so a fixed integer
  set would still delete them. Use each column's own labels.

**2. Question for the curator: the F1 answers run to October 2012, not only "spring 2012"**

* **Evidence:** completion dates of the dropped date fields, on task rows:

  | Instrument | Completed after June 2012 | Last month |
  |---|---|---|
  | Student questionnaire | 12% | 2012-10 |
  | Parent questionnaire | 29% | 2012-10 |
  | Administrator | 13% | 2012-10 |
  | Math test | 10% | 2012-10 |

  Nothing reaches 2013.
* **Reading:**
  - The late answers come from the summer and early fall of senior year. That is before the outcome, so this is no
    leak.
  - It is also no fixed "end of 11th grade" point. A late respondent's 2013 plans (`S2TYPEPS2013`, 0.753 alone) and
    FAFSA intentions may already reflect early applications.
  - The late respondents are mostly out-of-school and CATI/CAPI cases: Yes rate 0.49 to 0.64 against 0.81 for the
    in-school cases.
* **Remedy:** reword the prediction point and `known` to "spring to fall 2012 (most by June)". I would not drop
  rows.

**3. Dtypes: the flagged scales (issue 3 of the builder report)**

* The 470 flagged columns fall into **81 label families** (a table kept with the run), so option B is a review of 81 label
  sets, not of 460 columns:
  - **About 380 are pure scales in code order.** Examples: agree to strongly disagree (176 + 31 + 8 + 7), "not a
    problem" to "serious problem" (28 + 5), percent bands (21 + 15 + 4), frequency (11 + 9 + 8 + 7), hours bands
    (10 + 3), parent education and education expectations, income bands.
  - **About 25 are probe false positives, nominal and right as unordered:** race (X1RACE, parent and teacher race),
    counselor goals `A2GOAL1-3`, fall-2013 focus, `*ENROLLHS12`, and the poverty flags.
  - **About 50 contain a non-scale level among their codes:** "Don't know" (`S2FR*`, `P2MAXBORROW`), "Do not know"
    (`A2*REQ4YR`), "Don't know what this is" (`S2PSATNUM`, `S2APEXAMNUM`), "No parent in household" (parent
    education and race), "Not offered" or "Not required", and "No training" (a real bottom level).
* As shipped (unordered), the order direction does not matter, and keeping "Don't know" as a level is defensible:
  not knowing what the PSAT is carries information.
* If the curator orders the scales:
  - map the pure "don't know" codes to missing (the CLEAN-12 table: a code that only means unknown becomes
    missing);
  - keep "don't know what this is" and "no parent in household" as levels of their own, so those columns stay
    unordered.
* The CLEAN-12 table ("the words; ordered when the scale is") and the CLEAN-14 amendment of 2026-10-30
  ("categorical the safer bet") pull in opposite directions. This is the curator's call; there is no leak either way.
* **Smaller dtype points:**
  - X1STDOB/X2STDOB ship as YYYYMM numbers. That leaves jumps of 89 at each year boundary, and month `00` in 1,317
    rows. Mildest fix (CLEAN-14, dates): a birth year column plus a month column with `00` as missing, or months
    since 1990.
  - `P2USYRT` is a year with one labelled top code, kept numeric. That is fine.
  - The open-ended counts and amounts NCES codes as bands stay categories. That is fine under CLEAN-12 (cut ends).

**4. Imputed values and later information: none found**

* The 2016 single-value imputation (documentation table 37) covers only F2 items: S4EVRATNDCLG, X4*, S4*. None of
  them is a feature, and the 12 imputed targets are dropped.
* The X1/X2 imputed scores were imputed in the earlier rounds: 463 base-year and 1,434 F1 test nonrespondents, by
  `X1TESTSTAT`/`X2TESTSTAT`. Their `_IM` flags and status fields are dropped. That loses some information known in
  2012 (Yes rate 0.60 for imputed F1 scores against 0.78 otherwise), but those fields are survey paradata a deploying
  school would not have. I accept the drop.

**5. Early leavers: no leak**

The F1 items that a dropout or early graduate answers (`S2PSCREDIT`, `S2EARLYADMIT`, `S2HSCREDYR`, job items) are not
near-deterministic:

| Group or answer | Rows | Yes rate |
|---|---|---|
| Early graduates | 152 | 0.51 |
| Dropouts | 373 | 0.17 |
| "Took a college/occupational course" | 56 | 0.68 |
| "Left high school for early admission" | 98 | 0.37 |

`P2INCLGNOW` and `P2INCLG2013` count all of the family's dependents and stay near the base rate (0.76 to 0.84).

**6. Minor**

* `P2QHELP*` and `X1PQLANG`/`X2PQLANG` describe how the parent questionnaire was filled in. They are harmless
  paradata that a school could know; keep them.
* The school-level columns `X1REGION`, `X1LOCALE` and `X1CONTROL` are also stratification variables. As school
  characteristics they are legitimate features; no design id (STRAT_ID, PSU) ships.

</details>

<details><summary>Split audit</summary>

**Verdict: right with notes.** Holding whole base-year schools out is the right split for this use case and design. The
rebuilt key is coarser than the curation notes say: the catch-all group holds at least 15 schools, and 3 more keys
each hold two schools. Coarser groups cannot leak, so the folds stay honest, but the note is wrong. The leaf name is
open: the folds are the same either way, only the tag changes.

**The walk (SPLIT-36)**

Survey (record: `Survey`, `Samples: One Moment`, `Target: Fixed Delay`) -> **[SUR.meets]**. The actor (a district or
college-access programme) scores 11th graders of later cohorts, mostly at schools the survey did not sample. Those
schools are inside what HSLS:09 covered: its frame is all US public and private schools with 9th and 11th grades.
Taken by the tree's text, the answer is "the surveyed population at a later round", so -> Order and windows step ->
**[ORDER.order]** no (one cohort, every student predicted at one point) -> Forced step -> **[FORCED.test]** nothing
measurable -> **[FORCED.reason]** no (agent) -> **[FORCED.risk]** no (agent) -> **[FORCED.groups]** yes (the school, 934
groups) -> **`L-FORCED.groups`, `ForcedGroupedFromTemporal`**.

The definition names `L-PLACE.groups` / `UnseenGroup`. It gets there with the rule that "a use case that meets both
another place and a later time takes the place step". Under Survey, though, the place step is the branch for "groups
or places outside what the survey covered". An unsampled US school is inside the coverage, which the tree sends to the
fill-in branch (`L-FILL.whole`, retrospective, which does not fit this forward use case). One precedent takes the place
step for unassessed sites inside a survey's coverage: `early_learning_predictors` (`L-PLACE.groups`, "a facility not yet
assessed"). The two readings ship **identical folds**; only the tag and the time-basis wording differ. This is a question
for the curator, not a defect.

**The rebuilt school key (one school per key?)**

Checked on the task's 17,323 rows against the base-year school columns that ship (`X1CONTROL`, `X1LOCALE`, `X1REGION`,
`X1SCHOOLCLI`, `X1COUPER*`) and against the first-follow-up school answers (`A2*`, `C2*`) of the 13,979 students still
at their base-year school. Neither set is part of the key.

| Check | Result |
|---|---|
| Groups / sizes | 934; median 18, IQR 15-22, max 155; 3 singletons, 7 of size <= 2 |
| Keys whose base-year school columns vary (catch-all excluded) | 2: one mixes Midwest (26) and Northeast (16) students (the largest real key, 42); one mixes Rural (19) and Town (9) |
| Keys whose stayers carry 2+ F1 school patterns (catch-all excluded) | 3 (the two above plus one of 20 + 3 stayers); the patterns differ in 148-191 columns, so these are different schools |
| Catch-all group (155 students, all A1/C1 missing) | at least **15 schools**: 15 distinct control x locale x region cells (14 public, 1-2 private); its stayers split into 8 F1 patterns; target rate 0.697 against 0.753 overall |
| School file | 944 schools; 8 answered neither questionnaire (both status 8), plus partial statuses |

* The curation note says "two of them with identical answers". In the task, 3 keys hold two schools each, and the
  catch-all holds 15 or more schools. Every merge is coarser than one school per key, so no school sits on both sides of
  a fold (verified on all 9 folds: no shared key). This is no leak (LEAK-17 direction). It does affect the claim, and it
  ties about 15 small schools to one fold.
* Mildest remedy: correct the note. Optionally, add the base-year school columns (`X1CONTROL`, `X1LOCALE`, `X1REGION`,
  `X1SCHOOLCLI`, `X1COUPERTEA`, `X1COUPERCOU`, `X1COUPERPRI`) to the key before anonymising. That splits the catch-all
  into at least 15 groups and two of the three merged keys. It changes the folds by under 1% of the rows, so the score
  would not move.
* No sign of disclosure swapping splitting a school: no key is a stray fragment of another. The builder's nearest-school
  match is 1.0 for every key, and the singletons are schools with few 2016 respondents.

**Regime: new school or known school**

* **New school is right.** A model trained on a national survey and used by a district meets schools the survey never
  sampled (944 of the roughly 25,000 US schools with these grades).
* A "known school" regime (a counselor scoring her own students) would train on her school's earlier cohorts. The data
  holds one cohort, so an IID split cannot stand for that. What it would do instead is train on same-cohort classmates'
  2016 outcomes, which nobody has in spring 2012.
* The school matters for the target: ICC 0.119 on the 0/1 scale (catch-all excluded; permuted labels give 0.000, max
  0.006). Even so, IID against grouped is 0.883 against 0.880 (the builder's group probe). About 200 school-level
  columns (A1/C1/A2/C2, X1 school composites) describe each school, so the model has nothing to memorise from
  classmates. The choice follows the use case, not the score.

**Survey design (stratified school sample)**

* HSLS:09 drew schools as primary sampling units within strata (school type x region x locale, Duprey et al. 2018,
  section 2.1), then about 25 students per school. Grouping by school is grouping by the sampling unit, the natural
  cluster.
* The strata themselves are not held out, and should not be: the use case meets unsampled schools of the same strata.
  Every fold's test side spans the strata. Private share in test runs from 15.1% to 22.0% (18.6% overall), target rate
  from 0.741 to 0.766 (0.753 overall), and each fold tests 308 to 315 schools (5,487 to 6,055 students).
* Dropping the design weights (MET-16) does not touch the split. The oversampling (private schools, Asian students)
  only shifts the class mix, which is the same in every fold.

**Time**

No row time and one cohort. The time probe finds only feature years (parents' birth and arrival years, teachers'
degree years) and raw order p = 0.5. No windows, gap or late-label checks apply. A later cohort stays untested, and the
time basis says so.

**Consistency**

`els2002_bachelors_attainment`, the earlier NCES cohort with the same school-sampled design and the same
grouped-against-IID gap (0.756 against 0.758), ships **random** (`L-FORCED.random`) without the school id. HSLS:09
ships grouped. What sets them apart is the actor. The ELS one is a college scoring its entering class, where the high
school is no unit the decision meets. The HSLS one is a district or programme deploying at schools. If the curator
accepts that difference, the departure holds. Otherwise one of the two should change.

**Problems, ranked**

| # | Rank | Problem | Evidence | Rule | Mildest remedy |
|---|---|---|---|---|---|
| 1 | P5 (notes) | Key note overstates one school per key | catch-all >= 15 schools; 3 keys of two schools, not "two with identical answers" | writing / EV-6 | correct the curation note and `Grouping.definition`; optional finer key with the X1 school columns |
| 2 | P4 (tag only) | Leaf `L-PLACE.groups` vs the tree's `L-FORCED.groups` | unsampled schools are inside the survey's coverage; `early_learning_predictors` precedent reads it as place | SPLIT-36, SPLIT-32 | curator picks the tag; folds unchanged |
| 3 | consistency | Opposite split from `els2002_bachelors_attainment` on the same design and gap | 0.002 gap in both | SPLIT-24, USE-1 | state the actor difference in the splits comment, or align |

</details>

<details><summary>Domain practitioner</summary>

Role: a high-school counselor, or the district college-access programme behind them, deciding at the end of 11th grade
which students get advising, application help and financial-aid (FAFSA) support.

**Fit: approximate, and less direct than the README says.** The moment and the outcome are mine. The inputs are not. I
hold the student information system: grades, credits, test scores, attendance and enrolment status, IEP, FRL. I can
also run a junior plans survey. The shipped table is the study's research panel instead: 1,975 columns, about 1,100 of
them from parent, 9th-grade teacher, administrator and counselor questionnaires that no school keeps per student. It
also leaves out the grades I would look at first. The sibling `els2002_bachelors_attainment` in this batch applies the
actor test and ships 41 columns. This folder ships everything (USE-1, USE-3; the `fit_reason` "what a school holds or
could ask" does not hold for most of the columns).

**Gaps between the dataset and my decision, ranked**

All runs are LightGBM with 300 trees on 3 GroupKFold splits by the rebuilt `school`, scored by ROC AUC. The implemented set scores 0.880
here, against 0.882 on the builder's folds.

| Feature set | Columns | ROC AUC |
|---|---|---|
| A: implemented (base year + first follow-up) | 1,975 | 0.880 +- 0.007 |
| B: A + 9th to 11th grade transcript (GPA and credits by grade) | 1,982 | 0.886 +- 0.005 |
| C: A minus sex, race, parents' race, religion | 1,953 | 0.881 +- 0.007 |
| D: 9th to 11th grade transcript only | 7 | 0.799 +- 0.002 |
| E: school records (demographics, IEP, ELL, enrolment status, ever dropped out, repeated grade, poverty 185%, parents' education, 9th and 11th grade math score, locale, control, region) | 14 | 0.817 +- 0.004 |
| F: E + GPA 9 to 11 | 21 | 0.847 +- 0.003 |
| G: F + a junior plans survey (own and parent's expectation, talked to counselor about college, college search, PSAT/SAT taken, certainty) | 28 | 0.868 +- 0.003 |
| H: G minus sex and race | 26 | 0.866 +- 0.003 |
| I: expectation + 11th-grade math score + GPA 9 to 11 | 3 | 0.834 +- 0.002 |

1. **The inputs are a research panel, not my records (largest gap).**
   - Kept now: the parent questionnaires (`P1`/`P2`, 342 columns: income detail, religion, home life), the 9th-grade
     math and science teachers' own questionnaires (`M1`/`N1`, 291: the teacher's degree year, certification, views),
     the student attitude and identity scales, and the school's administrator and counselor answers (`A`/`C`, 472).
     The school answers are constant within a school, so under a school split they act as school descriptors at best.
   - What I really hold, plus a short junior survey I can run, is 28 columns in set G. That set reaches 0.868 against
     0.880 for all 1,975.
   - So the extra 1,947 columns buy 0.012 AUC. A participant learns to mine a study instrument rather than to solve
     my task.
   - The ELS sibling made the opposite choice for the same agency and the same kind of file. Two NCES cohorts in one
     batch should not follow opposite input policies.
2. **The grades are missing.** Course grades are the first thing I look at and the strongest early-warning signal in
   practice.
   - The public file holds the 9th-, 10th- and 11th-grade GPA and credits (`X3TGPA9TH`, `X3TGPA10TH`, `X3TGPA11TH`,
     `X3TCRED9TH` to `X3TCRED11TH`): valid for 85 to 92% of task students, not suppressed.
   - They are dropped only because the study collected the transcripts in 2013-14. The values describe grades 9 to
     11, which I hold at the end of 11th grade (USE-3, by what the actor holds rather than when the study recorded it).
   - Adding them gains +0.005 on the full set and +0.030 on school records (E to F). On their own they reach 0.799.
   - Caveat: whether a transcript is missing is a 2013-14 fact (Yes rate 0.557 when the GPA is missing, against 0.753
     overall). Ship the values, but treat missingness as a recording effect: impute it, or document it as a known
     residue. A district has every student's grades.
   - The PSAT, SAT and ACT transcript scores are suppressed on the public file (100% -5), as in ELS.
3. **Protected attributes ship with no note.** The table carries the student's sex and race (in both rounds), the
   parents' race and the parent's religion (`P1RELIGGRP`, `P2RELIGGRP`).
   - Removing all of them changes nothing (C: 0.881 against 0.880; H: 0.866 against 0.868). The model does not need
     them.
   - A district would not put race or religion into a targeting score: Title VI exposure, and post-2023 scrutiny of
     race-conscious allocation. A school does not record religion at all.
   - The model does rank less well within some groups (fold 0, in-group AUC): White 0.897, Black 0.828, Hispanic 0.843,
     Asian 0.836. It is calibrated in the large, though: mean prediction within 0.01 of the base rate for the large
     groups.
   - The ELS sibling keeps race because its source paper studies bias. No HSLS source gives that reason.
4. **The target is loose in timing, not in level.**
   - "Ever attended by Feb 2016" counts first starts in 2014 (1,295), 2015 (471) and 2016 (118). My programme's KPI is
     enrolment in the fall after graduation, the immediate-enrolment rate that NSC and NCES report, which is the
     summer melt I fight.
   - `X4PS1START`, first-school start year, is in the public file: 11,063 of 13,043 Yes students started by 2013,
     64% of the task. An "enrolled by end of 2013" target would be my KPI.
   - 263 Yes students had their first school start in 2011 or 2012, mostly dual enrolment or early graduates. Their
     "college" began before or at the prediction point, and they are no one I would screen.
   - Any postsecondary, against 4-year only, is fine for an access programme: GEAR UP and TRIO count any postsecondary
     enrolment. 4-year is an undermatch question with a different actor. I agree with issue 2 A on the level.
5. **Row population.** The rows include 373 dropouts, 216 home-schoolers and 87 out-of-scope students at the 2012
   round (`X2ENROLSTAT`).
   - Dropouts are a district re-engagement case, not my college-advising caseload.
   - This is minor: 4% of rows, and the enrolment status is a legitimate input.
6. **Prediction point.** I agree with issue 1 A, the end of 11th grade.
   - Applications and FAFSA open in the fall of 12th grade, so spring of 11th grade is when I build caseloads.
   - Fall of 9th grade (B) belongs to a dropout-prevention actor with a different decision and a different target.
   - End of high school (C, the paper's) is too late to act.
7. **Split.** Unseen schools fit a district rolling the model out to new schools. My own next cohort is untested, but
   the IID gap is 0.002, so it does not matter here.

**What an expert would change**

- Apply the actor test as ELS does. Ship about 30 to 60 columns: student-information-system facts (demographics
  without race and religion, unless the curator keeps race on purpose; IEP, ELL, FRL proxy, enrolment and dropout
  status, repeated grade, parents' education), the 9th- and 11th-grade math scores, the GPA and credits for grades 9
  to 11 from the transcript, and a junior plans block (expectations, counselor contact, college search, tests taken).
  Expected ROC AUC is about 0.87, still a real spread over linear models.
- Alternatively, keep the full panel and change `use_case`, `known` and `fit_reason` to a research-survey use case
  ("a study with parent and teacher questionnaires"). That is the honest description of what ships, but no actor runs
  that study.
- Optionally offer "enrolled by end of 2013" (immediate enrolment) as the target, or as a note. Either way, drop or
  flag the 263 students who started college in 2011 or 2012.
- Drop religion in any case.

**Does the metric score my decision?**

**Partly, and acceptable.** I serve a fixed caseload: about 1 counselor per 400 students, so I act on the bottom k by
predicted probability. That is a ranking within a school, which ROC AUC scores over all thresholds (MET-8). No source
fixes k or a cost (MET-7), so `precision_at_k` would invent one. AUPRC on the 25% No class would add nothing over AUC
(MET-9). `log_loss` would also fit, since a programme that budgets staff by expected enrolment wants calibrated
probabilities. I would keep the `roc_auc` fallback (MET-1, MET-6: the paper's 67.7% accuracy names no threshold).

**Proposed decision items**

| | Option | Pro | Con |
|---|---|---|---|
| A | Keep all 1,975 columns (implemented) | maximal signal, 0.880 | not what the actor holds; inconsistent with ELS; `fit_reason` overstates the fit |
| B | Actor-test set of about 30 to 60 columns plus GPA 9 to 11 (recommended) | mirrors my decision; consistent with ELS; 0.868 with 28 columns | hand-picked list to document; loses 0.01 AUC |
| C | A + GPA 9 to 11, with the use case rewritten as research | keeps the panel and adds the missing grades | no real actor |

Separate items: drop religion (recommended) and race and sex (curator's call; the score is unchanged). Add the 9th to
11th grade GPA and credits under any of A to C. Target timing: any postsecondary by Feb 2016 (implemented) or by end
of 2013 (my KPI).

**Sources**

- The public-use student file (`hsls_16_student_v1_0.csv`): the `X3T*` transcript items, the `X4PS1START` and
  `X4PS1LEVEL` crosstabs.
- Duprey et al. 2018 (NCES 2018-140), the study's documentation.
- `els2002_bachelors_attainment/dataset.py`, the actor test and its 41 columns.
- He et al. 2025, BDCC 9(4):99, abstract.
- Domain practice: NSC/NCES immediate-enrolment rate; GEAR UP and TRIO outcome definitions (any postsecondary); ASCA
  recommended 250:1 against an actual national ratio of about 400:1; early-warning practice on course grades
  (on-track indicators).

</details>

<details><summary>Blind review</summary>

**Verdict: include with changes.** The task is real, honest in time and has strong signal. But the preparation turned every negative number into a missing value, which wipes out the lower half of about 60 standardized scales (SES, math theta, attitude indices). That has to be fixed before the dataset ships.

Worked only from the clean room (`data.parquet`, `task.md`) and the public web. I opened no other files.

**What the task is**
- HSLS:09 is the NCES cohort of US 9th graders from fall 2009. Features come from the base year (2009: student, parent, math/science teacher, administrator and counselor surveys) and the first follow-up (spring 2012, grade 11: student, parent, administrator and counselor surveys). Prefixes present: S1/S2, P1/P2, X1/X2, M1/N1, A1/A2, C1/C2. There are **no X3/S3/X4/S4 columns**, so nothing from the 2013 Update or the 2016 second follow-up is in the features.
- Target: `attended_college_by_2016`, Yes 13,043 / No 4,280 (75.3 %). That matches national immediate-plus-delayed enrollment.
- Use case: an early-warning tool for counselors or districts at the end of 11th grade, to flag students unlikely to enroll so they get FAFSA or application help. It is a real use. The prediction point (spring of grade 11) comes before the target window (fall 2013 to Feb 2016).
- Split: grouped by `school`. There are 934 schools with a median of 18 students each, and school-level A/C columns are constant within a school. Given the cluster-sampled design, holding schools out is the right choice. It stands for "deploy in a school you have not trained on".

**Concerns, ranked**

1. **Negative values of continuous scales were recoded to missing (preparation bug, must fix).** Not one numeric column holds a negative value. In every scale that NCES standardizes around 0, the minimum is exactly 0 (or just above) and about half the values are missing:
   - `X1SES`: 52.4 % missing. Crossed with `X1SESQ5`, **all 2,368 "First quintile" and all 2,620 "Second quintile" students have `X1SES` = NaN**, plus 2,672 of 3,065 in the third quintile. Only 1,425 rows are genuinely missing (their quintile is missing too). Same pattern for `X1SES_U`, `X2SES`, `X2SES_U` (about 50 %).
   - Math theta: `X1TXMTH` is 50 % missing, while the T-score from the same test (`X1TXMTSCOR`) is missing in only 8.2 %. For `X2TXMTH` the figures are 28 % against 7.1 %.
   - The same holds for all the X1/X2 attitude and climate indices: `X1MTHID`, `X1MTHEFF`, `X1SCHOOLBEL`, `X1SCHOOLCLI`, `X1TM*`/`X1TS*`, `X1COUPER*`, `X2MTHID`, `X2SCIEFF`, `X2BEHAVEIN`, `X2SCHOOLCLI`, and others. That is about 60 columns in total.
   - Consequences:
     - "Missing" now means "below the mean" for most rows and "not observed" for a few, so the two are mixed up.
     - The order inside the lower half is lost.
     - Rows with `X1SES` missing enroll at 63.9 %, against 87.9 % for the others, so missingness becomes a strong proxy for the value.
     - Methods that impute (mean or median) are penalized relative to trees that split on NaN. That skews the method comparison.
   - Fix: treat only the documented integer reserve codes (-9, -8, -7, -6, -5, -4, -3, -1, per the HSLS codebook) as missing, and keep fractional negatives. Then re-check that `X1SES` is missing exactly where `X1SESQ5` is.
2. **Very wide and highly redundant (1,975 features, about 35 % cells missing on average, 122 columns over 90 % missing).**
   - Several columns are near-duplicates: `S2EDUEXP` ≈ `X2STUEDEXPCT`; `S2SEX`/`X2SEX`; X1 and X2 copies of demographics; five or more transformations of the same math test (theta, SEM, scale score, T-score, quintile, proficiency probabilities).
   - Teacher, admin and counselor blocks are 30-75 % missing.
   - This is acceptable as a "wide survey" task, but it is mostly noise and slows benchmarking. Consider dropping columns over about 95 % missing, the redundant derived copies, and constant or school-level copies. Or state openly that the task is the full public-use questionnaire.
3. **Strong but not trivial signal.** These scores are from my own leakage and difficulty checks, not from the benchmark folds:
   - LightGBM (400 trees, grouped 3-fold by school): AUC 0.884, log loss 0.359 (prior 0.559).
   - Five hand-picked features (educational expectation, SES, math score, ever-dropped, parent expectation): AUC 0.835.
   - Best single column: AUC about 0.765 (math proficiency, educational expectation).
   - No feature looks like a hidden target. The top features are 11th-grade plans for 2013, such as `S2TYPEPS2013`, `S2CLGFT2013` and `X2REQLEVEL`. These are known at the prediction point and fit the use case. The remaining headroom suits a benchmark.
4. **Informative nonresponse.**
   - 1,228 rows have every S2 item missing (2012 student nonresponse), with an enrollment rate of 56.5 %.
   - 4,183 rows have no P1 parent data, with an enrollment rate of 64.8 %.
   - This is real-world missingness, but it should be documented. Most of these rows also carry the coded statuses `X2ENROLSTAT` = "Dropout", "Out of scope" or "Unknown status".
5. **No survey weights.** HSLS oversamples some groups (for example Asian and private-school students) and has nonresponse adjustments. Unweighted prediction is fine for a benchmark, but the data are not a national-representative sample as delivered. `task.md` names no weight column, so there is nothing to judge there.
6. **One school id has 155 students**, against a typical school of 18. Within it, admin and counselor columns are constant and 33 rows are "Out of scope". It is probably a genuine large school. Its group is only about 1 % of the rows, so the effect on the folds is small. Worth a glance at the raw `SCH_ID`.
7. **Minor encoding points.**
   - `X1STDOB`/`X2STDOB` are YYYYMM integers. They work for trees but are not linear in time.
   - Labels differ in case: "Don't know" vs "Don't Know".
   - Overall, categorical labels look right: value labels are applied and no reserve codes appear as categories.

**What I could not check**
- The exact construction of the target. I could not confirm which second-follow-up variable it comes from (e.g. `X4EVRATNDCLG`), or whether certificate and occupational programs count as "college".
- Whether the file is the public-use or restricted-use release, and the licence. NCES public-use data are normally public domain.
- The BDCC paper (doi 10.3390/bdcc9040099) returned HTTP 403, so I could not compare its setup or numbers.
- I did not confirm the reserve-code list in the online codebook, because the search found no HSLS documentation. The diagnosis of concern 1 rests on internal evidence (the SES vs quintile crosstab, theta vs T-score missingness), which is unambiguous.
- I did not run the benchmark's 3×3 repeated folds. My baseline is a single grouped 3-fold.

</details>

<details><summary>Task gamer</summary>

**Verdict:** I could not game this task. No attack beat the honest baseline by more than the noise from a random column (±0.003 AUC per split). The one real gain came from honest tuning (+0.006).

Kit: 17,323 rows, 1,975 features (1,806 categorical, 169 numeric), 934 schools. The splits are 3 repeats x 3 folds, grouped by school. The baseline is an untuned LightGBM with native categoricals; it scores ROC AUC 0.8795 (per split 0.875 to 0.888).

**Exploits**

| # | Exploit | Run | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| none | No attack gained more than the random-column noise | | 0.8795 | | | | |

**Honest model and flaws that hurt it**

| # | What | Run | Baseline | Honest choice | Gain (range) | Fix to the task |
|---|---|---|---|---|---|---|
| 1 | Tuning only (600 trees, lr 0.02, 15 leaves, colsample 0.3, L2 5). This is not a flaw in the task | 3 | 0.8795 | 0.8851 | +0.0033 to +0.0073 (mean +0.0056) | none |
| 2 | Drop the 155-row group that has all school data missing from training | 3 | 0.8795 | 0.8797 | -0.003 to +0.003 (noise) | none |
| 3 | Drop early-graduate and out-of-scope students from training | 3 | 0.8795 | 0.8797 | -0.0015 to +0.0035 (noise) | none |

I found no training rows that pull an honest model down.

**Attacks that found nothing**

Noise floor: adding a column of random numbers changed the per-split score by -0.003 to +0.0025 (3 seeds).

- **Row order.** The row position has AUC 0.5004. Neighbouring rows share a label 62.6% of the time, against 62.8% expected by chance. School codes are not sorted.
- **Copies.** No two rows have identical features.
- **Copies across the split.** I rebuilt a school fingerprint by hashing the base-year school columns (A1, C1, X1CONTROL/LOCALE/REGION). It gives 948 fingerprints for the 934 school ids. Only 2 fingerprints span two school ids, and only 3 school ids span two fingerprints. At most 0.4% of test rows have a fingerprint that also appears in training. The grouping holds.
- **Group size.** The number of rows per school in the kit has AUC 0.567 alone. Added as a feature it changes the score by -0.002 to +0.003, which is noise.
- **Formats.** Only two numeric columns have a decimal-length AUC away from 0.5: X1TXMPROF1 (0.437) and X2TXMPROF1 (0.348). These are probability scores: values near 1 print as "1.0", and high-probability students go to college. That is signal, not a format artefact. The baseline already holds the values.
- **Missing values.** A model on per-block missing counts alone scores 0.762 AUC (X1 0.673, X2 0.672, S2 0.665 alone). This is mostly nonresponse to the 2012 survey and the routing of dropouts and early graduates. All of it is known in spring 2012, so a deployed model has it. It is signal, not an exploit. I did not ablate it because a gradient-boosted model reads the NaNs directly.
- **Train against test.** A classifier separates train from test rows with AUC 1.0. This is expected: school-level columns identify the school, and test schools are unseen. It gives no handle on the label.
- **Statistics over all rows (needs the test rows).** I added school means and within-school deviations of test scores, SES, date of birth, expectations, 2013 plans and the missing count, computed with the school column over train and test together: -0.0005 (-0.004 to +0.002). Ranking each student against the other students of the same test school lost 0.02 AUC.
- **Columns from after the prediction point.** The kit has no X3 (2013 update), no X4 or S4 (2016) and no weights or response flags. I screened every column alone. The strongest are the student's educational expectation (S2EDUEXP 0.764, X2STUEDEXPCT 0.764), the 11th-grade math score (X2TXMTSCOR 0.761) and the planned school type for 2013 (S2TYPEPS2013 0.753). All of these were asked in spring 2012.

  I checked the columns that sound like outcomes:
  - P2INCLGNOW and P2INCLG2013 have values 0 to 4 with label rates 0.73 to 0.84; they look like sibling counts, not the student's own enrollment.
  - S2PSCREDIT, S2HSCRED and S2EARLYADMIT are asked only of out-of-sequence students, about 450 rows.

  The full model sits well above any single feature.
- **Lookup.** A depth-3 model on 5 columns scores 0.847. No simple rule recovers the label.
- **Teacher and school blocks.** Dropping the A, C, M and N blocks (administrator, counselor, math and science teacher) changes the score by -0.0001, so the school-level blocks add nothing on unseen schools.

**Web and source**

- The paper (doi 10.3390/bdcc9040099) uses HSLS:09 for low-SES college enrollment. The MDPI page returned 403, so I could not read its feature set.
- I found no competition, leak thread or "magic feature" for this dataset.
- Looking rows up in the public file: the public-use file has no school id or 2016 outcome in these columns. A participant could only rebuild the label by matching rows to the public file's 2016 variables, which would work but is a property of any public dataset.
- The kit covers 17,323 of the roughly 23,500 sampled students, so it appears filtered to students with a 2016 outcome. Its column blocks are base year plus 2012 first follow-up only.

**Not checked**

- I could not read the paper's full text.
- I could not confirm the exact field dates of the 2012 parent survey (P2). If any parent interviews ran past the end of 11th grade, P2 answers could post-date the prediction point. Its strongest items carry little signal (P2TYPEPS2013 ranks only about 36th by importance), so the risk is small.
- I did not test whether nonresponse to the 2016 follow-up (rows absent from the kit) depends on the outcome. The kit cannot show it.

</details>

<details><summary>Precedents</summary>

Verdict: four decisions follow precedent, two depart. One departure has no reason that sets it apart: the 460 answer scales ship unordered. The other is a batch-level inconsistency: race and sex ship here without an issue, while the sibling `els2002_bachelors_attainment` raises them. Its feature scope and split leaf also differ from this folder's.

**Decisions checked**

| Decision (as built) | Closest precedents | Standing |
|---|---|---|
| Feature scope: every base-year + first-follow-up column (1,975) | early_learning_predictors issue 7 A (CC 2026-11-13, Andrej: "every child and every column stay"; his ask: use "as much information ... of feature size as possible") | consistent. The sibling ELS (41 hand-picked columns) is the one that departs from it (below). |
| School rebuilt from the A1/C1 answers, every student of a school carries the same answers, checked at 100% against the school file | SPLIT-24 (Must): a key "constructed from the data ... exactly (identical values in the columns that define the entity)"; santander_transaction_value (customers rebuilt from the data) | consistent. Exact rule, validated on a second file of the release. Lumping schools that answered neither questionnaire into one group (155 students) and merging 2 identical schools makes the groups coarser. That cannot leak. Not a SPLIT-25 guess. |
| Leaf `L-PLACE.groups`, `UnseenGroup` | split_tree "a use case that meets both another place and a later time takes the place step"; early_learning_predictors (Survey, place step) | consistent with the tree. But the US schools the survey did not sample are *inside* what it covered, and SUR.meets sends that to the Fill-in step (`L-FILL.unit`, boreal_postfire_lichen_biomass). The folds are the same and only the tag differs. Departs from the sibling ELS (below). |
| Prediction point: end of 11th grade (BY + F1), 2013 Update / transcripts excluded | student_portuguese_performance issue 1 A (CC 2026-11-11, Andrej: school early-support decision, period grades dropped); open_university (day-60 marks kept, later grades dropped, CC 2026-10-21, Lennart); USE-3 | consistent. In both precedents the curator kept what the actor holds at a point that still allows action and dropped later rounds. That is what this build does. The choice of round is the curator's (issue 1). |
| Target: reported `S4EVRATNDCLG`, imputed `X4EVRATNDCLG` not used; nonrespondents dropped | ELS sibling drops its 47 imputed targets the same way. Weights dropped under MET-16. | consistent |
| 460 labelled answer scales shipped unordered | CLEAN-12/CLEAN-14 decode table (2026-11-01, Lennart): "the words; ordered when the scale is". anes_voting_2026: the builder's same reason ("all include ... Don't know, Refused") was overruled by the curator's marks of 2026-10-31 / 11-01: 65 scales ordered, "a state outside a scale missing when the column has no other missing value, else the lowest level". early_learning_predictors: 19 + 69 scales ordered (CC 2026-10-31, Lennart). ELS sibling orders its scales (`ORDINAL`, 18 columns + birth month). | **departs without a reason.** The builder cites the 2026-10-30 amendment ("categorical might be the safer bet"). The later rule table and the curator's marks of 10-31 and 11-01 supersede it. The "don't know" objection is the one ANES raised, and here the -1 "don't know" reserve code is already missing. |
| Race/ethnicity and sex as features (`X1RACE`, `X1SEX`, `X1HISPANIC`, `X1WHITE`, `X1BLACK`, `X1PAR1RACE`, ...), no issue raised | bemtpl97 (CC 2026-11-05, Lennart): `sex` dropped *only* because a law bars it for the actor ("we make this special case"). adult and law_school_admission_bianry: race as a feature noted as a concern in screening, but both were rejected for other reasons. No rule in the knowledge files. ELS sibling raises it as issue 3. | **departs within the batch.** Under the bemtpl97 precedent, keeping is right: no legal bar applies to advising outreach. But two sibling datasets of one batch should get the same question and one answer. |

**Pairs decided differently: `els2002_bachelors_attainment` against this folder**

Both are NCES school-sampled cohort studies (about 25 students per school), released as public-use files with about 2,000 to 4,000 columns. Both have one cohort, a binary college outcome and a fixed read date.

| Point | ELS:2002 (sibling) | HSLS:09 (this) | Fact that could set them apart |
|---|---|---|---|
| Features | 41, chosen by the actor test (a college at entry) | 1,975, every column of the known rounds | the actor: a college holds an application record, while a district or college-access programme can hold or ask for questionnaire answers. Written in both use cases. |
| Score left on the table | +0.013 (0.758 vs 0.771 with all columns) | n/a | |
| Split | `L-FORCED.random`, `ForcedIIDFromTemporal`; school grouping tested, 0.758 vs 0.756 | `L-PLACE.groups`, `UnseenGroup`; IID 0.883 vs grouped 0.880 | none in the data (same design, same negligible group effect). Only the use-case wording differs: "later entrants" vs "schools not sampled". A college also meets applicants from high schools it never saw. |
| Scales | ordered | unordered | none |
| Race/sex | issue raised | not raised | none |

The feature scope has a stated reason (the actor). Split, scales and race have none.

**Reflection prompts**

**Issue A: should the 460 labelled answer scales ship as ordered categories, as in ANES and early_learning?**

**Problem:**
- The current rule (CLEAN-12's decode table, 2026-11-01) ships a code with words per level as "the words; ordered when the scale is". The folder ships 460 such scales unordered.
- The reason given ("don't know" or non-scale codes inside some scales) was raised on anes_voting_2026 and overruled. The curator placed the out-of-scale states by rule: missing when the column has no other missing value, else the lowest level. The -1 "don't know" reserve code is already missing here.
- The sibling ELS orders its scales in the codebook's order.

| | Option | Pro | Con |
|---|---|---|---|
| a | Exception: keep unordered, because 460 columns is too many to review one by one (the AI's best guess at a distinguishing fact; ANES had 65, early_learning 88) | no review cost; safe where a code is no scale level | the size is a cost, not a fact about the data; the folder departs from its sibling and from the rule table |
| b | Order every scale whose labels are all scale levels, in codebook order; place out-of-scale states by the ANES rule; leave nominal or ranked-goal sets unordered with a note | follows the rule and both precedents | a column-by-column pass, which can be semi-automatic from the label sets with a review of the flagged ones |
| c | Amend CLEAN-14: very wide survey files may ship decoded scales unordered | settles the size question for future files | changes a rule for one dataset |

**Recommendation:** b.[^a1][^a2]

**Issue B: race, ethnicity and sex as features: one decision for both NCES siblings?**

**Problem:**
- This folder ships race/ethnicity and sex (student and parent) without raising them. ELS raises the same question as its issue 3.
- The only settled precedent (bemtpl97) dropped a protected attribute because a law barred it for the actor. No rule covers the case otherwise.

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep in both; note that no legal bar applies to advising outreach (bemtpl97's fact is absent) | follows bemtpl97's reason; matches the sources (He et al. 2025, Gándara et al. 2024 use them) | contested use, if the actor's decision were admissions |
| b | Drop in both | avoids the contested use | departs from the sources; ELS loses nothing (0.758 to 0.758), HSLS not measured |
| c | Decide per dataset by actor | fine-grained | the actors (advising programme, college advising) are close |

**Recommendation:** a, asked once as a cross-dataset item covering both datasets.[^b1]

**Issue C: grouped by school here, random in ELS: which leaf for school-sampled cohort surveys?**

**Problem:**
- Both surveys sample schools and then students. In both, holding out schools barely changes the score (0.002 here, 0.002 in ELS).
- This folder takes the place step and groups. ELS takes the forced step and splits at random.
- Inside the place-versus-fill-in choice, the SUR.meets wording ("places the survey did not sample, inside what it covered") reads as the Fill-in step (`L-FILL.unit`, same folds, tag `RetrospectiveFillIn`).

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep both as built: the use cases differ (district at new schools vs college meeting later entrants) (the AI's best guess) | no change | a college also meets new high schools, so the fact is thin |
| b | Group by school in both (ELS has `SCH_ID`) | one regime for one design; holds out the sampling cluster | ELS moves off its forced leaf |
| c | Here, `L-FILL.unit` / `RetrospectiveFillIn` in place of `L-PLACE.groups` | follows SUR.meets literally | tag only; the line-25 rule of the tree argues for the place step |

**Recommendation:** b for the regime; for this folder, keep `L-PLACE.groups` unless the curator reads SUR.meets as Fill-in.[^c1]

**Notes (no departure)**

- `hsls09_secondary_student_achievement` (record `TBD -> Yes`, no folder) uses the same public file with another target. It is a distinct task (PROV-7), but it will repeat issues A to C when built.
- The ELS feature whitelist departs from the early_learning issue 7 A precedent (Andrej preferred the most rows and columns). That belongs in ELS's review, not here.

[^a1]: **CLEAN-14** (Should): a column's type follows its meaning; decoded scales are "ordered when the scale is" (cleaning_features.md, decode table, 2026-11-01).
[^a2]: **CLEAN-12** (Should): codes with words are decoded into the words; an ordered code into an ordered category (CLEAN-14).
[^b1]: **SEL-1** (Must): ethics; bemtpl97 case under the actor's legal constraints (CC 2026-11-05, Lennart).
[^c1]: **SPLIT-24** (Must), **SPLIT-36** (Should): the split follows the leaf of the decision tree; split_tree.md, Survey [SUR.meets] and the place-step rule.

</details>

<details><summary>Advocate</summary>

**Position: ship, after one code fix and a few wording fixes.** The validity core holds on every test the panel ran:
the use case, the prediction point, the target, the leak checks and the split. The one real defect is a cleaning bug in
our own code. A one-line fix repairs it, and it does not move the full model. Everything else is a P7 choice or a
cross-dataset consistency question. None of it is a reason to hold the dataset back.

**1. No leak: the task is honest at the prediction point (P4; USE-3 Must, LEAK-10 Must)**

* **Evidence.** Only the 12 base-year and first-follow-up prefixes ship. The claim auditor read 148 label hits for
  2013-2016, application and enrolment words: all are 2012 statements of plans, or facts from 9th and 11th grade.
* **Evidence.** The task gamer, who saw none of our notes, found no exploit above the noise of a random column
  (±0.003). It tried row order, copies, cross-split fingerprints, group size, formats, statistics over all rows, and
  post-point columns.
* **Evidence.** The best single feature is the student's 11th-grade educational expectation (0.764), against 0.882 for
  the full model. Dropping any one column costs at most 0.002. There are no exact copies across the split.
* **Late F1 answers.** The column auditor finds that 10-29% of F1 instruments were completed between July and
  October 2012. Nothing reaches 2013, so all of them come before the outcome window, which opens in fall 2013. That is
  no leak (the auditor agrees).
* **Remedy for the late answers:** reword `known` and the prediction point to "spring to fall 2012 (most by June)".
  This is a writing fix, not a row drop.

**2. The defect is real, and its fix is the mildest rung of the ladder (P7 / PROV-13 Must on our own damage; CLEAN-10 Should)**

* **Conceded in full.** Three agents independently found that `values.mask(values < 0)` blanks the real negative
  values of 43 standardised composites: SES, math theta and the IRT scales.
  - Blanked share: `X1SES` 44% of its values, `X1TXMTH` 42%.
  - The blind reviewer's crosstab shows that every first- and second-quintile student has `X1SES` missing.
* **Why it is not a reason against shipping.**
  - The damage is ours, not the release's, and the origin holds the clean values. Repair is the top rung of the remedy
    ladder (PROV-13).
  - The full model does not move (0.8801 → 0.8802). The task, the target and the split are untouched.
* **Remedy.** Mask only the reserve codes that each column's value labels define. Where a column has no labels, mask
  {-9, -8, -7, -6, -5, -4, -3, -1}, and only on integer values.
  - This follows the column auditor's caution: real values of exactly -1, -3 or -4 exist, for example 333 rows of
    `X1SCIINT`.
* **Afterwards.**
  - Re-run `dataset check` and the leak probes.
  - Check that `X1SES` is missing exactly where `X1SESQ5` is.
  - Fix the "all negative" sentence in the notes.
  - The checklist items "Recording by class" and "Notes match the code" pass again once this is done.

**3. A real actor, moment, decision and target (P3; USE-1 Must, USE-5 Must, USE-8 Must)**

* **The domain practitioner, playing the counselor, accepts the prediction point and the target level.**
  - Prediction point (issue 1 A): "Applications and FAFSA open in the fall of 12th grade, so spring of 11th grade is
    when I build caseloads."
  - Target level (issue 2 A): "GEAR UP and TRIO count any postsecondary enrolment."
  - The blind reviewer, without our notes, calls the use case "real".
* **The target is measured, not modelled.** It is the student's own answer (`S4EVRATNDCLG`), read for every student at
  one fixed date, so it is not censored. The 12 imputed labels are dropped. Its 75.3% Yes rate matches the national
  rate.
* **Timing objection** ("enrolled by end of 2013" is the programme's KPI).
  - Feb 2016 is the study's critical item and a fixed read date.
  - Option: the 263 students who started in 2011 or 2012 (1.5% of rows) can be noted, or dropped. That is a filter,
    the definition rung.
  - The target does not need to change.
* **The fit is already written as `approximate`, with its gaps named** (one 2009 cohort; a perturbed public file).
  - The two wording slips the claim auditor found are fixes to the text:
    - "the same outcome" → "a close outcome (2-year or 4-year college)";
    - "about 25 students per school" → "about 18 in the task".

**4. All 1,975 columns stay: width is no reason to drop, and the curator ruled on this (CLEAN-22 Must; precedent early_learning_predictors issue 7 A)**

* **The rule.** CLEAN-22: "Columns leave for what they are (a leak, an identifier, a copy, the measurement that
  defines the label), never for how many there are. Width is no reason to drop a block or to propose a narrower
  version."
  - The blind reviewer's "wide and redundant" and the practitioner's "1,947 columns buy 0.012" are both width
    arguments.
* **The precedent.** On early_learning_predictors, another school-sampled survey, Andrej kept "every child and every
  column", and asked for "as much information ... of feature size as possible" (CC 2026-11-13). The precedent checker
  rates this folder consistent and the ELS whitelist the departure.
* **The actor-test objection.**
  - A college-access programme can field a parent and student questionnaire. The 28-column "records + junior survey"
    set already includes a survey.
  - The school blocks (A, C, M, N) add -0.0001 on unseen schools (task gamer), so they cannot distort the comparison.
  - The honest remedy is the mildest one: reword `fit_reason` to say that the parent and teacher questionnaires are a
    research instrument a programme would have to field. No columns are dropped. This sharpens USE-8 and keeps
    CLEAN-22.
* **GPA for grades 9 to 11 (`X3TGPA9TH`..`11TH`).** I accept it as an option for the curator, not a defect.
  - The values describe grades the school holds at the prediction point.
  - Their missingness is a 2013-14 recording fact (Yes rate 0.557 when missing), so adding them brings in a post-point
    recording effect (LEAK-13).
  - Leaving them out is the conservative build, at a cost of 0.005.

**5. The split mirrors the application, on an exact key (P4; SPLIT-24 Must, SPLIT-36 Should)**

* **The key.** The school is rebuilt exactly from the base-year administrator and counselor answers.
  - Every one of the 934 keys matches a distinct school of the school file at 100% of 212 columns.
  - No key is split across folds in any of the 9 splits.
  - This meets SPLIT-24's "constructed from the data ... exactly".
* **The split.** Every fold tests 308-315 unseen schools. The school matters for the target: ICC 0.119, against 0.000
  under permutation. The split auditor rates the split "right".
* **The coarser groups.**
  - The catch-all group holds at least 15 schools, and 3 keys hold two schools each. Coarser groups cannot leak.
  - Remedy: correct the note. Optionally add `X1CONTROL`, `X1LOCALE`, `X1REGION` and the other X1 school columns to the
    key. That moves under 1% of rows.
* **The leaf** (`L-PLACE.groups` or `L-FORCED.groups`). Both readings give identical folds; only the tag differs. The
  tree's line, "a use case that meets both another place and a later time takes the place step", together with the
  early_learning_predictors precedent, supports the tag as built.
* **The ELS inconsistency.** The use cases differ: a district rolling a model out to new schools, against a college
  scoring its entrants. If the curator wants one regime, the precedent checker recommends grouping ELS (its `SCH_ID`
  exists), not ungrouping this folder.

**6. Worth benchmarking, scored by the right fallback (P6; TP-2 Should, MET-5, MET-6, MET-8)**

* **The model ladder** (5 grouped splits): dummy 0.500, linear 0.776, selected linear 0.876, random forest 0.868,
  LightGBM 0.881.
  - The spread between model families is +0.105 (linear to LightGBM).
  - The tuned headroom is +0.006 (task gamer).
  - There are 1,330 or more minority rows per test fold.
* **The metric.** No source sets a deliberate metric: the paper reports accuracy without a threshold. The fallback is
  `roc_auc`. The practitioner, who serves a fixed caseload ranked by risk, would keep it.

**7. The scales and the protected attributes are P7 and cross-dataset items, not blockers (CLEAN-12/14 Should; SEL-1 Must not triggered)**

* **Scales.** I concede the precedent checker's point: the shipped unordered scales depart from the rule table of
  2026-11-01 ("ordered when the scale is") and from the ANES and early_learning decisions.
  - Remedy: order the roughly 380 pure scales. They fall into 81 label families, so this is not a pass over 460
    columns.
  - Map pure "don't know" codes to missing.
  - Keep nominal sets and "don't know what this is" unordered.
  - This is a P7 quality fix, either now or as a note. It is not a validity problem.
* **Race and sex.** These are known at the prediction point. No legal bar applies to advising outreach, which is
  bemtpl97's distinguishing fact, and SEL-1 is not triggered. Dropping all protected attributes leaves the score at
  0.881. Ask once, as a cross-dataset item shared with ELS.
* **Religion** (`P1RELIGGRP`, `P2RELIGGRP`). No rule requires dropping it. I would not resist a drop, since it costs
  nothing, but it is the curator's call.

**Judgment record**

```text
Verdict: ship after changes.
Validity: USE-1, USE-3, USE-5 hold (fit approximate, gaps named); LEAK-10 holds (no post-point column; task gamer null);
  SPLIT-24 holds (exact key, coarser merges only); PROV-13 triggered by our own masking bug, fixed by repair.
Value: TP-2 holds (+0.105 spread linear to LightGBM); MET fallback roc_auc.
Quality: CLEAN-10 fix (reserve codes only); CLEAN-14 scales: order the pure ones or note; CLEAN-22 keeps all columns.
For the curator: issue 1 (prediction point, A), issue 2 (target level, A), scales, race/sex (cross item with ELS),
  optional GPA 9-11, leaf tag.
```

</details>

<details><summary>Critic</summary>

**Verdict: ship only after changes.** The task is real, and no agent found a leak or an exploit. Task gamer: nothing
beat the random-column noise of ±0.003. Copies across the split: 0.0%. Best single feature: 0.764 against 0.882 for
the full model. That leaves three problems before it ships:

* the cleaning step damages 43 key columns;
* the record describes the inputs, the target and the school key wrongly;
* the input policy departs from the ELS sibling in this batch without a stated reason.

The points are ranked by rule rank. Point 4 is the clearest fix.

**1. The inputs are a research panel, and `fit_reason` says they are school records (P3, USE-8 Must, USE-1 Must)**

* **Problem:** `fit_reason` says "the inputs are what a school holds or could ask by 11th grade". About 1,100 of the
  1,975 columns say otherwise:
  - parent questionnaires (P1/P2): 342 columns, including religion (`P1RELIGGRP`, `P2RELIGGRP`);
  - the 9th-grade teachers' own questionnaires (M1/N1): 291 columns;
  - administrator and counselor answers (A/C): 472 columns.
  No district holds these per student. The fit is approximate for a reason the record does not name.
* **Effect:** the gap is small in score, so the issue is the description, not the signal:
  - 28 columns that a district holds or can ask in a short junior survey score 0.868, against 0.880 for all 1,975
    (domain practitioner, set G, LightGBM, 3 grouped folds);
  - dropping the A, C, M and N blocks changes the score by -0.0001 (task gamer).
* **Consistency:** the ELS sibling in this batch applies the actor test and ships 41 columns. Against that,
  `early_learning_predictors` issue 7 A (Andrej, 2026-11-13) kept "every child and every column". The two NCES cohorts
  should get one answer.
* **Remedy, mildest first:**
  - (a) Rewrite `fit_reason` and `known` to name the gap: the inputs include parent, teacher and school questionnaires
    that the actor would not hold.
  - (b) As a curator item, offer an actor-test subset of about 30 to 60 columns.
  - Either way, drop religion: no school records it, and it adds nothing (set C: 0.881 against 0.880).

**2. The target's wording and timing are looser than stated (P3, USE-5 Must)**

* **Evidence:**
  - 263 of the Yes students first started college in 2011 or 2012, at or before the prediction point (practitioner,
    `X4PS1START`). For them, "will enrol" was partly settled when the prediction is made.
  - 1,884 first starts fall in 2014 to 2016, after the immediate-enrolment window that access programmes report.
  - `use_case` says He et al. 2025 "study the same outcome". Their abstract says "2-year or 4-year colleges", for a
    low-SES subset of 5,223 students. Our target also counts the less-than-2-year schools, about 350 of the Yes
    answers (claim auditor).
* **What is not wrong:** the early-starter items are not near-deterministic. `S2PSCREDIT` has a Yes rate of 0.68 over
  56 rows, and early graduates 0.51. This is a definition gap, not a leak.
* **Remedy:**
  - Fix the He et al. wording ("a close outcome: 2-year or 4-year college").
  - Name the 263 early starters in the notes, or drop them as no task rows. The source's dual-enrolment wording
    decides which.
  - Keep "any postsecondary by Feb 2016" (builder's issue 2 A). Offer "enrolled by the end of 2013" only as a note.

**3. The grades 9 to 11 are known to the actor at the prediction point but are dropped (P4, USE-3 Must, USE-6 Must)**

* **Evidence:**
  - `X3TGPA9TH` to `X3TGPA11TH` and the credit columns `X3TCRED9TH` to `X3TCRED11TH` are in the public file.
    They are valid for 85 to 92% of the task's students.
  - They describe grades 9 to 11, which a school holds at the end of 11th grade. They are excluded only because the
    study collected the transcripts in 2013-14.
  - Adding them gains +0.005 on the full set and +0.030 on the school-record set (0.817 to 0.847). On their own they
    score 0.799 (practitioner).
* **Rule:** USE-6 counts anything known at the prediction point as a legitimate input. Whether an input counts depends
  on whether the actor holds the value when predicting, not on when the study recorded it.
* **Caveat:** whether a transcript is missing is a 2013-14 fact. The Yes rate is 0.557 when the GPA is missing,
  against 0.753 overall. That missingness must not carry later information (LEAK-10, Must).
* **Remedy:** a curator item.
  - (a) Add the six values, and test what their missing indicator alone scores beyond the values.
  - (b) Keep them out, and say in the notes that the grades are left out because of the recording date, not because
    the actor lacks them.

**4. The cleaning deletes the real negative values of 43 standardised composites (P5, PROV-13 Must; CLEAN-10 Should)**

* **Evidence:** `_clean` runs `values.mask(values < 0)` (`dataset.py` line 260). The reserve codes are only the
  labelled integers -9 to -1, but this line masks every negative value. Three agents found this independently (claim
  auditor, column auditor, blind reviewer):

  | Column | Missing as shipped | Truly missing | Yes rate, masked rows / others |
  |---|---|---|---|
  | `X1SES` | 52.4% | 8.2% | 0.630 / 0.879 |
  | `X1TXMTH` | 50.0% | 8.2% | 0.614 / 0.880 |
  | `X2TXMTH` | 28.4% | 7.1% | 0.518 / 0.841 |

  - Every student in the first and second SES quintile has `X1SES` missing (blind reviewer).
  - Logistic regression on `X2TXMTH` alone scores 0.602 as shipped and 0.749 when fixed.
  - LightGBM on all features does not move (0.882 to 0.882). Trees read the missing values as "low"; a model that
    imputes cannot.
* **Effect:** "missing" now means "below the mean". The benchmark then rewards how a method handles missing values,
  not the task (metric-agnostic: an unchanged tree score is no excuse). The data is not what it claims to be, the note
  "reserve codes are missing values" does not match the code, and the checklist rows "Recording by class: pass" and
  "Notes match the code: pass" both fail.
* **Remedy:**
  - Mask only each column's own labelled reserve codes. Some scales hold real values of exactly -1.00, -3.00 or -4.00
    (`X1SCIINT`, 333 rows), so a fixed integer set would still delete real values.
  - Check that `X1SES` is missing exactly where `X1SESQ5` is.
  - Re-run `dataset check` and the leak probes, and redo the missing-indicator reading.

**5. The prediction point "end of 11th grade" is not the collection window (P3/P4, USE-3 Must)**

* **Evidence:** completion dates of the first follow-up (column auditor):
  - 12% of the student questionnaires, 29% of the parent questionnaires and 10% of the math tests were completed
    after June 2012;
  - the last ones in October 2012, in the fall of senior year;
  - nothing reaches 2013.
  The late respondents' Yes rate is 0.49 to 0.64, against 0.81 for the in-school cases.
* **Effect:** this is no leak, since everything comes before the outcome. But `known`, the notes and issue 1 promise a
  fixed spring-of-11th-grade point. For the late respondents, the 2013 plans (`S2TYPEPS2013`, 0.753 alone) may already
  reflect early applications.
* **Remedy:**
  - Reword `known` and the prediction point to "spring to fall 2012 (most by June)".
  - Optionally, score the late respondents' 2013-plan items against the on-time ones before deciding to change
    anything.

**6. The school key is described wrongly; the split choice is right, but its tag and its sibling differ (P4, SPLIT-24 Must, SPLIT-36 Should; EV-6)**

* **The key:** the folds are honest. No key spans two sides of any of the 9 folds (split auditor), and the gamer's
  school fingerprint puts at most 0.4% of test rows on the training side. But the note's "each pattern equals a
  school, two with identical answers" is wrong:
  - the 155-student catch-all holds at least 15 schools (15 distinct control x locale x region cells);
  - 3 further keys hold two schools each.
  The `row` field also says "about 25 students per sampled school", while the task's median is 18.
* **Remedy:**
  - Correct the notes and the `row` text.
  - Optionally, add the X1 school columns (`X1CONTROL`, `X1LOCALE`, `X1REGION`, `X1SCHOOLCLI`, `X1COUPER*`) to the key.
    That splits the catch-all and changes under 1% of the rows.
* **The leaf:** the place step (`L-PLACE.groups`) or the forced step (`L-FORCED.groups`) gives the same folds; only the
  tag differs. The real question is the sibling. ELS ships random (`L-FORCED.random`) on the same design, with the
  same 0.002 IID-against-grouped gap. Its only distinguishing fact is the wording of the actor, and a college also
  meets high schools it never saw.
  - Remedy: one cross-dataset item for both NCES cohorts, the leaf and the regime together.

**7. 460 answer scales ship unordered, against the current decode table and two precedents (P7, CLEAN-12 Should, CLEAN-14 Should)**

* **Evidence:**
  - The decode table (2026-11-01) says "ordered when the scale is".
  - The builder's reason is "don't know" codes inside scales. The curator overruled the same reason on
    `anes_voting_2026`, where 65 scales were ordered (marks of 10-31 and 11-01). `early_learning_predictors` ordered
    88 scales, and the ELS sibling orders its scales.
  - The size is smaller than stated: the 470 flagged columns fall into 81 label families (column auditor). About 380
    are pure scales in code order, about 25 are nominal (probe false positives), and about 50 contain a level outside
    the scale.
* **Rule:** this is a Should departure, and the size of the review is a cost, not a fact that sets the case apart.
* **Remedy:**
  - Order the pure-scale families in code order.
  - Place the out-of-scale states by the ANES rule.
  - Keep the nominal families and the "don't know what this is" / "no parent in household" columns unordered.
* This is a quality point. It is no reason to hold the dataset back, only to fix it in the same pass as point 4.

</details>

<details><summary>Advocate rebuttal</summary>

**Where we stand.** The critic and I agree on the verdict: ship after changes. We also agree that there is no leak, that
the masking bug is the clearest fix, and that the split is honest. Of the critic's seven points, I concede four in full
(4, 5, 6, 7) and parts of the other three. Two disputes remain, both about the remedy, not the facts:

* whether to offer an actor-test subset of the columns (point 1);
* whether to drop the early starters (point 2).

No new facts came up.

**Point 1: the inputs are a research panel. The wording is conceded; the subset is disputed**

* **Conceded:** `fit_reason` and `known` should name the gap. That is the remedy I proposed in point 4 of my brief.
  - "Holds" is wrong for the parent and teacher questionnaires.
  - The rewrite: "the inputs include parent, 9th-grade teacher and school questionnaires that a programme would have to
    field; a district's records and a junior survey reach 0.868 against 0.880".
* **Disputed:** offering the 30 to 60 column subset as a curator item, with the subset presented as the better build.
  - A column leaves "for what it is" (CLEAN-22, Must). Every one of these columns was known in 2012 (USE-3 holds), and
    none is a leak, an identifier or a copy.
  - The `use_case` names an actor who "could ask" these questions, and each block is something such an actor can ask:
    a programme surveys parents, a district surveys its teachers, and the school answers about itself.
  - Answers a district could collect but does not hold today are a fit gap (USE-8). USE-8 is met by naming the gap,
    which the rewrite does. Nothing requires removing the columns.
  - The curator's latest decision on a school survey is early_learning_predictors issue 7 A, 2026-11-13: "every column
    stay". The critic cites the same precedent. Under like-cases-alike, the precedent decides unless a fact sets this
    case apart. The precedent checker found that ELS departs from it, not this folder.
  - What would settle it: the curator reading the ELS/HSLS input policy as one cross-dataset item. I agree that item
    should be raised.
* **Religion:**
  - "No school records it" is the actor argument again, and no rule bars religion as an input (SEL-1 is not triggered;
    bemtpl97 needed a law).
  - It costs nothing either way (0.881 against 0.880).
  - I would not resist a drop, but it belongs with race and sex in the protected-attribute cross item, not as a fix
    made "in any case".

**Point 2: the target's wording and timing. Partly conceded**

* **Conceded:**
  - the He et al. wording becomes "a close outcome: 2-year or 4-year college";
  - the target stays "any postsecondary by Feb 2016" (issue 2 A, which the critic keeps too);
  - "enrolled by end of 2013" goes in only as a note.
* **The 263 early starters (1.5% of rows):**
  - **Conceded in part:** a student whose first college start precedes the prediction point has a label that is
    already settled. That is a USE-3 question, and the notes must name it.
  - **Disputed:** dropping all 263 now.
    - "2011 or 2012" mixes starts before spring 2012 with summer and fall 2012 starts, which come after the prediction
      point.
    - The F1 items that flag them are not near-deterministic. `S2PSCREDIT` has a Yes rate of 0.68 over 56 rows, and
      the early-admission leavers 0.37 over 98 rows, so the model cannot read the answer off them.
  - **Mildest remedy:** a filter only on first starts dated before the end of the 2012 F1 window, as a curator item;
    otherwise a note. This is the definition rung, and it does not change the target.

**Point 3: grades 9 to 11 (`X3TGPA*`, `X3TCRED*`). Conceded as a curator item**

* We agree on the facts:
  - the values are held by the actor at the prediction point, so USE-6 admits them;
  - their missingness is a 2013-14 fact, so LEAK-10 bars it from carrying signal;
  - the gain is +0.005 on the full set.
* I accept both of the critic's options as written.
  - My preference is still (b), keep them out with the note: (a) brings in a post-point recording effect (Yes rate
    0.557 when the grades are missing) for 0.005.
  - (a) is fine if its missing-indicator test shows that the missingness adds no signal beyond the values. It can be
    run as part of the same rebuild.

**Point 4: the masking bug. Conceded in full**

* The remedy is the same as mine: mask each column's own labelled reserve codes; check that `X1SES` is missing exactly
  where `X1SESQ5` is; re-run the check and the probes; then redo the missing-indicator reading.
* I accept the critic's framing, rule for rule:
  - the metric-agnostic point stands: an unchanged tree score is no excuse;
  - the two checklist rows fail until the fix is applied.

**Point 5: the collection window. Conceded**

* Reword the prediction point to "spring to fall 2012 (most by June)".
* The optional comparison of the 2013-plan items between late and on-time respondents is cheap, and I support it.
* It is no leak: nothing reaches 2013, and the outcome window opens in fall 2013.

**Point 6: the school key and the leaf. Conceded**

* The fixes:
  - correct the notes: the catch-all holds 15 or more schools, and 3 keys hold two schools each;
  - correct the `row` field: a median of 18 per school;
  - optionally, finer keys from the X1 school columns.
* One cross-dataset item for ELS and HSLS, covering the leaf and the regime together.
* My one addition: the precedent checker's recommendation for that item is to group ELS by its `SCH_ID`, not to
  ungroup HSLS. Holding out the sampling cluster is the regime that matches the design.

**Point 7: the scales. Conceded**

* Order the roughly 380 pure-scale label families, place out-of-scale states by the ANES rule, and keep the nominal and
  "don't know what this is" families unordered.
* Do it in the same rebuild as point 4.

**What remains disputed, for the mediator**

| Point | Critic | Advocate | Rule that decides |
|---|---|---|---|
| 1b | offer an actor-test subset as a curator item | rewrite the fit only; keep every column; the input policy goes to the ELS cross item | CLEAN-22 (Must) and early_learning 7 A, against USE-1/USE-8 |
| 1, religion | drop in any case | protected-attribute cross item | no rule; SEL-1 not triggered |
| 2, early starters | drop the 263 or note them | filter only starts before the end of the F1 window, else a note | USE-3 |

</details>

<details><summary>Critic rebuttal</summary>

The advocate and I agree on the verdict: ship after changes. We also agree on most of the remedies. Two points stay
in dispute: the grades 9 to 11 (advocate 4) and how firmly the record must name its inputs (advocate 4, my point 1).

**By the advocate's point**

| # | Advocate | My answer |
|---|---|---|
| 1 | No leak; reword the prediction point to "spring to fall 2012" | **Concede.** That rewording is exactly my point 5's remedy. |
| 2 | Masking bug: repair by each column's own reserve codes | **Concede.** We ask for the same fix and the same re-checks. The full model not moving (0.8801 to 0.8802) says nothing about severity: logistic regression on `X2TXMTH` alone drops from 0.749 to 0.602. Both of us call it a must-fix before shipping. |
| 3 | Use case, target and fit hold; the 263 early starters can be noted or dropped; fix the two wording slips | **Concede** the target level and the read date. The 263 early starters must at least get a note; that should not be left optional. The rows started college at or before the prediction point (USE-5, Must: predict what the actor acts on). |
| 4a | All 1,975 columns stay (CLEAN-22, early_learning 7 A) | **Concede the columns, not the wording.** I asked for no width drop, and CLEAN-22 and the early_learning precedent settle that the columns stay. The advocate's own remedy, rewording `fit_reason`, is my point 1 (a). That rewording has to happen: the present text ("what a school holds") is false for about 1,100 columns, and USE-8 (Must) requires the fit to name its gaps. Religion: no rule forces a drop, so it is the curator's call, but neither of us defends keeping it (0.881 against 0.880 without it). |
| 4b | GPA 9 to 11: optional; leaving it out is "conservative"; its missingness is a recording effect (LEAK-13) | **Dispute, see below.** |
| 5 | Exact key, the split is right, the leaf tag can stay, ELS should be grouped rather than this folder ungrouped | **Concede.** I disputed only the note, which the advocate also corrects. One cross item for both NCES cohorts, with "group ELS" as its recommended option, is acceptable. |
| 6 | Worth benchmarking; `roc_auc` fallback | **Concede.** The figure needs correcting: linear 0.776 to LightGBM 0.881 is a spread of +0.105, which the advocate gives. The builder's report and checklist say +0.210. Correct them. |
| 7 | Scales: order the about 380 pure ones; race and sex as one cross item | **Concede.** Same remedy as my point 7, and the same cross item. |

**The open dispute: the grades 9 to 11**

* **Leaving them out is not neutral.** USE-6 (Must) says that anything known at the prediction point is a legitimate
  input, because dropping it changes the task. The grades are known: they describe grades 9 to 11, which the school
  holds at the end of 11th grade. The only reason they are out is the date the study recorded them, and the actor
  test asks what the actor holds, not when the study wrote it down. So the folder as built is the narrower task, not
  the "conservative" one.
* **The advocate names the wrong rule for the risk.** LEAK-13 covers class-specific recording conventions (precision,
  units). The risk here is that a missing transcript is a 2013-14 fact: the Yes rate is 0.557 when the GPA is missing,
  against 0.753 overall. That is a LEAK-10 question (missingness from after the prediction point), and the data can
  answer it.
* **The decisive test is cheap:**
  1. Fit the shipped features plus the six GPA and credit values.
  2. Fit the same with the missing transcripts imputed by a fixed rule, or with a separate missing indicator.
  - If the indicator adds nothing beyond the values, ship the values (USE-6).
  - If it adds score, the curator chooses between the values with the gap noted (a district has every student's
    grades) and leaving them out.
* **Remedy as before:** a curator item with that test, and the reason in the notes either way.

**Judgment after the rebuttal**

```text
Verdict: ship after changes.
Agreed (must, before shipping): the masking fix (PROV-13, CLEAN-10); the fit_reason/known rewording (USE-8, USE-3);
  the He et al., "25 per school" and school-key notes; a note on the 263 early starters (USE-5); the +0.210 spread figure.
Agreed (curator items): the pure scales ordered (CLEAN-12/14); race and sex, and the ELS regime, as cross items;
  religion; the leaf tag.
Disputed: GPA 9-11. The critic holds USE-6 (Must) with a LEAK-10 test of the missingness; the advocate treats it as an
  optional add.
```

</details>
