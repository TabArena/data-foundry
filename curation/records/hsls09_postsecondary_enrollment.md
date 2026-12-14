---
unique_name: hsls09_postsecondary_enrollment
name: High School Longitudinal Study of 2009 (HSLS:09), base year to second follow-up public-use file
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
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

CC (2026-12-12, Andrej): the 57 students who first attended a postsecondary school in 2011 are dropped and the 206 of 2012 stay with the note (review issue 5, B: "Drop the 57 of 2011, keep the 206 with the note."); this reverses issue 2's keep for the 57 only.

CC (2026-12-12, Andrej): the transcript grades are repaired, with a note on the rest (review issue 7, B: "Repair, plus a note on the rest."): zero credits of a grade without a GPA and the 11th-grade values of students in 9th or 10th grade in 2011-12 are missing; whether a grade is missing ships as a stated potential leak.

CC (2026-12-12, Andrej): the split is tagged `L-FORCED.groups` / `ForcedGroupedFromTemporal`, like the ELS sibling (review issue 8, B: "Retag L-FORCED.groups / ForcedGroupedFromTemporal."); the mark does not decline the forced split's risk, so the forced split ships.

**Assessment (AI, 2026-12-12):** issues 5, 7 and 8 B applied; issue 6 is open. 17,266 students (57 dropped), 12,986 Yes (75.2%), 934 schools (1 to 152 students, median 18), 1,981 features (1,979 before). Issue 7: 514, 1,137 and 1,683 zero credits of grades 9, 10 and 11 without a GPA set to missing, and the 11th-grade GPA (113 values) and credits of the 264 students in 9th or 10th grade in 2011-12; 17.3% of rows miss one of the six grades (Yes rate 0.546 against 0.795), the 11th-grade GPA's missing flag alone scores 0.590. A bug found on the way and fixed: the exact-copy step summed row hashes without the row index, so it dropped columns holding the same values in another order; after the 57-row drop it removed `C2JOBAPTITUDE` and `P1SKIPG8`, and the shipped build had already lost `S2GENS12` and `S2APPHYSIC12` this way; with the index in the hash all four ship (the 2 net new features). `dataset check`: 0 errors, 0 warnings, 0 info. Leak probe (3 grouped splits): all features 0.886, best single feature `X3TGPA9TH` 0.782, best missing indicator 0.682 (`S2INOUTST2013`, a 2012 answer), no copies, no shared school across folds. Group probe (3 x 3): random 0.888 against school-grouped 0.887 (gap 0.001); across groups linear 0.781, random forest 0.877, LightGBM 0.887, kNN 0.735.

CC (2026-12-12, Andrej): the 872 students labelled No whom the 2013 Update recorded as taking postsecondary classes on 1 November 2013 are dropped (review issue 6, D: "Drop the 872. It seems clear that this is a late answer issue and since we have enough samples in general we can just drop those."); the No rows of students who skipped the 2013 Update cannot be checked and stay.

**Assessment (AI, 2026-12-12):** issue 6 D applied: the 872 rows (all No, 20.4% of the No class; `X3CLASSES` = 1, the count unchanged by issue 5's drop) leave in `_clean` with an assert on the count; the 804 No rows of 2013 Update nonrespondents stay unchecked. 16,394 students, 12,986 Yes (79.2%), 3,408 No, 934 schools (1 to 143 students, median 17), 1,981 features. ROC AUC, LightGBM on the school-grouped splits: 0.888 before, 0.910 with the 872 left out of the test folds only, 0.913 after. `dataset check`: 0 errors, 0 warnings, 0 info, 1 accepted: the pure value `C2AVGACTCOMP` = 27 (the counselor's average ACT composite of 11 schools, 219 students, 99.5% Yes; 26 and 25 nearly as pure; whole schools are held out). Leak probe (3 grouped splits): all features 0.909, best single feature `X3TGPA9TH` 0.797, best missing indicator 0.706 (`S2PUBPRV2013`, `S2INOUTST2013`, 2012 answers), no copies, no shared school across folds. Task probe: LightGBM 0.910, linear 0.835, single feature 0.785, no flags. Group probe (3 x 3): random 0.912 against school-grouped 0.909 (gap 0.003); across groups linear 0.833, random forest 0.899, LightGBM 0.911, kNN 0.751.

**Assessment (AI, 2026-12-13):** third review round: every decision stands, no issue. The gain from 0.888 to 0.913 comes from which rows are tested, not from a channel: every model family gains alike (LightGBM +0.023, random forest +0.022, linear +0.030), rows outside `X3CLASSES` = 1 barely move (0.7995 against 0.8006), and stacking 2013 nonresponse onto the model adds nothing (0.9128 against 0.9131). Of the 872, 146 had no high-school credential on 1 November 2013 (No rate 45% against 6.5%): their classes may have been dual enrolment and their No right; put back they score as ordinary No rows (0.9143 against 0.9131), while putting back the other 726 gives 0.8873, so the note in `curation_comments` now says so. Issue 7: the real credits kept where the GPA is -9 count 39, 54 and 50 on the shipped rows (39, 56 and 52 before issue 6), with Yes rates at or below the base rate; the decided row B means zero credits set to missing.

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

**Main points:** All four issues are decided; race and ethnicity stay as inputs (issue 4, A, 2026-12-01). Second round (2026-12-12): decided the drop of the 57 students who started college in 2011 (issue 5, B), the repair of the transcript grades with a note on their missingness (issue 7, B) and the forced leaf `L-FORCED.groups` (issue 8, B). Then decided the drop of the 872 students labelled No whom the 2013 Update recorded as taking postsecondary classes (issue 6, D): 16,394 students, 79.2% Yes, LightGBM 0.913. Nothing is open. Third round (2026-12-13, for Andrej): no issue; every decision stands.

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

5. **Drop the 57 students who first attended college in 2011, before the prediction point, as the amended rule on labels already known asks?**

   * **Problem:**
     - 57 students first attended a postsecondary school in 2011, so their label was already Yes at the end of 11th grade, and the rule on labels already known, amended on 2026-11-29 (the day before issue 2 was decided), drops a group of rows the source names whose label may already be known and keeps the rest[^s5-sel7].
     - The other 206 early starters began in 2012, which the public file gives to the year only (`X4PS1START`, month `00`), so their start may fall before or after the end of 11th grade.
     - Issue 2 kept all 263 because dropping them filters on a 2016 answer and removes only Yes rows, a drop the amended rule now prescribes for a group the source names; it also said they make the task slightly easier, and the second round's test shows the reverse.
   * **Reopens:** Issue 2, settled by Andrej on 2026-11-30 as option A (all 263 stay, with the anomaly note).
   * **Background:**
     - `X4PS1START` is the 2016 answer on the first postsecondary start; the 263 are mostly dual enrolment and early graduates.
     - The amended rule names no exception for a group whose features do not reveal the label; here every row has one prediction point (spring 2012) and the start year dates the label against it.
   * **Effect on the task:** the 57 are positives nobody predicts at the end of 11th grade, since they were already enrolled; keeping them does not raise the score (the task is slightly harder with them), but it scores the model on students whose outcome was settled before the point.
   * **Experiments:** counts on the shipped rows (claim auditor); ROC AUC, LightGBM, the 9 shipped school-grouped splits (devil's advocate):

     | Measure | Recorded (issue 2) | Second round | Source |
     |---|---|---|---|
     | Starts in 2011 / 2012 | 57 / 206, all Yes | 57 / 206, all Yes | claim auditor |
     | Yes rate of the 2012 markers | 0.37 to 0.68 | early admission 0.367 (98 rows); only 19 of the 263 carry it | claim auditor |
     | ROC AUC, as shipped | not run | 0.8861 | devil's advocate |
     | ROC AUC, the 263 left out of the test folds | "slightly easier" with them (no number) | 0.8902 | devil's advocate |
     | ROC AUC, the 263 left out of training and test | not run | 0.8908 | devil's advocate |

   * **Consistency:** `pheochromocytoma_paraganglioma_metastasis` issue 4 B (Lennart, 2026-11-29) dropped its recurrent presentations on this ground, reversing a keep[^s5-pheo]; the ELS sibling's early starters are no precedent, since its prediction point is college entry and its label (a bachelor's) is not known then.
   * **Panel:** the critic asks for the drop of the 57 and leaves the 206 to you; the advocate concedes the 57 and keeps the 206, since a year-only start does not show they began before the point; the precedent checker recommends dropping all 263, or the 57 if the 2012 starts are read as mostly after spring; the mediator takes the drop of the 57.
   * **Reflection:** a rule changed since: the amendment landed the day before issue 2 was decided and was not weighed, and the first round's list of rules to check filed it among the sensitive-attribute rules, so no one tied it to the early starters.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all 263 with the note | 17,323 rows | no filter on a 2016 answer | 57 labels known at the point stay, against the amended rule |
     | B | Drop the 57 of 2011, keep the 206 with the note (implemented) | 17,266 rows | removes the starts certainly before the point; follows the amended rule and its precedent | starts in spring 2012 before the point stay |
     | C | Drop all 263 | 17,060 rows; ROC AUC 0.8908 | no student whose college may have begun by the point | also drops starts after the point; the data cannot tell which |

   * **Recommendation:** B: the 57 are the group the source names with a label known before the point; for the 206 the year-only start does not show it, so dropping them goes beyond what the source shows; take C if you read the 2012 starts as mostly before June. **Decision:** A, B or C?

   **Notes for the AI:** on B or C, read `X4PS1START` by name in `_load_raw` (next to `GRADES`), in `_clean` step 1 drop the rows with `X4PS1START == 201100` (B) or `X4PS1START in (201100, 201200)` (C), then drop the column with the other non-features in step 3. Rewrite the anomaly bullet on the 263: on B "57 students who first attended a postsecondary school in 2011 (`X4PS1START`), before the prediction point, are dropped: their label was known then (review issue 5, B); 206 who started in 2012 stay, since the public file gives the year only and the start may fall after the point"; on C name both counts as dropped. Update the row counts in the task summary and notes, re-run `dataset check` and the group probe, and add a CC line and a CHANGELOG entry citing review issue 5.

   **Andrej (2026-12-12, change):** Option B: Drop the 57 of 2011, keep the 206 with the note.

   **Resolved (2026-12-12, Andrej):** B. `X4PS1START` is read by name and the 57 students with `201100` are dropped in
   `_clean` step 1, then the column with the other non-features; the anomaly bullet on the 263 is now a rows bullet
   (57 dropped, 206 of 2012 kept with the note), and the population counts are recounted (1,013 not juniors in school:
   366 dropouts, 213 home-schooled, 136 early graduates, 84 out of scope, 214 unknown). 17,266 students, 12,986 Yes
   (75.2%), 934 schools (1 to 152 students, median 18). Issue 2's decision stands for the 206.

   [^s5-sel7]: **SEL-7** (Must; amended 2026-11-29, Lennart): "When the features are dated per row and the source shows that, for a group of rows it names, the label may already be known (patients who come back with a recurrence), that group is dropped and the rest kept."
   [^s5-pheo]: pheochromocytoma_paraganglioma_metastasis, issue 4 B (Lennart, 2026-11-29): the recurrent presentations are dropped, named among SEL-7's cases.

6. **Keep the 2016 "never attended" label for the 872 students whom the 2013 Update recorded as taking postsecondary classes?**

   * **Problem:**
     - 872 rows labelled No (20% of the 4,280 No rows) were recorded by the 2013 Update as taking postsecondary classes on 1 November 2013, inside the label's window (ever attended by the end of February 2016); 726 of them held a high-school credential then and 656 of these named the level of a school.
     - The 2016 question does not show the 2013 school, so its No is no deliberate correction, but NCES documents a 2013 answer given before 1 November as a plan, not attendance, and 584 of the 656 answered before then and 277 through a parent.
     - Neither report is authoritative: the label is NCES's published critical item, which NCES's own editing left unchanged on all 872 rows, and only 72 of the 656 rest on a report of actual attendance.
   * **Background:**
     - The 2016 item (S4 B12, `S4EVRATNDCLG`) asks "Did you attend any college or trade school between the time you [received your high school diploma / GED / ... / last attended high school] and February 2016?" and excludes enrolment during high school; its only fill is the credential (second follow-up student instrument, NCES, February 2018).
     - The 2013 Update asked whether the student was taking postsecondary classes on 1 November 2013 (`S3CLASSES`, imputed `X3CLASSES`) and at which school (`S3CLGLVL`, its level); NCES notes that those who answered before 1 November "planned to be attending", those after "were reporting actual attendance" (`X3SQDATENOV1`).
     - 146 of the 872 had no credential by the 2013 Update, so their classes may be dual enrolment, which the 2016 item excludes; the 2013 record exists only for 2013 respondents, so the No rows of students who skipped the 2013 Update cannot be checked.
   * **Effect on the task:** the 872 sit in the class the use case acts on (students unlikely to enrol); if most of them did enrol, they blur that class, and if their 2013 answer was a plan they did not carry out, they are the students a programme most wants to find; the model already ranks them between the classes.
   * **Experiments:** the 872 by how the 2013 answer was given (mediator, cross-tab of the 2013 Update's date and respondent on the shipped rows):

     | Set | Rows | 2013 answer before 1 Nov (a plan) | on or after 1 Nov (attendance) | answered by a parent |
     |---|---|---|---|---|
     | all contradicted No rows | 872 | 780 | 91 (1 date missing) | 359 |
     | with a credential and a named school level | 656 | 584 | 72 (44 answered by the student) | 277 |

     Share answering No in 2016 among students with a credential who named a school in 2013, by when and by whom the 2013 answer was given (mediator); it does not depend on the date:

     | 2013 respondent | before 1 Nov | on or after 1 Nov |
     |---|---|---|
     | student | 7.2% (4,675) | 7.0% (626) |
     | parent | 4.9% (5,044) | 6.1% (461) |

     ROC AUC, LightGBM, the 9 shipped school-grouped splits (devil's advocate); the first round did not compare the label with the 2013 Update:

     | Measure | Second round |
     |---|---|
     | shipped labels | 0.8859 ± 0.0020 |
     | the 872 recoded to Yes, model trained on them | 0.8971 ± 0.0009 (paired +0.0111 ± 0.0014) |
     | shipped model, the 872 left out of the test folds | 0.9078 ± 0.0013 |
     | mean out-of-fold P(Yes): Yes rows / the 872 / other No rows | 0.872 / 0.607 / 0.409 |

   * **Consistency:** no earlier decision recodes a survey's label from an earlier round of the same survey; the ELS sibling's second round checked its label against the codebook (imputed and coarsened degree dates) and keeps it with notes.
   * **Panel:** the devil's advocate and the critic recode the 656, since the label's own window contains November 2013 and a repair from the origin ranks above a note[^s6-ladder]; the advocate keeps the label with a note, since the 2016 item is the study's critical item and a recode repairs only 2013 respondents, whose response follows the engagement the features carry; the critic made the call turn on whether the 2016 interview showed the 2013 school; the mediator read the instrument (it does not), then found the 2013 record is mostly plans and proxies, and keeps the label with a note.
   * **Reflection:** a question nobody asked: the first round read the 2013 and 2016 rounds only to keep them out of the features and never compared the label with the source's earlier record of the same outcome[^s6-use5].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 2016 label, with a notes bullet giving the counts | 17,266 rows, 12,986 Yes (after issue 5 dropped 57 Yes rows) | the source's critical item as NCES released it; no label of ours | 872 No rows contradict an earlier record, which the note states |
     | B | Recode to Yes the 72 with a credential and a named school who answered the 2013 Update on or after 1 November | 13,058 Yes | repairs only rows with a report of actual attendance inside the window | a label of ours; only 2013 respondents can be repaired |
     | C | Recode to Yes the 656 with a credential and a named school | 13,642 Yes | the repair the devil's advocate and the critic proposed | 584 of them are plans made before November and 277 a parent's answer; replaces the critical item with a weaker record |
     | D | Drop the 872 (implemented) | 16,394 rows (16,451 before issue 5 dropped 57 Yes rows) | no contested label | removes only No rows on a later answer, so it selects on the outcome |

   * **Recommendation:** A with the note: the 2016 answer is the student's own full history and NCES's published item, while the 2013 record is for most of these rows a plan or a parent's proxy; B is the narrow repair if you want the 72 rows with reported attendance fixed; not C, not D. **Decision:** A, B, C or D?

   **Notes for the AI:** on A, add to the notes after the target bullet: "872 No rows (20% of the No class) were recorded by the 2013 Update as taking postsecondary classes on 1 November 2013 (`X3CLASSES`); 780 of them answered before that date, which NCES documents as a plan, and 359 through a parent; the 2016 item asks about attendance after high school and does not show the 2013 school, and NCES left the label unchanged, so it stays as released (review issue 6, A)". On B, read `X3HSCRED`, `S3CLASSES`, `S3CLGLVL` and `X3SQDATENOV1` by name in `_load_raw`, in `_clean` step 1 set the target to Yes where it is 0 and `X3HSCRED == 1`, `S3CLASSES == 1`, `S3CLGLVL > 0`, `X3SQDATENOV1 == 2` (72 rows), then drop the four columns, and write the recode with its counts into the target bullet; on C the same without the `X3SQDATENOV1` condition (656 rows); on D drop the 872 rows (`X3CLASSES == 1` and target 0). On B, C or D re-run `dataset check`, the leak and task probes, and add a CC line and a CHANGELOG entry citing review issue 6.

   **Andrej (2026-12-12, change):** Option D: Drop the 872. It seems clear that this is a late answer issue and since we have enough samples in general we can just drop those.

   **Resolved (2026-12-12, Andrej):** D. `X3CLASSES` is read by name and the 872 rows labelled No with `X3CLASSES`
   = 1 (taking postsecondary classes on 1 November 2013) are dropped in `_clean` step 1, with an assert on the count,
   then the column with the other non-features; the count is the same after issue 5's drop, since those 57 were all
   Yes. All 872 are No (20.4% of the 4,280 No rows); the No rows of the 804 students who did not answer the 2013
   Update cannot be checked and stay; a "Rows" bullet gives the reason and these facts. 16,394 students, 12,986 Yes
   (79.2%), 3,408 No, 934 schools (1 to 143 students, median 17), 1,981 features. ROC AUC (LightGBM, the
   school-grouped splits): 0.888 with the 872, 0.910 with them left out of the test folds only, 0.913 on the new
   splits without them.

   [^s6-ladder]: principles.md, "The remedy ladder": repair from the origin; fix the definition; keep it with a documented note; exclude the dataset. **PROV-13** (Must): repair or rebuild from the origin when it has the clean data.
   [^s6-use5]: **USE-5** (Must): predict what the actor would act on; "check how the source built its label before accepting it."

7. **The grades 9 to 11, read from transcripts collected in 2013-14: repair the zero credits and the post-point GPAs, keep them with a note, or drop them?**

   * **Problem:**
     - The six grade columns come from transcripts the study collected in 2013-14, after the prediction point, and whether a grade is missing records that collection (the missing flag of the 11th-grade GPA alone scores ROC AUC 0.582); the first round cleared it by a null score gap, without a curator decision and without a note[^s7-leak10].
     - A missing grade is often coded as 0 credits, not as missing: 1,716 rows carry 0 11th-grade credits with the GPA missing, at 48% Yes against 79% for the rest, and 559 of them were still at their base-year school in spring 2012, so the shipped spring-2012 status does not explain them.
     - 113 students in 9th or 10th grade in spring 2012 carry an 11th-grade GPA, earned after the point.
   * **Background:**
     - 0 credits with a missing GPA means the transcript the study pulled in 2013-14 holds no course of that grade (for a transfer, possibly a later school's transcript); a district holds the real credits[^s7-clean10].
     - After a repair, what remains is whether a transcript was pulled at all; no earlier source holds the grades to fill it from.
     - The ELS sibling's issue 4 asks the same question of a column read from a later round, whose missingness marks the 2006 interview.
   * **Effect on the task:** a missing grade or a zero credit tells the model, slightly, that the study found no transcript for the student in 2013-14, a fact after the point that goes with not enrolling; a district at the end of 11th grade has the grades of the students it enrols, and the 113 GPAs describe a year the student had not yet taken.
   * **Experiments:** the zeros by grade (critic, on the shipped rows):

     | Grade | 0 credits, GPA missing | Yes rate | credits missing | Yes rate | Yes rate, rest |
     |---|---|---|---|---|---|
     | 9th | 518 | 0.681 | 847 | 0.685 | 0.760 |
     | 10th | 1,153 | 0.529 | 847 | 0.685 | 0.775 |
     | 11th | 1,716 | 0.480 | 847 | 0.685 | 0.791 |

     Recorded (first round) against the second round; ROC AUC, LightGBM, school-grouped folds (3 folds for the claim auditor and the critic, the 9 shipped splits for the task gamer):

     | Measure | Recorded | Second round | Source |
     |---|---|---|---|
     | Rows missing one of the six; Yes rate | 16.8%; 0.557 against 0.792 | holds | claim auditor |
     | Missing indicator added to all features | +0.000 trees, +0.003 logistic | 0.8862 against 0.8866 | claim auditor |
     | Missing flag added to the model without the grades | not run | +0.0008 | task gamer |
     | Missing flag of the 11th-grade GPA alone | not run | 0.582 | column auditor |
     | Zero-credit flag alone | not run | 0.573 | critic |
     | Zeros set to missing | not run | -0.0013 ± 0.0021 | critic |
     | The six columns dropped | not run | -0.0040 | task gamer |
     | 11th-grade GPA of students in 9th or 10th grade in 2012 | not checked | 113 rows (106 of 234 tenth graders, 7 of 32 ninth graders), Yes rate 0.35 | column auditor |

   * **Consistency:** the ELS sibling's issue 4 (open) is the same question, with the repair as its recommendation too; decide both together; a column read later stays with a note only when the traceable part shows nothing, and that is a curator's call, never a default[^s7-leak10].
   * **Panel:** the critic and the blind reviewer found the zero credits independently (the blind reviewer counts 1,770 zeros, 576 of them at the base-year school, before requiring a missing GPA); the critic asks for the repair, the mask of the 113 and a note on the rest; the advocate first argued for a note only, since the missingness follows the spring-2012 status, then conceded the repair once the zeros were shown; the precedent checker asks for one curator issue mirroring the ELS sibling's; the mediator takes the repair, since a shown mechanism is not cleared by a null score gap.
   * **Reflection:** evidence missing: the first round's test looked only at missing values and never saw the zeros, and a decision that changes the inputs was closed by the panel without a curator decision.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep as is, no note | six columns with their gaps and zeros | no change | a 2013-14 recording ships unstated; zeros stand for missing transcripts |
     | B | Repair, plus a note on the rest (implemented) | credits set to missing where that grade's GPA is missing; the 11th-grade GPA and credits masked for the 113; a potential-leak note on whether a transcript was pulled | removes the zero artefact and the post-point GPAs; a repair from the origin | the remaining missingness still marks the 2013-14 collection |
     | C | Keep, with the note only | data unchanged; the note gives 0.582, 0.573 and the null gaps | data unchanged; the mechanism stated | the zeros and the 113 post-point values stay |
     | D | Drop the six columns | 1,973 features; ROC AUC -0.004 | no 2013-14 trace | loses the grades a district holds |

   * **Recommendation:** B: a repair ranks above a note, and what remains after it is stated; the ELS sibling's issue 4 recommends its repair for the same reason, so mark the two alike. **Decision:** A, B, C or D?

   **Notes for the AI:** on B, in `_clean` after step 4 (numbers, before decoding), set `X3TCRED9TH`, `X3TCRED10TH`, `X3TCRED11TH` to missing where the GPA of the same grade is missing, and set `X3TGPA11TH` and `X3TCRED11TH` to missing where `S2GRD1112` is the 9th- or 10th-grade code (check the value labels); rewrite the grades bullet with the counts (1,716, 113) and add "Potential leak, kept on purpose: whether a transcript grade is missing records the study's transcript collection of 2013-14, after the prediction point (the 11th-grade GPA's missing flag alone scores ROC AUC 0.582; a missing indicator adds nothing: 0.8862 against 0.8866); no earlier source holds the grades (review issue 7, B)". On C, only that note, with the zero-credit flag (0.573) and the 113 named. On D, remove `GRADES` from `_load_raw` and the bullet. On every option re-run `dataset check` and the leak probe, and add a CC line and a CHANGELOG entry citing review issue 7; the ELS sibling's issue 4 consistency line is corrected in its record.

   **Andrej (2026-12-12, change):** Option B: Repair, plus a note on the rest.

   **Resolved (2026-12-12, Andrej):** B. In `_clean` after the reserve codes: the credits of a grade are missing where
   they are 0 and that grade's GPA is missing ("did not attempt"): 514, 1,137 and 1,683 students in grades 9, 10 and
   11 on the new rows (1,716 in 11th grade before issue 5's drop); the 39, 56 and 52 students with a GPA coded
   "missing" (-9) but real credits keep their credits, since their zeros are not the artefact. The 11th-grade GPA
   (113 values) and credits of the 264 students in 9th or 10th grade in 2011-12 (`S2GRD1112` codes 1 and 2) are
   missing. The grades bullet gives the counts, and a "Potential leak, kept on purpose" bullet states the rest: 17.3%
   of the rows miss one of the six (Yes rate 0.546 against 0.795); the 11th-grade GPA's missing flag alone scores ROC
   AUC 0.590 after the repair (0.582 before). The ELS sibling's issue 4 (decided B the same day) mentions this
   decision in its consistency line.

   [^s7-leak10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point; out: missingness that encodes the outcome. Its later-pull clause (onlinenewspopularity) keeps a column read later with a note only when the traceable part shows nothing, a case-by-case judgment of the curator, never a default.
   [^s7-clean10]: **CLEAN-10** (Should): convert proxy missing values to real missing values when the encoding can be inferred from the description and the context. principles.md, "The remedy ladder": repair from the origin before a note.

8. **Tag the split `L-FORCED.groups` (`ForcedGroupedFromTemporal`) like the ELS sibling, instead of `L-PLACE.groups` (`UnseenGroup`)?**

   * **Problem:**
     - Walked from the record's type `Survey`, the split tree does not reach `L-PLACE.groups`: schools the survey did not sample lie inside HSLS:09's national coverage, which the tree sends to the Fill-in step, and a programme screens later cohorts, which with one cohort predicted at one point ends at the forced leaf `L-FORCED.groups`[^s8-split36].
     - The use case names no unsampled schools, only the time basis does, and a group column alone does not make a transfer[^s8-transfer].
     - Folds and scores stay the same (whole schools held out, 3 x 3); the tag and the README's time-basis line change, and a forced leaf puts to you whether to decline the risk of a forced split.
   * **Background:**
     - The tree's Survey branch sends "people or places the survey did not sample, inside what it covered" to the Fill-in step; only "groups or places outside what the survey covered" go to the Place step; HSLS:09 sampled US schools with 9th and 11th grades nationally.
     - Fill-in asks whether the cases to predict are later; they are (later cohorts), so the walk goes to the Order step, and with one cohort predicted at one point (`Samples: One Moment`) to the Forced step and its groups leaf.
     - The ELS sibling ships `L-FORCED.groups` on the same structure (one NCES school-sampled cohort, outcome read at one later round, students grouped by school).
     - The forced-split risk question[^s8-risk]: for declining it, the model would meet cohorts more than 10 years later (enrolment and aid policy have moved since 2016, and the pandemic moved them again); against, the relation of grades, plans and SES to enrolment is long-standing, and the ELS sibling ships on the same footing; no agent recommends retiring.
   * **Effect on the task:** none on the folds or the scores; the README then says the test holds out whole schools as the unit a programme meets new, with a later cohort untested, instead of claiming schools the survey did not sample.
   * **Experiments:** the split as shipped (group probe; split auditor, on all 17,323 rows); no number changes on a retag:

     | Check | Result | Source |
     |---|---|---|
     | ROC AUC, random against school-grouped | 0.886 against 0.886 | group probe |
     | Schools on both sides of a fold | 0 of 934 | split auditor |
     | School answer patterns (5 or more students) spanning two keys | 0 of 905 | split auditor |

   * **Consistency:** the ELS sibling ships `L-FORCED.groups` (decided 2026-11-30 under "Align the split", issue 1 B); `in_vehicle_coupon_recommendation` moved to a forced leaf (Andrej, 2026-11-18); the ELS second round's text fix that explains the difference by the actor is reworded on B to "the same forced leaf as HSLS".
   * **Panel:** the split auditor and the precedent checker walked the tree independently and reached `L-FORCED.groups`; the critic asks for the retag; the advocate keeps the tag, since the ELS second round said the actor (a programme going to new schools) sets the siblings apart, and concedes that a strict reading of the Survey branch lands on Fill-in, not Place; the mediator rules the leaf falls and takes the retag.
   * **Reflection:** a question nobody asked: the first round tagged the split from the use case's wording (new schools) without the Survey branch's question whether those schools lie inside the survey's coverage.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep `L-PLACE.groups` / `UnseenGroup`, as a listed departure with a reason | same folds; a departure in the split comment and the tree's list of definitions that ship another split | no change | no walk of the tree reaches it; differs from the ELS sibling on the same facts |
     | B | Retag `L-FORCED.groups` / `ForcedGroupedFromTemporal` (implemented) | same folds; time basis "one cohort predicted at one point; whole schools held out; not tested: a later cohort" | follows the tree and the sibling | a forced leaf: you answer whether to decline its risk |
     | C | `L-FILL.whole` / `RetrospectiveFillIn` | same folds | matches the reading of unsampled schools inside coverage | fills in the 2009 cohort's outcomes, which are all known, against the screening use case |

   * **Recommendation:** B: it is where the tree leads from the record's facts and matches the ELS sibling; the forced-split risk is yours to decline, and no agent recommends it. **Decision:** A, B or C (and on B: keep the forced split, or decline its risk)?

   **Notes for the AI:** on B, set `split_leaf = "L-FORCED.groups"` and `time_basis = TimeBasis("ForcedGroupedFromTemporal", "one cohort (9th grade in fall 2009) predicted at one point, the end of 11th grade; the use case screens later cohorts, which cannot be tested, so whole schools are held out as the unit a programme meets new. Not tested: a later cohort.")`, rebuild the README, record the answer to the forced-split risk question in a CC line, and reword the ELS sibling's time-basis text (its second round's text fix 4) to "the same forced leaf as HSLS". On A, write the reason into the split comment and the tree's "Definitions that ship another split" section for a reviewer to confirm. On C, `split_leaf = "L-FILL.whole"`, `TimeBasis("RetrospectiveFillIn", ...)`. On every option re-run `dataset check`, and add a CHANGELOG entry citing review issue 8.

   **Andrej (2026-12-12, change):** Option B: Retag L-FORCED.groups / ForcedGroupedFromTemporal.

   **Resolved (2026-12-12, Andrej):** B. `split_leaf = "L-FORCED.groups"`, time basis `ForcedGroupedFromTemporal`
   ("one cohort (9th grade in fall 2009) predicted at one point, the end of 11th grade; the use case screens later
   cohorts, which cannot be tested, so whole schools are held out as the unit a programme meets new. Not tested: a
   later cohort."); the README is rebuilt. The folds are unchanged in kind (whole schools held out, 3 x 3). The mark
   does not decline the forced split's risk, so the forced split ships. The ELS sibling's time-basis text already
   says its schools are held out "as in the NCES sibling"; the wording "the same forced leaf as HSLS" the notes
   ask for there is left for the ELS record, since it is no part of the ELS mark.

   [^s8-split36]: **SPLIT-36** (Should): a definition's split is decided by walking the decision tree in split_tree.md from its record's data collection type; split_tree.md, Survey branch `[SUR.meets]`: "people or places the survey did not sample, inside what it covered → Fill-in step".
   [^s8-transfer]: splits.md (UnseenGroup): "The source or the use case names the transfer; a group column alone does not make one."
   [^s8-risk]: split_tree.md, `[FORCED.risk]` (Andrej, 2026-11-19): a person may decline the risk of temporal leakage for a forced split where the domain makes a shift likely; an agent answers no and may flag the question with the facts for and against.

**Review panel:** ship as decided (third-round mediator, 2026-12-13): every decision stands; the drops raise ROC AUC by changing which rows are tested, not through a channel, and the 146 of the 872 without a high-school credential score as ordinary No rows when put back (0.9143 against 0.9131). Second round: ship after changes (second-round mediator, 2026-12-12): issues 1 B, 3 B and 4 A stand on reruns; for the mediator, issue 2 falls for the 57 students who started college in 2011, under the amended rule on labels already known (issue 5); new: the 872 No labels the 2013 Update contradicts (issue 6), the transcript block with its zero credits (issue 7) and the split leaf (issue 8); the task gamer and the blind reviewer found no leak. First round: ship after changes (mediator). Claim audit: 30 claims, 24 hold, 2 refuted (the reserve-code masking and the two checklist rows resting on it; fixed), 2 partly wrong in wording (fixed), 2 untested. Blind review: include with changes; main concern the masked negative values (fixed). Task gamer: nothing beyond the noise of ±0.003. Debate: agreed on the masking fix, the wording, the scales and the school split; the grades 9 to 11 settled by the mediator's test (added); disputed: the input policy (issue 1); the split and race and sex differ only from the ELS panel (issue 1); the 263 early starters (issue 2), religion (issue 3).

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

<details><summary>Second round 2026-12-12: Mediator</summary>

**Verdict: ship after changes.** No leak; the task is real (LightGBM 0.886, best single feature 0.767, dummy 0.5).
Four issues for the curator (5-8), the rest changes without a decision and text fixes.

**Agreed by both sides (ruled, not re-argued)**

* Issues 1 B, 3 B and 4 A stand.
* Issue 2 falls for the 57 starts of 2011 (SEL-7 as amended 2026-11-29); the 206 of 2012 are the curator's call (issue 5).
* `Selection Bias` marker plus one `fit_reason` clause on 2016 nonresponse (change now).
* CLEAN-14: add the missing scale families (change now).
* Transcript grades: one curator issue mirroring ELS issue 4 (issue 7).

**The three disputes, settled**

**(1) The 872 contradicted "No" labels: the documentation answers the critic's test, and a second fact decides**

The critic's test was whether the 2016 interview showed the 2013 institution before asking (respondent rule 2b).

**Fact 1 (instrument, item S4 B12, `S4EVRATNDCLG`):** the question is "Did you attend any college or trade school
between the time you [received your high school diploma / GED / ... / last attended high school] and February 2016?",
with "Do not include: ... [Your/Any college or trade school enrollment during high school.] [Your adult high school
completion program.]". Its only fills are the credential type; it does not show or confirm a 2013 institution. Rule 2b
(documentation 2018-140, section 3.5) is a data-processing criterion for counting a case as a respondent, not a screen
shown before the item. So the 2016 "No" is **not** a deliberate correction of a displayed 2013 school. On the critic's
own test this points to B.

**Fact 2 (decisive, NCES's own note and the data):** the instrument's note on `S4ATNDCLGAPP` says 2013 Update
respondents who named an institution "planned to be attending that institution on November 1, 2013. Respondents who
responded to the 2013 Update after that date were reporting actual attendance" (`X3SQDATENOV1`). Cross-tab on the
shipped rows:

| Set | Rows | 2013 answer before 1 Nov 2013 (a plan) | on/after 1 Nov (attendance) | answered by a parent |
|---|---|---|---|---|
| all 872 contradicted No | 872 | 780 | 91 (1 missing) | 359 |
| B set (credential, named level, `S3CLASSES` = 1) | 656 | 584 | 72 | 277 (44 of the 72 by the student) |

And the contradiction rate does not depend on the date: among B-eligible 2013 answers, the 2016 No share is 7.2%
(student, before) vs 7.0% (student, after), 4.9% vs 6.1% (parent). So the 2013 record is, for 89% of the 656, a plan
made before November, for 42% a parent's proxy, and only 44 rows are a student's own report of attendance on
1 November. The 2016 item is the student's own full history. Neither report is authoritative; B would replace the
study's critical item with mostly plans and proxies (our construction from a weaker record, PROV-13 origin is the 2016
item). The critic's case rested on "the source's own record says they attended", and that holds for 72 rows, not 656.

**Ruling:** a curator issue (new finding, label quality, never decided; issue 6). Recommendation **A with a note**
giving the counts; B' (recode the 72 with an after-1-November report) is the narrow repair a second curator could take;
B (656) is not recommended. The advocate's asymmetry argument (B repairs only 2013 respondents) adds to this but does
not decide it.

**(2) Leaf: `L-PLACE.groups` is not reachable; `L-FORCED.groups` (tag only)**

split_tree.md, Survey branch `[SUR.meets]`: "people or places the survey did not sample, inside what it covered →
Fill-in step"; only "groups or places outside what the survey covered → Place step". HSLS:09 is a national sample of
US schools with 9th and 11th grades, so a district's unsampled school is inside coverage; Fill-in then sends later
cohorts to the Order step and, with one cohort and `Samples: One Moment`, to the Forced step → `L-FORCED.groups`. The
general line "a use case that meets both another place and a later time takes the place step" does not override the
Survey branch's inside/outside split. The ELS mediator's reason ("a programme going to new schools") at best reaches
Fill-in, never Place; the advocate concedes this. Two auditors walked it independently to the same leaf.

**Ruling:** the leaf falls (a definition choice, not a curator decision). It goes to the curator (issue 8) because a
forced leaf needs a reviewer and FORCED.risk is a person's question (SPLIT-36). Recommendation: retag; folds and scores
unchanged.

**(3) Grades remedy: repair, not note only**

The critic's fact holds and the blind reviewer found it independently: 1,716 rows carry 11th-grade credits = 0 with the
GPA missing (Yes 0.48 against 0.79 for the rest and 0.685 for coded-missing credits); 559 of them were still in their
base-year school in spring 2012, so the spring-2012 status (`X2ENROLSTAT`) does not explain them. A 0 there means "no
course of that grade on the transcript pulled in 2013-14", a recording artefact that separates the classes for a
non-target reason; it is not a credit count a school holds. Setting it to missing is a cleaning repair from the origin
(remedy ladder: repair before note); the model effect is null (-0.0013 ± 0.0021), which neither argues for nor against
it (a null gap never clears a shown mechanism). The 113 rows with an 11th-grade GPA earned after the point (9th or
10th grade in spring 2012) are post-point values: mask them. What remains (whether a transcript was pulled, flag
alone 0.582) keeps a `Potential leak, kept on purpose:` note.

**Ruling:** issue 7, recommendation repair + mask + note.

**Past decisions**

| Decision | Ruling | One line |
|---|---|---|
| Issue 1 B: whole schools held out, all 2009/2012 columns | **stands** | grouped 0.886 = random 0.886, 0 schools across folds, 0 of 905 school patterns span two keys; actor list + grades 0.8684 vs 0.8861 (paired -0.0177 ± 0.0006): `fit_reason` numbers only |
| Issue 2 A: keep all 263 early starters | **falls** (57 of 2011), reopen for the 206 | SEL-7 as amended 2026-11-29 drops a source-named group whose label may be known; the 57 started before the point; the record's "slightly easier" is the reverse (0.8908 without them vs 0.8861) |
| Issue 3 B: religion dropped | **stands** | added back +0.0003 ± 0.0005; a free call, nothing measurable |
| Issue 4 A: race kept | **stands** | race alone -0.0006 ± 0.0004; no law changed; matches ELS 3 A; cite the law read (text) |
| Target `S4EVRATNDCLG` as is (undebated) | **weakened → issue 6** | 872 No rows contradict the 2013 Update; see dispute 1 |
| Leaf `L-PLACE.groups` / `UnseenGroup` (undebated) | **falls → issue 8** | Survey branch sends inside-coverage schools to Fill-in, not Place |
| Grades 9-11 with their gaps (panel, no CC line) | **weakened → issue 7** | zero credits hide the missingness; 113 post-point GPAs |
| Rows: 6,168 nonrespondents dropped | stands, marker added (change now) | GPA 2.59 vs 2.88; P(Yes) 0.632 vs 0.753 |
| Scale ordering (423 columns) | stands, extended (change now) | ~119 pure scales + 52 with "Not applicable" unordered |
| Metric `roc_auc` fallback | stands, reason rewritten (text) | paper readable: accuracy, macro P/R/F1, ROC AUC on a 3-class low-SES target |
| Fit `approximate` | stands, numbers fixed (text) | gap 0.018, not 0.012 |
| Licence CC0, sources | stands | data.gov `cc-zero` re-checked by the claim auditor |

**Issues for the curator**

**5. Drop the students whose college start falls before the prediction point? (reopens issue 2, A, Andrej 2026-11-30)**

* Problem: 57 students first attended in 2011, so their label was Yes before the end of 11th grade; SEL-7 (Must,
  amended 2026-11-29, the day before issue 2) drops a group the source names whose label may already be known. 206
  more started in 2012, year only (`X4PS1START` month 00).
* Numbers: recorded "slightly easier", Yes rates 0.37-0.68 by marker; second round: without the 263, 0.8902 tested /
  0.8908 trained and tested, against 0.8861 (DA); only 19 of the 263 carry the early-admission marker.
* Options: A keep all 263 with a note (implemented); **B drop the 57 of 2011, keep the 206 with the note (17,266
  rows)**; C drop all 263 (17,060 rows).
* Recommendation: B (both sides). C is the curator's call if he reads the 2012 starts as mostly before June; the data
  cannot tell.
* Reflection: a rule changed the day before the decision and was not weighed; the review's context notes filed SEL-7 as a
  sensitive-attribute rule. Precedent: `pheochromocytoma_paraganglioma_metastasis` issue 4 B (11-29).

**6. Keep the 2016 "never attended" label where the 2013 Update reported postsecondary classes?**

* Problem: 872 No rows (20% of the No class) have `X3CLASSES` = Yes for 1 November 2013; 726 held a credential, 656
  named a level. The 2016 item (S4 B12) asks about attendance after the credential and does not show the 2013 school;
  but 780 of the 872 (584 of the 656) answered in 2013 before 1 November, which NCES documents as a plan, and 359
  were answered by a parent.
* Numbers: recode 872 → +0.0111 ± 0.0014 paired (DA; the model agreeing with a label it half-predicts, OOF 0.607);
  2016 No share among B-eligible 2013 answers 7.0-7.2% (student) regardless of the answer date.
* Options: **A keep with a notes bullet giving the counts (implemented without the note)**; B' recode to Yes the 72
  with a credential who answered on or after 1 November (actual attendance); B recode the 656; D drop the 872 (selects
  on the outcome).
* Recommendation: A with the note; B' is the defensible narrow repair; not B, not D.

**7. The transcript block (grades 9-11 from 2013-14): repair, note or drop? (mirrors ELS issue 4)**

* Problem: whether a transcript grade is missing is a 2013-14 fact (flag alone `X3TGPA11TH` 0.582); 1,716 rows code a
  missing 11th grade as 0 credits (zero flag 0.573), 559 of them at their base-year school; 113 rows carry an
  11th-grade GPA earned after the point. The first round cleared it by a null gap with no curator words.
* Numbers: missing indicator 0.8866 vs 0.8862 (claim auditor), +0.0008 (task gamer); zeros to missing -0.0013 ±
  0.0021 (critic); drop the six columns -0.004 (task gamer).
* Options: A keep as is, no note (implemented); **B credits to missing where that grade's GPA is missing, mask
  `X3TGPA11TH`/`X3TCRED11TH` where `S2GRD1112` is 9th or 10th grade, plus a `Potential leak, kept on purpose:` note
  for the remaining missingness (0.582 flag, null gaps)**; C keep with the note only; D drop the six columns.
* Recommendation: B (repair before note). Same treatment as ELS issue 4 (B there is also the repair); decide both
  together.

**8. Leaf: `L-PLACE.groups` / `UnseenGroup`, or `L-FORCED.groups` / `ForcedGroupedFromTemporal` like ELS?**

* Problem: from `Survey`, unsampled US schools are inside HSLS:09's coverage → Fill-in → Order → Forced; no walk
  reaches Place. The `use_case` names no unsampled schools; only the time basis does.
* Numbers: none change (same 3 x 3 school folds, 0.886).
* Options: A keep `L-PLACE.groups` (implemented) as a listed departure with a reason; **B retag `L-FORCED.groups`,
  `ForcedGroupedFromTemporal` ("one cohort predicted at one point; whole schools held out; not tested: a later
  cohort")**; C `L-FILL.whole` (contradicts the screening use case).
* Recommendation: B; FORCED.risk (decline a forced split for a cohort 10+ years old?) is the curator's question, no
  agent recommends retiring. On B, reword ELS's time-basis text fix 4.
* Reflection: the first round tagged from the actor's wording without the Survey branch's inside/outside question.

**Changes now (no decision)**

1. `Selection Bias` marker on the record and one `fit_reason` clause: only 2016 respondents, who skew toward enrolment
   (GPA 2.88 vs 2.59 for the 26% who did not; P(Yes) 0.753 vs 0.632).
2. CLEAN-14: add the missing families to `SCALE_FAMILIES`, "Not applicable" into `UNKNOWN_LEVELS` for the teacher and
   counselor families; watch the unused "no parent in household" levels and families that list "Very" first; re-run
   `dataset check`.

**Task gamer and blind reviewer, mapped**

| Finding | Rule | Note in the definition | Status |
|---|---|---|---|
| Row-order neighbour label, -0.0002 | LEAK-9 | none needed | not an issue |
| Within-school smoothing, -0.0050 | SPLIT-24 | none needed | not an issue |
| X3 missing flag, +0.0008 | LEAK-10 | no `Potential leak` note exists | new → issue 7 |
| Zero credits stand for a missing transcript (blind reviewer) | LEAK-10, CLEAN-10 | none | new → issue 7 |
| Label and sample undocumented (blind reviewer) | USE-5 | notes cover the source variable; nonresponse → change now 1 | covered |

**Text fixes**

1. `fit_reason`: 0.868 against 0.886 (one build; gap 0.018), not "0.868 against 0.880 with the grades".
2. Protected-attribute numbers: 0.8866 with, 0.8858 without sex and race, 0.8860 race alone removed (-0.0006); the race
   note names the law read (Title VI; SFFA concerns admissions).
3. Metric reason: the paper is readable (403 gone); He et al. report accuracy, macro P/R/F1 and ROC AUC on a 3-level
   status for 5,223 low-SES students; fallback stands.
4. `use_case`: "a 3-level status (none, 2-year or less, 4-year) on a low-SES subset", not "2-year or 4-year".
5. TP-11 note: low-SES quintiles, grouped OOF ROC AUC 0.836 against He et al.'s RF 0.856 (3-class, SMOTE before CV);
   passes.
6. Answer timing "6% to 29%", not "10% to 29%".
7. Target bullet: 1,505 Yes are logical inferences (`S4EVRATNDCLG_I`).
8. Population note: 1,042 rows were not juniors in school in spring 2012 (dropouts, home-schooled, early graduates,
   out of scope); kept.
9. Issue 2's text: "slightly harder", not "slightly easier".

**ELS sibling (`els2002_bachelors_attainment`)**

* Text fix: issue 4's Consistency line "the HSLS sibling has no entry column read from a later wave" is wrong; HSLS
  reads six transcript columns from the 2013-14 round (flag 0.582), decided in HSLS issue 7, mirror the remedy. Same
  for the ELS mediator's line "issue A is ELS-only, since HSLS has no 2006-style entry column".
* Text fix: the ELS time-basis fix 4 ("differs from HSLS's `L-PLACE.groups` because of the actor") is rewritten on
  HSLS issue 8 B to "the same forced leaf as HSLS".
* Selection Bias: yes, ELS needs the same check. Every ELS row needs a 2012 (F3) response, and its mediator already
  asks for a note that 2012 nonresponse may depend on the outcome; measure the dropped nonrespondents against the kept
  rows as here and, if they skew, add the marker and the `fit_reason` clause, so the two records match.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict:** all four decisions stand, and so do the definition's undebated choices. One validity problem nobody
looked at is confirmed. For 872 rows labelled "never attended college", the source's own 2013 Update says the student
was taking postsecondary classes in November 2013 (USE-5). There are also four text fixes, one of them the TP-11 note
that the ELS sibling is getting.

Models: LightGBM with 300 trees, colsample 0.5. Folds are StratifiedGroupKFold on the rebuilt `school`, 3 repeats x 3
folds, on the frame built by the definition's own `_load_raw` and `_clean` (17,323 x 1,979). The shipped frame scores
ROC AUC 0.8861 ± 0.0018 (se over 9 folds). The second-round group probe gives 0.886.

**Part 1: overlooked problems (confirmed)**

**1. 872 "No" labels contradict the source's 2013 Update (USE-5 Must: check how the source built its label)**

**Problem.** The label is `S4EVRATNDCLG`, the 2016 answer to "ever attended college by the end of February 2016". For
872 kept students the answer is No (0). In the 2013 Update, the same students said they were taking postsecondary
classes as of 1 November 2013 (`S3CLASSES` = Yes for 866; the imputed `X3CLASSES` = Yes for all 872).

* 764 of them named the institution. Its IPEDS level is on the file (`S3CLGLVL`: 474 at a 2-year, 237 at a 4-year and
  53 at a less-than-2-year school).
* 669 said full-time or part-time (`S3CLGFT`).
* 726 had a high-school credential by then (`X3HSCRED`).

That is 5.0% of the rows. It is 20.4% of the 4,280 No rows, and 25% of the 3,476 No rows whose student answered the
2013 Update. NCES does not resolve the conflict: `X4EVRATNDCLG` equals `S4EVRATNDCLG` on every kept row, and
`X4PS1START` and `X4PS1LEVEL` are "legitimate skip" for all 872. In the opposite direction NCES did fill in labels:
1,505 Yes labels are logically inferred (`S4EVRATNDCLG_I` = 1, all Yes).

**Evidence:**

| | ROC AUC (9 grouped folds) |
|---|---|
| shipped labels, shipped model | 0.8859 ± 0.0020 |
| the 872 recoded to Yes, model trained on them | 0.8971 ± 0.0009 (paired +0.0111 ± 0.0014) |
| shipped model, the 872 left out of the test folds | 0.9078 ± 0.0013 |
| mean OOF P(Yes): Yes rows / the 872 / other No rows | 0.872 / 0.607 / 0.409 |
| shipped OOF separating the 872 from the other No rows | 0.696 |

**Effect on the task.** One No in five is, by the source's own earlier record, a student who enrolled. The model
already ranks those students between the two classes. The noise costs about 0.011 to 0.022 ROC AUC and blurs the
class the use case acts on (the students unlikely to enrol). This is not a leak: `X3` and `S3` are not features.

**Why the 2016 answer may still be right for some.** For 146 of the 872 the 2013 Update records no high-school
credential, so their classes may have been dual enrolment. The 2016 interview asks for an enrolment history "following
high school" (documentation 2018-140, section 3.2). Another 191 gave "don't know" as their program level and 104 said
"no program, just taking courses". The public file also swaps some 2016 items at undisclosed rates (section 6.9), and
that could account for a part of the 872.

**Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| A | Keep, with a note (implemented in effect, no note yet) | 17,323 rows, labels as the source's critical item | the source's own answer; no construction of ours | a fifth of the No class contradicts the source's 2013 record; the notes say nothing |
| B | Recode to Yes the students with a high-school credential by the 2013 Update who named a postsecondary institution they attended in November 2013 (656 rows; `S3CLASSES` = 1, `S3CLGLVL` > 0, `X3HSCRED` = 1) | label = attended by February 2016 on either report | repair from the source's own record (PROV-13, remedy ladder); "ever attended by February 2016" includes November 2013; it leaves out the dual-enrolment and vague cases | our construction; it fixes only 2013 respondents (804 No rows of 2013 nonrespondents cannot be checked); the label's quality then depends on whether a student answered in 2013 |
| C | Recode all 872 | Yes rate 0.753 to 0.803 | simplest | also recodes 146 likely dual-enrolment cases and the vague answers |
| D | Drop the 872 | 16,451 rows | no constructed labels | removes only No rows on a later answer: selects on the outcome (the issue 2 reasoning) |

**Recommendation:** B, with a notes bullet giving the counts and the reason. If the curator wants the source's label
unchanged, then A with that bullet. D is the one to avoid.

**Reflection.** A question nobody asked. The first round checked the label's imputation (12 rows) and its timing (the
263 early starters). It never compared the label with the source's own earlier report of the same outcome, because
the `X3` and `S3` columns were read only to keep them out of the features. USE-5 already asks for this ("check how the
source built its label before accepting it"). The verification checklist could add one line to say it: when a later
round records the same outcome, cross-tabulate the label against it.

**2. TP-11 was never run or recorded (TP-11 Must; added 2026-11-29, after the review)**

He et al. 2025 is now readable on mdpi.com (the 403 is gone). It works on low-SES students (SES quintiles 1 and 2 with
a biological or step-parent respondent, N = 5,223). Their outcome is the 2016 status in 3 classes (not enrolled,
2-year or less, 4-year), oversampled with SMOTE. Their random forest reports 69.9% CV accuracy (67.73% on the held-out
set) and 0.856 ROC AUC. On our label in the low-SES quintiles 1 and 2 (4,988 rows, 58.7% Yes), our grouped OOF gives
ROC AUC 0.836 and 0.757 accuracy at 0.5 (majority class 0.587). Our score is not above the field's, so the check
passes. The ELS mediator asks for a TP-11 note in ELS (its text fix 5). For the two siblings to match, HSLS needs one
too. **Recommendation:** add the note. **Reflection:** a rule that changed after the review; the review's context notes flagged it and
no one ran it.

**3. Text that is out of date (writing; consistency with the ELS text fixes)**

* The `fit_reason` says "28 columns ... 0.868 against 0.880 for all columns". Both columns of the comparison now have
  the grades, so the gap is larger: actor list plus grades 0.8684, all columns 0.8861, a paired difference of
  -0.0177 ± 0.0006. The fit gap is 0.018, not 0.012.
* The metric reason says the full text "could not be read (MDPI returned 403)". It can be read now. The paper reports
  accuracy, macro precision, recall and F1, and ROC AUC: several metrics, so the fallback still stands (the tension
  row on metrics), but the sentence needs rewriting.
* The `use_case` says He et al. study "enrolment in a 2-year or 4-year college". It is a 3-class 2016 status in a
  low-SES subset.
* Issue 2's "Effect on the task" says the 263 make the task "slightly easier". The test says the reverse: without them
  the AUC is 0.8902 tested and 0.8908 trained and tested, against 0.8861 (see decision 2). The note in `dataset.py`
  makes no such claim, so this is only a record wording point.

**Looked at and found sound**

* **Imputed labels.** 12 `S4EVRATNDCLG` = -9 rows are dropped. `X4EVRATNDCLG_IM` flags exactly those 12. Documentation
  table 37 (12 imputed values of this item) agrees.
* **Logically inferred labels.** 1,505, all Yes, are inferred from the 2016 instrument's own skip logic. They are
  observations. A one-line note would help but is not needed.
* **2016 nonresponse (6,168 dropped).** A model trained on the task predicts P(Yes) 0.632 for the nonrespondents,
  against a task rate of 0.753. Their 2013 attendance is lower too (63% of 2013 answerers against 75%). The survivors
  lean towards Yes. The anomaly note already names this, and a per-student score cannot reweight, so it stays a note.
* **Late first-follow-up answers.** 1,281 kept students answered from August to October 2012, with Yes rates of 0.52
  to 0.61, below the base rate. Nothing in them leaks the outcome.
* **Duplicates.** 0 exact duplicate feature rows. The sibling record `hsls09_secondary_student_achievement` (same
  file, achievement target) is still an unscreened `TBD`. PROV-7 applies only if it is added.
* **Race in the shipped definition (the brief's check of issue 4).** The frame holds 16 race and ethnicity columns,
  student and parents, both rounds (`X1RACE` ... `X2DADRACE`). `dataset.py`'s "Kept as inputs" bullet cites issue 4 A.
  This matches the decision, although the apply folders left no trace.
* **Parent-education codes left unordered** (dtypes probe flags). They carry the "no parent in household" level, which
  the notes' rule keeps unordered. Consistent with the stated rule.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| Issue 1 B, split: whole schools held out | Andrej 2026-11-30 | grouping costs a label-free signal for nothing (gap 0) | group probe (second round) | 0.887 / 0.887 vs gap +0.000, 0.886 | **stands** | SPLIT-4 tension "the right split against the score"; ELS aligned |
| Issue 1 B, inputs: all columns of the 2009 and 2012 rounds | Andrej 2026-11-30 | C: the actor test as ELS (a programme does not hold parent, teacher or school questionnaires) | actor list + grades vs all | 0.868 / 0.880 vs 0.8684 / 0.8861 (paired -0.0177 ± 0.0006) | **stands** (fix the number in `fit_reason`) | CLEAN-22 (Must) against USE-8 (met by naming the gap); the actor differs from ELS's |
| Issue 2 A: the 263 early starters stay | Andrej 2026-11-30 | C: drop all 263, their label partly settled at the point | test without them; train and test without them | "slightly easier" vs 0.8902 / 0.8908 against 0.8861 | **stands**, stronger than argued: they make the task harder, not easier | USE-3, USE-5; a filter on a 2016 answer that removes only Yes rows |
| Issue 3 B: religion dropped | Andrej 2026-11-30 | A: no rule asks for the drop (CLEAN-22) | religion added back | "not measured alone" vs +0.0003 ± 0.0005 | **stands** (a free call: nothing measurable either way; ELS ships no religion) | SEL-1, CLEAN-22 |
| Issue 4 A: race and ethnicity kept | Andrej 2026-12-01 | B: drop as ELS first marked; Title VI and SFFA | race alone removed (16 columns) | "not measured alone" vs -0.0006 ± 0.0004 | **stands**; matches ELS issue 3 A; the shipped frame matches | principles.md tension on a factor the actor may no longer use (no law bars it for outreach; SFFA concerns admissions) |
| Undebated: target `S4EVRATNDCLG` as is | definition | 872 No labels contradict the 2013 Update | cross-tab against `S3CLASSES`; recode | none vs 872 / +0.011 | **weakened** (finding 1) | USE-5 |
| Undebated: any postsecondary, including less-than-2-year | definition | He et al. split by level | counts | ~350 vs 348 Yes at less-than-2-year | stands (the use case offers help to any enrolment) | USE-5 |
| Undebated: 6,168 nonrespondents and 12 imputed labels dropped | definition | survivors differ | predicted P on nonrespondents | n/a vs 0.632 against 0.753 | stands (noted) | CLEAN-15 |
| Undebated: grades 9 to 11 added | mediator, round 1 | a 2013-14 recording | first-round LEAK-10 test | +0.000 trees | stands | USE-6, LEAK-10 |
| Undebated: weights unused; `roc_auc` fallback | definition | He et al. use accuracy and AUC | read the paper | n/a | stands (several metrics); the reason text needs updating (finding 3) | MET-16, MET-6, MET-8 |
| Undebated: leaf `L-PLACE.groups` / `UnseenGroup` | definition | ELS ships `L-FORCED.groups` on the same folds | none (tag only) | n/a | stands; ELS records the actor fact that sets them apart | split_tree |
| Licence CC0 (data.gov) | definition | n/a | not re-checked this round | n/a | not tested | PROV |

**The weakened one: the target as built (finding 1)**

The case, the evidence, the options and the recommendation (B, recode the 656 students with a high-school credential
who named the institution; else A with a note) are in Part 1, finding 1. The curator could reasonably keep the
source's answer, since the 2016 item is the study's critical item and NCES did not override it. Either way the record
should say that the contradiction exists.

**Consistency with `els2002_bachelors_attainment`**

* **Aligned:** both split by school; race is kept in both (HSLS 4 A, ELS 3 A); imputed labels are dropped in both;
  early starters stay with a note in both; weights are unused and both use the `roc_auc` fallback.
* **Different, with a reason:** the inputs follow the actor, so a college's entry records in ELS and a research panel
  noted in `fit_reason` here. The leaf tag differs because of the actor (ELS mediator, text fix 4).
* **Different, and should not be:** ELS records TP-11 and HSLS does not (finding 2). ELS checked the label's
  construction against its codebook (imputed and coarsened BA dates); HSLS never checked its label against the
  source's earlier report (finding 1). Run the same check for ELS's `F3PS2BA` against its 2006 enrolment record if the
  curator wants the two to match. ELS's rows are all entrants, so the closest analogue there is the degree date, which
  ELS already examined.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position:** ship after changes. Issues 1, 3 and 4 stand on second-round reruns. Issue 2 stands for 206 of its 263
rows; for the 57 starts of 2011 I concede SEL-7 as amended. The 872 contradicting labels are real, and they need a
note, not a recode. Everything else is a text or cleaning fix that needs no decision.

**1. Issue 1 B stands: hold out whole schools and keep every column of the 2009 and 2012 rounds**

* **Evidence.** In the second-round group probe and the DA's runs, IID scores 0.886 and grouped scores 0.886, a gap
  of 0.000. Across the 9 folds, 0 schools sit on both sides. Of the 905 school-answer patterns with 5 or more
  students, none spans two keys (split auditor). On inputs, the actor list plus grades scores
  0.8684 and all columns 0.8861, a paired -0.0177 ± 0.0006 (DA). The domain practitioner rebuilt the actor's own list
  blind and got 0.874 (30 columns) against 0.888, and proposes no change. Three agents agree on a gap of 0.014 to
  0.021.
* **Rule.** CLEAN-22 (Must: keep the source's columns that are known at the prediction point) is met. USE-8 (Must) is
  met by the `approximate` fit, whose reason names the gap. The ELS sibling restricts to an actor list because its
  actor, a college, holds a different record. The ELS mediator accepted that difference ("the inputs follow the
  actor").
* **Concession (text only).** `fit_reason` must quote the gap from one build: 0.868 against 0.886, not "0.868
  against 0.880 with the grades". The 0.868 was scored before the grades were added (claim auditor, DA). The gap is
  0.018, not 0.012, and no decision changes.

**2. The leaf `L-PLACE.groups` / `UnseenGroup` stands; the ELS mediator ruled this same day that the actor sets the two apart**

* **Evidence.** The split auditor and the precedent checker would move the tag to `L-FORCED.groups`. Both concede
  that this changes no fold and no score. The ELS second-round mediator already ruled on the same pair (its "Not
  issues", Critic 6, and text fix 4). In ELS the high school is the sampling cluster, a college scores its own
  campus, and so the tag is forced. Here a district or college-access programme "goes to new schools", and so the
  tag is UnseenGroup. That ruling is now written into ELS. Moving HSLS to forced would contradict the sibling's text
  on the same day.
* **Rule.** SPLIT-36 (Should: walk the tree; forced leaves go to a reviewer). Its wording turns on whether the
  schools lie inside the survey's coverage. That is a reading call on a tag, with no measurable consequence. Remedy
  ladder: the mildest fix is to write the fact that sets the cases apart, the actor meeting unsampled schools, into
  the time basis. Re-tagging is not needed.
* **Concession.** If the curator reads SUR.meets as the precedent checker does (inside coverage, so Fill-in, then
  later cohort, then Forced), option b is a tag-only change. In that case ELS text fix 4 must be reworded in the same
  pass, so the siblings stay aligned.

**3. Issues 3 B (religion dropped) and 4 A (race kept) stand: the second round measured each on its own for the first time**

* **Evidence.** Religion added back scores +0.0003 ± 0.0005 (DA). Race removed on its own (16 columns) scores
  -0.0006 ± 0.0004 (DA). The claim auditor got 0.8860 against 0.8866. Sex and race removed together score 0.8858.
  The shipped frame holds the 16 race columns, and its `dataset.py` bullet cites issue 4 A. ELS issue 3 A followed
  this record on 2026-12-01. No law has changed since.
* **Rule.** On race, the `principles.md` tension row on a factor the actor may no longer use: the law of today
  decides, and no statute bars race in advising outreach. On religion, SEL-1 and CLEAN-22. Religion was a free call
  that changes nothing measurable, and ELS ships no religion either.
* **Concessions (text only).** First, the stale "0.881 against 0.880" should become the 0.8866 / 0.8860 / 0.8858
  above. Second, the race note should cite the law that was read (Title VI; SFFA concerns admissions), as the
  tension row's precedents do (precedent checker 4).

**4. Issue 2: keep the 206 starts of 2012 (A stands); for the 57 of 2011, I concede option B**

* **Evidence for keeping.** The 263 do not make the task easier, as the record claimed. They make it harder.
  Leaving them out of the test folds gives 0.8902, and leaving them out of training and test gives 0.8908, against
  0.8861 (DA). Only 19 of the 263 carry the early-admission marker (claim auditor). Their 2012 markers hold
  Yes rates of 0.37 to 0.68. So the model is not handed known positives, and the harm SEL-7 guards against ("a label
  predicted by nobody") is not measurable here. `X4PS1START` gives the year only. Dropping the 206 of 2012 would
  remove starts that fall after spring, on a 2016 answer that exists only for Yes rows (USE-3).
* **Concession.** SEL-7 (Must) was amended on 2026-11-29. It now drops "a group the source names" whose label may
  already be known, and it adds no condition that the features reveal it. The 57 first starts of 2011 are certainly
  before the end of 11th grade. The pheochromocytoma record applied the amendment the next day. The review's context notes called
  SEL-7 a sensitive-attribute rule, which may be why issue 2 never weighed it (precedent checker 2). The first-round
  advocate already argued for B. So the mildest change that complies with the rule is B: drop the 57, leaving
  17,266 rows, and keep the note on the 206. Option C goes past what the rule asks, because the source does not show
  that the 2012 starts preceded the point.

**5. The 872 "No" labels that the 2013 Update contradicts: keep the source's label with a note (A + note), not a recode (B)**

* **I accept the fact.** The DA's cross-tab stands: 866 rows have `S3CLASSES` = Yes and all 872 have `X3CLASSES` = Yes.
  764 of them named an institution. USE-5 (Must) asks for exactly this check, and a note is owed either way.
* **Why A + note outranks B.**
  - *The source's own definition.* `S4EVRATNDCLG` is one of the 2016 round's four critical items. The round asked
    for "a complete enrollment history" of students "who had enrolled at a postsecondary institution following high
    school" (NCES 2018-140, p. 1419ff). Respondent rule 2b shows the 2016 instrument knew the 2013 institutions, and
    NCES's editing still left `X4EVRATNDCLG` = `S4` on all 872. The label is NCES's published variable, built on
    purpose. Recoding it creates an outcome NCES never released.
  - *B makes label quality depend on 2013 response.* Only 2013 respondents can be recoded. The 804 No rows of 2013
    nonrespondents keep any error they carry, and 2013 response follows 2012 engagement, which is visible in the
    features. B therefore adds a feature-correlated label asymmetry. A leaves the noise uniform. USE-5 asks that the
    target be the one thing the actor acts on, defined the same way for every row.
  - *The repair is partial by the DA's own account.* 146 rows have no credential by 2013, so they are likely dual
    enrolment, which the 2016 question excludes by design. 191 rows answered "don't know" on level and 104 said
    "just taking courses". Disclosure swapping is undisclosed (2018-140 §6.9). The +0.011 AUC from recoding is the
    model agreeing with a label it already half-predicts (OOF 0.607), not proof that the recode is right.
* **Rule.** PROV-13 orders repair from the origin first. The origin of this label is the 2016 interview, and the
  2013 Update is a different instrument with a different reference point. Below that, the remedy ladder puts a
  documented note above our own construction. The DA itself calls A "the source's own answer". B is a reasonable
  second call for the curator; A is the default.

**6. The grades' 2013-14 provenance: keep the columns, with a `Potential leak, kept on purpose:` note and the 113 rows named**

* **Evidence.** The missing indicator adds nothing: 0.8866 with it, 0.8862 without (claim auditor), +0.0008 by the
  task gamer. The task gamer traces X3 missingness to spring-2012 status (80% dropouts, 8% in the base-year
  school). That status is known at the point and already shipped as `X2ENROLSTAT`. 113 rows (0.65%) hold an
  11th-grade GPA earned after the point (column auditor). Their size implies no score change.
* **Rule.** LEAK-10 (Must). Its later-pull clause keeps a column with a note when the traceable part shows nothing,
  and that is a curator's call. I agree with the precedent checker that this call was made by a panel and not by
  the curator. Per the memory rule that every potential-leak note gets an issue, it goes to the curator. Mirror ELS
  issue 4: recommend keep with the note. Optionally mask `X3TGPA11TH` and `X3TCRED11TH` where `S2GRD1112` is 9th or
  10th grade. ELS's consistency line ("HSLS has no entry column read from a later wave") must be corrected, because
  HSLS reads six columns from the 2013-14 transcript round.

**7. Fixes I accept without a decision (none reopens a past decision)**

* **TP-11 (Must, added 2026-11-29).** The check passes. On their low-SES subset our grouped OOF scores 0.836
  against He et al.'s RF 0.856 (3-class, SMOTE applied before CV). Record it as ELS does (DA 2, ELS text fix 5).
* **Metric reason and `use_case` wording.** The paper is readable now. It reports several metrics, including AUC,
  on a 3-class low-SES target, so the `roc_auc` fallback stands (MET-6, MET-8). Only the sentences change.
* **Nonresponse.** The 6,168 dropped students skew toward No: GPA 2.59 against 2.88, and predicted P(Yes) 0.632
  against 0.753. Add the `Selection Bias` marker and one clause to `fit_reason` (domain practitioner, option a). The
  marker is a concern flag and leaves the verdict at Yes (`selection.md`). This is the same treatment as
  lt_vehicle_loan.
* **CLEAN-14 (Should).** About 119 pure scales and 52 scales with "Not applicable" ship unordered. The column
  auditor's family list is a definition fix that applies a rule the notes already claim to follow. No decision is
  needed; re-run `dataset check` afterwards.
* **Wording.** The counselor share is "6% to 29%". The 1,505 labels are logical inferences (an observation, not an
  answer). The issue 2 text says the 263 make the task "slightly easier"; it is the reverse.

**Rebuttal (to the critic's opening brief)**

I read only the critic's opening brief. Of its seven points I concede five, wholly or in part, and dispute two: the
remedy for point 1 and the tag in point 5.

**1. The 872 labels: I dispute the remedy and accept the fact.**
* We agree that the contradiction is real and that a note is owed whatever the remedy.
* The critic's first question for the mediator has an answer. NCES 2018-140 (G1/docs, line ~1417) says the 2016
  enrolment history was asked of students "who had enrolled at a postsecondary institution following high school".
  That explains the 146 rows without a credential.
* I concede that it does not explain the 726 credentialed rows. For those, the 2016 answer most likely is wrong.
* I still rank A + note above B, for one reason the critic does not answer: B corrects only students who answered in
  2013. That makes label accuracy depend on 2013 response, and 2013 response follows the 2012 engagement the features
  carry (USE-5: one definition for every row).
* PROV-13's origin is the 2016 instrument, not the 2013 one.
* B is a reasonable call for the curator. It is not the default.

**2. The early starters: we agree.** Drop the 57 of 2011 (B, SEL-7 as amended). The 206 of 2012 are the curator's
call, and I would keep them with the note, because the year-only start does not show they began before the point.
The issue 2 text should also say "slightly harder", not "slightly easier".

**3. The transcript block: I concede the issue and the repair.**
* The zero-credit finding is new and I accept it. Zero 11th-grade credits with a missing GPA means
  the transcript recorded no such grade. The value is not a measured 0.
* Setting those credits to missing is a repair from the origin, which ranks above a note on the remedy ladder. It
  costs nothing measurable (-0.0013 ± 0.0021).
* Masking the 11th-grade pair for the 113 students in 9th or 10th grade is also a repair.
* The remaining (a), whether a transcript was pulled at all, keeps a `Potential leak, kept on purpose:` note with
  the 0.582 / 0.573 flags and the null gaps. This is one curator issue mirroring ELS issue 4, with the repair
  recommended.
* ELS's consistency line must be corrected in the same pass.

**4. Nonresponse: we agree.** Add the `Selection Bias` marker and one `fit_reason` clause. I also agree that ELS
needs the same check. Every ELS row answered in 2012 too, so the same marker question applies there, and the two
records should be answered together.

**5. The leaf: I dispute it, but the call is small and belongs to the curator.**
* The critic is right that the `use_case` text names no unsampled schools. Only the time basis does.
* Even so, the folds hold out exactly what the time basis says: the school.
* The ELS mediator ruled this round that the actor sets the siblings apart. Moving HSLS to forced overturns a ruling
  from the same day on an issue that changes no fold and no score.
* The mildest fix is the critic's own alternative: write into `use_case` that a district programme meets schools
  the survey did not sample.
* I concede that a strict reading of the Survey branch then still lands on Fill-in, not Place. So this is a
  SPLIT-36 (Should) reading call for the curator. Either way both records are edited in one pass. Option b, re-tagging
  HSLS as forced, also needs ELS's text fix 4 reworded.

**6. CLEAN-14: we agree.** It is a definition fix with no decision, and the two cautions apply (unused "no parent in
household" levels, families listed with "Very" first). Re-run `dataset check` afterwards.

**7. Text fixes: we agree on all nine.** I also accept the practitioner's note on the 1,042 rows that were not
juniors in school in spring 2012.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship after changes.** The task is real, and no leak gives the label away. But two decisions are weaker than
recorded (the early starters, the leaf), and the target and the transcript block each carry a problem that no curator
has decided. None of them is a reason to exclude. Each has a repair or a note.

**1. One "No" in five contradicts the source's own 2013 record (USE-5 Must; remedy ladder)**

* **Problem.** The devil's advocate found 872 rows labelled "never attended by February 2016". In the 2013 Update the
  same students said they were taking postsecondary classes on 1 November 2013 (`X3CLASSES` = Yes for all 872;
  `S3CLASSES` = Yes for 866). Of them, 764 named the institution (474 at a 2-year school, 237 at a 4-year, 53 at a
  less-than-2-year), and 726 already held a high-school credential. That is 20.4% of the 4,280 No rows, and 25% of
  the No rows whose student answered in 2013.
* **Effect.** The label is defined as "ever attended by February 2016", and November 2013 lies inside that window. For
  most of these rows, then, the label contradicts its own definition. These rows sit in the class the use case acts
  on (students unlikely to enrol). The model already places them between the two classes (mean OOF P 0.607, against
  0.409 for the other No rows). Recoding them gives +0.011 ± 0.0014, paired. This is label noise, not a
  leak.
* **Why the first round missed it.** It read `X3` and `S3` only to keep them out of the features. It never compared
  the label with the source's earlier report of the same outcome.
* **Remedy.** B of the devil's advocate: recode to Yes the 656 rows with a credential that named an institution
  (`X3HSCRED` = 1, `S3CLASSES` = 1, `S3CLGLVL` > 0). This repairs the label from the origin, which ranks above a note.
  It also leaves out the 146 possible dual-enrolment cases and the vague answers. The least acceptable outcome is A
  with a notes bullet giving the counts. D (drop the 872) selects on the outcome.
* **For the mediator.** Two facts are worth a look before ruling. First, does the 2016 item ask about enrolment "after
  high school" only (section 3.2)? That would explain the dual-enrolment part but not the 726 credentialed students.
  Second, does section 6.9 say whether `S4EVRATNDCLG` is among the swapped items?

**2. The early starters: SEL-7 as amended on 2026-11-29 was not weighed (SEL-7 Must)**

* **Problem.** SEL-7 was amended the day before issue 2 was decided. It now says: when the source shows that "for a
  group of rows it names, the label may already be known", "that group is dropped and the rest kept".
  * `X4PS1START` names 57 students who first attended in 2011. Their label was already Yes before the end of 11th
    grade. 206 more started in 2012, some of them possibly before June.
  * Issue 2 rejected the drop because "a filter removes only Yes rows (selects on the outcome)". That is exactly the
    drop SEL-7 now prescribes.
  * `pheochromocytoma_paraganglioma_metastasis` issue 4 B (11-29) reversed a keep on the same ground.
  * The record and the review's context notes file SEL-7 as a sensitive-attribute rule (precedent checker), so the amendment was
    probably missed.
* **Effect.** Small, and in the opposite direction from what the record says. Without the 263, ROC AUC is 0.8908 when
    trained and tested without them, against 0.8861 (devil's advocate). They make the task harder, not "slightly
    easier". The score does not decide this, though. The rule does: a Must, with no exception named for "far from
    deciding".
* **Remedy.** Drop the 57 of 2011, because those starts are certain. Dropping the 206 of 2012 too is the curator's
  call, since their start is given to the year only. The decision falls on a rule change. The curator could
  reasonably stay with A only if he states what sets these rows apart from SEL-7's case (for example, that dual
  enrolment is a course and not the decision the programme acts on).

**3. The transcript block: a 2013-14 mechanism shipped without a curator decision, and zeros that hide it (LEAK-10 Must; potential-leak notes are issues)**

* **Problem, (a).** Whether a transcript is missing is a fact of 2013-14. The flag for `X3TGPA11TH` alone scores AUC
  0.582 (column auditor). The first round cleared it with a null score gap (+0.000) and recorded no CC line. A shown
  mechanism is not cleared by a null gap, and LEAK-10's later-pull clause is "a case-by-case judgment of the curator,
  never a default". ELS raised a weaker case as its issue 4 (flag 0.516). ELS issue 4's consistency line ("HSLS has
  no entry column read from a later wave") is false and needs correcting.
* **Problem, (b), new.** The first-round test missed part of the mechanism, because a missing transcript grade is often
  coded as 0 credits, not missing:

  | grade | credits = 0, GPA missing | Yes rate | credits missing (-8) | Yes rate | rest | Yes rate |
  |---|---|---|---|---|---|---|
  | 9th | 518 | 0.681 | 847 | 0.685 | | 0.760 |
  | 10th | 1,153 | 0.529 | 847 | 0.685 | | 0.775 |
  | 11th | 1,716 | 0.480 | 847 | 0.685 | | 0.791 |

  * The 11th-grade zeros are 563 transfers, 559 students still at their base-year school in 2012, and 254 dropouts.
  * Zero credits mean "no course of that grade on the transcript the study pulled in 2013-14". For a transfer, that
    can mean the transcript came from a later school. A district holds the real credits.
  * The zero flag alone scores 0.573 (reported as 0.427, inverted). Setting these zeros to missing changes the model by
    -0.0013 ± 0.0021: null, like (a).
* **Problem, (c).** 113 students in 9th or 10th grade in spring 2012 carry an 11th-grade GPA earned after the point
  (column auditor). The 1,631 rows without a 2012 grade level are unknown.
* **Remedy.** One curator issue, with the options mirroring ELS issue 4:
  * set credits to missing where the grade's GPA is missing, and mask the 11th-grade pair for the 113 (repair);
  * or keep the data with a `Potential leak, kept on purpose:` note that gives 0.582, 0.573 and the null gaps;
  * or drop the six columns (cost about 0.004, per the task gamer).

  I prefer the repair plus a note on the remaining (a).

**4. Nonresponse selection is not named in the fit (USE-8, selection paragraph; `Selection Bias` marker)**

* **Problem.** 26% of the cohort (6,168) leave the task, and they are the students the programme most needs to find:
  * mean 11th-grade GPA 2.59 against 2.88 (domain practitioner);
  * dropout or status unknown 9.5% against 3.6%;
  * predicted P(Yes) 0.632 against 0.753 (devil's advocate).

  The notes call this an anomaly about weights. Neither `fit_reason` nor a marker says that the task's population is
  selected toward enrolment.
* **Remedy.** Add the `Selection Bias` marker and one clause to `fit_reason` (practitioner option a; treatment as in
  `lt_vehicle_loan_default_prediction`). ELS also keeps only 2012 respondents, so ask the same question there for
  consistency. No row change, since the outcome is unobserved for the dropped students and PEAR is restricted.

**5. The leaf: `L-PLACE.groups` is not reachable from the facts (SPLIT-36 Should; splits.md, UnseenGroup)**

* **Problem.** The split auditor and the precedent checker walked the tree independently, and both reach
  `L-FORCED.groups` / `ForcedGroupedFromTemporal`, the ELS leaf.
  * HSLS:09 is national, so an unsampled US school lies inside what the survey covered. That goes to the Fill-in step,
    not the Place step.
  * The use case screens later cohorts. The definition itself says "a later cohort is not tested", and the record
    carries `Samples: One Moment`.
  * splits.md: "The source or the use case names the transfer; a group column alone does not make one." The
    `use_case` names no new schools. Only the time basis does.
  * ELS's text fix 4 explains the difference by the actor ("a programme going to new schools"). The HSLS use case does
    not say that.
* **Effect.** Folds and scores do not change. What changes is what the README says the test stands for, and the
  forced leaf goes to a reviewer. Issue 1's own words were "Align the split".
* **Remedy.** Retag to `L-FORCED.groups` with ELS's time-basis line, and drop ELS's text fix 4 reasoning. The
  alternative is to keep `UnseenGroup` and write a use-case sentence that names unsampled schools. The rule then still
  sends that case to Fill-in, so I would not take it.

**6. About 170 answer scales ship unordered while the notes say they are ordered (CLEAN-14 Should; notes match code)**

* **Problem.** The column auditor found 119 pure ordinal scales that stay unordered, among them parents' education,
  the SES and math quintiles, `S2SUREBA` (AUC 0.741) and 31 importance items. A further 52 scales stay unordered
  because their only off-scale level is "Not applicable", which CLEAN-14 treats as missing.
* **Effect.** Probably small for trees. But the notes claim that every answer scale without an informative off-scale
  level is ordered, and that is false.
* **Remedy.** Add a representative per family to `SCALE_FAMILIES`, and put "Not applicable" in `UNKNOWN_LEVELS` for the
  two teacher and counselor families. Watch two things: the unused "no parent in household" levels, and the families
  that put "Very" first. This is a quality fix, not a decision.

**7. Text that no longer holds (TP-11 Must; MET-1; writing.md)**

* **TP-11 is unrecorded.** ELS got it as a text fix. Here, He et al. report RF ROC AUC 0.856 (3-class, low-SES
  subset). Ours is 0.836 on the low-SES quintiles. The check passes, so add the note.
* **Metric reason.** The 403 is gone. The paper reports accuracy, macro P/R/F1 and ROC-AUC. The fallback stands.
* **`use_case`.** "2-year or 4-year" should read "a 3-level status (none, 2-year or less, 4-year) on a low-SES subset".
* **`fit_reason`.** Change 0.868 / 0.880 to the numbers from one build (0.868 / 0.886; the gap is 0.018 to 0.021, not
  0.012).
* **Protected-attribute numbers.** Use 0.8858 / 0.8866, with race alone -0.0006.
* **Answer timing.** "10% to 29%" should be "6% to 29%".
* **Target bullet.** Say that 1,505 Yes are logical inferences.
* **Population note.** Add a note on the 1,042 rows that were not juniors in school in spring 2012 (practitioner
  option a).
* **Issue 2's wording.** Change "slightly easier" to "slightly harder".

**Not contested:**

* Issue 1's grouped split and its all-columns input policy stand. The input gap is now 0.018 to 0.021, which belongs
  in `fit_reason`, not in a reversal. They follow the `early_learning_predictors` 7 A precedent.
* Issue 3 (religion dropped) stands.
* Issue 4 (race kept) stands. It matches ELS 3 A. The precedent checker's request to cite the law that was read is
  wording.

**Rebuttal (to the advocate's opening brief)**

**Advocate 1 (issue 1 B stands; `fit_reason` must use one build's numbers): conceded.** I contested neither part. The
gap is 0.018 to 0.021, and that is a text fix.

**Advocate 2 (keep the leaf `L-PLACE.groups`): disputed. The remedy, though, is agreed to be tag-only.**

* The ELS mediator's reason, "a programme going to new schools", is not in this definition's `use_case`. The use case
  only says that a district or programme "screens students at the end of 11th grade". splits.md (UnseenGroup) says:
  "The source or the use case names the transfer; a group column alone does not make one." A ruling made in another
  record cannot supply a fact that this record's use case does not state.
* The advocate's mildest remedy is to write the actor's new schools into the time basis. That still fails the Survey
  branch: an unsampled US school lies inside HSLS:09's national coverage, so the walk goes to Fill-in and then to
  Forced, never to Place. Both auditors walked the tree independently and got this result. The advocate does not
  contest the walk. It calls the question a "reading call".
* I agree with the advocate's own concession that ELS text fix 4 must change in the same pass whichever way this
  goes. My recommendation stays the retag to `L-FORCED.groups` (SPLIT-36, Should). The alternative is a
  reviewer-confirmed departure in which `use_case` names unsampled schools.

**Advocate 3 (issues 3 B and 4 A stand, with stale numbers and a law citation as text): conceded.**

**Advocate 4 (drop the 57 starts of 2011, keep the 206 of 2012): conceded.** This was already my ask: the 57 under
SEL-7, the 206 left to the curator. We agree that issue 2 changes to B because of the 11-29 amendment. The 206 stay
with the note, unless the curator reads the 2012 starts as mostly before June. Neither side can check that on the
year-only `X4PS1START`.

**Advocate 5 (the 872 labels: A with a note, not a B recode): disputed in part. One fact of the advocate's moves the
call, and I concede it as the mediator's test.**

* **Agreed:** the fact itself, and that a notes bullet is owed under every option. A is the minimum.
* **"The 2016 question excludes dual enrolment by design":** this covers the 146 rows without a credential. B already
  leaves those out. It does not cover the 726 who held a credential in 2013 and were taking postsecondary classes in
  November 2013. By NCES's own definition ("enrolled ... following high school", by February 2016), those 726 are Yes.
  Their No contradicts the published question, not just an earlier instrument.
* **"B makes label quality depend on 2013 response":** under A the label error is not uniform either. All 872 errors
  are in the No class, and the class the use case acts on is where they sit. B removes the measurable part. The
  unmeasurable part (804 No rows without a 2013 answer) stays under both options, so A is not cleaner on this count.
  The asymmetry argument is real but cuts both ways (USE-5).
* **"Respondent rule 2b: the 2016 instrument knew the 2013 institutions":** this is the decisive point, and I concede
  that it could reverse my recommendation.
  * If the 2016 interview preloaded the 2013 institution and the student still said No, then the 2016 answer is a
    deliberate correction, and A with a note is right.
  * If it did not preload the institution for this item, the No is an omission, and B is right.
  * I ask the mediator to read section 3.2 and respondent rule 2b on exactly this point. Until then, B stays my
    recommendation and A with a note is the advocate's equally reasonable call. That makes this a curator issue
    either way.
* **"The +0.011 is the model agreeing with itself":** agreed that a score gain does not prove the recode. I never
  argued that it does. The case rests on the label's definition, not on the AUC.

**Advocate 6 (the grades: a curator issue, keep with a note, optionally mask the 113 rows): conceded as an issue. On
the recommendation I differ, because of a fact the advocate did not have.**

* The advocate's reason for a note only is that the missingness follows the spring-2012 status, which is known at the
  point. My check shows part of it does not.
  * 1,716 rows carry 11th-grade credits of 0 with the GPA missing, at 48% Yes against 79% for the rest. 559 of them
    were still at their base-year school in 2012, so the status column does not explain them.
  * The missingness test of either round never sees these rows, because a zero is not missing. The zero flag alone
    scores 0.573.
* The model effect of fixing them is null (-0.0013 ± 0.0021), so this is not a score argument. But the zero is not a
  credit count a district holds. It records which transcript the study pulled in 2013-14.
* The repair is one line: credits set to missing where the grade's GPA is missing. Repair ranks above a note (remedy
  ladder). My recommendation stays: repair plus a note for what remains, mask the 113, and correct ELS issue 4's
  consistency line. Both sides agree on that last fix.

**Advocate 7 (TP-11, metric reason, `use_case`, `Selection Bias` marker plus a `fit_reason` clause, CLEAN-14 families,
wording): conceded in full.** Every item matches my points 4, 6 and 7.

**Net:**

* **Agreed:**
  * issues 1, 3 and 4 stand;
  * issue 2 changes to B (drop the 57);
  * the `Selection Bias` marker and the `fit_reason` clause;
  * the scale families;
  * all the text fixes;
  * the grades get a curator issue;
  * ELS issue 4's line is corrected.
* **Still disputed:**
  * the leaf (retag against writing a reason into the time basis);
  * the 872 labels (recode B against A with a note; respondent rule 2b decides);
  * the grades remedy (repair the zero credits against a note only).

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict: the task holds up.** I found no leak and no wrong count. The refuted claims are numbers and source
statements in the text that are out of date. None changes the task, the split or the metric.

**Table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 12, 29 | 17,323 rows, 75.3% Yes, 1,979 features | dataset.py, README | rebuild from definition | holds | 17,323; 0.7529; 1,979 | — |
| 29 | 1,806 category + 175 float64 | README dtypes, claims 29 | dtypes of feature columns | wording | features are 1,804 category + 175 float = 1,979; the README's 1,806 counts target and `school` too | — |
| 19 | 6,168 nonrespondents, 12 missing answers dropped; `X4EVRATNDCLG` imputes them | curation notes | raw value counts | holds | S4EVRATNDCLG: -8 6,168, -9 12, 0 4,280, 1 13,043; X4 imputes the 12 as 11 Yes / 1 No | LEAK (imputed label) |
| 17 | first follow-up answers spring to fall 2012, most by June, 10%-29% of each instrument later, last October 2012 | curation notes | X2*DATE on task rows | holds, with one range off | ranges 201201-201210; share after June: student 12.3%, parent 29.4%, admin 12.9%, counselor **6.2%**, test 9.7%; none after 2012-10 | USE-3 |
| 18 | 16.8% of rows miss a grade, Yes 0.557 vs 0.792 | curation notes | recompute | holds | 0.1679; 0.557 / 0.792 | LEAK-10 |
| 18, 43 | missing indicator for grades adds nothing | curation notes, changes table | all + indicator vs all | holds | 0.8866 -> 0.8862 (3 folds) | LEAK-10 |
| 23 | 934 school groups, 1-155 students, median 18; 155-row group = schools answering neither | curation notes | group sizes, A1/C1 status | holds | 934; 1 / 18 / 155; the 155 rows all have X1AQSTAT = X1CQSTAT = 8 (no answer) and 15 control x locale x region cells | SPLIT-24 |
| 23 | 3 keys hold two schools each | curation notes | keys whose students differ in X1CONTROL/LOCALE/REGION | holds (lower bound) | exactly 3 keys vary (outside the no-answer group, which varies too) | SPLIT-24 |
| 42 | X1SES missing 8.2% after the reserve-code fix | Review verdict | missing share | holds | 0.0823 (equals the raw -8/-9 share) | CLEAN-10 |
| 22, 42 | 423 ordered scale columns | curation notes | count ordered categoricals | holds | 423 | CLEAN-14 |
| 28, 45 | 263 early starters (57 in 2011, 206 in 2012), all Yes; marker Yes rates 0.37-0.68 | curation notes, issue 2 | X4PS1START on task rows; S2EARLYADMIT | holds | 57 / 206, Yes rate 1.0; S2EARLYADMIT=1 98 rows Yes 0.367; only 19 of the 263 carry that marker | USE-3/USE-5 |
| 24, 46, 47 | without sex/race/parents' race(/religion) 0.881 vs 0.880 | curation notes, issue 3/4 | drop 24 sex/race columns (students, parents, teachers) | conclusion holds, **numbers stale** | all 0.8866, none of them 0.8858, sex kept and race dropped 0.8860 (race alone now measured: -0.0006) | SEL-1/SEL-7 |
| 8, 44 | fit_reason: "a district's records, the grades and a short junior survey (28 columns) score almost as well (ROC AUC 0.868 against 0.880 for all columns)" | task_summary.fit_reason | all columns today; my own district-held list with the grades (27 columns) | **refuted (numbers)** | all columns 0.886 (9 folds, mine; probes 0.887); claim 44 says the 28-column list was measured *before* the grades were added, so "the grades" in the sentence was not in the 0.868. My 27-column list with grades: 0.865 +- 0.006, i.e. a gap of 0.021, not 0.012; grades alone 0.801 | TP-11 / writing |
| 13 | metric reason: He et al. report only accuracy in the abstract; full text could not be read (MDPI 403) | `Metric.fallback(reason=...)` | fetched https://www.mdpi.com/2504-2289/9/4/99 today | **refuted (facts)** | full text is readable now. Table 1 gives accuracy, macro precision, recall, F1 **and ROC-AUC** (RF 85.56% +- 0.75, SVM 83.45%) under nested repeated 5-fold CV. The outcome is **three levels** (not enrolled / 2-year or less / 4-year, 2016) on 5,223 low-SES students, with SMOTE | MET-1, MET-5 |
| 2 | He et al. study "a close outcome, enrolment in a 2-year or 4-year college" | use_case | paper | wording | it is a 3-class level of enrolment, "enrolled, level unknown" set missing | — |
| 9 | licence CC0 (data.gov) | Source | data.gov catalogue page | holds | License field cc-zero, access public | PROV |
| 10, 14 | the split holds out whole schools; the school effect is small | definition, issue 1 | probes (group) | holds | IID 0.886 vs grouped 0.886 (group probe) | SPLIT-24 |
| implied | every feature is known at the end of 11th grade | definition | variable-label scan of all 1,979 features for 2013-2016 / graduation / application / enrolment words (122 hits) | holds | the hits are 2012 *expectations* about fall 2013 (S2CLG2013, P2TYPEPS2013, S2REQ*), spring-2012 enrolment status, dual-enrolment courses taken, school-level counts (C2NUMGRADS 2010-11). No outcome or 2013+ fact | USE-3, LEAK |
| implied | imputed X1/X2 values do not carry post-point information | — | NCES 2018-140, section 6.8 | holds as far as the source says | second follow-up imputation covers only 10 X4/S4 items (table 37), none read; X1/X2 were imputed in their own rounds' releases (not tested further) | LEAK |
| implied | no row copies across the split | — | leak probe | holds | 0.0% exact copies over 51,969 test rows | LEAK-9 |
| 15 | accepted warnings none, check clean | README, dataset check | dataset check | holds | 0 errors, 0 warnings, 29 checks | — |
| 26 | public-use swapping at undisclosed rates | curation notes | — | untested | rate not published; no test possible on the public file | — |

**Refuted and untested claims, ranked**

1. **The metric reason states things that are no longer true** (MET-1). The He et al. full text is readable. It
   reports ROC-AUC alongside accuracy, for a 3-class outcome on a low-SES subset. The fallback `roc_auc` still
   follows, because their target and population differ from ours (MET-2/MET-3). This changes no score, only the
   provenance text. Mildest fix: rewrite the reason, e.g. "He et al. score a 3-level enrolment outcome on 5,223
   low-SES students with accuracy, macro F1 and ROC-AUC (RF 0.856); ours is binary on all respondents, so ROC AUC
   is kept as the fallback." The use case's "2-year or 4-year college" should say "level of enrolment (none, 2-year
   or less, 4-year)". This also gives the TP-11 field comparison that was never made: their RF 0.856 macro AUC
   (3-class, low SES) against our 0.887 (binary, all students). That is plausible but not like for like.
2. **fit_reason numbers are stale and mixed.** The text says "0.868 against 0.880". Today all columns score
   0.886-0.887. The 28-column list was scored before the grades were added, yet the sentence says it includes "the
   grades". My own district list with grades scores 0.865, a gap of about 0.02. The `approximate` fit stands. Mildest
   fix: re-score the 28-column list with the six grade columns and quote both numbers from the same build. If that
   list is not available, drop the numbers from fit_reason.
3. **The protected-attribute numbers are stale** in curation_comments ("0.881 against 0.880"). Today it is 0.8858
   without against 0.8866 with, and 0.8860 with race only removed. The conclusion (the model barely uses them)
   holds. Fix: update the numbers or drop them.
4. Wording: "10% to 29% of each instrument later". The counselor questionnaire is 6.2% after June on task rows.
   Change to "6% to 29%".
5. Wording: the README/claims dtypes figure "1,806 category" includes the target and the group. The features are
   1,804 category columns. It is generated, so it is only a note for the claims list.
6. Untested: the disclosure-avoidance swapping rate (not public).

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict**

**Ship; no leak found. One cleaning problem (CLEAN-14, Should): about 119 pure answer scales and bands are unordered
categories, plus 52 scales whose only off-scale level is "Not applicable".** Two small points for the curator (an
11th-grade GPA earned after the prediction point for 113 rows; 1,505 labels are logical inferences, not answers).

**Files of the release**

The release has two zips (checked with `unzip -l`): CSV (`hsls_16_student_v1_0.csv`, `hsls_09_school_v1_0.csv`) and
Stata (the same two). `_load_raw` reads the student CSV and the student DTA (value labels only). The school file is
left out with a reason (validation of the rebuilt school key); its 687 columns are its id, `W1SCHOOL*` weights and
the A1/C1 answers the student file already carries (202 columns not on the student file: `Sch_ID` and 201 school
weights). Nothing left out without a reason.

**Column table (by block)**

Prediction point: end of 11th grade (spring 2012). Highest univariate AUC: `X3TGPA9TH` 0.775, then the 2012
education expectation 0.759 and the 2012 math score 0.751; no column near-decides the label.

| block | meaning (codebook) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `X1*` composites (sex, race, SES, math theta/score/proficiency, scales, school control/locale/region, parents' education/occupation) | base-year composites, fall 2009 | yes | numbers keep real negatives (43 scales, SES: up to 9,466 negative values per scale, no reserve code left); imputed values kept, `_IM` flags and the five draws dropped; quintiles (`X1SESQ5`, `X1TXMQUINT`) and parent education (`X1PAREDU`, `X1PAR1EDU`, `X1PAR2EDU`) unordered | fine but for the unordered scales | CLEAN-10, CLEAN-14 |
| `X2*` composites (enrolment status, dropout, SES, math F1, scales, expectations, earnings expected, school climate) | first follow-up composites, spring 2012 | yes; base-year/F1 imputations use rounds of their time (2016 imputation covers only S4/X4 items, doc. table 37) | as X1; `X2SESQ5`, `X2TXMQUINT`, `X2PAREDU` family unordered; `X2STDOB` (YYYYMM, year-only coarsened ends as month 00) a number, order kept | fine but for the unordered scales | CLEAN-14 |
| `S1*` student questionnaire 2009 | 9th grader's answers | yes | decoded; agree, how-often, hours scales ordered; `S1SURECLG`, `S1SUREHSGRAD`, `S1ESTCONF`, `S1OCC30THINK`, `S1LANGMOM`, `S1BIRTHYR` (band, open ends) unordered; `S1S8GRADE`/`S1M8GRADE` unordered with "Class was not graded" (a state of its own, defensible) | fine but for the unordered scales | CLEAN-14 |
| `S2*` student questionnaire 2012 (plans for fall 2013, applications prep, affordability, dual enrolment, the dropout/early-graduate block) | answers spring to October 2012 | yes: plans and expectations, none reports an enrolment after the point; early-graduate block (`S2LASTHSYR`, `S2HSCREDYR`, `S2JOBNOW` ...) ~97% missing, AUC <= 0.53 | 31 college-choice importance items, `S2SUREBA`, `S2SUREDIPL`, `S2CERTAINCLG`, `S2OCC30CERTAIN`, `S2GRD1112`, `S2GRD1011`, year and quarter bands unordered | fine but for the unordered scales | CLEAN-14 |
| `P1*`, `P2*` parent questionnaires | 2009, 2012 (2012: subsample, 63% missing) | yes; `P2INCLG2013` (dependents in college in fall 2013) is the parent's 2012 expectation | 11 confidence items, `P1HIDEG1/2`, `P2SUREBA/DIPL`, `P2CERTAINCLG`, `P1USGRADE`, `P2USGRADE` unordered; `P2USYRT` label 9999 "not in the US to stay" absent from the data (max 2008); religion dropped | fine but for the unordered scales | CLEAN-14 |
| `M1*`, `N1*` 9th-grade math and science teachers | fall 2009 | yes | 38 "teaching limited by ..." items: Not at all < A little < Some < A lot plus "Not applicable", unordered | cleaning question | CLEAN-14 |
| `A1*`, `C1*`, `A2*`, `C2*` administrator and counselor | 2009 and 2012, school level | yes | 27 + 4 C1 importance items unordered; `A1FILLMTH/SCI`, `C2FB*` unordered; 14 C2 importance items with "Not applicable" unordered; `C2PERSISTYR1` "School does not collect" missing | fine but for the unordered scales | CLEAN-14 |
| `X3TGPA9TH..11TH`, `X3TCRED9TH..11TH` | transcript GPA and credits per grade | yes for 9th and 10th; 11th: yes for on-time students, **no for 113 rows** (below) | numbers (GPA in 0.25-0.5 steps, public-use coarsening) | small point | SPLIT-32, LEAK-10 |
| dropped: `W*`, `STU_ID`, `X2UNIV*`, status/date/link fields, `_IM`, draws, `P1/P2RELIGGRP`, X3/S3/X4/S4 but the grades | weights, ids, data collection, later rounds | - | - | fine | MET-16, CLEAN-3 |
| `school` | rebuilt group key | - | group column, no feature | fine (split auditor's) | - |
| target `S4EVRATNDCLG` | ever attended college by end of Feb 2016 | outcome | 12 `-9` dropped (imputed in X4); **1,505 Yes are logical inferences** (`S4EVRATNDCLG_I`) | small point | wording |

No temporal split (UnseenGroup) and no training weight: steps 4 and the weight check do not apply. The dtype probe's
173 flags are answered by the table: the `open_end` flags on ordered bands are fine; the `ordinal_like` flags on
race, household pattern, goals and the parents' race/education with a "no parent in household" level are unordered
sets or second dimensions (fine); the rest are the unordered scales below.

**Problems, ranked**

**1. About 119 pure ordinal scales ship as unordered categories (cleaning, CLEAN-14 Should)**

The definition orders a column only when its code words equal those of a representative in `SCALE_FAMILIES`; the
families not listed stay unordered, though their words are one scale with no off-scale level in the data
(code order checked monotone):

| scale | columns |
|---|---|
| Not at all / Somewhat / Very important (student, parent 2012; C2) | 31 (`S2REPUTATION` ... `P2GRADSCHPLC`, `C2UPMCLGREQ`) |
| Not at all / A little / Somewhat / Very important (counselor 2009) | 27 + 4 merged-level (`C1UPMPLAN` ..., `C1UPSGRADES` ...) |
| Very / Somewhat / Not at all confident | 11 (`P1ENGHWEFF` ... `S1ESTCONF`) |
| parents' highest education | 8 (`X1PAREDU`, `X1PAR1EDU`, `X1PAR2EDU`, `P1HIDEG1`, `P1HIDEG2`, `X2PAREDU`, `X2PAR1EDU`, `X2PAR2EDU`) |
| quintiles | 6 (`X1SESQ5`, `X1SESQ5_U`, `X2SESQ5`, `X2SESQ5_U`, `X1TXMQUINT`, `X2TXMQUINT`) |
| sure will / probably / probably won't / sure won't | 6 (`S2SUREBA` AUC 0.741, `S2SUREDIPL`, `P2SUREBA`, `P2SUREDIPL`, `S1SURECLG`, `S1SUREHSGRAD`) |
| certainty, feedback extent, how much, relatedness, difficulty, ease of filling | 3 + 3 + 2 + 2 + 1 + 2 |
| grade levels, birth-year and year bands (open ends), quarters | 2 + 2 + 3 + 2, plus `P1USGRADE`, `P2USGRADE` |
| `S1LANGMOM`, `S2LANGMOM` (Never ... Always; the "no mother in household" code does not occur) | 2 |

Separately, 52 scales whose only extra level is "Not applicable" (38 teacher "teaching is limited by ..." items,
14 C2 placement-importance items) stay unordered; CLEAN-14 places "a question that does not apply" as missing.
The curation notes say every answer scale but those with an informative off-scale level is ordered; these are not.
Impact on a score is likely small (numeric twins exist for SES, math and expectations), but the rule says the order
is the right state whatever the pipeline does. **Remedy (mildest):** add one representative per family to
`SCALE_FAMILIES` (`S2REPUTATION`, `C1UPMPLAN`, `C1UPSGRADES`, `P1ENGHWEFF`, `X1PAREDU`, `X2PAREDU`, `P1HIDEG1`,
`X1SESQ5`, `X1TXMQUINT`, `S2SUREBA`, `P2SUREBA`, `S1SURECLG`, `S1SUREHSGRAD`, `S2CERTAINCLG`, `C2FBGRAD`,
`S1OCC30THINK`, `S2HSJOBRELATE`, `P1DIFSCHLNG`, `A1FILLMTH`, `A1FILLSCI`, `S2GRD1112`, `P1USGRADE`, `P2USGRADE`,
`S1BIRTHYR`, the year bands, the quarters, `S1LANGMOM`), and either add "Not applicable" to `UNKNOWN_LEVELS` for the
`N1FAMSUPPORT` and `C2UPSTEACHER` families or note why they stay unordered. Two cautions: the parent-education and
`S1LANGMOM` label sets carry a "no parent / no mother in household" word (codes 0 and 6) that does not occur in these
columns; `scale_levels` would put it into the level list, so drop it there (or treat it like an unknown level).
Several families put "Very" first (codes 1 = Very important / Very confident / Very sure): the code order is
monotone, only reversed against "lowest first", which an ordered category tolerates, but the README should not claim
lowest-first for them.

**2. An 11th-grade GPA earned after the prediction point for 113 rows (small; SPLIT-32 "recorded later")**

`X3TGPA11TH` is the transcript GPA of the student's 11th-grade year. Students in 9th or 10th grade in spring 2012
(`S2GRD1112`) did their 11th grade in 2012-13 or later, after the point: 106 of 234 tenth graders and 7 of 32 ninth
graders carry an 11th-grade GPA (their Yes rate 0.35). `X3TCRED11TH` is present for 218 and
29 of them as well. 113 rows (0.65%), plus an unknown share of the 1,631 rows without a 2012 grade level. Remedy:
mask `X3TGPA11TH` and `X3TCRED11TH` where `S2GRD1112` is 9th or 10th grade, or accept with one sentence in the grades
bullet. The size suggests no score change; a question for the curator, not a leak finding.

**3. 1,505 labels are logical inferences, not the student's answer (wording)**

`S4EVRATNDCLG_I` ("logical inference flag") is 1 for 1,505 rows, all Yes (11.5% of the Yes labels). The notes call the target "the student's answer"; the flag says NCES set these from other 2016
answers. They are observations of the same interview, not imputations, so they stay; the target bullet should say so.

**Tested and fine (no finding)**

* "Don't know" answers of 26 scale columns become missing (CLEAN-10) and merge with nonresponse, although their Yes
  rates differ (e.g. `X1STUEDEXPCT`: don't know 0.694, answered 0.776, reserve-coded 0.686). A don't-know flag per
  column adds **+0.0005 ROC AUC** (sd 0.0003, 3 shipped folds, LightGBM): no loss worth a change.
* No reserve code survives in a number column; standardised scales keep their real negatives.
* No 2012 item reports a college enrolment; the plan, affordability and dual-enrolment items are answers given before
  the point. The early-graduate block is 97% missing with AUC <= 0.53.
* Binned numbers without words (`A2WORK`, `A2MILITARY`, `S1ESTIN`, `P1COSTIN`, `X2S2EARN*`, `C2PCTIB`) are
  public-use recodes to band values with no value labels: numbers, as the source ships them (CLEAN-14 "no words").
* Missingness: largest label gap in a missing indicator 0.68 AUC (`S2PUBPRV2013`, a skip after "no college plans"),
  an answer pattern known at the point, not a post-outcome missingness.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict**

**Right with notes.** The split (whole base-year schools held out, 3 x 3 folds) is the right split and is built
correctly. The leaf and time-basis tag it carries (`L-PLACE.groups`, `UnseenGroup`) are reached by a wrong answer at the
tree's first question; walked from the facts, the tree reaches `L-FORCED.groups` / `ForcedGroupedFromTemporal`, the
leaf of the ELS sibling. Changing it changes the README's tag and its "not tested" line, not the folds or a score.

**Findings, ranked**

**1. Leaf: `L-PLACE.groups` should be `L-FORCED.groups` (as in els2002_bachelors_attainment)**

Walk (record type `Survey`; facts `Samples: One Moment`, `Target: Fixed Delay`, one row per student):

| Question | Answer, from what it reads | Next |
|---|---|---|
| SUR.meets (use case) | The use case: "a district or college-access programme screens students at the end of 11th grade". A programme using it today screens a later cohort: the 2009 cohort's outcomes were all known by 2016, so there is nothing to fill in for it. The model meets the surveyed population at a later round (and, on the way, schools it did not sample). | Order and windows step |
| ORDER.order | Every student is predicted at one point (end of 11th grade, spring 2012); one cohort; the time probe finds only birth and immigration years, raw order p 0.50. | no: Forced step |
| FORCED.test | One cohort, one period: nothing measurable. | FORCED.reason |
| FORCED.reason (person) | No person has given a reason (an agent answers no). | FORCED.risk |
| FORCED.risk (person) | An agent answers no (see the option below). | FORCED.groups |
| FORCED.groups | The unit the use case meets new is the school (students of one school share programmes and peers); 934 rebuilt school keys, no unit on both sides. | **L-FORCED.groups, `ForcedGroupedFromTemporal`** |

Why `L-PLACE.groups` does not fit even on the place reading: the Survey type sends to the Place step only for "groups
or places **outside** what the survey covered". HSLS:09 is a nationally representative sample of US schools with 9th
and 11th grades (944 sampled); a district's schools lie inside that frame, which is the "people or places the survey did
not sample, inside what it covered" answer and leads to the Fill-in step (`L-FILL.whole`, `RetrospectiveFillIn`). That
leaf in turn means filling in for the time the data covers (the 2009 cohort's outcomes), which is not the use case. So
neither place answer matches the use case; the later-cohort answer does, and the definition itself concedes it ("a
later cohort is not tested").

**What sets the siblings apart:** no fact. Both are one NCES school-sampled cohort, `Samples: One Moment`, outcome read
at one later round, students grouped by school, one cohort only. The only difference is the wording of the use case
(ELS: "a college's next entering class", stated as the time basis; HSLS: "students at schools the survey did not
sample"). ELS's own time basis cites HSLS as grouped the same way. One should change, and it is HSLS.

Options for the curator:

| Option | Change | Effect |
|---|---|---|
| **A (recommended)** | `split_leaf = "L-FORCED.groups"`, `TimeBasis("ForcedGroupedFromTemporal", ...)`: one cohort predicted at one point, the use case screens a later cohort, nothing measurable; whole schools held out as the unit a programme meets new; not tested: a later cohort | Same folds and scores; README tag and line align with ELS |
| B | Keep `UnseenGroup` / `L-PLACE.groups` as a departure, with the reason in the splits comment and the tree's "Definitions that ship another split" section | No code change to folds; needs a reviewer-confirmed departure; I see no reason that holds |
| C | `L-FILL.whole` / `RetrospectiveFillIn` | Matches the place reading inside coverage, but contradicts the screening use case |

The tree also asks a person at FORCED.risk whether to decline the risk of a forced split. Facts for declining: the
model would meet cohorts 10+ years later (US enrolment rates and aid policy have moved since 2016, and the pandemic
changed them again); facts against: the relation of grades, expectations and SES to enrolment is long-standing, and the
sibling ELS was kept on the same footing. I do not recommend retiring; it is the curator's question, not an agent's.

**2. School key and folds: correct (no finding)**

From the split auditor's school check:

| Check | Result |
|---|---|
| Groups | 934; size 1 to 155, median 18; 3 singletons, 9 of size <= 3; the pooled no-questionnaire group 155 |
| Folds | 9 folds, train 65.0% to 68.3%, test 5,487 to 6,055 rows, 308 to 315 schools, Yes rate 0.741 to 0.766 (all 0.753); 0 schools on both sides |
| Split school (a school cut into several keys would leak) | Students with most 2012 administrator/counselor answers: 14,422 in 919 patterns; of 905 patterns with >= 5 students, **0** span more than one base-year key. Of 896 keys with >= 5 such students, 4 hold more than one 2012 pattern, which fits the "3 keys hold two schools each" note (coarser groups, no leak) |

The 2012 school answers are attached by base-year school in the public file (no pattern crosses keys), so movers stay
with their base-year school; that is the group the definition declares.

**3. Grouping costs nothing measurable (no finding)**

Group probe: LightGBM IID 0.886 +- 0.002 against grouped 0.886 +- 0.006, gap 0.000. The
leaf question above is therefore about what the README says the split stands for, not about the score.

**4. Temporal checks: not applicable**

`Target: Fixed Delay`: every label is read in the 2016 round, after the 2012 prediction point, so no label is in flight
at any cut and no gap applies. The time probe's "time columns" are parents' birth and immigration years and teacher
degree years, not prediction times; the raw order carries nothing (p 0.50). No row recurs (one row per student), so no
entity-leak test across rows is needed. The 263 early starters are a label/prediction-point question (USE-3), not a
split one.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Role: the actor of the use case, a district college-access coordinator (or a programme such as a GEAR UP / Upward
Bound site) who at the end of 11th grade picks the juniors to offer advising, application and financial-aid help.
I read `dataset.py`, the README header, the record's front matter and `## Comments`, the panel's claims and context,
the check report and the probe summaries. I did not read `## Review` or the decision and debate notes.

**Verdict**

**Fit: approximate, as declared. The reason holds**: the inputs are richer than anything I hold, it is one cohort,
and the public-use file is altered. The task is real, and the target is close to what I act on. Ship it. Two gaps
the notes do not name as gaps go to the curator as options (findings 1 and 2). Neither blocks shipping.

**Metric scores my decision: partly, and acceptably.** ROC AUC ranks the juniors. That is the decision when the
programme has fixed capacity and no fixed k or cost (MET-7 never invents one, MET-8 gives the fallback). MET-9 rules
out average precision: the class I act on, "No", is the 25% minority, but imbalance alone is no reason. I would keep
`roc_auc`. MET-18 does not apply to a district-level actor: they rank across schools, and the group probe found
random and grouped scores equal (+0.000).

**Findings, most important first**

**1. Nonresponse selection: the dropped 26% are the students I most need to find**

The record names this as an anomaly ("nonresponse weights not used") but not as a gap of the fit or as a selection.
Measured on the raw file, comparing the 6,168 nonrespondents to the 2016 round with the 17,323 respondents:

| | nonrespondents | respondents (task) |
|---|---|---|
| mean 11th-grade GPA (transcript) | 2.59 | 2.88 |
| 11th-grade GPA missing | 30.1% | 15.1% |
| mean X1SES | -0.08 | +0.10 |
| in the base-year school in 2012 (X2ENROLSTAT 1) | 68.9% | 80.7% |
| dropout / status unknown / not in a school (codes 5, 7, 8) | 9.5% | 3.6% |
| poverty indicator missing (X1POVERTY185 -8) | 41.0% | 24.1% |

A real programme screens all juniors, so the attritors are in its population. The task holds only those who later
answered a survey, and they skew toward enrolment. The setting does not share this selection, so under USE-8's
selection paragraph it is a known gap. The fit is already approximate, so the fit itself does not change. What is
missing is the name: `fit_reason` does not mention it, and the `Selection Bias` marker is absent.

Better data exists for this: NCES's Postsecondary Education Administrative Records (PEAR) give enrolment for the
sampled students regardless of survey response, but only as a restricted-use file (NCES 2024-019). Not usable for an
open benchmark.

Options:
- (a) add the `Selection Bias` marker and one clause to `fit_reason` ("only students who answered the 2016 survey,
  who skew toward enrolment: GPA 2.88 against 2.59 for the 26% who did not");
- (b) name it in `fit_reason` only;
- (c) leave it as the existing anomaly note.

Recommendation: (a). It is the same treatment as `lt_vehicle_loan_default_prediction`: the data is a selected subset
of what the actor would want.

**2. About 6% of rows are not juniors in school at the prediction point**

Population by `X2ENROLSTAT` (spring 2012):

| status | rows | Yes rate |
|---|---|---|
| In base-year school | 13,988 | 0.799 |
| Transfer | 2,293 | 0.641 |
| Dropout | 373 | 0.174 |
| Home school | 216 | 0.407 |
| Unknown status | 157 | 0.643 |
| Early graduate | 152 | 0.507 |
| Out of scope | 87 | 0.529 |
| Not in base-year school or reason unknown | 57 | 0.404 |

Also, 471 rows answer "not attending high school" (`S2ENROLLHS12`). My junior screening never sees a current
dropout or an early graduate: they get re-engagement or are past my decision. They are easy cases, mostly "No", and
the status is a shipped input.

Measured effect on the score:

| | all test rows | test rows in school (16,281) |
|---|---|---|
| LightGBM, all features | 0.8884 ± 0.0055 | 0.8849 ± 0.0052 |
| trained on in-school rows only | 0.8862 | 0.8832 |

The effect is small (-0.0035), so it changes the meaning of the task more than the score.

Options:
- (a) keep every row and add a note naming the 1,042 rows outside the junior population;
- (b) keep only students in high school in spring 2012 (`X2ENROLSTAT` in base-year school or transfer), filtered on
  an input and not on the label.

Recommendation: (a). The task stays a superset, the gain from (b) is small, and dropouts are a population a broader
programme also targets.

**3. Inputs: I would not hold most columns, but the fit reason states this and the gap is moderate**

What I actually hold is the district record plus, at most, a short junior survey.

| feature set (columns) | ROC AUC, all test rows | test rows in school |
|---|---|---|
| GPA of grades 9-11 only (3) | 0.805 ± 0.008 | |
| District records (22): GPA and credits 9-11, sex, race, ethnicity, enrolment and dropout status, poverty, math test, absences, suspensions, highest math and science course, any AP, number of high schools, birth date | 0.851 ± 0.005 | 0.843 |
| Records + 8-item junior survey (30): education expected, college plans for 2013, FAFSA intent, PSAT, college-exam talk, certainty, affordability, HS plan | 0.874 ± 0.006 | 0.868 |
| All 1,979 columns | 0.888 ± 0.006 | 0.885 |

This independently reproduces the record's "28 columns 0.868 vs 0.880": the gap is 0.014 with a short survey and
0.037 with records only. The parent, teacher and administrator questionnaires add little. Keeping all columns is a
benchmark choice the fit reason already names. No change proposed.

**4. Answer timing: late answers are fall-of-senior-year answers (noted; no leak found)**

| first follow-up student answer (`X2SQDATE`) | rows | Yes rate |
|---|---|---|
| Jan to Apr 2012 | 12,096 | 0.79 to 0.82 |
| May to Jun 2012 | 2,023 | 0.71 |
| Jul to Oct 2012 | 1,976 | 0.52 to 0.61 |

The parent's answer date shows the same gradient. The date columns are dropped, which is right. The late answerers'
S2 items (college plans for 2013, FAFSA intent) describe the start of senior year, a few months past the stated
point and still a year before the outcome window opens. The single-feature probe tops out at 0.78 (the GPA). The
notes already state "10% to 29% later, last October 2012". This is a known imprecision of the prediction point, not
a leak. No change.

**5. Target: an acceptable proxy**

"Ever attended any postsecondary school by February 2016", including less-than-2-year schools, self-reported. My
programme's own outcome is usually enrolment in the fall after graduation (Clearinghouse-matched) and often counts
only 2-year or 4-year colleges. The target is broader and later, but I would act on it: a student unlikely to enrol
anywhere within 2.5 years is exactly whom I advise. Under USE-5 this is close enough, and `predicted` states it
plainly.

The 263 early starters (dual enrolment, early graduates) overlap finding 2. Their label is partly settled by an
activity I can see at the point (`S2DUALCLG` Yes: Yes rate 0.876 against 0.848 for No), but it is far from
deciding. No change.

**Would I use it?**

Yes, as a ranking to target outreach. I would trust it because the GPA, test score, expectations and plan items
lead the single-feature screen (education expectations alone score 0.76), which matches practice: counselors use
GPA and expressed plans. I would distrust it for later cohorts (2009 cohort, before FAFSA simplification and the
test-optional shift) and for exactly the students who disengage (finding 1).

**Sources**

- `dataset.py` and README of the definition; record front matter and `## Comments`; the panel's claims, context, check
  and probe summaries.
- NCES HSLS:09 pages (nces.ed.gov/surveys/hsls09).
- NCES PEAR restricted-use file and its first-look report:
  https://nces.ed.gov/use-work/dataset/high-school-longitudinal-study-2009-hsls09-postsecondary-education-administrative-records-restricted-0
  and https://nces.ed.gov/pubs2024/2024022.pdf
- Rules: USE-5, USE-8 (selection paragraph), USE-3; MET-7, MET-8, MET-9, MET-18.

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include, after two small fixes.** Real task (college enrolment from information held at end of grade 11); features match their survey rounds; no outcome leak found; not trivial (all features AUC 0.888 vs best single 0.767); grouping by school sound.

**Checked**
- 17,323 rows x 1,981 columns, 75.3% Yes, 934 schools (median 18).
- Rounds: base year 2009 (S1, P1, M1, N1, A1, C1, X1); first follow-up spring 2012 (S2, P2, A2, C2, X2); six transcript summaries grades 9-11 (X3T*). Nothing from 2013 Update or 2016 follow-up; no weights, no IDs.
- Missing codes converted to NaN; ~34% cells missing.
- Source: NCES public use, "ever attended college by Feb 2016". Cited paper (BDCC 9(4):99) uses low-SES subsample, 3-class target, RF AUC 0.86; imputation/SMOTE appear to run before CV, so not a clean reference.
- LightGBM, 3-fold grouped by school.

| Feature set | AUC (mean ± sd) | Log loss |
|---|---|---|
| All features | 0.888 ± 0.006 | 0.356 |
| 8 features (GPA 9-11, SES, student/parent expectations, math, ever dropped out) | 0.857 ± 0.004 | 0.391 |
| Base year only | 0.848 ± 0.007 | 0.403 |
| School admin/counsellor items only | 0.718 ± 0.014 | 0.502 |
| 11th-grade GPA alone | 0.767 | 0.470 |
| Student degree expectation alone | 0.760 | 0.467 |
| Prevalence | 0.753 | |

Top gain: S2TYPEPS2013, S2REQTYP4YR, GPA 9-11, S2EDUEXP; all known before the outcome.

**Concerns, most serious first**
1. **Zero credits stand in for a missing transcript.** 1,770 rows have X3TCRED11TH = 0; 576 of them were in base-year school in spring 2012 with GPA NaN → transcript never obtained. 47% Yes vs 78% for the rest; transcripts collected 2013-14, after the prediction point. Change: credits to NaN where transcript missing (or flag); check X3TCRED9TH/10TH.
2. **Label and sample undocumented.** Rows are 2016 follow-up respondents only (~74% of 23.5k); nonresponse likely outcome-related; "attended" includes <2-year institutions, self-reported. Name source variable and row filter; state unweighted.
3. **Redundancy** (constructs in both rounds, raw items next to scales, school A/C items repeated). Acceptable; optionally drop exact duplicates (race/sex in both rounds).
4. **Prediction point not stated** (end of grade 11, spring 2012); transcript GPAs recorded later but describe known grades.
5. **Evaluation:** school grouping right (school features alone 0.72 AUC); 3 folds stable; ROC AUC or log loss, not accuracy.

**Could not check**
Public-use file row counts / codebook match; exact source variable (S4EVRATNDCLG vs X4EVRATNDCLG); suppression/perturbation effects.

Sources: https://www.mdpi.com/2504-2289/9/4/99, https://nces.ed.gov/surveys/hsls09/tables/plansafterhighschool_2009_c6.asp, https://catalog.data.gov/dataset/high-school-longitudinal-study-of-2009

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict: not gameable.** No exploit beat the honest baseline; strongest features are ordinary end-of-grade-11 predictors (plans/expectations, GPA 9-11, SES, maths).

**Baseline:** default LightGBM on all 1,979 features, the kit's scorer (ROC AUC), 9 splits: 0.8800 0.8900 0.8796 0.8869 0.8849 0.8807 0.8804 0.8832 0.8851, mean **0.8834**.

| Attempt | Mean AUC | Gain vs baseline (range) | Kind |
|---|---|---|---|
| A. Row-order neighbour label (±25) as feature | 0.8832 | -0.0002 (-0.0016 to +0.0011) | would-be exploit; fails |
| B. Test-time smoothing within school (0.7 p + 0.3 school mean) | 0.8784 | -0.0050 (-0.0062 to -0.0034) | forbidden group context; hurts |
| C. Drop X3 transcript columns (GPA, credits 9-11) | 0.8794 | -0.0040 (X3 adds +0.004) | late-collected block check |
| C'. C + X3-missing flag | 0.8802 | -0.0032; flag adds +0.0008 over C | missingness check |

**Other probes:** row index alone AUC 0.505; leave-one-out neighbour label 0.48-0.50; 0.09% consecutive rows share a school (shuffled). 207 school-level columns constant within school; 2 of 948 school profiles shared by >1 school id; ≤0.4% test rows have a profile also in training. No duplicate feature rows. No X4 (2016) columns or target proxy; X3 (collected 2013-14) describes grades known by end of grade 11 (+0.004 AUC); X3 missingness (15%) follows spring-2012 status (80% dropouts, 8% in base-year school), adds +0.0008 beyond other features. 2013-plan items (S2TYPEPS2013 etc.) are spring-2012 plans, legitimate, strongest features.

**Owner changes (optional):** note that X3 was collected 2013-14 and the task assumes a school holds grades 9-11 at the prediction point (missingness effect negligible); keep `school` out of features and test-time context.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Verdict:** two decisions depart from precedent without a fact that sets them apart (the leaf/time basis; the
early starters under SEL-7 as amended), one departs in form only (the grades' missingness shipped without a curator
decision, where ELS's weaker case became issue 4). Race kept, the school grouping and the label window are consistent.

**Per decision**

| # | Decision (date) | Closest precedents | Result |
|---|---|---|---|
| 1 | Split `L-PLACE.groups`, `UnseenGroup` (11-27, checked 11-30) | ELS sibling `L-FORCED.groups` / `ForcedGroupedFromTemporal` (11-30, same curator, same day, "Align the split"); `in_vehicle_coupon_recommendation` moved to forced (Andrej, 11-18); the Survey branch of split_tree.md | departs without a stated reason |
| 2 | Keep the 263 early starters, 57 of them started in 2011, before the point (issue 2 A, 11-30) | SEL-7 amended 2026-11-29 (8a59b9d9, on main 17:04, the day before); `pheochromocytoma_paraganglioma_metastasis` issue 4 B (Lennart, 11-29) reversing a keep; `wild_type_attr_cardiac_amyloidosis` retired (11-26) | departs without a stated reason (possibly the amendment was not weighed) |
| 3 | Grades 9-11 shipped with their gaps; missingness a 2013-14 fact, cleared by a null test (panel change, 11-27; no CC line) | ELS issue 4 (12-12, open): `college_out_of_state` missingness from the 2006 interview, flag alone ROC AUC 0.516, taken to the curator; LEAK-10 later-pull clause (`onlinenewspopularity`, "stay with a note only when the traceable part shows none", a curator judgement, never a default) | outcome consistent; departs in form |
| 4 | Race and ethnicity kept (issue 4 A, 12-01) | ELS issue 3 A (12-01, follows HSLS); `cps88wages` (Myunghwan, 10-26), `nhanes_dxa_body_fat` keep ethnicity; principles.md tension row on a factor the actor may no longer use (law of today decides) | consistent (one wording question, below) |
| 5 | Grouped by the rebuilt school, 934 groups (11-30) | ELS grouped by high school (11-30, issue 2 B); coarser merges cannot leak (SPLIT-24) | consistent |
| 6 | Label: attended by Feb 2016, one cohort date | ELS issue 1 B moved to 72 months from entry because entry years 2003-05 gave 6-9-year windows | consistent: here every row shares one prediction point (spring 2012, `Samples: One Moment`), so one date is one horizon |

**1. Leaf and time basis**

Facts: both NCES siblings are `Survey` records, one national cohort each, both now hold out whole schools. ELS reads
its use case (a college scores its next entering class) as a later round with no usable windows → Forced step →
`L-FORCED.groups`. HSLS's use case (a district or college-access programme screens students at the end of 11th grade)
also scores later cohorts: its own time basis says "a later cohort cannot be tested", and `Samples: One Moment` is the
tree's own hint for "every case is predicted at one point" → `[ORDER.order]` no → Forced step. The HSLS time basis
instead reads "students at schools the survey did not sample", but:
- HSLS:09 is nationally representative, so a US school it did not sample lies *inside* what it covered; `[SUR.meets]`
  sends that to the Fill-in step, not the Place step (the Place step is "groups or places outside what the survey
  covered", example `early_learning_predictors`). Fill-in then asks `[FILL.later]`: the students to screen are later,
  → Order step → Forced step again.
- splits.md (UnseenGroup): "The source or the use case names the transfer; a group column alone does not make one."
  The `use_case` text names no new schools; only the time basis does.
- ELS's own time basis says the same about new schools ("an entering class brings students of high schools the
  college has not admitted from") and still lands on forced.

No walk of the tree from `Survey` reaches `L-PLACE.groups` for this use case. The data split is the same either way
(whole schools, 3 x 3); the leaf, the time-basis tag and line change, and the forced leaf goes to a reviewer (SPLIT-36).

**Reflection item (draft):**

N. **Time basis: `UnseenGroup` at the Place step, or `ForcedGroupedFromTemporal` like the ELS sibling?**

* **Problem:**
  - The use case scores later cohorts of 11th graders; the time basis says a later cohort cannot be tested, and the
    record carries `Samples: One Moment`, so the tree's Order step answers no and sends the split to the Forced step.
  - Schools the survey did not sample are inside the population HSLS:09 covered (national sample), which the Survey
    branch sends to the Fill-in step, not the Place step; no path from `Survey` reaches `L-PLACE.groups` here.
  - The ELS sibling, decided the same day under "Align the split", ships `L-FORCED.groups` for the same structure.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep `UnseenGroup`, writing the fact that sets it apart (the programme is used at schools it has no data from, and the cohort step is taken as secondary) | no change | the tree still lands on Fill-in, not Place; the later cohort is the main step the use case takes |
  | b | `L-FORCED.groups`, `ForcedGroupedFromTemporal`; same school-grouped folds; time basis line as in ELS ("one cohort; whole schools held out; not tested: a later cohort") | follows the tree and the sibling; no data change | a forced leaf goes to a reviewer |
  | c | A person's `AssumedStationaryRelation` reason (cohort 2009 to later years), `L-FORCED.assumed-unit` | names why later cohorts are taken as alike | only a person may set it; no definition reaches that leaf yet |

* **Recommendation:** b.

[^s36]: SPLIT-36 (Should): walk the tree from the record's collection type; forced leaves go to a reviewer.
[^s32]: SPLIT-32 / SPLIT-34: collection type and `Samples: One Moment` as hints to the Order step.
[^s8]: SPLIT-8: a forward use case without windows is forced.

**2. Early starters and SEL-7**

Facts (curation notes): 263 students, all Yes, first started a postsecondary school in 2011 (57) or 2012 (206) by
`X4PS1START` (year only); the 57 of 2011 are certain starts before the prediction point (spring 2012), so their label
("ever attended by Feb 2016") was already Yes when the features were recorded. The notes keep them because the 2012
answers that mark them are "far from deciding the label" (Yes rate 0.37 to 0.68).

SEL-7 as amended on 2026-11-29 (on main the day before issue 2 was decided): "When the features are dated per row and
the source shows that, for a group of rows it names, the label may already be known ..., that group is dropped and
the rest kept." It does not condition on whether the features reveal it. The same day, `pheochromocytoma_paraganglioma_metastasis`
issue 4 B (Lennart) dropped all 221 recurrent presentations because a label "can predate the presentation" for at
least 19 of 156 positives, reversing a keep. The 11-27 assessment lists this dispute under USE-3/USE-5; nothing seen
names SEL-7. Note: the review's context notes call SEL-7 "a sensitive-attribute rule", which it is not; the amendment's bearing
on issue 2 may have been missed for that reason. ELS's kept "44 early starters" are not a precedent: there the point
is college entry and the label (a bachelor's) is not known at it.

**Reflection item (draft):**

N. **Drop the students who had already started college at the prediction point (SEL-7 as amended)?**

* **Problem:**
  - 57 students first attended a postsecondary school in 2011, before the end of 11th grade; their label was Yes at
    the prediction point; 206 more started in 2012, some possibly before June.
  - SEL-7 (amended 2026-11-29) drops a group the source names whose label may already be known; the pheochromocytoma
    record dropped its recurrent presentations on that ground the same day.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep all 263 with the note (implemented), writing what sets it apart (dual enrolment is a course, not the decision the programme acts on) | no change | SEL-7 is a Must and names no such exception |
  | b | Drop the 57 of 2011, keep the 206 of 2012 with the note | removes the certain cases; the 2012 starts may fall after the point | 2012 cases with a spring start stay |
  | c | Drop all 263 | follows SEL-7 and the pheochromocytoma precedent fully | drops some starts after the point (year only) |

* **Recommendation:** c, or b if the curator reads the 2012 starts as mostly after spring; either is 0.3-1.5% of rows.

[^sel7]: SEL-7 (Must, amended 2026-11-29): a group the source names whose label may already be known is dropped.

**3. Grades' missingness (form)**

The notes keep the six transcript columns with their gaps after a test (claim items 18 and 43: the indicator alone
adds +0.000 LightGBM, +0.003 logistic, under a 0.007 fold spread), which fits the LEAK-10 later-pull clause
(`onlinenewspopularity`). But that clause is "a case-by-case judgment of the curator, never a default", and no CC line
covers it. The mechanism here is stronger than the one ELS just raised as issue 4: `X3TGPA11TH` missing-flag alone
ROC AUC 0.582 (column auditor; 16.8% of rows miss one of the six, Yes 0.557
against 0.792) against ELS's 0.516. ELS issue 4's Consistency line ("the HSLS sibling has no entry column read from a
later wave") is therefore not right: HSLS reads six columns from the 2013-14 transcript round. Proposal: one item for
the curator, the ELS issue 4 options mirrored (keep with a `Potential leak, kept on purpose:` note, as the null test
supports; or drop the six; no earlier source to fill from), and correct the ELS consistency line.

**4. Race kept (wording)**

Consistent with ELS and with the tension row (today's law decides; kept where it allows). The precedents of that row
name the law read (Test-Achats; Sex Discrimination Act s41); HSLS states "no law bars them for advising outreach"
without a source. A question, not a finding: cite what was read (Title VI and the post-SFFA federal guidance on race in
K-12 support programmes), so the claim can be checked.

</details>

<details><summary>Third round 2026-12-13: Mediator</summary>

**Mediator, third round (light): hsls09_postsecondary_enrollment**

Inputs: the prep (the decisions on trial, the row variants, the probes), the devil's advocate's report,
the record's issues 5-8 (lines 329-560 of the record), the definition's notes. No debate this round.

**Recommendation: ship as decided.** Every decision stands. No issue is proposed (the record's highest is 8; nothing
new opens 9). Three text fixes.

**The decisive experiment: the 146 without a credential**

The devil's advocate found that 146 of the 872 dropped rows had no high-school credential at the 2013 Update, and
that in this group 45.3% of the `X3CLASSES` = 1 students say No in 2016 (6.5% with a credential). Their No may be
correct: the 2016 item excludes classes taken during high school. Two questions decide what this is worth: does
dropping the 146 make the task easier, and do they behave like true No rows?

The same frame, the
same 5 school-grouped folds and the same LightGBM as the devil's advocate. Each variant is trained and tested on its
own rows.

| Variant | Rows | Yes rate | ROC AUC | outside `X3CLASSES` = 1 | mean OOF P(Yes) of the added rows |
|---|---|---|---|---|---|
| B shipped (6 D) | 16,394 | 0.792 | 0.9131 | 0.8006 | n/a (shipped No 0.43, Yes 0.899) |
| F shipped + the 146 (no credential) | 16,540 | 0.785 | 0.9143 | 0.8005 | 0.373 |
| G shipped + the 726 (credential) | 17,120 | 0.759 | 0.8873 | 0.7988 | 0.660 |

* With the 146 back, the score goes up a little (+0.0012). They score below the average shipped No row (0.373 against
  0.43), and within `X3CLASSES` = 1 the model tells them from the Yes rows at AUC 0.962. To the model they are
  ordinary No rows. So dropping them does not make the task easier.
* The whole 0.888 -> 0.913 gain comes from the 726 with a credential (mean P(Yes) 0.660, between the classes). That is
  the group Andrej's "late answer" reading covers, and the devil's advocate's mode effect supports that reading (No in
  12.4% of phone interviews against 6.7% on the web).

**Verdict on 6 D: stands; a text fix, not a reopen.** The fact moves the *reason* for 146 rows (for them "a late
answer" is probably wrong) but not the decision:
* Andrej decided with the 146 in front of him. The issue's Background (record line 385) said "146 of the 872 had no
  credential by the 2013 Update, so their classes may be dual enrolment, which the 2016 item excludes". The 45%
  against 6.5% turns "may" into "likely" but adds no new kind of fact.
* His decision gives a second reason that covers them as well: "since we have enough samples in general we can just
  drop those". 146 rows are 4% of the No class.
* The third round's question was whether the drops make the task easier for a non-target reason. For the 146 the
  answer is no (−0.0012), and for the 726 the gain is label noise removed under his reading.
* So no second curator would reverse 6 D on this fact. A curator might keep the 146 back for tidiness, but that
  changes nothing measurable and contradicts no rule (SEL-5's "rows a rule set" paragraph does not govern; the labels
  are the source's own). That does not meet the bar of an issue.

What stays is an overstatement in the Rows note, which calls all 872 late answers (text fix 1).

**Per decision**

| # | Decision | Verdict | What was tried |
|---|---|---|---|
| 6 D | drop the 872 contradicted No | stands | 3 families, A/B/C/D/E variants (devil's advocate); 146/726 split (here): the gain sits on the 726, the 146 are No-like and score-neutral; stacking on P(2013 nonresponse) adds 0.000 |
| 5 B | drop the 57 of 2011 | stands | the 57 back: −0.0018, mean P(Yes) 0.45; spread over all `X3CLASSES` values |
| 7 B | repair transcript zeros, mask the 113 | stands | the kept real credits with GPA −9 (39/54/50 rows on the shipped rows) have Yes rates 0.795/0.63/0.70 against 0.792: no channel; text fix 2 |
| 8 B | `L-FORCED.groups` | stands | 0 shared schools; random 0.912 against grouped 0.909 |
| 1 B, 3 B, 4 A | inputs, religion, race | stand | nothing that bears on them changed |

**Other points raised**

* **The ~99 of 804 unchecked No rows (2013 nonrespondents).** Not an issue. The Rows note already says they cannot be
  checked and stay. Dropping all 804 (variant D) gives 0.9134 against 0.9131, and the symmetric variant (C, only 2013
  respondents) selects on a response the features predict (AUC 0.66/0.74), raising the score while the rest gets
  harder (outside stratum 0.744). Neither alternative is better, and no curator would reasonably pick one on this
  evidence.
* **The 7 B option-row wording.** The decided row says "credits set to missing where that grade's GPA is missing".
  The Resolved line and the code (`cred.mask(gpa.isna() & (cred == 0))`) set only *zero* credits to missing. The
  departure is sound and written in the Resolved line, so the row text is stale (text fix 2).
* **Nonresponse to the 2013 Update.** Its share in the No class rose from 18.8% to 23.6%. The features predict it, but
  the label model gains nothing from it (stacked 0.9128 against 0.9131). Not an issue.
* **The two columns the exact-copy fix brought back** (`S2GENS12`, `S2APPHYSIC12`) are 2012 answers. Not an issue.
* **Task gamer and transductive channels:** none this round (light). No `Potential leak` note is needed for the drops.

**Text fixes**

1. `dataset.py` Rows bullet of issue 6 (and the Resolved line if wanted): after "their 2016 answer is a late answer
   that misses attendance the 2013 Update recorded", add a clause like "for 726 of them, who held a high-school
   credential then; the other 146 had none, so their classes may have been dual enrolment, which the 2016 item
   excludes, and their No may be right (they score like other No rows: ROC AUC 0.914 with them back against 0.913)".
   Regenerate the README.
2. Record issue 7, option row B: "credits set to missing where that grade's GPA is missing" -> "zero credits set to
   missing where that grade's GPA is missing (implemented)".
3. Record issue 7, Resolved line: "the 39, 56 and 52 students with a GPA coded missing but real credits" counts the
   rows before the 872 left; on the shipped rows they are 39, 54 and 50.

</details>

<details><summary>Third round 2026-12-13: Devil's advocate</summary>

**Devil's advocate, third round (light): hsls09_postsecondary_enrollment**

Verdict: **ship as decided.** The second round's row drops make the shipped score higher (ROC AUC 0.890 -> 0.913),
but no test finds a non-target channel. The gain comes from a different evaluation population: the 872 contested No
rows were the hardest rows, and they are gone. What a model learns is unchanged, the scores outside the 2013
"taking classes" group stay flat, and the methods rank in the same order. Nothing needs to change. Two small text
points follow (finding 2, decision 7).

Folds: the prep's 5 school-grouped folds on the 17,266-row frame
(after issue 5). Each variant is trained and tested on its own rows. LightGBM uses the prep's settings, random forest
has 200 trees, and the linear model is a scaled logistic regression on the numeric codes (C 0.05).

**Part 1: did the class-specific drops make the task easier for a non-target reason?**

**Finding 1 (tested, no problem): the gain is an evaluation-population effect, not a channel**

Every family scores 0.02-0.03 higher after 6 D. On the rows outside `X3CLASSES` = 1, every family scores the same
as before.

| Family | A: all rows (before 6 D) | B: shipped (6 D) | gain | outside `X3CLASSES`=1, A / B |
|---|---|---|---|---|
| LightGBM | 0.8904 | 0.9131 | +0.023 | 0.7995 / 0.8006 |
| random forest | 0.8778 | 0.8995 | +0.022 | 0.7829 / 0.7830 |
| linear | 0.8440 | 0.8735 | +0.030 | 0.7502 / 0.7547 |

* The method ranking is unchanged. LightGBM beats the random forest by 0.013 before and 0.014 after, and beats
  the linear model by 0.046 before and 0.040 after. The drop narrows the boosted-vs-linear gap a little and does
  not reorder anything.
* Training is not distorted. On all 17,323 rows, the shipped-trained model scores 0.8877 against 0.8888 for the
  all-rows model (prep, `variants/`). A model fitted on the shipped rows ranks the full cohort as well as one fitted
  with the 872.
* The 2013 nonresponse channel is not used, although it exists. The No class now holds more 2013 nonrespondents
  (23.6% against 18.8%; Yes 9.9%). Features predict nonresponse, and P(nonresponse) ranks No at AUC 0.699 before
  and 0.713 after. But stacking out-of-fold P(nonresponse) onto the label model adds nothing: 0.9131 -> 0.9128
  shipped, and 0.8904 -> 0.8901 before. The label model already carries that signal, and it is the same engagement
  signal the target needs.
* `X3CLASSES` = 1 alone scoring 0.905 does not mean the drop made this possible. That group is pure Yes under any
  treatment that trusts the 2013 record: recoding the 872 to Yes (option E below, which is issue 6's C) makes it
  pure too. `X3CLASSES` is no feature, and it records the target's own event (attendance in November 2013).

What this means: after 6 D the benchmark reports about 0.02 more AUC than the full 2016-respondent cohort would give,
because the No rows that looked most like Yes are no longer in the test set. If the 872 are misreports (Andrej's
reading), that 0.02 is noise removed from the label, which is a target reason. If they are true No, it is selection.
The facts below favour misreports for most of them.

**Facts on the 872 that bear on the "late answer" reading (none of them asked before in this form)**

All rows after issue 5.

| Among `X3CLASSES` = 1 (11,423) | n | labelled No in 2016 |
|---|---|---|
| 2016 interview: full web | 9,173 | 6.7% |
| 2016 interview: full phone (CATI) | 1,538 | 12.4% |
| 2016 interview: abbreviated web / phone | 502 / 210 | 9.4% / 11.0% |
| 2013 answer by the student / by a parent | 5,641 / 5,782 | 9.1% / 6.2% |
| no high-school credential by the 2013 Update | 322 | **45.3%** |
| credential by the 2013 Update | 11,101 | 6.5% |

* The contradictions nearly double in phone interviews (12.4% against 6.7% on the web). That is a mode effect on the
  2016 answer, which supports "a late answer issue". Parent-proxy 2013 answers contradict the 2016 label less often
  than students' own answers, so proxy plans do not explain the 872. Together with the second round's finding that
  the No rate does not depend on whether the 2013 answer came before 1 November (7.2% against 7.0%), this backs
  Andrej's reading.
* The exception is the students without a credential in November 2013: 146 of the 872, 45% No. They were most
  likely dual-enrolled while still in high school. The 2016 item excludes classes taken during high school, so
  their 2016 No can be correct.
* No independent check is possible. The public file suppresses the administrative matches (NSLDS, the FAFSA/CPS
  flags `X4NSLDSSTAT`, `X4CPS1314STAT`..`1617STAT` are all -5), and `X4EVRATNDCLG`/`X4FB16ENRSTAT` only copy the
  2016 answer.

**Finding 2 (wording, minor): the Rows note calls all 872 late answers**

The `dataset.py` notes say: "their 2016 answer is a late answer that misses attendance the 2013 Update recorded". For
146 of the 872 (no credential by the 2013 Update, 45% No in that group) the 2016 No may be correct (dual enrolment,
which the 2016 item excludes). The decision does not change: Andrej dropped all 872 knowing the 146 from issue 6's
background. Only the sentence overstates.
* Options: (a) leave as is; (b) add "146 of them had no high-school credential in November 2013, so their classes may
  have been dual enrolment, which the 2016 item excludes".
* Recommendation: b, one clause. Reflection: the apply step generalised the curator's reason to every row; the
  record's background had the 146.

**Residual asymmetry: the unchecked No rows of 2013 nonrespondents**

A model of P(`X3CLASSES`=1 | features) among No-labelled 2013 respondents (OOF AUC 0.707, roughly calibrated by
quintile) expects **about 99 of the 804** unchecked No rows to be the same kind of contradiction. That is 2.9% of the
shipped No class (25% among respondents, 12% here, since nonrespondents are less engaged). Taking them out together
with the other 2013 nonrespondent No rows changes nothing: variant D, 0.9134 against 0.9131.

**SEL-5 as amended 2026-12-12**

The 872 are not rule-made labels. The documented source, the 2016 interview, backs each one, and no rule the source
names would have set it. So SEL-5's "rows a rule set only part of ... go" paragraph does not govern the drop. 6 D
rests on Andrej's reading of the label. Read by analogy, its clause "rows that cannot be told apart from them go
too" would point at the 804 unchecked No rows (variant D). That makes no difference (+0.0003), so nothing turns on
the rule. The structure has a precedent: `kepler_dr24_tce_vetting` dropped only one class's unbacked rows under
SEL-5. Leak probe 19 (`probe leak --raw`: rows `_clean` removes against the kept ones, by class) was never run on
this dataset. It would flag the 872, all No, as "a filter on the outcome", by design, and the notes already say why.

**Options for issue 6 against the shipped state (LightGBM; random forest and linear in the devil's advocate's results)**

| Variant | Rows | Yes rate | AUC | outside `X3CLASSES`=1 | What it does | Pro | Con |
|---|---|---|---|---|---|---|---|
| B keep as decided (6 D) | 16,394 | 0.792 | 0.9131 | 0.8006 | as shipped | Andrej's decision; no contested label; method order unchanged | 0.02 above the full cohort; ~99 like cases stay unchecked |
| A restore the 872 | 17,266 | 0.752 | 0.8904 | 0.7995 | issue 6 A | the released label | keeps ~800 likely misreports (mode effect) as No |
| E recode the 872 to Yes | 17,266 | 0.803 | 0.8991 | 0.7983 | issue 6 C | keeps the rows | labels 146 probable dual enrolments Yes |
| C symmetric: only 2013 respondents (every kept No checked) | 14,310 | 0.818 | 0.9201 | 0.7440 | drops all 2,084 nonrespondents of the 2013 Update, both classes | every row checked the same way | selects on a post-point response that features predict (AUC 0.66/0.74); higher score, harder rest; loses 13% |
| D also drop the 804 unchecked No | 15,590 | 0.833 | 0.9134 | 0.8049 | the SEL-5 "cannot be told apart" reading | removes the ~99 expected misreports | another one-class drop; no gain |

Recommendation: B, with finding 2's clause. The "symmetric" variants are not better. C raises the score further and
selects on survey response, and D changes nothing.

**Looked, sound**
* The 57 early starters (5 B): with them back, the shipped model scores 0.9113 against 0.9131, and their mean P(Yes)
  is 0.45, the level of a No row. They spread over all four `X3CLASSES` values, so there is no channel.
* The two columns the exact-copy fix brought back (`S2GENS12`, `S2APPHYSIC12`) are 2012 student answers, known at
  the point. The leak probe's exact-copy count is 0, and the score moved 0.886 -> 0.888 with issue 5 and 7 together.
  No concern.
* Group leakage: random 0.912 against grouped 0.909, and 0 shared schools (prep probes).

**Part 2: the decisions on trial**

| # | Decision (Andrej) | Case against | Test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 6 D (12-12) | drop the 872 contradicted No | selection on the outcome makes the task easier | three families on A/B, outside-stratum AUC, stacking on nonresponse, 804 hidden estimate, symmetric variants | 0.888 -> 0.913 / 0.8904 -> 0.9131; outside 0.7995 -> 0.8006; stack +0.000; ~99 hidden | **stands** (note clause, finding 2) | LEAK definition ("a selection that depends on the outcome"), probe 19; SEL-5 not governing |
| 5 B (12-12) | drop the 57 started 2011 | none found | the 57 back | -0.0018 (prep), P(Yes) 0.45 | stands | SEL-7 (11-29) |
| 7 B (12-12) | repair transcript zeros, mask 113 | the apply step kept real credits where GPA is -9, against the notes | Yes rate of those rows | 39 / 54 / 50 rows in grades 9/10/11 on the shipped rows (Yes 0.795 / 0.63 / 0.70, base 0.792) | stands; text fix | CLEAN-10 |
| 8 B (12-12) | forced leaf `L-FORCED.groups` | none | prep's leak probe: 0 shared schools | 0.0 | stands | SPLIT-8 |
| 1 B, 3 B, 4 A | inputs, religion, race | not retested; nothing changed that bears on them | none | none | stand (second round) | |

**7 B, the departure.** The decided option row (record line 480, "credits set to missing where that grade's GPA is
missing (implemented)") describes what the notes asked for. The Resolved line (491-493) says what was done instead:
real credits with a GPA of -9 kept. The departure is sound, since only the zeros are the artefact. It covers 143
values on the shipped rows (the brief's 39/56/52 count the rows before the 872 left), and their Yes rates sit at or
below the base rate, so they carry no channel. The option row should be adapted to say "zero credits set to missing
where that grade's GPA is missing". Reflection: the apply step departed from the notes for a reason and wrote it in
the Resolved line, but left the "(implemented)" option text unchanged.

**Why nothing was missed in the decisions themselves**
The second round recorded 6 D's con ("selects on the outcome") and measured the 0.910/0.913 gain. What it did not
show is where the gain sits: on the pooled mixture, nothing within strata, and no learned channel. That evidence was
missing, and it is now here. It confirms the decision rather than overturning it.

</details>
