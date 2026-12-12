---
unique_name: els2002_bachelors_attainment
name: Education Longitudinal Study of 2002 (ELS:2002), base year to third follow-up public-use file
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- Survey
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
original_source: GOV Website
year: '2015'
collection_period: 2002-2012
domain: education
problem_type: Binary Classification
source_links:
- https://nces.ed.gov/surveys/els2002/avail_data.asp
- https://doi.org/10.1177/23328584241258741
- https://arxiv.org/abs/2301.03784
- https://nces.ed.gov/datalab/onlinecodebook
v2_path: datasets/_dev/tabarena-v0pt2/els2002_bachelors_attainment/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: NCES's national cohort of 2002 high-school sophomores followed to 2012, with bachelor's degree attainment as the outcome; Gándara et al. (AERA Open 2024) model it for 15,244 students with 27 predictors and name the colleges' decisions; a wave cut decides the features.
- Source: National Center for Education Statistics, Education Longitudinal Study of 2002 (ELS:2002): it "follows a nationally representative cohort of 10th-graders in 2002 and 12th-graders in 2004"; base year 2002, first follow-up 2004, high-school transcripts 2005 (restricted-use only), second follow-up 2006, third follow-up 2012, postsecondary transcripts 2013 (study page); "Thirty-three percent earned a bachelor's degree or higher" by 2012. Public-use data through the Online Codebook, where "each one includes all prior follow-ups", up to the third follow-up; restricted-use data under licence (avail_data.asp). Student and school counts are not stated on the pages read; the year waits for the public-use file we pin.
- Use case: a college's student-success model predicts degree completion to inform admissions, budgeting and student-success interventions (Gándara, Anahideh, Ison, Picchiarini, "Inside the Black Box: Detecting and Mitigating Algorithmic Bias Across Racialized Groups in College Student-Success Prediction", AERA Open 10, 2024, abstract); they keep "students who attended four-year postsecondary institutions" and "label students with a bachelor's degree and higher as the favorable outcome" at the third follow-up (Data Sources). Fit approximate: a national survey sample stands in for a college's own students; their features (demographics, socioeconomic traits, grades, college preparation, high-school context) are what a college knows at entry. Regime grouped by high school (the survey samples students within schools) or IID as in the paper (80:20 random, stratified by outcome and race, 30 repeats); to decide.
- Siblings and duplicates: `hsls09_postsecondary_enrollment` (`TBD -> Yes`, 4) and `hsls09_secondary_student_achievement` (`TBD -> Yes`, 3): the later NCES cohort with other outcomes, a different dataset (PROV-7); `predict_students_dropout_and_academic_success` (`Yes`) and `upv_university_student_dropout`: university records of other countries. External collections: none found.
- Better data: from the gap scout for education; no further search this round.
- Papers and pages: the NCES study and data pages; Gándara et al. 2024 (text read from the arXiv PDF, Data Sources and Analysis Methods; the variable list is in their Appendix C, not read).
- Metric: Gándara et al. report accuracy with fairness measures (parity of false negative rates and others), no threshold or costs fixed (MET-6), so the fallback `roc_auc` (MET-8); inputs none (survey weights ship, no source scores with them).
- Risks for /add-dataset: hundreds of variables across waves: cut the features at the prediction point (college entry, the 2004 or 2006 wave) and drop every later postsecondary variable (LEAK); the four-year-institution filter uses attendance known only after high school (decide the prediction point, USE-3, USE-7); the public-use file coarsens or suppresses variables; heavy missingness (the paper drops incomplete rows); race and ethnicity as features (the paper's question; the curator decides); a cohort of 2002 to 2012.
- Priority: gap + (education), use case + (a published ML study names the decisions), source + (NCES with codebook), shape + (15,244 students, 27 mixed predictors, schools), risk - (the wave cut and the filter).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for education.
- as published: a national sample of 2002 high school sophomores followed in 2004, 2006 and 2012; Gándara et al. 2024 model 15,244 students; the public-use file holds all four waves (total rows and schools to ...; target: bachelor's degree attainment by 2012; access: open.
- Why: a strong federal source with a codebook, open download, a measured long-run outcome and a published ML use of the task that names the decision
- Adds: a degree-completion task grouped by school; an older sibling study of HSLS:09 in the same NCES program with a different cohort and outcome, so the curator may take one or both

**Assessment (AI, 2026-11-27):** collection facts set from the public-use file (SPLIT-32, SPLIT-34): `Survey` (NCES's own longitudinal sample of 10th graders of 2002, by its sampling design); `Samples: Over Time` (the prediction point, entry into the first four-year college, falls in 2003 to 2006 for the kept students, 92% in 2004); `Time: Dated` (`F3PS1START`, the entry year; the public file keeps the year, not the month); `Target: Fixed Delay` (attainment read at one shared date, the 2012 interview). Download: the NCES DataLab Online Codebook serves the public-use CSVs without an account (ELS:2002-12 including PETS, NCES 2015-314, file dated 2015-04-01): 16,197 students, 4,012 columns; 6,820 first entered a four-year institution, 6,473 kept (66.1% with a bachelor's or higher). Gándara et al.'s n = 15,244 does not match the four-year filter on this file; their Appendix C variable list was not found.

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes; disputed: SEL-6, LEAK-23, LEAK-24 and USE-5 (the degree read at one date, six- to nine-year windows), USE-3 (the feature scope against the HSLS sibling); for the curator: issues 1-3. Priority 3: gap 0, use case +, source +, shape +, risk - (gap: education is not thin among the accepted definitions; risk: an open Must issue on the label window).

CC (2026-11-30, Andrej): the target is a bachelor's degree within 72 months of the first entry into college, not the degree held at the 2012 interview (review issue 1, B: "Bachelor's within 72 months of entry."); entrants of 2003 to 2005 only, the 36 without an entry year dropped, the 44 early starters kept with a note.

CC (2026-11-30, Andrej): the split is aligned with the NCES sibling `hsls09_postsecondary_enrollment`, both grouped by school, and each keeps its input policy (review issue 2, B: "Align the split, keep the input policies."); here the 40 columns a college holds at entry stay.

CC (2026-11-30, Andrej): the declared split (grouped on `high_school`, the base-year high school from the student id, 733 schools, 3 repeats of 3 folds, about 2,120 test students a fold, `ForcedGroupedFromTemporal`) is checked, changed from random students by review issue 2, B.

**Assessment (AI, 2026-11-30):** on the public file, `F3PS2BA` is -3 for every student without a bachelor's and set (33 to 100 months, none imputed) for every student with one; the new label keeps 6,357 students (entry 2003 105, 2004 5,960, 2005 292), 3,899 Yes (61.3%; by entry year 41%, 63%, 26%); 353 of the 4,252 degree holders by 2012 on these rows finished after 72 months. `dataset check`: 0 errors, 0 warnings, 40 features, 9 grouped splits. Group probe (LightGBM, 3 x 3 folds): ROC AUC 0.740 random and 0.740 grouped by high school, gap 0.000; task probe: random forest 0.751, linear 0.748, LightGBM 0.740, best single feature (`hs_gpa_band`) 0.705, dummy 0.5; leak probe: no feature alone above 0.705, missingness at most 0.519, no shared high school across a split, no gain of an entry year's own training rows. Race (issue 3) stays open after a consistency check.

**Assessment (AI, 2026-12-01):** race and ethnicity (review issue 3) stay in the definition; the curator's change mark of 2026-11-30 (drop) waits on the consistency check, which the HSLS sibling's issue 4 now answers: kept there on 2026-12-01 because no law forbids it and the predictions decide who gets advising and aid help, where considering sensitive features may make it fairer. The same reasons hold for a college's advising model after entry, so A keeps the two siblings alike; the curator's confirmation is asked in the issue.

CC (2026-12-01, Andrej): issue 3: race and ethnicity stay as a feature (A): "Agree." with the AI's answer of 2026-12-01, for the reasons given on the HSLS sibling (no law bars it for advising after entry, and the model decides who gets advising and student-success help); the drop marked on 2026-11-30 is withdrawn, so no exception to the rule on a factor the actor may no longer use is needed.

**Assessment (AI, 2026-12-01):** `race_ethnicity` (`F1RACE`) was never removed, so no code changed; the race bullet of `curation_comments` now records the decision in place of "Dropping it is a decision for the curator." `dataset check`: 0 errors, 0 warnings, 1 info (`groups_not_clustered`); 6,357 rows, 40 features, 9 splits grouped by high school (3 x 3 folds).

CC (2026-12-01, Andrej): verdict ship; every review issue is resolved, the definition stays as built (bachelor's within 72 months, 6,357 students, 40 features, whole high schools held out).

## Review

**Outcome:** added. The AI recommends shipping it after the panel's changes, which are made. The data is the public
student file of NCES's Education Longitudinal Study of 2002: 6,357 students whose first college was a four-year
institution, entered 2003 to 2005 (94% in 2004), with 40 features known at college entry (the 2002 and 2004 waves, the
high-school record, the entry facts). Since 2026-11-30 the target is a bachelor's degree within 72 months of entry
(61.3% Yes; issue 1, B) and whole high schools are held out, as in the HSLS sibling (issue 2, B); the score is ROC
AUC. Race and ethnicity stay as a feature (issue 3, A, 2026-12-01), as in the HSLS sibling.

Validity: the source is public, de-identified federal data and the use case (a four-year college's student-success
model at entry) fits approximately, as the source names it. No leak: the best single feature, the GPA band, reaches
0.705 against 0.758 for LightGBM on all, missingness indicators reach at most 0.523, no copies, and the task gamer's
best attack scored 0.7513 against 0.7517. The months-from-high-school-to-college column was already dropped as a leak.
Two features failed the prediction point by the definition's own actor test and are fixed: the 2002 IEP flag is
dropped (a college does not hold it), and whether the college is out of state is now read at the 2004 address, not the
2012 one. The target reads the degree at one date, so entrants had six to nine years; that is issue 1. The split is
random over students, because the data is one cohort with no later class to test on: grouping by high school, by the 2004 school or by stratum, and a forward run on
entry year all score within 0.01 of random.

Value: the task is neither trivial nor noise (LightGBM 0.758 on the 41 columns before the IEP drop; 0.7599 on the shipped 40 against 0.7610 with the flag, in a second run; best single feature 0.705; constant 0.5), and the
fallback ROC AUC holds: the source reports accuracy and fairness gaps with no threshold or cost, and the positive class
is the majority.

Quality: the panel found three wrong counts in the notes, a misquoted metric reason and a missing note on the 2012
response; all are fixed. After the changes `dataset check` passes and the leak and task probes flag nothing (probe run on 5 of the 9 default splits: random forest 0.757, LightGBM 0.749, best single feature 0.706; the out-of-state column's new missingness scores 0.526 alone).

Weighed: size and source for it, no gap (education is not thin among the accepted definitions); the narrow feature scope against the sibling
`hsls09_postsecondary_enrollment` was decided on 2026-11-30 (issue 2, B: each keeps its input policy).

Decided 2026-11-30: the 72-month label (issue 1, B) and the split by high school with the inputs as built (issue 2,
B); on the new rows LightGBM scores 0.740 grouped and random alike. Decided 2026-12-01: race and ethnicity stay
(issue 3, A).

**Main points:** Decided: the 72-month label (1, B), the split by high school with the inputs as built (2, B), and
race and ethnicity kept as a feature, as in the HSLS sibling (3, A). Nothing is open.

**Record judgment:** valid. The record's fields agree with the definition (the source year 2015, `GOV Website`,
`Binary Classification`, education). The screening's reading that Gándara et al.'s n = 15,244 matches the four-year
filter does not hold on this file (6,820 four-year entrants), as the Assessment of 2026-11-27 already says; their
Appendix C variable list was not found.

**Issues for Andrej:**

1. **Read the degree at the 2012 interview for every entrant, or within 72 months of each student's entry?**

   * **Problem:**
     - The label is read at the 2012 interview for all, so a 2003 entrant had about nine years to finish, a 2004
       entrant eight, a 2005 entrant seven and a 2006 entrant six, while a college office is judged on a fixed window
       from entry (the federal 150% rate, six years for a four-year degree)[^h-sel6][^h-use5].
     - 513 rows (8%) are not 2004 entrants (36 of them without an entry year), and the public file's months from entry to the
       bachelor's (`F3PS2BA`) would give every row the same 72-month window at no cost in degree holders[^h-leak23].
   * **Background:** the label is the source's and NCES's own (attainment eight years after the cohort's expected
     high-school graduation); option B is a construction of ours, and neither A nor B is the office's own number,
     completion at its own college (44.8% Yes), left out because the codebook's code for no credential from the first
     college (`F3PS1RETAIN` 4) also covers concurrent enrolment (the practitioner's own objection).
   * **Effect on the task:** a model learns that late entry predicts fewer degrees partly because late entrants had
     less time; with 92% in one entry year the effect on the score is small.
   * **Experiments:** share with a bachelor's by entry year under the two labels (counted on the shipped rows from
     `F3PS2BA`), and untuned LightGBM ROC AUC on the 9 shipped splits (3 repeats x 3 folds) with and without the 2005
     and 2006 entrants, removed from the training folds only, the test folds unchanged; 8.1% of the 2003 and 2004
     entrants' degrees came after 72 months.

     | Entry year | Rows | By 2012 (A) | Within 72 months (B) |
     |---|---|---|---|
     | 2003 | 105 | 53% | 40% |
     | 2004 | 5,960 | 69% | 63% |
     | 2005 | 292 | 32% | 26% |
     | 2006 | 80 | 15% | 14% (not followed 72 months) |
     | missing | 36 | | |

     | Training rows | ROC AUC |
     |---|---|
     | all entrants (as shipped) | 0.7517 |
     | without the 2005 and 2006 entrants in training | 0.7438 |

     The 2004-to-2005 gap is 0.37 under both labels, and the later entrants carry signal, not label noise.
   * **Consistency:** cirrhosis_patient_survival_prediction turned a follow-up ending on one date into an outcome
     within a fixed horizon over the rows followed that long (2026-10-14), and tunisian_fraud_detection_challenge cut
     its newest period with too little follow-up (2026-11-04); analcatdata_supreme's shared calendar window was
     rejected outright, but that window spanned decades.
   * **Panel:** the advocate keeps A as the source's label, measured near harmless; the critic and the precedent
     checker want B, a cheap fix of a Must; the mediator leans to B (its option D is B here, its B is C); the domain practitioner keeps A, with B as the fix if
     the window counts.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Bachelor's by 2012, exception recorded (implemented) | 6,473 rows, 66.1% Yes; the record states attainment by a cohort date, as NCES and the source define it | the source's label; the most rows | six- to nine-year windows mixed; departs from the cirrhosis and tunisian_fraud precedents |
     | B | Bachelor's within 72 months of entry | `F3PS2BA` 0 to 72; entrants to 2005; about 6,357 rows (the 80 of 2006 and the 36 without an entry year dropped), about 61% Yes | one window per row; the federal 150% window a college reports | our construction; the 44 early starters' clock starts at dual enrolment (default: kept with a note) |
     | C | Immediate entrants only | 5,956 rows, one eight-year window | the source's label with one window | drops delayed entrants, whom a college also admits |

   * **Recommendation:** B: the rule asks for one window per row, the fix is cheap and costs no degree holders, and
     the effect being small makes the change cheap, not unneeded; if you keep A, the exception is recorded with the
     fact that the label is the source's attainment by a cohort date. **Decision:** A, B or C?

   **Notes for the AI:** on B, read `F3PS2BA` in `ROW_COLUMNS`; keep `F3PS1START` 2003 to 2005; target
   `0 <= F3PS2BA <= 72` (reserve codes are no degree only when `F3ATTAINMENT` < 6; check that every Yes has a value);
   drop the 36 rows without an entry year; keep the 44 early starters with a note by default (their `F3PS2BA` counts from the 2003 entry; drop them only if
   Andrej says so);
   rename the target (`bachelors_within_72_months`), rewrite `question`, `predicted`, `changes`, the rows bullets and
   the time basis, re-run `dataset check`, the leak and task probes. On A, add the exception to the rows bullet: "The
   label is the source's (attainment by the 2012 interview, eight years after the cohort's expected graduation); kept
   against a fixed window from entry because 92% share one entry year and the measured effect is small (review
   issue 1, A)".

   [^h-sel6]: **SEL-6** (Must): "A label counted over one calendar window shared by all rows, instead of a fixed time
     after each row, supports only a look back at which rows drew the outcome."
   [^h-use5]: **USE-5** (Must): "Predict what the actor would act on, at the resolution they act on it. Check how the
     source built its label before accepting it."
   [^h-leak23]: **LEAK-23** (Must): a target with follow-up ending on one date "becomes an outcome within a fixed
     horizon, over the rows followed that long"; **LEAK-24** (Must): a target right-censored in the newest periods "is
     cut where follow-up is complete".

   **Andrej (2026-11-30, change):** Option B: Bachelor's within 72 months of entry.

   **Resolved (2026-11-30, Andrej):** B. The target is `bachelors_within_72_months`: `F3PS2BA` (months from the first
   postsecondary entry to the bachelor's) from 0 to 72. `F3PS2BA` is -3 for every student without a bachelor's, and
   every student with one has a value (33 to 100 months, none imputed). The rows keep the entrants of 2003 to 2005; the
   80 of 2006 and the 36 without an entry year leave, and the 44 early starters stay with a note (their months count
   from the 2003 entry). The result: 6,357 students, 3,899 Yes (61.3%); 353 of the 4,252 degree holders by 2012 on
   these rows finished after 72 months. `question`, `predicted`, `row`, `changes`, the rows and target bullets and the
   time basis are rewritten, and the counts in the notes are measured again on the new rows. `dataset check`: 0 errors,
   0 warnings. Task probe (5 of 9 splits): random forest 0.751, LightGBM 0.740, best single feature 0.705; the leak
   probe flags nothing.

2. **Treat this dataset and its NCES sibling `hsls09_postsecondary_enrollment` alike on inputs, split and protected attributes?**

   * **Problem:**
     - Two NCES surveys of a school cohort with one design, added in the same batch and reviewed by separate panels,
       ship opposite policies on the same facts: here 40 columns a college holds at entry and a random split, in
       `hsls09_postsecondary_enrollment` all 1,981 public columns of its 2009 and 2012 waves and a split by school.
     - The school effect is small in both (here 0.758 random against 0.756 grouped by high school, there 0.887
       against 0.887), so the split difference has no use-case reason behind it.
     - Both ship race and sex; here race is asked as issue 3, while HSLS keeps race, sex and the parents' race with a
       note and asks about religion in its own review.
   * **Background:**
     - Inputs: this dataset keeps 40 columns by the actor test, since a college does not hold the study's parent,
       teacher or school questionnaires[^s-use3]; HSLS's actor is a district or college-access programme at the end
       of 11th grade, which holds school-side records about its own students.
     - Colleges run entering-student surveys that ask degree aspirations (the CIRP Freshman Survey, BCSSE), so the
       two expectation scales pass the actor test (an inference, not measured); the IEP flag failed it and is dropped.
     - Split: the first college's id is suppressed in the public file, so only the high school can group this
       dataset.
   * **Effect on the task:** two tasks from one survey family are built on different input and split policies; a
     reader of the benchmark cannot tell which choice reflects the use case and which reflects the panel that
     happened to run.
   * **Experiments:** LightGBM ROC AUC; this dataset 3 folds x 3 seeds (the builder's run; the IEP rows from the
     column auditor's run), HSLS from its own panel (school-grouped folds).

     | Comparison | This dataset | `hsls09_postsecondary_enrollment` |
     |---|---|---|
     | all columns / actor-test list | 0.771 (all 2,249 public 2002 and 2004 columns) / 0.758 (41 columns) | 0.880 / 0.868 (28 columns a counselor holds; before the grades 9-11 were added) |
     | random / school-grouped split | 0.758 / 0.756 (grouped by high school) | 0.887 / 0.887 (after its review's fixes) |
     | with / without protected attributes | 0.758 / 0.758 (race) | 0.880 / 0.881 (sex, race, the parents' race and religion) |

     | Features (this dataset, auditor's run) | ROC AUC |
     |---|---|
     | 41 columns (before the IEP drop) | 0.7610 |
     | 40 columns without the IEP flag (shipped) | 0.7599 (within 1 SE) |

   * **Consistency:** keeping every column follows `early_learning_predictors` (issue 7 A, 2026-11-13), where the use
     case was reworded to fit the columns[^s-el]; this dataset's rows are chosen by events at college entry (first
     college four-year, entry 2003 to 2006), which closes that route here, so the actor differs (a college at entry
     against a district at the end of 11th grade).
   * **Panel:** the advocate and the mediator keep the narrow list, a college's record at entry; the precedent
     checker wants the wide one, so the siblings match; the critic said the expectation scales fail the actor test,
     which the mediator settled for the advocate; the HSLS panel agreed on grouping by school there.
   * **Sibling:** `hsls09_postsecondary_enrollment` asks the same question; decide once, the sibling's issue 1 carries
     the same options.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep both as built, each with its reason recorded (implemented) | this dataset: actor-test list, random split; HSLS: all columns, grouped split | each follows its own use case | the family looks inconsistent; the split difference has no use-case reason |
     | B | Align the split, keep the input policies | both grouped by high school (or both random), inputs as built | the split difference had no fact behind it | this dataset changes its folds |
     | C | Align inputs and split on the actor test | HSLS ships the counselor-held columns plus grades; both grouped by school | one policy for the family | HSLS loses most of its width (0.880 to 0.868) |
     | D | Align inputs and split on all columns | this dataset ships all 2002 and 2004 columns; both grouped by school | follows early_learning | this dataset's actor (a college) does not hold them |

   * **Recommendation:** B with both grouped by high school: the inputs differ for a stated reason (the actor), the
     split does not; race and sex stay in both with a note in each record (race here is issue 3), and religion is
     decided in HSLS's own issue 3. **Decision:** A, B, C or D?

   **Notes for the AI:** mark the same letter in both records. On B: this dataset gets a `Grouping` on its
   high-school key (the one its split audit used, 0.756) with leaf and time basis set as in HSLS, then
   `dataset check` and the group probes; both records get a CC line and a CHANGELOG entry. On A and on B, add to the
   features bullet: "Narrower than the sibling `hsls09_postsecondary_enrollment` on purpose: the rows are chosen by
   events at college entry, so the actor is the college and its record at entry sets the columns (review issue 2)".
   On C, this dataset keeps its 40 columns and is grouped by high school as on B; HSLS's issue 1 carries its cut. On
   D, read every public `BY*` and `F1*` column by prefix as HSLS does (dropping weights, flags and IDs), add the IEP
   flag back, rewrite `known`, `changes` and the features bullet, group by high school as on B, and re-run
   `dataset check`, the leak, task and group probes.

   [^s-el]: early_learning_predictors, issue 7 (Andrej, 2026-11-13): every column kept, use case reworded.
   [^s-use3]: **USE-3** (Must): "Name the prediction point: when the model is used and what is known then." The actor
     test: a feature ships when the actor of the use case holds it at the prediction point.

   **Andrej (2026-11-30, change):** Option B: Align the split, keep the input policies.

   **Resolved (2026-11-30, Andrej):** B, both grouped by school. This dataset gets a `Grouping` on `high_school`, the
   base-year high school (the student id's first four digits, anonymised; 733 schools, 1 to 40 students, median 7),
   with `split_leaf` `L-FORCED.groups` and the time basis `ForcedGroupedFromTemporal`: the use case scores a college's
   next entering class, which has no usable windows, so the tree's forced step holds out whole schools; the HSLS sibling
   keeps its own leaf (`L-PLACE.groups`). The 40 inputs stay, and the features bullet says why they are narrower than
   the sibling's. Group probe on the new label (LightGBM, 3 x 3 folds): ROC AUC 0.740 random and 0.740 grouped, gap
   0.000; random forest 0.752 across groups. The leak probe finds no high school on both sides of a split. `dataset
   check`: 0 errors, 0 warnings, 9 grouped splits of about 2,120 test students. The sibling's issue 1 records the same
   decision.

3. **Keep race and ethnicity as a feature?**

   * **Problem:**
     - `race_ethnicity` ships, as in Gándara et al., whose subject is the bias of such models across racial groups.
     - With "admissions" removed from the use case, no law bars race for advising after entry today (the 2025
       guidance that extended the admissions ruling to "all aspects of student life" was vacated), so the rule on a
       factor the actor may no longer use keeps it[^r-tension].
     - Some states' public universities bar it in risk scores (the practitioner's reading, states not named), and
       Texas A&M asked its vendor to remove it after public criticism.
   * **Experiments:** LightGBM ROC AUC 0.758 with and without it (3 folds x 3 seeds): the score does not decide.
   * **Consistency:** kept in `cps88wages`, `diabetes_130_us` and the HSLS sibling (`X1RACE`); issue 2,
     shared with the sibling's issue 1, covers both siblings.
   * **Panel:** the advocate and the precedent checker keep it; the domain practitioner drops it (Title VI risk,
     EAB's and Texas A&M's practice).
   * **Sources:** Gándara et al., Brookings summary
     (https://www.brookings.edu/articles/using-ai-to-predict-student-success-in-higher-education/); The Markup,
     2021-03-02 (https://themarkup.org/news/2021/03/02/major-universities-are-using-race-as-a-high-impact-predictor-of-student-success)
     and 2021-03-30 (https://themarkup.org/news/2021/03/30/texas-am-drops-race-from-student-risk-algorithm-following-markup-investigation);
     the vacated guidance, *AFT v. U.S. Department of Education* (D. Md., 2025-08-14), Hunton
     (https://www.hunton.com/higher-ed-counsel-and-strategic-solutions/fed-court-vacates-us-department-of-education-guidance-on-title-vi).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, use case a live advising model (implemented) | 40 columns | follows the precedents and the source's subject | a factor some colleges no longer use |
     | B | Drop | 39 columns | what some colleges do today | departs from the source and the HSLS sibling |

   * **Recommendation:** A: no law bars race for advising after entry, the source studies exactly this bias, and the
     HSLS sibling keeps it; dropping it costs nothing measurable, so B is also defensible. **Decision:** A or B?

   **Notes for the AI:** on B, remove `F1RACE` from `NAMES` and `CODE_LABELS`, rewrite `known` and the race bullet
   ("dropped: a factor the college would not use", review issue 3, B), re-run `dataset check`.

   [^r-tension]: principles.md, "Tensions", a rating factor known at the prediction point against a factor the actor
     may no longer use (P3 and P4; USE-1, USE-6): the factor leaves the features when today's law bars it for the
     actor (amended 2026-11-09, Andrej).

   **Andrej (2026-11-30, change):** Option B: Drop.

   **Answer (AI, 2026-11-30):** a consistency check before B is applied; race stays in the definition until you answer.
   - **The departure:** the rule on a factor known at the prediction point against a factor the actor may no longer
     use takes a factor out of the features only when today's law bars it for the actor[^r-a1]. No law bars race in a
     college's advising model after entry: the 2025 guidance that extended the admissions ruling to "all aspects of
     student life" was vacated, and "admissions" left the use case. So B departs from that rule.
   - **The precedents:** race and ethnicity are kept as inputs in `cps88wages`, `diabetes_130_us`,
     `nhanes_dxa_body_fat` and the HSLS sibling (`X1RACE`, its issue 1 asks about it now, issue 4 there); the one drop
     of a protected factor so far, `sex` in bemtpl97 and the EU motor tables, rests on a law (Test-Achats).
   - **The fact that could set this case apart:** what colleges do in practice. Texas A&M removed race from its
     vendor's (EAB's) risk score after The Markup's reporting (2021-03-30); the domain practitioner reads Title VI as a
     risk that keeps colleges from using it and cites EAB's and Texas A&M's practice; Gándara et al. study exactly the
     bias such a factor brings. No such practice is recorded for the precedents above.
   - **The score does not decide:** LightGBM 0.758 with and without race (3 x 3 folds, measured before the new label).
   - **The question:**

     | | Option | What it means |
     |---|---|---|
     | A | Keep race (implemented) | the rule as written; the precedents hold |
     | B1 | Drop as an exception | `**Exception to**` the rule for this dataset, the fact being what colleges do in practice (Texas A&M, EAB); the rule and the precedents stay |
     | B2 | Drop as an amendment | the rule gains "or the actors of the use case have widely stopped using it, even without a law"; then the HSLS sibling (issue 4 there) and the precedents are read again against it |

   - **Recommendation:** B1 if you want the drop: the practice is specific to college student-success scores and is
     documented, so it sets this case apart without changing how insurance, health or wage tasks are judged; B2 would
     reopen the precedents. **Decision:** A, B1 or B2?

   [^r-a1]: principles.md, "Tensions", the row on a rating factor known at the prediction point against a factor the
     actor may no longer use (USE-1, USE-6; amended 2026-11-09, Andrej).

   **Answer (AI, 2026-12-01):** the consistency question above is answered by your decision on the HSLS sibling.
   - **The sibling:** `hsls09_postsecondary_enrollment` issue 4 (the same drop of race and ethnicity) was decided keep
     on 2026-12-01 (A), with your reasons: "Since no law forbids it, we keep it. Also, the predictions would be used to
     decide who to choose for advising, application and financial-aid help, where considering sensitive features may
     even lead to more fairness."
   - **Why they hold here:** both reasons apply to this use case too. No law bars race in a college's advising model
     after entry (the 2025 guidance was vacated and "admissions" left the use case), and the model decides who gets
     advising and student-success help, the same kind of help as in the sibling. That is option A of the table above,
     and it keeps the two NCES siblings alike, as your note on the sibling's issue 1 asked.
   - **What would set this case apart:** B1 still needs a fact that holds for ELS and not for HSLS. The candidate is
     colleges' own practice (Texas A&M removed race from its vendor's risk score in 2021; the domain practitioner reads
     Title VI as a risk for colleges); HSLS's actor is a district or college-access programme, not a college. Taking
     B1 here would make the siblings differ on race.
   - **The definition is unchanged:** `race_ethnicity` (`F1RACE`) still ships; nothing was applied from the mark of
     2026-11-30.
   - **Recommendation:** A, for the reasons you gave on the sibling. **Decision:** confirm A here, or B1 (drop as an
     exception for colleges' practice) with the fact above as what sets ELS apart?

   **Andrej (2026-12-01, change):** Agree.

   **Resolved (2026-12-01, Andrej):** A: race and ethnicity (`race_ethnicity`, `F1RACE`) stay as a feature, as in the
   HSLS sibling, for the reasons given there; the drop marked on 2026-11-30 is withdrawn, so no exception to the rule
   on a factor the actor may no longer use is needed, and the siblings stay alike. No code changed (race was never
   removed); the race bullet of `curation_comments` now records the decision. `dataset check`: 0 errors, 0 warnings,
   1 info; 6,357 rows, 40 features, 9 splits grouped by high school. The record has the CC line.

**Review panel:** ship after changes (mediator). Claim audit: 30 claims, 26 hold (two with a wording fix), 3 refuted or partly refuted (minor, fixed), 1 untested. Blind review: include with changes; main concern the cohort filter, answered by the code (first institution four-year). Task gamer: no exploit. Debate: agreed on the split, the metric, no leak and the nine fixes; disputed: the target horizon (issue 1) and the feature scope (issue 2); race (issue 3) left to the curator.

<details><summary>Mediator</summary>

```text
Verdict: ship after changes.
Validity: SEL-1 holds (public de-identified federal data); USE-1 holds (approximate fit, USE-8 met); USE-3 holds
  except `individualized_education_plan` (fixed, dropped) and `college_out_of_state` at the 2012 address (fixed,
  read at the 2004 address); LEAK-1/LEAK-10 hold (`F3HS2PS1` already dropped; no exploit found); USE-5 with
  SEL-6/LEAK-23/LEAK-24: the 6-to-9-year mixed horizon is triggered on 8% of rows, effect measured small, the label
  choice to the curator (issue 1); SPLIT-36 holds (L-FORCED.random, ForcedIIDFromTemporal).
Value: TP-1..10 no flags (LightGBM 0.758, best single feature 0.705, dummy 0.5); MET-6/MET-8 roc_auc fallback holds.
Quality: three wrong counts, a misquoted metric reason and a missing response note fixed (writing.md, MET-16).
Weighed: size +, source + (Gándara et al. 2024 model this task), gap + (education, US cohort), feature scope ?.
For the curator: issue 1 (fixed horizon from entry or the source's cohort date), issue 2 (feature scope across
  the two NCES siblings), issue 3 (race kept or dropped).
```

Advocate and critic agree on the verdict class, on the split, the metric, the absence of a leak and on most fixes.
Two disputes are left: the target horizon and how strictly the narrow feature list applies its own actor test.

**Changes to make now (no decision needed)**

All in `datasets/_dev/tabarena-v0pt2/els2002_bachelors_attainment/dataset.py`; then `dataset check` and
regenerate the README. They hold under the shipped label (issue 1, A); if the curator takes D, items 1 and 8 are
rewritten for the new horizon.

1. **One horizon in the task summary** (USE-5; both sides agree). `question`: replace "by the age of about 26" with
   "by the 2012 interview, eight years after the cohort's expected high-school graduation". `predicted`: add "(six to
   nine years after the student's first entry)". The notes' "under six years to finish" stays.
2. **Counts in `curation_comments`** (writing.md, "notes match code"; claim auditor, reproduced): "the 303 students"
   -> "the 300 students"; "The 37 whose entry year" -> "The 36 whose entry year"; the Anomaly bullet: "53 rows joined
   in 2004 (freshened) and lack the 2002 data" -> "266 students first took part in 2004 and lack the 2002
   questionnaire; 53 of them (freshened in 2004) also lack the 2002 tests".
3. **Metric reason** (MET-1; paper text): "report accuracy and fairness gaps (statistical parity, equal opportunity,
   predictive equality, equalized odds) and fix no threshold or cost for a decision (MET-6)". Drop "predictive
   parity" and "at the default threshold".
4. **Weights sentence** (MET-16, as in HSLS and ANES): "The design weights are not used: the 2002 sampling does not
   depend on the outcome, but a row needs a 2012 response, which can; the source scores unweighted."
5. **`use_case`: remove "admissions"** (tension row on a factor the actor may no longer use, 2026-11-09; *SFFA*
   bars race in admissions; both sides and the precedent checker agree). Write "(Gándara et al. 2024 name budgeting
   and student-success interventions)", and say in the race bullet that the use case is a live advising model.
6. **`college_out_of_state` from the 2004 address** (USE-3, LEAK-1; both sides accept). In `NAMES`, `"F3PS1OUT"` ->
   `"F2PS1OUT"` (same 0/1 codes, reserve codes -3/-4/-8/-9 already in `RESERVE_CODES`). Note: equals `F3PS1OUT` on
   all 6,019 rows where both exist; 437 missing instead of 35; score 0.7610 either way.
7. **Drop `individualized_education_plan`** (`BYIEPFLG`; USE-3 by the definition's own actor test; conceded by the
   advocate; column auditor, practitioner). Remove it from `NAMES` and `FLAGS`, and update the missingness sentence
   ("74.5% ... most often the 2002 IEP flag (51%)") with the recomputed share. Cost 0.7610 -> 0.7599, within 1 SE.
   If the curator takes the wide scope of issue 2, it comes back with the rest of the 2002 roster.
8. **Rows note on early starters** (USE-11): "44 students first attended their four-year college in 2003, before
   their 2004 high-school credential (dual or early enrolment); they stay."
9. **Small notes** (claim auditor item 4; practitioner): one clause that `hs_attendance_pattern` uses a 2006
   recode of the spring-2004 status for 128 students; `fit_reason` also names financial aid (Pell) and full-time
   status as at-entry inputs a college holds that the file lacks.

**Issues for the curator, ranked**

**Issue 1 (P3/P4, Must rules against the source's label): a fixed horizon from entry, or the cohort date?**

* **Problem:** the label is read at the 2012 interview for all, so 2003 entrants had about 9 years, 2004 about 8,
  2005 about 7 and 2006 about 6. SEL-6 (Must) names exactly this shape, one calendar window instead of a fixed time
  after each row; LEAK-23 and LEAK-24 as applied to cirrhosis and tunisian_fraud set a fixed horizon over the rows
  followed that long. Here 8% of rows (513) carry another horizon than the 2004 class.
* **Effect, measured:** small. Only 8.1% of 2003-04 degrees came after 72 months; the 2004-to-2005 gap is 0.37 under
  both labels; training without 2005-06 rows lowers the score (0.7517 -> 0.7438), so they carry signal, not label
  noise.
* **Advocate's best evidence:** the label is the source's and NCES's (attainment eight years after expected
  graduation); 92% share one entry year; option D is a construction of ours and is no closer to the office's own
  number (completion at its college, 44.8% Yes) than A. Keep A, recorded as an exception.
* **Critic's best evidence:** the `use_case` is a college office judged on the 72-month (150%) rate; `F3PS2BA`
  (months from entry to the bachelor's) is public and filled for every Yes, so a fixed horizon costs no rows.
* **My reading:** by rank, a Must with a cheap fix takes the fix (remedy ladder: fix the definition), and the
  "source task first" practice is a pattern below the rules. But SEL-6's case was a decades-wide window, and here
  the effect is measured near zero, so whether the rule is triggered at this size is a weighing call. I lean to D.

| | Option | Rows | Pro | Con |
|---|---|---|---|---|
| A | Bachelor's by 2012 (shipped), exception recorded: attainment by a cohort date, as NCES and the source define it | 6,473, 66.1% Yes | the source's label | 6-to-9-year windows mixed, against SEL-6 and the LEAK-23 precedent |
| D | Bachelor's within 72 months of entry (`F3PS2BA` 0 to 72), entrants to 2005 | about 6,357 (2006's 80 and, by LEAK-24, the 36 with no entry year dropped), about 61% Yes | one window per row; the federal 150% window | our construction; the 44 early starters' clock starts at dual enrolment (drop them, or keep with the note) |
| B | Immediate entrants only | 5,956 | one 8-year window, the source's label | drops delayed entrants a college also admits |

* **Decision:** A (with the exception), D, or B.

**Issue 2 (consistency, USE-3; Weigh): one feature scope for both NCES siblings**

* **Problem:** ELS ships 41 columns ("a college does not hold" the questionnaires); the sibling
  `hsls09_postsecondary_enrollment` ships 1,975, teacher and counselor questionnaires included; `early_learning_predictors`
  issue 7 (Andrej, 2026-11-13) kept every column and reworded the use case.
* **Measured:** 41 columns 0.758; all public 2002+2004 columns 0.771 (+0.013).
* **A fact that sets ELS apart (mine, from the definition):** the rows are chosen by events at college entry (first
  institution four-year, entry year 2003-2006), so the prediction point and the actor are fixed at the college; a
  wider use case at 12th grade would select rows on the future. HSLS's actor is a district or college-access
  programme in 11th grade, which holds school-side records about its own students. So the actor test can give
  different scopes honestly; the early_learning route (reword the use case to fit the columns) is not open here
  without changing the rows.
* **Disputed within the narrow scope:** the critic says the two expectation scales fail the actor test. I settle this
  for the advocate: colleges run entering-student surveys that ask degree aspirations (the CIRP Freshman Survey's
  "highest degree planned", BCSSE), so they pass the test as written (inference, not measured). The IEP flag fails
  and is dropped (change 7).

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep the narrow list; exception in both records, the fact above | matches the actor; small and typed | +0.013 AUC left; the siblings differ in width |
| b | Widen to the 2002 and 2004 student, parent, teacher and school files | consistent with HSLS and early_learning | answers a college never holds; the rows still need the college-entry filter |
| c | Narrow plus the student's own 2004 questionnaire (what an entering-student survey asks) | closest to what colleges really collect | a hand cut of our own |

* **Recommendation:** a; the precedent checker recommends b. **Decision:** a, b or c, and the same reason written
  into the HSLS record.

**Issue 3 (P1/P3, Weigh): race and ethnicity as a feature**

* **Problem:** `race_ethnicity` ships. With "admissions" removed (change 5), no law bars it for post-entry advising
  today (the 2025 extension was vacated), so the tension row of 2026-11-09 keeps it.
* **Keep:** precedent (`cps88wages`, `diabetes_130_us`, HSLS `X1RACE`); the source's subject is this model's bias.
* **Drop:** the practitioner: several states bar it at public universities, EAB/Texas A&M removed it from risk
  scores; Title VI risk.
* **Measured:** 0.758 with and without it; the score does not decide.
* **Recommendation:** keep, with the use case stated as a live advising model. **Decision:** keep or drop.

**Agreed facts**

* 6,473 students (first institution four-year, observed attainment, entry 2003-2006), 41 features, 66.1% Yes.
* No leak: best single feature 0.705; missingness indicators at most 0.523; no copies; train/test classifier 0.503;
  the task gamer's best attack 0.7513 against 0.7517. `F3HS2PS1` correctly dropped.
* The blind reviewer's concern that rows were selected on "ever attended four-year" is answered by the code:
  `F3PS1LVL` = 1 is the first institution's level. `ever_dropped_out` is by spring 2004 (column auditor).
* Split: random 0.758; grouped by high school 0.756, by 2004 school 0.755, by stratum 0.760; forward on entry year
  0.747 against 0.747. The first college's IPEDS id is suppressed for all rows. The forced leaf follows from the
  single cohort and is accepted with this decision, not a separate item; only a person may set
  `AssumedStationaryRelation`, and the agents answer no.
* Metric: `roc_auc` fallback (the paper reports accuracy with no threshold; positive class is the majority).
* Task gamer exploits: none found, so none to map to `Potential leak, kept on purpose:` notes.

**Consistency with precedent**

* Follows: `student_portuguese_performance` (forced leaf), MET-16 with ANES and HSLS (weights), HSLS (imputed labels
  dropped, `roc_auc` fallback), the 2026-11-09 tension row and `cps88wages` (race kept, admissions removed).
* Departs: the narrow feature list from HSLS and `early_learning_predictors` (issue 2; the distinguishing fact is
  given); the shipped label from cirrhosis/LEAK-23 and tunisian_fraud/LEAK-24 (issue 1; an exception if A stays).

</details>

<details><summary>Claim audit</summary>

**Verdict:** the dataset's claims mostly hold. Nothing I found breaks the task. Two counts in the notes are wrong. One entry fact uses the 2012 address for 6.5% of rows. The metric reason misnames one fairness measure in the paper. Three checklist passes have no evidence.

Tests: the raw student file and the codebook were read. The shipped table and splits were taken from the participant kit. The paper text was searched. I also opened the data.gov catalogue entry, the NCES study page and the two download URLs.

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 9 | Start file has 16,197 students x 4,012 columns | curation_comments | read the raw header and row count | holds | 16,197 x 4,012 | PROV-8 |
| 11 | 6,820 students have `F3PS1LVL` = 1; Gándara et al. keep four-year attendees | comments, record | count; paper text | holds | 6,820 (codebook gives the same); the paper says "filtered ... to only include students who attended four-year postsecondary institutions" | USE-1 |
| 12 | 47 imputed outcomes dropped | comments | count `F3ATTAINMENTIM` = 1 within the 6,820 | holds | 47 | LEAK-24 |
| 13a | **303** entrants of 2007-2012 dropped | comments | count after the imputed rows are dropped | **refuted (minor)** | 300 (47 + 60 + 58 + 58 + 52 + 25); 6,820 - 47 - 300 = 6,473. The 303 is probably counted before the imputed rows are dropped | writing.md |
| 13b | Degree share 15% (2006), 0% (2010-2012), 69% (2004) | comments | share by `F3PS1START` | holds | 2006 15.0%, 2010-2012 0/135, 2004 68.9%; also 2007 25.5%, 2008 16.7%, 2009 6.9% | USE-5 |
| 13c | **37** students with no entry year kept | comments | count `F3PS1START` = -9 among kept rows | **refuted (minor)** | 36 (the builder's entry-year count also says 36) | writing.md |
| 13d | 6,473 students, 4,281 (66.1%) with the degree | comments, README | shipped table | holds | 6,473; Yes 4,281 = 66.14% | |
| 3 | 92% of students entered in 2004 | task_summary | count | holds | 5,960 / 6,473 = 92.1% | |
| 14 | Target is `F3ATTAINMENT` >= 6 = bachelor's or higher | comments | codebook labels; codes among kept rows | holds | 6 bachelor's, 7 post-bacc certificate, 8 master's/post-master's, 10 doctoral; kept rows have codes {3,4,5,6,7,8,10} | USE-5 |
| 10 / 5 | Every feature is known at entry; F2 and F3 dropped except entry facts | comments, task_summary | read the codebook derivation of each F3 entry column and of `F1CTLPTN` | **partly refuted (minor)** | (a) `F3PS1OUT` (`college_out_of_state`) is defined against the **2012** residential zip. Where the 2004-address version `F2PS1OUT` exists, the two agree on 6,019 of 6,019 rows. On the other 419 rows (6.5%) only the 2012 address is used; their degree share is 44% (in state) and 62% (out of state). (b) For F1 non-participants, `F1CTLPTN` (`hs_attendance_pattern`) is derived with `F2SP04DO`, a 2006-collected status of spring 2004. Codes 8-11 cover 128 rows, and they describe a pre-entry fact. `F3PSTIMING`, `F3PS1START` and `F3PS1SEC` are pre-entry facts | LEAK-1, USE-3 |
| 17 | `F3HS2PS1` is outcome-coded (0 when a credential was earned at, or the student is still attending, the first school) | comments | codebook SAS code; degree share by value | holds | the SAS code sets 0 from `F3PS1RETAIN` in (1,2,3,5). 100 kept rows have 0 (50% degree, against 66.5% for > 0), so dropping it is right on definition | LEAK-10 |
| 18a | 74.5% of rows miss a feature; IEP 51%, siblings 17%, 10th-grade work 17% | comments | shipped table | holds | 74.5%, 50.7%, 17.2%, 16.5% | |
| 18b | SES runs to -2.12 and holds -1.0 as a value | comments | shipped values | holds | min -2.12; 8 rows at -1.0; no other negative reserve values left in the numeric columns | CLEAN-10 |
| 19 | 5 students have a birth year without a month, shipped as missing | comments | count raw `F1DOB_P` in {198400, 198500, 198600} among kept rows | holds | 5 (27 birth months missing in total) | CLEAN-14 |
| 19b | Flags stay 0/1 categories | comments | README feature types; kit parquet | holds | README lists them as categorical. The participant-kit parquet stores them as float/int 0/1 (a kit detail, not the definition) | CLEAN-12 |
| 22 | 53 freshened 2004 students lack 2002 data | comments | `F1QSTAT` = 4 and the BY columns, among kept rows | **holds, understated** | 53 rows (all `F1QSTAT` = 4) lack the 2002 test. But all 266 new participants (freshened plus BY nonrespondents) lack 2002 questionnaire items such as `BYSTEXP`, and 283 lack `BYSEX`. So "lack the 2002 data" covers 266, not 53 | writing.md |
| 22a | 733 schools (first four digits of the id), median 8 students | comments | codebook `STU_ID`; count | holds | the codebook says the id is a 4-digit school id plus a 2-digit student code; 733 schools, median 8 | SPLIT-24 |
| 22a | Grouped by school 0.756 vs random 0.758 | comments | the builder's school probe (not rerun) | holds on the builder's output | 0.7556 (SD 0.010) vs 0.7576 (SD 0.008) | SPLIT-8 |
| 23 | Entry years are not successive classes; 2005-2006 hold under 400 students | time_basis | count | holds | 2005 + 2006 = 372; `F3PSTIMING` codes later entrants as "Delayed" (384) | SPLIT-8 |
| 24 | Random split, stratified on the target, 3 x 3 | splits_comment | splits.parquet | holds | 9 folds, test 2,157-2,158, Yes share 0.661-0.662 in every fold, no train/test overlap | SPLIT-1 |
| 24b | Gándara et al.: 80:20, stratified by outcome and race, 30 times | splits_comment, record | paper text | holds | "80:20 ratio", "stratified ... by the outcome variable class labels (1, 0) and racial/ethnic categories", "averaged over 30 different splits" | |
| 25 | Metric: fallback ROC AUC. The paper reports accuracy and fairness gaps "(statistical parity, equal opportunity, predictive parity)" at a threshold it does not fix | metric reason | paper text; dummy score on each fold with the kit's `score.py` | **holds, one name wrong** | The paper reports "average and variance of the accuracy" and no threshold or costs, so the fallback is right (MET-6, MET-8). Its fairness notions are "statistical parity, equal opportunity, predictive equality, and equalized odds"; "predictive parity" appears only in a cited prior study. The metric computes on all 9 folds (dummy 0.5); the smallest test class has 730 rows | MET-1, MET-2, MET-6 |
| 2 | Gándara et al. name admissions, budgeting and student-success interventions | task_summary | paper text | holds | abstract: "admissions, budgeting, and student-success interventions" | USE-1 |
| 29 | Gándara et al.: n = 15,244, 27 predictors | record | paper text | holds | "n = 15,244", "27 predictors in total" | |
| 30 | Gándara's n does not match the four-year filter | record | count candidate filters | holds | four-year 6,820; F3 respondents 13,250; F1 questionnaire completers 14,930; none is 15,244 | |
| 26 | Licence CC0 (data.gov lists cc-zero) | sources | data.gov catalogue entry "education-longitudinal-study-of-2002" | holds | license "http://www.opendefinition.org/licenses/cc-zero", publisher NCES | PROV-8 |
| 27 | Direct zip URLs work without an account | download_description | HTTP HEAD on both URLs | holds | 200 OK; sizes 17,793,083 and 1,122,233 bytes match the local files | PROV-8 |
| 28 | "Thirty-three percent earned a bachelor's degree or higher" | record screening | NCES study page | holds | the sentence is on nces.ed.gov/surveys/els2002/ | |
| 18c / 21 | Design weights unused, because sampling does not depend on the outcome | comments | not tested | untested | plausible (sampling is by school and stratum in 2002, before the outcome); Gándara et al. do not mention weights | MET-15 |
| 15 / 20 | Feature scope by the actor test; race kept as in the source | comments | the builder's school probe | holds as stated (a curator decision) | without race 0.758 = with race; all 2,249 public columns 0.771 | SEL-1 |

**Refuted and untested, ranked**

1. **`college_out_of_state` uses the 2012 address for 419 rows (6.5%)** (LEAK-1/USE-3, Should; small effect). On the other 6,019 rows the value equals the 2004-address `F2PS1OUT`, so most of the column is pre-entry. On the 419 the value depends on where the student lived in 2012, after the outcome. The column alone scores AUC 0.54, so it can add little to the score. Mildest remedy: read `F2PS1OUT` (residence at the first follow-up, so known at entry) and leave the 419 missing. The alternative is to keep it and state in the notes which address it uses.
2. **The notes' row counts do not match the code** (writing.md). The 2007-2012 entrants dropped are 300, not 303. Rows with no entry year are 36, not 37. The anomaly line says "53 rows lack the 2002 data", but 266 lack the 2002 questionnaire; 53 is the count that lacks the 2002 test. Remedy: correct the three numbers in `curation_comments` (the README regenerates).
3. **The metric reason misnames one fairness measure** (MET-1, wording only). It should read "statistical parity, equal opportunity, predictive equality, equalized odds" and "accuracy" (the paper does not say "default threshold"). The fallback ROC AUC itself holds.
4. **Minor, no change needed:** for 128 F1 non-participants, `hs_attendance_pattern` is derived with a 2006-collected status of spring 2004. It describes a pre-entry fact. One clause in the notes would cover it.
5. **Untested:** whether design weights would change the task (claim 21). Gándara's exact sample (15,244) and variable list cannot be rebuilt from the public file.

**Verifier check of the builder's checklist (passes without evidence)**

| Check | Builder | My finding |
|---|---|---|
| proc / Notes match code | pass, "each filter/drop has a bullet" | **refuted**: three counts are wrong (item 2 above). Bullets exist for each filter, but nobody checked the numbers. |
| P4 Available at prediction time | pass after fix | **incomplete**: the codebook derivations of the F3 entry columns were not read. `F3PS1OUT`'s 2012 address was missed (item 1). |
| P5 Damage and repair | pass, "none" | no evidence given. My checks found no damage: reserve codes are gone from the numeric columns, the codes decode, the counts match the codebook. So the pass stands, but on my evidence, not the builder's. |
| P5 Uniqueness | pass, "HSLS:09 different cohort" | an assertion with no search for other ELS:2002 derivatives (OpenML, Kaggle). Low risk; not tested here. |
| P4 All-row leakage | pass, "NCES standardized composites" | an assertion, not a test. Plausible: the composites are NCES's and use no labels. Not tested here. |
| P6 Metric | pass | the conclusion holds; the reason's wording has one wrong fairness name (item 3). |

Every other pass has a probe output or a count behind it, and I reproduced the counts I tested.

</details>

<details><summary>Column audit</summary>

**Verdict:** no leak found among the 41 features. None of them is coded from the postsecondary transcript study (PETS). The two high-school transcript columns (GPA band and curriculum) come from the high-school transcript study of 2004-05. One entry fact, `college_out_of_state`, is defined against the 2012 address. On the shipped rows it equals the 2004-address version wherever both exist, so it carries no outcome. One column, the IEP flag, fails the actor test that the definition uses to exclude other columns. Cleaning is correct.

Evidence: the ELS:2002 codebook (entries for all 41 source columns, the row columns and the related F2/F3 composites), plus a LightGBM 3 x 3 run on the raw codes (reserve codes set to missing; 41 features 0.761 +- 0.003).

**Files**

The release has 4 CSV files: the student file, the school file, and the F2 and F3 institution files, plus the BRR weights. Every file left out has a reason in `curation_comments`. No missed file.

**Column table**

Wave: BY = 2002 (10th grade), F1 = 2004 (12th grade), HST = high-school transcripts (collected 2004-05), F3 = 2012 interview. The prediction point is entry into the first four-year college (92% in fall 2004).

| column (source) | meaning (codebook) | known at entry? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| sex (F1SEX) | BYSEX; for BY nonparticipants, the F1 new-participant supplement; imputed | yes, fixed | nominal | fine | |
| race_ethnicity (F1RACE) | BY and F1 sources; imputed | yes | nominal; the dtype probe's `ordinal_like` flag is wrong (codes are alphabetical) | fine (whether to ship it is issue 3) | |
| native_language (F1HOMLNG) | BYHOMLNG or F1N07/F1N08 | yes | nominal; -9 x73 set to missing | fine | |
| generational_status (BYGNSTAT) | BY parent questionnaire | yes | ordinal 1 to 3 (immigrant, then 1st gen., then 2nd+); -4 x690 set to missing | fine | |
| birth_month (F1DOB_P) | BY or F1 date of birth; ends pooled (198300, 198700) | yes | ordinal; pooled ends kept as end levels, year-only codes set to missing | fine | |
| parents_highest_education (F1PARED) | max of F1MOTHED and F1FATHED | yes (2002, filled in 2004) | ordinal; order checked against the codebook | fine | |
| mother_education / father_education (F1MOTHED / F1FATHED) | BY, else F1N16; imputed | yes | ordinal | fine | |
| mother_occupation / father_occupation (F1OCCUM / F1OCCUF) | BY, else F1N14/15; imputed | yes | nominal (0 to 16); the O*NET recode made in the PETS release is a separate variable and not used | fine | |
| family_income_2001 (BYINCOME) | BY parent questionnaire, 2001 income; imputed in BY or F1 | yes (FAFSA-like) | ordinal 13 bands | fine | |
| ses_composite (F1SES1) | z-score composite of the five parent inputs, standardized over the sample | yes; label-free, fitted over the release before F3 | numeric; -8 x3 set to missing; real negative values kept | fine | LEAK-27 not hit |
| family_composition (F1FCOMP) | BYFCOMP (2002), or F1N13 (2004) for BY nonparticipants | yes | nominal; probe's `ordinal_like` flag is wrong | fine | |
| siblings_at_home (BYSIBHOM) | BY parent questionnaire, top-coded at 7 | yes | ordinal | fine | |
| hs_gpa_band (F1RGPP2) | HST: GPA over grades 9 to 12, banded | yes (final transcript arrives before entry) | ordinal 0 to 6; code 7 (>4.0) absent in kept rows; -4 x460 (no transcript) set to missing | fine | |
| hs_curriculum_concentration (F1RTRCC) | HST: academic or occupational concentrator | yes | nominal | fine | |
| highest_math_course (F1HIMATH) | F1 questionnaire (self-report, not transcript) | yes | ordinal, ascending | fine | |
| math_score_grade10 / reading_score_grade10 (BYTXMSTD / BYTXRSTD) | BY cognitive tests, T-score; imputed | yes | numeric; -8 x55 set to missing | fine | |
| math_score_grade12 (F1TXMSTD) | F1 test, spring 2004; not imputed for dropouts, early grads, nonrespondents | yes | numeric; -8 x337 set to missing (missing indicator alone 0.522) | fine | |
| individualized_education_plan (BYIEPFLG) | IEP noted on 10th-grade school rosters by school staff | the fact exists in 2002, but a college does not receive it | flag; -9 x2,997 (school did not report) set to missing, 51% missing | question: fails the actor test | USE-3 (actor test) |
| ever_dropped_out (F1EVERDO) | F1 survey control system, by spring 2004 | yes | flag | fine | |
| expected_education_grade10 / _grade12 (BYSTEXP / F1STEXP) | student questionnaire, "how far in school"; imputed | yes; a study questionnaire answer, not an application field | ordinal; "don't know" (-1 x317 in BY; code 9 x178 in F1) set to missing | fine (see problem 3) | CLEAN-14 |
| plans_after_high_school (F1PSEPLN) | F1 plans right after high school | yes | nominal; 89% are "four-year" in this population | fine | |
| school_activities_grade10 / _grade12 (BYXTRACU / F1XTRACU) | count of school activities (9 / 11 items), top-coded | yes | ordinal | fine | |
| athletics_level_grade10 (BYHISPOR) | highest sports level, 2001-02 | yes | ordinal; 99 (no sports at school) x64 set to missing | fine | |
| work_hours_grade10 / _grade12 (BYWRKHRS / F1WRKHRS) | hours worked per week, banded | yes | ordinal | fine | |
| hs_control, hs_urbanicity, hs_region (BYSCTRL, BYURBAN, BYREGION) | sampling frame (CCD/PSS 1999-2000) | yes | nominal | fine | |
| hs_free_lunch_percent, hs_grade10_enrollment, hs_total_enrollment (BY10FLP, BYG10EP, BYSCENP) | school administrator questionnaire or sampling roster, banded | yes | ordinal; -9 set to missing | fine | |
| hs_attendance_pattern (F1CTLPTN) | school control across BY and F1; transfer, early grad, dropout | yes: the status in spring 2004 (for F1 nonparticipants it uses F2SP04DO, a 2006 recode of that same 2004 status) | nominal | fine | |
| college_sector (F3PS1SEC) | IPEDS sector of the first institution (F3 questionnaire, F2, IPEDS) | yes | nominal | fine | |
| college_out_of_state (F3PS1OUT) | first institution's state compared with the **2012 residence zip** (F3RESZIP) | by definition no; in practice yes on 93% of rows (see problem 1) | flag | question / mild fix | SPLIT-32 (stand-in recorded later), LEAK-1 |
| college_entry_timing (F3PSTIMING) | immediate or delayed, from the HS completion date (F3HSCPDR) and F3PS1START | yes; does not use F3PS1RETAIN (unlike the dropped F3HS2PS1) | nominal 2/3; -9 x133 (92 of them 2003 entrants) set to missing | fine | |
| college_entry_year (F3PS1START) | year the first institution was first attended | yes | numeric, 2003 to 2006; -9 x36 set to missing (`-1` in the builder's entry-year table is its fill, not shipped) | fine | |

Row columns: `F3PS1LVL`, `F3ATTAINMENT` and `F3ATTAINMENTIM` are read only to choose the rows and build the target. They are dropped from the features. `F3IFIRSTINST` keeps the first institution named in 2006 (F2PS1) when there is one. F2PS1 replaces a same-year summer school with the institution of "longer total enrollment". That choice depends on later enrollment, but it touched 55 kept rows (F2PS1 = 2), so it does not matter.

**Problems, ranked**

1. **`college_out_of_state` is defined against the 2012 address** (USE-3 / LEAK-1, the "stand-in recorded later" pattern; weigh)
   * Codebook: F3PS1OUT compares the first institution's state with "their permanent address as of the third follow-up interview". F2PS1OUT compares it with the 2004 (F1) residence zip, or the 2002 one.
   * On the kept rows the two agree on all 6,019 rows where both are observed (4,428 in-state, 1,591 out-of-state, 0 disagree). Only 419 rows rest on the 2012 address alone (F2 nonrespondents and skips). Their degree share by value (0.51 in, 0.76 out for F2 nonrespondents) is close to the rest (0.65 / 0.74).
   * LightGBM 3 x 3: shipped 0.7610, without the column 0.7612, with F2PS1OUT instead 0.7610. The column carries no outcome.
   * Mildest remedy: a sentence in `curation_comments` saying that F3PS1OUT is defined at the 2012 address but equals the 2004-address F2PS1OUT wherever both exist. Swapping in F2PS1OUT would follow the definition more strictly, at the cost of 437 missing values instead of 35.
2. **`individualized_education_plan` fails the definition's own actor test** (USE-3; question)
   * It is a school-roster flag supplied by the high school to the study, and it is 51% missing (school did not report). A college does not receive IEP status: disclosure at college is voluntary. The definition left out the study's questionnaires because "a college does not hold them", so keeping this flag is inconsistent with that reason.
   * Score: dropping it changes 0.7610 to 0.7599 (within 1 SE of 0.003).
   * Options: A drop it (40 features, consistent with the actor test); B keep it and add a sentence saying a disability-services office could hold it. Recommendation: A.
3. **Study-questionnaire answers kept beside the actor test** (question, low)
   * Five kept columns are answers to the study's own questionnaire, not application fields: expected education in grades 10 and 12, plans after high school, and the athletics and work-hour bands. Applications ask about activities and work, so those pass. The two expectation scales do not map to anything a college collects.
   * None of them leaks: all were recorded in 2002 or 2004.
   * This is the feature-scope decision of issue 2 and needs no new item. Name it there.
4. **2003 entrants before their high-school credential** (note, no leak)
   * 44 kept students started their "first four-year institution" in 2003 but completed high school in 2004 (dual or early enrollment). The same pattern appears for later entry years with HS completion in 2005 to 2009.
   * For these students the prediction point is not a freshman admission. The dropped `F3HS2PS1` used the outcome for exactly these rows. The kept `F3PSTIMING` codes them "immediate" or leaves them missing (92 of 105 2003 entrants), so no outcome reaches the features.
   * A note in the Rows bullet would do. Restricting to entrants after high school is an option for issue 1.

Checked and fine:
* PETS: none of the 41 features is PETS-coded. The four F3 entry facts come from the 2012 and 2006 questionnaires and IPEDS.
* F1 composites: none is updated from F2 or F3 data. F1CTLPTN's use of F2SP04DO recodes a 2004 status.
* NCES imputations: all were made in the BY or F1 rounds, before the outcome.
* Off-scale codes and decoding: no code present in the data is missing from `CODE_LABELS`, other than the two set to missing on purpose (F1STEXP 9, BYHISPOR 99).

</details>

<details><summary>Split audit</summary>

**Verdict: right with notes.** A random split of students (`L-FORCED.random`, `ForcedIIDFromTemporal`) is what the tree
reaches. I tested the other choices and none of them changes the score: grouping by high school (two ids), by survey
stratum, or holding out the later entry years. The first college cannot be grouped on, because its id is suppressed
in the public file. The entry-year window is a target question (issue 1), not a split question, and it is smaller than
the raw shares suggest.

**Tree walk (SPLIT-36)**

| Question | Answer | From |
|---|---|---|
| Type | `Survey`: the study's own two-stage sample (schools, then students), one cohort followed 2002 to 2012 | record facts, codebook |
| [SUR.meets] | the use case scores a college's *next entering class*: later respondents, so the **Order and windows step** with entry year (`F3PS1START`, year only on the public file) as the time key | task_summary |
| windows | entry years 2003 (105), 2004 (5,960), 2005 (292), 2006 (80). At most two test windows train on 50% or more (2005 and 2006, with 2006 at 80 rows). They are not successive classes: 2005 and 2006 are delayed entrants (degree share 28% against 69% for immediate entrants). That is too few windows for SPLIT-15, and they do not stand for "next year's class" | entry_years.txt |
| [ORDER.exception] | the agent answers no | person decides |
| [FORCED.test] | **inconclusive.** Training on 2003-04 and testing on 2005-06 (372 rows, 104 Yes) gives ROC AUC 0.747 (SD 0.005), against 0.747 (SD 0.006) for random CV on the same rows. Probe 23's own-period gain is -0.002 (SE 0.004). Both are flat, but they compare delayed with immediate entrants of one cohort, not one cohort with the next | my run, forced_split_entry_year.txt |
| [FORCED.reason], [FORCED.risk] | the agent answers no to both | person decides |
| [FORCED.groups] | no. The use case meets new students, and every student has one row. The entry-year periods are too few and confounded with delay. The high school is not a unit the use case meets new: a college's next class mostly comes from the same feeder schools | data |
| **Leaf** | **`L-FORCED.random`**, the same as `split_leaf`, the shipped split and the tag | |

A curator could sign off the flat reading above as `StationaryRelation` (`L-FORCED.flat-random`). I do not recommend
that, because the reading compares entry timing within one cohort, not cohort drift. HSLS:09, the only later cohort,
asks other questions. The forced leaf goes to a reviewer as usual.

**Checks with numbers (LightGBM, 41 shipped features, 3 folds x 3 seeds, ROC AUC)**

| Split | ROC AUC (SD) | Groups |
|---|---|---|
| random (shipped) | 0.758 (0.008) | — |
| grouped by base-year high school (`STU_ID // 100`) | 0.756 (0.010) | 733 schools, median 8 students |
| grouped by 2004 school (`F1SCH_ID`; unknown = own group) | 0.755 (0.009) | 728 schools; matches `STU_ID // 100` for 99.7% |
| grouped by variance stratum (`STRAT_ID`) | 0.760 (0.007) | 361 strata, median 16 students, 2 schools each |
| forward: train on 2003-04, test on 2005-06 | 0.747 (0.005) | against 0.747 (0.006) for random CV on the same 372 rows |

* **High school versus first college.** The public file cannot give a first-college group. The first institution's
  IPEDS id (`F3IIPED` on the institution file) is `-5`, suppressed, for all 6,473 kept students. `SCH_ID` is suppressed
  too, so the builder's school id (`STU_ID // 100`) is the only school key. It agrees with `F1SCH_ID` for 99.7% of
  students. Grouping by first college would also not fit the use case. One college scores its own next class, so its
  own students are in its training data, and a random split across colleges is closer to that than holding colleges
  out. Holding colleges out would test a model moved to a new college, which is a different use case. Nothing to
  change.
* **Survey design.** ELS:2002 sampled schools within strata and then students within schools, with some groups
  oversampled (for example private schools and Asian students). The design does not depend on the outcome. Grouping by
  school or by stratum moves the score by 0.002 at most, within one SD, so the clustering does not inflate the random
  split. The weights stay unused, as the source scores unweighted. The raw file is in stratum and school order (time
  probe drift p 9.5e-17), and the base class shuffles it. Nothing to change.
* **Hidden groups and copies.** There are no candidate hits and no near copies at 0.7 to 0.9 similarity
  (hidden-group probe). Each student has one row. No entity leak.

**Problems, ranked (principles.md)**

1. **P4, target (USE-5), not the split: the time to finish differs by entry year.** The outcome is read in 2012 for
   every student, so 2004 entrants had about 8 years, 2005 entrants 7 and 2006 entrants 6. `F3PS2BA`, the months from
   entry to the bachelor's, is public and filled for every Yes, so I measured how much of the gap this explains:

   | Entry year | n | Shipped Yes share | BA within 72 months of entry |
   |---|---|---|---|
   | 2003 | 105 | 0.533 | 0.410 |
   | 2004 | 5,960 | 0.689 | 0.634 |
   | 2005 | 292 | 0.315 | 0.257 |
   | 2006 | 80 | 0.150 | 0.138 |

   Only 8.1% of the 2003-04 entrants' bachelor's degrees came after 72 months. The 2004-to-2005 gap is 0.37 in both
   columns, so it comes from who the delayed entrants are, not from the shorter window. The censoring is small.
   - **Mildest remedy (an option for issue 1, not a change to the split):** option D, "bachelor's within 72 months of
     entry (the federal 150% window)". It uses `F3PS2BA <= 72`, gives every kept entrant the same window, and keeps all
     6,473 rows. Its base rate is about 61%. One caveat: the 2003 entrants' clock starts at an early first enrolment
     (only 10.5% finished within 48 months), so their "entry" may be dual enrolment in high school. Option A as
     implemented stays defensible.
   - **Note for the column auditor:** `F3PS2BA` is an outcome column and must never ship as a feature. It does not ship
     now.
2. **P4, note only: the forced leaf.** The step to a later class is untested. The `Time basis:` line says so, and the
   `fit_reason` names it. Nothing to change. The question for the reviewer is whether a person signs off
   `AssumedStationaryRelation` or the inconclusive flat reading. The agent answers no.

No re-split, gap or filter is needed for the split itself.

Runs: degree timing and the IPEDS check on the raw file; LightGBM grouped and forward runs on the shipped table.

</details>

<details><summary>Domain practitioner</summary>

Actor: the student-success / retention office of a US four-year college. Moment: a student enrols (before the first
term). Decision: who gets proactive advising, a success coach or a summer bridge seat, within a fixed advising capacity.

**Fit: approximate (agree with the definition).** One row is one entering student with an admission-type record, which
is my decision; but the label is "a bachelor's from any college within 6 to 8 years", not "graduates from my college",
the colleges are mixed with their selectivity suppressed, and the cohort entered in 2004 (USE-5, USE-8).

**Metric: partly.** ROC AUC ranks my students as I triage them; no k or cost is fixed by the source, so it is the right
fallback (MET-6 to MET-8). See question 5.

**1. Do I have these inputs at entry? (USE-3, USE-6)**

| Inputs | At entry? |
|---|---|
| Sex, birth month, race/ethnicity, language, parents' education and occupations, siblings, family composition | yes (application, FAFSA); race: see the race section |
| Family income band 2001, SES composite | yes in kind: the FAFSA gives exact income and household size; SES is NCES's composite of these |
| GPA band, curriculum, highest math, dropout history | yes (transcript; I would have the exact GPA, here only a band) |
| Study's 10th/12th-grade math and reading tests | stand-ins for SAT/ACT, which I always have (suppressed on the public file) |
| Expectations, plans, activities, athletics, work hours | partly: the application lists activities and work; expectations in 10th grade I never see |
| High school control, urbanicity, region, free-lunch share, size | yes (school profile, CEEB code) |
| College sector, out of state, entry year, immediate/delayed | yes, but at one college the sector is a constant; here it is a strong signal (for-profit entrants: 28% degree vs 74% private non-profit, n = 203 / 2,054) that my model would not have |
| `individualized_education_plan` (2002) | no: a college does not receive a high school IEP; disability disclosure is voluntary. 51% missing, 106 flagged. Low weight, but by the actor test it would leave |

Missing inputs I would always have: exact GPA, SAT/ACT, Pell/financial-aid need, intended major, full- or part-time
load, residence on campus, and my own institution's history. The fit_reason names the scores and the institution; the
aid data and enrollment intensity are not named and are among the stronger at-entry predictors in practice.

**2. Is the target what I act on? (USE-5)**

I act on whether the student completes **at my college**, usually within 6 years (the IPEDS 150% graduation rate, the
number my office and state performance funding are judged by). The shipped label counts a degree from anywhere within
6 to 8 years. I tested how far apart they are on the 6,473 shipped rows (public file, `F3PS1RETAIN` and `F3PS2BA`, neither imputed on these rows):

| Label | Yes share |
|---|---|
| Shipped: bachelor's or higher anywhere by 2012 | 66.1% (4,281) |
| Bachelor's within 72 months of first entry (`F3PS2BA` 0 to 72) | 60.6% (359 shipped Yes took longer) |
| Bachelor's and a credential from the first college (`F3PS1RETAIN` 1, 2) | 47.3% (1,222 shipped Yes, 29%, have no credential from their first college) |
| Both: the IPEDS-style rate | 44.8% |

So 29% of the shipped positives are, for my office, students we lost. The shipped label is still a real student-level
outcome (the student's success, which advising also serves, and what Gándara et al. model), so I would not call it
wrong: it is a proxy at the level of the student, not of my college. Two options for the curator, both departures from
the source task (source first: keep it unless one is clearly better):

| | Option | Pro | Con |
|---|---|---|---|
| A | Keep the source's label (implemented) | as Gándara et al.; outcome the student cares about | 6 to 8 year windows mixed (builder's issue 1); transfers-out count as success |
| B | Bachelor's within 72 months of entry | one window for every entry year (fixes issue 1 without dropping delayed entrants); the federal 150% window | departs from the source; 2006 fall entrants may have under 72 months to the 2012 interview |
| C | B plus a credential from the first college | the number my office acts on | `F3PS1RETAIN` = 4 also covers concurrent enrolment (codebook), so some "lost" students are not transfers; furthest from the source |

My recommendation: A, with B as the fix if the curator takes issue 1 seriously; C is my real target but adds noise the
codebook warns of. Prediction: a probability, used as a rank.

**3. Does a row match my decision, is the test what I face? (USE-10, USE-11)**

Yes for the row: one entering student, one decision, first event per student (USE-11), random split fine. The test is
the same 2004 cohort, not next fall's class; nothing in this file can test that (time basis). For a student-success
office the bigger shift is across colleges, not years: my model is fit on my students. A mixed national sample is a
fair stand-in for a benchmark.

**4. Would I use it?**

As a pre-term triage list, yes, cautiously. ROC AUC 0.758 against 0.704 for the GPA band alone (school_probe): the
model adds over what an advisor already reads off the transcript, but not much. In practice at-entry scores are
replaced within a term by course grades and LMS activity, which dominate. I would trust it if it is calibrated per
group and shows its drivers; I would distrust it the moment it flags groups rather than students (next section).

**Race and ethnicity as a feature (builder's issue 3)**

**My recommendation: drop `race_ethnicity` from the features (option B).** It is a weighing call for the curator.

* **It adds nothing.** Without it ROC AUC 0.7583, with it 0.7576 (LightGBM, 3 x 3, school_probe). Degree shares differ
  by group (White 70.1%, Asian 71.1%, Black 48.5%, Hispanic 52.7% / 59.8%, n = 4,135 / 767 / 689 / 226 / 338), but the
  other columns carry it.
* **An office like mine would not use it today.** After *SFFA v. Harvard* (2023) race is barred in admissions; for
  advising and support it is not barred outright (the Education Department's 14 Feb 2025 Dear Colleague letter
  extending SFFA to "all aspects of student life" was vacated in *AFT v. Department of Education*, D. Md., August
  2025), but a score that treats students differently by race is a Title VI risk and banned outright in several states'
  public universities. Practice moved the same way: The Markup (2021) found EAB Navigate risk models at several public
  universities using race as a "high impact predictor", flagging Black students as high risk at up to four times the
  rate of White students; Texas A&M removed the scores and asked for models without race.
* **The source does not need it as a feature.** Gándara et al. study the bias of such models across racial groups;
  they find more false negatives for Black (20%) and Hispanic (21%) than White (12%) and Asian (6%) students (Brookings
  summary), and that mitigation does not remove them. Their point is the disparity, which proxies (SES, high school,
  language) reproduce without the column. A benchmark task models the decision, and that decision does not take race.
* **Precedent (principles, Tensions row on rating factors):** a factor the actor may no longer use today leaves the
  features when the use case is today's decision (sex dropped from EU insurance pricing, kept in Australia where the
  law allows it). The US law here is less clear-cut than Test-Achats, so this is an analogy, not a ruling; the measured
  zero cost makes the call cheap. If kept, the notes should say the use case is a fairness study of the source, not a
  college's live advising model.

**5. Does the metric score my decision? (MET-1, MET-6 to MET-9)**

**Partly.** I act on a top slice (as many students as advisors can take, say the riskiest 20 to 30%) and on the
expected number who will not finish (for budgeting). ROC AUC scores the whole ranking; precision at my capacity or
log loss would score my decision more directly. But the source fixes no k, threshold or cost (MET-6, MET-7: never
invent one), the positive class is the majority (MET-9 rules out AUPRC on it), and the fallback ROC AUC is right by
MET-8. I would keep `roc_auc`.

**Gaps, ranked by how much they change the task**

1. Label counts degrees from any college and mixes 6- to 8-year windows: 29% of positives left their first college
   (USE-5). Options A/B/C above.
2. `race_ethnicity` as a feature: a factor this actor would not use today; costs nothing to drop (P1 weighing, USE-1).
3. Mixed colleges, selectivity suppressed: `college_sector` carries institution-level signal a single college never
   has (named in fit_reason; acceptable for approximate).
4. At-entry inputs I would always have and are missing: aid/Pell, intended major, full-time status, exact GPA and
   SAT/ACT (the last two named).
5. `individualized_education_plan`: not held by a college (USE-3 by the actor test); minor.

**What a practitioner would change**

Drop `race_ethnicity`; consider a fixed 72-month window (`F3PS2BA`) in place of dropping late entrants; drop the IEP
flag; name aid and enrollment intensity as missing in fit_reason. Keep `roc_auc` and the random split.

**Sources**

* Gándara, Anahideh, Ison, Picchiarini, AERA Open 2024, doi 10.1177/23328584241258741; arXiv 2301.03784 (abstract).
* Brookings, "Using AI to predict student success in higher education" (false-negative rates by group).
* The Markup, "Major universities are using race as a 'high impact predictor' of student success" (2021-03-02) and
  "Texas A&M drops race from student risk algorithm" (2021-03-30).
* *AFT v. U.S. Department of Education* (D. Md., August 2025), reported by Higher Ed Dive and Hunton.
* NCES ELS:2002 codebook (`F3PS1RETAIN`, `F3PS2BA`); the builder's school probe.

</details>

<details><summary>Blind review</summary>

**Verdict: include with changes.** It is a real, public, nationally representative cohort with a meaningful target (bachelor's degree within about 8 years), and it has moderate, non-trivial signal (LightGBM AUC 0.758, logistic regression 0.743). The changes needed are documentation (how the cohort is defined, survey design) plus a few small cleanups. I found no blocking leak.

**Data and task as I see them**
- 6,473 ELS:2002 sophomores (2002 cohort) who enrolled at a 4-year institution (`college_sector` is 4-year for every row with a value; entry years 2003-2006). Target `bachelors_by_2012`: Yes 66% (4,281), No 34% (2,192).
- 41 features. Most are base-year or first-follow-up (2002/2004) student, parent and school context. Three describe college entry (entry year, sector, out-of-state, immediate/delayed entry).
- Use case: an advising or student-success early-warning model scored at college entry, to target retention support. This is a real and much-studied use; the linked paper (Gándara, Anahideh et al., AERA Open 2024, arXiv 2301.03784) is the fairness study on this data. The Brookings summary describes its sample as students who "ever attended a four-year university" and its target as "a bachelor's degree within eight years of high school graduation".
- No exact duplicate rows (0, with or without the target). No column is constant.

**Baselines (3-fold stratified, 200 trees, small model)**
| Model / features | AUC |
|---|---|
| LightGBM, all features | 0.758 |
| LightGBM, folds grouped by school signature (6 school columns, 549 signatures) | 0.760 |
| L2 logistic regression, one-hot | 0.743 |
| LightGBM, `hs_gpa_band` only | 0.705 |
| LightGBM, `math_score_grade12` only | 0.666 |
| LightGBM, `ses_composite` only | 0.631 |
| LightGBM, all but `hs_gpa_band` | 0.737 |

Not trivial, not noise; GBM and LR are close (typical for survey data of this kind).

**Concerns, ranked**

1. **Cohort definition may condition on the future (unverified).** The source paper selects students who "ever attended a four-year university" by 2012. If this table used the same filter, it keeps students who started at a 2-year college and transferred later, and their membership in the cohort uses information from after the prediction point. In the data: 226 rows planned a two-year community college (26% Yes), 384 are delayed entrants (28% Yes), and 80 entered in 2006 (15% Yes). All `college_sector` values are 4-year, so it is not clear whether `college_sector`/`college_entry_year` describe the *first* institution or the first *4-year* institution. **Change:** state the selection variable in the task (preferably "first postsecondary institution is 4-year", e.g. via the F3 first-institution sector), and describe the entry columns as first institution. If the filter is "ever attended", switch it or document it.

2. **Variable horizon from a fixed calendar deadline.** "By 2012" gives 2003 entrants about 9 years and 2006 entrants about 6 years. `college_entry_year` predicts mostly through this effect (2004: 69% Yes; 2005: 32%; 2006: 15%). It is known at prediction time, so this is not a leak, but the target is "degree by a date", not "degree within N years of entry". **Change:** document it, or keep only immediate/on-time entrants (5,956 immediate) to make the horizon uniform.

3. **Survey design ignored.** ELS oversamples private schools and Asian students: Catholic plus other private schools are 34% of rows here, against about 8% nationally. Students are clustered in schools (549 distinct school signatures, median 9 rows each). Weights and school IDs are not in the table. For benchmarking unweighted prediction this is acceptable; a school-grouped split by signature did not change the AUC (0.760 vs 0.758), so the random IID split is not inflated by school identity. **Change:** none needed beyond a note that the table is unweighted and not representative as-is.

4. **Timing of some "high-school" features.** `ever_dropped_out` (70 positives, 30% Yes) and `hs_attendance_pattern` come from follow-ups. If `ever_dropped_out` is the 2006 composite, it can postdate college entry for delayed entrants. The effect is tiny (70 rows). **Change:** confirm it is measured by the 2004/2005 follow-up, or drop it.

5. **Redundant and encoding details (minor).** `parents_highest_education` is the max of mother and father education (it equals the father's value in 72% of rows). `birth_month` is a 56-level string category with open-ended end bins ("1982 or earlier", "1988 or later") and would be better as a numeric month index. Ordinal bands (`family_income_2001`, `hs_gpa_band`, enrollment sizes, work hours, activities) are unordered categoricals; that is acceptable for trees but loses order for linear models. `individualized_education_plan` is 50.7% missing, with no difference by class (50.5% vs 50.7%). **Change:** optional: ordered categories or numeric codes for the bands and birth month.

6. **Missingness.** Missing rates differ only slightly by class (for example `math_score_grade12` 8.1% No vs 3.7% Yes). This is first-follow-up nonresponse, which is known at prediction time, so it is a legitimate signal and not a leak.

7. **Source / licence.** ELS:2002 public-use files are freely available from NCES (DataLab/EDAT) as U.S. government work. The restricted-use file is not needed. No concern.

**What I could not check**
- The paper's full text: the arXiv PDF could not be text-extracted here (no PDF tools), and SAGE returned 403. Its exact selection variable, feature list and reported metrics are therefore unverified (I relied on a Brookings summary).
- The NCES codebook variable names behind each column (for example whether `college_sector` is F3PS1SEC or similar, and the wave of `ever_dropped_out`).
- Whether the table was built from public-use data with suppressed or perturbed values, and how nonresponse codes (-9/-8/-4) were mapped to NaN. The NaNs look consistent.
- Results with heavier tuning or more repeats (deliberately small models).

</details>

<details><summary>Task gamer</summary>

**Verdict: I could not game this task.** None of the attacks I tried beats the untuned LightGBM baseline (mean ROC AUC 0.7517 over 9 splits) by more than the noise from adding a random column.

The model is an untuned LGBMClassifier on `features()`, scored with `score.py` on the 9 shipped splits (3 repeats x 3 folds). The task has no training weight.

Noise floor: I refit the baseline with one random-number column added, for 3 seeds. Per-split differences ranged from -0.0175 to +0.0055, and the mean shifted by -0.0016 to -0.0038.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| - | None found. The best "exploit" (n_missing) scored 0.7513, against a baseline of 0.7517 | attack script | 0.7517 | - | - | - | - |

**Flaws that hurt an honest model**

None found. Dropping the 2005/06 entrants from training (their degree window is shorter) lowered the score from 0.7517 to 0.7438, so these rows help.

**Findings worth a look (not exploits)**

- **Entry year sets how long a student has to finish.** The target is fixed at the 2012 calendar date, so a 2006 entrant has about 6 years and a 2004 entrant about 8. Degree rates by entry year: 2003 0.53, 2004 0.69, 2005 0.31, 2006 0.15.
  - Entry year and timing are known when the student enters, so this is signal, not leakage. They add +0.003 AUC: 0.7487 without them, 0.7517 with them, which is within noise.
  - The open question is about the target: 472 of the rows (2003 and 2005/06 entrants) are scored on a different horizon. A "within 6 years of entry" target would remove the mix, if the source data has one.
- **Students from the same school sit on both sides of the split.** The school is rebuilt from six school-level columns: enrollment of grade 10 and of the whole school, control, urbanicity, region and free-lunch percent. That gives 549 keys with a median of 9 students each.
  - The training target mean per key, computed out of fold, did not help: 0.7499. A count per key did not help either: 0.7510.
  - Dropping the school columns costs 0.005 (0.7466). The cluster effect is weak.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Format only: last digit of math, reading and SES scores | AUC 0.522 alone. The scores are two-decimal values, about 1% whole numbers, with uniform last digits |
| Missingness flags only | 0.552 alone. Baseline plus n_missing: 0.7513 |
| Row order | AUC of row position 0.498. Next-row label agreement 0.538, against 0.552 expected by chance |
| Exact or near copies across the split | 0 duplicate rows, with or without the target. The label of the nearest training row scores 0.568 |
| Train against test classifier, split r0f0 | AUC 0.503 |
| Columns from after the prediction point | Strongest single column: hs_gpa_band 0.705. The four college_* columns together score 0.618; dropping them gives 0.7484 (-0.003). All columns date from 2001-2004 or from college entry; none comes close to the full model |
| Transforms over all rows | The ses_composite mean is 0.37 and the test scores average about 56. These are scaled on the full ELS sample, not on these rows, so the test rows leak nothing |
| Lookup table: GPA band x entry timing x sector | 0.721, below the model |

**Looking rows up in the source**

The ELS:2002 public-use file has the outcome. Matching rows on many columns would likely recover the label, but this works for any public dataset; I did not try it and do not rank it.

**What I could not check**

- **The paper's sample and variables.** I could not read Gándara et al. (AERA Open 2024; arXiv 2301.03784). The arXiv HTML is empty, the publisher page returns 403, and no PDF reader is installed. So I could not compare the kit's columns and sample with theirs.
- **How "first four-year college" was derived.** I could not see whether the sample and the college_* columns use 2012-wave or transcript data. A first institution or entry date known only by looking back from 2012 would select the sample on later information.
- **Survey design.** The kit has no sampling weights or school id, so I could not test the survey design itself.

</details>

<details><summary>Precedents</summary>

**Verdict:** five of the seven decisions follow precedent. Two depart from precedent without a stated reason that holds:
the 41-column feature list (issue 2) and the mixed 6-to-8-year outcome window (issue 1). For issue 3 (race), precedent
answers the question the builder left open: keep race, but take admissions out of the use case.

**Decisions against precedent**

| Decision | Standing | Closest precedents |
|---|---|---|
| Feature scope: 41 columns a college holds at entry (issue 2) | **departs, without a reason that holds** | `early_learning_predictors` issue 7 (Andrej, 2026-11-13: every column stays; use case reworded "from the feature side" to use as much information as possible); sibling `hsls09_postsecondary_enrollment` (same batch: every known-round column, 1,975 features, including the parent, teacher, administrator and counselor questionnaires); `anes_voting_2026` ("we just keep all features") |
| Outcome read at one date, entrants 2003-2006 kept (issue 1) | **departs, without a reason that holds** | LEAK-23, `cirrhosis_patient_survival_prediction` (2026-10-14: outcome within a fixed horizon, over the rows followed that long); LEAK-24, `tunisian_fraud_detection_challenge` (2026-11-04: newest period, with too little follow-up, cut); SEL-6 (a window shared by all rows) |
| Race/ethnicity kept (issue 3) | consistent (keep), with one wording fix | principles.md tension row on a factor the actor may no longer use (Andrej, 2026-11-09: drop only when today's law bars it for the actor); `cps88wages` (Myunghwan, 2026-10-26: ethnicity kept); `diabetes_130_us`, `gossis_icu_hospital_mortality`, `2_month_survival_rate_prediction` (race shipped); `law_school_admission_bianry` (AI assessment 2026-10-22: "a race column is no ethical bar"); sibling HSLS ships `X1RACE` |
| Survey weights dropped, unweighted score | consistent | MET-16 (Lennart, 2026-11-06, amended 11-12); `anes_voting_2026` (nine weight columns dropped, the outcome-linked selection measured in a note); sibling HSLS (`W*` dropped, 26% nonresponse noted) |
| 47 NCES-imputed targets dropped | consistent | sibling HSLS (12 imputed answers dropped: "an imputed label is no observation"); CLEAN-15 |
| Split `L-FORCED.random`, `ForcedIIDFromTemporal` | consistent, with a stated reason | `student_portuguese_performance` (Andrej, 2026-11-18: the forced tag stays for one education cohort, with no reason to treat later cohorts as interchangeable); leaf examples in split_tree.md. Different from HSLS (`L-PLACE.groups`, school held out). The stated reason holds: HSLS's actor serves students at schools the survey did not sample. Here the actor is a college whose entrants come from many high schools, and the college itself is suppressed in the public file. Grouping by high school measured no effect: 0.756 against 0.758. |
| Metric: `roc_auc` fallback | consistent | `anes_voting_2026` (Lennart, 2026-10-21: the fallback, not TableShift's accuracy); sibling HSLS (fallback over an accuracy reported without a threshold) |

Not applicable: `open_university_learning_analytics_dataset` was retired as `Too Small` because it has one forward split
over start dates (Andrej, 2026-11-20). `predict_students_dropout_and_academic_success` is split by time on its
enrolment cohorts. ELS has one cohort and does not claim a temporal split, so neither rule is triggered.
`national_longitudinal_survey_binary` was rejected ("Survey data. Not a real predictive task.") because it had no use
case. ELS has a named actor (a college) and an outcome that actor acts on, so that rejection is no precedent here.

**Issue 1: entrants with less than eight years to finish**

Keep the label "bachelor's by the 2012 interview" for entrants of 2003 to 2006, or use a fixed time from entry?

* **Problem:**
  * The label is read on one date for everyone, so the follow-up runs from 6 to 9 years depending on the entry year.
    For a target whose follow-up ends on one date, the precedents set a fixed horizon over the rows followed that long
    (LEAK-23, cirrhosis, 2026-10-14). They also cut the newest period when its follow-up is short (LEAK-24,
    tunisian_fraud, 2026-11-04, "do the change").
  * The public file can build a fixed horizon. `F3PS2BA` ("months between PS entry and BA completion") is filled for
    all 4,305 degree holders among the 6,517 four-year entrants of 2003-2006 (before the 47 imputed rows are dropped),
    and for no one without a degree. Its median is 48 months and its 90th percentile 70.
* **Experiments:** share with a bachelor's, by 2012 (as shipped) against within 72 months of entry: 2003 53% / 40%;
  2004 69% / 63%; 2005 32% / 26%; 2006 15% / 14% (2006 entrants are not observed for the full 72 months before the
  2012 interviews), counted on the shipped rows from `F3PS2BA`.
* **Options:**

| | Option | Pro | Con |
|---|---|---|---|
| a | Entry by 2006, label by 2012 (implemented) | the most rows (6,473) | windows of 6 to 9 years mixed, against LEAK-23/24 precedent; the only stated reason is that the question reads "by about 26" |
| b | Immediate entrants only (the builder's B) | one 8-year window | drops delayed entrants, whom a college also admits |
| c | Bachelor's within 72 months of entry (`F3PS2BA` <= 72), entrants to 2005 | one fixed window from entry for every row; the 150%-time graduation rate a college reports | a construction of ours; drops 2006 (80 rows); the 37 entrants with unknown timing need a call |

* **Recommendation:** c. It follows LEAK-23 as applied to cirrhosis and still keeps delayed entrants. If the curator
  prefers a, record it as an exception, with the fact that sets it apart: the outcome is meant as attainment by an
  age, not by a time since entry, and the question and use case then say so.

**Issue 2: which features ship**

**Consistency check (AI, 2026-11-27):** shipping the 41 columns a college holds at entry differs from two precedents.
`early_learning_predictors` kept every column and reworded its use case to fit them (issue 7, Andrej, 2026-11-13,
asking to "rethink possible use cases from the feature side"). The sibling `hsls09_postsecondary_enrollment`, built in
this batch from the same NCES programme, ships 1,975 columns including teacher and counselor questionnaires. What sets
ELS apart?

* **Problem:**
  * The two NCES siblings would ship 41 columns and 1,975 columns under the same actor test. HSLS's actor (a district
    programme) holds a teacher or counselor questionnaire no more than a college does.
  * The builder's cost argument ("an anes-sized definition") is weaker than it looks: HSLS reads the known rounds by
    prefix and decodes them generically.
  * Measured: 0.758 with the 41 columns against 0.771 with all public 2002 and 2004 columns (LightGBM ROC AUC, the
    builder's school probe).
* **Options:**

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep 41 columns, recorded as an exception: a college holds only an application-type record | matches the actor; small, decoded, typed | ELS and HSLS end up inconsistent; +0.013 AUC left on the table |
| b | Ship the 2002 and 2004 rounds (student, parent, teacher, school), use case reworded to fit, as in early_learning and HSLS | consistent with both precedents; no hand selection | survey answers a college does not hold; fit stays approximate |
| c | Bring HSLS down to an application-type list | the siblings align on the narrow scope | reverses a sibling, against early_learning |
| d | Amend the rule: write down when the actor test limits columns and when the use case widens to fit them | settles the question for both NCES datasets | needs a rule decision |

* **Recommendation:** b, so the siblings match and the early_learning decision is followed; otherwise a, with the
  exception recorded in both records.

**Issue 3: race and ethnicity**

* **Problem:**
  * The tension row in principles.md (Andrej, 2026-11-09) drops a factor only when today's law bars the actor from
    using it. Without such a law, the factor stays (USE-6).
  * SFFA v. Harvard (2023) bars race in admissions, not in post-entry advising. This task's moment is entry and its
    decision is advising.
  * The `use_case` text still cites Gándara et al. naming admissions among the uses. Read with admissions, the tension
    row points to drop.
* **Options:**

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep race; remove admissions from `use_case` | consistent with the tension row, cps88wages, the clinical sets and HSLS | none found |
| b | Keep race; leave the wording as it is | no edit | the use case names a decision the law bars race from |
| c | Drop race | no score loss (0.758 both ways) | departs from the source and from HSLS, which keeps `X1RACE` |

* **Recommendation:** a.

**Notes**

* Survey weights: the notes say "the sampling does not depend on the outcome". The 2012 follow-up response can depend
  on the outcome, though. ANES measures this and HSLS notes it (26% nonresponse). A one-line note in the same terms
  would match them. This changes no choice under MET-16.

Rules: LEAK-23 (Must), LEAK-24 (Must), SEL-6 (Must), USE-5 (Must); MET-16 (Should); USE-1, USE-6 (Must); principles.md
"Tensions" (a factor the actor may no longer use) and "Consistent judgement".

</details>

<details><summary>Advocate</summary>

**Position: ship as defined, with the cheap fixes of point 7.** Seven evidence reports found no leak, no exploit, no split problem and no value problem. The open points are about how to frame a valid task: the outcome window, the feature scope and race. None of them is a Must the definition breaks. Each has a milder remedy than holding the dataset back.

**1. Evaluation is honest: no leak, no exploit (P4; LEAK-1, USE-3, LEAK-10, Must)**

* The task gamer had the participant kit and the web and found **no exploit**. None of its attacks beat the honest LightGBM (0.7517) by more than adding a random column. It tried missingness counts (0.7513), row order (AUC 0.498), copies across the split (none), a train/test classifier (0.503), target encoding of rebuilt schools (0.7499) and format digits (0.522).
* The column auditor read the codebook entry of all 41 columns. None is coded from PETS. Every feature dates from 2002, 2004 or the entry itself. The one outcome-coded column, `F3HS2PS1`, is already dropped: the claim auditor confirmed its SAS code reads `F3PS1RETAIN`.
* Leak probes: no single feature is circular (best is `hs_gpa_band` at 0.705), missing indicators reach at most 0.523, and there are no exact copies. The blind reviewer, which never saw our notes, also found "no blocking leak".
* The weak spots found are below the noise. `college_out_of_state` uses the 2012 address on 419 rows. On all 6,019 rows that also have the 2004 address, the two versions agree, and the score with it, without it, or with `F2PS1OUT` in its place is 0.7610 / 0.7612 / 0.7610. This is a note or a column swap (point 7), not a leak.

**2. A real task, taken from its source (P3; USE-1, USE-8, Must; source task first)**

* Gándara et al. (AERA Open 2024) model this exact task: four-year attendees in ELS:2002, a bachelor's degree as the label, at-entry predictors, for "admissions, budgeting, and student-success interventions". The claim auditor checked all of it against the paper text.
* The domain practitioner, acting as a retention office, agrees the fit is **approximate** and says it "would use it as a pre-term triage list". The gaps it names (SAT/ACT suppressed, mixed colleges, a 2004 cohort) are already in `fit_reason` (USE-8 met).
* Its stronger objection is that 29% of the positives finished somewhere other than their first college. That is about whose outcome the label is, and it argues for a different task (its option C), not for holding this one back. The practitioner itself recommends A, the source's label: it is the student's outcome, and advising serves the student. USE-5 is met at the student's resolution, which is the one the source uses.

**3. The outcome window is the source's own, and its censoring is measured small (P3/P4; USE-5, LEAK-23, LEAK-24, SEL-6, Must)**

* The label is anchored on the cohort: a bachelor's degree eight years after expected high-school graduation, which is the definition in the source paper and in NCES reporting. 92.1% of rows (5,960) entered in 2004, so for them it is also a fixed time from entry. This is not SEL-6's case, where rows arrive over decades and are read in one shared window (analcatdata_supreme). Here the rows share one anchor date.
* LEAK-24 is already applied. Entrants of 2007-2012 (under the 150% window) are cut. The rows kept had at least six years.
* The measurement settles how big the censoring is. The split auditor used the public `F3PS2BA` (months from entry to the bachelor's). Only 8.1% of 2003-04 entrants' degrees came after 72 months. The 2004-to-2005 gap in degree share is 0.37 both as shipped and within 72 months. So the low share for late entrants comes from who delayed entrants are, not from the cut-off. The task gamer agrees: dropping the 2005-06 rows from training lowers the score (0.7517 to 0.7438), so these rows carry real signal, not label noise.
* Concession: if the curator reads LEAK-23 strictly, the mildest fix keeps every delayed entrant. It is the split auditor's option D: bachelor's within 72 months of entry (`F3PS2BA` <= 72), all rows kept, base rate about 61%. Restricting to immediate entrants (builder's B, 5,956 rows) is a fallback. Either way the dataset ships. Retiring it would skip several rungs of the remedy ladder.

**4. The split was attacked from every side and holds (P4; SPLIT-8, SPLIT-36, Must/Should)**

* Under SPLIT-36 the tree leads to `L-FORCED.random`, and that is what ships. The split auditor ran every alternative:
  * grouped by base-year school: 0.756;
  * grouped by 2004 school: 0.755;
  * grouped by stratum: 0.760;
  * forward on entry year: 0.747, against 0.747 for random on the same rows;
  * random: 0.758.
* The first college cannot be grouped on: its IPEDS id is suppressed for all 6,473 rows. Holding colleges out would also model a different use case.
* The precedent checker finds the forced leaf consistent with `student_portuguese_performance` (Andrej, 2026-11-18: one education cohort, forced tag kept). It also finds the departure from HSLS (`L-PLACE.groups`) justified, because a college's entrants come from many high schools.

**5. Worth benchmarking, scored by the right metric (P6; TP-1..10, MET-6, MET-8)**

* RF 0.759, linear 0.751, single best feature 0.705, dummy 0.5; task probes raise no flags. The signal is real and not trivial, and the models differ. The blind reviewer, with no notes, measured the same: 0.758 against 0.743 for logistic regression.
* There are 6,473 rows and 9 folds. The smallest test class has 730 rows, so every fold can be scored.
* The source reports accuracy at a threshold it never fixes, so the fallback `roc_auc` is right (MET-6, MET-8). The claim auditor, the practitioner and the precedent checker (anes, HSLS) all agree. The positive class is the majority, so AUPRC is ruled out (MET-9).

**6. Race and feature scope are calls for the curator, and the shipped choice is defensible on both (P1/P3; SEL-1 Must, USE-6 Must, the "factor the actor may no longer use" tension row)**

* **Race.** SEL-1 is not triggered: the data are de-identified public federal data, and the source studies exactly this model's bias. The tension row (Andrej, 2026-11-09) drops a factor only when today's law bars it for the actor. SFFA bars race in admissions, not in post-entry advising, and the 2025 attempt to extend it was vacated (practitioner). The precedents keep race: `cps88wages`, `diabetes_130_us` and the sibling HSLS (`X1RACE`).
  * Mildest remedy, which I accept: drop "admissions" from `use_case`, so the decision named is one the law allows (precedent checker, option a).
  * Dropping race costs no score (0.758 both ways), so the score does not decide either way.
* **Feature scope (41 columns).** The actor test (USE-3) makes the 41 columns the record a college holds. The full public waves add only +0.013 AUC (0.758 against 0.771). The precedent checker is right that the sibling HSLS ships 1,975 columns.
  * That inconsistency can be settled in either direction (record an exception, or widen the scope here), and the 41-column task is valid under both.
  * It is a Weigh call about framing (principles, Strengths), not a validity failure.

**7. Everything else found is a cheap definition fix (P7 and writing.md; remedy ladder, "fix the definition" / "keep with a note")**

* Notes counts (claim auditor):
  * 303 should be 300 (entrants dropped);
  * 37 should be 36 (missing entry year);
  * "53 lack the 2002 data" should say 266 lack the 2002 questionnaire, of whom 53 also lack the 2002 test.
* Metric reason: the fairness names should be "statistical parity, equal opportunity, predictive equality, equalized odds", and "default threshold" should be dropped.
* `college_out_of_state`: add a sentence that it equals the 2004-address `F2PS1OUT` wherever both exist. Swapping in `F2PS1OUT` would leave 437 missing instead of 35.
* `individualized_education_plan`: the column and practitioner auditors say a college does not hold it. Dropping it costs 0.001 (within 1 SE). I concede it and would drop it.
* Survey weights: add a one-line note that 2012 nonresponse can depend on the outcome, as in HSLS and ANES (MET-16). It changes no choice.
* Rows: add a note that 44 students who entered in 2003 started college before their high-school credential (dual enrolment).

None of these changes the task, the split or the score by more than noise. They belong in the definition before it is built, and none of them is a reason not to ship.

</details>

<details><summary>Critic</summary>

**Position: ship after changes.** It is a real task with real signal and no leak: LightGBM 0.758 against 0.705 for the GPA band alone, and the task gamer found no exploit. Nothing here calls for exclusion. What is wrong: the target does not match the actor the use case names, the use case wording conflicts with a feature it keeps, the feature list breaks its own rule and a sibling's precedent, one entry fact is defined at the 2012 address, and the notes give wrong counts. Every point below has a mild remedy.

**1. The target counts a degree by a calendar date. The actor acts on a fixed window from entry (USE-5, Must; LEAK-23 and SEL-6, Must)**

* **Problem:** the label is "bachelor's or higher at the 2012 interview" for everyone, so the follow-up runs from about 9 years (2003 entrants) to about 6 (2006 entrants). The definition is not consistent with itself. `question` says "by the age of about 26". `predicted` says "eight years after expected high-school graduation". The `use_case` is a college's student-success office, and that office is judged on the 150% (72-month) graduation rate (domain practitioner).
* **Effect:** a model partly learns "late entry, no degree" from the cut-off date, and the score rewards that. The effect is smaller than the raw shares suggest. Only 8.1% of the 2003-04 entrants' degrees came after 72 months. The 2004-vs-2005 gap is 0.37 under both labels (split auditor), so most of it is who delayed entrants are.
* **Evidence:** `F3PS2BA` (months from entry to the bachelor's) is public and filled for every Yes. Yes share by 2012 against within 72 months of entry: 2003 53% / 41%, 2004 69% / 63%, 2005 32% / 26%, 2006 15% / 14%. Overall 66.1% against 60.6% (domain practitioner, split auditor, precedent checker, all three independently).
* **Precedent:** cirrhosis (LEAK-23, 2026-10-14) uses an outcome within a fixed horizon over the rows followed that long. The precedent checker finds the implemented label departs from it without a reason that holds.
* **Remedy (mildest that works):** target = bachelor's within 72 months of entry (`F3PS2BA` 0 to 72). Keep entrants to 2005, and to 2006 if the curator accepts that its fall entrants fall a few months short. Then align `question` and `predicted` with it. The fallback, if the curator keeps the source's label: record it as an exception with the fact that sets it apart (attainment by an age, not since entry), and reword `use_case` and `question` to say so. Either way, the three task-summary fields must state one horizon.

**2. The 2003 "entrants" are partly not college entrants (USE-3, Must; USE-11)**

* **Problem:** 44 kept students started their "first four-year institution" in 2003 but finished high school in 2004 (column auditor). That is dual or early enrolment, not a freshman entry. For them the prediction point the definition names (entry into the first four-year college) is a different moment, and the label clock starts early. Only 10.5% of 2003 entrants finished within 48 months (split auditor).
* **Effect:** small (at most 105 rows, 1.6%), but it is the one place where the row does not match the decision, and it biases a fixed-window target (point 1).
* **Remedy:** a Rows bullet that names them. If point 1's fixed window is taken: drop entrants whose first enrolment precedes their high-school completion (`F3HSCPDR`), or start their clock at the high-school credential.

**3. The `use_case` names admissions, a decision US law bars race from, while race ships (USE-1, Must; Tensions row on a factor the actor may no longer use)**

* **Problem:** `use_case` cites Gándara et al. naming "admissions, budgeting and student-success interventions". Since *SFFA v. Harvard* (2023), race is barred in admissions. `race_ethnicity` is a feature.
* **Rule:** the Tensions row (Andrej, 2026-11-09) drops a factor only where today's law bars it for the actor's decision. Advising is not barred outright (domain practitioner: the 2025 Dear Colleague letter was vacated). So the wording, not the column, is what breaks the rule.
* **Evidence:** removing race: 0.758 to 0.758 (school_probe). The column costs and buys nothing in score.
* **Remedy:** remove "admissions" from `use_case` (precedent checker, option a). Whether to drop race as well stays a weighing call for the curator. The domain practitioner recommends dropping it (EAB/Texas A&M practice, zero score cost). Precedent (cps88wages, the clinical sets, HSLS `X1RACE`) says keep. I do not ask for the drop. I ask that the notes say which reading the use case rests on: a fairness study of the source, or a live advising model.

**4. The feature list breaks its own actor test and departs from the sibling without a stated reason (consistent judgement, principles.md; USE-3, Must)**

* **Problem:** the notes leave out the study's questionnaires because "a college does not hold them". Yet three kept columns fail that same test:
  * `individualized_education_plan`: a high-school roster flag; a college does not receive it, disclosure is voluntary; 51% missing.
  * `expected_education_grade10` and `expected_education_grade12`: answers to the study's own questionnaire, matching nothing a college collects.
* **Inconsistency across siblings:** the sibling `hsls09_postsecondary_enrollment` (same NCES programme, same batch) ships 1,975 columns, teacher and counselor questionnaires included. Precedent `early_learning_predictors` issue 7 (Andrej, 2026-11-13) kept every column and reworded the use case to fit them.
* **Evidence:** 41 columns 0.758, all public 2002+2004 columns 0.771 (+0.013). Dropping IEP: 0.7610 to 0.7599 (within 1 SE).
* **Remedy:** the curator picks one rule for both NCES siblings. Either apply the actor test strictly (drop the IEP flag and the two expectation scales here, and say in HSLS why it differs), or widen to the full 2002/2004 waves with the use case reworded, as in early_learning. If the narrow list stays, record it as an exception in both records with the fact that sets ELS apart. As it stands, the definition keeps three columns its own rule excludes.

**5. `college_out_of_state` is defined at the 2012 address (USE-3 and LEAK-1, Must)**

* **Problem:** the codebook defines `F3PS1OUT` against the permanent address at the 2012 interview. 419 kept rows (6.5%) rest on that address alone, so for them the value did not exist at entry.
* **Evidence:** on the 6,019 rows where the 2004-address `F2PS1OUT` exists, the two agree 6,019 / 6,019. The score is unchanged: shipped 0.7610, without the column 0.7612, with `F2PS1OUT` 0.7610 (column auditor). No measurable leak.
* **Remedy:** read `F2PS1OUT` (known at entry) and leave the rows without it missing: 437 missing instead of 35, at no score cost. This makes the column pre-entry by definition, not just in practice. The mildest acceptable fallback is a sentence in the notes stating the address and the 6,019/6,019 agreement.

**6. The notes give wrong counts and misquote the source (writing.md, "Notes match code"; MET-1)**

* `curation_comments` say 303 entrants of 2007-2012 dropped; the code drops 300. They say 37 rows with no entry year; there are 36. They say "53 rows lack the 2002 data"; 266 lack the 2002 questionnaire, and 53 is the count missing the 2002 test (claim auditor, reproduced counts).
* The metric reason lists "predictive parity" and "the default threshold". The paper's measures are statistical parity, equal opportunity, predictive equality and equalized odds, and it reports "accuracy", with no threshold named. The fallback ROC AUC itself holds (MET-6, MET-8).
* The weights bullet says "the sampling does not depend on the outcome". True of the 2002 sampling, but rows require a 2012 response, which can depend on the outcome. ANES and the sibling HSLS note this (MET-16, Should, precedent checker).
* The builder's checklist passes "Notes match code" with these errors in place, and passes "Uniqueness" and "All-row leakage" on assertion alone.
* **Remedy:** correct the three counts and the metric reason, and add one clause on 2012 response. These are quality fixes, not a reason to hold the task.

**Not contested**

The split (`L-FORCED.random`, `ForcedIIDFromTemporal`) stands. Grouping by high school (0.756), by 2004 school (0.755) or by stratum (0.760) and a forward entry-year split (0.747 against 0.747) all change nothing (split auditor). The untested later class follows from the single-cohort source, so it should be accepted with the decision, not raised as an item. Also not contested: the `roc_auc` fallback, dropping the 47 imputed targets, dropping `F3HS2PS1`, and the cleaning.

</details>

<details><summary>Advocate rebuttal</summary>

The critic and I agree on the verdict class. Neither of us argues for exclusion. Neither of us contests the absence of a leak, the split, the metric or the cleaning. What remains is which changes to make. I concede five of the six points, all or in part. I dispute one claim: that the 72-month label is what USE-5 requires.

**1. Target window: conceded in part, disputed in part**

* **Conceded: the task summary must state one horizon.** `question` says "by the age of about 26". `predicted` says "eight years after expected high-school graduation". Neither says "a fixed time from entry". Whatever label ships, the three fields must agree. This is a definition fix.
* **Disputed: that USE-5 requires the 72-month label.** The critic's actor fact is the domain practitioner's. That same report says the number the office is judged on is completion **at my college** within 72 months (its option C, 44.8% Yes). That label is not on the table: the practitioner rejects it as too noisy (`F3PS1RETAIN` = 4 also covers concurrent enrolment).
  * Option D, a degree from anywhere within 72 months, is no closer to the office's number than A, the source's label. Both count transfers-out as successes.
  * D therefore swaps one student-level proxy for another. It does not move the label to the resolution the actor acts on.
  * Under the "source task before our own" practice and the "better version against our own fix" tension row (P5 over P6, TP-6), a construction of ours replaces the source's label only when it is clearly better. Here the gain is a shorter window on 7.9% of rows.
* **Disputed: the size of the effect.** The critic grants it is small: the 2004-to-2005 gap is 0.37 under both labels, and only 8.1% of degrees came after 72 months. The task gamer found that training without the 2005-06 rows hurts (0.7517 to 0.7438). If the cut-off were teaching "late entry, no degree", those rows would be noise.
* **What follows:** this is a call between two valid labels, so it goes to the curator. I keep A (the source's label), recorded as an exception to the cirrhosis reading of LEAK-23. The fact that sets it apart: the outcome is attainment by a cohort date (the source's and NCES's definition), and 92% of rows share one entry year. D is the accepted fallback. I do not object if the curator prefers it.

**2. The 2003 "entrants": conceded as a note; the drop only under D**

* **Conceded:** 44 students started college before their high-school credential. A Rows bullet should name them.
* **Disputed: the drop.** It is needed only if the fixed-from-entry label of point 1 is taken. Under A the label clock is the cohort's, not the entry's, so their early start does not bias it.
* These are at most 105 rows (1.6%). Raise it as a conditional sub-option of issue 1, not as an issue of its own.

**3. "Admissions" in `use_case`: conceded**

* Remove "admissions", as both briefs propose.
* I also accept the critic's ask that the notes say which reading the use case rests on. I propose the live advising model, which the law allows today (the tension row as applied 2026-11-09). The fairness study of the source is a reason the column is useful, not the use case.
* Keeping or dropping the race column stays the curator's weighing call. The score is 0.758 either way. Precedent (cps88wages, HSLS `X1RACE`) favours keeping it.

**4. Feature scope: IEP conceded; expectations and the sibling question go to the curator**

* **IEP flag: conceded.** Drop it; the score moves by -0.001, within 1 SE.
* **Expectation scales: disputed as a rule break.** The column auditor rated them "fine". They are 2002/2004 answers known before entry, and no leak (USE-6).
  * Whether a college would ask about degree goals is a matter of degree, not a clear actor-test failure.
  * This is the same feature-scope question as the sibling inconsistency, so it belongs inside issue 2, not as a separate break.
* **Sibling inconsistency: agreed it needs one decision for both NCES records.** The critic's remedy matches mine: either an exception recorded in both records, or the wider scope. It is a consistency question under the "Consistent judgement" section of principles.md, for the curator. Neither outcome makes the 41-column task invalid.

**5. `college_out_of_state`: conceded**

* Either remedy is acceptable: read `F2PS1OUT`, or add a note on the address with the 6,019/6,019 agreement.
* Swapping in `F2PS1OUT` makes the column pre-entry by definition at no score cost (0.7610 both ways). It is the cleaner fix, and I accept it.

**6. Counts, metric wording, response note: conceded**

* Correct the counts: 300 (not 303) entrants dropped, 36 (not 37) with no entry year, and 266 vs 53 for the 2002 data.
* Fix the fairness names in the metric reason and drop "default threshold".
* Add the 2012-nonresponse clause (MET-16).
* These are the same items as point 7 of my brief.

**Net**

The disputed point left is the target label, A against D. It is a weighing call between two valid student-level labels, not a broken Must. Everything else is agreed definition fixes.

</details>

<details><summary>Critic rebuttal</summary>

**Where we stand:** the advocate and I agree that the task ships, with no leak and the split as it is. We also agree on most fixes. Two disputes remain: whether the outcome horizon is a fix or an option (point 3), and whether the feature-scope inconsistency is only a framing call (point 6). No new facts came up; I add no points.

| Advocate point | Response | Why |
|---|---|---|
| 1. No leak, no exploit | **concede** | The task gamer, the leak probes and the column audit agree. `college_out_of_state` has no measurable effect (0.7610 / 0.7612 / 0.7610). I keep only the remedy in my point 5: swap in `F2PS1OUT`, or at least add the note. The advocate accepts either. |
| 2. Real task from its source | **concede** | Fit approximate, USE-8 met. I did not argue the transfer-out question (practitioner's option C), and I leave it out. |
| 3. The window is the source's, censoring small | **partly dispute** | See below. |
| 4. Split holds | **concede** | It was my "not contested" item. |
| 5. Worth benchmarking, `roc_auc` | **concede** | |
| 6a. Race | **concede** | Agreed: keep the column, remove "admissions" from `use_case`, and leave dropping race to the curator. This is my point 3. |
| 6b. Feature scope is only a framing Weigh | **dispute in part** | See below. |
| 7. Cheap fixes | **concede, and accept** | This covers my points 2, 5 and 6 and the IEP half of my point 4. |

**Point 3: the horizon is a fix, not an option**

* **Conceded:** the censoring is small. 8.1% of 2003-04 degrees came after 72 months, and the 2004-vs-2005 gap is 0.37 under both labels. The 2005-06 rows carry signal (the gamer: 0.7517 with them in training, 0.7438 without). Nothing here argues for retiring the task or dropping delayed entrants.
* **Disputed: "the label is anchored on the cohort, so SEL-6 and LEAK-23 do not apply".** The anchor fits a cohort study. The `use_case` the definition chose is a college's student-success office, and USE-5 (Must) asks for the target that actor acts on: the 72-month graduation rate (domain practitioner). The definition also states three horizons for one label:
  * `question`: "by the age of about 26";
  * `predicted`: "eight years after expected high-school graduation";
  * notes: "at least six years, the federal window".
  At least the wording breaks USE-5. The advocate's own fallback, option D, is the fix I ask for: one window, every delayed entrant kept, about 61% Yes.
* **One correction to option D as the advocate states it ("all rows kept").** It is not clean for two groups:
  * the 2003 entrants: their clock starts at dual enrolment, and only 10.5% finished within 48 months (split auditor);
  * the fall-2006 entrants: they fall a few months short of 72 before the 2012 interview (precedent checker).
  So option D comes with the Rows note on the 44 early starters (advocate point 7) and a stated rule for 2006.
* **What settles it:** the curator chooses the actor's horizon (72 months from entry) or the source's (attainment by an age). If the source's, the use case and question are reworded to say so and the choice is recorded as an exception. The current mixed wording should not ship either way.

**Point 6b: the feature list is inconsistent inside the definition, not only with the sibling**

* **Conceded:** 41 or about 2,000 columns is a Weigh call. The 41-column task is valid. The HSLS mismatch can be settled either way.
* **Disputed:** the advocate concedes the IEP flag but not the two expectation scales (`expected_education_grade10`, `expected_education_grade12`). They are answers to the study's own questionnaire, and they fail the very reason the notes give for leaving the questionnaires out ("a college does not hold them"; column auditor problem 3).
  * Narrow scope: drop them with the IEP flag.
  * Wide scope: they stay, along with the rest of the waves.
  * Keeping the narrow list with these two in it fits neither rule.
* This is a consistency fix (principles, "Consistent judgement"), not a validity failure. I do not ask to hold the task for it.

</details>
