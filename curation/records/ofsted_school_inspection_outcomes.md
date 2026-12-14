---
unique_name: ofsted_school_inspection_outcomes
name: 'Ofsted state-funded school inspections and outcomes: management information (England)'
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 4
decision_markers:
- Outdated
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- 'Features: Read Later'
- Dated Event Log
original_source: GOV Website
year: '2015'
collection_period: Sep 2015 - Jul 2024
domain: education
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes
- https://assets.publishing.service.gov.uk/media/5f6b4b76d3bf7f72337b6ef7/Management_information_-_state-funded_schools_1_September_2015_to_31_August_2019.csv
- https://assets.publishing.service.gov.uk/media/5a757ca240f0b6397f35ece5/Management_information_-_schools_-_1_Sept_2005_to_31_August_2015.xlsx
- https://www.bi.team/publications/using-data-science-in-policy/
v2_path: datasets/_dev/tabarena-v0pt2/ofsted_school_inspection_outcomes/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: Ofsted's official inspection records of state-funded schools in England (files for 2005-2015 and 2015-2019, monthly releases since) with the overall-effectiveness grade, school characteristics and the previous inspection's grades; BIT modelled which schools would be rated requires improvement or inadequate to target inspections; the same inspection's sub-judgements must go, and graded overall effectiveness ends in 2024.
- Source: Ofsted, "State-funded school inspections and outcomes: management information" (https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes, first published 2015-06-30, last updated 2026-10-16): "Management information aggregated and published monthly, and publications of inspections and outcomes from 2005 to 2015 and 2015 to 2019"; the 2005-2015 file is "a one-off publication of inspection outcomes" of section 5 inspections. As published (the header of the 2015-2019 CSV, previewed, 14.7 MB): 57 columns, one row per inspection (section 5 and section 8 visits): URN, phase, type of education, admissions policy, sixth form, religious character, region, local authority, IDACI quintile, number of pupils, warning notices in the year, inspection type and dates, overall effectiveness, category of concern, four sub-judgements, safeguarding, and the previous inspection's dates and grades; overall effectiveness 1 outstanding to 4 inadequate, 9 for visits without a grade.
- Use case: the inspectorate decides which schools to inspect first by the risk of a poor grade; BIT's school-inspection model (https://www.bi.team/publications/using-data-science-in-policy/) flagged schools likely to be rated "requires improvement" or "inadequate" and caught 65% of them in the top 10% by risk, 87% in the top 20%; fit direct for the binary framing; regime temporal by inspection date, with the school as a group across inspections (SPLIT-3: one regime, the temporal one).
- Siblings and duplicates: none (grep: ofsted, school inspection); the accepted education datasets (`student_portuguese_performance`, `open_university_learning_analytics_dataset`, `early_learning_predictors`) are student-level, another unit. External collections: none found.
- Better data: no new search; found through the gap scout for education.
- Papers and pages: the gov.uk data page (read); BIT, "Using data science in policy" (2017; the page read gives the target and the capture rates, not the data or the model).
- Metric: BIT reports the share of low-rated schools caught in the top 10% and the top 20%, two values of k, so no single fixed k (MET-7); the fallback `roc_auc` for the binary framing or `log_loss` for four grades (MET-1, MET-5, MET-8). Inputs: none.
- Risks for /add-dataset: category of concern, the sub-judgements, safeguarding and the section 8 outcome belong to the same inspection and go (LEAK); "Number of warning notices issued in academic year" may postdate the inspection (to check); Ofsted's own risk assessment picks the schools that get a graded inspection, the selection that creates the label (no marker, Patterns "Selection bias"); single-word overall-effectiveness grades were dropped for inspections from September 2024 (from memory, to verify in the release notes), so the target ends there; the four-grade or binary framing to pick; richer features need a join to DfE performance and census data by URN.
- Priority: gap + (education is thin), use case + (BIT names the targeting decision), source + (Ofsted official statistics), shape + (tens of thousands of dated inspections, mixed types), risk - (same-inspection columns; joins for richer features).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for education.
- as published: one row per inspection: 57 columns in the 2015-2019 file (about 20,000 inspections, estimated from its 14.7 MB): school phase, type, admissions policy, sixth form, faith, region, local authority, ...; target: overall effectiveness of a graded inspection (1 outstanding to 4 inadequate), or the binary 'requires improvement or inadequate'; access: open (Open Government Licence).
- Why: an official, open, documented table with a real decision on the prediction; time order by inspection date and groups by school
- Adds: a school-level (not student-level) education task with mixed categorical and numeric features and a temporal split; can be joined to DfE performance and census data by URN for more features

**Assessment (AI, 2026-11-27):** built by /add-dataset; problem type, collection facts and type set from the data (the screening left them open).
- Problem type: Binary Classification, "requires improvement or inadequate" after a routine inspection (the BIT framing and the decision: whom to inspect first). A four-grade target was not chosen: the ungraded inspections that did not convert confirm "good or outstanding" without telling the two apart.
- Collection type `Dated Event Log`: one row per inspection with its start date (`Samples: Over Time`, `Time: Dated`); the label arrives with the report, 40-44 days after the visit start in the median and up to 90 days at the 90th percentile, longer for inadequate (`Target: Varying Delay`); schools recur across inspections (`Entities: Recur`); in the files of 2019/20 on, school characteristics are those of each file's year-end snapshot, months after the inspection, while the 2015-2019 file gives pupil numbers per inspection (`Features: Read Later`). `Selection Bias`: most schools come up on the statutory cycle, but exempt outstanding schools were inspected before 2020 only when the risk assessment raised concerns (851 rows, 27% Yes).
- Target over time: the 2024/25 file has no overall effectiveness column (removed for inspections from September 2024; report cards from November 2025), so the shipped span is September 2015 to July 2024 (`collection_period`).

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (planned kind of inspection dropped, exempt-school visits without a grade kept as "No", a 2-month gap beside the publication filter: all three applied); disputed: USE-6 against USE-3 on the planned kind (settled in the debate: dropped), USE-8 direct against approximate (settled: direct once the kind is dropped); for the curator: issues H, 1-7. Priority 4: gap 0, use case +, source +, shape +, risk 0 (gap: education is not thin among the accepted definitions; risk: the one leak is fixed, the open items are sign-offs and confirmations).

CC (2026-11-30, Andrej): the declared horizon (one school term of 4 months, a 2-month gap beside the publication filter, windows starting 2024-05-01, 2024-01-01, 2023-09-01, 2023-05-01, 2023-01-01, 2022-09-01, 2022-05-01, 2022-01-01 and 2021-09-01) is checked, as Ofsted schedules inspections within the term and publishes no cadence for its risk assessment, so a refit before each term is the proposal signed off; the filter keeps only training inspections whose report was out before the term, and the gap removes the last two months, where only the fast, mostly good reports are out (Review horizon, ok: A).

**Assessment (AI, 2026-11-30):** `dataset check` on the definition as it stands: 0 errors, 0 warnings; nine term windows of 1,376 to 2,702 inspections (May-Jul 2024 back to Sep-Dec 2021), training on 22,645 to 37,464 rows (55.7% to 92.2%), none under half; nothing in `dataset.py` changed with the sign-off.

CC (2026-12-01, Andrej): issue 1, the planned kind of inspection stays out of the features, as implemented (A).

CC (2026-12-01, Andrej): issue 2, all 851 inspections of exempt outstanding schools are dropped (B): "We rather drop those few rows since we still have enough and are safer that way".

CC (2026-12-01, Andrej): issue 3, the 2-month gap beside the publication filter stays, as implemented (A).

CC (2026-12-01, Andrej): issue 4, ship September 2015 to July 2024 (A): "The task itself still exists, even if this particular institutuon does not use it anymore. The data is still a good, direct fit for education tasks."

CC (2026-12-01, Andrej): issue 5, `Outdated` is added as a marker on the kept dataset (A); with issue 4 it is the note SEL-18 describes (the label is retired, the task stays), not a reason to leave the dataset out.

**Assessment (AI, 2026-12-01):** with the exempt-school rows left out (a rule on the planned kind, not the label; the visits stay in the history feature): 39,800 rows, 26 features, 6,790 Yes (17.1%); `dataset check` 0 errors, 0 warnings; the nine term windows unchanged (1,376 to 2,702 test rows, all after 2020), training on 21,794 to 36,613 rows (54.8% to 92.0%); task probe (5 of the 9 splits) linear ROC AUC 0.745, LightGBM 0.719, best single feature 0.649, smallest class 187; LightGBM (300 trees) on all nine windows 0.690 against 0.698 before, same protocol; leak probe: no exact copies, best single feature `latest_visit_outcome` 0.678. Of 2,129 "(Concerns) - S5 Next" visits, 1,587 have a later graded inspection in the files (median 489 days on), 35.1% of them requires improvement or inadequate.

CC (2026-12-09, Andrej): issue 6, A as implemented: ship with Ofsted's files only; the Department for Education's performance tables and census, joined by release date, stay a richer version for later.

**Assessment (AI, 2026-12-09):** issue 6, A as implemented: nothing changes in `dataset.py`; every feature stays dated before the visit, and the performance tables and the January census would be available before a window only when joined to the newest release published before it (key stage 2 and 4 tables missing for 2019/20 and 2020/21). Issue 7 stays open.

CC (2026-12-09, Andrej): issue 7, the short ungraded inspections that did not convert stay labelled "No", as implemented (A), "Reply (A): Keep them as 'No'". Each inspection is scored on its own outcome; a "(Concerns) - S5 Next" visit hands the question to the school's next inspection, a row of its own, and stays a feature of it.

CC (2026-12-09, Andrej): issue 8, `Selection Bias` stays on the record, as implemented (B): the selection it names is Ofsted's: exempt outstanding schools were inspected before 2020 only when the risk assessment raised concerns (851 inspections, 27% Yes), rows now left out as a kind; `fit_reason` already names them, so `dataset.py` is unchanged.

**Assessment (AI, 2026-12-09):** issues 7 and 8 as implemented: nothing changes in `dataset.py` (39,800 rows, 26 features, 6,790 Yes, 17.1%; the 1,585 shipped rows whose latest visit was "(Concerns) - S5 Next" are 35.0% Yes). Every numbered issue and the horizon are resolved; the declared metric (fallback `roc_auc`) and the declared split carry no sign-off line yet.

CC (2026-12-09, Andrej): the declared metric (fallback `roc_auc`: Ofsted publishes no metric and BIT reports two cut-offs, 10% and 20%, so ROC AUC scores the ranking at every cut-off) is checked, as implemented.

CC (2026-12-09, Andrej): the declared split (temporal on `inspection_start_date`, nine four-month school-term windows from Sep-Dec 2021 to May-Aug 2024, each trained on the inspections whose report was published before the term, less the 2-month gap) is checked, as implemented.

CC (2026-12-09, Andrej): verdict ship; every review issue and the horizon are resolved, the definition stays as built ("requires improvement" or "inadequate" at a routine inspection, 39,800 inspections, 26 features, nine school-term windows on the inspection date).

**Assessment (AI, 2026-12-09):** metric, split and verdict signed off as implemented: nothing changes in `dataset.py` (39,800 rows, 26 features, 6,790 Yes, 17.1%; nine term windows, `dataset check` of 2026-12-01 0 errors, 0 warnings); nothing is left open in the review.

CC (2026-12-12, Andrej): issue 9, the label stays as Ofsted recorded it and the fit becomes approximate, with the gaps named (B): for good and outstanding schools the label depends on Ofsted's choice of kind (the kind alone 0.769 in the test windows), a quarter of the test rows lie outside Ofsted's stage-1 ranking, and the performance data are missing.

CC (2026-12-12, Andrej): issue 10, `Selection Bias` is removed (B): the 851 risk-selected exempt-school inspections it named are no longer rows, and no shipped row is selected by the risk assessment.

CC (2026-12-12, Andrej): issue 11, `total_pupils` and `idaci_quintile` of the 2019/20 and later rows take the school's value in the newest earlier file read, missing where none (B); the 2015-2019 file's per-inspection values stay.

**Assessment (AI, 2026-12-12):** issues 9-11 applied: 39,800 rows, 26 features, 6,790 Yes (17.1%), nine term windows unchanged (1,376 to 2,702 test rows, training on 21,794 to 36,613); `fit="approximate"` with a `fit_reason` of three gaps, `use_case` reworded, the kind-alone and out-of-ranking numbers in the notes; markers `Outdated` only; the lag covers 20,729 rows, keeping a value on 74.1% (pupils) and 71.3% (quintile) of the test-era rows. LightGBM (300 trees) on the nine windows ROC AUC 0.6887 (0.6904 before), log loss 0.4039 (0.4049); previously good or outstanding test rows 0.650, the others 0.592. `dataset check` 0 errors, 0 warnings (info: 2 exact duplicate rows, rare-value shift in two columns); task probe (5 of 9 splits) linear 0.741, LightGBM 0.711, best single feature 0.649, smallest class 187; leak probe: no exact copies, best single feature `latest_visit_outcome` 0.678; dtypes probe: `latest_visit_outcome` and `ofsted_phase` flagged ordinal-like, as before.

## Review

**Outcome:** added. Ofsted's records of state-funded school inspections in England, September 2015 to July 2024:
whether a routine inspection ends "requires improvement" or "inadequate", 39,800 inspections, nine school-term
windows 2021/22-2023/24 (signed off 2026-11-30), fallback ROC AUC. Decided 2026-12-01: the planned kind stays out
(1), the exempt-school rows are dropped (2), the gap stays (3), the 2015-2024 span ships (4), `Outdated` is added
(5). Decided 2026-12-09: the Department's data stay out (6), the short inspections that did not convert stay
"No" (7), `Selection Bias` stays (8), the fallback ROC AUC and the declared split are checked, verdict ship. The review panel recommends shipping after changes, and the three task
changes it agreed on are applied, each as an issue you can reverse (issues 1-3). Validity: the target is what BIT's model and Ofsted's own first-stage risk model predict ("less than
good" at the next inspection). The planned kind of inspection is chosen by that same risk assessment, so it is
dropped (issue 1). The exempt-school rows are left out as a kind, a rule that never reads the label
(issue 2). A 2-month gap sits beside the publication filter (issue 3). Each year's October file is complete.
Value: LightGBM mean ROC AUC 0.708 over the nine windows (a linear model 0.741 in the task probe, 5 of the 9
splits), best single feature 0.64-0.68, dummy 0.5; smallest class in a test window 187. Quality: the notes the data refuted are
corrected (pupil numbers, IDACI version, the metric's wording, counts). Weighed: the grade was retired in September
2024 (-), an official source with a documented use case (+), no performance data (-).

**Main points:** Issues 1-8 and the horizon are settled: the Department for Education's data stay out for now
(6, A); the short inspections that did not convert stay "No" (7, A); `Selection Bias` stays, naming the exempt
schools left out (8, B; reversed by issue 10); the fallback ROC AUC and the declared split are signed off as implemented, verdict ship
(2026-12-09). Nothing of the first round is open. Second round, decided 2026-12-12: the label stays as recorded
with `fit="approximate"` and its three gaps named (9, B); `Selection Bias` is removed (10, B); the pupil count and
deprivation quintile of the 2019/20+ rows are lagged to the newest earlier file (11, B). Nothing is open.

**Horizon:**

* **Verdict:** keep the nine term windows, now with a 2-month gap beside the publication filter (medium
  confidence): the term length and the refit before each term are our proposal, since Ofsted publishes no cadence
  for its risk assessment.
* **Length:** one school term, 4 calendar months from 1 September, 1 January and 1 May. Ofsted schedules within the
  term, and a refit before each term is a plausible cadence; no source states one (the builder and the split auditor
  both searched).
* **Gap:** 2 months, beside the filter that keeps only the training inspections whose report was published before
  the window starts. The filter covers the label delay (median 43-83 days from the visit to the report, the 90th
  percentile up to 130 days for inadequate); the gap removes the last two months, in which only the fast reports,
  mostly good outcomes, are out (issue 3).
* **Time frame:** 2021/22-2023/24, from Ofsted's management information (the October file that closes each year).
  The windows end in July 2024 because the overall grade was retired in September 2024 (issue 4). They start in
  September 2021 because earlier windows would test on the 69 inspections of the COVID-19 pause or train on less
  than half the rows. All nine follow the pause: the time since the previous inspection is much longer there and the
  Yes rate lower (9.3-17.5% in test against 17.6-21.1% in training, the README's window table), drift that a model deployed in 2021-24 met.
* **Experiments:** the shipped windows, LightGBM (300 trees, default settings), the date as days:

  | Window | Test rows | Yes | Training rows | Training share | ROC AUC |
  |---|---|---|---|---|---|
  | May-Jul 2024 | 1,882 | 187 | 37,464 | 92.2% | 0.727 |
  | Jan-Apr 2024 | 2,236 | 209 | 35,344 | 86.9% | 0.748 |
  | Sep-Dec 2023 | 2,547 | 275 | 33,075 | 81.4% | 0.719 |
  | May-Jul 2023 | 2,040 | 203 | 30,401 | 74.8% | 0.701 |
  | Jan-Apr 2023 | 2,702 | 295 | 28,002 | 68.9% | 0.714 |
  | Sep-Dec 2022 | 2,215 | 350 | 26,266 | 64.6% | 0.659 |
  | May-Jul 2022 | 1,376 | 223 | 24,769 | 60.9% | 0.671 |
  | Jan-Apr 2022 | 1,461 | 219 | 23,341 | 57.4% | 0.723 |
  | Sep-Dec 2021 | 1,546 | 270 | 22,645 | 55.7% | 0.711 |

* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | Nine terms, 2-month gap and publication filter (implemented) | refit before each term; training 55.7-92.2% of the rows | 9 windows of 1,376 to 2,702 inspections | fits termly scheduling; strict on late labels | the term length is our proposal; post-COVID windows only |
  | B | Three academic years | refit once a year | 3 windows of 4,383, 6,957 and 6,665; training 55.7%, 64.6%, 81.4% | annual planning | 3 of the 9 splits the rules ask for |
  | C | Nine two-month windows | refit every two months | 9 windows of 489 to 1,551 (July-August holds three weeks of term); training 71.8-95.3% | more refits | covers only March 2023 to July 2024; uneven windows |
  | D | A, with January-April 2020 in place of September-December 2021 | one term before the COVID-19 pause, under the same framework | 9 windows of 1,285 to 2,702; that window trains on 50.3% | tests one period before the pause | that window ends on 18 March 2020, when schools closed |

* **Recommendation:** A: a termly refit fits how Ofsted schedules, and the panel found no source for another
  cadence[^split12]; D only if you want a pre-COVID term among the windows[^split15]. **Decision:** A, B, C or D?

**Notes for the AI:** B: `TemporalSplits(window=12, unit="months", gap=2, cutoffs=("2023-09-01", "2022-09-01",
"2021-09-01"))` and `horizon=12` in `Temporal`; C: `window=2` with the nine newest two-month starts as cutoffs and
`horizon=2`; D: replace `"2021-09-01"` by `"2020-01-01"` in `TERM_STARTS` (training 50.3%, above the floor). Then
`dataset check` and the split numbers again, and rewrite `splits_comment` and `task_summary.split`.

[^split12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor
  predicts, the refit cadence); choose the test windows to match it and write the reasoning down.
[^split15]: **SPLIT-15** (Must for the newest window, Should for the others): the newest window is always a test
  window; the other windows are the curator's choice, argued from the periods a deployed model must handle.

**Andrej (2026-11-30, ok):** As implemented (A).

**Resolved (2026-11-30, Andrej):** A: nine school terms of 4 months (May-Jul 2024 back to Sep-Dec 2021), a refit
before each term, a 2-month gap beside the publication filter. Nothing in `dataset.py` changed; `dataset check`: 0
errors, 0 warnings, test windows of 1,376 to 2,702 inspections training on 55.7% to 92.2% of the rows. The record
carries the horizon's CC line.

**Issues for Andrej:**

1. **Keep the planned kind of inspection out of the features (applied)?**

   * **Problem:**
     - `planned_inspection_kind` (graded, short ungraded, reinspection, first academy inspection, exempt school) was the strongest feature, and Ofsted's risk assessment chooses it: "Schools at greater risk of decline are more likely to receive a graded inspection".
     - The definition's prediction point is that same assessment, so the kind does not exist yet when the model is used[^use3].
     - It is the action taken on the risk estimate, not an estimate of the actor's that the model refines[^use6].
   * **Background:** Ofsted's stage-1 model (gov.uk, "Risk assessment methodology for good state-funded schools",
     2023) scores good schools for the risk of "less than good" at the next inspection, and senior inspectors then
     "decide the most appropriate inspection type". BIT's model ranked schools before any scheduling as well.
   * **Effect on the task:** without the kind the benchmark scores ranking schools from what Ofsted holds before it
     decides; with it, the score would mostly be Ofsted's own choice read back.
   * **Experiments:** LightGBM, the nine windows, mean ROC AUC (domain practitioner, task gamer; before issues 2
     and 3):

     | Rows scored | The kind alone | Model without the kind | Model with the kind |
     |---|---|---|---|
     | all test rows | 0.744 | 0.715 | 0.812 |
     | good or outstanding schools due a graded or a short inspection (30,346 rows, 12.1% Yes) | 0.776 | 0.680 | 0.843 |

     As shipped now (issues 1-3 applied): LightGBM 0.708, the best remaining single feature `latest_visit_outcome`
     0.678, the dummy 0.5; every split above the dummy.
   * **Consistency:** 2_month_survival_rate_prediction left out the physicians' estimates (a comparator, not the
     actor's input). brazilian_ecommerce keeps the promised delivery date, but that task does not choose the date;
     the precedent checker first read the kind like that date, and the mediator departs from that reading on this
     fact.
   * **Panel:** the domain practitioner, the critic and the mediator recommend dropping it; the advocate conceded in
     the rebuttal; the blind reviewer and the task gamer raised the same point.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Drop it (implemented) | the kind only chooses the rows; `use_case` and `known` reworded; a decision table in the README | the actor's inputs at the actor's moment; every split still beats the dummy | loses the strongest column |
     | B | Keep it | as built, with a prediction point after scheduling | scores about 0.10 higher | no documented actor predicts after scheduling; the fit becomes approximate with the kind named |

   * **Recommendation:** A. **Decision:** A, or B with the actor who predicts after scheduling?

   **Notes for the AI:** B: in `_clean` step 4 add `df["planned_inspection_kind"] = planned[df.index]` after the row
   filter, add it to the categorical features, rewrite `use_case`, `known`, `changes`, `fit`/`fit_reason`, the
   curation bullet "Kind of inspection left out" and the first `_decisions` entry; re-run `dataset check`, the leak
   and task probes and the split numbers.

   [^use3]: **USE-3** (Must): name the prediction point: when the model is used and what is known then; a value that
     did not exist at that point is a leak.
   [^use6]: **USE-6** (Must): a company's own estimate made before the outcome is an input, and the model refines it.

   **Andrej (2026-12-01, ok):** As implemented (A).

   **Resolved (2026-12-01, Andrej):** A: `planned_inspection_kind` stays out of the features; it only chooses the
   rows. Nothing in `dataset.py` changed for this issue; the record carries the CC line.

2. **Keep the 144 exempt-school visits that gave no grade, as "No" (applied)?**

   * **Problem:**
     - Inspections of exempt outstanding schools were kept only when the inspectors deemed the visit graded (707 rows, 32.8% Yes), and the 144 not deemed were dropped as having "neither a grade nor an outcome".
     - So for this kind, whether a row exists depended on what the inspectors found, the selection the notes already reject for short inspections[^leak25].
     - The 144 are now kept as "No": the visit left the school outstanding.
   * **Effect on the task:** 851 exempt rows at 27.3% Yes, 40,651 rows in all; every one is from before September
     2020, so only the training sides change (144 rows more in each).
   * **Experiments:** the mediator's check on the raw files:

     | Check | Result |
     |---|---|
     | exempt visits not deemed graded | 144, all with overall effectiveness 9 (no grade) and an outstanding previous grade |
     | of them with a later inspection | 94; for all 94 the later inspection's previous grade is still outstanding, from a graded inspection before the visit |
     | control: deemed visits with a later inspection | for 411 of 411, the later row names the deemed visit as the previous inspection |

   * **Consistency:** the short inspections that did not convert are counted "No" the same way;
     fraud_detection_in_electricity_and_gas_consumption_1m keeps rows only by a rule that never reads the label.
   * **Panel:** the claim auditor, the column auditor and the task gamer found it independently; the advocate and
     the critic agree on A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the 144 as "No" (implemented) | 851 exempt rows, 27.3% Yes | rows chosen by the planned kind only; the reading holds for all 94 that can be checked | 50 of the 144 have no later row to confirm it |
     | B | Drop all 851 exempt rows | no exempt kind | no question about the label | loses the risk-selected rows behind `Selection Bias`, 2% of the rows |
     | C | Keep only the 707 deemed graded | as built | none named | rows selected by the visit's findings |

   * **Recommendation:** A. **Decision:** A, B or C?

   **Notes for the AI:** B: drop the `planned == EXEMPT` rows in `_clean` step 4 and rewrite the "Selection" bullet,
   `fit_reason` and the record's `Selection Bias` reason (the marker would lose its fact); C: remove
   `exempt_not_deemed` from the row filter and restore the "144 ... neither a grade nor an outcome" clause.

   [^leak25]: **LEAK-25** (Must, as amended): rows may be dropped only by a rule that does not read the label.

   **Andrej (2026-12-01, change):** Option B: Drop all 851 exempt rows. We rather drop those few rows since we still
   have enough and are safer that way

   **Resolved (2026-12-01, Andrej):** B: `_clean` step 4 now keeps `planned != EXEMPT` only, so all 851 inspections of
   exempt outstanding schools leave the rows (a rule on the planned kind, which never reads the label, as LEAK-25
   asks; the visits stay in the history feature). The definition's `task_summary` (row, changes, fit reason) and the
   Rows, Target, short-inspection, history and Selection bullets of `curation_comments` are rewritten. `dataset
   check`: 0 errors, 0 warnings, 39,800 rows, 26 features, 6,790 Yes (17.1%); the nine test windows are unchanged
   (all after 2020), training on 21,794 to 36,613 rows (54.8% to 92.0%, none under half). Task probe (5 of the 9
   splits): linear ROC AUC 0.745 (0.741 before), LightGBM 0.719; LightGBM on all nine windows 0.690 against 0.698
   before, same protocol. The departure from the recommendation conflicts with no rule; it removes the fact behind
   `Selection Bias`, which is issue 8.

3. **Keep the 2-month gap beside the publication filter (applied)?**

   * **Problem:**
     - Training kept every inspection whose report was out before the window, but in the last two months only the fast reports are out, and fast reports are mostly good outcomes.
     - A model that reads the start date as a number then learns that recent inspections go well[^split10].
   * **Effect on the task:** about 119 training rows fewer a window (0.4%); the training side no longer ends in a
     band selected by the outcome.
   * **Experiments:** Yes rate of the inspections in the two months before a window (precedent checker):

     | Window | All rows | Kept by the filter alone |
     |---|---|---|
     | May 2024 | 10.5% (1,251) | 7.2% (250) |
     | Jan 2024 | 11.0% (1,082) | 8.9% (302) |
     | Sep 2023 | 7.0% (489) | 0% (4) |
     | May 2023 | 9.0% (1,331) | 3.7% (54) |
     | Jan 2023 | 16.2% (1,157) | 6.8% (148) |
     | Jan 2022 | 15.0% (815) | 10.3% (165) |

     LightGBM, the nine windows, means (advocate; with the planned kind, before issues 1 and 2):

     | Training side | Rows | ROC AUC | Log loss | Mean prediction (observed 0.128) |
     |---|---|---|---|---|
     | filter only | 29,009 | 0.8106 | 0.3175 | 0.107 |
     | filter and 2-month gap | 28,890 | 0.8085 | 0.3172 | 0.118 |

   * **Consistency:** brazilian_ecommerce (the delivered-before filter and a one-month gap).
   * **Panel:** the precedent checker raised it; the advocate and the critic agree on A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Filter and a 2-month gap (implemented) | leaves out the training rows of the last two months before each window | follows brazilian_ecommerce; removes the most selected band at no measurable cost | the two months before those still lean a little (6.6% against 7.9% before May 2024) |
     | B | Filter only, with an exception | as built before the review; the exception names the fact that the selected rows are under 5% of training | the training side a refit at the term start would hold | departs from brazilian_ecommerce on the same mechanism |

   * **Recommendation:** A. **Decision:** A or B?

   **Notes for the AI:** B: `gap=0` in `TemporalSplits` and no `gap`/`gap_unit` in `Temporal`, rewrite
   `splits_comment`, `task_summary.split` and the second `_decisions` entry, and record the exception.

   [^split10]: **SPLIT-10** (Should, as amended): when a label arrives later, train on the rows whose outcome is known
     by the window's start, and set a gap where a measurement shows a selection by the outcome at the release end.

   **Andrej (2026-12-01, ok):** As implemented (A).

   **Resolved (2026-12-01, Andrej):** A: the 2-month gap beside the publication filter stays. Nothing in `dataset.py`
   changed for this issue; with the exempt rows gone (issue 2) the gap still removes the same months before each
   window.

4. **Ship September 2015 to July 2024, although the grade was retired?**

   * **Problem:**
     - Ofsted removed the overall effectiveness grade for inspections from September 2024, so the target stops 28 months before today.
     - The 2024/25 file (5,543 rows) could join only with a label we derive.
     - Report cards with other areas replace the four key judgements from November 2025.
   * **Experiments:** graded inspections under the education inspection framework (2019-2024), 11,711 rows:

     | Label rule | Agreement with overall effectiveness 3 or 4 |
     |---|---|
     | any of the four key judgements 3 or 4 | 99.56% |
     | quality of education 3 or 4 | 98.91% |

   * **Consistency:** protein_model_quality_rf_pcp kept its task with the old label.
   * **Panel:** every agent recommends A; the domain practitioner notes that the decision (whom to inspect, and how)
     still exists.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship September 2015 to July 2024 (implemented) | the source's label only | the label as Ofsted gave it | newest window July 2024 |
     | B | Add 2024/25 with "any key judgement 3 or 4" | about 5,500 rows more; its three terms become the newest windows | tests closer to today | a label Ofsted never gave in the newest windows |
     | C | Retire as outdated | no dataset | no stale task | loses a real, documented task |

   * **Recommendation:** A: the decision whom to inspect still exists, and B would test on a label Ofsted never
     gave[^sel18][^use5]. **Decision:** A, B or C?

   **Notes for the AI:** B: read the 2024/25 "all inspections" file, derive the label from the four key judgements,
   add three terms to `TERM_STARTS`, and re-run everything.

   [^sel18]: **SEL-18** (Should): `Outdated` alone does not leave a dataset out; it leaves only when the task is gone.
   [^use5]: **USE-5** (Must): predict what the actor would act on, at the resolution they act on it.

   **Andrej (2026-12-01, ok):** The task itself still exists, even if this particular institutuon does not use it
   anymore. The data is still a good, direct fit for education tasks.

   **Resolved (2026-12-01, Andrej):** A: the span stays September 2015 to July 2024 with the source's label. Nothing
   in `dataset.py` changed; the record carries the CC line. With issue 5 it is consistent: the dataset is kept and
   carries `Outdated` as the note SEL-18 describes for a kept dataset (the label is retired, the decision whom to
   inspect is not).

5. **Add `Outdated` as a note?**

   * **Problem:**
     - The overall grade was removed in September 2024, so today the targeting would predict another label.
     - The record carries no `Outdated` marker, where the precedents with a retired label carry one as a note.
   * **Consistency:** protein_model_quality_rf_pcp and 2_month_survival_rate_prediction carry `Outdated` on a kept
     dataset.
   * **Panel:** the advocate, the critic, the precedent checker and the mediator recommend A.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Add `Outdated` | a marker, the verdict stays | flags the retired label as the precedents do | some read the marker as "leave out" |
     | B | No marker (implemented) | as now | the task and the decision still exist | the retired label shows only in the notes |

   * **Recommendation:** A: it flags the retired label as protein_model_quality_rf_pcp does, and the verdict
     stays[^sel18b]. **Decision:** A or B?

   **Notes for the AI:** A: add `Outdated` to `decision_markers` in the record (store API), with a CC line.

   [^sel18b]: **SEL-18** (Should): on a kept dataset `Outdated` is a note that today the task would use other data
     or labels, while the task itself is still real.

   **Andrej (2026-12-01, change):** Option A: Add Outdated.

   **Resolved (2026-12-01, Andrej):** A: `Outdated` is added to the record's `decision_markers` beside `Selection
   Bias`, with a CC line; the verdict stays ship. It agrees with issue 4: on a kept dataset `Outdated` notes that
   today the inspectorate would predict another label, while the task itself is still real (SEL-18), as on
   protein_model_quality_rf_pcp. Nothing in `dataset.py` changed (its `fit_reason` already names the retired grade).

6. **Add the Department for Education's performance data later?**

   * **Problem:**
     - Ofsted's risk assessment also reads attainment, progress, attendance, the workforce census, complaints and the parent survey.
     - The Ofsted files carry none of them, so the task is a weaker version of the deployed model, and `fit_reason` names the gap.
   * **Experiments:** share of the "requires improvement" and "inadequate" schools caught (domain practitioner for
     ours):

     | Model | Rows | Top 10% | Top 20% |
     |---|---|---|---|
     | BIT, with performance data | its schools | 65% | 87% |
     | LightGBM without the planned kind | good or outstanding schools due a graded or short inspection | 28% | 43% |

   * **Panel:** every agent recommends A now.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship as is (implemented) | Ofsted's files only | one source, documented | fewer of the actor's inputs |
     | B | Join the performance tables and the census by school and year | a few dozen columns | closer to the deployed model | joins of several releases; measures change by year and through the COVID-19 gaps |

   * **Recommendation:** A now; B as a richer version later if you want it[^use8]. **Decision:** A or B?

   [^use8]: **USE-8** (Must): write how closely the data mirrors the use case; direct when the rows, the features,
     the label's timing and the split mirror it.

   **Andrej (2026-12-01, discuss):** Would the features from B be actually available at the prediction point?

   **Answer (AI, 2026-12-01):**

   * **Asked:** whether the Department for Education's data that option B would join exists before Ofsted decides
     whom to inspect.
   * **Checked:** Ofsted's "Risk assessment methodology for good state-funded schools" and the Department's release
     pages for the key stage 2 and key stage 4 performance statistics; nothing joined or fitted.
   * **Found:**

     | Data | Published | Before a term starting in September? |
     |---|---|---|
     | Key stage 4 results (school level) | provisional in October, revised in February | only the results of the summer before last; the last summer's from October |
     | Key stage 2 results (school level) | revised with the school comparison tables in mid-December | only the results of the summer before last |
     | School census (January) | in June | yes, for the same academic year |
     | Complaints, Parent View as the risk model reads them | not published as dated releases we found | no |

     - Ofsted's stage 1 reads "published data", so the inputs it uses are public at the decision; the assessment
       "normally takes place in time for the start of the third school year after the most recent inspection".
     - No key stage 2 or 4 tables exist for 2019/20 and 2020/21 (exams cancelled in the COVID-19 pause), so for the
       windows of 2021/22 the newest results are those of 2018/19.
   * **So:** yes for the performance tables and the census, if each inspection is joined to the newest release
     published before its window starts, not to the academic year the results describe; the complaints and the
     parent survey as the model uses them are not available to us. B stays a larger build than its row says.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship as is (implemented) | Ofsted's files only | one source, every feature dated before the visit | fewer of the actor's inputs |
     | B | Join the performance tables and the census by school, as of their release dates | a few dozen columns, each the newest release before the window | closer to the deployed model | release dates to recover per file; two years without results; measures change by year |

   * **Recommendation:** A now; B, with joins by release date, as a richer version later. **Decision:** A or B?

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A: ships with Ofsted's files only; the Department's performance tables and
   census, joined by release date, stay a richer version for later. `dataset.py` is unchanged; CC line in the record.

7. **Keep the short ungraded inspections that did not convert, as "No"?**

   * **Problem:**
     - 19,151 short inspections of good or outstanding schools did not convert to a graded inspection and are labelled "No": the school keeps its grade.
     - Conversion fell from 35% of short inspections of good schools in 2015/16 to 1-2% from 2018/19, so after 2017/18 a visit with concerns mostly ends "(Concerns) - S5 Next", a "No" here, with the grade in a later row.
     - Graded rows only would keep a good school only when its visit found concerns, a selection by the outcome[^leak25b].
   * **Effect on the task:** all test windows fall under the later practice; the older rows sit in training only.
   * **Experiments:**

     | Check | Result | Source |
     |---|---|---|
     | training only from January 2018, LightGBM, nine windows | 0.8071 against 0.8118 on all rows | task gamer |
     | graded inspections only, one test year from September 2023 | ROC AUC 0.703 against 0.819 on all rows | blind reviewer |

   * **Consistency:** fraud_detection_in_electricity_and_gas_consumption_1m keeps rows only by a rule that never
     reads the label.
   * **Panel:** the blind reviewer raised the change of meaning; the advocate, the critic and the mediator settled
     on A with a note in the target bullet (added).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep them as "No" (implemented) | 40,651 rows, 17.3% Yes | every planned routine inspection with its result | "(Concerns) - S5 Next" counted as "No" |
     | B | Graded inspections only | 21,356 rows, 32.9% Yes | the grade as recorded only | rows selected by the visit's findings |

   * **Recommendation:** A: the older practice does not mislead a model, and B would select rows by the outcome.
     **Decision:** A or B?

   **Notes for the AI:** B: keep only `graded` rows in `_clean` step 4 and rewrite the "Rows", "Target" and short
   inspection bullets; re-run `dataset check`, the probes and the split numbers.

   [^leak25b]: **LEAK-25** (Must, as amended): rows may be dropped only by a rule that does not read the label.

   **Andrej (2026-12-01, discuss):** That means the target information simply did not arrive yet for the mentioned
   rows?

   **Answer (AI, 2026-12-01):**

   * **Asked:** whether a short inspection that ended "(Concerns) - S5 Next" is a "No" only because its grade has not
     arrived yet.
   * **Checked:** each non-converted short inspection in the raw files, matched by school to its next graded
     inspection, counted on the raw files.
   * **Found:** the row's own label has arrived: the visit's report says the school keeps its grade, and that holds
     until the next inspection. The grade that follows is a different inspection, one to four years later, and a row
     of its own with its own label and publication date:

     | Outcome of the short inspection | Visits | With a later graded inspection | Days to it (median, 90th percentile) | Later graded "requires improvement" or "inadequate" |
     |---|---|---|---|---|
     | "(Concerns) - S5 Next" | 2,129 | 1,587 (74.5%) | 489, 1,161 | 35.1% |
     | "(Improving) - S5 Next" | 1,185 | 773 (65.2%) | 476, 1,338 | 3.5% |
     | remains good or outstanding | 15,837 | 2,465 (15.6%) | 2,042, 2,534 | 26.9% |

     - The concern reaches the later row as a feature: the 1,585 shipped rows whose latest visit was "(Concerns) -
       S5 Next" are 35.0% Yes, against 17.1% overall.
   * **So:** not a label still to come, but a visit that does not grade and hands the question to a later row. A
     label taken from that later inspection would count the same grade twice and arrive a median 16 months on.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep them as "No" (implemented) | the visit's own outcome | each inspection scored on its own result; the concern stays a feature of the next row | "(Concerns) - S5 Next" counted as "No" |
     | B | Graded inspections only | 20,649 rows, 32.9% Yes | the grade as recorded only | rows selected by the visit's findings |
     | C | Label a "(Concerns) - S5 Next" visit by the next graded outcome | target "less than good at the next graded inspection" for 2,129 rows | Ofsted's own model target | 542 have no later grade in the files; the same grade counted twice; a label 16 months late |

   * **Recommendation:** A. **Decision:** A, B or C?

   **Andrej (2026-12-09, ok):** Reply (A): Keep them as "No"

   **Resolved (2026-12-09, Andrej):** A as implemented: the 19,151 short inspections that did not convert stay
   labelled "No", each inspection scored on its own outcome; a "(Concerns) - S5 Next" visit stays a feature of the
   school's next inspection (its 1,585 shipped rows are 35.0% Yes). `dataset.py` is unchanged; CC line in the record.

8. **Keep `Selection Bias` now that the exempt-school rows are gone?**

   * **Problem:**
     - The marker named one fact: exempt outstanding schools were inspected before 2020 only on risk concerns (851
       rows, 27% Yes).
     - Issue 2 dropped those rows, so every remaining row is a routine inspection planned on the statutory cycle or
       a reinspection that follows from the previous grade, the population the use case ranks.
     - Ofsted's risk assessment still chooses the kind and, for good schools, the timing; that is the decision the
       task stands for, not a selection of the rows away from it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Remove `Selection Bias` | the record's markers become `Outdated` only | the marker named a fact no row holds now | none named |
     | B | Keep it (implemented) | the marker stays without its fact | none named | a marker with no fact in the data |

   * **Recommendation:** A: the rows it named are gone, and the definition no longer names it. **Decision:** A or B?

   **Notes for the AI:** A: remove `Selection Bias` from `decision_markers` in the record (store API), with a CC line;
   `dataset.py` already says the exempt rows are left out.

   **Andrej (2026-12-09, ok):** As implemented (B).

   **Resolved (2026-12-09, Andrej):** B as implemented: `Selection Bias` stays beside `Outdated`, a departure from the
   recommendation. The selection it names is the source's: exempt outstanding schools were inspected before 2020 only
   when the risk assessment raised concerns (851 inspections, 27% Yes), and those rows are left out as a kind, which
   `fit_reason` already says; no shipped row holds that selection. `dataset.py` is unchanged; CC line in the record.

9. **Keep Ofsted's recorded label for short inspections, and call the fit approximate?**

   * **Problem:**
     - In the test windows 93.2% of the "Yes" of previously good or outstanding schools come from inspections Ofsted chose to grade, and the planned kind of inspection alone scores ROC AUC 0.769 on these schools (0.511 before 2017/18), because a short inspection that finds concerns now ends "(Concerns) - S5 Next", labelled "No".
     - The label therefore depends on Ofsted's choice of kind, the decision issue 1 removed from the features, and a quarter of the test rows (statutory reinspections, other phases) lie outside the ranking Ofsted's risk model makes.
     - `fit="direct"` was set by the first panel before either fact was measured, and no curator decided it.
   * **Reopens:** issue 7, settled by Andrej on 2026-12-09 as option A (short inspections that did not convert stay "No"). Its numbers reproduce exactly (2,129 visits, 1,587 with a later grade, median 489 days, 35.1%, 1,585 rows at 35.0%; devil's advocate, claim auditor); the question it asked (has the label arrived?) is answered, the question of what the label measures was not asked.
   * **Background:**
     - Ofsted's stage-1 model predicts "the probability of a good school declining to 'less than good' at its next inspection" and covers good primary and secondary schools only (gov.uk, "Risk assessment methodology for good state-funded schools", withdrawn 2025-11-10); the page does not say how ungraded outcomes count.
     - In the test windows 1,267 "(Concerns) - S5 Next" visits are labelled "No", against 2,231 "Yes" in all (devil's advocate); of the concern visits with a later graded inspection, 35.1% were found less than good and 64.9% good or outstanding.
     - Reinspections after "requires improvement" or a category are 16.7% of the test rows and hold 35.5% of the "Yes" (claim auditor); Ofsted grades them by statute, not by a risk ranking.
     - Ofsted's assessment runs "in time for the start of the third school year after the most recent inspection", often a year or more before the visit, while the rows are scored at the term start (domain practitioner).
   * **Effect on the task:** for a good school the benchmark scores "Ofsted chose a graded inspection and the school failed it", not "the school is less than good"; the shipped model ranks the 1,267 concern visits at a mean percentile of 0.34-0.43, while its score barely predicts Ofsted's choice of kind (table below), so it does not learn the scheduling decision itself.
   * **Experiments:** recorded against the second round; ROC AUC, higher is better; LightGBM 300 trees on the nine declared windows unless stated:

     | Measure | Recorded | Second round | Source of the second-round number |
     |---|---|---|---|
     | Planned kind alone, previously good or outstanding schools | 0.776 (issue 1, all years, before issue 2) | 0.769 test windows; 0.511 in 2015/16-2016/17; 0.526 if "(Concerns)" counts as Yes | devil's advocate |
     | Share of good-school "Yes" from graded inspections, test windows | not recorded | 93.2% | devil's advocate (93.1%, domain practitioner) |
     | Model, all test rows | 0.690 | 0.690 shipped label; 0.647 with "(Concerns)" as Yes (22.4% Yes) | devil's advocate |
     | Model by group, test rows | not recorded | 0.653 previously good or outstanding; 0.601 the others | devil's advocate |
     | Test rows outside stage 1's scope | not recorded | 25.8% of rows, 19.9% Yes (9.8% inside), 41.5% of the Yes | devil's advocate, claim auditor |
     | Model score predicting Ofsted's graded-or-ungraded choice, good schools | not recorded | 0.536 | domain practitioner |
     | Share of Yes in the top 10% / 20%, good schools | 28% / 43% (issue 6) | 26% / 39% shipped label; 17% / 30% with "(Concerns)" as Yes | domain practitioner |

   * **Consistency:** a label definition the sources do not settle makes a fit approximate (differentiated_thyroid_cancer_recurrence, diabetes_3)[^r2-use8]; gusto_i_mi_mortality and meituan_food_delivery_time ship direct without the actor's richer inputs, so the missing performance data alone (issue 6) would not make this fit approximate (precedent checker).
   * **Panel:** the devil's advocate and the critic first recommended counting "(Concerns)" as "Yes"; after the debate the critic moved to B, since only 35.1% of those visits were later found less than good, and kept C as an option; the advocate, the domain practitioner (under his own letter A) and the mediator recommend B. The advocate and the mediator read the domain practitioner's earlier prediction point as a sentence for the notes, not a gap of the fit.
   * **Reflection:** a question nobody asked (evidence missing): issue 7 asked whether the label had arrived, issue 1 measured the kind only as a feature (its 0.776 on good schools was this effect), and the first panel settled "direct" before the label or the population were measured; the first practitioner's note on the out-of-scope rows was lost with "harmless for a ranking metric", an argument from the metric.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Label as recorded, fit direct | no change | the outcome Ofsted recorded | "direct" overstates the fit; the label's dependence on the kind and the out-of-scope rows go unnamed |
     | B | Label as recorded, `fit="approximate"` with the gaps named (implemented) | no data change; `fit_reason` names the label's dependence on the kind for good schools, the rows outside the risk ranking and the missing performance data; `use_case` reworded; the kind-alone and subgroup scores in the notes | the outcome Ofsted recorded; the gaps stated with their numbers | for good schools the benchmark still scores a graded visit's failure |
     | C | Count "(Concerns) - S5 Next" as "Yes" | 22.4% Yes; ROC AUC 0.647 | the kind no longer predicts the label (0.526) | a label Ofsted never gave; 64.9% of such visits with a later grade were good or outstanding |
     | D | Label a "(Concerns)" visit by the school's next graded inspection | "less than good at the next graded inspection" for these rows | closest to stage 1's target | median 489 days late; 542 visits have no later grade; the later grade counted twice |
     | E | B, and keep only previously good or outstanding routine inspections | 74-82% of the rows; ROC AUC 0.653 on them | the population Ofsted ranks | drops the statutory reinspections, a real ranking too |

     E changes the task, so it goes into a PR of its own.

   * **Recommendation:** B: both sides moved to it, and C and D replace an outcome the source recorded by one of our making[^r2-use5]; the earlier prediction point of Ofsted's assessment goes into the notes as a sentence. **Decision:** A, B, C, D or E?

   **Notes for the AI:** B: in `dataset.py` set `fit="approximate"`; `fit_reason`: "The rows are the inspections Ofsted held and their outcomes, the features what its risk assessment holds before a visit. Three gaps: for good and outstanding schools the label depends on Ofsted's choice of kind (since 2017/18 a short inspection with concerns ends '(Concerns) - S5 Next', a 'No'; the kind alone scores 0.769 in the test windows); a quarter of the test rows are statutory reinspections or phases outside Ofsted's stage-1 ranking; the performance data it also uses are missing. The grade was retired in September 2024, so the task stands for the years it existed." `use_case`: the ranking covers the good and outstanding schools due a routine inspection, the reinspections of schools that require improvement or are in a category ask the same question on a statutory timetable. Notes: the kind-alone scores (0.769; 0.526 with "(Concerns)" as Yes) in the target bullet; the subgroup scores (0.653 / 0.601) and the 25.8% out-of-scope rows; one sentence that Ofsted's assessment runs up to a year before the term start used here. C: in `_clean` map both "(Concerns) - S5 Next" outcomes to "Yes", rewrite the target bullet and `predicted`; re-run `dataset check`, the probes and the split numbers. D: label each "(Concerns)" visit by the school's next graded inspection (by URN), decide the 542 without one (drop or keep "No"), rewrite the target bullet; re-run as for C. E: in a new PR, keep only rows whose previous grade is good or outstanding and whose planned kind is a routine graded or short inspection; re-run as for C.

   **Andrej (2026-12-12, change):** Option B: Label as recorded, fit="approximate" with the gaps named.

   **Resolved (2026-12-12, Andrej):** B: the label stays as Ofsted recorded it (39,800 rows, 6,790 Yes, 17.1%);
   `fit="approximate"`, with `fit_reason` naming the three gaps (the label's dependence on the kind for good and
   outstanding schools, the kind alone 0.769; a quarter of the test rows outside the stage-1 ranking; no performance
   data), shortened to stay within 70 words; `use_case` reworded (the ranking covers the good and outstanding schools
   due a routine inspection, the reinspections ask the same question on a statutory timetable). The notes give the
   kind-alone scores (0.769; 0.511 in 2015/16-2016/17; 0.526 with "(Concerns)" as Yes) in the target bullet and a new
   bullet on the rows outside the ranking (25.8% of test rows, 19.9% Yes against 9.8%); the subgroup scores measured
   again after issue 11's lag: LightGBM 0.650 on previously good or outstanding test rows, 0.592 on the others, 0.689
   on all. The prediction-point bullet already said the assessment runs a year or more before the visit.

   [^r2-use5]: **USE-5** (Must): predict what the actor would act on; check how the source built its label before accepting it.
   [^r2-use8]: **USE-8** (Must): write how closely the data mirrors the use case; approximate is a stand-in with a known gap, named as such, such as a label definition the sources do not settle.

10. **Remove `Selection Bias`, now that the rows it names are gone?**

   * **Problem:**
     - The marker and `fit_reason` name the 851 exempt-school inspections chosen on risk concerns, and issue 2 dropped every one of them.
     - Every planned routine inspection is a row (0 planned routine rows dropped on their outcome; claim auditor), so no shipped row is drawn away from the population the use case ranks.
   * **Reopens:** issue 8, settled by Andrej on 2026-12-09 as option B (the marker stays), with the mark "ok", which means as implemented, against the recommendation A.
   * **Background:**
     - Two facts could ground the marker anew: the label's dependence on Ofsted's choice of kind (issue 9), a property of the label, which the marker's own guidance excludes when the selection is how the label comes to exist[^r2-sel]; and the 453 shipped rows whose `latest_visit_kind` is an exempt-school visit (414 in the test windows, 11.0% Yes; precedent checker), a feature value, not a selection of rows.
   * **Effect on the task:** no data change; the marker tells users that the rows are drawn away from the population the use case predicts for, which no shipped row is.
   * **Consistency:** danish_ed_triage_30day_mortality lost its marker the day its selected cohort left, and ed_uti_urine_culture_prediction lost it because the culture selection is how its label exists (both Lennart, 2026-12-01)[^r2-edu]; Andrej's other `Selection Bias` calls (college_scorecard, alerce, kepler_dr24) keep it where the selected rows are still shipped (precedent checker).
   * **Panel:** the precedent checker finds the decision departs from these two cases without a stated fact that sets it apart and recommends B; the critic recommends B; the advocate first proposed keeping the marker on issue 9's fact, then withdrew it; the devil's advocate saw issue 9's fact as a possible new ground; the mediator recommends B.
   * **Reflection:** evidence missing: the decision kept the marker on the day its rows left, and no new ground was recorded.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep as is | marker stays with no ground in the shipped rows | no change | a marker with no fact in the data; departs from two precedents with no stated reason |
     | B | Remove the marker (implemented) | markers `Outdated` only; `fit_reason` stops naming the dropped rows as a selection | treats like cases alike (danish_ed_triage, ed_uti); the label's dependence is named by issue 9's fit | changes a decision of 2026-12-09 |
     | C | Keep, recording a new ground | `fit_reason` and the selection bullet name issue 9's fact or the 453 history rows | the decision stands as made | stretches the marker from which rows to what the label or a feature holds |

   * **Recommendation:** B: every planned routine inspection is a row, and a feature value is not a row selection. **Decision:** A, B or C?

   **Notes for the AI:** B: remove `Selection Bias` from `decision_markers` in the record (store API), with a CC line; in `dataset.py` drop "Exempt outstanding schools, inspected before 2020 only on risk concerns, are left out." from `fit_reason` (it stays in `row` and `changes`) and end the "Selection" bullet of the notes with "No marker: no shipped row is selected by the risk assessment." C: write the chosen ground with its count into `fit_reason` and the "Selection" bullet, and record it in the CC line.

   **Andrej (2026-12-12, change):** Option B: Remove the marker.

   **Resolved (2026-12-12, Andrej):** B: `Selection Bias` removed from `decision_markers` (markers: `Outdated`);
   `fit_reason` no longer names the dropped exempt rows, and the "Selection" bullet of the notes ends "No marker: no
   shipped row is selected by the risk assessment." (its "The fit stays direct" removed with issue 9).

   [^r2-sel]: selection.md, "Selection bias" and "No marker when": no marker when the selection is how the label comes to exist.
   [^r2-edu]: ed_uti_urine_culture_prediction (Lennart, 2026-12-01): "the culture selection is how the label exists".

11. **Read-later `total_pupils` and `idaci_quintile`: keep with a note, or take each school's value from an earlier file?**

   * **Problem:**
     - In the files of 2019/20 on, which hold every test row, the two columns are the school's snapshot at the file's year end, up to a year after the visit, and they change: one September 2021 inspection carries another pupil count in 71 of 76 cases and another quintile in 6 of 76 between the October 2021 and October 2022 files (column auditor).
     - Taking each school's value from the newest earlier file read scores 0.0017 of ROC AUC below the shipped columns, within the noise of about 0.002, and keeps a value on 71-74% of the test rows (mediator).
     - No curator decided the two columns; the record tags them only as `Features: Read Later`[^r2-leak10].
   * **Background:**
     - In the 2015-2019 file the two values are per inspection and stay; only the rows of the later files (20,729 rows) change under a lag.
     - The mechanism that would make them a leak is parents leaving a school after a poor report.
     - Under A the fit stays direct: a potential leak kept on purpose is named, not a gap of the fit[^r2-use8b].
   * **Effect on the task:** two real inputs (school size and deprivation) hold values from after the visit on every test row; what the late timing adds is at most at the noise floor.
   * **Experiments:** the shipped frame, the nine declared windows, LightGBM 300 trees (mediator; noise floor from the task gamer, about 0.002 of the mean and up to 0.024 per window):

     | Variant | Test rows with a value | ROC AUC mean (min-max) | vs shipped | Windows below shipped | Log loss mean | vs shipped |
     |---|---|---|---|---|---|---|
     | as shipped (snapshot after the visit) | 100% | 0.6904 (0.644-0.738) | | | 0.4049 | |
     | the school's value in the previous year's file | 5.6% | 0.6866 (0.654-0.711) | -0.0038 | 6 of 9 | 0.3995 | -0.0054 |
     | the school's value in the newest earlier file read | 74% pupils, 71% quintile | 0.6887 (0.641-0.722) | -0.0017 | 5 of 9 | 0.4039 | -0.0009 |
     | blanked on the 2019/20+ rows | 0% | 0.6832 (0.653-0.714) | -0.0072 | 6 of 9 | 0.3996 | -0.0053 |
     | both columns dropped | 0% | 0.6823 (0.648-0.718) | -0.0080 | 6 of 9 | 0.4124 | +0.0075 |

     Change from the earlier file's value to the shipped one, on test rows that have an earlier value (mediator):

     | Earlier file | Column | Rows (Yes) | Share changed | Median change No / Yes | ROC AUC of a fall |
     |---|---|---|---|---|---|
     | previous year's | `total_pupils` (relative) | 1,011 (260) | 95% | 0.0% / -0.7% | 0.536 |
     | previous year's | `idaci_quintile` | 1,010 (259) | 7.5% | 0 / 0 | 0.491 |
     | newest earlier | `total_pupils` (relative) | 13,335 (1,653) | 98% | 0.0% / -1.6% | 0.550 |
     | newest earlier | `idaci_quintile` | 12,825 (1,625) | 23.5% | 0 / 0 | 0.479 |

     - The pupil count of a "Yes" school falls more, but the lag spans years before the visit, so a roll falling before the inspection (a legitimate risk signal) and one falling after it cannot be told apart; the column auditor's check on 1,107 selected inspections gave 0.557 and 0.591, with before and after inconclusive.
   * **Consistency:** where a curator kept a read-later field, the record measured masked against kept first: hotel_booking_demand `ADR` (Andrej, 2026-11-12, kept), house_sales (Lennart, 2026-10-21), fremtpl2 `BonusMalus` (Lennart, 2026-11-05, blanked where recorded after the row's claims).
   * **Panel:** the column auditor and the advocate recommended A before the measurement, the column auditor with B as the remedy if the rule is read strictly; the critic and the precedent checker asked for the masked-against-kept score first; the mediator ran it and recommends B, with A as the reasonable alternative.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, with a `Potential leak, kept on purpose:` note | data unchanged; a note (not written yet) gives the snapshot timing and the numbers above | no measurable leak; full coverage | the inputs hold values from after the visit, and the data shows the values changed |
     | B | Lag: the school's value in the newest earlier file read, missing where none (implemented) | 71-74% of test rows keep a value; ROC AUC 0.6887, log loss unchanged | every value from before the visit; no exception needed | about a quarter of test rows lose the two values |
     | C | Blank them on the 2019/20+ rows | ROC AUC 0.6832 | no late value at all | in effect drops both columns on every test row |
     | D | Join the Department for Education's January census by URN (number on roll as at the January before the visit) | a dated value for every school | the clean fix | a join of another source, as in issue 6's later version |

     D is a larger build (a second source by release date).

   * **Recommendation:** B: it meets the rule at no measurable cost and needs no exception, as fremtpl2 did after measuring; A is the reasonable alternative, since nothing measurable leaks. **Decision:** A, B, C or D?

   **Notes for the AI:** B: in `_clean`, for the rows of the 2019/20 and later files, replace `total_pupils` and `idaci_quintile` by the same URN's value in the newest earlier file read (the files in their order of years), missing where the school is in none; the 2015-2019 file's values stay. Rewrite the "Anomaly" bullet of the notes (the two values come from the newest earlier file, as known before the visit; the type and the other characteristics remain the year-end snapshot) and re-run `dataset check`, the probes and the split numbers. A: add to the notes "Potential leak, kept on purpose: `total_pupils` and `idaci_quintile` of the 2019/20+ files are the year-end snapshot, up to a year after the visit; lagging them to the newest earlier file scores 0.0017 of ROC AUC lower (5 of 9 windows), within noise." C: set both to missing on those rows. D: a richer version, in a PR of its own.

   **Andrej (2026-12-12, change):** Option B: Lag: the school's value in the newest earlier file read, missing where none.

   **Resolved (2026-12-12, Andrej):** B: in `_clean` the 20,729 rows of the 2019/20 and later files take
   `total_pupils` and `idaci_quintile` from the same URN's latest row in the newest earlier file read that has a
   value, missing where none; the 2015-2019 file's per-inspection values stay. Test-era rows with a value: 74.1%
   (pupils) and 71.3% (quintile). LightGBM (300 trees) on the nine windows: ROC AUC 0.6887 (0.641-0.722), log loss
   0.4039, as the mediator measured; task probe (5 of 9 splits) linear 0.741, LightGBM 0.711; leak probe best single
   feature `latest_visit_outcome` 0.678, no exact copies. The "Anomaly" bullet is rewritten; `Features: Read Later`
   stays for the type and other year-end characteristics. `dataset check`: 0 errors, 0 warnings.

   [^r2-leak10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point; out: attributes looked up after the outcome, unless the data shows they did not change.
   [^r2-use8b]: **USE-8** (Must): a potential leak kept on purpose does not by itself make a fit approximate; it is named in the notes and in `fit_reason` as kept.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: the horizon and split, issues 1-6 and the metric stand on recounts and reruns; issue 7 is reopened with the fit (issue 9, the label's dependence on the kind), issue 8 is reopened (issue 10, the panel recommends removing the marker), and one new issue is measured (11, the read-later pupil count and deprivation quintile); the cleaning maps and text fixes need no decision; the task gamer found no exploit above noise, and the blind reviewer would include the task with changes (the visit history recorded differently before 2019, the graded inspection as a risk-based choice). First round: ship after changes (mediator). Claim audit: 31 claims, 25 hold, 1 refuted (the exempt-school row
rule, fixed in issue 2), 2 wording fixes (applied), 3 untested. Blind review: would include with changes; main
concerns the 2017/18 change in what an ungraded "No" means (now in the notes) and the left-censored visit history
(documented). Task gamer: no exploit above noise (best +0.002); found the planned kind (issue 1) and the exempt rows
(issue 2). Debate: agreed on dropping the planned kind, the exempt rows as "No", the 2-month gap, `Outdated` as a note
and the text fixes; the fit stays direct. Panel reports number the builder's issues: their issue 1 is issue 4
here, their issue 5 is issue 6.

<details><summary>Mediator</summary>

**Mediator: `ofsted_school_inspection_outcomes` (2026-11-27)**

**Recommendation (judgment record)**

```text
Verdict: ship after changes.
Validity: USE-1 and USE-5 hold (BIT's and Ofsted's stage-1 targeting, "less than good" at the next inspection);
  USE-3 / LEAK-10 triggered by `planned_inspection_kind`, fixed (dropped: set by the decision the model serves);
  row selection by the visit's outcome on exempt-school inspections (LEAK-25 as amended), fixed (the 144 non-deemed
  visits kept as No, confirmed on the data below); SPLIT-10 triggered (measured selection by the outcome at the
  training edge), fixed (2-month gap beside the publication filter); LEAK-24 holds (newest window complete);
  USE-8: fit direct once the kind is dropped, `Selection Bias` kept with the exempt schools named.
Value: TP-2, a clear signal without the kind (LightGBM 0.715-0.725, best single feature 0.672-0.678, dummy 0.5);
  smallest class per test fold 186.
Quality: notes the data refutes corrected (pupil numbers, IDACI version, metric wording, 675 -> 676).
Weighed: target retired Sep 2024 (-), official source and documented use case (+), no performance data (-).
For the curator: the horizon sign-off (H), the target's end (issue 1), `Outdated` as a note, DfE data later.
```

**Changes to make now (no decision needed)**

The advocate and the critic agree on all three task changes, and each is the remedy a Must or a measured Should
calls for. They change features, rows and the split, so the review lists each as applied, with its evidence, and the
curator can reverse it.

1. **Drop `planned_inspection_kind`** (USE-3, LEAK-10, Must). The definition's own prediction point is "when
   Ofsted's risk assessment decides which schools to inspect and with which kind of inspection". Both documented actors
   (BIT's model, Ofsted's stage-1 model) act before the kind is chosen, and Ofsted sets the kind from the risk score.
   So the kind does not exist yet at the prediction point. USE-6 does not apply: it protects an estimate the model
   refines, not the action taken on the estimate. The advocate conceded. Effect: overall 0.812 -> 0.715 (LightGBM, 9
   windows). On the good and outstanding rows the kind alone scores 0.776, the model without it 0.680 and the model
   with it 0.843. In `dataset.py`:
   * remove it from `_feature_types` and drop it in `_clean` (it is still needed in step 4 for the row rule);
   * rewrite `use_case` (now "the kind of inspection each school is due is already set") and `known`;
   * reword the curation bullets;
   * add a `_decisions` entry with the AUCs above.
2. **Keep the 144 non-deemed exempt-school inspections as "No"** (LEAK-25 as amended, Must: rows are kept only by a
   rule that does not read the outcome). **Decisive check (mediator, on the raw files):**
   * all 144 have overall effectiveness 9 and an outstanding previous grade;
   * 94 have a later inspection, and for all 94 that inspection's "previous overall effectiveness" is still 1, from a
     graded inspection before the exempt visit, so the visit left the school outstanding;
   * the control confirms the field: for 411 of 411 deemed exempt visits with a later row, that row's previous
     inspection is the deemed visit.

   So the No reading is confirmed, and dropping all 851 rows is not needed. In `_clean` step 4, keep
   `planned == "inspection of an exempt outstanding school"` rows that are not graded (95 of them have an empty
   ungraded outcome, so the `ungraded_outcome.notna()` condition must not apply to them). The result: 40,651 rows,
   7,022 Yes (17.3%), and an exempt Yes rate of 27.3% instead of 32.8%. All of these rows are before 2020/21, so
   only the training sides change.
3. **Add a 2-month gap beside the publication filter** (SPLIT-10, Should, amended: "a gap is set where a measurement
   shows ... a selection by the outcome at the release end"). Following the default needs no exception. Consistent
   with brazilian_ecommerce.
   * The measurement: the filter keeps 0-10.3% Yes in the last two months against 7.0-16.2% for all rows of those
     months (precedent checker).
   * The cost: AUC 0.8106 -> 0.8085 (noise) and log loss 0.3175 -> 0.3172. The mean prediction moves 0.107 -> 0.118
     (observed 0.128), and about 119 rows a window are dropped (advocate).
   * In the code: `TemporalSplits(window=4, unit="months", gap=2, cutoffs=TERM_STARTS)` and
     `Temporal(..., gap=2, gap_unit="months")`, keeping the `published < start` filter. Check that the training sizes
     match the advocate's run (mean 28,890).
   * Rewrite the `splits_comment` ("so no gap is declared"), and recompute the training fractions (floor 55.6%
     before the change).
4. **Text fixes** (P7, MET-1, USE-8):
   * `fit_reason`: delete "Ofsted's own choice of whom to inspect selects the rows, as it does in use". Name the exempt
     outstanding schools (inspected before 2020 only on risk concerns) as the selected rows behind `Selection Bias`, and
     keep the named gap of the missing performance data.
   * Update the "Selection" bullet and the record's collection-facts line the same way (851 rows, 27% Yes).
   * Target bullet: the conversion practice changed in 2017/18 (35% -> 1-2% converted). From then on, "(Concerns) - S5
     Next" is labelled No (at least 1,585 rows), with the grade in a later row.
   * Pupil numbers: per inspection in the 2015-2019 file (2,732 of 3,171 repeat schools differ), as at the file's date
     afterwards. Fix it in the notes and in the record's collection facts (`Features: Read Later` still holds for the
     later files).
   * IDACI: state the version per period after checking each file's notes (the shares change between files, which
     fits IDACI 2019 in the later files).
   * Metric reason: BIT's 65% and 87% are capture (the share of RI or inadequate schools in the top 10% and 20%), not
     precision.
   * 675 -> 676 deemed monitoring visits. The "144 ... neither a grade nor an outcome" clause goes (they are now
     kept).
   * New local authorities (North and West Northamptonshire, Cumberland, Westmorland and Furness) appear only in the
     test years (71, 215 and 191 rows): add a note.
   * The builder's issue 2 counts: 19,151 not converted, 2,049 converted; graded-only 21,356 rows at 32.9%.

Then run `dataset check`, the leak and task probes, and the split numbers again.

**Issues for the curator, ranked**

1. **H. Horizon sign-off (P4; SPLIT-12, Should, needs a sign-off):** nine school terms 2021/22-2023/24, refit before
   each, publication filter plus the new 2-month gap. Our proposal: Ofsted publishes no cadence. Alternatives: three
   academic years (4,383-6,957 test rows, 3 splits). Everyone recommends terms. The split auditor notes that the first
   three windows follow the COVID-19 pause (drift, honest). Sign off the windows and the fallback `roc_auc` (BIT gives
   two k values, so no single one is fixed; MET-7).
2. **Issue 1: the target ends July 2024 (P3; SEL-18, Should; USE-5).** Ship 2015-2024 (A), or add 2024/25 with
   "any key judgement 3 or 4" (B: 99.56% agreement, but a label Ofsted never gave in the newest windows), or retire
   (C). All agents recommend A, as on protein_model_quality_rf_pcp. It is raised because you asked.
3. **`Outdated` as a note (SEL-18):** both sides and the precedent checker recommend adding it (verdict unchanged,
   as on protein_model_quality_rf_pcp and 2_month_survival_rate_prediction). It is a marker field, so it is yours to
   set.
4. **Issue 5: DfE performance data (P3, weigh):** ship without it now (A, all agree); joining attainment and
   attendance by URN is an optional richer version later.

Settled and not raised: non-converted short inspections as No (builder issue 2, A; consistent with
fraud_detection_in_electricity_and_gas_consumption_1m); fit `direct` (the critic tied `approximate` to keeping the
kind and withdrew the performance-data argument; USE-8 lists missing inputs as no stand-in).

**Agreed facts**

* No feature comes from the inspection itself. There are 0.0% exact copies across the split, no test row is linked
  to another test row of its window, and row order and number format carry nothing (0.548).
* Task gamer: best exploit +0.002 (noise ±0.002): counts of inspections on the same date or in the same LA, over
  train and test. That is a transductive test statistic (LEAK-30 family), new but within noise: no issue. The
  school's later record links only to rows of later splits: no exploit. Its structural finding on the kind is
  item 1 above. Its exempt-row finding is item 2 (it counted 49; the 2019/20 file adds 95).
* Memorising schools does not pay: random 0.837, grouped 0.835, shipped windows 0.811.
* The Yes rate falls 25% -> 10% (2015/16 -> 2023/24): a real decline, not truncation (8-16 late graded reports a
  year after the October files).
* Training only from 2018 does not help (0.8071 against 0.8118): the old practice does not mislead a model.
* The left-censored visit history (2% present in 2015/16, 71-78% in the test years) is documented, and the date
  places it.

**Consistency with precedent**

* Followed: brazilian_ecommerce (filter and gap, now matched); fraud_detection_..._1m (row rule blind to the label);
  tunisian_fraud_detection_challenge (history features from earlier published reports; `Selection Bias` set for
  risk-selected rows); taiwanese_bankruptcy_prediction (no single k, fallback metric); protein_model_quality_rf_pcp
  (`Outdated` kept as a note, pending item 3).
* Departure from the precedent checker's reading: it judged keeping the kind consistent with brazilian_ecommerce's
  promised date (USE-6). The fact that sets this case apart: the kind is chosen by the risk assessment the model
  stands for. The promised date is an input to a task that does not choose it. 2_month_survival_rate_prediction (a
  comparator's estimate out) is the closer precedent.
* `Selection Bias` stays on the tunisian side, not lending_club's. What sets it apart is the 851 exempt-school
  inspections that reached the data only through the risk assessment.

</details>

<details><summary>Claim audit</summary>

**Claim audit: `ofsted_school_inspection_outcomes`**

Tests ran on the definition's own `_load_raw` / `_clean` / `_make_splits` over the six shipped files (46,254 raw rows),
plus the August 2022-2024 files, the 2024/25 file, the 31 Oct 2026 latest-inspections snapshot, the 2015-2019 workbook
cover sheet and the BIT page.

**Verdict**

31 claims: 25 hold, 1 refuted (row rule for exempt-school inspections), 2 hold with a wording fix, 3 untested. The
builder report's issue 2 numbers are wrong too. The verifier checklist marks two rows pass that this refutes.

**Refuted and fix-worthy, ranked**

1. **Exempt-school inspections are kept only when the inspectors converted them (P4, LEAK-37 / USE-8; claims 11, 13, 24).**
   Every one of the 707 kept "inspection of an exempt outstanding school" rows has event type "Schools - S8 deemed S5":
   an ungraded visit turned into a graded one during the visit. The 144 left out ("neither grade nor outcome": 73
   Exempt School Inspection + 71 Outstanding Primary School Inspection) are exactly the ones that were *not* deemed
   graded. So for this kind, row selection depends on what the inspectors found: the reason the notes give for dropping
   the 676 deemed monitoring visits ("the deeming follows what they found") and for counting non-converted short
   inspections as No. Effect: the kind's Yes rate is 33% (232/707); with the 144 counted as No it would be 27.3%
   (232/851). All these rows are before Sept 2020, so training side only; the test windows are not touched.
   Mildest fix: keep the 144 as "No" (the school stays outstanding, as for a short inspection that did not convert),
   with a note line; or drop all 851 exempt rows. The note in claim 24 should say the 707 are all deemed-graded visits.
2. **Builder report, issue 2: the counts are wrong.** It says 20,047 short inspections did not convert and 1,153
   converted, and graded-only would be 20,460 rows at 34.3% Yes. Measured: 19,151 did not convert, 2,049 converted
   (event type grouping, 1:1 with "graded"); graded-only = 21,356 rows, 32.9% Yes (19,307 rows, 30.4%, without the
   converted short inspections). The 21,200 total in the definition holds. Fix the issue text before it reaches the review.
3. **Metric reason misstates BIT (MET-1; claim 30).** The definition says BIT reports "the share of RI and inadequate
   schools among the 10% and the 20% riskiest (65% and 87%)" (precision). The page says "65 per cent of 'requires
   improvement' and 'inadequate' schools were within the 10 per cent" flagged, and 87% in the top 20%: capture
   (recall at k). The fallback itself holds: two k, no metric named. Fix the wording.
4. **Deemed monitoring visits: 676, not 675 (claim 11).** Same count by `Overall effectiveness` and by event type.
   Cosmetic.

**Claim table**

| # | Claim (source) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 1-2,8 | question, use case, fit direct (task_summary) | BIT page re-read | holds | target RI/inadequate, targeting use | USE-1, USE-8 |
| 3,11 | rows: 40,507 routine, 21,200 short; 5,602 visits left out; 144 exempt; 1 no type (comments) | recount from raw | holds, 675 -> 676 deemed | 40,507 + 5,602 + 144 + 1 = 46,254 | - |
| 4,12 | target rule; 7,022 Yes 17.3%; 25% 2015/16 -> 10% 2023/24 | recount | holds | 7,022 / 40,507; 24.9% -> 10.1%; non-converted outcomes all "remains"/"improving" variants (19,151) | - |
| 13 | converted short inspections keep the kind, take the grade; non-converted counted No so good schools are not selected by findings | event grouping crosstab | holds for short inspections; **refuted in spirit for exempt inspections** (finding 1) | 2,049 conversion rows all graded, 19,151 non-converted all ungraded; exempt: 707 deemed kept, 144 not deemed dropped | LEAK-37 |
| 14 | OE removed Sep 2024; 2024/25 file has no OE; 99.6% of 11,711 EIF graded inspections agree with "any key judgement 3/4" | columns; crosstab | holds | Aug 2025 file: 58 cols, no OE, four key judgements present; 11,711, 99.56% (50+1 disagree), QoE alone 98.9% | USE-5 |
| 9 | six files, 46,254 rows; files split by inspection start year | start/pub ranges per file | holds | each file covers one span of start dates, no gap or overlap; inspection number unique | - |
| 16 | Oct files hold late reports; 2021/22 4,640 vs 3,820; inadequate median lag 70-82 d vs 44-55 | Aug vs Oct files | holds | Aug/Oct: 3,820/4,640, 6,314/7,270, 6,264/6,955; inadequate 81.5/82/70.5 d, others 55/55/43 d | LEAK-24 |
| builder | only 8-16 graded inspections/yr published after the Oct file | Oct 2026 latest snapshot | holds | 12 / 16 / 8 for 2021/22-2023/24 | LEAK-24 |
| 17,18 | same-inspection fields and ids dropped | read `_clean`, KEPT list | holds | only RENAME fields kept; grouping, sub-judgements, end/pub date, ids gone (pub date dropped in `_make_splits`) | LEAK-1 |
| 20 | history present 2% / 32% / 71-78% / 44% overall; only reports published before start | recount; window check | holds | 2.0%, 31.8%, 70.9-77.7%, 43.9%; latest visit published inside its test window for 9 of 18,005 test rows | LEAK-10 |
| 21 | days_since_previous missing 1.7%; years_since_opened present 44% | recount | holds | 1.71%, 44.2%; no open date after the inspection start (no hidden re-registration signal) | - |
| 22 | code 0 in 6 previous early-years values; one exact duplicate | recount | holds | 6 raw (3 in kept rows); 1 duplicate | CLEAN-12 |
| 24 | exempt outstanding schools only on concerns, 707 rows, 33% Yes | event grouping | holds as counted, incomplete (finding 1) | 707, 32.8% Yes, all deemed graded | USE-8 |
| 26 | 9 term windows, test 1,376-2,702 rows, 9.3-17.5% Yes, train 55.6-92.7%, train only published reports | rebuilt splits | holds | exact match; no training row published at or after its window start; min positives per test fold 186 | SPLIT-12/15 |
| 29 | Target: Varying Delay, median 40-44 d, p90 up to 90 | lag on kept rows | holds | median 41 (Yes 44), p90 71 overall, 89 in 2021/22 | - |
| 30 | metric fallback roc_auc; BIT two k | BIT page | holds, wording wrong (finding 3) | page names no metric; capture 65%/87% | MET-1, MET-7 |
| 31 | OGL v3.0 from the workbook cover sheet | read cover sheet | holds (version implied) | cover: "Open Government Licence", generic nationalarchives link, Crown copyright 2020; v3 is the current OGL | PROV-8 |
| 27 | check 0 errors, 1 info duplicate | probe outputs | holds | builder probe logs | - |
| 19,23 | MAT/sponsor, ages, constituency recorded part of the time; snapshot characteristics | - | untested | read only from notes; column auditor's ground | LEAK-10 |
| 25,28 | performance data not in files; screening block | - | untested (no claim to refute on the data) | - | - |
| 5 | planned kind known before the visit | event grouping | holds for short/graded kinds; for "exempt" the kept rows are defined by the visit's outcome (finding 1) | as above | USE-6 |

Metric computability (MET-2): binary target, no scoring columns, every test fold holds both classes (186-445
positives); the task probe scored `roc_auc` on 5 of 9 splits without error. Holds.

**Verifier stand-in: checklist items marked pass without (enough) evidence**

* **"Spans set by outcome: pass"** and **"Notes match code: pass"**: contradicted by finding 1 (exempt rows kept only
  when deemed graded; the notes give the opposite rule for deemed monitoring visits).
* **"Licence and citation: pass, OGL v3"**: the cover names OGL without a version; fine, but the evidence says v3.
* **"Uniqueness: pass"** rests on a record grep only; acceptable for this stage.
* Every other pass row has evidence I could reproduce (counts, probes, lags, files).

</details>

<details><summary>Column audit</summary>

**Column audit: `ofsted_school_inspection_outcomes` (2026-11-27)**

Prediction point (first `curation_comments` bullet): before the inspection, when Ofsted's risk assessment decides
which schools to inspect and with which kind of inspection. Frame audited: `_clean` output, 40,507 rows, 27 features
(29 columns less the target and `publication_date`, which `_make_splits` drops).

**Verdict: no feature leaks; every feature is held by Ofsted before the visit. Two findings change rows or notes, not
columns: the exempt-school rows are kept only when the visit was deemed graded (selected by what the inspectors found),
and a note on pupil numbers is contradicted by the data.**

**Files of the release**

The warehouse holds every file the builder lists. `_load_raw` reads six; each file left out has a reason in the notes
(subsets, snapshots, other framework, no overall grade). The Oct 2020 and Oct 2021 files are 2020/21 and 2021/22
year-to-date files (their first rows are from those years), so they are covered by the files read. Nothing left out
without a reason.

**Column table**

| Column | Meaning | Known before the visit? | Dtype and cleaning | Verdict |
|---|---|---|---|---|
| `inspection_start_date` | first day of the visit | yes, Ofsted sets it | datetime | fine |
| `planned_inspection_kind` | inspection type mapped to its planned kind (graded, RI reinspection 1/2/3+, SM/SWK reinspection, first academy, exempt school, ungraded short) | yes: set by the last grade and Ofsted's rules, Ofsted's own decision (an input the actor holds, USE-6); converted short inspections keep the planned kind (checked: every "Section 8 conversion" row maps to the ungraded kind, none to "graded inspection") | categorical | fine (the curator's issue 3 is about the use case, not timing); see problem 1 for the exempt rows |
| `ofsted_phase` | primary, secondary, special, nursery, PRU | yes | categorical (dtype probe `ordinal_like`: phases are no scale) | fine |
| `type_of_education` | school type (community, academy converter, sponsor led, ...) | yes; snapshot of the file, but only 87 of 23,959 schools change type across files (a conversion gives a new URN) | categorical | fine |
| `admissions_policy` | selective, non-selective, comprehensive, ... | yes | categorical; "Unknown" (906) and "Not collected" (19) are proxy missing kept as categories, as the notes say | fine (note) |
| `sixth_form` | has / does not have / not applicable | yes | categorical; "Not recorded" (5) | fine |
| `designated_religious_character` | legal religious character | yes | categorical; 9.5% missing (mostly academies) | fine |
| `religious_ethos` | ethos | yes | categorical; 10.6% missing, 4,254 of the 4,280 missing rows are academies or free schools (3,159 sponsor-led); within academies and free schools missing 25.6% Yes against 16.3% present: tracks the sponsor-led type (28.9% Yes overall), not the outcome | fine |
| `faith_grouping` | faith / non-faith | yes | categorical | fine |
| `ofsted_region`, `region` | Ofsted region, government region | yes | categorical | fine |
| `local_authority` | LA the school is in, as at the file's date | yes; read later at the file date, but a school's LA changes only by reorganisation (422 schools across files) | categorical; new names appear only in the test years: North and West Northamptonshire from 2021/22, Cumberland and Westmorland and Furness from 2022/23 ("Northamptonshire" stops) | fine (note, problem 4) |
| `idaci_quintile` | income deprivation of the pupils' home areas, quintile | yes | numeric 1-5 (ordered, fine); 2.3% missing; varies between a school's inspections within the 2015-2019 file (448 school-file pairs), and the quintile shares differ by file (Oct 2022 file 16/18/20/22/24%, Oct 2024 file 19/20/20/20/21%): likely IDACI 2015 then 2019 | fine (note, problem 4) |
| `total_pupils` | number on roll | yes, with a lag (see problem 2) | numeric; 0.03% missing | fine; note wrong |
| `years_since_school_opened` | start date less the opening date | yes | numeric; 55.8% missing (open date recorded mostly for academies and new schools); none negative | fine |
| `previous_overall_effectiveness` | grade of the previous graded inspection | yes: Ofsted holds its own grade; only 4 of 39,959 previous reports were published on or after this start, and the shortest gap is 196 days | ordinal Inadequate < RI < Good < Outstanding, codes 8/9 missing | fine |
| `previous_leadership_and_management` | previous L&M grade | yes | ordinal, same order; agrees with the overall grade as expected | fine |
| `previous_early_years_provision` | previous EY grade | yes | ordinal; 61.7% missing (does not apply); code 0 read as missing | fine |
| `previous_sixth_form_provision` | previous sixth form / 16-19 grade | yes | ordinal; 93.6% missing (does not apply) | fine |
| `previous_safeguarding_effective` | previous safeguarding Yes/No | yes | categorical; missing 100% in 2015/16 falling to 59% in 2023/24 (judged only since 2015: recency, not outcome) | fine |
| `previous_category_of_concern` | SM, SWK or none | yes | categorical; missing filled "None"; SM/SWK only with a previous Inadequate, consistent | fine |
| `previous_inspection_same_school` | previous inspection under this URN or a predecessor | yes | categorical | fine |
| `school_type_at_previous_inspection` | type at the previous inspection | yes | categorical | fine |
| `days_since_previous_inspection` | start less previous start | yes | numeric, 196 to 6,384 days, none <= 0 | fine |
| `latest_visit_kind` | kind of the latest visit with a report published before the start | yes (published before; Ofsted knows its own outcomes even earlier) | categorical; missing 98% in 2015/16 to 22-30% in 2021/22-2023/24 (the files begin in September 2015; documented) | fine |
| `latest_visit_outcome` | grade or ungraded outcome of that visit | yes | categorical, 20 values (dtype probe `ordinal_like`: mixed texts, rightly categorical) | fine |
| `days_since_latest_visit` | start less that visit's start | yes | numeric, 49 to 2,997, none <= 0 | fine |

**Problems, ranked**

**1. Exempt-school inspections are kept only when the visit was deemed graded (selection by the visit's findings)**

* Evidence: all 707 rows of the kind "inspection of an exempt outstanding school" are, in the raw files, inspection
  type grouping "Section 8 deemed section 5" (event "Schools - S8 deemed S5"): a section 8 visit the inspectors turned
  into a graded inspection on what they found. The 144 exempt visits that were not deemed (73 "Exempt School
  Inspection", 71 "Outstanding Primary School Inspection"; overall effectiveness 9, the ungraded-outcome field 9 or
  empty) are the rows the notes drop for "neither a grade nor an outcome".
* This is the selection the notes reject for short inspections ("without the non-converted short inspections as No,
  the good schools in the data would be those whose visit found concerns"). Kept exempt rows: 32.8% Yes; with the 144
  as No, 27.3%. All are before 2020/21, so training sides only.
* Remedy (mildest first): A, read the 144 as No (the school stays outstanding), if the codebook or a sample of
  reports confirms a non-deemed exempt visit leaves the grade; B, drop the exempt kind (707 rows) if it cannot be
  confirmed; C, keep as is with a note. Recommendation: A after checking 5-10 reports; else B. A question for the
  curator.

**2. The note on pupil numbers is contradicted by the data**

* Notes ("Anomaly (Features: Read Later)"): "In the 2015-2019 file the pupil numbers are from the January 2019 census
  for all four years". Measured: within that file, 2,732 of the 3,171 schools inspected more than once have different
  pupil numbers on different inspections, so the numbers are per inspection there. In the later files every school has
  one value per file (0 of 293, 22, 75, 82, 54 schools with repeat rows differ): a year-end snapshot, months after
  the inspection.
* No leak shown: a roll changes little within a year. Remedy: correct the bullet (per inspection in 2015-2019, as at the file's date
  afterwards); the IDACI quintile behaves the same way. `Features: Read Later` still holds for the later files.

**3. The meaning of a short-inspection "No" changed in 2017/18 (target, through the planned kind)**

* Evidence (2015-2019 file, short inspections of good schools): converted 35% in 2015/16, 29% in 2016/17, 8% in
  2017/18, 1% in 2018/19 and 1-2% in every later year. From 2017/18 a visit with concerns ends "School remains Good
  (Concerns) - S5 Next", labelled No here, and the school's grade comes in a later graded row; before, it converted and
  the same row took the grade. Yes rate of the ungraded kind: 16.4%, 16.8%, 4.1%, 0.8%, then 0.8-1.8%.
* All test windows are under the later practice; the training sides carry 7,165 ungraded rows of 2015/16-2016/17
  under the earlier one. The start date lets a model place them, and `latest_visit_outcome` "(Concerns) - S5 Next"
  marks the follow-up (39.8% Yes). Remedy: a sentence in the target bullet stating the change; no row change.

**4. Area and deprivation codes that change with the file (cleaning notes)**

* `local_authority`: names from the file's snapshot; North and West Northamptonshire (2021/22 on) and Cumberland and
  Westmorland and Furness (2022/23 on) exist only in test years, so a model has no training rows for them in the
  windows that first meet them (71 rows in 2021/22, 215 in 2022/23, 191 in 2023/24). Regions carry the area. Remedy: a note, or map to the
  pre-2021 authority; no leak.
* `idaci_quintile`: the notes say IDACI 2015; the quintile shares change between files (see the table), consistent
  with IDACI 2019 in later files. Remedy: verify against the files' notes and state the version per period.

**Not findings**

* No feature comes from the inspection itself: the same-inspection judgements, category, safeguarding, ungraded
  outcome, conversion flag, groupings, end and publication dates are all dropped.
* Proxy-missing categories kept on purpose ("Unknown", "Not collected", "Not recorded"): stated in the notes; together
  under 2.4% of rows.

</details>

<details><summary>Split audit</summary>

**Split auditor: `ofsted_school_inspection_outcomes` (2026-11-27)**

**Verdict: right with notes.** The nine term windows with the publication-date cut fit the use case: Ofsted ranks
schools it already knows before it inspects them. No label of a test inspection reaches another test row, and the
newest window is complete. The notes: the first three windows look like no year in training (much longer since the
previous inspection, a far lower Yes rate), a small number of late inadequate reports is missing from the newest
window, and the horizon is our assumption. Measurements below are from the definition's own `_clean` and
`_make_splits`.

**Tree walk (SPLIT-36)**

Dated event log → the use case meets later inspections → an order is recorded (inspection start date, and the
publication date of every report) → 9 windows of one term fit → not small (40,507 rows), so `ORDER.small` is no →
**L-ORDER.windows**. This is the leaf the definition names (`split_leaf`) and the split it ships. The regime is a
known entity: 64-83% of each window's test schools have an earlier inspection in training, and their previous grade
is an input Ofsted holds before the visit (USE-10, SPLIT-13).

**Checks**

| Check | Result | Rule |
|---|---|---|
| Floor | train 55.6% (Sep 2021) to 92.7% (May 2024); no window under 50% | SPLIT-14 |
| Test size | 1,376-2,702 rows a window, 128-295 Yes | SPLIT-14 |
| Count | 9 against the IID target of 9 | SPLIT-15 |
| Newest window included, no model score used | yes; cutoffs are calendar terms | SPLIT-15 |
| Publication dates | none missing, none before the start date, so the cut drops no row for good | SPLIT-10 |
| Same school twice in one test window | 0 in every window | LEAK-42 |
| Test rows whose latest visit was published inside the window | 0.0-0.3% | USE-3 |
| Newest period complete | May-Jul 2024: 1,882 rows, 9.9% Yes; May-Jul 2023: 2,040 rows, 10.0% Yes | LEAK-24 |
| Time column = prediction moment | start date; every history feature uses reports published before it | USE-3 |
| Forecast-type input issued ahead | none | SPLIT-10 |

**Findings, ranked**

**1. (P4, note) The publication cut works, and skipping it would cost little**

* Each window drops 686-1,474 training rows that were inspected before the term but published after it starts. The
  dropped rows are 11.5-19.2% Yes. The kept rows of the same four months are 1.4-16.9% Yes. So the cut does what
  SPLIT-10 asks: without it, training would hold mainly the slow reports, which are more often inadequate.
* Lags by outcome confirm the reason. Under EIF the median days from visit to publication are 70-83 for grade 4
  against 43-57 for the others, and the p90 is 115-130 days for grade 4 against 66-98 for the others.
* LightGBM, mean ROC AUC over the 9 windows: 0.8106 with the cut and 0.8173 without it. The cut is worth keeping, and
  no extra gap is needed on top of it.

**2. (P4, note) The newest window misses a few late inadequate reports**

* The October file closes each year: the newest July inspection is 23 July 2024, and the Oct 2024 file holds reports
  published until 24 Oct 2024. No later file carries 2023/24 inspections (checked: the 2024/25 files start in
  September 2024).
* An estimate from the 2015-2019 file, which was read up to January 2020: 0.2-0.65% of May-July inspections were
  published after 31 October, and 50-90% of those were Yes. In the newest window that is about 4-12 of 1,882 rows,
  mostly Yes, against about 187 Yes. EIF lags are longer, so the true number is probably at the top of that range.
* The builder's count from the latest-inspections snapshot (8-16 graded reports a year published after the October
  file) agrees in size.
* The Yes rate shows no drop: 9.9% in May-Jul 2024 against 10.0% in 2023. Remedy: none, beyond a sentence in the
  notes (LEAK-24).

**3. (P4, note) Test windows sit after the COVID-19 gap and look unlike training**

* No routine inspections took place from 18 March 2020 until May 2021. Then 69 rows in May-Jul 2021 (1.4% Yes), and
  full inspections resumed in September 2021.
* Every test window comes after the gap. The median `days_since_previous_inspection` is 2,178-3,437 days in the test
  windows against 1,491-1,735 in their training sides. Formerly exempt outstanding schools are back in rotation, and
  the backlog adds to the wait (`dataset windows` PSI 1.3-2.8 on this column).
* The Yes rate is 9.3-17.5% in test against 17.8-21.3% in training.
* A model deployed in 2021-24 faced exactly this drift, so it belongs in the task. It does mean, though, that all nine
  windows test one post-COVID regime.
* SPLIT-15 prefers windows spread over the history. Only one pre-COVID term stays above the floor: Jan-Apr 2020
  (EIF, 1,232 rows, 22.3% Yes, train 51.3%; it ends early, on 18 March). Sep-Dec 2019 would train on 47.8% and so
  needs the curator's exception. That window is option D below.
* The scores show little sign that the windows reward memorising schools. Random 9-fold gives 0.837, folds grouped by
  school give 0.835, and the temporal windows give 0.811.

**4. (P3, note) The horizon is our assumption**

* The source states no cadence for Ofsted's risk assessment. The builder found none, and I did not find one either.
  The term length and the refit before each term are our proposal, and the curator signs them off (SPLIT-12).

**Horizon**

**Verdict:** the term windows are right. The horizon is our assumption, since the source states no cadence.

* **Length:** one school term (4 calendar months from 1 Sep, 1 Jan and 1 May). Schools plan and Ofsted schedules
  within the term, and a refit before each term is a plausible cadence. All of this is our assumption.
* **Gap:** none declared. Each training side keeps only the reports published before the window starts, which
  covers the label delay of 43-83 median days (p90 up to 130 for inadequate) exactly. Ignoring the cut raises the mean
  AUC by 0.007.
* **Time frame:** 2021/22-2023/24. The windows end in July 2024 because the overall grade was retired in September
  2024. They start in September 2021 because earlier windows would test on the 69 inspections during COVID-19 or train
  below 50%.

| | Option | Windows | Test size | Train share | Covers | Con |
|---|---|---|---|---|---|---|
| A | 9 terms, publication cut (implemented) | 9 | 1,376-2,702 | 55.6-92.7% | 2021/22-2023/24 | post-COVID only |
| B | 3 academic years | 3 | 4,383-6,957 | 55.6, 64.5, 81.3% | same | 3 of 9 target splits |
| C | 9 newest two-month windows | 9 | 489-1,551 (July windows hold 3 weeks of term) | 71.9-96.7% | Mar 2023-Jul 2024 only | 1.5 years; uneven windows |
| D | A, with Jan-Apr 2020 in place of one 2021/22 term | 9 | 1,232-2,702 | 51.3-92.7% | adds a pre-COVID EIF term | window cut short by the 18 March 2020 closure |

**Recommendation:** A. Offer D only if the curator wants a pre-COVID term among the test windows; Sep-Dec 2019 would
need the exception under 50% (47.8%). **Decision:** sign off A, or choose D?

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: `ofsted_school_inspection_outcomes` (2026-11-27)**

Role: an Ofsted risk-assessment analyst who decides, before each round of scheduling, which schools to inspect and
whether a good school gets a graded or an ungraded inspection.

**Verdict**

* **Fit: approximate as shipped, direct without `planned_inspection_kind`** (USE-8). Ofsted's own risk assessment
  (gov.uk "Risk assessment methodology for good state-funded schools", last updated 14 July 2023, withdrawn
  10 November 2025) exists to set the planned kind: "Schools at greater risk of decline are more likely to receive a
  graded inspection." The kind is the output of the decision this model serves, not an input I hold when I make it.
* **Metric: partly.** ROC AUC ranks every school, which is what I do; I act on a capacity cut (BIT's top 10% / 20%),
  and two k values fix no single one (MET-7), so the fallback stands (MET-8). Gaps below.

**The decisive fact**

Ofsted's stage-1 model (supervised machine learning, decision trees) estimates the chance that a **good** school falls
to "less than good" at its next inspection, from contextual data, progress and attainment, the workforce census,
qualifying complaints and Parent View. Senior HMIs then "decide the most appropriate inspection type". So the decision
is graded vs ungraded for good (and, from 2020, outstanding) schools; reinspections of RI and inadequate schools are
statutory and nobody ranks them for risk.

Measured on the shipped splits (LightGBM, 9 windows, mean):

| Rows scored | Features | ROC AUC | share of Yes caught in top 10% | top 20% |
|---|---|---|---|---|
| all test rows | all | 0.812 | 0.293 | 0.498 |
| all test rows | without the kind | 0.715 | 0.278 | 0.457 |
| risk-assessment population (previous grade good/outstanding, kind graded or ungraded; 30,346 rows, 12.1% Yes) | all | 0.843 | 0.367 | 0.625 |
| same | without the kind | 0.680 | 0.284 | 0.425 |
| same | the kind alone (graded = 1) | 0.776 | | |

In that population the kind splits 27.4% Yes (graded, 9,146 rows) from 5.4% Yes (ungraded, 21,200). On the very rows
where I make the decision, the kind alone beats the full model without it (0.776 vs 0.680): the model would be scored
largely on reading back my own verdict. BIT reported 65% caught in the top 10% and 87% in the top 20% with
performance data we do not ship; without the kind we catch 28% and 43%.

**My questions as the actor**

1. **Inputs I would have / not have.** I have the school's characteristics, its previous grades and dates, and its
   visits since. I do **not** have the planned kind when I rank: it is what I decide (issue 3). I always have
   attainment and progress, the workforce census, complaints and Parent View (issue 5); without them the task is a
   weaker version of mine, still a real one. Characteristics read later (the January 2019 census for 2015-2019) are a
   small anomaly, not a gap I would notice.
2. **Target.** Ofsted's own model target is "less than good at the next inspection", the same as "RI or inadequate".
   A probability is what I want: I rank and a senior HMI reviews. A non-converted short inspection is a correct No
   ("remains good"). "(Concerns) - S5 Next" is the one awkward case: the inspector found concerns but no grade was
   given; at least 1,585 such visits (good 1,334, outstanding 251, counted where they are a later row's latest visit)
   are labelled No. The follow-up graded inspection is its own row and carries the concerns as history, so I accept
   option A of issue 2; a "No" I would have wanted flagged is a known label softness, not a wrong label.
3. **Rows and test.** One row is one inspection decision; term windows trained on published reports match how I
   would refit (issue H, A). The rows with a statutory kind (RI reinspection 6,274, serious weaknesses and special
   measures 318, new academies 1,749) are not my ranking decision, but their scheduling is fixed anyway and they do
   no harm to the ranking if kept.
4. **Would I use it?** Without the kind, as a stage-1 screen: yes, it is the same shape as Ofsted's model, weaker for
   missing performance data. With the kind: no, it tells me what I already decided.
5. **Metric.** I would pick a model by how many weak schools it puts in the slots I can fill. ROC AUC tracks that here
   (the ordering of the two feature sets is the same on capture at 10% and 20%), so the fallback is acceptable
   (MET-8, MET-9 give no reason for average precision). If the curator wants one capacity number, BIT's 20% is the
   one closer to the share of good schools sent to graded inspections (9,146 of 30,346 = 30%), but MET-7 forbids
   choosing a k the source did not fix.

**The target ending July 2024 (issue 1)**

The single-word grade went in September 2024 and report cards came in November 2025, but my decision did not go
away: Ofsted still schedules inspections and still runs a risk assessment (the methodology page now points to the
school inspection toolkit). What changed is the label. The 2015-2024 task is a complete historical record of a
decision that still exists in a new form; I would ship it (A). Option B's derived label ("any key judgement 3 or 4")
mixes a label Ofsted did not give into the newest windows; I would not take it for a few thousand rows. C would
throw away a real, documented task.

**Gaps, ranked by how much they change the task**

1. `planned_inspection_kind` is the decision itself (USE-1, USE-3): drop it (issue 3, B). It is not the company's
   estimate that USE-6 protects; it is the action taken on the estimate. AUC 0.812 -> 0.715 overall.
2. Missing performance, workforce, complaint and Parent View data (issue 5): the deployed model reads them; the
   task without them is weaker but the same decision.
3. Statutory reinspections mixed with risk-ranked rows: harmless for a ranking metric, but a note should say only
   the good/outstanding rows are the risk decision.
4. "(Concerns) - S5 Next" labelled No (>= 1,585 rows): soft label, accepted.

**What an expert would change**

* Drop `planned_inspection_kind`. Keep the previous grade and the visit history, which carry the statutory route.
* State in `fit_reason` / the notes that Ofsted's own model predicts "less than good" for good schools from
  performance data, and that the shipped task lacks those inputs.
* No change to the target, the split or the metric.

**Recommendations on the open issues**

| Issue | My pick | Reason |
|---|---|---|
| 1 target end | A | decision persists; the label of record is the one Ofsted gave |
| 2 short inspections as No | A | "remains good" is the No I act on; concerns rows softness accepted |
| 3 planned kind | **B (drop)** | it is the risk assessment's output; kind alone AUC 0.776 on the decision rows |
| H windows | A | termly refit on published reports is how I would deploy |
| 5 DfE data | A now | richer later if wanted |

**Sources**

* gov.uk, "Risk assessment methodology for good state-funded schools" (updated 14 July 2023, withdrawn 10 November
  2025): https://www.gov.uk/government/publications/risk-assessment-methodology-for-maintain-schools-and-academies/risk-assessment-methodology-for-good-state-funded-schools
* BIT, "Using data science in policy" (2017), as quoted in the record: https://www.bi.team/publications/using-data-science-in-policy/
* gov.uk school inspection handbook (September 2023):
  https://www.gov.uk/government/publications/school-inspection-handbook-eif/school-inspection-handbook-for-september-2023
* The builder's statistics (kind by target, history outcomes) and my LightGBM runs on the shipped splits.

</details>

<details><summary>Blind review</summary>

**Blind review: ofsted_school_inspection_outcomes**

Worked only from the clean room (data.parquet, task.md), the public source files and the public web. No other file on the machine was opened.

**Verdict**

Include with changes: a real, documented use (risk-based targeting of school inspections; BIT's Ofsted model), honest temporal evaluation, moderate non-trivial signal; but the label's meaning for ungraded inspections changed with Ofsted policy, and the visit-history features are left-censored at the start of the data window.

**What the task is**

Predict, for a scheduled Ofsted inspection of a state-funded school in England (Sep 2015 - Jul 2024, 40,507 inspections), whether it ends Requires improvement or Inadequate (17.3% Yes). Inputs: school characteristics, the previous graded judgement, the kind of inspection planned, the latest visit since the previous inspection and its outcome. Who: Ofsted (or a local authority / trust) deciding where to send inspectors or support. BIT's report (public page): "65 per cent of 'requires improvement' and 'inadequate' schools were within the 10 per cent of schools identified as highest risk by our model." Real use.

**Checks done**

- Source reconstruction (2015/16-2018/19): from the public 2015-2019 MI CSV, the graded + short (section 5 / section 8 short) inspection rows are 19,616 with 21.1% grade 3/4; the prepared table has 19,567 rows before 2019-09-01 with 21.2% Yes, per academic year 3200/5370/6028/4969 vs 3201/5374/6038/5003. Matches. In the source, a short inspection that converts carries its grade in the same row, and non-converted ones are "9" (no grade) -> mapped to No. So `planned_inspection_kind` = the inspection as planned, not the converted type: no conversion leak found.
- Timing: `days_since_latest_visit` min 49 days, `days_since_previous_inspection` min 196; all "latest visit" fields precede the inspection. No post-outcome column found (no publication date, category of concern of this inspection, sub-judgements of this inspection).
- Duplicates: 1 exact duplicate feature row (2 rows, differing target). Negligible. No school id in the table; repeated schools are separated in time by the temporal split, which is the deployment shape.
- Baseline (LightGBM 200 trees, expanding window, test = next 12 months):

| test year from | n test | pos rate | LightGBM AUC | lookup kind x prev grade | lookup kind only |
|---|---|---|---|---|---|
| 2019-09 | 2,866 | 0.227 | 0.853 | 0.807 | 0.803 |
| 2022-09 | 6,957 | 0.122 | 0.813 | 0.770 | 0.736 |
| 2023-09 | 6,665 | 0.101 | 0.819 | 0.780 | 0.731 |

  Graded inspections only (2023-09 window, n=3,973): AUC 0.703. Signal real, not trivial; a learner gains ~0.04 AUC over the two-column lookup.

**Concerns, ranked**

1. **Label meaning for ungraded inspections shifts with policy (moderate-serious).** Yes-rate for "ungraded inspection of a good or outstanding school" by year: 2015 0.28, 2016 0.16, 2017 0.14, then 2018-2024 0.01-0.02 (21,200 rows, 52% of the table). From early 2018 Ofsted stopped converting most short inspections within 48h; concerns became "School remains Good (Concerns) - S5 Next" (mapped to No) with a graded inspection later. So for half the rows the target before 2018 is "converted and graded 3/4", afterwards essentially always No; base rate falls 0.30 (2015) -> 0.10 (2024). Under a temporal split this is honest drift, but the "graded vs ungraded" switch carries 38% of model gain and most of the AUC (graded-only AUC 0.70 vs 0.82 overall). Change: either restrict to graded inspections (graded + conversion-capable rows, ~19k) or document the policy dates and accept; at minimum record that the label for ungraded rows is "converted to graded and judged 3/4".
2. **Left-censored visit history (moderate).** `latest_visit_kind` missing 100% in 2015, 97% 2016, 93% 2017, 88% 2018, then 24-30% from 2020: visits are only known from Sep 2015 onward, so "no latest visit" means "none since the data starts" early on, "none since previous inspection" later. Same pattern for `previous_safeguarding_effective` (100% missing 2015-16, ~50-60% later) and `previous_early_years_provision`. Time-confounded missingness. Change: pull earlier MI (2005-2015 file is linked) to fill visits for the early years, or drop the first academic year(s) from training/test, or document.
3. **Target no longer exists (minor-moderate, for use-case relevance).** Single-word overall-effectiveness grades were withdrawn for state schools from September 2024 (data ends 2024-07-23), and the framework changed in 2018, 2019 (EIF) and 2021. A model trained here predicts a judgement Ofsted no longer gives. Acceptable as a historical benchmark; note it.
4. **Conditioning on scheduling (minor).** `planned_inspection_kind` is itself the output of Ofsted's risk assessment; BIT's use case ranks all schools, this task ranks only scheduled inspections. Fine for "given an inspection, predict its outcome", but say so.
5. **Preparation details (minor).** `region` and `ofsted_region` are near-duplicates (84% identical strings; ofsted_region merges NE and Yorkshire). `faith_grouping` has both "Other faith" (27) and "Other faiths" (9). `sixth_form` has "Not recorded" (5). `total_pupils` = 0 for 43 rows. `years_since_school_opened` 56% missing (open date only recorded for some schools), max 124.5 years. `local_authority` (158 levels) carries 22% of gain - plausible (LA effects) but watch overfitting. None blocking.
6. **COVID gap.** No inspections 2020Q2-2021Q1 (graded inspections paused); test windows spanning this are fine, just note it.

No weight column is declared in task.md; nothing to judge there.

**Could not check**

- The 2019-2024 portion against source: those years come from monthly "latest inspection" snapshot files, which I did not download and reconcile. A snapshot-based build can drop inspections superseded between snapshots and those of schools that closed soon after (e.g. Inadequate maintained schools forced to academise get a new URN and the old record leaves the open-schools file). That would under-count Inadequate outcomes after 2019; I could not verify either way.
- The exact 9 test-window boundaries (task.md gives only "9 test windows").
- Whether `type_of_education` / `total_pupils` / `idaci_quintile` are as at inspection or as at a later snapshot (a later snapshot would be mild leakage for schools that changed type after a bad outcome; type-change vs target rate showed no difference, 0.170 vs 0.174).

</details>

<details><summary>Task gamer</summary>

**Task gamer: ofsted_school_inspection_outcomes**

Worked from the participant kit (data, splits and scorer). Every model is untuned LightGBM (n_jobs=2). The date is passed as days since 2015-01-01, and the other features are as given.

**Verdict:** I could not game the task. No exploit beat the honest baseline by more than the noise. The one structural issue is the inspection type, which is known before the inspection: about half the rows are ungraded inspections that are almost always negative, and they make up a large part of the AUC.

**Honest baseline and noise**

| Model | r0 | r1 | r2 | r3 | r4 | r5 | r6 | r7 | r8 | mean |
|---|---|---|---|---|---|---|---|---|---|---|
| baseline (baseline run) | 0.8245 | 0.8300 | 0.7977 | 0.8217 | 0.8232 | 0.7723 | 0.7925 | 0.8185 | 0.8259 | 0.8118 |
| + random column, 3 seeds (baseline run) | | | | | | | | | | 0.8095 / 0.8134 / 0.8135 |
| without the date column | 0.8225 | 0.8224 | 0.8054 | 0.8168 | 0.8264 | 0.7824 | 0.7901 | 0.8118 | 0.8288 | 0.8118 |

Noise: the mean moves by about ±0.002. Single splits move by up to ±0.01.

**Exploits, ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Counts over the test-window rows (inspections on the same date, and on the same date in the same LA, counted over train+test) | attack run | 0.8118 | 0.8134 | +0.002 (−0.005 to +0.008) | Partly. Ofsted knows its own schedule. | None needed. The gain is within noise. |
| 2 | Later record of the same school (its `previous_overall_effectiveness` is this row's outcome) | link check | — | not usable | 0 test rows are linked within any test window | No | None. Links only reach rows of later splits (0–225 rows per split), which a benchmark model never sees. |

Nothing else produced a gain.

**Structural finding (signal, not an exploit): the planned inspection type**

| Measure | Script | Mean AUC (range over splits) |
|---|---|---|
| baseline | baseline run | 0.812 |
| `planned_inspection_kind` alone | baseline run | 0.744 (0.715–0.776) |
| baseline without `planned_inspection_kind` | attack run | 0.714 (0.663–0.752) |
| baseline AUC on graded-kind test rows only | attack run | 0.654 (0.603–0.715) |

**What the type does:** "ungraded inspection of a good or outstanding school" is 21,200 of 40,507 rows. Such an inspection cannot give RI/Inadequate unless it converts to a graded inspection.
- Since January 2018, the positive rate of these rows is 0.6–1.7% per year (2018–2024).
- Previously Good schools on a graded inspection in the same years are 16–50% positive.
- From 2015–2017 conversions were common, so the same type was 14–28% positive.

**Is it known before the inspection?**
- I matched kit rows to the 2015–19 and 2023–24 source files on date, LA, phase and pupil count (25.5k rows). Conversions ("Section 8 conversion") are kept under the planned ungraded type. So the type is the type planned beforehand, not the type the inspection turned into.
- So the type is known at the stated prediction point, because Ofsted sets it when it schedules.
- It is, however, Ofsted's risk-based decision. Since 2018 Ofsted uses a machine-learning risk model to pick which good schools get which inspection. If the use case is that risk triage (as in the BIT work), the column is the decision the model informs, and it should be dropped (mean AUC 0.714).

**Options:**
- (a) Keep it as signal, and accept that about 0.16 AUC comes from separating near-certain-negative ungraded rows.
- (b) Restrict the task to graded inspections.
- (c) Drop the column for the risk-triage use case.

Which one depends on the use case. A curator should decide it.

**Flaws that hurt an honest model**

None found. Dropping older training rows did not help:

| Training rows | Mean AUC |
|---|---|
| all (baseline) | 0.8118 |
| from Jan 2018 (after the short-inspection conversion policy change) | 0.8071 |
| from Sep 2019 (current inspection framework) | 0.8049 |
| from Sep 2020 | 0.7595 (r8 collapses to 0.46: almost no rows in the COVID gap) |

The meaning of the ungraded type changed in January 2018, but trees separate it by date and previous grade. It does not hurt.

**Attacks that found nothing**

| Attack | Script | Result |
|---|---|---|
| Missingness and format only (NA flags, pupils mod 10) | attack run | mean 0.548. All numeric columns are whole numbers except `years_since_school_opened`. No format artefact. |
| Row order | inline check | Next-row label agreement 0.721 vs 0.713 expected; position within a date vs label: r = −0.0002 |
| Exact duplicate feature rows | link check | 2 in total |
| Latest visit inside the inspection event | inline check | `days_since_latest_visit` ≥ 49 days |
| Opening date after the inspection | inline check | `years_since_school_opened` ≥ 0.47 |
| Type of education changed since the previous inspection (same school) | inline check | 193 rows, rate 0.155 vs 0.173. No post-outcome academisation signal. |
| `previous_overall_effectiveness` alone | baseline run | 0.606 |
| `latest_visit_outcome` alone | baseline run | 0.672 |
| Train vs test classifier (last 2 years of training rows, no date) | attack run | AUC 0.84 (r8: 0.98) |

The train vs test separation is driven by the elapsed-day features (`days_since_previous_inspection`, `days_since_latest_visit`, `years_since_school_opened`). These grow during the COVID pause and are honest drift, not a leak.

**Minor selection effect (not measured as a gain):** "inspection of an exempt outstanding school" rows appear in the kit only when the exempt inspection was deemed section 5.
- In the 2015–19 source, 49 exempt inspections that did not convert (outcome 9) have no kit row.
- So this type's rows exist partly because of their outcome. It is 707 rows at 32.8% positive. Adding the 49 as negatives would lower the rate to about 30%.
- Fix: keep the non-converting exempt inspections as negatives (as the kit already does for ungraded good-school inspections), or note the selection.

**Web search:** no competition, leak thread or "magic feature" exists for this data. The BIT report (2017) and the Ofsted risk-model coverage describe predicting RI/Inadequate to target inspections of good schools. That supports the circularity question on the inspection type above.

**Source lookup:** rows can be looked up in the published files by date, LA, phase and pupil count. That gives the outcome directly. As a property of any public dataset, it is not ranked.

**What I could not check**

- I did not download the 2019–2023 source files. About 15k kit rows (2019-09 to 2023-08) were not matched. I therefore could not confirm that conversions in those years are also kept under the planned ungraded type. The 0.9–1.7% positive rate for ungraded rows in 2021–2022 is consistent with it.
- I did not trace how `latest_visit_*` is built, beyond the check that the visit comes before the inspection.

Sources: [BIT data science report](https://www.bi.team/wp-content/uploads/2017/12/BIT_DATA-SCIENCE_WEB-READY.pdf), [TES: Ofsted to use AI to predict less-good schools](https://www.tes.com/news/ofsted-use-artificial-intelligence-algorithm-predict-which-schools-are-less-good), [Ofsted MI page](https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes)

</details>

<details><summary>Precedents</summary>

**Precedent checker**

**Verdict:** six of eight decisions follow their precedents; one departs without a stated reason (no gap beside the
publication filter, against brazilian_ecommerce and SPLIT-10), and one marker sits between two precedents decided
apart (`Selection Bias`: tunisian_fraud_detection_challenge against lt_vehicle_loan_default_prediction's siblings).
One small marker question (`Outdated`, SEL-18).

**Decisions against precedents**

| Decision | Rule | Closest precedents | Reading |
|---|---|---|---|
| Ship Sep 2015 - Jul 2024 although the grade was retired in Sep 2024 (issue 1 A) | SEL-18 | protein_model_quality_rf_pcp (kept, `Outdated` as a note, Lennart 2026-11-05); 2_month_survival_rate_prediction (`Outdated`, kept) | consistent on keeping: the decision (whom to inspect first) still exists, only its label changed. The record carries no `Outdated` marker, where the precedents carry one (item 3 below) |
| Non-converted short inspections counted as No (issue 2 A) | LEAK-25, LEAK-37 | fraud_detection_in_electricity_and_gas_consumption_1m (rows dropped by a rule that never reads the label, LEAK-25 as amended 2026-10-21, Lennart) | consistent: option B would select the good schools by what the visit found |
| `planned_inspection_kind` kept as an input (issue 3 A) | USE-6 (Must) | brazilian_ecommerce (promised date kept, 2026-10-15); breast_cancer_prediction (the radiologist's BI-RADS reading, the actor's own input); 2_month_survival_rate_prediction (physician estimates out: a comparator, not the actor's input, Lennart 2026-10-26) | consistent: the kind is Ofsted's own decision before the visit, like the promised date; it is not a comparator the source sets beside the model |
| Latest-visit history features | USE-10, LEAK-34 | tunisian_fraud_detection_challenge (`previous_target` from strictly earlier years, Lennart 2026-11-05); corporate_credit_rating | consistent: built from reports published before the start date |
| Fallback `roc_auc` though BIT reports the top 10% and 20% | MET-7 | taiwanese_bankruptcy_prediction (cost ratios 1 to 5: no single matrix, threshold-free); labour_inspection_compliance (`precision_at_k` 0.5: its source fixes one k, Lennart 2026-10-21) | consistent: two k values fix no single one |
| Leaf `L-ORDER.windows`, nine terms, training down to 55.6% | SPLIT-12, SPLIT-14 | tunisian_fraud_detection_challenge (labels arrive later, leaf of the order step); diabetes_130_us, hotel_booking_demand (leaf examples) | consistent; the term length is ours and is sign-off item H, as SPLIT-12 asks |
| Publication filter on training rows, **no gap** | SPLIT-10 | brazilian_ecommerce (filter **and** a one-month gap, Lennart 2026-10-15); sf_permit_time (6-month gap) | **departs without a stated reason** (item 1) |
| `Selection Bias` set, fit direct | USE-8 | tunisian (marker set: a real screening ranks all filers, Lennart 2026-11-05); lt_vehicle (marker set; lending_club, credit_g, home_credit, give_me_some_credit none: "in the others we have the data we want to use", Lennart 2026-11-05); infrared_thermography_temperature (marker + direct, Lennart 2026-10-27) | **pair decided apart**; the fit_reason argues the no-marker side (item 2) |

Also checked, no item: `inspection_start_date` as an input (the actor test, labour_inspection_compliance issue 4 B,
Andrej 2026-11-12). Ofsted sets the date itself when it schedules, and the date carries no order within a term: Yes
rate by month within each of the nine test terms shows no riskiest-first pattern (e.g. 2023/24 autumn
9.6%, 11.7%, 12.7%, 5.3%; spring 6.6%, 8.6%, 10.2%, 10.9%). The snapshot fields (Features: Read Later) wait on the
column auditor; the precedent for them is tunisian's LEAK-10 line: registry fields stay unless a mechanism ties a
change to the outcome (`CTR_CESSAT` dropped, Lennart 2026-11-05). The builder's `religious_ethos` missingness (33% Yes
against 20% in 2015-2019) is the one to test against it: a school closed after an inadequate grade (forced academy
conversion) would miss the snapshot as a ceased firm did.

**1. Add a gap beside the publication filter, as brazilian_ecommerce does?**

* **Problem:**
  * The filter keeps, in the last months before each window, only the inspections whose reports came out fast, and
    fast reports are the good outcomes. Measured on the nine windows:

    | Window | 0-2 months before: Yes, all rows | kept by the filter | 2-4 months: all | kept | dropped |
    |---|---|---|---|---|---|
    | May 2024 | 10.5% (1,251) | 7.2% (250) | 7.9% (985) | 6.6% (936) | 32.7% (49) |
    | Jan 2024 | 11.0% (1,082) | 8.9% (302) | 10.6% (1,465) | 9.6% (1,422) | 44.2% (43) |
    | Sep 2023 | 7.0% (489) | 0% (4) | 10.9% (1,551) | 8.5% (1,135) | 17.3% (416) |
    | May 2023 | 9.0% (1,331) | 3.7% (54) | 12.8% (1,371) | 10.9% (1,182) | 24.3% (189) |
    | Jan 2023 | 16.2% (1,157) | 6.8% (148) | 15.4% (1,058) | 13.9% (1,013) | 48.9% (45) |
    | Jan 2022 | 15.0% (815) | 10.3% (165) | 20.2% (731) | 18.4% (695) | 55.6% (36) |

    Rows older than four months are complete (at most 8 dropped per window).
  * This is the mechanism SPLIT-10 names: "without the gap the newest training rows are the fast ones, and a model
    that sees the time as a number is biased"; the definition ships `inspection_start_date` as an input.
  * brazilian_ecommerce, the precedent the builder cites, has the same filter and a one-month gap as well. The
    definition's reason for no gap is the filter itself, which brazilian_ecommerce did not find enough.
  * Issue H's option C rejects a 2-month gap because inadequate reports often take longer; that holds for a gap
    instead of the filter, not for a gap beside it.
  * The selection is small: 4 to 302 rows kept in the two months before a window, 1,000-1,450 in the two before
    those, against 22,000-37,600 training rows.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | No gap, record an exception (implemented) | as now; the fact: a refit at the term start has exactly these published reports, and the selected rows are under 5% of training | the training side Ofsted would hold | departs from brazilian_ecommerce on the same mechanism; the newest training rows lean to good outcomes |
  | b | Filter and a 2-month gap | drops the training rows that started in the last 2 months (at most 302 kept today), keeps the filter for the rest | follows brazilian_ecommerce and SPLIT-10; removes the most selected band (Yes 0-10% against 7-16%) | 2-4 months still lean (e.g. 6.6% against 7.9%); fewer training rows by about 1% |
  | c | Amend SPLIT-10 | a filter on the label's arrival replaces the gap where the arrival date is in the data | one rule for both datasets | reopens brazilian_ecommerce |

* **Recommendation:** b, for consistency with brazilian_ecommerce at a cost of about 1% of the training rows[^pc1].
  **Decision:** a, b or c?

**2. `Selection Bias` here: the tunisian side or the lending_club side?**

* **Problem:**
  * The marker is set, while `fit_reason` argues that Ofsted's own choice of whom to inspect "selects the rows, as it
    does in use": the reason lt_vehicle_loan_default_prediction's siblings (lending_club, credit_g, home_credit,
    give_me_some_credit) carry no marker ("we have the data we want to use", Lennart 2026-11-05).
  * tunisian_fraud_detection_challenge, the closest inspection-targeting case, carries it because a real screening
    ranks all filers and only audited ones are in the data. Ofsted's schools are inspected on a statutory cycle, so
    the schools due an inspection reach the data within the cycle; the exception is the exempt outstanding schools,
    inspected before 2020 only when the risk assessment raised concerns (707 rows, 33% Yes).
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Keep the marker, naming the exempt schools as the selection (implemented, reason to add) | `fit_reason` and notes name the 707 risk-selected exempt inspections as the selected rows | the one subset not drawn from the schools due | marker for 1.7% of the rows |
  | b | Drop the marker | as lending_club and credit_g: the rows are the inspections the use case acts on | matches the fit_reason as written | the exempt-school selection goes unflagged |

* **Recommendation:** a, with the exempt schools named as the fact that sets it apart from lending_club's
  siblings[^pc2]. **Decision:** a or b?

**3. Add `Outdated` as a note?**

* **Problem:** the overall grade was removed in September 2024 and report cards grade other areas from November
  2025, so today the targeting would use another label; protein_model_quality_rf_pcp and
  2_month_survival_rate_prediction carry `Outdated` as a note on a kept dataset. The record has none.
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Add `Outdated` (verdict stays) | flags the retired label as the precedents do | a marker on a 2015-2024 dataset some read as "old" |
  | b | No marker (implemented) | the task and decision still exist | the retired label shows only in the notes |

* **Recommendation:** a[^pc3]. **Decision:** a or b?

[^pc1]: SPLIT-10 (Should, amended 2026-11-04/05: "a gap is set where a measurement shows ... a selection by the outcome
    at the release end"); SPLIT-9; principles.md, "Consistent judgement" case 2.
[^pc2]: USE-8 (Must) and selection.md "Selection bias": the marker is set when the rows are not drawn from the population
    the use case predicts for; fit direct when the setting shares it.
[^pc3]: SEL-18 (Should): `Outdated` alone does not leave a dataset out; it is a note while the task is still real.

</details>

<details><summary>Advocate</summary>

**Advocate: `ofsted_school_inspection_outcomes` (opening brief, 2026-11-27)**

**Position: ship.** The task, the target and the split hold. Three findings are real: the exempt-school rows, the
edge of the training side, and the planned kind under the triage use case. Each has a fix inside the definition, and
none needs the dataset withheld. One new measurement (point 2).

**1. A real, documented task that nobody could game (P3, P4, P6)**

* **Use case.** BIT's inspection-targeting model ranks schools by the risk of "requires improvement" or "inadequate".
  The domain practitioner confirms that Ofsted's own stage-1 model predicts the same thing: "less than good at the
  next inspection". USE-1 and USE-5 (Must) hold.
* **Claims.** 25 of 31 claims hold. The one refuted claim is a row rule (point 4); the others are wording.
* **Leaks.** No feature comes from the inspection itself (column audit, all 27 features). 0.0% exact copies cross the
  split. The time probe and every history feature use only reports published before the start date (LEAK-10).
* **Gaming.** The task gamer found no exploit above noise: the best gain was +0.002 (noise ±0.002). No test row is
  linked to another test row of its own window. Row order, number format and missingness carry nothing (0.548).
* **Memorising schools.** It does not pay. Random 9-fold scores 0.837, folds grouped by school 0.835, the shipped
  windows 0.811 (split audit).
* **Signal.** On the shipped windows LightGBM scores 0.81, the best single feature 0.74 and the dummy 0.5. Every test
  fold holds 186-445 positives (TP-2, MET-2).

**2. The split matches the use case; a 2-month gap costs nothing, so I accept it (SPLIT-10, SPLIT-12, SPLIT-15)**

* **The leaf.** `L-ORDER.windows` follows the tree (SPLIT-36). There are nine terms, every training side is at or
  above 55.6%, and the newest window is complete (LEAK-24). Only 8-16 graded reports a year came out after the
  October file.
* **The objection.** The precedent checker measured a real selection at the training edge. The few rows the filter
  keeps from the last two months lean to good outcomes. SPLIT-10, as amended, sets a gap where "a measurement shows
  ... a selection by the outcome at the release end".
* **My test:** the filter alone against the filter plus a 2-month gap, LightGBM, 9 windows (mean):

  | Training side | Rows (mean) | ROC AUC | Log loss | Mean prediction (observed 0.128) |
  |---|---|---|---|---|
  | filter (implemented) | 29,009 | 0.8106 | 0.3175 | 0.107 |
  | filter + 2-month gap | 28,890 | 0.8085 | 0.3172 | 0.118 |
  | filter, date column left out | 29,009 | 0.8115 | 0.3165 | 0.162 |

* **What it shows.**
  * The gap moves neither score: AUC -0.002, within noise; log loss -0.0003.
  * It does pull the mean prediction 0.011 towards the observed rate, so the edge selection is real but small. Most
    of the under-prediction comes from the real decline of the Yes rate (25% to 10%), which the date column carries
    as a trend.
  * The gap drops 119 rows a window on average (0.4%).
* **Remedy.** Rather than defend an exception against brazilian_ecommerce, take the precedent checker's option b: a
  2-month gap beside the filter. It is the mildest fix, it costs nothing measurable, and the term windows stay. The
  horizon (one term, refit before each) remains our proposal for sign-off (SPLIT-12).

**3. `planned_inspection_kind`: keep under the written use case; if the curator picks triage, drop it and still ship (USE-6, LEAK-37)**

* **Known before the visit.** Four agents checked independently: claim auditor, column auditor, blind reviewer and
  task gamer. Converted short inspections keep their planned kind, so no conversion leaks into it.
* **Why it may stay.** USE-6 (Must) says: "A company's own estimate made before the outcome is an input, and the model
  refines it." On the good and outstanding schools the kind is that estimate, and the model refines it. The kind
  alone scores 0.776; the full model with it scores 0.843 (+0.067, domain practitioner). The precedents agree:
  brazilian_ecommerce's promised date and breast_cancer_prediction's BI-RADS reading.
* **The objection.** The domain practitioner argues that the kind is the action the stage-1 model informs, so it is
  not the actor's input (USE-1, USE-3). That is a choice of use case, not a leak. Under the use case as written, the
  kind is set and the schools due an inspection are ranked, so the kind stays. Under the triage use case it goes.
* **Either way the dataset ships.**
  * Without the kind, LightGBM scores 0.715 (task gamer 0.714).
  * The best remaining single feature scores 0.672-0.678 (`latest_visit_outcome`).
  * Every split stays above the dummy.
  * Dropping one column is the mildest fix that removes the objection.
* **For the curator.** This is a weighing call: which actor's moment. Whichever it is, the column is the only thing
  that changes.

**4. Exempt-school rows kept only when deemed graded: concede, fix the rows (LEAK-25 as amended, LEAK-37)**

* **The finding.** The claim and column auditors are right. All 707 kept exempt-school rows are "S8 deemed S5"
  visits. The 144 that were not deemed are dropped, so for this kind the row selection depends on what the inspectors
  found.
* **Its size.** The finding touches training sides only: every row is from before September 2020, and no test window
  holds one. It covers 1.7% of the rows. The kind's Yes rate is 32.8% as shipped and 27.3% with the 144 included.
* **Fix.** Keep the 144 as "No": the school stays outstanding, which is the rule the definition already applies to
  short inspections that did not convert. If the codebook or a few reports cannot confirm that reading, drop all 851
  exempt rows instead. Both are fixes inside the definition.

**5. The target ends in July 2024: keep 2015-2024, with `Outdated` as a note (SEL-18, USE-5)**

* **Why keep.** SEL-18 (Should): a dataset leaves for being outdated only when the task is gone. Here the decision
  persists: Ofsted still schedules inspections and assesses risk (domain practitioner). The label is the one Ofsted
  gave for nine years.
* **Against the derived label.** Option B adds 2024/25 with a label we would derive. That disagrees with the grade on
  0.44% of inspections and would put a label Ofsted never gave into the newest windows (USE-5). Ship A.
* **Marker.** Adding `Outdated` as a note follows protein_model_quality_rf_pcp. I do not oppose it, and the verdict
  does not change.

**6. A non-converted short inspection counts as "No": correct, and the 2018 policy change is drift the task carries (LEAK-25, LEAK-37, SPLIT-15)**

* **The label is right.** A non-converted short inspection leaves the school good or outstanding, which is the "No"
  Ofsted acts on.
* **Graded-only rows would be selected.** Conversions follow what the inspectors find, so graded-only rows would pick
  good schools by the visit's findings. fraud_detection_in_electricity_and_gas_consumption_1m set the precedent:
  rows chosen by a rule that never reads the label.
* **The 2017/18 change.** The blind reviewer's concern is real: conversion rates fell from 35% to 1%, and "(Concerns)
  - S5 Next" became a No. It does not hurt the task:
  * every test window falls under the later practice;
  * training only from January 2018 scores 0.8071, against 0.8118 on all rows (task gamer), so the older rows do not
    mislead a model.
* **Fix.** One sentence in the target bullet. The same holds for the left-censored visit history (2% present in
  2015/16, 71-78% in the test years): it is already documented, and the date places it.

**7. Everything else is wording, fixed in place (P7, MET-1, USE-8)**

All of these are text fixes; none changes a row or a column:

* the pupil-numbers note: per inspection in 2015-2019, as at the file's date afterwards;
* the metric reason: BIT's 65% and 87% are capture (recall at k), not precision;
* 675 becomes 676;
* the IDACI version per period;
* a note on the new local-authority names (Northamptonshire, Cumbria), which only the test years carry;
* the builder's issue 2 counts: 19,151 not converted, 2,049 converted; graded-only 21,356 rows at 32.9%;
* `Selection Bias` kept, with the exempt schools named as the selected rows (precedent checker's option a). This
  separates the dataset from lending_club's siblings.

The missing DfE performance data (issue 5) is already named in `fit_reason`. It makes the task weaker than the
deployed model, but it is still the same decision.

**Judgment record (advocate's view).**

* Verdict: ship after changes.
* Validity:
  * USE-1 and USE-5 hold.
  * USE-6 holds under the written use case (point 3 is the curator's call on the use case).
  * Exempt-row selection: fixed (point 4).
  * SPLIT-10: a 2-month gap added; measured cost nil (point 2).
  * LEAK-24 holds.
* Value: TP-2, a clear signal (0.81 against 0.74 against 0.5; 0.715 without the kind).
* Quality: notes corrected (point 7).

</details>

<details><summary>Critic</summary>

**Critic: `ofsted_school_inspection_outcomes` (opening brief, 2026-11-27)**

**Position: ship only after changes.** The task is real and the split is sound, but its strongest input is the
decision the use case makes, one row kind is selected by the visit's findings, and the record's fit and markers
contradict each other. Points in rank order (validity first, Must before Should). No point asks for exclusion.

**1. `planned_inspection_kind` is the decision the model serves, not an input to it (P3/P4; USE-1, USE-3, Must)**

* **Problem:** the definition's own prediction point is "when Ofsted's risk assessment decides which schools to
  inspect **and with which kind of inspection**". The kind is set at that moment, by the decision the model is for.
  Ofsted's methodology (gov.uk, "Risk assessment methodology for good state-funded schools", 2023): "Schools at
  greater risk of decline are more likely to receive a graded inspection"; senior HMIs "decide the most appropriate
  inspection type" from the stage-1 model's score (domain practitioner).
* **Effect:** on the rows where that decision is made (previous grade good/outstanding, kind graded or ungraded; 30,346
  rows, 12.1% Yes) the kind alone scores ROC AUC 0.776, the full model without it 0.680, with it 0.843 (domain
  practitioner, 9 windows). The benchmark mostly scores reading back Ofsted's verdict. Overall: 0.812 with, 0.714-0.725
  without (practitioner, task gamer, builder probe); the kind alone 0.732-0.744; graded-kind test rows only 0.654.
* **Why USE-6 does not save it:** USE-6 protects "a company's own estimate made before the outcome", which the model
  refines (brazilian_ecommerce's promised date). The kind is the action taken on the estimate, the output of the
  ranking itself; brazilian_ecommerce does not predict the promised date's choice. The precedent checker's
  "consistent" reading compares it to an estimate, not to an action.
* **Remedy (mildest that works):** drop `planned_inspection_kind`; the previous grade, category of concern and visit
  history still carry the statutory route (RI and SM/SWK reinspections). The alternative, keeping it, needs a new
  prediction point ("after scheduling, predict the outcome of a fixed inspection") and a use case that acts then;
  none is documented, and BIT's and Ofsted's models act before scheduling.

**2. Exempt-school rows are kept only when the inspectors deemed the visit graded (P4; LEAK-25 as amended, Must)**

* **Problem:** all 707 kept "inspection of an exempt outstanding school" rows are event type "Schools - S8 deemed S5",
  converted during the visit on what the inspectors found; the 144 not deemed (73 Exempt School Inspection + 71
  Outstanding Primary School Inspection) are the rows dropped as "neither a grade nor an outcome" (claim auditor,
  column auditor, task gamer independently).
* **Effect:** the row's existence depends on its outcome: 32.8% Yes kept against 27.3% with the 144 as No. Training
  sides only (all before 2020/21), so small in score, but it is the exact selection the notes reject for short
  inspections ("the good schools would be those whose visit found concerns") and for the 676 deemed monitoring visits.
* **Remedy:** count the 144 as No (the school stays outstanding, as for a non-converted short inspection), after
  checking a handful of reports; if that cannot be confirmed, drop all 851 exempt rows. Fix the note (claims 11, 24;
  675 -> 676).

**3. `fit="direct"` and the `Selection Bias` marker contradict each other (P3; USE-8, Must)**

* **Problem:** `fit_reason` says Ofsted's choice "selects the rows, as it does in use" (the no-marker argument of
  lending_club and its siblings, Lennart 2026-11-05), yet the record sets `Selection Bias`. The one subset not drawn
  from schools due on the statutory cycle is the 707 risk-selected exempt rows (precedent checker). And as shipped
  with the kind (point 1), the practitioner rates the fit approximate, not direct; the missing performance, workforce,
  complaint and Parent View data that Ofsted's model reads is a named gap too (builder issue 5).
* **Remedy:** decide the marker by the fact: keep it and name the exempt rows as the selection (or drop it with the
  exempt rows, point 2). Keep `fit="direct"` only if the kind is dropped; otherwise `approximate` with the kind named.
  Name the missing performance data in `fit_reason` as a gap. Add `Outdated` as a note (SEL-18, Should): the grade was
  retired in Sep 2024, as on protein_model_quality_rf_pcp and 2_month_survival_rate_prediction.

**4. No gap beside the publication filter, against brazilian_ecommerce (P4; SPLIT-10, Should)**

* **Problem:** in the two months before each window the filter keeps only fast reports, and fast reports are the good
  outcomes: kept rows 0-10.3% Yes against 7.0-16.2% for all rows of those months (precedent checker, six windows; e.g.
  Jan 2023 6.8% kept vs 16.2% all). The definition ships `inspection_start_date` as an input: SPLIT-10's stated
  mechanism ("the newest training rows are the fast ones, and a model that sees the time as a number is biased").
  brazilian_ecommerce has the same filter **and** a one-month gap (Lennart 2026-10-15); no fact here sets this case
  apart.
* **Counter-evidence I accept:** the filter itself is right (without it AUC 0.8173 vs 0.8106; split auditor), and the
  affected band is small (4-302 rows against 22,000-37,600).
* **Remedy:** filter plus a 2-month gap (about 1% of training rows), or a recorded SPLIT-10 exception naming the fact
  (selected rows under 5% of training, measured effect). The current definition does neither.

**5. The ungraded "No" changed meaning in 2017/18 and the notes do not say so (P3; USE-5, Must, as a note)**

* **Problem:** short inspections of good schools converted 35% (2015/16), 29%, 8%, then 1-2% from 2018/19 on; after
  the change a visit with concerns ends "(Concerns) - S5 Next" and is labelled No, with the grade in a later row
  (column auditor, blind reviewer, task gamer). At least 1,585 such "concerns" visits are No (practitioner). The
  ungraded kind's Yes rate falls 16.4% -> 0.8%.
* **Effect:** small on scores (training from 2018 only: 0.8071 vs 0.8118; task gamer), but the label of 52% of rows
  means "converted and judged 3/4" before 2018 and "converted" (almost never) after. All test windows are under the
  later practice.
* **Remedy:** a sentence in the target bullet naming the change and the "(Concerns) - S5 Next" softness. No row change.

**6. Notes the data refutes (P7/writing; MET-1 for the metric reason)**

* Pupil numbers: the note says the 2015-2019 file uses the January 2019 census for all four years; 2,732 of 3,171
  schools inspected twice in that file have different numbers per inspection (column auditor). Later files are one
  snapshot per file. Correct the `Features: Read Later` bullet and the record's collection facts.
* IDACI: the note says IDACI 2015; quintile shares change between files (Oct 2022 16/18/20/22/24%), consistent with
  IDACI 2019 later. State the version per period.
* Metric reason: BIT's 65% / 87% are the share of RI/inadequate schools caught in the top 10% / 20% (capture), not
  precision (claim auditor). The fallback stands; fix the wording.
* Builder issue 2 counts are wrong: 19,151 not converted, 2,049 converted; graded-only 21,356 rows at 32.9% (claim
  auditor). Fix before it reaches the curator.
* New local authorities (North/West Northamptonshire, Cumberland, Westmorland and Furness) exist only in test years
  (71/215/191 rows): a note.

**Not argued**

* The target ending July 2024 (issue 1): ship A; the decision persists (practitioner), SEL-18 keeps it.
* The term windows (issue H, A), the history features, the absence of other leaks (task gamer: no exploit above
  noise, ±0.002), and the fallback `roc_auc`: the evidence supports them.
* Post-COVID-only test windows and left-censored visit history: real drift, documented; no change asked.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate: rebuttal to the critic (2026-11-27)**

We agree on more than we disagree. Both sides say ship after changes, and neither asks for exclusion. I concede
points 1, 2, 4, 5 and 6. On point 3 I concede the marker and `Outdated`, and dispute only that the missing
performance data makes the fit approximate.

**1. `planned_inspection_kind`: conceded, drop it**

* **Why I concede.** My case for keeping the column rested on the use case "as written": the kind is set, and the
  schools due an inspection are ranked. The critic quotes the definition's own prediction point, which says
  otherwise: "when Ofsted's risk assessment decides which schools to inspect and with which kind of inspection".
  * The kind is therefore fixed at the moment the model is used, by the decision the model serves. USE-3 (Must)
    applies.
  * No documented actor acts after scheduling. BIT's model and Ofsted's stage-1 model both act before it.
  * USE-6 protects an estimate the model refines. Here the model would be refining the action taken on that estimate.
  * My +0.067 on the decision rows (0.843 against 0.776) does not rescue the column. It measures how much the model
    adds to Ofsted's verdict, not whether the verdict was available to it.
* **What follows.**
  * Drop the column, the mildest fix. The task still ships: LightGBM scores 0.714-0.725 against 0.672-0.678 for the
    best single remaining feature and 0.5 for the dummy (TP-2).
  * The statutory route stays in the data through the previous grade and the category of concern.
  * Rewrite the use-case wording ("the kind ... is already set") to match.
  * The builder's issue 3 becomes "dropped", with the numbers above.

**2. Exempt-school rows: conceded**

Same remedy as my point 4: count the 144 as "No" once a few reports confirm that reading, otherwise drop all 851
exempt rows. Fix 675 to 676.

**3. Fit and markers: partly conceded**

* **Conceded:**
  * keep `Selection Bias`, with `fit_reason` naming the exempt outstanding schools (inspected before 2020 only on
    risk concerns) as the selected rows. The marker stays even after the point 2 fix: counting the 144 as "No" mends
    the label, but those schools still entered the data through the risk assessment;
  * delete the "selects the rows, as it does in use" sentence, which argues the other side;
  * add `Outdated` as a note (SEL-18).
* **Disputed: the fit becomes approximate because Ofsted's performance data is missing.** USE-8's examples of an
  approximate fit are stand-ins: a snapshot for a forecast, a reconstructed time axis, an unsettled label definition.
  Missing inputs are not among them.
  * The rows, the label and its timing, and the split all mirror the decision.
  * The features are a subset of what the actor holds, and the domain practitioner calls it "a weaker version of
    mine, still a real one".
  * `fit_reason` already names the gap ("without the performance data it also uses").
  * Once the kind is dropped (point 1), the one reason the practitioner gave for approximate is gone, so the fit is
    `direct`. If the curator reads USE-8 more strictly, `approximate` costs the dataset nothing. It is the curator's
    reading, not a validity failure.

**4. Gap beside the publication filter: conceded (already in my brief, point 2)**

* **My measurement** (LightGBM, 9 windows). Adding a 2-month gap to the filter:
  * changes ROC AUC from 0.8106 to 0.8085 and log loss from 0.3175 to 0.3172;
  * moves the mean prediction 0.011 towards the observed rate;
  * drops 0.4% of training rows.
* **What follows.** The selection the critic describes is real but has almost no effect. Take the gap, consistent
  with brazilian_ecommerce, and state its measured cost. No exception is needed.

**5. The ungraded "No" changed meaning in 2017/18: conceded**

A sentence in the target bullet names the change and the "(Concerns) - S5 Next" softness (at least 1,585 rows). This
matches my point 6.

**6. Notes the data refutes: conceded**

* the pupil-numbers bullet and the record's collection facts;
* the IDACI version per period;
* the metric wording (capture, not precision);
* the builder's issue 2 counts;
* the new local authorities.

These match my point 7. None of them changes a row or a column.

**Where this leaves the dataset**

* Verdict: ship after changes.
* Changes:
  * drop `planned_inspection_kind` and reword the use case;
  * fix the exempt rows (the 144 as "No", or drop the 851);
  * add a 2-month gap;
  * set `Selection Bias` with the exempt rows named, and `Outdated` as a note;
  * correct the notes.
* Open for the curator: only whether the fit is direct or approximate (point 3).

</details>

<details><summary>Critic rebuttal</summary>

**Critic: rebuttal of the advocate (2026-11-27)**

We now agree on most points: ship after changes, the exempt rows fixed, a 2-month gap, `Outdated` as a note,
`Selection Bias` kept with the exempt rows named, and the wording fixes. One point is still in dispute: the planned
kind (advocate point 3).

| Advocate point | My answer | Why |
|---|---|---|
| 1. Real task, no exploit, signal | concede | task gamer: best gain +0.002 within ±0.002 noise; 0.81 vs 0.74 vs 0.5; I never argued exclusion |
| 2. Add a 2-month gap beside the filter | concede, settled | the advocate's run: AUC 0.8106 -> 0.8085 (noise), log loss -0.0003, mean prediction 0.107 -> 0.118 against 0.128 observed; 119 rows a window. The gap removes the measured edge selection at no cost, as SPLIT-10 asks |
| 3. Keep `planned_inspection_kind` "under the written use case" | **dispute** | below |
| 4. Exempt rows: count the 144 as No, else drop 851 | concede, settled | same remedy as my point 2 |
| 5. Ship 2015-2024, `Outdated` as a note | concede | SEL-18; I did not argue issue 1 |
| 6. Non-converted short inspection = No; a sentence on the 2017/18 change | concede | same remedy as my point 5 |
| 7. Wording fixes, `Selection Bias` with the exempt rows named | concede, with one correction | `fit_reason` already names the missing performance data ("without the performance data it also uses"), so I withdraw that part of my point 3. `fit="direct"` still depends on point 3: if the kind stays, the fit should be `approximate` with the kind named |

**The dispute: the kind is the decision under the use case as written**

* **The written use case is the triage use case.** The advocate says that under the written use case the kind is set
  first and only then are the schools due an inspection ranked. The definition says otherwise. Its prediction point
  reads: "before an inspection, when Ofsted's risk assessment decides which schools to inspect **and with which kind
  of inspection**". The record's use case is BIT's model, which "flagged schools likely to be rated requires
  improvement or inadequate" to decide whom to inspect first. So the advocate's reading would need a new prediction
  point ("after scheduling, predict the outcome of a fixed inspection") and an actor who acts at that moment. No
  source documents either (USE-1, USE-3, Must).
* **The kind is the action, not an estimate.** USE-6 covers "a company's own estimate made before the outcome", which
  the model refines. Ofsted's methodology sets the inspection type *from* the stage-1 risk score ("schools at greater
  risk of decline are more likely to receive a graded inspection"). That makes it the action taken on the estimate.
  Of the precedents:
  * brazilian_ecommerce's promised date is an input to a delivery-time task that does not choose the date;
  * breast_cancer_prediction's BI-RADS reading is an earlier specialist's reading, not the decision the model is for.
* **The numbers show reading back, not refining.** On the 30,346 good and outstanding rows where the decision is
  made, the kind alone scores 0.776, the model without it 0.680, and the model with it 0.843 (domain practitioner).
  Most of the score is Ofsted's own verdict. The "+0.067 refinement" sits on top of a verdict the model was meant to
  produce.
* **What would settle it.** The curator names the actor's moment:
  * **Before the kind is chosen** (the definition's own text, BIT, Ofsted's stage-1 model): drop the column and keep
    fit direct. AUC 0.715, every split above dummy.
  * **After scheduling:** rewrite the prediction point and the use case, cite an actor who acts then, and set fit
    approximate.
* **Recommendation.** Drop it. Both sides agree the dataset ships either way and that only this column changes.

No new points.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Recommendation: ship after changes.** The rows, the split, the metric and the label hold. Two issues for the
curator (the fit with issue 7's label, and `Selection Bias`), one new issue (the read-later columns, now measured),
and a list of no-decision changes and text fixes.

**The fact in dispute: LEAK-10 on `total_pupils` and `idaci_quintile`**

Both sides agreed the data shows the two columns change between snapshots (71 of 76 pupil counts, 6 of 76 quintiles;
column auditor) and that no curator decided them; they disagreed whether a note is enough without a number on the
task. The shipped frame of the devil's advocate (39,800 rows, ids kept), the nine declared windows with the
publication filter and the 2-month gap, LightGBM 300 trees (the panel's model, shipped mean 0.6904 as recorded). The
two columns are changed only on the rows of the 2019/20+ files (the read-later snapshot, 20,729 rows, every test row);
the 2015-2019 file's values are per inspection and stay.

| Variant | Test rows with a value | ROC AUC mean (min-max) | vs shipped | Windows below shipped | Log loss mean | vs shipped |
|---|---|---|---|---|---|---|
| (a) as shipped (snapshot after the visit) | 100% | 0.6904 (0.644-0.738) | | | 0.4049 | |
| (b1) school's value in the previous year's file | 5.6% | 0.6866 (0.654-0.711) | -0.0038 | 6 of 9 | 0.3995 | -0.0054 |
| (b2) school's value in the newest earlier file read | 74% pupils, 71% IDACI | 0.6887 (0.641-0.722) | -0.0017 | 5 of 9 | 0.4039 | -0.0009 |
| (c1) blanked on the 2019/20+ rows | 0% | 0.6832 (0.653-0.714) | -0.0072 | 6 of 9 | 0.3996 | -0.0053 |
| (c2) both columns dropped | 0% | 0.6823 (0.648-0.718) | -0.0080 | 6 of 9 | 0.4124 | +0.0075 |

Noise floor (task gamer): ±0.002 of mean AUC, up to ±0.024 per window.

Direct check on the test rows that have a lagged value: the change from the earlier file's value to the shipped one.

| Lag | Column | Rows (Yes) | Share changed | Median change No / Yes | AUC of a fall |
|---|---|---|---|---|---|
| previous year's file | `total_pupils` (relative) | 1,011 (260) | 95% | 0.0% / -0.7% | 0.536 |
| previous year's file | `idaci_quintile` | 1,010 (259) | 7.5% | 0 / 0 | 0.491 |
| newest earlier file | `total_pupils` (relative) | 13,335 (1,653) | 98% | 0.0% / -1.6% | 0.550 |
| newest earlier file | `idaci_quintile` | 12,825 (1,625) | 23.5% | 0 / 0 | 0.479 |

**Reading.**

* The two columns carry real signal (school size and deprivation): dropping them costs 0.008 of AUC and 0.0075 of log
  loss.
* The part the read-later timing adds is at most at the noise floor: the newest earlier value (b2) scores 0.0017 below
  the shipped one (5 of 9 windows below), with the same log loss. The previous year's file (b1) covers only 5.6% of
  test rows (a school is in a year's file only if inspected that year), so it is in effect c1, and both improve log
  loss while losing AUC: no sign of a leak the model exploits.
* The pupil count of a Yes school does fall more (median -1.6% against 0.0%, AUC 0.550 on 13,335 test rows), but the
  lag spans years before the visit, so a falling roll before the inspection (a legitimate risk signal) and after it
  cannot be told apart. The quintile does not move with the label (0.479-0.491).
* So the fact both sides asked for: the read-later timing adds no measurable score; the columns change, so LEAK-10's
  "unless the data shows they did not change" is not met; lagging to the newest earlier file keeps the inputs on 71-74%
  of test rows at no measurable cost. Whether to keep with a note or lag is a weighing (new issue N3 below).

**Past decisions**

| Decision | Ruling | One line |
|---|---|---|
| H / split: nine term windows, publication filter, 2-month gap | **stands** | Rebuilt identically by three panellists (39,800 rows; test 1,376-2,702; training 54.8-92.0%); no reviewer proposes another split; task gamer finds nothing above noise. |
| 1: planned kind not a feature | **stands** | Kind alone 0.744, model without 0.702 (claim auditor); USE-3; consistent with lending_club and bondora (rule line drafted below). |
| 2: drop all 851 exempt rows | **stands** | Put back: 0.6953 vs 0.6904, formerly exempt subgroup 0.583 vs 0.569 (devil's advocate); rule reads `inspection_type`, LEAK-25; a note on the 2,798 formerly exempt test rows (text fix). |
| 3: 2-month gap beside the filter | **stands** | Residual fast-report lean 1-4 points of Yes rate on 600-1,400 training rows (split auditor, who recommends keeping it); a sentence in the splits comment. |
| 4: ship Sep 2015 - Jul 2024 | **stands** | 99.56% agreement on 11,711 inspections recounted; SEL-18, the task still exists. |
| 5: `Outdated` | **stands** | SEL-18; bcsc_risk_estimation, protein_model_quality_rf_pcp. |
| 6: DfE performance data later | **stands** | Release dates re-checked (devil's advocate); its gap is named in `fit_reason` (issue N1). |
| 7: non-converted short inspections "No" | **reopen** (merged into N1) | The label stands on USE-5, but its answer did not measure what the label depends on: kind alone 0.769 in the test windows (0.511 before 2017/18); the fit it implies goes with it. |
| 8: keep `Selection Bias` | **falls** | The 851 rows it names are no longer rows; every planned routine inspection is a row (0 dropped on outcome); both sides recommend removal, the advocate withdrew the re-grounding (issue N2). |
| metric: ROC AUC fallback | **stands** | BIT gives two cut-offs; the practitioner agrees a threshold-free ranking score is right (MET-7). |
| fit = "direct" (first panel, no curator) | **falls** | For good schools the label depends on Ofsted's choice of kind (93% of their Yes from graded visits; USE-8 "a label definition the sources do not settle"). Both sides concede (issue N1). |
| verdict ship | **stands** as ship after changes | |

**Issues for the writer**

**N1. Make the fit approximate and keep Ofsted's recorded label (reopens issue 7)?**

* **Problem:** since 2017/18 a short inspection that finds concerns ends "(Concerns) - S5 Next", labelled "No", so a
  good school is "Yes" almost only when Ofsted chose a graded inspection: in the test windows 93.2% of the good-school
  Yes rows come from graded visits and the kind alone scores 0.769 (0.511 before the change of practice). The fit says
  "direct", and the use case names a ranking of every row while a quarter of test rows (reinspections, other phases)
  are outside Ofsted's stage-1 ranking.
* **Reopens:** issue 7 (A, label as recorded; Andrej, 2026-12-09). Its numbers reproduce exactly (2,129 / 1,587 /
  489 days / 35.1% / 1,585 rows at 35.0%).
* **Experiments:**

  | Measure | Recorded | Second round |
  |---|---|---|
  | Kind alone, good schools | 0.776 (issue 1, all rows, before issue 2) | 0.769 test windows; 0.526 if "(Concerns)" = Yes |
  | Nine-window LightGBM | 0.690 | 0.690 shipped; 0.647 with "(Concerns)" = Yes |
  | AUC by group (test) | not recorded | 0.653 previously good/outstanding, 0.601 others |
  | Rows outside stage-1 scope (test) | not recorded | 25.8% of rows, 19.9% Yes, 41.5% of the Yes |
  | Model score predicting Ofsted's choice | not recorded | 0.536 |

* **Options:**

  | | Option | Effect |
  |---|---|---|
  | A | Label as recorded, fit direct (implemented) | no change; "direct" overstates the fit |
  | B | Label as recorded; `fit="approximate"`; `fit_reason` names (a) the label's dependence on the kind for good schools, (b) the rows outside the risk ranking (statutory reinspections, other phases), (c) the missing performance data; reword `use_case`; kind-alone and subgroup AUCs in the notes | no data change |
  | C | Count "(Concerns) - S5 Next" as Yes | 22.4% Yes, 0.647; kind no longer predicts it (0.526), but 64.9% of such visits with a later grade were good or outstanding |
  | D | Label a "(Concerns)" visit by the next graded inspection | median 489 days delay, 542 with none; double-counts the later grade |
  | E | B, and keep only previously good/outstanding routine inspections | 74-82% of rows; a task change in its own PR |

* **Recommendation:** B. Both sides moved to it; C and D replace a recorded outcome by one of our making (USE-5).
* **Reflection:** a question nobody asked (evidence missing): issue 7 asked whether the label had arrived, issue 1
  measured the kind only as a feature, and the first panel settled "direct" before the label or the population were
  measured; the population note the first practitioner asked for was lost ("harmless for AUC", a metric-specific
  argument).
* Ofsted's earlier assessment (a year or more before the visit, against our term start) is **a note, not a fourth
  gap**: the term start is the stated prediction point, the features at it are those of Ofsted's assessment plus at
  most a few later visits, and USE-8's list does not name it; the practitioner himself asked only for a note.

**N2. Remove `Selection Bias` now that the selected rows are gone (issue 8 falls)?**

* **Problem:** the marker and `fit_reason` name the 851 exempt-school inspections, which issue 2 dropped.
* **Reopens:** issue 8 (B, marker stays; Andrej, 2026-12-09, mark "ok" = as implemented).
* **Options:** (a) keep, recording a new ground (the label's dependence on the kind, or the 453 rows whose
  `latest_visit_kind` is an exempt visit); (b, implemented in danish_ed_triage_30day_mortality and
  ed_uti_urine_culture_prediction) remove the marker, `fit_reason` stops naming the dropped rows as a selection;
  (c) keep as implemented with no ground.
* **Recommendation:** b. Every planned routine inspection is a row; the label's dependence is named by N1's fit, and
  a feature value is not a row selection (selection.md, "No marker when").
* **Reflection:** the decision kept the marker on the day its rows left; no new fact was recorded.

**N3. Read-later `total_pupils` and `idaci_quintile`: keep with a note, or lag?**

* **Problem:** in the 2019/20+ files (every test row) the two columns are the school's snapshot up to a year after the
  visit, and they change (LEAK-10, Must: out "unless the data shows they did not change"). No curator decided them.
* **Experiments:** the tables above.
* **Options:** (A) keep, with a `Potential leak, kept on purpose:` note and the numbers (read-later adds +0.0017 AUC,
  within noise); (B) lag: the school's value in the newest earlier file read, missing where none (71-74% of test rows
  keep a value; 0.6887 vs 0.6904, same log loss); (C) blank on the 2019/20+ rows (0.6832); (D) join the DfE January
  census by URN (the clean fix, more work).
* **Recommendation:** B. It meets LEAK-10's Must at no measurable cost and needs no exception; precedents measured
  before keeping (hotel_booking_demand, house_sales, fremtpl2). A is the reasonable alternative (no measurable leak);
  under USE-8 a kept potential leak would not change the fit.

**Changes without a decision (data, needs a rebuild)**

* CLEAN-21 maps: `latest_visit_outcome` old wordings to the new ("Yes - improving (good/outstanding)" -> "School
  remains Good/Outstanding"; the two "taking effective action" texts and the "not taking" pair to one each);
  `admissions_policy` "Comprehensive"/"Modern" -> "Non-selective", "Not collected" -> missing; `region` "Yorkshire and
  The Humber" and `faith_grouping` "Other faiths" to one spelling.

**Not issues (notes only)**

* The residual fast-report selection after the 2-month gap (1-4 points of Yes rate, largest at September cutoffs):
  a sentence in the splits comment; split auditor and both sides recommend keeping the gap.
* Latest-visit history coverage (2% of 2015/16 rows, 34% of 2018/19, 71-78% of the test years): a blank means "not in
  the files" in early training rows and "no visit" in test; a sentence in the notes and splits comment. Nobody
  recommends a look-back or a later start.
* Task gamer: weekday/day of year +0.005 (USE-3 prediction point: day counts run to the actual start date, partly
  legitimate), counts over all rows +0.002 (test-set statistics), absolute dates +0.002, row id 0: all at the noise
  floor; the definition has no `Potential leak, kept on purpose:` notes and no accepted warnings, so none is a known
  leak with a changed size. No new issue.

**Text fixes**

* Late reports: "8-16 graded reports a year ..., mostly inadequate" -> "at least 27 graded inspections of 2021/22-2023/24
  (9, 12, 6) are missing from the October files, 15 requires improvement or inadequate, 6 inadequate (a lower bound)".
* Conversion "1-2% from 2018/19" -> "0.8-2.1%"; gap months "0-10% Yes kept" -> add "one window keeps a single row".
* Files left out: name the October 2020 and October 2021 year-to-date files (nothing new in them).
* Notes: the 2,798 formerly exempt outstanding test rows (15.5%, AUC 0.569); Bournemouth, Christchurch & Poole beside
  the other local-authority changes; the prediction-point note (N1).
* `fit_reason`: drop "Exempt outstanding schools, inspected before 2020 only on risk concerns, are left out" as a
  selection reason (keep it in `row`/`changes`).
* Reconcile `data_tags = ("Spatial",)` with the record's tags.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Part 1: overlooked problems confirmed**

**O1. For good and outstanding schools the label mostly records Ofsted's choice of a graded inspection (P3/P4, USE-5 with USE-3)**

**Problem.** Since 2017/18 a short (ungraded) inspection that finds concerns no longer converts on the spot. It ends
"(Concerns) - S5 Next" and is labelled "No" (issue 7). So a good school that Ofsted's risk assessment sends to a short
inspection can almost never be "Yes", whatever the inspectors find. Its "Yes" mostly appears when the risk assessment
chose a graded inspection. That choice is the action issue 1 removed from the features. It comes back through the
label.

**Evidence** (rows whose previous grade is good or outstanding):

| Period | Rows | Yes, graded rows | Yes, short rows (shipped label) | Yes, short rows if "(Concerns)" counted Yes | Share of Yes from graded rows | Kind alone, ROC AUC, shipped label | Kind alone, "(Concerns)" = Yes |
|---|---|---|---|---|---|---|---|
| 2015/16-2016/17 | 5,245 | 37.5% (80) | 16.7% | 16.7% | 3.4% | 0.511 | 0.511 |
| 2017/18-2020/21 | 10,573 | 45.7% | 2.5% | 13.4% | 86.1% | 0.851 | 0.680 |
| test windows 2021/22-2023/24 | 14,691 | 19.9% | 1.2% | 16.7% | 93.2% | 0.769 | 0.526 |

* Before the change of practice the label did not depend on the kind (0.511). In the test windows, 93% of the
  good-school "Yes" come from inspections the risk assessment sent to a graded visit. Under the shipped label the kind
  alone scores 0.769.
* When "(Concerns) - S5 Next" counts as an adverse outcome, short inspections are 16.7% adverse against 19.9% for
  graded ones, and the kind carries almost nothing (0.526).
* In the test windows 1,267 "(Concerns)" visits are labelled "No", against 2,231 "Yes" in total. The shipped model
  ranks those visits at a mean percentile of 0.34-0.43, below the average row. It cannot tell them apart
  from the schools that are fine.
* Ofsted's stage-1 model predicts "the probability of a good school declining to 'less than good' at its next
  inspection" (gov.uk, Risk assessment methodology for good state-funded schools, withdrawn 2025-11-10). The page does
  not say how ungraded outcomes count.

**Effect on the task.** For about 80% of the test rows the benchmark scores the joint event "Ofsted chose a graded
inspection and the school failed it", not "the school is less than good". Without the kind as a feature, a model gains
by guessing Ofsted's scheduling choice from the same inputs Ofsted used. That is a weaker version of what issue 1 ruled
out (USE-3: the kind does not exist at the prediction point; here the label depends on it).

**Options:**

| | Option | What it does | Pro | Con |
|---|---|---|---|---|
| A | Keep the label (as decided in issue 7). Write the dependence into the notes. Set fit to approximate (USE-8). | no data change | the grade as Ofsted gave it | the label partly measures the action; "direct" overstates the fit |
| B | Count "(Concerns) - S5 Next" (and the outstanding equivalent) as "Yes": "less than good, or flagged by the inspectors for a graded inspection" | 22.4% Yes; nine-window LightGBM 0.647 (shipped 0.690) | the label no longer depends on the kind (0.526); every planned inspection is scored on what its inspectors found | a label Ofsted never gave as a grade; of the concern visits with a later grade, only 35% were later found less than good |
| C | Keep only the rows planned as graded (a rule on the planned kind, so LEAK-25 allows it) | about 6,500 test rows of good schools fewer | label as given | rows chosen by the risk assessment: the population the use case ranks is gone (`Selection Bias` for real) |

**Recommendation.** B, or A with fit approximate and a note if the curator wants only Ofsted's own grades. Do not keep
"direct" with no note.

**Reflection.** A question nobody asked. Issue 7 asked whether the label "had arrived yet". Issue 1 measured the kind as
a feature, and its own table holds this effect: the kind alone scores 0.776 on the good schools. Nobody read that
number as a property of the label. A rule is missing: USE-3 and LEAK-10 talk about inputs. Proposed wording for a
USE-5 or LEAK addition: "When the actor's decision changes which outcome can be observed (the kind of inspection,
test or review), check whether the label depends on that decision. Do this by scoring the decision alone against the
label. A label that the decision alone predicts measures the decision."

**O2. A quarter of the test rows are outside the risk model's scope, and they carry 41% of the positives (P3, USE-5, USE-8)**

**Problem.** Ofsted's stage 1 "applies to good primary and secondary schools only". It leaves out special schools,
pupil referral units (PRUs), nursery schools and alternative provision. Schools that require improvement, or that are
in a category, are reinspected by statute.

**Evidence:**

* Test windows: 18,005 rows, of which 13,359 (74.2%) are good or outstanding primary or secondary schools. The rows
  outside that scope are 19.9% "Yes", against 9.8% inside. They hold 41.5% of all "Yes".
* Nine-window LightGBM: 0.690 on all test rows, 0.653 on the rows whose previous grade is good or outstanding, 0.601 on
  the other rows. Mixing the two groups adds about 0.04 of ROC AUC that comes from the gap between them (the previous
  grade), not from ranking within the group the use case ranks.
* In the first round the domain practitioner asked for "a note [that] only the good/outstanding rows are the risk
  decision" and called the mix "harmless for a ranking metric". The note is not in `curation_comments` or `fit_reason`,
  and the measurement says the mix is not harmless.

**Options:**

* A: keep all rows and add the note, with the fit approximate (cheap).
* B: keep only the previously good or outstanding rows, about 81% (a rule on the previous grade, which is known
  beforehand). This follows Ofsted's population more closely; the first academy inspections need a rule of their own.
* C: B, and also leave out special schools, PRUs and nursery schools: exactly stage 1's scope (74%).

**Recommendation.** A at least. B if the curator wants the "direct" fit to hold.

**Reflection.** The evidence was misread. A metric-agnostic severity argument was dismissed with "harmless for AUC". The
practitioner's own requested note was lost between the panel and the mediator's change list.

**O3 (small). The test windows hold 2,798 formerly exempt outstanding schools that no model can rank, and dropping the exempt rows removed their closest training analogue (P6, note)**

* Rows whose previous grade is outstanding and more than 6 years old are 15.5% of the test rows, at 9.6% "Yes". The
  shipped model scores them at a mean ROC AUC of 0.569 and predicts 0.057 on average.
* With the 851 exempt rows put back, those numbers are 0.583 and 0.069. The overall mean is 0.6953 against 0.6904.
* This is documented in neither the notes nor issue 2, although the split auditor saw "formerly exempt outstanding
  schools back in rotation".
* Recommendation: a sentence in the notes. It does not reverse issue 2 (see the table).

**Gaps looked at and found sound**

* Timing as a disguised risk decision: `days_since_previous_inspection` alone scores 0.511 on the test rows of
  previously good schools. Early inspections in 2015-2020 (2-3 years, 30.7% Yes) are 137 rows. No proxy of the action
  here.
* Read-later school characteristics: the share of missing pupil numbers, IDACI quintiles and opening dates does not
  depend on the label in any year. The type of education shows no post-outcome academy-conversion signal.
* Files: the October 2020 and October 2021 files hold only the first weeks of the next year (1 and 1,029 rows). No
  file the definition skips holds a late report of an inspection it reads ("not_in_read" 0). The 2024/25 and later
  files are disjoint, as the notes say.
* Prediction point against the history feature: a history visit published during a test term but before that row's
  start date is used. Concern visits are followed by the next inspection a median of 489 days later, so this barely
  happens. Not a finding.
* `local_authority` has the largest gain (0.26 in the newest window). It is known beforehand and not a leak.
* Record against definition: `data_tags = ("Spatial",)` in `dataset.py`, while the record's tags list no Spatial. This is
  metadata drift to reconcile.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 7: non-converted short inspections stay "No" | Andrej, 2026-12-09 | the label then depends on the kind chosen by the risk assessment (O1); the "(Concerns)" visits are adverse findings | reproduced the answer's table; kind-alone AUC under both labels; label B scored | 2,129 / 1,587 (74.5%) / median 489 / 35.1% / 1,585 rows at 35.0%: all reproduced exactly (35.0% / 35.02%); kind alone 0.769 vs 0.526 | **weakened** | USE-5, USE-3, LEAK-25 |
| 2: drop all 851 exempt rows | Andrej, 2026-12-01 | they are the only training analogue of 2,798 formerly exempt test rows; option A was confirmed on 94 of 94 rows | nine windows with the 851 rows back (the 144 as "No") | 0.690 vs 0.698 recorded; mine 0.6904 vs 0.6953; formerly exempt subgroup 0.569 vs 0.583 | **stands** (cost about 0.005; note O3) | LEAK-25 |
| 5: add `Outdated` | Andrej, 2026-12-01 | none of substance | precedents and SEL-18 read | as recorded | **stands** | SEL-18 |
| 6: DfE performance data later | Andrej, 2026-12-09 | the deployed model reads them; the fit should say so | release dates re-checked: KS2 revised school level mid-December (gov.uk: 12 Dec 2024, 11 Dec 2025); KS4 provisional October / revised February (not re-fetched); no tables for 2019/20 and 2020/21 | matches the answer | **stands**; with O1 and O2 the fit is better called approximate | USE-8 |
| 8: keep `Selection Bias` | Andrej, 2026-12-09 | the fact it named is gone from the rows | O1: in the test windows the observed label of good schools is filtered by Ofsted's choice of kind | none recorded | **stands, on another fact**: the stated reason (rows no longer present) is weak; O1 gives the marker a real fact | SEL (Selection Bias) |
| H / split: nine term windows, 2-month gap, publication filter | Andrej, 2026-11-30 / 12-09 | all windows are after COVID-19 | rebuilt the windows | test 1,376-2,702 rows, training 21,794-36,613: matches the README | **stands** | SPLIT-12, SPLIT-15 |
| 1: planned kind not a feature | Andrej, 2026-12-01 | none; O1 shows the same action re-enters through the label | kind alone vs label | 0.776 (good schools, before issue 2) vs mine 0.769 (test windows) | **stands** (and argues for O1's fix) | USE-3 |
| 3: 2-month gap | Andrej, 2026-12-01 | costs 0.002 of AUC | not re-run; the mechanism and numbers (first round) are consistent with the late-publication counts | not re-run | **stands** | SPLIT-10 |
| 4: ship Sep 2015 to Jul 2024 | Andrej, 2026-12-01 | the label is retired | not re-run (99.56% agreement first round) | n/a | **stands** | SEL-18, USE-5 |
| metric: fallback ROC AUC | Andrej, 2026-12-09 | BIT's capture at 10%/20% | n/a | n/a | **stands** | MET-7 |
| fit = "direct" (not argued as an issue) | first panel | O1 + O2 + missing performance data | as O1, O2 | n/a | **weakened**: approximate fits the measurements | USE-8 |
| verdict ship | Andrej, 2026-12-09 | O1 | as above | n/a | **stands as a keep, the label and fit open** | |

**Issue 7, weakened**

**Case.** Under option A the label of a good school depends on the kind of inspection Ofsted chose (O1). The
"(Concerns) - S5 Next" visits are the inspectors' own adverse finding, and in the test windows they are 57% as many as
the positives.

**Evidence.** The answer's numbers hold exactly. The answer was right that the label "has arrived". It did not ask what
that label measures, and the kind-alone table above shows it.

**Options.**

* A as decided, with a note and fit approximate.
* B: "(Concerns)" visits counted as "Yes" (Yes 22.4%, LightGBM 0.647, independent of the kind).
* C: rows planned as graded only (rejected: selected by the risk assessment).

**Recommendation.** B, or A with the note and approximate fit.

**Reflection.** A question nobody asked. A rule is missing (see O1).

**Fit "direct", weakened**

**Case.** `fit_reason` says the rows and features mirror the risk assessment. Two measurements say otherwise. O1: the
label depends on the action for about 80% of the test rows. O2: 26% of the test rows are outside stage 1's scope and
add about 0.04 of AUC. The performance data that the deployed model reads is also missing (issue 6).

**Options.** Approximate with these three named, or remove O1 and O2 by changing the label and the rows.

**Recommendation.** Approximate, unless both O1 B and O2 B are applied.

**Reflection.** The evidence was misread: USE-8 was settled once the kind was dropped, before anyone measured the
label or the population.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Position: ship. The rows, the split and the label hold. Two concessions: `fit` should become approximate, and the
reason recorded for issue 8 has fallen. Three of the panel's findings need only notes; none needs a task change.**

**1. The split stands (H, issue 3, split sign-off): three panellists rebuilt it independently**

* **Evidence.**
  * The devil's advocate, the claim auditor and the split auditor each rebuilt the shipped frame and the nine windows
    and got identical results: 39,800 rows; test windows of 1,376-2,702 rows; training sides of 21,794-36,613 rows
    (54.8%-92.0%).
  * Each training side holds only rows that started at least 2 months before the cut and were published before it.
  * No test row's previous inspection falls inside its own window. The minimum gap is 196 days (task gamer).
  * The task gamer found no exploit above noise. The best was +0.005 from the weekday and day of year, which is
    partly legitimate.
  * The split auditor's residual "fast-report" selection is 1-4 points of Yes rate on 600-1,400 of 22-37k training
    rows. His own recommendation is A: keep the 2-month gap.
* **Rules.**
  * SPLIT-14 (Must): every training side is above half the rows.
  * SPLIT-15 (Must for the newest window): the newest window is included, and each term appears three times.
  * SPLIT-33 (Should): 9 of 9 splits.
  * SPLIT-12 (Should): the horizon is one term, our stated assumption.
  * SPLIT-10 (Should): the publication filter meets the rule, and the gap goes beyond it as a measured choice.
* **Why it outranks the objections.** No reviewer proposes another split. The alternatives (C, `label_known_by`, a
  3-month gap) remove a bias the auditor himself calls small and not a shortcut on the test rows.

**2. Issue 7, the label: keep A (Ofsted's recorded outcome). Concede that the fit should be approximate, with a note**

* **What I concede (O1).** For good schools, the label depends on the kind of inspection Ofsted chose. In the test
  windows, the kind alone scores 0.769, and 93% of good-school Yes rows come from graded visits (the domain practitioner's log  gives 0.931). Option A did not measure this.
* **Why the label itself stays.**
  * USE-5 (Must) asks for the outcome the actor acts on, checked against how the source builds it. Under the law, a
    school whose short inspection does not convert keeps its grade. "No" is therefore the outcome Ofsted recorded,
    not an assumption we added.
  * The proposed fix, option B, puts a weaker label in its place. It turns the 1,267 test-window "(Concerns) - S5
    Next" visits into Yes. Yet of the concern visits that later had a graded inspection, only 35.1% were found less
    than good (reproduced exactly by the devil's advocate and the claim auditor). About two of every three new
    positives would be schools that Ofsted later graded good or outstanding.
  * Under that label the model scores lower: 0.647 against 0.690 over the nine windows. Its top-10%
    and top-20% capture on good schools drops from 26%/39% to 17%/30%.
  * Option C, labelling by the next graded inspection, counts one grade twice. Its label arrives a median of 489 days
    later, and 542 visits have no later grade.
* **Why the dependence does not let the model cheat.**
  * The shipped model's score predicts Ofsted's graded-or-ungraded choice at only 0.536 on good schools.
  * The one feature that predicts the choice, the time since the previous inspection (0.696), predicts the label at
    0.487.
  * So the model is not learning the scheduling decision. The effect is a property of the label, and a note covers it.
* **Mildest remedy.**
  * Set `fit="approximate"`.
  * Name the gap in `fit_reason`: a good school can be "Yes" only if Ofsted chose a graded inspection, and the
    performance data are missing (issue 6).
  * Put the kind-alone figures (0.769 under the shipped label, 0.526 with "(Concerns)" counted as Yes) in the target
    bullet.
  * USE-8 (Must) defines approximate as "a stand-in with a known gap, named as such", and this matches. The domain
    practitioner (option A), the devil's advocate (his fallback) and I all land here. It changes no row.

**3. Rows outside Ofsted's stage-1 scope (O2, claim auditor 1, domain practitioner gap 2): keep the rows and add a note**

* **The facts.**
  * 25.8% of test rows fall outside "good primary or secondary" schools: reinspections after RI or inadequate, other
    phases, and schools with no previous grade.
  * These rows are 19.9% Yes, against 9.8% inside, and they hold 41.5% of the Yes rows.
  * ROC AUC is 0.690 on all rows, 0.653 on good schools and 0.601 on the others.
* **Why the rows stay.**
  * The use case as written is "ranks the schools due an inspection by the risk of a poor outcome, to inspect the
    riskiest first". That is wider than stage 1: a reinspection of an RI school is still an inspection whose outcome
    Ofsted wants to foresee. The domain practitioner calls it "still a real 'how risky is this inspection'
    ranking" and recommends A. The claim auditor's mildest remedy is also a rewording, not a restriction.
  * Within each group the task is far from trivial: 0.601-0.653, and the previous grade alone scores 0.62.
  * Restricting the rows would change the task, and a task change goes into a PR of its own.
* **What I concede.**
  * The first-round practitioner asked for this note and it was lost.
  * "Harmless for AUC" was the wrong argument (metric-agnostic severity).
* **Fix.**
  * Reword `use_case` and `fit_reason`: the risk-assessment ranking covers good and outstanding schools, and the
    reinspections are the same question asked on a statutory timetable.
  * Add the two subgroup AUCs to the notes.
  * Rule: USE-8 (Must), with the remedy ladder (a note before a row change).

**4. Issue 2, dropping all 851 exempt rows, stands**

* **Evidence.**
  * The rule reads `inspection_type`, not the grade.
  * The devil's advocate put the 851 rows back and measured 0.6953 against 0.6904. The formerly exempt subgroup
    scores 0.583 against 0.569.
  * The devil's advocate and the precedent checker both judge the decision consistent: LEAK-25 as amended, and
    caracas_cervical_cancer and danish_ed_triage_30day_mortality, where rows were dropped by a rule that does not
    read the label.
* **Rule.** LEAK-25 (Must).
* **Why it outranks the objection.** 0.005 of AUC is a small price for a training side free of rows that the risk
  assessment selected. "Safer that way" is a weighing the rule allows.
* **Accepted.** O3's sentence on the 2,798 formerly exempt test rows (15.5%, ROC AUC 0.569) goes into the notes.

**5. Issues 1, 4, 5, 6 and the metric stand: every panellist agrees**

* **Issue 1, the planned kind stays out (USE-3, Must).**
  * The kind alone scores 0.744; LightGBM without it scores 0.702.
  * The precedent checker finds it consistent with lending_club and bondora, and asks only for a rule line,
    raised with bondora's cross item.
* **Issues 4 and 5, ship to July 2024 with `Outdated` (SEL-18, Should).**
  * The overall grade agrees with "any key judgement 3/4" on 99.56% of 11,711 inspections.
  * Precedents: protein_model_quality_rf_pcp, and bcsc_risk_estimation, the same curator's call.
* **Issue 6, the DfE performance data later.**
  * The devil's advocate re-checked the release dates (KS2 revised mid-December 2024 and 2025) and they match.
  * Precedents gusto_i_mi_mortality and meituan_food_delivery_time ship as direct without the actor's richer inputs.
  * If point 2 makes the fit approximate, the missing data are named there, and the issue needs nothing more.
* **Metric: fallback ROC AUC (MET-7, Should).**
  * BIT reports two cut-offs (10% and 20%), so no single k is fixed.
  * The domain practitioner agrees that a threshold-free ranking score is right.

**6. Issue 8, `Selection Bias`: I concede the recorded reason. The marker stands only if it is grounded on O1**

* **What I concede.**
  * The CC line keeps the marker for rows that are no longer in the data.
  * danish_ed_triage_30day_mortality and ed_uti_urine_culture_prediction removed theirs in exactly that situation
    (precedent checker).
  * Andrej's mark was "ok", which means "as implemented". It was not an argued departure.
* **What could keep it.** selection.md lists "objects picked for measurement when the use case predicts for the
  objects that were not picked" (sdss_17). That is O1: Ofsted picks which good schools get a graded measurement, and
  the use case predicts for all good schools.
* **Fix.** Keep the marker with that fact written in `fit_reason`. This fits point 2's approximate fit: USE-8 says a
  selection the setting does not share is a known gap. If the curator does not read O1 as a selection, remove the
  marker (precedent checker option b).
* **The other candidate fact.** The 453 rows whose `latest_visit_kind` is an exempt visit are a feature value, not a
  row selection. They do not carry the marker.

**7. Fixes conceded that need no decision (text and cleaning)**

* **The late-report sentence is refuted.**
  * The data show at least 27 missing graded inspections (9, 12 and 6 by year): 15 RI or inadequate, of which 6 are
    inadequate. That is not "8-16 a year, mostly inadequate".
  * Also restate "1-2%" as "0.8-2.1%".
* **Cleaning (CLEAN-21, Should).**
  * Map the old wordings to the new ones in `latest_visit_outcome`: "Yes - improving (good/outstanding)" becomes
    "School remains Good/Outstanding", and the two "taking effective action" texts become one.
  * In `admissions_policy`, "Comprehensive" and "Modern" become "Non-selective", and "Not collected" becomes missing.
  * In `region` and `faith_grouping`, unify the case and plural variants. These are the column auditor's problems 2-4.
* **Metadata drift.** Reconcile `data_tags = ("Spatial",)` with the record's tags.
* **Read-later pupils and IDACI (LEAK-10, Must).** Keep both with a `Potential leak, kept on purpose:` note and the
  measured numbers: a falling roll scores 0.557-0.591 on a selected set of 1,107 inspections, and before and after the
  visit cannot be told apart. This is the column auditor's A. Option B (lag them) remains for the curator if he reads
  LEAK-10 strictly.
* **Splits comment.** Add the residual fast-report bias (point 1), and add that the history features cover 2% of
  2015/16 rows against 71-78% of the test years, so a missing history means something different in training and in
  test (split auditor note 2, blind reviewer 1).

**Rebuttal to the critic (2026-12-12)**

We agree on far more than we dispute: the split, issues 1-6, the metric and every text and cleaning fix. Two points
are still in dispute: which option issue 7 should recommend, and one of the four gaps the critic gives for the fit.

**1. Label measures Ofsted's choice (issue 7)**

* **What I concede.** I concede the fact, A as the floor, and a curator issue that reopens issue 7.
* **What I dispute.** I dispute B as the recommendation.
* **Why B is worse.** Of the concern visits that had a later graded inspection, 64.9% were found good or
  outstanding. So B would turn about two "No" outcomes into "Yes" for every real decline among the 1,267 test rows.
* **What B costs.** Under B:
  * capture at the top 10% and 20% falls from 26% and 39% to 17% and 30%;
  * ROC AUC falls from 0.690 to 0.647.
* **The low ranks are not an error.** The critic reads the 0.34-0.43 mean percentile of the concern visits as the
  model "learning that flagged schools are safe". On the label, it ranks them correctly: those visits did keep their
  grade.
* **The model is not learning the decision.** Its score predicts Ofsted's choice of a graded inspection at only
  0.536.
* **Rule.** USE-5 (Must) prefers the outcome the source records over a label of our own making. Under B, a third of
  the positives would be right and two thirds wrong.
* **My recommendation.** A, with the note and `fit="approximate"`. B stays a row of the issue.

**2. A quarter of test rows outside the ranked population**

* I agree with the critic's remedy: reword `use_case` and `fit_reason`, add the subgroup ROC AUCs to the notes, and
  change no data.
* Restricting the rows is the curator's option, in its own PR.

**3. `fit="direct"` falls**

* **Agreed.** I concede the fit becomes approximate, and I concede gaps (a), (b) and (c).
* **Gap (d), the prediction point, I dispute as a gap.**
  * The term start is the prediction point the definition states.
  * The risk assessment ranks the schools due an inspection.
  * The domain practitioner's own recommendation was "name it in the notes; this is a weighing, not a change". It
    does not make the fit approximate.
  * A sentence in the notes is enough.

**4. Issue 8: `Selection Bias`**

* **Conceded, and I withdraw the re-grounding I proposed in point 6.**
  * Every planned routine inspection is a row: 0 rows were dropped for their outcome.
  * What remains is a property of the label, and USE-8 puts that in `fit_reason`, not in a marker that describes
    which rows were selected.
  * selection.md's "no marker when the selection is how the label comes to exist" also applies.
* **Recommendation.** Remove the marker (b), as on danish_ed_triage_30day_mortality. `fit_reason` must stop naming
  the dropped rows as the reason.

**5. LEAK-10 on the read-later pupil count and deprivation quintile**

* **Conceded.**
  * No CC line decides the question.
  * The precedents (hotel_booking_demand, house_sales, fremtpl2) measured the field masked against kept before
    keeping it.
* **The step.** Run the masked-against-kept score on the nine windows, taking each school's value from the previous
  year's file. Then open a curator issue: keep, with the `Potential leak, kept on purpose:` note, or lag the two
  columns.
* **My expected recommendation.** Keep, because:
  * the measured signal is small (0.557-0.591 on a selected subset);
  * the direction is not established;
  * school size and deprivation are inputs the risk assessment holds.

**6. Cleaning and the meaning of the history features**

* Agreed: change the cleaning now, without a decision, and add the sentence on the history's coverage.

**7. Text the data refutes**

* Agreed. Add the single-row note on the gap months and the October 2020 and October 2021 files to my list of text
  fixes.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship after changes.** The task is real and not gameable (task gamer: best exploit +0.005, within noise).
But one decision is weakened on its substance (issue 7), one rests on a fact that is gone (issue 8), the fit
`"direct"` does not hold against three measured gaps, and one Must (LEAK-10 on read-later columns) has no decision.

**1. For good and outstanding schools the label measures Ofsted's choice of a graded inspection (issue 7 weakened; USE-5 Must, USE-3 Must)**

* Problem: since 2017/18 a short inspection that finds concerns ends "(Concerns) - S5 Next" and is labelled "No"
  (issue 7 A). A good school sent to a short inspection can then almost never be "Yes". The kind of inspection,
  dropped as a feature in issue 1 because it does not exist at the prediction point, comes back through the label.
* Evidence (previously good/outstanding rows):

  | Period | Yes, graded rows | Yes, short rows | Share of Yes from graded rows | Kind alone AUC, shipped label | Kind alone, "(Concerns)" = Yes |
  |---|---|---|---|---|---|
  | 2015/16-2016/17 | 37.5% | 16.7% | 3.4% | 0.511 | 0.511 |
  | 2017/18-2019/20 | 45.7% | 2.5% | 86.1% | 0.851 | 0.680 |
  | test 2021/22-2023/24 | 19.9% | 1.2% | 93.2% | 0.769 | 0.526 |

  DP: 1,267 test rows (15.6% of ungraded visits) end "(Concerns)" and are "No";
  35% of the concern visits with a later grade came out RI/inadequate (issue 7's own answer, reproduced exactly by
  the DA). The shipped model ranks those concern visits at a mean percentile of 0.34-0.43: below the
  average row, so the label teaches it that flagged schools are safe.
* Effect: for about 80% of the test rows the benchmark scores "Ofsted chose a graded inspection and the school failed
  it", while Ofsted's stage-1 model predicts "decline to less than good at the next inspection" (gov.uk methodology).
  Issue 7's answer asked whether the label had arrived (it has); nobody asked what it measures. The kind-alone 0.776
  in issue 1's own table was this effect, read only as a feature property.
* Remedy, mildest first: (A) keep the label, name the dependence in the notes and `fit_reason`, set fit approximate;
  (B) count "(Concerns) - S5 Next" as "Yes" (22.4% Yes, nine-window LightGBM 0.647 vs 0.690, kind alone 0.526: the
  label no longer depends on the kind). I ask for a curator issue reopening 7 with A as the floor and B as the
  recommendation; A as implemented with no note is not acceptable under USE-5.

**2. A quarter of the test rows are outside the decision the use case names, and carry about 40% of the positives (USE-5 Must, USE-8 Must; MET metric-agnostic severity)**

* Problem: `use_case` says Ofsted ranks "the schools due an inspection ... to choose which get a full graded
  inspection". Stage 1 covers good primary and secondary schools only; reinspections after RI/inadequate and first
  academy inspections are graded by statute; nursery, PRU, special and AP are out of stage 1's scope.
* Evidence: claim auditor: in the test years 74.2% of rows are good/outstanding primary or
  secondary (9.8% Yes, 58.5% of the Yes); reinspections are 16.7% of rows with 26.4% Yes and 35.5% of the Yes. DA:
  LightGBM 0.690 on all test rows, 0.653 on previously good/outstanding, 0.601 on the rest; DP: 0.700 vs 0.647. About
  0.04 of the headline AUC comes from separating the statutory group from good schools (the previous grade), not from
  ranking within the population the use case ranks. The first panel's DP asked for this note; it was lost between
  panel and mediator ("harmless for a ranking metric" is the metric-specific argument we do not accept).
* Remedy: reword `use_case`/`fit_reason` to say the risk ranking covers good/outstanding schools due a routine
  inspection and the statutory reinspections are kept as the same question on a fixed timetable, with the subgroup AUC
  in the notes (no data change). Restricting the rows to previously good/outstanding (74-82%) is the curator's option,
  as its own task-change PR.

**3. `fit="direct"` falls (USE-8 Must)**

* `fit_reason` says the features are "what its risk assessment holds before a visit, without the performance data".
  Measured against USE-8's list, four gaps stand together: (a) the label depends on the actor's own decision (point 1,
  a label definition the sources do not settle: the stage-1 target does not say how ungraded outcomes count); (b) about
  26% of test rows are outside the ranked population (point 2); (c) the inputs stage 1 actually uses (performance,
  workforce census, complaints, Parent View) are missing: top-10% capture 26-28% vs BIT's 65% (DP; issue 6);
  (d) the prediction point is later than Ofsted's: the assessment runs "in time for the start of the third school year
  after the most recent inspection", often a year before the visit, while rows are scored at the term start (DP).
* No curator decided `direct`: the first panel settled it as soon as the kind was dropped, before anyone measured the
  label or the population (the first panel's decisions). Precedents for approximate on a label the sources do not settle:
  differentiated_thyroid_cancer_recurrence, diabetes_3 (USE-8 Cases).
* Remedy: fit approximate, with (a)-(d) named in `fit_reason`; direct only if point 1 B and the population restriction
  of point 2 are both applied.

**4. Issue 8: `Selection Bias` kept on a fact that is no longer in the data (selection.md "Selection bias", "No marker when"; USE-8)**

* The CC line and `fit_reason` justify the marker by the 851 exempt-school inspections "inspected before 2020 only on
  risk concerns". Issue 2 B dropped all 851. The stated reason is gone.
* Precedent (precedent checker): danish_ed_triage_30day_mortality (Lennart, 2026-12-01) removed the marker the day its
  selected cohort left; ed_uti_urine_culture_prediction removed it because "the selection is how the label exists".
  Ofsted's is the first of Andrej's own calls where the selected rows are absent: a cross-curator pair with no stated
  distinguishing fact.
* What remains is not a row selection: every planned routine inspection is a row, whatever its kind (claim auditor:
  0 planned routine rows dropped on outcome). The residual effect is point 1, a property of the label, which belongs in
  `fit_reason` (USE-8), not in a row-selection marker. The 453 rows whose `latest_visit_kind` is an exempt visit are a
  feature value, not a selection of rows.
* Remedy: a curator issue with (a) keep and record the new ground (point 1 or the 453 history rows) or (b) remove, as
  on danish_ed_triage; I recommend (b), and in either case `fit_reason` must stop calling the dropped rows the reason.

**5. Read-later pupil count and deprivation quintile: a LEAK-10 Must with no decision (LEAK-10 Must; precedents measured first)**

* In the 2019/20+ files (every test row) `total_pupils` and `idaci_quintile` are the school's snapshot at the file's
  year end, up to a year after the visit. The same September 2021 inspection has a different pupil count in 71 of 76
  cases and a different quintile in 6 of 76 between the Oct 2021 and Oct 2022 files.
  LEAK-10 puts attributes looked up after the outcome out "unless the data shows they did not change": they change.
* The mechanism exists (parents leave after a poor report): relative pupil change is a median -1.3% to -1.5% for Yes
  against 0.0% for No in the 2023 and 2024 files, AUC of a falling roll 0.557 / 0.591 (1,107 inspections,
  a selected subset; before/after not separable). The record tags `Features: Read Later` but no CC decides it, and the
  precedents that kept a read-later field measured masked against kept first (hotel_booking_demand ADR, house_sales,
  fremtpl2 BonusMalus).
* Remedy: the masked-against-kept score on the nine windows (each school's value from the previous year's file), then a
  curator issue: keep with a `Potential leak, kept on purpose:` note and the number, or lag the two columns (column
  auditor B). Blanking (C) would drop both columns on every test row and is too strong.

**6. Feature cleaning and history meaning drift (CLEAN-21 Should; notes)**

* `latest_visit_outcome` ships one outcome under two wordings by year: "Yes - improving (good)" (2015/16-2017/18,
  8.7% Yes) and "School remains Good" (2017/18 on, 6.7% Yes), the "(outstanding)" pair, and the two monitoring texts
  ("Taking effective action ..." to 2020/21, "Leaders and those responsible ..." from 2020/21). Test windows hold both
  (1,893 rows in 2022/23 with the old one). `admissions_policy` "Comprehensive"/"Modern" exist only before 2018/19 and
  are "Non-selective" after; "Not collected" is a missing code; `region` and `faith_grouping` carry case/plural
  variants (column auditor problems 2-4). Remedy: map the wordings; change now without a decision.
* The history block means different things across the training years: filled for 2% of 2015/16 rows, 34% of 2018/19,
  71-78% of the test years (claim auditor), so a training blank is often "not in the files", a test blank "no visit"
  (blind reviewer 1, split auditor note 2; dropping the block costs 0.028). Remedy: a sentence in the notes and splits
  comment at least; a source-era flag or a fixed look-back is the curator's option.

**7. Text that the data refutes (claim auditor; record/definition drift)**

* "8-16 graded reports a year ... mostly inadequate" is wrong: 27 missing graded inspections (9 / 12 / 6), 15 RI or
  inadequate, 6 inadequate (22%); a lower bound. Rewrite with the numbers.
* "Conversion 1-2% from 2018/19": 0.8-2.1%. "0-10% Yes kept" in the gap months: one window keeps a single Yes row.
* The 2,798 formerly exempt outstanding schools in the test windows (15.5% of test rows, AUC 0.569 on them) and the
  Oct 2020/Oct 2021 files left out are not named in the notes (DA O3, column auditor).
* `data_tags = ("Spatial",)` in `dataset.py` but not in the record's tags: reconcile.

**Decisions I do not contest**

Issue 2 (drop 851 exempt rows: cost 0.005, LEAK-25), issue 5 (`Outdated`, SEL-18), issue 6 (performance data later,
as a decision; its gap belongs in the fit, point 3), issue 1 (kind out, USE-3), issue 3 (2-month gap; the residual
fast-report lean of 1-4 points the split auditor measured is small), issue 4 (ship 2015-2024), the nine term windows
and ROC AUC. They stand.

**Rebuttal (to the advocate's opening brief)**

Common ground: we now agree on most points. Both of us want `fit="approximate"`, with the label dependence, the
missing performance data and the population named. Both of us want the subgroup AUCs and the reworded
`use_case`/`fit_reason`. Both of us want the cleaning maps, the text fixes and the history-coverage note. Both of us
say the recorded reason for issue 8 has fallen. Point by point:

* **Advocate 1 (split stands): concede.** My brief did not contest it. The fast-report lean goes in the splits comment.
* **Advocate 2 (issue 7: keep label A, fit approximate): concede the floor, dispute the closure.**
  * I concede that B is not a clean label either. Only 35.1% of the concern visits with a later grade were found less
    than good. So "(Concerns) = Yes" measures "flagged", not "less than good". That is another label, not the stage-1
    target.
  * I move my recommendation to A with the approximate fit and the kind-alone figures in the target bullet. I keep B
    as an option for the curator.
  * I dispute two arguments the advocate uses to close the question:
    * The lower AUC under B (0.647 against 0.690) and the lower top-k capture are no argument for a label. A harder
      label is not a worse one, and the comparison scores each model on its own label.
    * "The model does not learn the scheduling decision" (0.536) is beside the point. The issue is what the benchmark
      rewards. A model that ranks a flagged good school high is scored wrong whenever Ofsted sent that school to a
      short visit. The shipped model ranks the 1,267 concern rows at a mean percentile of 0.34-0.43.
  * Issue 7 therefore stays a curator issue: the label as implemented plus the approximate-fit change, with B as an
    option. It is not "stands" (USE-5, USE-8).
* **Advocate 3 (keep the out-of-scope rows, with a note): concede.** It is the same remedy as my point 2. A row
  restriction stays the curator's option for its own PR.
* **Advocate 4 (issue 2 stands): concede.** I did not contest it. O3's sentence goes into the notes.
* **Advocate 5 (issues 1, 4, 5, 6 and the metric stand): concede.** Issue 6 needs nothing more once the approximate fit
  names the missing performance data.
* **Advocate 6 (`Selection Bias`, grounded on O1 via the sdss_17 case): dispute.**
  * In sdss_17 the objects not picked are not rows. Here every planned routine inspection is a row, short ones
    included: the claim auditor found 0 planned routine rows dropped on their outcome. What the kind changes is the
    label each row gets, not which rows exist.
  * That makes it the label-definition gap of USE-5/USE-8, already named by the approximate fit. A row-selection
    marker for it double-counts the fact and stretches the marker's meaning.
  * Against danish_ed_triage and ed_uti, keeping the marker needs a stated fact that sets this case apart. "The label
    depends on the actor's choice" is not a row selection under selection.md.
  * Recommendation unchanged: remove the marker (precedent checker b). The advocate's reading is option a. It is a
    weighing the curator can take, so this is a curator issue either way.
* **Advocate 7 (text and cleaning fixes; read-later columns kept with a note): concede the fixes, dispute the
  read-later step.**
  * LEAK-10 is a Must with an explicit test: "unless the data shows they did not change". The data shows the columns
    change (71 of 76 pupil counts). The only label link measured is on a selected subset of 1,107 inspections.
  * Every precedent that kept a read-later field measured masked against kept on the task first: hotel_booking_demand
    ADR, house_sales, fremtpl2 BonusMalus.
  * Writing a `Potential leak, kept on purpose:` note with no number on the shipped windows departs from those cases.
  * I ask the mediator to run that score: `total_pupils` and `idaci_quintile` replaced by the school's value
    in the previous year's file, or blanked where it has none, on the nine windows. Then it goes to the curator as an
    issue: keep with the note and the number, or lag the two columns.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict:** the counts, leak handling and split all hold on the data. Two claims are wrong in content:
- The use case says the risk ranking covers every row. It does not: about a quarter of the test rows, holding about 40% of the positives, are not ranked by Ofsted's risk model.
- The late-report sentence says the missing reports are "mostly inadequate". That is wrong.

Three claims are wrong only in small details (findings 3 to 5). Nothing refutes the leak handling, the split or the metric.

**Table**

| # | Claim (source) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 10 | 46,254 raw rows, six files (curation_comments) | count after `_load_raw` | holds | 46,254 | SRC |
| 12 | 39,800 rows; 21,200 short; 851 exempt; 5,602 monitoring/unannounced, 676 deemed graded; 1 without type; rows picked by planned kind, never outcome | recount from raw; check whether any planned routine row is dropped for its outcome | holds | 39,800; 21,200; 851; 5,602 / 676; 1. 0 planned routine rows dropped for lacking a grade or outcome | LEAK (selection on outcome) |
| 13 | 6,790 Yes (17.1%), 25% in 2015/16 falling to 10% in 2023/24; short-inspection conversion 35% / 29% / 8% / then 1-2% | recount by academic year | holds, with one small gap | 6,790 = 17.06%. Yes rate 24.8% → 10.1%. Conversion (all short inspections): 35.0%, 29.1%, 7.8%, then 0.8-2.1%. 2018/19 is 0.9% and 2023/24 is 0.8%, slightly under "1-2%" | - |
| 13/61/62 | 2,129 "(Concerns) - S5 Next" visits; 1,587 later graded, median 489 days, 35% Yes; 1,585 shipped rows with that latest visit, 35.0% Yes | recount | holds | 2,129; 1,587; 489 days; 35.1%; 1,585 rows at 35.0% | - |
| 14 | 2,049 converted, 19,151 not; graded rows only: 20,649 rows, 32.9% Yes | recount | holds | 2,049 / 19,151; 20,649 at 32.88% | - |
| 15/32a | kind of inspection left out; the kind alone scores 0.732 (all rows); LightGBM without the kind ≈ 0.715 (stated as measured before the exempt rows were dropped) | on the shipped rows and splits: score the planned kind alone (training Yes rate per kind), and fit LightGBM (300 trees, lr 0.05) | holds in direction | kind alone 0.744 (per window 0.715-0.776); LightGBM without the kind 0.702 (0.663-0.742). The record gives 0.690 for the current rows. The kind alone still beats the full model: this is the reason for dropping it, not a leak in what ships | USE (prediction point) |
| 16 | the grade was retired September 2024 (Big Listen response, 3 Sep 2024); on the education inspection framework, "OE 3/4" matches "any key judgement 3/4" for 99.6% of 11,711 | web; recount on raw | holds | the gov.uk response is dated 3 Sep 2024. 11,711 inspections, agreement 99.56% | SEL (retired label) |
| 18 | 2021/22: 4,640 rows in the October file against 3,820 in August; inadequate reports take longest to publish (median 70-82 days against 44-55) | count rows; median delay per grade | holds | 4,640 against 3,820. Median days for inadequate: 82.5 / 83 / 69.5; for grades 1-3: 44-57. "70-82" rounds 69.5 up, and grade 3 reaches 57, not 55: trivial | LEAK-24 |
| 18 | "8-16 graded reports a year of 2021/22-2023/24 came out after the October file …, mostly inadequate ones" | match the "latest OEIF graded inspection" of `latest_inspections_as_at_31_October_2026` against the files read | **refuted in content** | 27 missing graded inspections: 9 / 12 / 6 by year (2023/24 is under 8). Grades: 6 inadequate, 9 requires improvement, 10 good, 2 outstanding. So 56% are Yes and 22% inadequate: Yes-rich, but not "mostly inadequate". This is a lower bound, because that file only shows each school's latest graded inspection | LEAK-24 (late labels) |
| 19/20 | same-inspection leaks and identifiers dropped; `publication_date` only used for the split | schema of the shipped  | holds | 26 features: no publication date, sub-judgement, URN or inspection type (schema read) | LEAK |
| (implied) | "previous inspection" features come before the row's inspection and were known at the prediction point | previous start against own start; a graded inspection of the same URN in between; the previous report's publication date | holds (2 rows minor) | 0 rows with previous start ≥ own start. 0 rows with a graded inspection in between. Where the previous inspection is in the files, the previous grade matches its row 100% (8,580 rows). 2 of those 8,580 rows had the previous report published on or after their own start, so its grade was not yet out | LEAK-? (known at the prediction point) |
| 22 | history coverage 2% (2015/16), 34% (2018/19), 71-78% (2021-23), 45% overall; only visits published before the start | recount; the `merge_asof` with `allow_exact_matches=False` on the publication date | holds | 2.0%, 33.6%, 70.9-77.7%, 44.7% | LEAK (time) |
| 23 | 1.7% have no previous inspection; `years_since_school_opened` present for 44% | recount | holds | 1.74%; 44.4% | - |
| 24/33 | 1 exact duplicate row | `duplicated()` on the shipped data | holds | 1. No two kept rows share URN and start date | DUP |
| 25 | 2,732 of 3,171 schools inspected twice in the 2015-19 file have different pupil numbers | recount on all rows of that file | holds | 3,171 / 2,732 | - |
| 25 (implied) | the end-of-year snapshot characteristics do not carry the label | in the test years, missing rate per feature by class; type mix by class | holds as far as tested | missing rates are nearly equal across classes: `idaci` 0.26% / 0.36%, `religious_ethos` 10.2% / 13.1%. Type does not track the label beyond its plausible effect. **Untested:** whether a school's type or size changed after a poor grade (forced academy conversion) between the visit and the snapshot. That needs the per-school snapshots of consecutive files | Features: Read Later |
| 26 | new local authorities: 71 / 215 / 191 rows | recount | holds | 71 / 215 / 191 | - |
| 27 | exempt rows: 851, 27% Yes, 144 without a grade, all before the test windows | recount | holds | 851; 27.3% (32.8% of those with a grade); 144; last start 2020-03-12 | SEL |
| 29/31/38/39/45 | nine term windows, test sizes 1,376-2,702, training on 21,794-36,613 rows (54.8-92.0%). Training rows started at least 2 months before the term and were published before it | read the splits against the matched rows | holds | sizes as stated. Training side = rows started before (cut − 2 months) and published before cut, for all 9 windows. Latest training start and publication date per window are under cut − 2 months and cut | SPLIT (temporal, label known on) |
| 29/32b | in the gap months "0-10% Yes kept against 7-16% of all rows" | per window: Yes rate of the gap-month rows already published at the cut, against all gap-month rows | holds, with one small gap | all gap-month rows: 7.0-16.4%. Published at the cut: 0-10.3%, except the 2022-09-01 window, which keeps 1 row (Yes, 100%). Rows started before the gap but still unpublished at the cut are 18-56% Yes, so the publication filter is needed | LEAK-24 |
| 30 | metric: fallback ROC AUC; BIT 2017 reports 65% / 87% caught in the riskiest 10% / 20%; no public evaluation | fetched bi.team; MET-2 computability | holds | the page (14 Dec 2017) gives 65% and 87% and names no metric. Every test window has both classes (9.3-17.5% Yes, 1,376 or more rows), so ROC AUC can be computed on each | MET-1/2/7 |
| 2/9 | use case: "Ofsted … ranks the schools due an inspection by the risk of a poor outcome … to choose which get a full graded inspection"; fit_reason: "the features what its risk assessment holds before a visit"; fit direct | read Ofsted's risk-assessment methodology; split the test rows by the population its model ranks | **partly refuted** | Ofsted's stage 1 covers *good primary and secondary schools only*, not nursery, PRU, alternative provision or special schools. Its stated purpose is to allocate graded against ungraded inspections among good schools (gov.uk "risk assessment methodology for good state-funded schools"). In the test years: 74.2% of rows are good/outstanding primary/secondary (9.8% Yes, 58.5% of the Yes). 16.7% are reinspections after RI or inadequate (26.4% Yes, **35.5% of the Yes**), which come on a statutory timetable and are not risk-ranked. 7.4% are good schools of other phases (6.8% Yes, 4.1% of the Yes). 1.7% have no previous grade | USE (use case named) / USE-8 (fit) |
| 33 | dataset check 0 errors, 0 warnings, 2 info |  | holds | as stated | - |
| 56-59 | issue 6 answers (performance-table release dates, no key stage 2 or 4 results for 2019/20-2020/21) | - | untested | not needed for what ships (the tables are not joined) | - |

**Refuted and untested, ranked**

1. **Use case and fit_reason cover more rows than Ofsted ranks (claims 2, 9; USE-8 direct).** Ofsted's ranking applies to good primary and secondary schools. About a quarter of the test rows (reinspections after RI or inadequate, and other phases) are not ranked by it. The reinspections carry 35.5% of the positives at a 26% base rate, so part of the AUC rewards separating reinspections from good schools.
   - The mildest remedy is to reword `use_case`/`fit_reason`: the ranking covers good and outstanding schools due a routine inspection, and the reinspections are kept as the same question on a statutory timetable. The fit then stays direct for the main population.
   - The other option is to restrict the rows to schools whose previous grade was good or outstanding, which leaves 74-82% of the rows. Then report the AUC on that subset next to the full one so the curator can weigh it.
   - The previous grade alone scores 0.62, so the reinspection share does not make the task trivial.
2. **Late-report sentence (claim 18) is wrong in content.** The data shows 27 missing graded inspections (9 / 12 / 6 by year), 56% Yes and 22% inadequate. That is not "8-16 a year, mostly inadequate". The count is a lower bound. The remedy is to rewrite the sentence with these numbers: "at least 27 …, 15 of them RI or inadequate". It does not change the split.
3. **Gap-month figure (claim 29, decision b): "0-10% Yes kept".** The 2022-09-01 window keeps 1 row, and it is Yes. The remedy is "0-10% Yes kept (one window keeps a single row)", or leave it as is.
4. **Conversion "1-2% from 2018/19" (claim 13).** The actual rates are 0.8-2.1%. A cosmetic fix.
5. **Previous grade not yet published for 2 rows (implied).** The previous inspection's report came out on or after the row's own start, so its grade was not yet known. This is negligible; no change is needed. A note is optional.
6. **Untested:** whether the end-of-year snapshot characteristics shift after a poor grade, for example a maintained school becoming a sponsor-led academy, or pupil numbers falling. The test would be to compare each school's characteristics across consecutive October files, inspection year against the year before, by label.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict**

No leak found that the definition must fix. The feature set matches the prediction point ("before an inspection, at
Ofsted's risk assessment"): every same-inspection field is gone, `publication_date` is not a model input (confirmed:
not in `feature_cols`), the history feature uses only reports published before the start date (0 rows with
`days_since_latest_visit` <= 0), and no derived number is negative. One open question on timing (the read-later
pupil count and deprivation quintile of the 2019/20+ files, which are every test row) and four cleaning problems
(category wordings that changed over the years and are shipped as separate levels).

**Files**

Every CSV in the warehouse folder against what `_load_raw` reads:

| File | Rows | Inspections | Read? | Reason given |
|---|---|---|---|---|
| 1 Sep 2015 - 31 Aug 2019 | 23,109 | 2015-09 .. 2019-07 | yes | |
| YTD 31 August 2020 | 3,248 | 2019-09 .. 2020-03 | yes | |
| YTD 31 October 2020 | 1 | 2020-09 | no | none in the notes; its one row is in the Aug 2021 file (0 rows not in the read files) |
| YTD 31 Aug 2021 | 1,032 | 2020-09 .. 2021-07 | yes | |
| YTD 31 Oct 2021 | 1,029 (77 with an inspection) | 2021-09 | no | none in the notes; 76 of the 77 inspections are in the Oct 2022 file; 1 is in no read file |
| YTD 31 Aug 2022/2023/2024 | 3,820 / 6,314 / 6,264 | | no | named: the October files hold all their rows (0 rows not in the read files) |
| YTD 31 Oct 2022/2023/2024 | 4,640 / 7,270 / 6,955 | | yes | |
| YTD Aug 2025, Oct 2025, Aug 2026, Oct 2026 | 5,543 / 21 / 5,010 / 3,336 | 2024-09 .. 2026-07 | no | named: no overall effectiveness |
| latest inspections as at 31 Oct 2026 | 21,926 | | no | named: snapshot copies |
| 2005-2015 xlsx | | | no | named |

Finding (minor, P5/notes only): the Oct 2020 and Oct 2021 "year to date" files are not named among the files left
out; they hold nothing new except one September 2021 inspection that the Oct 2022 file dropped. Remedy: one clause in
the "Files left out" bullet. No data change.

**Column table**

Known at prediction = before the inspection starts, when the risk assessment runs. "Read later" = the value is the
school's characteristic in the file's year-end snapshot (later files), months after the visit.

| Column | Meaning | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `ofsted_phase` | phase (Primary, Secondary, Special, Nursery, PRU) | yes | category, 5 levels, stable over years; dtype probe's `ordinal_like` is a false flag (nominal) | fine | CLEAN-14 |
| `type_of_education` | school type (community, academy converter, ...) | yes; snapshot, but 0 of 76 inspections changed between the Oct 2021 and Oct 2022 snapshots | category, same 21 levels every year | fine | LEAK-10 |
| `admissions_policy` | selective / non-selective | yes | category; **"Comprehensive" (2,027 rows) and "Modern" (96) occur only in 2015/16-2017/18 and become "Non-selective" from 2018/19 (Edubase to GIAS coding); "Not collected" (19) is a missing code** | cleaning problem | CLEAN-21, CLEAN-10 |
| `sixth_form` | has a sixth form | yes | category; "Not recorded" (4 rows) is a missing code | fine (4 rows) | CLEAN-10 |
| `designated_religious_character` | statutory religious character | yes | category; spelling variants ("Anglican" 1 vs "Anglican/Church of England"); "Unknown" kept by a stated choice; NaN 8-10% | fine | CLEAN-10 |
| `religious_ethos` | religious ethos | yes | category; "Unknown" jumps from 2 rows (2017/18) to 93-131 a year from 2018/19 while NaN is 10%; the check's rare-rate info is this | fine with note | CLEAN-10 |
| `faith_grouping` | faith group | yes | category; **"Other faiths" (9 rows, 2017/18 only) and "Other faith" (26)** are one level | cleaning problem (trivial) | CLEAN-21 |
| `ofsted_region` | Ofsted region (8) | yes | category, stable | fine | |
| `region` | government office region | yes | category; **"Yorkshire and The Humber" (362 rows, 2015/16 only) vs "Yorkshire and the Humber" (3,831)** | cleaning problem (trivial) | CLEAN-21 |
| `local_authority` | LA | yes | category, 158 levels; renamed or merged LAs: Bournemouth and Poole -> "Bournemouth, Christchurch & Poole" (from 2018/19, not in the notes), Northamptonshire -> North/West (from 2021/22), Cumbria -> Cumberland/Westmorland and Furness (from 2022/23) (both in the notes) | fine with note | CLEAN-21 |
| `idaci_quintile` | income deprivation quintile of the pupils' areas | read later in the 2019/20+ files (6 of 76 differ between the Oct 2021 and Oct 2022 snapshots) | numeric 1-5; order checked: Yes rate rises from quintile 1 to 5 in every file (e.g. 2023/24: 6.6% to 14.6%), so 5 = most deprived throughout | question (see problem 1) | LEAK-10 |
| `total_pupils` | number on roll | read later in the 2019/20+ files (71 of 76 differ between the Oct 2021 and Oct 2022 snapshots); per inspection in the 2015-2019 file | numeric; 43 zeros (40 PRUs, 3 special), unusual, not impossible: keep | question (see problem 1) | LEAK-10, CLEAN-11 |
| `inspection_start_date` | start of the visit | yes (planned date) | datetime; the time index | fine | |
| `previous_overall_effectiveness` | grade of the previous graded inspection | yes | ordered category Inadequate < RI < Good < Outstanding, order checked against the 1-4 codebook; NaN 0-2.4% (no previous inspection) | fine | CLEAN-14 |
| `previous_leadership_and_management` | same, leadership | yes | same | fine | |
| `previous_early_years_provision` | same, early years | yes | same; code 0 read as missing (6 rows); NaN 23-86% by year, highest for 2015/16-2017/18 rows whose previous inspection predates the EY judgement | fine | CLEAN-10 |
| `previous_sixth_form_provision` | same, sixth form or 16-19 | yes | same; two source headers merged by meaning | fine | |
| `previous_safeguarding_effective` | previous safeguarding judgement | yes | category Yes/No; NaN 100% in 2015/16, 93% in 2017/18, 48-60% from 2019/20 (judgement introduced Sept 2015, so only previous inspections after it have one); the check's rare-rate info is the 2.6% vs 4.9% "No", a real change | fine with note | |
| `previous_category_of_concern` | special measures / serious weaknesses after the previous inspection | yes | category, NaN filled "None" (meaning: no category) | fine | |
| `previous_inspection_same_school` | does the previous inspection relate to this school | yes | category; two source questions merged ("in its current form" in 2015-19 and 2022+ files, "URN of the current school" in the 2019/20 and 2020/21 files); "No" share 10-12% in 2015/16-2017/18, 16% in 2018/19, 22-28% after | fine with note | |
| `school_type_at_previous_inspection` | type at the previous inspection | yes | category; one "Value not Known" row | fine | |
| `latest_visit_kind` | kind of the most recent published visit before the start | yes (report published before the start date, `allow_exact_matches=False`) | category, our own derivation | fine | CLEAN-19, LEAK-34 |
| `latest_visit_outcome` | outcome of that visit | yes | category, 20 levels; **the same outcome under two wordings by year: "Yes - improving (good/outstanding)" for short inspections of 2015/16 to 2017/18 (896, 2,503, 1,002 a year) and "School remains Good/Outstanding" from 2017/18 on (0 before); monitoring outcomes "Taking effective action to tackle the areas requiring improvement" up to 2020/21 and "Leaders and those responsible for governance are taking effective action ..." from 2020/21**; dtype probe's `ordinal_like` is a false flag | cleaning problem (problem 2) | CLEAN-21, CLEAN-12 |
| `days_since_latest_visit` | start date less the latest visit's start | yes | numeric, 49 to 2,997 days, none <= 0 | fine | |
| `days_since_previous_inspection` | start date less the previous graded inspection's start | yes | numeric, 196 to 6,384 days; 17 rows whose latest visit is older than the previous graded inspection (a predecessor URN or a pre-2015 visit), harmless | fine | |
| `years_since_school_opened` | years since the opening date | yes | numeric, NaN 47-75% (opening dates recorded mostly for academies and new schools; stated) | fine | |
| `publication_date` | report publication | no (after the visit) | used only as `label_known_on`; not in `feature_cols` | fine | LEAK-12 |
| `requires_improvement_or_inadequate` | target | | Yes/No | fine | |

Missingness by label: no feature's missingness separates the classes beyond what its meaning explains;
the largest gaps (previous safeguarding NaN 61% No vs 46% Yes in 2022/23; `years_since_school_opened` NaN 48% vs 42%)
follow from which schools had a recent graded inspection or are academies, both known before the visit. Leak probe:
best single feature `latest_visit_outcome` 0.678, no exact copies across the nine windows.

**Problems, ranked (principles.md: validity before quality)**

**1. Question for the curator (P4, LEAK-10 "attributes looked up after the outcome"): pupil count and IDACI quintile of the 2019/20+ files are read up to a year after the visit**

Facts:
* In the later files the school characteristics are one value per school and file (0 of 22,609 school-file pairs with
  two values), and the same September 2021 inspection carries a different pupil count in 71 of 76 cases
  and a different IDACI quintile in 6 of 76 between the Oct 2021 and the Oct 2022 file. All test rows
  come from these files. The record names this (`Features: Read Later`, "Anomaly" bullet), but no decision on it is in
  `## Comments`.
* LEAK-10 puts out "attributes looked up after the outcome ... unless the data shows they did not change"; they change.
  The mechanism that would make it a leak is parents leaving a school after a poor report.
* Measured: for inspections in the Oct 2022/2023/2024 files whose school also has a row in the previous
  year's file (1,107 inspections, 307 Yes; a selected subset, mostly schools under monitoring), the relative pupil
  change from the previous snapshot is a median -1.3% to -1.5% for Yes against 0.0% for No in the 2023 and 2024
  files; AUC of the falling roll for Yes 0.557 and 0.591 (0.454 in the 2022 file). Whether the drop comes before or
  after the visit could not be told apart: the before/after split has 37 and 61 schools (AUC 0.43-0.57 either side).
  `total_pupils` alone scores 0.555 in the leak probe, mostly school size.

Options:
* A. Keep both with a `Potential leak, kept on purpose:` note giving the snapshot timing and the numbers above
  (the drift is small, its direction is not established).
* B. Lag them: take each school's value from the newest file published before the inspection (the previous year's
  snapshot where the school appears; else missing). Removes the timing question; costs coverage.
* C. Blank them for the 2019/20+ rows (LEAK-10's "late cells located: blanked"): this blanks every test row, i.e. drops
  both columns in effect.
* D. Join the DfE January school census (number on roll as at the January before the visit) by URN: the clean fix,
  more work (the record already lists the census as a later, richer version).

Recommendation: A, with the numbers. The test cannot show a mechanism (selected subset, before/after inconclusive),
the size and deprivation of a school are what the risk assessment holds in some form, and C removes two real
inputs on every test row. If the curator reads LEAK-10's "unless the data shows they did not change" strictly, B is
the mildest remedy that complies.

**2. Cleaning problem (P7, CLEAN-21 one encoding per column): `latest_visit_outcome` ships the same outcome under two wordings**

* Short inspections of good or outstanding schools: "Yes - improving (good)" (2015/16 to 2017/18 visits) and "School
  remains Good" (2017/18 on) never overlap except in 2017/18, the year the wording changed. The rows
  whose latest visit had them are 8.7% Yes (3,740 rows) and 6.7% Yes (2,508): the same outcome. Likewise "(outstanding)"
  / "School remains Outstanding" (3.7% / 2.8%).
* Monitoring of a requires-improvement school: "Taking effective action to tackle the areas requiring improvement"
  (to 2020/21; 1,237 rows, 33.9% Yes) and "Leaders and those responsible for governance are taking effective action
  ..." (from 2020/21; two texts, 112 and 170 rows, 27.7% and 33.5% Yes); the "not taking" pair the same way.
* Effect: the test windows of 2022/23-2023/24 hold both wordings (a 2017 visit still shows the old one: 1,893 rows in
  2022/23), so a model has to learn one outcome twice from disjoint years. Not a leak; a cleaning gap.
* Remedy: map the old wordings to the new ones (or both to a short common label: "remains good", "remains good,
  concerns, graded next", "taking effective action", "not taking effective action"), after checking the Ofsted notes
  that "Yes - improving (good)" means "remains good" (the Yes rates and the switch year say so; the codebook does not
  ship with the files).

**3. Cleaning problem (P7, CLEAN-21 / CLEAN-10): `admissions_policy` old codes**

"Comprehensive" (2,027 rows, 35.9% Yes) and "Modern" (96) exist only in 2015/16-2017/18; from 2018/19 the same
schools are "Non-selective" (the Edubase-to-GIAS recoding). No test row has them. "Not collected" (19 rows) is a
missing code. Remedy: map both to "Non-selective", "Not collected" to missing; state it in the "Codes" bullet.

**4. Cleaning problem (P7, trivial): case and plural variants**

`region` "Yorkshire and The Humber" (362, 2015/16 only) vs "Yorkshire and the Humber"; `faith_grouping` "Other faiths"
(9, 2017/18) vs "Other faith". Remedy: one spelling each. (`ofsted_region` already has one spelling, so the region is
not lost, but the column carries a training-only level.)

**5. Notes only**

* `local_authority`: Bournemouth and Poole became "Bournemouth, Christchurch & Poole" from 2018/19 (training years),
  not named beside the Northamptonshire and Cumbria changes. Mapping the old LAs onto the new ones is possible for
  Bournemouth/Poole and Northamptonshire (exact unions), not for Cumbria (split). Keep as is; add BCP to the bullet.
* The files bullet does not name the Oct 2020 and Oct 2021 year-to-date files (nothing new in them, see Files).
* `previous_inspection_same_school` merges two differently worded source questions (by file); the "No" share rises
  from about 11% to 22-28% from 2018/19; keep, one line in the notes.
* `religious_ethos` "Unknown" appears from 2018/19 (93-131 a year, 2 before): a recording change the check's
  rare-rate info points at; keep, one line.

Judgment record:

```text
Verdict: no column must go; ship after the cleaning fixes, or as is with notes.
Validity: LEAK-10 holds for every same-inspection field (dropped) and for the history features; question on the
read-later `total_pupils` / `idaci_quintile` (problem 1, recommend keep with a note); LEAK-12 holds (publication date
not an input).
Quality: CLEAN-21 departures in `latest_visit_outcome`, `admissions_policy`, `region`, `faith_grouping` (cheap, safe
fixes: map wordings); CLEAN-10 for "Not collected"; dtype probe flags (`ofsted_phase`, `latest_visit_outcome`
ordinal_like) answered: nominal, correct as category.
For the curator: problem 1 (timing of the snapshot columns), problem 2 (map the outcome wordings).
```

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: right, with notes**

The split mirrors the use case. Nothing I measured calls for a re-split; two notes, each with options.

**The tree (SPLIT-36)**

Collection type `Dated Event Log` (one row per inspection, its start date recorded).
* LOG.meets: the use case ranks the schools due an inspection before each term, i.e. cases after the data ->
  Order and windows step, time key the inspection start date.
* ORDER.order: yes, the order is recorded (a dated column, not rebuilt).
* ORDER.windows: yes, nine four-month windows fit above the floor.
* ORDER.small: no (39,800 rows, 9 windows; not a small table's three).
* Leaf **L-ORDER.windows**. The definition names `L-ORDER.windows` and ships a temporal split: same leaf, not forced,
  and the leaf is reached by other definitions already. Nothing for a reviewer here.

**Regime**

Known entities: 63-74% of the test schools of the three newest windows have a row in the training side (section 5); the inspectorate ranks schools it already knows, so a temporal split with recurring schools is the use
case (SPLIT-13), not a grouped one. No school has two rows in one test window (0 in each of the three newest).

**Windows, floor, count (SPLIT-14, SPLIT-15, SPLIT-33)**

| cutoff | test rows | Yes % | positives | test rows/day | train rows | train share |
|---|---|---|---|---|---|---|
| 2024-05-01 | 1,882 | 9.9 | 187 | 22.4 | 36,613 | 92.0% |
| 2024-01-01 | 2,236 | 9.3 | 209 | 18.5 | 34,493 | 86.7% |
| 2023-09-01 | 2,547 | 10.8 | 275 | 20.9 | 32,224 | 81.0% |
| 2023-05-01 | 2,040 | 10.0 | 203 | 16.6 | 29,550 | 74.2% |
| 2023-01-01 | 2,702 | 10.9 | 295 | 22.5 | 27,151 | 68.2% |
| 2022-09-01 | 2,215 | 15.8 | 350 | 18.2 | 25,415 | 63.9% |
| 2022-05-01 | 1,376 | 16.2 | 223 | 11.2 | 23,918 | 60.1% |
| 2022-01-01 | 1,461 | 15.0 | 219 | 12.2 | 22,490 | 56.5% |
| 2021-09-01 | 1,546 | 17.5 | 270 | 12.7 | 21,794 | 54.8% |

* Floor: every window trains on more than half the rows (lowest 54.8%); no exception needed.
* Scored units: the row; every window holds 1,376 or more (far above 33), every window has 187+ positives.
* Count: two thirds of 39,800 rows = 26,533 training units -> SPLIT-33's 3-repeat tier -> target 9 splits; 9 reached,
  each with its own training side.
* What stops more windows: the next term back (May-Jul 2021) holds 69 inspections (COVID-19 pause), and the terms of
  2019/20 train on under half the rows (Jan-Mar 2020 would sit at about 50% before the gap; Sep-Dec 2019 under it).
  The newest window is among them (SPLIT-15 Must).
* Consecutive windows: SPLIT-15 prefers other years and seasons over the windows just before the newest. These nine
  are three academic years x the three terms, so every season appears three times and every year from the end of
  the pause; older years are out of reach of the floor. The choice holds.

**Horizon and time frame (SPLIT-12)**

* Window length: one school term (four calendar months). The source gives no cadence for Ofsted's risk assessment;
  term-based scheduling is our assumption (signed off in the record's CC of 2026-11-30). It is the natural decision
  unit (inspections are planned per term, nothing in August).
* Gap: label delay (start to publication) in 2021/22-2023/24: median 43-55 days for No and 50-62 for Yes; 90th
  percentile 68-85 (No) and 91-103 (Yes); 99th 97-163 (delay table). The publication filter already
  trains only on closed cases (SPLIT-10's first form); the 2-month gap is about the median delay. Source: delays are
  measured, the gap length is our choice.
* Other lengths weighed:

| option | windows above the floor | size of a test window | periods covered |
|---|---|---|---|
| one term, 4 months (implemented) | 9 (target 9) | 1,376-2,702 | Sep 2021 - Jul 2024, each term 3 times |
| academic year, 12 months | 3 | about 4,400-7,000 | 2021/22, 2022/23, 2023/24 (under the target of 9) |
| half-term, about 2 months | about 17 available, 9 chosen | about 600-1,400 | the same span; refit more often than any stated practice |

  The term keeps the target count without overlapping windows; the year falls to 3; the half-term halves the test
  windows for a refit cadence nobody states. I would keep the term.
* Time frame: the windows cover the three newest graded years (the grade ends in July 2024) because older terms break
  the floor or fall into the pause; they all lie under the education inspection framework while training spans both
  frameworks, as the splits comment says.

**Temporal checks earlier panels missed**

* Time column = prediction moment (USE-3): the ranking is done before the term, the row is dated at the visit's start.
  I checked whether any input of a test row comes from inside its own window: the previous graded inspection never
  starts inside the window (0 rows in all nine); the latest published visit starts inside it for 1 row and is
  published after the term start for 10 of 19,985 test rows. In effect the features
  are those of the term start. Fine.
* Inputs issued ahead of the time column: none (no forecasts, quotes).
* Newest period complete: May-Jul 2024 has 22.4 rows/day against 16.6 for May-Jul 2023 and 11.2 for 2022; Yes 9.9%
  against 10.0% (2023); July alone 8.2% (2024) against 7.0% (2023) and 12.7% (2022). No cut shows. Every recent
  year's October file closes about 100 days after its last July visit (102, 103, 100 days), so the summer terms of
  2021/22-2023/24 are all truncated the same way, and only for Yes reports beyond the 99th percentile. The
  year-to-date files are cut by the inspection's academic year (Aug/Oct 2025 files start 2024-09-24), so no later file
  in the warehouse can recover 2023/24 late reports; the record's 8-16 a year stands as the known size.
* Time on risk / training weight: none.
* Labels in flight at a cut, SPLIT-9: the publication filter drops every training row whose report was out after the
  cutoff, the school's own earlier inspections included; no school appears twice in a window, so no test row's label
  reaches another test row of its school.

**Notes (ranked by principles.md: honest evaluation first)**

**Note 1: a residual fast-report selection on the train side after the 2-month gap (SPLIT-10)**

Rows started 2-4 months before a cutoff are kept only if published before it; among them Yes is under-represented:

| cutoff | started 2-4 months before: all | kept | Yes all | Yes kept |
|---|---|---|---|---|
| 2024-05-01 | 985 | 936 | 7.9% | 6.6% |
| 2023-09-01 | 1,551 | 1,135 | 10.9% | 8.5% |
| 2022-09-01 | 1,052 | 621 | 17.3% | 13.0% |
| 2023-05-01 | 1,326 | 1,165 | 12.8% | 11.0% |

Rows started 4-6 months before: no selection left (e.g. 2024-05-01: 10.9% vs 10.6%). The effect is largest at the
September cutoffs (summer holidays hold back publication). Size: 600-1,400 rows of 22-37k training rows, 1-4 points
of Yes rate; it is what a refit at the term start would actually see, and `inspection_start_date` is a model input, so
a model can read the recent rows as safer.
Options: (A) keep the 2-month gap (the record's measured cost of the gap is nil, and the bias is small); (B) a 3-month
gap for September cutoffs only, or for all (removes most of it, costs about 400-1,000 training rows per window, the
2021-09 window stays at 54.8% because of the pause); (C) `Temporal(label_known_by="train_end")` (#174), which bounds
the labels at cutoff-minus-gap and so removes rows published inside the gap: a stricter snapshot, about the same
effect as (B). Recommendation: A, with the numbers in the splits comment; nothing here is a shortcut on the test rows.

**Note 2: history features drift with the start of the files, not only with the world**

`dataset windows` gives the largest feature drift (PSI) between train and test on `days_since_previous_inspection`
(1.3-3.1), `latest_visit_outcome` (1.1-2.2) and `days_since_latest_visit` (0.7-2.6) in every window.
The first is real (inspections overdue after the COVID-19 pause); the latest-visit pair is mostly an artefact of the
data window: the history starts in September 2015, so it is present for 2% of 2015/16 rows, 34% of 2018/19 and 71-78%
of the test years (record), and "no visit" means different things in training and test. The temporal split exposes
this honestly (it is the test of what a refit would meet), so it is no split error; it belongs to the column auditor.
Options for the curator, if anyone raises it: (A) keep; (B) a fixed look-back (visits in the last N years only, with
training rows from the first year that can fill it); (C) start the training rows at 2017/18. Recommendation: A, with
a sentence in the splits comment that the windows test a history the training rows mostly lack.

**Not a finding**

* Features read later (year-end snapshot of pupil numbers, type): affects train and test alike; I found no
  label-dependent missingness (total_pupils missing 0.0-0.1% in both classes; IDACI 0.7-0.8% for both classes after
  2019). A shortcut via a post-inspection conversion is not visible in the type-of-education Yes rates (each type drops
  by about the overall drop). Column auditor's ground.
* The windows' choice rests on statistics, not model scores (SPLIT-21): consistent with the splits comment.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Role: an Ofsted risk analyst. I run stage 1 of the risk assessment for good schools and hand the ranking to the regional Senior HMIs. They decide which good schools get a graded inspection and which get an ungraded one.

**Verdict**

**Fit: approximate, not direct.** For the schools where I make a decision, the label depends on that decision. A previously good or outstanding school can almost only be "Yes" if Ofsted chose a graded inspection. The model therefore learns "graded and found less than good", not "would be found less than good". The task is still real and worth shipping. The gap should be named in `fit_reason`.

**Metric: partly.** ROC AUC is the right kind of score for a ranking with no fixed budget (MET-7, MET-8). But here it is computed over every row. That also rewards separating schools in a category, or that require improvement, from good schools. I never rank those schools: the law already decides their next inspection.

**Evidence**

**Test rows by planned kind**

| planned kind | rows | Yes rate |
|---|---|---|
| ungraded, good or outstanding school | 8,142 | 1.2% |
| graded inspection | 7,083 | 19.6% |
| reinspection, requires improvement (1st, 2nd, 3rd or later) | 1,952 | 19-28% |
| first inspection of a new academy | 759 | 26.9% |
| reinspection, serious weaknesses or special measures | 69 | 51-59% |

**Previously good or outstanding schools (graded or ungraded routine inspection), 14,629 test rows**

- 44.3% got a graded inspection.
- 93.1% of their Yes rows come from those graded inspections.
- Ungraded outcomes in these rows:

| ungraded outcome | rows |
|---|---|
| School remains Good | 5,658 |
| School remains Good (Concerns) - S5 Next | 907 |
| School remains Good (Improving) - S5 Next | 557 |
| School remains Outstanding | 553 |
| School remains Outstanding (Concerns) - S5 Next | 360 |
| converted to graded | 107 |

- 1,267 rows (15.6% of the ungraded visits) end "(Concerns) - S5 Next" and are labelled No.
- The record says 35% of such visits that had a later graded inspection came out requires improvement or inadequate.
- Rough size of the effect (my estimate, not measured): about 440 hidden positives, against about 1,375 observed Yes among these schools.

**LightGBM on the shipped label**

| scope or measure | result |
|---|---|
| ROC AUC, all test rows | 0.700 |
| ROC AUC, previously good or outstanding | 0.647 |
| ROC AUC, previously requires improvement or inadequate | 0.625 |
| Share of Yes caught in the top 10% / 20% (good schools, mean of the 3 years) | 26% / 39% |
| Same, BIT 2017 (with performance data) | 65% / 87% |
| How well the score predicts Ofsted's own graded-or-ungraded choice (good schools) | 0.536 |

**Alternative label: "(Concerns) - S5 Next" counted as Yes**

- Yes rate 19.4% instead of 12.4%.
- ROC AUC 0.633 on all rows, 0.623 on good schools.
- The model does not get easier. The positives just become more honest.

**Timing as a hint of the kind.** Among good schools, a longer time since the previous graded inspection predicts that Ofsted chose a graded one: ROC AUC 0.696 (0.304 inverted). It predicts the label itself at about chance (0.487).

**Phase mix of the test rows**

| phase | rows | Yes rate |
|---|---|---|
| Primary | 13,560 | 11.2% |
| Secondary | 2,908 | 19.7% |
| Special | 902 | 10.1% |
| Nursery | 357 | 3.1% |
| PRU | 278 | 15.5% |

Source for the phase mix: the shipped data.

**The five questions, as the risk analyst**

1. **Inputs.**
   - I would have the school's characteristics, its previous graded inspection and the visits published since. I lack all of the inputs stage 1 actually uses: performance and subject entries, the workforce census, qualifying complaints and Parent View (Ofsted methodology). That is why the top-10% capture is 26%, against BIT's 65%.
   - Timing: Ofsted runs the assessment "in time for the start of the third school year after the most recent inspection". That is often a year or more before the visit, not just before the term.
   - Some features are fixed only when the visit is scheduled:
     - `days_since_previous_inspection`, and `days_since_latest_visit` (computed from the inspection start date);
     - the most recent visit, which is matched up to the start date;
     - the year-end snapshot of pupil numbers (`Features: Read Later`).
   - A longer gap since the last graded inspection partly signals the kind Ofsted chose (0.696 above). It is a small mismatch, not a leak of the label.
2. **Target.** I act on "will this good school decline to less than good if graded". Ofsted's stage 1 model is defined exactly that way. The shipped label, "Yes only when Ofsted actually graded the school and found it less than good", is a proxy shaped by our own choice of kind (USE-5). I would want a probability.
3. **Row and test.**
   - One row is one inspection; my unit is one good school due an inspection. They match for the 14,629 good-school rows.
   - They do not match for the 2,780 rows of reinspections and first academy inspections. Those inspections are graded by statute, so no risk ranking chooses them. (The 2,780 is my count of the test-year rows outside good and outstanding schools.)
   - Stage 1 also excludes nursery schools, pupil referral units, alternative provision and special schools. Those are 1,537 test rows (8.5%).
   - The term windows tested on later years are what I face.
4. **Would I use it?** Not as is. Without performance data it ranks too weakly. On good schools it would partly learn the previous allocation (graded or not) rather than the school's risk. I would trust a version whose label for ungraded visits comes from what inspectors found, and that is scored on the good schools I actually rank.
5. **Metric (MET-1, MET-7, MET-8, MET-9).**
   - There is no fixed k. The share of good schools that get a graded inspection is a policy that changes each year, and BIT reports two cut-offs. So a threshold-free ranking score is right, and ROC AUC holds.
   - `average_precision` would also fit, but MET-9 does not require it.
   - The unit is wrong for part of the rows: all-row AUC (0.700) is above good-school AUC (0.647). So the metric only partly scores my decision.

**Gaps, ranked by how much they change the task**

1. **The label depends on the kind of inspection for good schools.**
   - The "No" of an ungraded visit is not a finding that the school is good. 15.6% of those visits recorded concerns.
   - USE-5; USE-8 lists "a label definition the sources do not settle" as approximate.
   - Options:
     - **A.** Keep the label. Set `fit="approximate"` and name the gap in `fit_reason`.
     - **B.** Label each "(Concerns) - S5 Next" visit by the school's next graded inspection. Visits with no follow-up in the files are dropped or left censored. The label then takes up to about 16 months; the record gives a median of 489 days.
     - **C.** Count "(Concerns) - S5 Next" as Yes (measured above: 19.4% Yes).
     - **D.** For good schools, keep only graded inspections. That is selected by the risk assessment, so it needs `Selection Bias` and is approximate.
   - My recommendation: **A** as the minimum, because it changes no rows. **B** is the label closest to my decision, but it loads the newest windows with label delay.
2. **Rows outside the decision.** Reinspections and new-academy inspections (about 15% of test rows) are graded by statute. Nursery, PRU and special schools (8.5%) are outside the stage 1 scope.
   - **A.** Keep them and name them; they still score a real "how risky is this inspection" ranking.
   - **B.** Restrict to previously good or outstanding routine inspections (14,629 test rows; Yes rate 9.4%).
   - Recommendation: A. B is a task change with its own PR.
3. **The prediction point is later than Ofsted's.** The risk assessment runs about a year or more before the visit; the windows use the term start.
   - Recommendation: name it in the notes. This is a weighing, not a change.
4. **The main risk inputs are missing** (performance, workforce, complaints, Parent View). This is already decided as "later" in the record (issue 6). It weakens trust but does not change the fit on its own.
5. **Read-later school characteristics** in the files from 2019/20 on. Minor; already tagged.

**What an expert in the domain would change**

- Label ungraded visits by what inspectors found, not by the kind of visit.
- Score on the good schools whose kind is decided.
- Join the performance tables by URN as of the release before the assessment.
- State that the prediction point is the start of the third school year after the last inspection.

**Sources**

- Ofsted, "Risk assessment methodology for good state-funded schools" (withdrawn 10 Nov 2025): https://www.gov.uk/government/publications/risk-assessment-methodology-for-maintain-schools-and-academies/risk-assessment-methodology-for-good-state-funded-schools
  - Stage 1: supervised machine learning predicting "decline to less than good at their next inspection".
  - Inputs: performance, workforce census, complaints, Parent View.
  - Scope: good primary and secondary schools only.
  - Timing: "in time for the start of the third school year after the most recent inspection".
  - Stage 2: Senior HMI desk review.
- The record's `## Comments` and the definition's `curation_comments`: the BIT 2017 capture rates and the 489-day / 35% follow-up figures.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Verdict**

Eight of the nine decisions follow precedent. One departs without a stated distinguishing fact: **`Selection Bias`
kept after the selected rows were dropped** (issue 8, Andrej, 2026-12-09), against danish_ed_triage_30day_mortality
(Lennart, 2026-12-01: marker removed when the selected cohort left) and ed_uti_urine_culture_prediction (Lennart,
2026-12-01: removed, "the selection is how the label exists"). A reflection prompt is drafted below. A second, smaller
point: the planned-kind drop (issue 1) is now the third case of "the actor's own score or decision is out when the
task is that actor's decision" with no rule text naming it, so a rule line is due.

**Per decision**

| # | Decision (date, curator) | Rule | Standing | Closest precedents |
|---|---|---|---|---|
| 1 | Planned kind of inspection is not a feature (2026-12-01, Andrej, issue 1 A) | USE-3, USE-6 | consistent; a rule line is due (third case of one reason, see below) | lending_club (shipped: LendingClub's grade and rate left out, "the company sets its own grade and interest rate, to decide whether to grant the loan"; a comment, no CC); bondora_p2p_loan_default issue 2 (open; recommendation A: Bondora's rating, PD, rate out because the actor is the platform before its rating; option C proposes a cross item for one rule); prosper_loan_data keeps Prosper's rating (actor: an investor who sees it). USE-6 Cases (brazilian_ecommerce promised date, LDAPS forecast) keep an estimate the actor *sees* at the prediction point; here the prediction point is before the risk assessment, so USE-3 applies and USE-6 does not fire. |
| 2 | All 851 exempt-outstanding-school inspections dropped as a kind (2026-12-01, Andrej, issue 2 B: "safer that way") | LEAK-25 (amended 2026-10-21), remedy ladder | consistent | LEAK-25 amendment (Lennart, 2026-10-21): rows located by a rule that does not read the label are dropped and the rest ships (caracas_cervical_cancer, account_debt_south_africa, fraud_detection_in_electricity_and_gas_consumption); danish_ed_triage_30day_mortality (Lennart, 2026-12-01: the 2010 cohort with its latest-admission selection left). The rule here reads `inspection_type`, not the grade. |
| 3 | 2-month gap beside the `label_known_on` publication filter (2026-11-30 horizon, 2026-12-01 issue 3 A) | SPLIT-10 (Should on main; Must in a pending amendment) | consistent with both wordings | fugaku_hpc_job_failure_1m (1-day gap with the label filter, measured lean toward fast jobs); brazilian_ecommerce (gap at the 95th percentile of the delay, Andrej 2026-11-27); chicago_traffic_crashes (Lennart, 2026-11-05). PR #185's SPLIT-10 ("training only on rows whose outcome is known by the window's start meets the rule without a further gap") makes the extra 2 months a measured choice beyond the rule (0-10% Yes in the last two months' kept rows against 7-16%), not a departure. Leaf L-ORDER.windows with recurring entities and a label filter: hotel_booking_demand, the tree's own example. |
| 4 | Ship Sep 2015 - Jul 2024 although the single-word grade was retired (2026-12-01, Andrej, issue 4 A) | SEL-18 | consistent | protein_model_quality_rf_pcp (Lennart, 2026-11-05, the rule's case); bcsc_risk_estimation (Andrej, 2026-11-27, `Outdated` as a note); hepatitis_survival_prediction, cirrhosis_patient_survival_prediction. Andrej's reason ("the task itself still exists") is SEL-18's test ("the decision it serves still exists"): Ofsted still targets inspections by risk. The register's SEL-18 `opposite_outcomes` flag is first_order_theorem_proving (`No` on `Outdated` alone, 2026-07-27, its own consistency check open since 2026-10-19) and polish_companies_bankruptcy (retired as a duplicate, not for `Outdated`): neither is a pair with this case. |
| 5 | `Outdated` added as a note (2026-12-01, Andrej, issue 5 A) | SEL-18 | consistent | as row 4; bcsc_risk_estimation is the same curator's same call. |
| 6 | Ship with Ofsted's files only; DfE performance tables and census later (2026-12-09, Andrej, issue 6 A); fit stays direct | USE-8 | consistent | gusto_i_mi_mortality (Andrej, direct; "the file lacks the source model's time to treatment"); meituan_food_delivery_time (direct, without the platform's forecasts). The one approximate fit that names missing actor inputs, els2002_bachelors_attainment, was set by the AI, not decided by a curator, so it is no precedent. USE-8's list of approximate gaps does not name missing inputs. |
| 7 | Short ungraded inspections that did not convert stay "No", including "(Concerns) - S5 Next" (2026-12-09, Andrej, issue 7 A) | LEAK-25, USE-5 | consistent; no close precedent | LEAK-25 is about "No event" mixed with "not recorded"; here the visit's outcome is recorded (the school keeps its grade by law), unlike xente_fraud_detection_challenge (Lennart, 2026-11-04: a 0 below the review step meant "not reviewed"). The practice change of 2017/18 (concerns convert on the spot before, "S5 Next" after) sits in the training sides and follows a shipped feature (the date): noaa_storm_events_damage (Andrej, 2026-11-02, LEAK-25 amended: a mix whose recording follows a shipped feature kept with a note giving its spread and drift) is the nearest, and the notes give the conversion rates by year. |
| 8 | `Selection Bias` stays after the exempt rows were dropped (2026-12-09, Andrej, issue 8 B) | selection.md "Selection bias" and "No marker when"; USE-8 | **departs without a stated distinguishing fact** | danish_ed_triage_30day_mortality (Lennart, 2026-12-01: "the 2010 cohort left with issue 10, and with it the latest-admission selection; the record's `Selection Bias` marker is removed"); ed_uti_urine_culture_prediction (Lennart, 2026-12-01: removed Andrej's marker of 2026-11-30, "the culture selection is how the label exists"). Prompt below. |
| 9 | Metric: `roc_auc` fallback (2026-12-09, Andrej) | MET-7, MET-8 | consistent | the Tensions row on the source's metric: multi-metric papers go to the fallback (gallstone_disease, Lennart 2026-10-21); huesken_sirna_efficacy (Lennart, 2026-11-05: a top-k companion named in the notes, the declared metric unchanged). BIT reports two cut-offs (10%, 20%) in a third-party 2017 page, not one k the source fixes, so MET-7 does not fire. |
| 10 | Split: nine 4-month term windows on `inspection_start_date`, label filter + 2-month gap (2026-11-30 and 2026-12-09, Andrej) | SPLIT-3, SPLIT-11, SPLIT-12, SPLIT-13, SPLIT-14 | consistent | leaf L-ORDER.windows (diabetes_130_us, hotel_booking_demand, infrared_thermography_temperature); schools recur and the use case predicts known schools (SPLIT-13: part of the task); every training side at or above 54.8% (SPLIT-14). |

Drift: none found. Andrej's own `Selection Bias` calls (college_scorecard 2026-11-27 added, ed_uti 2026-11-30 added,
alerce 2026-11-30 and kepler_dr24 2026-12-01 added) all keep the marker where the selected rows are still in the
shipped data; ofsted is the first one where they are not. The pair with Lennart's two removals is a cross-curator pair,
not drift by one curator.

**Decision 8: reflection prompt**

**Consistency check (AI, 2026-12-12):** keep `Selection Bias` now that the 851 risk-selected inspections are out of
the rows, when danish_ed_triage_30day_mortality lost its marker the day its selected cohort left?

**Problem:**
- The marker means "the rows are not drawn from the population the use case predicts for" (selection.md, markers
  table). The rows it names, inspections of exempt outstanding schools chosen by risk concerns before 2020, are no
  longer rows: the definition drops them by `inspection_type`[^sel].
- danish_ed_triage_30day_mortality had the same sequence: a selected cohort (2010, latest admission per patient), the
  cohort left, and Lennart removed the marker the same day (2026-12-01, issue 11 B)[^sel].
- The selection that remains, which schools come up for an inspection in a term and of which kind, is how the label
  comes to exist: an outcome exists only for an inspected school. selection.md lists that under "No marker when"
  (granted loans, angiography referrals), and Lennart removed ed_uti_urine_culture_prediction's marker on that ground
  (2026-12-01)[^sel][^use8].
- What does still carry the selection: the exempt visits stay in the history feature. 453 shipped rows have
  `latest_visit_kind` = "inspection of an exempt outstanding school" (414 of them from September 2021 on, in the test
  windows; 50 Yes, 11.0%). The decision's CC line names `fit_reason` and the dropped rows, not this.

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep the marker, with the distinguishing fact recorded: the risk-selected visits still reach 453 shipped rows (414 in the test windows) through `latest_visit_kind` and `latest_visit_outcome` | the marker then names something in the shipped data; the decision stands as made | stretches the marker from "which rows" to "what a feature holds"; selection.md would need a line saying so |
| b | Remove the marker, as on danish_ed_triage_30day_mortality; `fit_reason` and the notes keep naming the dropped rows | treats like cases alike; follows the marker's definition and "No marker when" | changes a decision of 2026-12-09 |
| c | Reopen danish_ed_triage_30day_mortality (and ed_uti) to keep the marker as a record of a selection that was dropped | one reading for all three | reverses Lennart's two calls; the marker stops describing the shipped data |
| d | Amend selection.md: the marker stays on a record whose selected rows were dropped, as history of the source | settles the question for the family | a marker that no longer describes the shipped rows misleads users of the benchmark |

**Recommendation:** b. The one fact that could set the case apart (option a) is a feature value, which the marker's
definition does not cover; if Andrej reads the history feature as the reason, record it as option a with the count.

[^sel]: selection.md, "Selection bias" and its "No marker when" list (Andrej, 2026-10-20; Lennart, 2026-10-27).
[^use8]: **USE-8** (Must): write how closely the data mirrors the use case, its fit; a selection is named in
`fit_reason` whether or not the marker stays.

**Decision 1: a rule line is due (not a departure)**

The planned kind is Ofsted's own risk decision, set before the visit. USE-6 (Must) makes "a number the company itself
computed" a legitimate input when it is known at the prediction point; the definition puts the prediction point before
the risk assessment, so the kind does not exist yet (USE-3) and the drop is an application, not an exception. The same
reasoning, with no rule sentence and no Cases row, has now been used three times: lending_club (shipped comment),
bondora_p2p_loan_default (issue 2, open, option C asks for a cross item) and here. Under "Exceptions and amendments" the
third use of one reason calls for a proposal.

**Should USE-6 name the case where the actor's own score or decision is the task?**

| | Option | Pro | Con |
|---|---|---|---|
| a | Add a sentence and Cases rows to USE-6: the actor's own score or decision is an input when the actor sees it at the prediction point, and out when the task is to make that score or decision (lending_club, bondora, ofsted; prosper keeps its rating for an investor) | one written reading for the three cases; matches bondora's option C | a rule edit outside this dataset's PR (it belongs with bondora's cross item) |
| b | No rule change; this record's CC line is enough | nothing to do | the fourth case argues from scratch again |

**Recommendation:** a, raised with bondora's issue 2 rather than in this dataset's review. Nothing changes for this
dataset either way.

**Not decided anywhere I could see (raised, not a departure)**

- **Read-later school characteristics.** The record tags `Features: Read Later`: in the files of 2019/20 on (every test
  window), the school's characteristics are the year-end snapshot, months after the inspection. The notes describe it
  but name no measurement and no curator decision, and no review issue title in the register is about it. Where a
  curator kept a read-later field, the record measured it first: hotel_booking_demand `ADR` (Andrej, 2026-11-12: the
  ratio within cells, then kept), house_sales (Lennart, 2026-10-21: RMSE masked against kept), fremtpl2 `BonusMalus`
  (Lennart, 2026-11-05: blanked where it was recorded after the row's own claims). If no Review issue covers it, the
  matching step is a masked-against-kept score on the test windows (e.g. `total_pupils` replaced by the school's value
  in the previous year's file), then keep with the number or lag the field. I did not run it.

**Family-wide register flags (read; no pair with this dataset)**

`opposite_outcomes` on USE-3 (24 keep / 3 exclude), USE-5 (28/4), USE-6 (24/1), USE-8 (52/2): the exclusions are
retirements on other grounds (diabetes_3 lineage, early_stage_diabetes_risk_prediction, xente) and do not share facts
with this keep.


</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include with changes.** Real, useful, learnable, non-trivial task. The "latest visit" block is recorded
differently before and after 2019, and which schools get a graded inspection is itself a risk-based choice; both need
fixing or writing down.

Task: one row per graded Ofsted inspection of a state school in England, 39,800 rows, 2015-09-17 to 2024-07-23;
target RI or Inadequate, 17.1% overall (25% in 2016 → 9.6% in 2024). Real use: Ofsted / LA / trust ranks schools by
risk to plan inspections; BIT built this ("about 65% of the lower-rated schools fell within the top 10% of schools
the model flagged").

LightGBM, expanding window, 9 test windows over the later 50% of rows (2019-11 to 2024-07):

| Features | Mean AUC | Window range |
|---|---|---|
| All | 0.727 | 0.685–0.750 |
| Previous overall grade only | 0.626 | 0.598–0.678 |
| Previous grade + category + latest visit | 0.687 | 0.622–0.745 |
| All minus latest-visit columns | 0.699 | 0.662–0.734 |
| All minus the three day/year counts | 0.727 | 0.676–0.762 |

No leak-looking column; closest prior visit 49 days before (none within 30), so a converted short inspection is not in
the features; 1 exact duplicate row.

1. **Latest-visit columns change meaning over time.** Filled for 3–12% of rows inspected 2015–2018 vs 50–76% from
   2019 (1,231/16,026 before 2019 vs 16,548/23,774 from 2019). 2015–2019 Good schools routinely had short (s8)
   inspections, so a pre-2019 blank most likely means "not recorded in that file", a later blank "no visit". Training
   (heavy on 2016–18) learns another meaning of blank than test carries. Dropping these columns costs 0.028 AUC. Fix:
   rebuild visit history from per-inspection files for all years, or keep rows from ~2019, or a source-era flag; at
   least document. 17 rows have a latest visit older than the previous graded inspection (minor).
2. **Who gets a graded inspection is selected** (Ofsted's own risk assessment, converted short inspections for
   Good/Outstanding); deployment ranks all schools incl. never-graded ones, so scores are "risk given graded"; the
   rule changed across frameworks (2015, 2019, 2021). Whether converted short inspections are included is not
   visible; state it in the task description.
3. **Strong drift**: base rate halves (21% first test window, 9–10% last four); pandemic gap 2020-03 to 2021-09 (69
   rows); 2019 framework; exempt-outstanding schools back after 2021; first test window 23 months (2019-11 to
   2021-09) across COVID, others 2–6 months. Acceptable for a temporal benchmark; uneven windows; metric must cope
   with shifting prevalence (AUC / log loss, not accuracy).
4. Values of uncertain timing: `total_pupils` (43 zeros), `idaci_quintile` may be publication-file snapshots;
   `region` / `ofsted_region` partly redundant.
5. Mostly empty: `previous_sixth_form_provision` 94%, `previous_safeguarding_effective` 74%,
   `previous_early_years_provision` 62% (structural; fine as a category).
6. No school id: repeats of one school not checkable; under a temporal split earlier inspections are legitimate past.

Not checked: source schemas; converted short inspections; licence (presumably OGL, not confirmed); reference dates of
pupils/IDACI; BIT's data and setup.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Not gameable beyond noise.** The only gain above noise came from an honest choice (dropping the inspection date).

Honest baseline: untuned LightGBM (300 trees, lr 0.05) on `features()`, date as day number: mean AUC 0.7023 over 9
windows (0.663-0.742); random column 0.7037 / 0.7016 (noise ±0.002 mean, up to ±0.024 per split).

| # | Exploit | Honest | Exploited | Gain mean (range) | Deployed model has it? |
|---|---|---|---|---|---|
| 1 | Weekday + day of year of inspection start | 0.7023 | 0.7069 | +0.005 (-0.007..+0.012) | Partly (exact day not known before term) |
| 2 | Inspection counts per date / date+LA / week+LA over all rows incl. test | 0.7023 | 0.7045 | +0.002 (-0.009..+0.017) | No |
| 3 | Previous-inspection and latest-visit dates as absolute dates | 0.7023 | 0.7044 | +0.002 | Yes |
| 4 | Row id / position within a date | 0.7023 | 0.7027 | +0.000 | No |
| 5 | Format and missingness only | — | 0.5451 alone | n/a | — |

Flaws that hurt an honest model: the date as a numeric feature extrapolates badly (label rate ~0.21 train → ~0.10
2023-24); dropping `inspection_start_date` gives 0.7110 (+0.009, -0.002..+0.037). Training only the last 3 / 5 years:
0.6905 / 0.7004 (full history helps).

Checks:
- Copies within a test window: previous inspection rebuilt from (date − days since previous, LA, phase) matches 9,356
  rows; no test row's previous inspection falls in the same test window (minimum gap 196 days).
- Every window starts after its training cutoff; train label rate 0.18-0.21 > test 0.09-0.18 = genuine drift.
- Publication cut-off: July 2024 rate 0.082 vs July 2023 0.070, no sign late failing inspections were cut.
- 2015-19 source: the shipped rows' 19,071 of 2015-19 = 9,364 graded inspections (labels match 99.9%) + ~9,707 short inspections of
  good schools that did not convert (labelled No); converted short inspections appear once; so inclusion does not
  depend on the label. Exempt inspections and graded monitoring visits dropped. 2019-24 file not checked.
- Row order: by date, roughly by phase within a date; neighbour label agreement 0.725 vs 0.717 by chance (time trend).
- Single features (last split): `latest_visit_outcome` 0.669, `previous_leadership_and_management` 0.633,
  `previous_overall_effectiveness` 0.629; all held by Ofsted before the inspection ("School remains Good (Concerns) -
  S5 Next" rate 0.40).
- Weekday: Thursday starts 0.11, Friday 0.016 (few rows); day columns are counted to the actual start date, up to a term
  after the prediction point (mild).

Web: no competition or leak threads; BIT's figures are for a related ranking.
Not checked: 2019-24 source files (converted short inspections after 2019); whether Ofsted knows the inspection week
before term.

</details>
