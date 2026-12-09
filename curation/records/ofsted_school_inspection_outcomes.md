---
unique_name: ofsted_school_inspection_outcomes
name: 'Ofsted state-funded school inspections and outcomes: management information (England)'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 4
decision_markers:
- Selection Bias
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
schools left out (8, B); the fallback ROC AUC and the declared split are signed off as implemented, verdict ship
(2026-12-09). Nothing is open.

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

**Review panel:** ship after changes (mediator). Claim audit: 31 claims, 25 hold, 1 refuted (the exempt-school row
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
