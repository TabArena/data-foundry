---
report_format: data-foundry-report-v2
unique_name: ofsted_school_inspection_outcomes
container_format: 2
checksum: v2:178f8e14330c53f971453c9ab12db2b48339b2378fcd8dcb438222f9a4483972
build: null
build_stale: false
raw_files:
  Management_information_-_state-funded_schools_1_September_2015_to_31_August_2019.csv: 62f33c2fc618750e1dd1c87389ca2668728613dd01ef1ff94eb8844d140216ad
  Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_August_2020.csv: f001ff573481dd11da285d2ac320a6bc0a4b6f25c5e7fb78bad8466332a146fa
  Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Aug_2021.csv: 3019c8d491c9948b97987dfd5931d04d066f1394ab43d00612edc24c0f6b6f98
  Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2022.csv: 1f790a601be81dfb7d3e5b20feb733f7c2f06d2ed74c7ad36adf47a3dbab7fec
  Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2023.csv: cccc9745a390535a30481c90c78bbd865c9b2ad7a7b25dfbec375b1d655e8b98
  Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2024.csv: 712199c96e0749b559283a64394647c5796476b67921f8e086777e321e085117
data:
  n_rows: 39800
  n_features: 26
  dtypes:
    category: 21
    datetime64[ns]: 1
    float64: 5
  n_test_dataset_rows: null
task:
  target: requires_improvement_or_inadequate
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: requires_improvement_or_inadequate
  time_on: inspection_start_date
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 9
  n_folds: 1
  random_state: 4267
  time_horizon: 4
  time_horizon_unit: months
  time_gap: 2
  time_gap_unit: months
  reason: 'Leaf L-ORDER.windows: a dated event log whose use case meets later inspections.
    Ofsted''s risk assessment ranks the schools due an inspection before each term
    and inspects during it, so a test window is one school term of four calendar months
    (September-December, January-April, May-August), and nine windows cover the three
    newest academic years with an overall grade, 2021/22 to 2023/24, newest first
    (the nine splits an IID split of this size would get). The split step drops the
    training rows still unpublished at the window start (inadequate reports take longest),
    and the 2-month gap leaves out the last two months, in which only the fast reports,
    mostly good outcomes, are out yet (0-10% Yes kept against 7-16% of all rows of
    those months; one window keeps a single row). A smaller lean remains after the
    gap: of the rows started 2-4 months before a cutoff, those published in time are
    1-4 points of Yes rate below all of them (600-1,400 of 22,000-37,000 training
    rows, largest at September cutoffs, after the summer holidays), what a refit at
    the term start would see. The history feature covers 2% of 2015/16 rows, 34% of
    2018/19 and 71-78% of the test years, so the windows test a visit history the
    early training rows mostly lack. The term length and the refit before each term
    are our proposal: Ofsted publishes no cadence for its risk assessment. Windows
    before September 2021 would test on 2020/21 (69 inspections in the COVID-19 pause)
    or train below half of the rows. All windows fall under the education inspection
    framework (from September 2019), while the training sides hold the common inspection
    framework of 2015-2019 too, as a model refit in those years would have.'
  n_train:
    min: 21794
    max: 36613
  n_test:
    min: 1376
    max: 2702
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicate_rows
  - splits_feature_rare_rate_shift
  accepted: {}
decisions:
- The kind of inspection is not a feature
- A 2-month gap beside the publication filter
---

# ofsted_school_inspection_outcomes

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `requires_improvement_or_inadequate`, scored with `roc_auc` on temporal splits by `inspection_start_date`. 39,800 rows and 26 features. Source: GOV Website (2015).

Not built yet. The current definition gives checksum `v2:178f8e14330c53f971453c9ab12db2b48339b2378fcd8dcb438222f9a4483972`.

## In brief

**Question.** Will this state-funded school in England come out of its next routine inspection judged 'requires improvement' or 'inadequate'?

**Use case.** Ofsted (the schools inspectorate) ranks the good and outstanding schools due a routine inspection by the risk of a poor outcome, to inspect the riskiest first and to choose which get a full graded inspection; the reinspections of schools that require improvement or are in a category ask the same question on a statutory timetable.

**One row.** One routine inspection of one school, September 2015 to July 2024: a graded inspection, a short ungraded inspection of a good or outstanding school (which converts to a graded one on concerns); not the inspections of exempt outstanding schools.

**Predicted.** Whether the school's overall effectiveness after the inspection is 'requires improvement' or 'inadequate'; an inspection that gave no grade keeps the school's good or outstanding grade.

**Known at prediction time.** The school's type, phase, faith and area; its size and deprivation as in the newest earlier file; its previous graded inspection (grades, date); and its most recent published visit (kind, outcome, date). Not the kind of inspection: the risk assessment chooses it.

**What the test data stands for.** The school terms of 2021/22 to 2023/24, each trained on the inspections that started at least two months before the term and whose reports were published before it began.

**Our changes to the source.** We kept routine inspections only (not monitoring or unannounced visits, nor inspections of exempt outstanding schools), counted a short inspection that gave no grade as a good outcome, left out the kind of inspection, added the school's most recent earlier visit, and took the pupil count and deprivation quintile of the 2019/20 and later rows from the newest earlier file.

> **Use case fit: approximate (a stand-in with a known gap).** The rows are the inspections Ofsted held, the features what its risk assessment holds before a visit. Three gaps: for good and outstanding schools the label depends on Ofsted's choice of kind (the kind alone scores 0.769 on them); a quarter of the test rows lie outside its stage-1 ranking; its performance data are missing. The grade was retired in September 2024; the task stands for the years it existed.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/ofsted_school_inspection_outcomes.md`](../../../../curation/records/ofsted_school_inspection_outcomes.md)
- The original source: <https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/ofsted_school_inspection_outcomes/`. To get them:

```text
mkdir -p local-data-warehouse/ofsted_school_inspection_outcomes
cd local-data-warehouse/ofsted_school_inspection_outcomes
wget https://assets.publishing.service.gov.uk/media/5f6b4b76d3bf7f72337b6ef7/Management_information_-_state-funded_schools_1_September_2015_to_31_August_2019.csv
wget https://assets.publishing.service.gov.uk/media/5f5891b18fa8f51061921e7c/Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_August_2020.csv
wget https://assets.publishing.service.gov.uk/media/6141a83c8fa8f503ba3dc8e1/Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Aug_2021.csv
wget https://assets.publishing.service.gov.uk/media/636b6b8fd3bf7f164de3c9d3/Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2022.csv
wget https://assets.publishing.service.gov.uk/media/654cc4d2b9068c000d0e762e/Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2023.csv
wget https://assets.publishing.service.gov.uk/media/678f9cd47bb65baf62c2ad68/Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2024.csv
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `Management_information_-_state-funded_schools_1_September_2015_to_31_August_2019.csv` | GOV Website publication | 14,735,255 |  | `62f33c2fc618750e` |
| `Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_August_2020.csv` | GOV Website publication | 2,040,872 |  | `f001ff573481dd11` |
| `Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Aug_2021.csv` | GOV Website publication | 758,799 |  | `3019c8d491c9948b` |
| `Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2022.csv` | GOV Website publication | 3,065,395 |  | `1f790a601be81dfb` |
| `Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2023.csv` | GOV Website publication | 4,750,502 |  | `cccc9745a390535a` |
| `Management_information_-_state-funded_schools_-_all_inspections_-_year_to_date_published_by_31_Oct_2024.csv` | GOV Website publication | 4,373,976 |  | `712199c96e0749b5` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/ofsted_school_inspection_outcomes   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/ofsted_school_inspection_outcomes   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes |
| year | 2015 |
| domain | education |
| license | Open Government Licence v3.0 |
| data_tags | Non-IID, Temporal, Spatial |
| reference | ofsted_school_inspections_mi |
| rows x columns | 39,800 x 27 |
| task.target | requires_improvement_or_inadequate |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | requires_improvement_or_inadequate |
| task.time_on | inspection_start_date |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | Ofsted publishes no model or metric. The Behavioural Insights Team's inspection-targeting model (https://www.bi.team/publications/using-data-science-in-policy/, 2017) reports how many of the 'requires improvement' and 'inadequate' schools its 10% and 20% riskiest caught (65% and 87%): two values of k, so no single k fixes the decision (MET-7), and no report of the model's evaluation is public. ROC AUC scores the ranking at every cut-off. |

<details>
<summary>Feature types: 17 categorical, 4 ordinal, 0 string, 1 datetime</summary>

- categorical (17): `ofsted_phase`, `type_of_education`, `admissions_policy`, `sixth_form`, `designated_religious_character`, `religious_ethos`, `faith_grouping`, `ofsted_region`, `region`, `local_authority`, `previous_category_of_concern`, `previous_safeguarding_effective`, `previous_inspection_same_school`, `school_type_at_previous_inspection`, `latest_visit_kind`, `latest_visit_outcome`, `requires_improvement_or_inadequate`
- ordinal (4): `previous_overall_effectiveness (Inadequate < Requires improvement < Good < Outstanding)`, `previous_leadership_and_management (Inadequate < Requires improvement < Good < Outstanding)`, `previous_early_years_provision (Inadequate < Requires improvement < Good < Outstanding)`, `previous_sixth_form_provision (Inadequate < Requires improvement < Good < Outstanding)`
- string (0): none
- datetime (1): `inspection_start_date`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{ofsted_school_inspections_mi,
  author = {{Ofsted}},
  title = {State-funded school inspections and outcomes: management information},
  year = {2015},
  howpublished = {\url{https://www.gov.uk/government/statistical-data-sets/monthly-management-information-ofsteds-school-inspections-outcomes}},
  note = {Official management information; files of September 2015 to August 2019 and of the
          academic years 2019/20 to 2023/24}
}
```

</details>

## Sample rows

The first 5 of 39,800 rows of the final frame (the oldest rows: the frame is sorted by `inspection_start_date`); 12 of 27 columns, the target first. Cells are cut at 40 characters.

| requires_improvement_or_inadequate | admissions_policy | designated_religious_character | faith_grouping | idaci_quintile | inspection_start_date | local_authority | ofsted_phase | ofsted_region | previous_category_of_concern | previous_early_years_provision | previous_inspection_same_school |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yes | Not applicable | Does not apply | Non-faith | 1 | 2015-09-17 00:00:00 | Hertfordshire | Primary | East of England | None | nan | Yes |
| No | Not applicable | Does not apply | Non-faith | 4 | 2015-09-22 00:00:00 | Redcar and Cleveland | Primary | North East, Yorkshire and the Humber | None | Good | Yes |
| No | Comprehensive | Christian | Christian | 5 | 2015-09-22 00:00:00 | Salford | Secondary | North West | SWK | nan | Yes |
| No | Not applicable | Roman Catholic | Christian | 1 | 2015-09-22 00:00:00 | Warrington | Primary | North West | None | nan | Yes |
| Yes | Comprehensive | Christian | Christian | 5 | 2015-09-22 00:00:00 | Barnsley | Secondary | North East, Yorkshire and the Humber | SWK | nan | Yes |

## Curation notes

We start with six CSV files of Ofsted's management information on state-funded school inspections (46,254 rows): the one-off file of all inspections from 1 September 2015 to 31 August 2019 (published by 31 January 2020), and the "all inspections - year to date" file that closes each academic year from 2019/20 to 2023/24.

- Prediction point: before an inspection, when Ofsted's risk assessment decides which schools to inspect and with which kind of inspection. What the school is (type, phase, size, deprivation, area, faith), its previous graded inspection and the visits published since are known then; the kind of inspection is not (the risk assessment chooses it, see below), nor anything the inspection itself records. Ofsted's assessment runs "in time for the start of the third school year after the most recent inspection", often a year or more before the visit; the rows are scored at the term start, which holds the visits published until then.
- Rows: the routine inspections, 39,800 rows: graded inspections, graded reinspections of schools that require improvement or are in special measures or serious weaknesses, first inspections of new academies, and short ungraded inspections of good or outstanding schools (21,200). Left out: the 851 inspections of exempt outstanding schools, as a kind (see Selection; they stay in the history feature); 5,602 monitoring visits of schools in a category and unannounced visits, which grade nothing as planned (the 676 of them the inspectors deemed a graded inspection during the visit go with them, since the deeming follows what they found), used only for the history feature below; one row without an inspection type. The rows are chosen by the kind of inspection planned, never by its outcome.
- Target: `requires_improvement_or_inadequate`, "Yes" when the overall effectiveness is 3 (requires improvement) or 4 (inadequate), "No" for 1 or 2, and "No" for a short ungraded inspection that did not convert, which keeps the school good or outstanding ("School remains Good", "Yes - improving (good)", and "(Concerns) - S5 Next" or "(Improving) - S5 Next", where the school keeps its grade until the graded inspection that follows, a row of its own). 6,790 Yes (17.1%), falling from 25% in 2015/16 to 10% in 2023/24. The practice for short inspections changed in 2017/18: before, a visit with concerns converted to a graded inspection on the spot (35% of short inspections of good schools in 2015/16, 29% in 2016/17); from then on it mostly ends "(Concerns) - S5 Next" (8% converted in 2017/18, 0.8-2.1% from 2018/19), a "No" here, with the grade in the later graded row (at least 1,585 such rows; of the 2,129 "(Concerns) - S5 Next" visits, 1,587 have a later graded inspection in the files, a median of 489 days later, 35% of them requires improvement or inadequate). All test windows fall under the later practice, so for good and outstanding schools the label depends on Ofsted's choice of kind: in the test windows 93.2% of their "Yes" come from inspections Ofsted chose to grade, and the planned kind alone scores ROC AUC 0.769 on them (0.511 in 2015/16-2016/17, under the earlier practice; 0.526 if "(Concerns) - S5 Next" counted as "Yes"). The label stays as Ofsted recorded it, and the fit is approximate for it. The framing is the Behavioural Insights Team's inspection-targeting model (2017): "requires improvement" and "inadequate" schools.
- Short inspections that converted (2,049; 19,151 did not): the conversion happens during the visit on what the inspectors find, so the row takes the grade of the converted inspection; Ofsted's inspection type grouping, which names the conversion, is dropped. Without the non-converted short inspections as "No", the good schools in the data would be those whose visit found concerns (graded rows only: 20,649 rows, 32.9% Yes).
- Kind of inspection left out: Ofsted's risk assessment decides which schools get a graded and which a short ungraded inspection ("Schools at greater risk of decline are more likely to receive a graded inspection", Ofsted's risk assessment methodology), so at the prediction point the kind is the decision the model serves, not an input. It is used only to choose the rows. With it LightGBM scores ROC AUC 0.812 over the nine windows, without it 0.715 (measured with the exempt-school rows, before they were left out); on the good and outstanding schools the kind alone scores 0.776 (see the decisions). Reinspections of schools that require improvement or are in a category follow from the previous grade and category, which stay.
- Rows outside Ofsted's ranking: its stage-1 risk model scores good primary and secondary schools only ("Risk assessment methodology for good state-funded schools", withdrawn 2025-11-10). 25.8% of the test rows lie outside it (reinspections after "requires improvement" or a category, which Ofsted holds by statute, and other phases): 19.9% Yes against 9.8% inside, 41.5% of the test "Yes". LightGBM (300 trees) over the nine windows scores ROC AUC 0.650 on the test rows whose previous grade is good or outstanding (81% of them) and 0.592 on the others, 0.689 on all.
- The time span ends in July 2024. Ofsted removed the single-word overall effectiveness judgement for inspections from September 2024 (gov.uk news, "Building a better Ofsted: the response to the Big Listen", 3 September 2024); the 2024/25 file has no overall effectiveness column, and from November 2025 report cards grade other areas on a five-point scale. Under the education inspection framework (2019-2024) an overall grade of 3 or 4 matches "any of the four key judgements 3 or 4" for 99.6% of 11,711 graded inspections, the label the 2024/25 file could give (not used; a question for the curator).
- Files left out: the 2005-2015 one-off file (section 5 inspections only, no short inspections; grade 3 meant "satisfactory" before September 2012; no deprivation or pupil columns; its grades reach the task as the previous inspection of the first rows); the monthly "latest inspections" and "as at" snapshots (each school's latest inspection, copies of rows we read); the August files of 2021/22 to 2023/24 (the October files hold all their rows and the reports published later); the October 2020 and October 2021 year-to-date files (the first weeks of the next year, 1 and 1,029 rows, all in the files read except one September 2021 inspection that the October 2022 file dropped); the 2024/25 and 2025/26 files (no overall effectiveness); the monthly files before September 2015 (another framework).
- Late reports (LEAK-24): the August "year to date" file of a year misses the reports published after 31 August, and the October file of the next autumn holds them (2021/22: 4,640 rows against 3,820). Inadequate outcomes take longest to publish (median 70-82 days from the visit start against 44-55 for the others in 2021/22 to 2023/24), so the August files under-count them; we read the October files. The 2015-2019 file holds every report published by January 2020; 2019/20 ended in March 2020 (COVID-19) and its file holds the reports published by August 2020. No later file holds 2023/24 inspections: at least 27 graded inspections of 2021/22-2023/24 (9, 12 and 6 by year) are missing from the October files, 15 of them requires improvement or inadequate and 6 inadequate (a lower bound: the latest-inspections file of October 2026 shows only each school's latest graded inspection), so the windows miss a few late reports, more of them poor outcomes.
- Leaks dropped (the same inspection): category of concern, the sub-judgements (quality of education or of teaching, behaviour, personal development, leadership, early years, sixth form, outcomes for pupils), safeguarding, the ungraded outcome, whether a short inspection converted, the inspection type grouping and event type grouping (they say whether it converted or was deemed graded), the end date and the publication date of the inspection (the publication date stays for the split, `label_known_on`, which drops it afterwards), and the number of warning notices issued in the academic year (2015-2019 only, and it may follow the inspection).
- Identifiers dropped: web link, URN (used only to find a school's earlier visits), LAESTAB, school name, postcode, inspection number, and the previous inspection's number, URN, LAESTAB and name.
- Dropped as recorded only part of the time: the multi-academy trust and academy sponsor (from 2020/21), the statutory lowest and highest ages (from 2021/22), the parliamentary constituency (boundaries redrawn in 2024; the local authority and regions stay), the academic year (the date stays), and the previous sub-judgements of one framework only (common inspection framework: teaching, outcomes for pupils, personal development; education inspection framework: quality of education, behaviour, personal development), missing for most rows of the other framework. The previous overall effectiveness, leadership and management, early years, sixth form (16 to 19 study programmes before 2019), safeguarding and category of concern exist under both and stay.
- History feature (from earlier rows of the files, never a row's own label): `latest_visit_kind`, `latest_visit_outcome` ("graded: Good", "School remains Good (Concerns) - S5 Next", "Taking effective action ...") and `days_since_latest_visit` describe the school's most recently published visit of any kind before the inspection starts, matched by URN with a report published before the start date. The files begin in September 2015, so the feature is present for 2% of the rows of 2015/16, 34% of 2018/19 and 71-78% of 2021/22 to 2023/24 (45% overall), so a blank means "not in the files" in the early training rows and "no visit" in the test years (dropping the three columns costs 0.028 of ROC AUC, LightGBM on nine expanding windows from November 2019); visits before September 2015 and visits under a predecessor URN are not in it.
- Derived numbers: `days_since_previous_inspection` (the start date less the previous graded inspection's start date; missing for the 1.7% without one) and `years_since_school_opened` (present for 44%: the files record an opening date mostly for academies, which take a new URN and date on conversion, and for new schools).
- Codes: judgements 1-4 as words, an ordered scale (inadequate lowest); 8 (does not apply), 9 (no judgement), "NULL", "Not judged" and a code 0 the codebook does not list (6 previous early-years judgements) are missing. The deprivation quintile stays a number (quintiles of the pupils' home areas): the 2015-2019 file's notes name IDACI 2015; the later files carry no notes, and their quintile shares change (16-24% in the October 2022 file, 19-21% in October 2024), which fits IDACI 2019 there (not stated by the source). "Unknown" stays a category where the files use it. Two exact duplicate rows are kept (inspections the features do not tell apart).
- Anomaly (Features: Read Later): in the files of 2019/20 on the school's characteristics are those of the file's snapshot, as at the end of each year, up to a year after the inspection (one pupil number per school and file), and they change between files. For those 20,729 rows `total_pupils` and `idaci_quintile` come from the newest earlier file read, as known before the visit (the school's latest row there), missing where the school is in none: 74.1% and 71.3% of the test-era rows keep a value. LightGBM over the nine windows scores ROC AUC 0.6887 with the lagged values against 0.6904 with the snapshot, within the noise of about 0.002; log loss 0.4039 against 0.4049. The type and the other characteristics remain the year-end snapshot. In the 2015-2019 file the pupil numbers and the deprivation quintile are per inspection (2,732 of the 3,171 schools inspected twice there have different pupil numbers) and stay, and the local authority is the one the school "currently resides" in.
- New local authorities: North and West Northamptonshire (from 2021/22) and Cumberland and Westmorland and Furness (from 2022/23) appear only in the test years (71, 215 and 191 rows of 2021/22, 2022/23 and 2023/24); the regions carry the area for them. Bournemouth and Poole became "Bournemouth, Christchurch & Poole" from 2018/19, within the training years.
- Selection: most schools come up for inspection on the statutory cycle, the population the use case ranks. Outstanding schools were exempt from routine inspection from 2012 to 2020 and were inspected before 2020 only when the risk assessment raised concerns (851 rows, 27% Yes, all before the test windows; 144 of them gave no grade). Those rows are left out as a kind, a rule that does not read the label, so no training side holds rows selected by risk concerns; the visits stay in the history feature. Since 2020 the formerly exempt schools are inspected again: the 2,798 test rows whose previous grade is outstanding and more than 6 years old are 15.5% of the test rows, 9.6% Yes, and LightGBM over the nine windows ranks them at ROC AUC 0.569 (0.583 with the 851 exempt rows put back, the closest training analogue; both measured before the pupil count and quintile were lagged). No marker: no shipped row is selected by the risk assessment.
- Not in the data: the school performance tables (attainment, progress), the school census (pupil characteristics, attendance) and the parent survey that Ofsted's risk assessment reads; they could be joined by URN from the Department for Education, which would bring the task closer to the deployed model.

## Splits

Expanding-window temporal splits: 9 test window(s) of 4 months, starting at 2024-05-01, 2024-01-01, 2023-09-01, 2023-05-01, 2023-01-01, 2022-09-01, 2022-05-01, 2022-01-01, 2021-09-01, newest first; train is all earlier data up to a gap of 2 months. Each train side keeps only the rows whose label was known (by `publication_date`) before its window starts. The test windows by `inspection_start_date`, as listed: 2024-05-01 to 2024-07-23 (1,882 test, 36,613 train rows); 2024-01-23 to 2024-04-30 (2,236 test, 34,493 train rows); 2023-09-12 to 2023-12-15 (2,547 test, 32,224 train rows); 2023-05-04 to 2023-07-20 (2,040 test, 29,550 train rows); 2023-01-04 to 2023-04-26 (2,702 test, 27,151 train rows); 2022-09-13 to 2022-12-15 (2,215 test, 25,415 train rows); 2022-05-04 to 2022-07-21 (1,376 test, 23,918 train rows); 2022-01-11 to 2022-04-28 (1,461 test, 22,490 train rows); 2021-09-14 to 2021-12-09 (1,546 test, 21,794 train rows).

Leaf L-ORDER.windows: a dated event log whose use case meets later inspections. Ofsted's risk assessment ranks the schools due an inspection before each term and inspects during it, so a test window is one school term of four calendar months (September-December, January-April, May-August), and nine windows cover the three newest academic years with an overall grade, 2021/22 to 2023/24, newest first (the nine splits an IID split of this size would get). The split step drops the training rows still unpublished at the window start (inadequate reports take longest), and the 2-month gap leaves out the last two months, in which only the fast reports, mostly good outcomes, are out yet (0-10% Yes kept against 7-16% of all rows of those months; one window keeps a single row). A smaller lean remains after the gap: of the rows started 2-4 months before a cutoff, those published in time are 1-4 points of Yes rate below all of them (600-1,400 of 22,000-37,000 training rows, largest at September cutoffs, after the summer holidays), what a refit at the term start would see. The history feature covers 2% of 2015/16 rows, 34% of 2018/19 and 71-78% of the test years, so the windows test a visit history the early training rows mostly lack. The term length and the refit before each term are our proposal: Ofsted publishes no cadence for its risk assessment. Windows before September 2021 would test on 2020/21 (69 inspections in the COVID-19 pause) or train below half of the rows. All windows fall under the education inspection framework (from September 2019), while the training sides hold the common inspection framework of 2015-2019 too, as a model refit in those years would have.

9 repeat(s) x 1 fold(s) with seed 4267; train 21,794 to 36,613 rows, test 1,376 to 2,702 rows. Prediction horizon: 4 months. Gap between train and test: 2 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 36613 | 1882 | 2015-09-17 00:00:00 | 2024-02-29 00:00:00 | 2024-05-01 00:00:00 | 2024-07-23 00:00:00 |
| 1 | 0 | 34493 | 2236 | 2015-09-17 00:00:00 | 2023-10-31 00:00:00 | 2024-01-23 00:00:00 | 2024-04-30 00:00:00 |
| 2 | 0 | 32224 | 2547 | 2015-09-17 00:00:00 | 2023-06-29 00:00:00 | 2023-09-12 00:00:00 | 2023-12-15 00:00:00 |
| 3 | 0 | 29550 | 2040 | 2015-09-17 00:00:00 | 2023-02-28 00:00:00 | 2023-05-04 00:00:00 | 2023-07-20 00:00:00 |
| 4 | 0 | 27151 | 2702 | 2015-09-17 00:00:00 | 2022-10-26 00:00:00 | 2023-01-04 00:00:00 | 2023-04-26 00:00:00 |
| 5 | 0 | 25415 | 2215 | 2015-09-17 00:00:00 | 2022-06-22 00:00:00 | 2022-09-13 00:00:00 | 2022-12-15 00:00:00 |
| 6 | 0 | 23918 | 1376 | 2015-09-17 00:00:00 | 2022-02-24 00:00:00 | 2022-05-04 00:00:00 | 2022-07-21 00:00:00 |
| 7 | 0 | 22490 | 1461 | 2015-09-17 00:00:00 | 2021-10-26 00:00:00 | 2022-01-11 00:00:00 | 2022-04-28 00:00:00 |
| 8 | 0 | 21794 | 1546 | 2015-09-17 00:00:00 | 2021-06-29 00:00:00 | 2021-09-14 00:00:00 | 2021-12-09 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows ofsted_school_inspection_outcomes`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | unseen_categories |
|---|---|---|---|---|---|---|---|---|
| 0 | May 2024 - Jul 2024 | 1882 | 0.92 | Yes 9.9% (about 187) | Yes 17.4% (about 6,385) | 1.623 | days_since_previous_inspection (1.62), latest_visit_outcome (1.50), days_since_… | 0.0005 |
| 1 | Jan 2024 - Apr 2024 | 2236 | 0.867 | Yes 9.3% (about 209) | Yes 18.1% (about 6,228) | 1.614 | days_since_previous_inspection (1.61), latest_visit_outcome (1.39), days_since_… | 0.0018 |
| 2 | Sep 2023 - Dec 2023 | 2547 | 0.81 | Yes 10.8% (about 275) | Yes 18.9% (about 6,102) | 1.477 | days_since_previous_inspection (1.48), latest_visit_outcome (1.18), days_since_… | 0.0012 |
| 3 | May 2023 - Jul 2023 | 2040 | 0.742 | Yes 10.0% (about 203) | Yes 19.3% (about 5,694) | 2.112 | latest_visit_outcome (2.11), days_since_previous_inspection (1.90), days_since_… | 0 |
| 4 | Jan 2023 - Apr 2023 | 2702 | 0.682 | Yes 10.9% (about 295) | Yes 19.9% (about 5,414) | 2.716 | days_since_previous_inspection (2.72), days_since_latest_visit (1.82), latest_v… | 0.0033 |
| 5 | Sep 2022 - Dec 2022 | 2215 | 0.639 | Yes 15.8% (about 350) | Yes 20.1% (about 5,102) | 2.909 | days_since_previous_inspection (2.91), days_since_latest_visit (1.68), latest_v… | 0.0113 |
| 6 | May 2022 - Jul 2022 | 1376 | 0.601 | Yes 16.2% (about 223) | Yes 20.3% (about 4,861) | 2.793 | days_since_previous_inspection (2.79), days_since_latest_visit (1.84), latest_v… | 0.0087 |
| 7 | Jan 2022 - Apr 2022 | 1461 | 0.565 | Yes 15.0% (about 219) | Yes 21.1% (about 4,750) | 2.915 | days_since_previous_inspection (2.91), days_since_latest_visit (2.19), latest_v… | 0.0021 |
| 8 | Sep 2021 - Dec 2021 | 1546 | 0.548 | Yes 17.5% (about 270) | Yes 21.0% (about 4,570) | 2.834 | days_since_previous_inspection (2.83), days_since_latest_visit (2.56), latest_v… | 0.0265 |

## Decisions

### 1. The kind of inspection is not a feature

Ofsted's risk assessment, the decision the task stands for, chooses whether a school gets a graded or a short ungraded inspection, so the kind does not exist yet at the prediction point. With it the benchmark would mostly score reading back Ofsted's own choice.

| rows | the kind alone | model without the kind | model with the kind |
|---|---|---|---|
| all rows | 0.732 | 0.715 | 0.812 |
| good or outstanding before (graded or short inspection due) | 0.776 | 0.68 | 0.843 |

### 2. A 2-month gap beside the publication filter

In the two months before a term only the fast reports are published, and fast reports are mostly good outcomes (0-10% Yes kept against 7-16% of all rows of those months; one window keeps a single row). The gap leaves those months out; it moves the mean prediction towards the observed rate at no measurable cost.

| training side | training rows (mean) | ROC AUC | log loss | mean prediction (observed 0.128) |
|---|---|---|---|---|
| published before the term | 29009 | 0.8106 | 0.3175 | 0.107 |
| published before the term, 2-month gap | 28890 | 0.8085 | 0.3172 | 0.118 |

## Bundle checks

0 error(s), 0 warning(s), 2 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicate_rows`: 2 exact duplicate row(s) (0.0% of the data). (hint: Duplicates spread across train and test inflate scores — deduplicate unless the repetition is meaningful.)
- **info** `splits_feature_rare_rate_shift`: 2 feature(s) mostly one value whose other values become much rarer or more common in a test window: `religious_ethos` (r0f0 2.07% of the train rows other than Does not apply, 3.20% of the test rows); `previous_safeguarding_effective` (r2f0 2.58% of the train rows other than Yes, 4.93% of the test rows). (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

## Data checks

### Feature summary

<details>
<summary>Show the table (27 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| previous_sixth_form_provision | category | 37244 | 93.58 | 4 | Good, Requires improvement, Outstanding, Inadequate |
| previous_safeguarding_effective | category | 29516 | 74.16 | 2 | Yes, No |
| previous_early_years_provision | category | 24706 | 62.08 | 4 | Good, Outstanding, Requires improvement, Inadequate |
| latest_visit_outcome | category | 22415 | 56.32 | 20 | Yes - improving (good), graded: Good, School remains Good, graded: Requires imp… |
| latest_visit_kind | category | 22021 | 55.33 | 13 | ungraded inspection of a good or outstanding school, graded inspection, monitor… |
| religious_ethos | category | 4259 | 10.7 | 22 | Does not apply, Unknown, Church of England, Christian, Roman Catholic, Church o… |
| designated_religious_character | category | 3762 | 9.45 | 29 | Does not apply, Church of England, Roman Catholic, Christian, Jewish, Church of… |
| previous_inspection_same_school | category | 692 | 1.74 | 2 | Yes, No |
| previous_leadership_and_management | category | 692 | 1.74 | 4 | Good, Requires improvement, Outstanding, Inadequate |
| previous_overall_effectiveness | category | 692 | 1.74 | 4 | Good, Requires improvement, Outstanding, Inadequate |
| school_type_at_previous_inspection | category | 692 | 1.74 | 22 | Community School, Voluntary Aided School, Voluntary Controlled School, Academy … |
| admissions_policy | category | 0 | 0 | 7 | Not applicable, Non-selective, Comprehensive, Unknown, Selective, Modern, Not c… |
| faith_grouping | category | 0 | 0 | 6 | Non-faith, Christian, Jewish, Muslim, Other faith, Other faiths |
| local_authority | category | 0 | 0 | 158 | Lancashire, Kent, Essex, Hertfordshire, Hampshire, Derbyshire, Birmingham, Norf… |
| ofsted_phase | category | 0 | 0 | 5 | Primary, Secondary, Special, Nursery, PRU |
| ofsted_region | category | 0 | 0 | 8 | North East, Yorkshire and the Humber, South East, North West, East of England, … |
| previous_category_of_concern | category | 0 | 0 | 3 | None, SM, SWK |
| region | category | 0 | 0 | 10 | South East, North West, East of England, London, West Midlands, South West, Eas… |
| sixth_form | category | 0 | 0 | 4 | Does not have a sixth form, Has a sixth form, Not applicable, Not recorded |
| type_of_education | category | 0 | 0 | 21 | Community School, Academy Converter, Voluntary Aided School, Academy Sponsor Le… |
| requires_improvement_or_inadequate | category | 0 | 0 | 2 | No, Yes |
| inspection_start_date | datetime64\[ns\] | 0 | 0 | 975 | 2023-03-21 00:00:00, 2023-03-28 00:00:00, 2023-06-27 00:00:00, 2024-05-08 00:00… |
| years_since_school_opened | float64 | 22147 | 55.65 | 5366 | 2.7789, 2.9405, 4.3778, 4.397, 4.4381, 4.3614, 2.9596, 4.3641, 2.8611, 4.4517 |
| days_since_latest_visit | float64 | 22021 | 55.33 | 1720 | 1974.0, 1995.0, 1967.0, 1988.0, 1953.0, 2002.0, 1946.0, 1925.0, 1981.0, 1939.0 |
| idaci_quintile | float64 | 6812 | 17.12 | 5 | 4.0, 5.0, 3.0, 2.0, 1.0 |
| total_pupils | float64 | 5468 | 13.74 | 1661 | 208.0, 209.0, 207.0, 205.0, 206.0, 210.0, 211.0, 203.0, 204.0, 240.0 |
| days_since_previous_inspection | float64 | 692 | 1.74 | 3505 | 1463.0, 1456.0, 1449.0, 1372.0, 1358.0, 1351.0, 1337.0, 1442.0, 1462.0, 1407.0 |

</details>

### Target distribution

| requires_improvement_or_inadequate | count | pct |
|---|---|---|
| No | 33010 | 82.94 |
| Yes | 6790 | 17.06 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| idaci_quintile | 32988 | 3.11601 | 1.39195 | 1 | 5 |
| total_pupils | 34332 | 362.508 | 327.913 | 0 | 3012 |
| days_since_latest_visit | 17779 | 1478.57 | 654.392 | 49 | 2997 |
| days_since_previous_inspection | 39108 | 2147.11 | 1115.04 | 196 | 6384 |
| years_since_school_opened | 17653 | 9.08042 | 13.4952 | 0.473648 | 124.537 |

### Categorical features

<details>
<summary>Show the table (100 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| admissions_policy | 1 | Not applicable | 32551 | 81.79 |
| admissions_policy | 2 | Non-selective | 4017 | 10.09 |
| admissions_policy | 3 | Comprehensive | 2027 | 5.09 |
| admissions_policy | 4 | Unknown | 904 | 2.27 |
| admissions_policy | 5 | Selective | 186 | 0.47 |
| designated_religious_character | 1 | Does not apply | 23974 | 60.24 |
| designated_religious_character | 2 | Church of England | 8141 | 20.45 |
| designated_religious_character | 3 | &lt;NA> | 3762 | 9.45 |
| designated_religious_character | 4 | Roman Catholic | 3347 | 8.41 |
| designated_religious_character | 5 | Christian | 125 | 0.31 |
| faith_grouping | 1 | Non-faith | 27763 | 69.76 |
| faith_grouping | 2 | Christian | 11862 | 29.8 |
| faith_grouping | 3 | Jewish | 92 | 0.23 |
| faith_grouping | 4 | Muslim | 48 | 0.12 |
| faith_grouping | 5 | Other faith | 26 | 0.07 |
| inspection_start_date | 1 | 2023-03-21 00:00:00 | 200 | 0.5 |
| inspection_start_date | 2 | 2023-03-28 00:00:00 | 185 | 0.46 |
| inspection_start_date | 3 | 2023-06-27 00:00:00 | 173 | 0.43 |
| inspection_start_date | 4 | 2024-05-08 00:00:00 | 173 | 0.43 |
| inspection_start_date | 5 | 2023-04-25 00:00:00 | 172 | 0.43 |
| latest_visit_kind | 1 | &lt;NA> | 22021 | 55.33 |
| latest_visit_kind | 2 | ungraded inspection of a good or outstanding school | 10212 | 25.66 |
| latest_visit_kind | 3 | graded inspection | 2007 | 5.04 |
| latest_visit_kind | 4 | monitoring visit, requires improvement | 1620 | 4.07 |
| latest_visit_kind | 5 | graded reinspection, requires improvement, first | 1464 | 3.68 |
| latest_visit_outcome | 1 | &lt;NA> | 22415 | 56.32 |
| latest_visit_outcome | 2 | Yes - improving (good) | 3740 | 9.4 |
| latest_visit_outcome | 3 | graded: Good | 3732 | 9.38 |
| latest_visit_outcome | 4 | School remains Good | 2508 | 6.3 |
| latest_visit_outcome | 5 | graded: Requires improvement | 2233 | 5.61 |
| local_authority | 1 | Lancashire | 1144 | 2.87 |
| local_authority | 2 | Kent | 1064 | 2.67 |
| local_authority | 3 | Essex | 998 | 2.51 |
| local_authority | 4 | Hertfordshire | 962 | 2.42 |
| local_authority | 5 | Hampshire | 954 | 2.4 |
| ofsted_phase | 1 | Primary | 29952 | 75.26 |
| ofsted_phase | 2 | Secondary | 6299 | 15.83 |
| ofsted_phase | 3 | Special | 2063 | 5.18 |
| ofsted_phase | 4 | Nursery | 812 | 2.04 |
| ofsted_phase | 5 | PRU | 674 | 1.69 |
| ofsted_region | 1 | North East, Yorkshire and the Humber | 6279 | 15.78 |
| ofsted_region | 2 | South East | 6124 | 15.39 |
| ofsted_region | 3 | North West | 5764 | 14.48 |
| ofsted_region | 4 | East of England | 4625 | 11.62 |
| ofsted_region | 5 | London | 4571 | 11.48 |
| previous_category_of_concern | 1 | None | 38370 | 96.41 |
| previous_category_of_concern | 2 | SM | 1020 | 2.56 |
| previous_category_of_concern | 3 | SWK | 410 | 1.03 |
| previous_early_years_provision | 1 | &lt;NA> | 24706 | 62.08 |
| previous_early_years_provision | 2 | Good | 10358 | 26.03 |
| previous_early_years_provision | 3 | Outstanding | 2294 | 5.76 |
| previous_early_years_provision | 4 | Requires improvement | 2200 | 5.53 |
| previous_early_years_provision | 5 | Inadequate | 242 | 0.61 |
| previous_inspection_same_school | 1 | Yes | 31822 | 79.95 |
| previous_inspection_same_school | 2 | No | 7286 | 18.31 |
| previous_inspection_same_school | 3 | &lt;NA> | 692 | 1.74 |
| previous_leadership_and_management | 1 | Good | 26588 | 66.8 |
| previous_leadership_and_management | 2 | Requires improvement | 5983 | 15.03 |
| previous_leadership_and_management | 3 | Outstanding | 5377 | 13.51 |
| previous_leadership_and_management | 4 | Inadequate | 1160 | 2.91 |

(40 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
