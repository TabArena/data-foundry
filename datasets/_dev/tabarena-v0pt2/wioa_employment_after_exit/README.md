---
report_format: data-foundry-report-v2
unique_name: wioa_employment_after_exit
container_format: 2
checksum: v2:9f0a57e8f918ea4a23564dd45c0df5abc7e2a72ff5315e31c5cd65dff43f326b
build: null
build_stale: false
data:
  n_rows: 1023443
  n_features: 162
  dtypes:
    category: 100
    datetime64[ns]: 56
    float64: 6
    string: 1
  n_test_dataset_rows: null
task:
  target: employed_2nd_quarter_after_exit
  problem_type: binary_classification
  metric: roc_auc
  metric_origin: fallback
  scoring_columns: null
  split_regime: temporal_non_iid
  stratify_on: employed_2nd_quarter_after_exit
  time_on: pirl901_date_program_exit
  group_on: null
  group_labels: null
  group_time_on: null
  grouping: null
splits:
  n_repeats: 3
  n_folds: 1
  random_state: 4267
  time_horizon: 3
  time_horizon_unit: months
  time_gap: 12
  time_gap_unit: months
  reason: 'A test window is one quarter of exits, and each trains on the exits up
    to twelve months before it: the outcome''s delay (SPLIT-10; curator''s choice,
    2026-12-04). The outcome of an exit is employment in the second quarter after
    its exit quarter E, read from wage records, and DOL builds a two-quarter lag into
    its reporting "to allow time for reporting participant exit and conducting direct
    wage record match", after which a missing match is "converted to $0 permanently"
    (TEGL 10-16, Change 3); so the outcome is complete at the end of E+4, and DOL''s
    periods table first reports it in the quarterly report for E+4. A refit at a window''s
    start therefore holds the complete outcomes of the exits up to four quarters before
    it. No later or fewer quarterly windows keep SPLIT-14''s floor with three windows:
    the frame ends with December 2024 (January to March 2025 is out, see the notes),
    two windows break the three-window minimum, and with January to March 2025 back
    the oldest of three later quarters would still train on 49.4%. So the three newest
    quarters stay, each a different season (SPLIT-15), and the oldest, April to June
    2024, trains on 43.6% of the rows, under half, as the curator''s exception for
    the floor (2026-12-04); the others train on 52.9% and 61.2%. The person''s history
    feature reads exits at least five quarters back, whose outcome is complete by
    the row''s exit quarter. The exits of October 2023 to March 2024 (153,776, 15.0%)
    fall in the gap of every window and are in no split.'
  n_train:
    min: 445976
    max: 626808
  n_test:
    min: 75283
    max: 88374
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos:
  - dataset_duplicates_skipped
  - dataset_pure_feature_value_skipped
  - splits_rows_unused
  - splits_feature_rare_rate_shift
  accepted:
    splits_train_under_half: April to June 2024 trains on 43.6% of the rows under
      the twelve-month gap, the outcome's delay after DOL's two-quarter reporting
      lag; no later or fewer quarterly layout keeps three windows above half, so the
      curator accepts it as the exception for the floor (2026-12-04, review issue
      5, D).
    dataset_constant_column: 'pirl913_indian_native_american_programs is 1 or blank:
      the layout has no code for not served, so the blank is the other level (217
      of 1,023,443 exits); kept as a programme flag the case manager knows (the curator,
      2026-12-02).'
decisions:
- 'The population: Title I exits of 2022 to 2024'
- Exits by quarter and file
- Dates after the exit set to missing
- Codes set to missing
- Occupation, industry and CIP codes decoded from the official tables
- Items dropped as grounds the actor may not base a service on
- The person's previous known outcome
- Exits without a usable SSN, kept
---

# wioa_employment_after_exit

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Binary classification of `employed_2nd_quarter_after_exit`, scored with `roc_auc` on temporal splits by `pirl901_date_program_exit`. 1,023,443 rows and 162 features. Source: GOV Website (2026).

Not built yet. The current definition gives checksum `v2:9f0a57e8f918ea4a23564dd45c0df5abc7e2a72ff5315e31c5cd65dff43f326b`.

## In brief

**Question.** Will a person leaving a US public workforce programme (WIOA Title I adult, dislocated-worker or Dislocated Worker Grant services) be employed in the second calendar quarter after the quarter of exit?

**Use case.** For example, a WIOA Title I case manager or local workforce board, when a participant's last planned service is given, estimates the chance of employment in the second quarter after exit, to decide whom to keep in services or offer the twelve months of follow-up.

**One row.** One exit of one person (a period of participation) with Title I adult, dislocated-worker or Dislocated Worker Grant funding in DOL's WIOA public use files, exits from January 2022 to December 2024 in the cohort of DOL's second-quarter employment rate.

**Predicted.** Whether the person had unsubsidized employment in the second quarter after the exit quarter, mostly from state unemployment insurance wage records.

**Known at prediction time.** What was recorded at entry (barriers, education, prior employment and altered prior wages), the programmes and funding streams, the services and training up to the last service, and the outcome of the person's exit a year or more before, if any.

**What the test data stands for.** Each test window is one quarter of exits (April to December 2024); training is the exits up to twelve months before it, whose outcome is complete, after DOL's two-quarter reporting lag, when the window starts.

**Our changes to the source.** We combine three quarterly files, keep the Title I exits in DOL's employment-rate cohort, drop every item recorded after the exit and the items on race, ethnicity, sex, age and disability with those that reveal them, blank service dates after the exit, write occupation, industry and field-of-study codes with their official titles, and add the person's previous known outcome.

> **Use case fit: approximate (a stand-in with a known gap).** DOL scores states on this outcome and decides on state aggregates; the per-person follow-up decision is ours. The file lacks whether the person was placed in a job at closure and the UI claimant status, which a case manager has, and its prior wages and codes were altered for disclosure control.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |
| [`cip_2020_codes.csv`](cip_2020_codes.csv) | Read by `dataset.py`. |
| [`naics_2022_codes.csv`](naics_2022_codes.csv) | Read by `dataset.py`. |
| [`soc_2018_structure.csv`](soc_2018_structure.csv) | Read by `dataset.py`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/wioa_employment_after_exit.md`](../../../../curation/records/wioa_employment_after_exit.md)
- The original source: <https://www.dol.gov/agencies/eta/performance/results/national>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/wioa_employment_after_exit/`. To get them:

```text
The WIOA Individual Performance Records public use files of the US Department of Labor, Employment and Training Administration (no login): PY 2025 Q3 from the national results page, PY 2024 Q4 and PY 2023 Q4 from its Performance Data Archive page (https://www.dol.gov/node/167922). The PY 2023 Q4 link ends in .csv and serves the unzipped CSV (5.4 GB).

mkdir -p local-data-warehouse/wioa_employment_after_exit && cd local-data-warehouse/wioa_employment_after_exit
wget https://www.dol.gov/media/WIOAPUDFPY25Q3.parquet
wget https://www.dol.gov/sites/dolgov/files/ETA/Performance/pdfs/PY2025/WIOAPUDFPY24Q4.parquet
wget https://www.dol.gov/sites/dolgov/files/ETA/Performance/pdfs/PY2023/Q4/WIOAPerformanceRecords_PY2023Q4_PUBLIC.csv
wget "https://www.dol.gov/sites/dolgov/files/ETA/Performance/pdfs/PY2025/WIOA%20Performance%20Records%20Public%20Use%20File%20Record%20Layout%20PY2025Q3.pdf"
wget "https://www.dol.gov/sites/dolgov/files/ETA/Performance/pdfs/PY2025/WIOA%20Performance%20Records%20Public%20Use%20File%20Disclaimer_PY2025.pdf"

The first run writes wioa_exiters_q2_employment.parquet next to them (`_prepare_raw_files`: the matured exits of each file's range, all programmes).
```

On first use, `_prepare_raw_files` writes `wioa_exiters_q2_employment.parquet` into the same folder.

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/wioa_employment_after_exit   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/wioa_employment_after_exit   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | GOV Website: https://www.dol.gov/agencies/eta/performance/results/national |
| year | 2026 |
| domain | social science |
| license | Public domain (US Government work); DOL ETA's disclaimer makes receipt of the data an agreement to use it for valid research purposes only, not to identify any individual, and to suppress published summaries of fewer than 3 individuals |
| data_tags | Non-IID, Temporal, Spatial |
| reference | dol_eta_wioa_performance_records_2026 |
| rows x columns | 1,023,443 x 163 |
| task.target | employed_2nd_quarter_after_exit |
| task.problem_type | binary_classification |
| task.metric | roc_auc |
| task.split_regime | temporal_non_iid |
| task.stratify_on | employed_2nd_quarter_after_exit |
| task.time_on | pirl901_date_program_exit |

**Metric**

| field | value |
|---|---|
| name | `roc_auc` (standard; takes proba; higher is better) |
| origin | fallback: the default for the problem type: the source defines no metric the task would use in practice |
| definition | area under the ROC curve |
| reason | DOL scores the employment rate in the second quarter after exit as a share of a state's exiters (the WIOA primary indicator, TEGL 26-15), with no score for a prediction per person; the statistical adjustment model of TEGL 26-15 Attachment II is a fixed-effects regression on state-quarter aggregates and reports no prediction metric. The screening found no paper predicting PIRL 1602 per person. ROC AUC scores the ranking a follow-up list needs; no source fixes a share, a capacity or a cost (follow-up reaches 0.2% to 36% of a state's Title I exits). |

<details>
<summary>Feature types: 69 categorical, 2 ordinal, 1 string, 56 datetime</summary>

- categorical (69): `pirl105_special_project_id_1`, `pirl106_special_project_id_2`, `pirl107_special_project_id_3`, `pirl108a_local_board_1st`, `pirl108b_local_board_2nd`, `pirl108c_local_board_3rd`, `pirl300_veteran`, `pirl302_campaign_veteran`, `pirl305_transitioning_service_member`, `pirl307_tap_workshop_prior_3_years`, `pirl309_hvrp_participant`, `pirl310_hvrp_grantee_1`, `pirl315_other_significant_barrier`, `pirl316_active_duty_military_spouse`, `pirl402_long_term_unemployed_at_entry`, `pirl403_occupation_prior_employment`, `pirl404_industry_1st_quarter_prior`, `pirl405_industry_2nd_quarter_prior`, `pirl406_industry_3rd_quarter_prior`, `pirl600_tanf`, `pirl603_snap`, `pirl604_other_public_assistance`, `pirl800_homeless_at_entry`, `pirl801_ex_offender_at_entry`, `pirl802_low_income_at_entry`, `pirl804_basic_skills_deficient`, `pirl805_cultural_barriers`, `pirl806_single_parent`, `pirl807_displaced_homemaker`, `pirl910_adult_education`, `pirl912_nfjp_grant`, `pirl913_indian_native_american_programs`, `pirl921_snap_employment_training`, `pirl930_pay_for_performance`, `pirl931_registered_apprenticeship`, `pirl934_rapid_response_event`, `pirl936_reentry_employment_adult_grant`, `pirl938_h1b_grant`, `pirl1211_transitional_job`, `pirl1300_received_training`, `pirl1305_training_provider_cip_code`, `pirl1306_training_occupation_code_1`, `pirl1307_training_completed_1`, `pirl1311_training_occupation_code_2`, `pirl1312_training_completed_2`, `pirl1316_training_occupation_code_3`, `pirl1317_training_completed_3`, `pirl1319_individual_training_account`, `pirl1320_pell_grant_recipient`, `pirl1332_postsecondary_education_during_program`, `pirl1333_training_by_private_sector`, `pirl1401_enrolled_secondary_education`, `pirl1500_needs_related_payments`, `pirl2003_dwg_grant`, `pirl2413_incarcerated_at_entry`, `state`, `calc4002_dislocated_worker_funding_stream`, `calc4004_dislocated_worker_grant`, `calc4030_study_toward_industry_certificate`, `calc4031_study_toward_apprenticeship_certificate`, `calc4032_study_toward_license`, `calc4033_study_toward_associate_degree`, `calc4034_study_toward_baccalaureate_degree`, `calc4035_study_toward_community_college_certificate`, `calc4036_study_toward_secondary_diploma`, `calc4037_study_toward_employment`, `calc4038_study_toward_skill_gain`, `previous_known_outcome`, `employed_2nd_quarter_after_exit`
- ordinal (2): `pirl1328_training_virtual_online (In-person only < Mix of in-person and virtual < Virtual or online)`, `pirl3004_individualized_services_virtual (In-person only < Mix of in-person and virtual < Virtual or online)`
- string (1): `pirl1301_training_provider_name`
- datetime (56): `pirl304_date_military_separation`, `pirl306_date_covered_person_entry`, `pirl410_date_actual_dislocation`, `pirl900_date_program_entry`, `pirl901_date_program_exit`, `pirl933_date_first_dwg_service`, `pirl1000_date_first_self_service`, `pirl1001_date_first_staff_assisted_service`, `pirl1003_date_last_staff_assisted_basic_service`, `pirl1004_date_last_career_service`, `pirl1005_date_last_dvop_staff_assisted_service`, `pirl1102_date_last_career_guidance`, `pirl1104_date_last_job_search_assistance`, `pirl1105_date_last_referred_to_employment`, `pirl1106_date_last_referred_federal_training`, `pirl1107_date_last_placed_federal_training`, `pirl1108_date_last_referred_federal_job`, `pirl1109_date_last_referred_federal_contractor_job`, `pirl1110_date_last_entered_federal_job`, `pirl1111_date_last_entered_federal_contractor_job`, `pirl1113_date_last_referred_other_assistance`, `pirl1116_date_last_other_staff_assisted_service`, `pirl1200_date_first_individualized_service`, `pirl1201_date_last_individualized_service`, `pirl1202_date_employment_plan_created`, `pirl1203_date_last_internship_work_experience`, `pirl1206_date_financial_literacy_services`, `pirl1210_date_pre_vocational_activities`, `pirl1213_date_last_dvop_individualized_service`, `pirl1214_date_last_dvop_job_search`, `pirl1215_date_last_dvop_referred_to_employment`, `pirl1216_date_last_dvop_referred_federal_training`, `pirl1217_date_last_dvop_referred_federal_job`, `pirl1218_date_last_dvop_referred_federal_contractor_job`, `pirl1219_date_last_dvop_other_basic_service`, `pirl1220_date_last_dvop_career_guidance`, `pirl1221_date_last_dvop_entered_federal_job`, `pirl1222_date_last_dvop_entered_federal_contractor_job`, `pirl1302_date_entered_training_1`, `pirl1308_date_completed_or_withdrew_training_1`, `pirl1309_date_entered_training_2`, `pirl1313_date_completed_or_withdrew_training_2`, `pirl1314_date_entered_training_3`, `pirl1318_date_completed_or_withdrew_training_3`, `pirl1409_date_last_supportive_services`, `pirl1501_date_last_rapid_response_services`, `pirl1806_date_last_skill_gain_efl`, `pirl1807_date_last_skill_gain_postsecondary_transcript`, `pirl1808_date_last_skill_gain_secondary_transcript`, `pirl1809_date_last_skill_gain_training_milestone`, `pirl1810_date_last_skill_gain_skills_progression`, `pirl1811_date_enrolled_credential_program`, `pirl1813_date_completed_credential_program`, `pirl2001_date_completion_dwg_services`, `pirl2414_date_released_from_incarceration`, `pirl2516_date_postsecondary_placement`

</details>

<details>
<summary>BibTeX</summary>

```bibtex
@misc{dol_eta_wioa_performance_records_2026,
  title = {{WIOA} Individual Performance Records (Public Use File), {PY} 2023 {Q4}, {PY} 2024 {Q4} and {PY} 2025 {Q3}},
  author = {{U.S. Department of Labor, Employment and Training Administration}},
  year = {2026},
  howpublished = {\url{https://www.dol.gov/agencies/eta/performance/results/national}},
  note = {Record layout: PY 2025 Q3 WIOA Performance Records Public Use File, Social Policy Research Associates, July 2026}
}
```

</details>

## Sample rows

The first 5 of 1,023,443 rows of the final frame (the oldest rows: the frame is sorted by `pirl901_date_program_exit`); 12 of 163 columns, the target first. Cells are cut at 40 characters.

| employed_2nd_quarter_after_exit | pirl105_special_project_id_1 | pirl106_special_project_id_2 | pirl107_special_project_id_3 | pirl108a_local_board_1st | pirl108b_local_board_2nd | pirl108c_local_board_3rd | pirl300_veteran | pirl301_eligible_veteran_status | pirl302_campaign_veteran | pirl304_date_military_separation | pirl305_transitioning_service_member |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Yes | nan | nan | nan | 13255 | 13903 | nan | 0 | No | nan | NaT | 0 |
| No | nan | nan | nan | 13275 | 13903 | nan | 0 | No | nan | NaT | 0 |
| Yes | nan | nan | nan | 39195 | 39903 | nan | 0 | No | nan | NaT | nan |
| Yes | nan | nan | nan | 13255 | 13903 | nan | 0 | No | nan | NaT | 0 |
| Yes | nan | nan | nan | 13255 | 13903 | nan | 0 | No | nan | NaT | 0 |

## Curation notes

We start with three WIOA Individual Performance Records public use files of DOL ETA (PIRL items; record layout by Social Policy Research Associates, SPRA): PY 2023 Q4 (report quarter ending 2024-06-30), PY 2024 Q4 (2025-06-30) and PY 2025 Q3 (2026-03-31).

- Prediction point: the last planned service of a Title I participant, when the case manager closes the case. The exit (PIRL 901: the last service that is not self-service, information-only or follow-up) is recorded once 90 days pass with no service and none planned, and is then dated back to that service (20 CFR 677.150(c)). Everything recorded at entry or during participation up to that day is known; every outcome after it is not.
- Population: the Title I exits in DOL's second-quarter employment-rate cohort (CALC 4013 not blank: no reportable individuals, and none of the PIRL 923 exclusions such as institutionalised, medical or deceased exits, which are DOL's own denominator) with an adult, dislocated-worker or Dislocated Worker Grant funding stream (CALC 4001, 4002 or 4004). Follow-up services exist only for adult and dislocated-worker participants placed in employment (20 CFR 678.430(c), 680.150(c)); no Wagner-Peyser-only exit of PY 2025 Q3 carries a follow-up date. So the 6,425,103 cohort exits served only by Wagner-Peyser, veterans' or youth programmes leave (USE-1, USE-5; the 149,880 exits served only by youth funds are scored by DOL's Youth indicator, which counts education too). Kept: 1,023,443 exits of 2022 to 2024 (employment rate 0.719): 587,312 with adult, 474,777 with dislocated-worker and 44,472 with DWG funding; 715,100 also had Wagner-Peyser services.
- Files: each file holds a rolling ten quarters and fills the outcome only for exits up to four quarters before its report quarter (SPRA: "Set to blank outcomes when it was too soon to report complete data"). We take the exits of 2022 from PY 2023 Q4, January to September 2023 from PY 2024 Q4 and October 2023 on from PY 2025 Q3, so each exit comes from the newest file that holds its outcome and no exit is taken twice. Where two files hold the same matured quarter the newer one revises it a little (all programmes, October 2023 to June 2024: 13,986 of 1,642,717 matched exits changed their label, 9,344 to employed). Older files on the archive page are left out: 12 quarters give three quarterly windows with the gap and more than half the rows in training.
- Newest exits (LEAK-24): the prepared file runs to March 2025, but January to March 2025 (74,729 Title I exits) leave the frame. Their labels are DOL's first report, which later reports revise (Title I rate +0.01 to +0.72 points from the first report to the second), and Texas's wage records for calendar 2025Q3 were incomplete in PY 2025 Q3: its 2025Q1 exits read 0.398 employed in the second quarter after exit against 0.623 in the first, where every other state-quarter differs by at most a few points (SPRA's Appendix B writes "not yet available" as 0 once data are due). The test windows now hold their exits at DOL's second (October to December 2024), third and fourth report; on July to September 2024 the second report scored within 0.0002 ROC AUC of the third. Leak probe 13 still flags a mild rise of the rate of No over the newest four months pooled (z +3.2, no single month out of band): the drift of the rate (0.747 in 2022Q1, 0.700 in 2023Q4, 0.689 in 2024Q4) plus at most the second report's lag on October to December 2024 (about 0.5 points of rate, all programmes). Revisit with PY 2025 Q4, which brings January to March 2025 to its second report: move the windows forward a quarter if Texas's 2025Q3 wages are complete there.
- Dropped: the 98 Title I exits of American Samoa (all not employed) and those of Palau (none left): Appendix B, PIRL 1704, "State reported no wages in the 2nd quarter after exit quarter ... All records were '0'", so their label records missing wage records, not employment (LEAK-39, LEAK-25).
- Target: `employed_2nd_quarter_after_exit`, "Yes" when PIRL 1602 is 1. SPRA set it to 1 when wages in the quarter were above 0, and treated a missing or "not yet available" code as 0 once complete data were expected (Appendix B). The layout says the codes of PIRL 1600-1607 are "modified to avoid disclosing the data source"; on the PY 2025 Q3 cohort PIRL 1602 equals CALC 4013 on every row and is 1 exactly when the quarter's wages are above 0, except 45 of 2.44M employed rows (supplemental sources), so it keeps its 0/1 meaning.
- Dropped as recorded after the exit (LEAK-10): employment, wages, occupation and industry in the quarters after exit (PIRL 1600-1618, 1703-1706), credentials (1800-1805, attainable up to a year after exit; 1814), youth placement (1900, 1901), post-exit education (1406), follow-up services (1412, 1503), employment at completion of a DWG (2002, counted over the whole exit quarter) and the calculated outcome items (CALC 4014-4019).
- Dropped: the most recent dates of self-service, information-only and workforce-information services and of reportable-individual contact (PIRL 1002, 1100, 1101, 1103, 1007). These do not extend participation, so on the PY 2025 Q3 cohort (all programmes) the dates fall after the exit for 699k, 194k, 494k, 173k and 235k of 3.68M rows; blanking them would leave a date missing exactly when the person came back after the exit (the first self-service date, PIRL 1000, still says whether they used it before). A date after the exit carries next to no signal alone (ROC AUC 0.499 to 0.500 for each column's flag), so the drop is for the timing (LEAK-10) and costs little.
- Dates later than the exit date are set to missing (PIRL 1000, 1409, 1410, 1806-1810, 2516, and the military separation date 304, a planned separation for 496 exits; counts in the decision below): a first self-service, a supportive service or mentoring in follow-up, a skill gain or a placement reported after the exit is not known at the exit.
- Dropped as identifiers or copies: the encrypted person id (PIRL 100, used for the person's history below), the program year of exit (CALC 4040, from the exit date), the single-response race (CALC 4020), the category of disability (PIRL 203, spelled out by CALC 4021-4029), the reportable-individual flag and PIRL 923 (constant on this cohort), the skill-gain items CALC 4007-4012 (empty), PIRL 920 and 937 (only a placeholder) and the second and third HVRP grantees (PIRL 311 and 313, set for 1 exit each; the reasons, 312 and 314, stay). The calculated items that recode one kept item exactly go (CLEAN-5): CALC 4001 (PIRL 903 set), 4005 (PIRL 918 code 1) and 4041 (PIRL 914 code 1 or 2); CALC 4002 (from PIRL 904 or 909) and 4004 (from the DWG grant) differ from their items in 21,983 and 922 exits and stay as DOL's stream assignment.
- Dropped (SEL-1): race (PIRL 211-215), Hispanic ethnicity (210) and sex (201). The actor is a recipient under WIOA section 188, and 29 CFR 38.6(b) bars it from giving "any aid, benefit, service, or training that is different" on the basis of race, color, religion, sex, national origin, age, disability or political affiliation; DOL's own per-person profiling model for reemployment services may not use age, race, ethnic group, sex, color, national origin or disability (UIPL 41-94). DOL's statistical adjustment model (TEGL 26-15 Attachment II) uses some of them, but on state-quarter aggregates to set state targets, not to allocate a service to a person. Dropping them costs nothing measurable (ROC AUC -0.001 to +0.005).
- Dropped too, as the curator decided on 2026-12-02 (issue 1 of the review, option A; SEL-1): age (CALC 4039) and disability (PIRL 202, 204-209, 939, 940, CALC 4021-4029), with the items that state or reveal them: pregnant or parenting youth (701; sex includes pregnancy, 29 CFR 38.7), English learner (803) and ESL services (1207; national origin includes limited English, 38.9), the youth funding, status, programme and service items (CALC 4003, PIRL 702, 704, 905, 906, 911, 919, 1402-1416), and the disability proxies (303 disabled veteran, 602 SSI or SSDI, 917 vocational rehabilitation, the VA VR&E referrals 1006, 1115 and 3007). Four codes of kept items that reveal a ground are merged into a neighbour: PIRL 922 code 2 (disability programmes) into 1, 1114 code 3 (wounded, ill or injured) into 4 ("Other"), and 1205 codes 1 and 5 (WIOA Youth work experience) into 2 and 7. WIOA names older individuals and individuals with disabilities as barrier groups (29 USC 3102(24)), but follow-up eligibility names neither, and a state gives the barrier groups priority by policy, not through a score. Cost on Title I: ROC AUC -0.009 to -0.011, mostly age. Kept: ex-offender status (801, 2413, 2414; a WIOA barrier group, no 29 CFR 38 ground), single parent (806), displaced homemaker (807) and cultural barriers (805), barrier groups that are no ground.
- Added (USE-10): `previous_known_outcome` (Yes, No, No earlier exit, Unknown) and `quarters_since_previous_exit`, the outcome of the person's latest exit (state and encrypted id, any programme of the cohort) at least five quarters before the row's exit quarter, whose outcome is complete by then after DOL's two-quarter reporting lag (the twelve-month gap of the split); the code raises if a test row reads an exit in its gap or later. The agency knows its returning participants: in the test windows 7.2% to 9.8% of the exits have such an exit, employed at 0.75 to 0.78 after an employed one and 0.52 to 0.57 after one without (0.69 to 0.71 for the others). The ids link across the files at 92.8% or more for every state but Texas (22.1%), Utah (63.7%), the Northern Mariana Islands (74.8%) and Rhode Island (81.7%), so the exits of Texas and Utah with no earlier exit found are "Unknown" (3,190 to 4,457 per test window), as is every exit before April 2023, whose look-back lies before the files. On Title I the feature (with the four-quarter look-back of 2026-12-02) added ROC AUC +0.002 to +0.007 on the returning persons (9 of 9 runs, untuned LightGBM) and nothing measurable over all exits.
- Coded items are decoded into the layout's words (CLEAN-12); the 0/1 flags stay 0/1 categories (CLEAN-14). Codes the layout does not list for an item are set to missing (CLEAN-11; PIRL 301 code 9 in 8,543 exits, 316 code 2 in 26, 402 code 2 in 509, 907 code 7 in 28, 1114 code 5 in 26); they belong to items the PIRL 2025 schema changed, whose new values SPRA may not have mapped. PIRL 931 (registered apprenticeship) ships its codes as they are: the files hold 4 for most rows and 1-3 otherwise, not the layout's 1/0/9.
- Codes that only mean unknown become missing where the item has no other blank, so nothing is lost (CLEAN-10): "status not known" in PIRL 300 (1,720 exits), "did not disclose" or "did not self-identify" in 801, 805 and 806 (331,371, 410,362 and 140,801), and "grantee is unable to track enrollment" in 910, 918 and 932 (406,407, 25,168 and 251,500). In 908, 909, 914 and 916 a blank means the item does not apply, so "Unknown" stays a level of its own.
- Decoded into "title [code]" from the official tables in this folder (CLEAN-12; the curator's decision of 2026-12-02, issue 2 of the review): the occupation (PIRL 403, 1306, 1311, 1316) by the BLS 2018 SOC structure, the industry (404-406) by the Census Bureau's NAICS 2022 table, and the training programme's field of study (1305) by NCES's CIP 2020 table, with CIP 2010 titles for codes 2020 moved or deleted. The layout names O*NET 10.0 and NAICS 2012, but the codes in the files are the newer editions': SOC 2018 covers 99.9% of the coded exits (O*NET 10.0 76%), NAICS 2022 all of them (NAICS 2012 about 90%). Disclosure control coarsens a code to a parent level beside its children, so each code gets the title of the most detailed level it matches (e.g. "Computer Occupations [15-1200]", "Manufacturing [31-33]"). Codes no table holds keep "[code]": the SOC minor groups 15-1000, 31-1000 and 51-5000 in the numbering of an older edition (730 exits of PIRL 403), and 375 CIP numbers that neither CIP edition lists (3,861 of 226,925 coded exits of PIRL 1305: short or mistyped codes, a few NAICS codes and the fill 999990). The industry code 999999 is the layout's "wages exist, industry not known" (24,659 exits in PIRL 404, employment rate 0.60) and becomes "Wages exist, industry not known [999999]".
- Kept as codes: local boards (PIRL 108A-C), the state (CALC 4000), special project, grant and rapid-response event ids; the training provider's name (PIRL 1301) ships as text. The local board code 99999 is the layout's "liable state record", a level of its own.
- Ordered: the delivery mode of training and of individualized services (PIRL 1328, 3004: in person, mixed, virtual). Unordered: the highest educational level (PIRL 408) and the school status at entry and exit (409, 1812): the layout does not rank a diploma, an equivalency and an IEP certificate, and the school statuses mix attendance with attainment (CLEAN-14). The highest school grade completed (PIRL 407, 0-12) and the months with the last employer (PIRL 412) are numbers; 412's fill 999 becomes missing (none among these exits; 4 tenures longer than the person's working life stay).
- Anomaly: the wages before entry (PIRL 1700-1702) are "randomly altered so that adjusted, rather than actual wages, are displayed"; occupation and industry codes are coarsened where fewer than 3 participants share one in a local area; exits of local areas with 50 or fewer exiters in a program year are left out (disclosure control, kept as published, PROV-3). Oklahoma is missing from the PY 2024 Q4 and PY 2025 Q3 files, so its exits are all from 2022 and none is tested. Montana's pre-entry wages are blank for 89% to 97% of its Title I exits from 2024 against 31% to 66% before (Appendix C; 865 exits).
- Anomaly (SPLIT-20): the training rows mix three releases. Local-board codes follow each release's statewide or board coding (the same exit carries the same PIRL 108A in 68.6% of matched rows between PY 2023 Q4 and PY 2024 Q4, 85.3% between PY 2024 Q4 and PY 2025 Q3, all programmes), PIRL 108B's reporting changes too, the altered wages before entry are drawn again in each release (Spearman 0.98 to 0.99 on matched rows), and about 420 participations of one person appear in two files at a file boundary (training rows only). The local-board columns add at most 0.001 ROC AUC, so the drift moves nothing measurable.
- Note (LEAK-25, as amended 2026-11-02): an exit without a usable SSN cannot be matched to wage records, which SPRA codes as not employed. Among these Title I exits the rule that locates such rows without the label (an invalid or undisclosed SSN, PIRL 935 code 1, and no pre-entry wage record) finds only 1,117 exits at 0.21, a mix, because SPRA fills blank pre-entry wages with 0 for adult and dislocated-worker exits; they are kept. 263,368 of the 265,653 invalid-SSN exits are New York's: its 23,465 without a positive pre-entry wage are employed at 0.32 against 0.42 for its valid SSNs, a gap part of which may be unmatched wages. The state ships as a feature, and the task keeps signal beyond it (ROC AUC within a local board 0.714 to 0.722, all programmes; the state alone 0.514 to 0.545 on Title I exits). Revisit if a later file marks unmatched exits.
- Note: PIRL 935 code 2 "Retirement" (1,054 exits, employment rate 0.31) is an exit status without a date; a retirement a state learns after the exit would be a later value (LEAK-10, maybe; kept).
- Note: one-day batch closures. Montana closed 10,122 exits on 2024-09-06, 7 of them Title I; among the Title I exits Texas closed 8,071 on 2022-08-31 (179 times its median day, training only), and Puerto Rico and Alabama close many on 30 June and 31 December (Puerto Rico 931 and 1,441, Alabama 594 and 527 in the April to June and October to December 2024 windows). For these the prediction at the last service is nominal; they are kept.
- Note: the DOL disclaimer binds users of the data to research use, to identify nobody and to suppress published summaries of fewer than 3 individuals.

## Splits

Expanding-window temporal splits: 3 test window(s) of 3 months, starting at 2024-10-01, 2024-07-01, 2024-04-01, newest first; train is all earlier data up to a gap of 12 months. The test windows by `pirl901_date_program_exit`, as listed: 2024-10-01 to 2024-12-31 (75,283 test, 626,808 train rows); 2024-07-01 to 2024-09-30 (79,202 test, 541,907 train rows); 2024-04-01 to 2024-06-30 (88,374 test, 445,976 train rows).

A test window is one quarter of exits, and each trains on the exits up to twelve months before it: the outcome's delay (SPLIT-10; curator's choice, 2026-12-04). The outcome of an exit is employment in the second quarter after its exit quarter E, read from wage records, and DOL builds a two-quarter lag into its reporting "to allow time for reporting participant exit and conducting direct wage record match", after which a missing match is "converted to $0 permanently" (TEGL 10-16, Change 3); so the outcome is complete at the end of E+4, and DOL's periods table first reports it in the quarterly report for E+4. A refit at a window's start therefore holds the complete outcomes of the exits up to four quarters before it. No later or fewer quarterly windows keep SPLIT-14's floor with three windows: the frame ends with December 2024 (January to March 2025 is out, see the notes), two windows break the three-window minimum, and with January to March 2025 back the oldest of three later quarters would still train on 49.4%. So the three newest quarters stay, each a different season (SPLIT-15), and the oldest, April to June 2024, trains on 43.6% of the rows, under half, as the curator's exception for the floor (2026-12-04); the others train on 52.9% and 61.2%. The person's history feature reads exits at least five quarters back, whose outcome is complete by the row's exit quarter. The exits of October 2023 to March 2024 (153,776, 15.0%) fall in the gap of every window and are in no split.

3 repeat(s) x 1 fold(s) with seed 4267; train 445,976 to 626,808 rows, test 75,283 to 88,374 rows. Prediction horizon: 3 months. Gap between train and test: 12 months.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test | train_start | train_end | test_start | test_end |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 626808 | 75283 | 2022-01-01 00:00:00 | 2023-09-30 00:00:00 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |
| 1 | 0 | 541907 | 79202 | 2022-01-01 00:00:00 | 2023-06-30 00:00:00 | 2024-07-01 00:00:00 | 2024-09-30 00:00:00 |
| 2 | 0 | 445976 | 88374 | 2022-01-01 00:00:00 | 2023-03-31 00:00:00 | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |


### The test windows

Each test window against its train side, by statistics of the data, never of a model: the target, and the population stability index (PSI) of each feature, its largest value and the features that drift most (below 0.1 little shift, above 0.25 a large one), the numeric features nine tenths one value, whose drift a PSI cannot measure (when there are any), and the share of test rows with a category the train side never shows. Up to 20,000 rows per side. The candidates the windows were chosen from: `.venv/bin/python -m data_foundry.curation.cli dataset windows wioa_employment_after_exit`.

| window | period | n_test | train_share | target_test | target_train | psi_max | top_drift | drift_not_measured | unseen_categories |
|---|---|---|---|---|---|---|---|---|---|
| 0 | Oct 2024 - Dec 2024 | 75283 | 0.612 | Yes 68.6% (about 51,629) | Yes 72.7% (about 455,407) | 2.879 | previous_known_outcome (2.88), pirl108a_local_board_1st (1.02), pirl108b_local_… | 1: pirl407_highest_school_grade_at_entry | 0.0162 |
| 1 | Jul 2024 - Sep 2024 | 79202 | 0.529 | Yes 69.9% (about 55,362) | Yes 73.6% (about 398,735) | 3.562 | previous_known_outcome (3.56), pirl108a_local_board_1st (1.22), pirl108b_local_… | 2: pirl407_highest_school_grade_at_entry, quarters_since_previous_exit | 0.0191 |
| 2 | Apr 2024 - Jun 2024 | 88374 | 0.436 | Yes 71.4% (about 63,059) | Yes 73.2% (about 326,588) | 11.522 | previous_known_outcome (11.52), pirl108a_local_board_1st (1.59), pirl108b_local… | 1: pirl407_highest_school_grade_at_entry | 0.9493 |

## Decisions

### 1. The population: Title I exits of 2022 to 2024

Follow-up exists only for Title I adult and dislocated-worker exits; January to March 2025 is at its first report with Texas's wages incomplete; American Samoa and Palau send no wages.

| index | exits |
|---|---|
| exits in DOL's employment-rate cohort, January 2022 to March 2025 (prepared fil… | 7523373 |
| with an adult, dislocated-worker or DWG funding stream | 1098270 |
| and an exit before 2025 | 1023541 |
| and outside American Samoa and Palau | 1023443 |

### 2. Exits by quarter and file

Each exit quarter comes from the newest file that holds its outcome; the rate is PIRL 1602.

| exit quarter | file | exits | employment_rate |
|---|---|---|---|
| 2022Q1 | WIOAPerformanceRecords_PY2023Q4_PUBLIC.csv | 87224 | 0.747 |
| 2022Q2 | WIOAPerformanceRecords_PY2023Q4_PUBLIC.csv | 94936 | 0.741 |
| 2022Q3 | WIOAPerformanceRecords_PY2023Q4_PUBLIC.csv | 97220 | 0.727 |
| 2022Q4 | WIOAPerformanceRecords_PY2023Q4_PUBLIC.csv | 82921 | 0.724 |
| 2023Q1 | WIOAPUDFPY24Q4.parquet | 83675 | 0.734 |
| 2023Q2 | WIOAPUDFPY24Q4.parquet | 95931 | 0.733 |
| 2023Q3 | WIOAPUDFPY24Q4.parquet | 84901 | 0.719 |
| 2023Q4 | WIOAPUDFPY25Q3.parquet | 76561 | 0.7 |
| 2024Q1 | WIOAPUDFPY25Q3.parquet | 77215 | 0.701 |
| 2024Q2 | WIOAPUDFPY25Q3.parquet | 88374 | 0.71 |
| 2024Q3 | WIOAPUDFPY25Q3.parquet | 79202 | 0.694 |
| 2024Q4 | WIOAPUDFPY25Q3.parquet | 75283 | 0.689 |

### 3. Dates after the exit set to missing

A date later than the exit date is not known at the prediction point.

| index | dates after the exit |
|---|---|
| PIRL304 | 496 |
| PIRL1000 | 9691 |
| PIRL1409 | 2418 |
| PIRL1410 | 0 |
| PIRL1806 | 258 |
| PIRL1807 | 2227 |
| PIRL1808 | 460 |
| PIRL1809 | 6089 |
| PIRL1810 | 20864 |
| PIRL2516 | 0 |

### 4. Codes set to missing

Codes the layout does not list (CLEAN-11), codes that only mean unknown in items with no other blank (CLEAN-10) and the tenure fill 999.

| index | rows set to missing |
|---|---|
| PIRL301 code [9] | 8543 |
| PIRL302 code [9] | 0 |
| PIRL303 code [9] | 28 |
| PIRL316 code [2] | 26 |
| PIRL402 code [2] | 509 |
| PIRL907 code [7] | 28 |
| PIRL1114 code [5] | 26 |
| PIRL300 code [9] | 1720 |
| PIRL801 code [9] | 331371 |
| PIRL805 code [9] | 410362 |
| PIRL806 code [9] | 140801 |
| PIRL910 code [9] | 406407 |
| PIRL918 code [9] | 25168 |
| PIRL932 code [9] | 251500 |
| PIRL412 code [999] | 0 |

### 5. Occupation, industry and CIP codes decoded from the official tables

CLEAN-12: SOC 2018, NAICS 2022 and CIP 2020 (2010 for codes moved or deleted) give each code the title of the most detailed level it matches; a parent level comes from disclosure control or a short code; a code no table holds keeps "[code]".

| index | exits with a code | decoded, most detailed level | decoded, a parent level | industry not known [999999], in the most detailed count | no title found, kept as [code] | distinct codes without a title |
|---|---|---|---|---|---|---|
| pirl403_occupation_prior_employment | 524062 | 496681 | 26651 | 0 | 730 | 3 |
| pirl1306_training_occupation_code_1 | 290489 | 290489 | 0 | 0 | 0 | 0 |
| pirl1311_training_occupation_code_2 | 18915 | 18915 | 0 | 0 | 0 | 0 |
| pirl1316_training_occupation_code_3 | 3364 | 3364 | 0 | 0 | 0 | 0 |
| pirl404_industry_1st_quarter_prior | 614164 | 587381 | 26783 | 24659 | 0 | 0 |
| pirl405_industry_2nd_quarter_prior | 670825 | 643310 | 27515 | 25640 | 0 | 0 |
| pirl406_industry_3rd_quarter_prior | 671714 | 643912 | 27802 | 26366 | 0 | 0 |
| pirl1305_training_provider_cip_code | 226925 | 222387 | 677 | 0 | 3861 | 375 |

### 6. Items dropped as grounds the actor may not base a service on

29 CFR 38.6(b) and UIPL 41-94; race, ethnicity and sex settled, age and disability with the items that reveal them dropped by the curator's decision (SEL-1).

| index | items | status |
|---|---|---|
| race, Hispanic ethnicity, sex | PIRL201, PIRL210, PIRL211, PIRL212, PIRL213, PIRL214, PIRL215 | dropped |
| age, youth items | CALC4039, CALC4003, PIRL702, PIRL704, PIRL905, PIRL906, PIRL911, PIRL919, PIRL1… | dropped, the curator's decision |
| disability, its proxies | PIRL202, PIRL204, PIRL205, PIRL206, PIRL207, PIRL208, PIRL209, PIRL939, PIRL940… | dropped, the curator's decision |
| pregnancy, limited English | PIRL701, PIRL803, PIRL1207 | dropped, the curator's decision |
| codes merged into a neighbour | exits merged: PIRL922 code 2: 18, PIRL1114 code 3: 21, PIRL1205 code 1: 665, PI… | merged, the curator's decision |

### 7. The person's previous known outcome

The outcome of the person's latest exit at least five quarters back (USE-10); Unknown where the ids do not link (Texas, Utah) or the look-back lies before the files (exits before April 2023).

| previous known outcome | exits | employment_rate |
|---|---|---|
| No | 8534 | 0.536 |
| No earlier exit | 515333 | 0.704 |
| Unknown | 473549 | 0.737 |
| Yes | 26027 | 0.773 |

### 8. Exits without a usable SSN, kept

A rule without the label locates only a mix among Title I exits (LEAK-25 as amended 2026-11-02); New York holds nearly all invalid SSNs.

| index | exits | employment_rate |
|---|---|---|
| invalid SSN | 265653 | 0.671 |
| invalid SSN, New York | 263368 | 0.673 |
| invalid SSN, no pre-entry wage record (located) | 1117 | 0.212 |
| invalid SSN, no positive pre-entry wage | 24980 | 0.316 |
| New York, invalid SSN, no positive pre-entry wage | 23465 | 0.324 |
| New York, valid SSN, no positive pre-entry wage | 29175 | 0.422 |

## Bundle checks

0 error(s), 0 warning(s), 4 info (29 checks run, plus the dataset's own checks).

- **info** `dataset_duplicates_skipped`: Skipped duplicate-column/row checks: 166,821,209 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to run them; nothing else checks duplicate rows and columns.)
- **info** `dataset_pure_feature_value_skipped`: Skipped the pure-feature-value check: 166,821,209 cells exceed the budget of 50,000,000. (hint: Raise `heavy_cell_budget=` to force it.)
- **info** `splits_rows_unused`: 153,776 row(s) (15.0%) appear in no train and no test set. (hint: Expected of a temporal split (the rows of a gap, history no window trains on, rows a filter keeps out of every training side); say why in `splits_comment`.)
- **info** `splits_feature_rare_rate_shift`: 12 feature(s) mostly one value whose other values become much rarer or more common in a test window: `pirl309_hvrp_participant` (r0f0 1.69% of the train rows other than 0, 0.58% of the test rows); `pirl604_other_public_assistance` (r0f0 3.12% of the train rows other than 0, 5.83% of the test rows); `pirl921_snap_employment_training` (r0f0 0.55% of the train rows other than 0, 1.10% of the test rows); `pirl907_incumbent_worker_training` (r1f0 0.22% of the train rows other than No, 0.08% of the test rows); `pirl3005_tsm_warm_handover` (r1f0 0.16% of the train rows other than Not a TSM, 0.26% of the test rows); and 7 more. (hint: A change of recording (a zero-coded column filled less often from some date on, which the missing check cannot see) or of the population (a real shift the windows should test). For a change of recording, find the date, name it in `curation_comments` and raise it for the curator (keep with a note, drop, or start the data at the change). An info: it fires on most temporal tables (Lennart, 2026-11-29).)

Accepted on purpose:

- `splits_train_under_half`: April to June 2024 trains on 43.6% of the rows under the twelve-month gap, the outcome's delay after DOL's two-quarter reporting lag; no later or fewer quarterly layout keeps three windows above half, so the curator accepts it as the exception for the floor (2026-12-04, review issue 5, D).
- `dataset_constant_column`: pirl913_indian_native_american_programs is 1 or blank: the layout has no code for not served, so the blank is the other level (217 of 1,023,443 exits); kept as a programme flag the case manager knows (the curator, 2026-12-02).

## Data checks

### Feature summary

<details>
<summary>Show the table (163 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| pirl312_hvrp_reason_grantee_2 | category | 1.02343e+06 | 100 | 4 | Left the grantee's service area, Grantee no longer a DOL grantee, Lost touch wi… |
| pirl314_hvrp_reason_grantee_3 | category | 1.02343e+06 | 100 | 4 | Left the grantee's service area, Grantee no longer a DOL grantee, Lost touch wi… |
| pirl936_reentry_employment_adult_grant | category | 1.0234e+06 | 100 | 3 | 23A75DJ000011, 99999999999999, PE362122160A34 |
| pirl913_indian_native_american_programs | category | 1.02323e+06 | 99.98 | 1 | 1 |
| pirl938_h1b_grant | category | 1.02326e+06 | 99.98 | 8 | HG359072160A26, 23A60HG000045, AA999999999A99, 99999999999999, HG301401760A26, … |
| pirl912_nfjp_grant | category | 1.02317e+06 | 99.97 | 15 | AC367162160A6, AC363892160A6, AC309471760A6, AC294641660A12, AC363922160A48, 24… |
| pirl310_hvrp_grantee_1 | category | 1.02279e+06 | 99.94 | 124 | 35267, 35321, 35253, 0, 36542, 38368, 38367, 35312, 35245, 57 |
| pirl106_special_project_id_2 | category | 1.02238e+06 | 99.9 | 39 | DW39203, DW34975, DW37004, DW39200, EM32929, DW34817, DW39204, DW00010, DW35506… |
| pirl107_special_project_id_3 | category | 1.02243e+06 | 99.9 | 44 | 0007043, 0003730, 5599999, 0005133, DW34817, 0003006, 0010794, 0003954, 0001447… |
| pirl1316_training_occupation_code_3 | category | 1.02008e+06 | 99.67 | 336 | Registered Nurses \[29-1141\], Heavy and Tractor-Trailer Truck Drivers \[53-3032\],… |
| pirl1317_training_completed_3 | category | 1.02e+06 | 99.66 | 2 | 1, 0 |
| pirl1812_school_status_at_exit | category | 1.01084e+06 | 98.77 | 6 | Not attending, secondary graduate or equivalent, Not attending, no diploma (dro… |
| pirl2413_incarcerated_at_entry | category | 1.01084e+06 | 98.77 | 2 | 0, 1 |
| pirl105_special_project_id_1 | category | 1.0083e+06 | 98.52 | 130 | DW34654, DW34828, DW34646, DW34903, DW39204, EM32929, DW39200, DW39361, DW34647… |
| pirl1311_training_occupation_code_2 | category | 1.00453e+06 | 98.15 | 529 | Heavy and Tractor-Trailer Truck Drivers \[53-3032\], Licensed Practical and Licen… |
| pirl934_rapid_response_event | category | 1.00407e+06 | 98.11 | 3687 | KY202200051A, NY202150580A, IL201800126A, NY202000610A, NY202301840A, NY2021005… |
| pirl1312_training_completed_2 | category | 1.00373e+06 | 98.07 | 2 | 1, 0 |
| pirl307_tap_workshop_prior_3_years | category | 985143 | 96.26 | 2 | 0, 1 |
| pirl315_other_significant_barrier | category | 984897 | 96.23 | 2 | 0, 1 |
| pirl302_campaign_veteran | category | 983892 | 96.14 | 2 | 0, 1 |
| pirl2003_dwg_grant | category | 979893 | 95.74 | 190 | DW34652, DW37958, DW37894, DW39203, DW34657, DW34828, DW34654, DW34646, DW39209… |
| pirl2004_disaster_recovery_dwg | category | 979751 | 95.73 | 4 | Employment and training services only, Disaster relief employment and training … |
| pirl309_hvrp_participant | category | 972775 | 95.05 | 2 | 0, 1 |
| pirl1114_referred_to_jvsg | category | 972559 | 95.03 | 4 | Not referred, Significant barrier to employment, Other, TSM in need of individu… |
| pirl108c_local_board_3rd | category | 876921 | 85.68 | 115 | 36903, 36015, 42903, 41903, 48903, 36120, 36235, 21035, 36075, 36175 |
| pirl1328_training_virtual_online | category | 807144 | 78.87 | 3 | In-person only, Mix of in-person and virtual, Virtual or online |
| pirl1305_training_provider_cip_code | category | 796518 | 77.83 | 1347 | Truck and Bus Driver/Commercial Vehicle Operator and Instructor \[49.0205\], Nurs… |
| calc4030_study_toward_industry_certificate | category | 788994 | 77.09 | 2 | 1, 0 |
| calc4031_study_toward_apprenticeship_certificate | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4032_study_toward_license | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4033_study_toward_associate_degree | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4034_study_toward_baccalaureate_degree | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4035_study_toward_community_college_certificate | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4036_study_toward_secondary_diploma | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4037_study_toward_employment | category | 788994 | 77.09 | 2 | 0, 1 |
| calc4038_study_toward_skill_gain | category | 788994 | 77.09 | 2 | 0, 1 |
| pirl1333_training_by_private_sector | category | 749234 | 73.21 | 2 | 0, 1 |
| pirl1306_training_occupation_code_1 | category | 732954 | 71.62 | 783 | Heavy and Tractor-Trailer Truck Drivers \[53-3032\], Nursing Assistants \[31-1131\]… |
| pirl1307_training_completed_1 | category | 725847 | 70.92 | 2 | 1, 0 |
| pirl1319_individual_training_account | category | 725834 | 70.92 | 2 | 1, 0 |
| pirl1320_pell_grant_recipient | category | 725834 | 70.92 | 2 | 0, 1 |
| pirl3004_individualized_services_virtual | category | 604445 | 59.06 | 3 | In-person only, Mix of in-person and virtual, Virtual or online |
| pirl909_rapid_response_additional_assistance | category | 548979 | 53.64 | 3 | No, Yes, Unknown |
| pirl403_occupation_prior_employment | category | 499381 | 48.79 | 963 | Customer Service Representatives \[43-4051\], Home Health Aides \[31-1121\], Cashie… |
| pirl931_registered_apprenticeship | category | 480630 | 46.96 | 4 | 4, 1, 3, 2 |
| pirl805_cultural_barriers | category | 410363 | 40.1 | 2 | 0, 1 |
| pirl404_industry_1st_quarter_prior | category | 409279 | 39.99 | 1286 | Temporary Help Services \[561320\], Wages exist, industry not known \[999999\], Pro… |
| pirl910_adult_education | category | 406407 | 39.71 | 2 | 0, 1 |
| pirl405_industry_2nd_quarter_prior | category | 352618 | 34.45 | 1296 | Temporary Help Services \[561320\], Wages exist, industry not known \[999999\], Pro… |
| pirl406_industry_3rd_quarter_prior | category | 351729 | 34.37 | 1298 | Temporary Help Services \[561320\], Wages exist, industry not known \[999999\], Pro… |
| pirl801_ex_offender_at_entry | category | 331371 | 32.38 | 2 | 0, 1 |
| pirl3005_tsm_warm_handover | category | 308808 | 30.17 | 4 | Not a TSM, No, information not provided, Yes, sent to the AJC by a military off… |
| pirl3006_tsm_housing_plan | category | 308808 | 30.17 | 3 | Not a TSM, No adequate housing plan, Yes, adequate housing plan |
| pirl413_msfw_designation | category | 308343 | 30.13 | 3 | No, Seasonal farmworker, Migrant |
| pirl922_other_programs | category | 308170 | 30.11 | 2 | No, Yes, other WIOA or non-WIOA programs |
| pirl108b_local_board_2nd | category | 297152 | 29.03 | 354 | 36903, 36015, 48903, 53903, 1903, 28903, 12903, 36175, 18903, 29903 |
| pirl932_national_dwg | category | 251500 | 24.57 | 3 | No, Yes, NDWG participant, Reportable individual |
| pirl908_rapid_response | category | 234671 | 22.93 | 3 | No, Yes, Unknown |
| pirl806_single_parent | category | 140801 | 13.76 | 2 | 0, 1 |
| pirl305_transitioning_service_member | category | 105221 | 10.28 | 2 | 0, 1 |

(103 more rows not shown)

</details>

### Target distribution

| employed_2nd_quarter_after_exit | count | pct |
|---|---|---|
| Yes | 736307 | 71.94 |
| No | 287136 | 28.06 |

### Numeric features

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| pirl407_highest_school_grade_at_entry | 102159 | 11.7596 | 1.1372 | 0 | 12 |
| pirl412_tenure_months_at_separation | 300 | 39.6967 | 59.6476 | 0 | 360 |
| pirl1700_wages_3rd_quarter_before_entry | 93805 | 8937.04 | 16168.1 | 0 | 999915 |
| pirl1701_wages_2nd_quarter_before_entry | 93983 | 9060.57 | 15244.1 | 0 | 921939 |
| pirl1702_wages_1st_quarter_before_entry | 93751 | 8459.43 | 16245.5 | 0 | 906331 |
| quarters_since_previous_exit | 3492 | 6.61025 | 1.5971 | 5 | 11 |

### Categorical features

<details>
<summary>Show the table (662 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| calc4002_dislocated_worker_funding_stream | 1 | 0 | 54748 | 53.49 |
| calc4002_dislocated_worker_funding_stream | 2 | 1 | 47596 | 46.51 |
| calc4004_dislocated_worker_grant | 1 | 0 | 97880 | 95.64 |
| calc4004_dislocated_worker_grant | 2 | 1 | 4464 | 4.36 |
| calc4030_study_toward_industry_certificate | 1 | &lt;NA> | 79094 | 77.28 |
| calc4030_study_toward_industry_certificate | 2 | 1 | 14358 | 14.03 |
| calc4030_study_toward_industry_certificate | 3 | 0 | 8892 | 8.69 |
| calc4031_study_toward_apprenticeship_certificate | 1 | &lt;NA> | 79094 | 77.28 |
| calc4031_study_toward_apprenticeship_certificate | 2 | 0 | 22583 | 22.07 |
| calc4031_study_toward_apprenticeship_certificate | 3 | 1 | 667 | 0.65 |
| calc4032_study_toward_license | 1 | &lt;NA> | 79094 | 77.28 |
| calc4032_study_toward_license | 2 | 0 | 16864 | 16.48 |
| calc4032_study_toward_license | 3 | 1 | 6386 | 6.24 |
| calc4033_study_toward_associate_degree | 1 | &lt;NA> | 79094 | 77.28 |
| calc4033_study_toward_associate_degree | 2 | 0 | 21263 | 20.78 |
| calc4033_study_toward_associate_degree | 3 | 1 | 1987 | 1.94 |
| calc4034_study_toward_baccalaureate_degree | 1 | &lt;NA> | 79094 | 77.28 |
| calc4034_study_toward_baccalaureate_degree | 2 | 0 | 22852 | 22.33 |
| calc4034_study_toward_baccalaureate_degree | 3 | 1 | 398 | 0.39 |
| calc4035_study_toward_community_college_certificate | 1 | &lt;NA> | 79094 | 77.28 |
| calc4035_study_toward_community_college_certificate | 2 | 0 | 21534 | 21.04 |
| calc4035_study_toward_community_college_certificate | 3 | 1 | 1716 | 1.68 |
| calc4036_study_toward_secondary_diploma | 1 | &lt;NA> | 79094 | 77.28 |
| calc4036_study_toward_secondary_diploma | 2 | 0 | 23038 | 22.51 |
| calc4036_study_toward_secondary_diploma | 3 | 1 | 212 | 0.21 |
| calc4037_study_toward_employment | 1 | &lt;NA> | 79094 | 77.28 |
| calc4037_study_toward_employment | 2 | 0 | 15927 | 15.56 |
| calc4037_study_toward_employment | 3 | 1 | 7323 | 7.16 |
| calc4038_study_toward_skill_gain | 1 | &lt;NA> | 79094 | 77.28 |
| calc4038_study_toward_skill_gain | 2 | 0 | 13735 | 13.42 |
| calc4038_study_toward_skill_gain | 3 | 1 | 9515 | 9.3 |
| employed_2nd_quarter_after_exit | 1 | Yes | 73442 | 71.76 |
| employed_2nd_quarter_after_exit | 2 | No | 28902 | 28.24 |
| pirl1000_date_first_self_service | 1 | &lt;NA> | 14268 | 13.94 |
| pirl1000_date_first_self_service | 2 | 2022-07-26 00:00:00 | 167 | 0.16 |
| pirl1000_date_first_self_service | 3 | 2022-08-08 00:00:00 | 165 | 0.16 |
| pirl1000_date_first_self_service | 4 | 2023-01-17 00:00:00 | 164 | 0.16 |
| pirl1000_date_first_self_service | 5 | 2023-01-03 00:00:00 | 160 | 0.16 |
| pirl1001_date_first_staff_assisted_service | 1 | &lt;NA> | 379 | 0.37 |
| pirl1001_date_first_staff_assisted_service | 2 | 2022-01-24 00:00:00 | 285 | 0.28 |
| pirl1001_date_first_staff_assisted_service | 3 | 2022-06-21 00:00:00 | 266 | 0.26 |
| pirl1001_date_first_staff_assisted_service | 4 | 2022-02-07 00:00:00 | 262 | 0.26 |
| pirl1001_date_first_staff_assisted_service | 5 | 2022-01-10 00:00:00 | 262 | 0.26 |
| pirl1003_date_last_staff_assisted_basic_service | 1 | &lt;NA> | 379 | 0.37 |
| pirl1003_date_last_staff_assisted_basic_service | 2 | 2023-06-30 00:00:00 | 309 | 0.3 |
| pirl1003_date_last_staff_assisted_basic_service | 3 | 2022-06-30 00:00:00 | 289 | 0.28 |
| pirl1003_date_last_staff_assisted_basic_service | 4 | 2022-12-15 00:00:00 | 213 | 0.21 |
| pirl1003_date_last_staff_assisted_basic_service | 5 | 2022-08-01 00:00:00 | 201 | 0.2 |
| pirl1004_date_last_career_service | 1 | 2022-08-31 00:00:00 | 933 | 0.91 |
| pirl1004_date_last_career_service | 2 | 2023-06-30 00:00:00 | 446 | 0.44 |
| pirl1004_date_last_career_service | 3 | 2022-06-30 00:00:00 | 438 | 0.43 |
| pirl1004_date_last_career_service | 4 | &lt;NA> | 351 | 0.34 |
| pirl1004_date_last_career_service | 5 | 2024-12-31 00:00:00 | 319 | 0.31 |
| pirl1005_date_last_dvop_staff_assisted_service | 1 | &lt;NA> | 101195 | 98.88 |
| pirl1005_date_last_dvop_staff_assisted_service | 2 | 2023-06-15 00:00:00 | 7 | 0.01 |
| pirl1005_date_last_dvop_staff_assisted_service | 3 | 2024-10-01 00:00:00 | 6 | 0.01 |
| pirl1005_date_last_dvop_staff_assisted_service | 4 | 2024-10-29 00:00:00 | 6 | 0.01 |
| pirl1005_date_last_dvop_staff_assisted_service | 5 | 2022-10-12 00:00:00 | 6 | 0.01 |
| pirl105_special_project_id_1 | 1 | &lt;NA> | 100837 | 98.53 |
| pirl105_special_project_id_1 | 2 | DW34654 | 138 | 0.13 |

(602 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
