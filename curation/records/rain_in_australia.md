---
unique_name: rain_in_australia
name: Rain_in_Australia
checked_by:
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
tags:
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- Panel Data
collections:
- TabArena Reject
original_source: GOV Website
year: '2026'
collection_period: Nov 2007 - Jan 2026
domain: environmental science & climate
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package
- https://rattle.togaware.com/weatherAUS.csv
- https://www.bom.gov.au/climate/dwo/
v2_path: datasets/_dev/tabarena-v0pt2/rain_in_australia/dataset.py
source_row: 724
type_adapter_id: curation-record-v1
---

## Comments

Predict whether it will rain tomorrow. Time-series data, but target is lagged. Might work as a task.

**Assessment (AI, 2026-10-07):** The data first appeared as weatherAUS in the R package rattle (Graham Williams),
built from Bureau of Meteorology daily observations; the Kaggle upload is a snapshot to 2017-06-25, rattle's file runs
to 2026-01-30. RISK_MM is the rain of the station's next row in the file (RainTomorrow = RISK_MM > 1 mm), which is 29-401
days later before four missing periods (184 rows, dropped). BoM records rain "in the 24 hours to 9am", and MaxTemp ("in
the 24 hours from 9am"), sunshine, gust and the 3 pm observations fall inside the label's window. The definition
predicts at 9 am with those ten columns from D-1 (LightGBM ROC AUC 0.846 against 0.900 as published), on two-week
temporal windows.

**Assessment (AI, 2026-10-20):** priority 2 for the review of the added dataset: gap -, use case -, source +, shape +, risk - (Issue 4: forecasting scope still open (next value of a station's rain series)). Large temporal climate classification with a strong government source, held back mainly by the open forecasting-scope question.

**Assessment (AI, 2026-10-20):** The review panel recommends shipping after changes. On the 9 shipped 14-day windows LightGBM reaches ROC AUC 0.849, against 0.902 with the ten after-9 am columns of the same day put back (what the D-1 lag removes). The location's 9 am rain reading (Rainfall, RainToday; the label of the day before) adds 0.0027 (0.8495 against 0.8467), and the model beats persistence (0.661) and the location-by-month climatology (0.672) in 9 of 9 windows, so the skill does not come from the lagged target (SEL-11, TP-10 leg 1 holds; the wording of leg 2 is open in the Review). A blank Cloud9am is mostly a clear sky at 9 am, not a later fill. The fit is approximate (no weather-model forecast, USE-8); calm wind and RH 0% are now cleaned. The original publisher is rattle's weatherAUS from BoM's Daily Weather Observations (links added); Kaggle is the 2017 snapshot. Priority 3: gap -, use case -, source +, shape +, risk 0 (gap: no thin domain, problem type or regime; use case: written by the curation and the fit is approximate; risk: the scope question is the wording of a rule, the measured facts show no leak).

**Assessment (AI, 2026-10-21):** Metric declared under MET-1..13: fallback roc_auc — The data is a Kaggle dataset / rattle example file built from BoM observations with no task description or metric; no paper defines one. Binary fallback roc_auc.

CC (2026-10-26, Lennart): the year is the definition's 2026: we ship rattle's weatherAUS as captured on 2026-10-05, a file that grows with BoM's daily observations.

CC (2026-10-26, Lennart): issue 5: drop the 2,571 rows without their own 9 am rain reading and the 201 rows whose next row is far later; their label covers 48 hours or more, another quantity than the 24-hour call (USE-5).

**Assessment (AI, 2026-10-26):** answers in the review: 26 contiguous 14-day windows over the last year triple the test rows (16,457) and halve the standard error of the mean ROC AUC (0.008 against 0.016) without an exception to SPLIT-15 (issue 2); a naive forecast of the rain amount with a > 1 mm rule reaches ROC AUC 0.75 against 0.849 for the full model, ahead in 9 of 9 windows (issue 4); under TP-10 as amended on 2026-10-22 `RainToday` (the target of the day before) fails leg 2 and `Rainfall` is allowed (issue 4); patching the 2016-17 gap from the Kaggle snapshot adds 19,003 training rows with no measurable gain (-0.0009, SE 0.0022) from the period where the copies disagree most (issue 3); the neighbours' 9 am readings add +0.020 ROC AUC (SE 0.0045) with a time-zone guard but are a feature build CLEAN-19 does not admit as written (issue 6).

CC (2026-10-26, Lennart): issue 2: "Do so": 26 contiguous 14-day test windows over the last year instead of 9 spaced six weeks apart (follows SPLIT-15; no exception needed).

CC (2026-10-26, Lennart): issue 3: "keep the rattle file as it is now"; no patch of the 2016-17 gap from the Kaggle snapshot.

CC (2026-10-26, Lennart): issue 4: keep Rainfall and RainToday. TP-10's leg 2 as amended on 2026-10-22 is "not quite right": "we are allowed to keep this if we can compute it and it makes sense to know the last observation". TP-10 amended accordingly: the last observation of the target column may stay when it is known at the prediction point and the actor reads it.

CC (2026-10-26, Lennart): issue 6: "add the features to do this task as it looks good with only 9am is not later setting": the other locations' 9 am Rainfall, Pressure9am and Humidity9am of the same day, where that location's 9 am comes no later than the row's own (CLEAN-19 amended).

CC (2026-10-26, Lennart): the declared metric, ROC AUC (the fallback; the source defines none), is checked as declared.

**Assessment (AI, 2026-10-26):** applied: 26 contiguous 14-day windows (2025-02-01 to 2026-01-30, 16,457 test rows, 619-642 per window, train at least 93.8% of the rows); 143 columns of the other locations' 9 am Rainfall, Pressure9am and Humidity9am of the same day, each kept only where that location's 9 am comes no later than the row's own under both clock and standard time (a row reads 32 other locations on average); Rainfall and RainToday kept under TP-10 as amended. `dataset check` clean (166 columns). Task probes (5 of 26 windows): LightGBM ROC AUC 0.853, linear 0.832, no flag. Leak probes: no single feature or missing pattern stands out (own Humidity9am alone 0.807 of 0.899; the neighbours' missing pattern, 0.586 at most, follows the row's time zone, which Location already holds); no exact copies. No open issue is left, so the folder's REVIEW.md is removed; the record keeps `WIP (DF)` until the curator's ship verdict.

CC (2026-10-26, Lennart): verdict ship.

**Assessment (AI, 2026-10-30):** Dtype review (branch ordinal-and-censored-levels): left unordered: `WindDir9am` (a partial order); `WindGustDir_prev_day` (a partial order); `WindDir3pm_prev_day` (a partial order).

CC (2026-10-31, Lennart): decided in the dtype review of PR #37 (ordinal scales in the codebook's order, also when shipped as numbers; a state outside a scale missing when the column has no other missing value, else the lowest level; cycles ordered; codes shipped as numbers as categories): 3 calendar or compass cycles ordered; cloud cover 9 (sky obscured, 3 rows) set to missing (CLEAN-10).

CC (2026-11-11, Lennart): Review issue 7, B ("Option B: One every 16 weeks over eight years."): the 26 fortnights are spread one every 16 weeks from 19 May 2018 to 30 January 2026 in place of the last year, so the 2019 drought and the wet La Niña years are tested; the count of windows and its reason, the test rows (CC 2026-10-26), stay.

CC (2026-11-11, Lennart): the declared horizon (14 days, no gap, 26 windows starting every 16 weeks from 2018-05-19 to 2026-01-17) is checked, as no source gives a refit cadence and two weeks is the length the curator set for weather (Review horizon, ok).

**Assessment (AI, 2026-11-11):** applied issue 7 (B): `temporal` declares the 26 cutoffs from 2026-01-17 back to 2018-05-19; test 606 to 669 location-days per window, 16,484 in all, with 55 to 202 rain days; train 137,157 to 263,940 rows (51.8% to 99.8%); every calendar month starts two or three windows. The splits comment says why 26 windows rather than the nine folds of a random split of this size: a 14-day window holds about 630 location-days, so 26 keep the test rows. `dataset check`: 0 errors, 0 warnings.

CC (2026-11-11, Lennart): accepted `splits_feature_missing_in_test` with a note naming the columns (cross-dataset item "Accept splits_feature_missing_in_test where a column starts or stops being recorded within the history?", A: the data as the deployed model met it).

**Assessment (AI, 2026-11-11):** 12 station readings are missing in at least one test fortnight and recorded for 50% to 93% of its train side.

CC (2026-11-17, Andrej): the declared split (temporal on `Date`, windows of 14 days, 26 windows at fixed cutoffs, no gap) is checked: the split decision tree, walked without the current split, reaches the split it ships (blind split walk, cross-dataset item).

CC (2026-11-27, Andrej): ship as defined after two changes (review of 2026-11-27). Review issue 8, B ("Option B: A protocol line in the splits comment and the record."): no feature or model step may use other test rows, as a station's next-day row, which carries the label, is in the same test window for 92.1% of the 16,484 test rows; a method that reads another test row of the same station is called out and not benchmarked. Review issue 9, B ("Option B: Add one sentence naming the three stations and their end dates."): the accepted `splits_feature_missing_in_test` text now names Katherine (2019-03-22), Adelaide (2020-07-30) and Newcastle (2021-04-15) as stations that stop reporting, so the stations reporting each year fall from 49 to 46; the edited accepted text is signed off.

**Assessment (AI, 2026-11-30):** later-rows probe (LEAK-9, #164; `data-foundry probe later-rows`, on the built container): the station (`Location`) recurs daily; the next day's `RainToday` explains 0.96 of the label's entropy against 0.14 for the row's best own input, and 92.7% of the test rows have that next row in the same window (99.7% anywhere in the frame); flag `later_row_records_label`, complete. The notes already carry the protocol line (2026-11-27). A hazard of the frame, not a leak of the split: a model fit on a split's two sides and given each test row alone cannot read it. Recommend keeping the splits and the frame; the curator has the call.

## Review

**Outcome:** added. Shipped on your verdict of 2026-10-26; on 2026-11-11 you kept the 14-day windows without a gap
(Horizon, ok) and spread the 26 windows one every 16 weeks from May 2018 to January 2026 (issue 7, B); both are applied.
On 2026-11-27 you added the protocol line against reading other test rows (issue 8, B) and the three ending stations to
the accepted warning's text (issue 9, B); nothing is left open. The review file of October (issues 2 to 6, settled on 2026-10-26) was removed then and stays
in git; this file numbers on from it.

**Main points:** Re-audited on 2026-11-26: the prediction point is clean (every previous-day column equals the raw
value of the day before in all rows, and `RISK_MM`, the best-known leak in this dataset's history, is dropped and
absent from the 166 shipped columns). Settled on 2026-11-27: a station's next-day row carries the label inside the
same test window, so a protocol line forbids reading other test rows (8); the three stations that stop reporting are
named in the accepted warning (9). The committed README still describes the windows
before 2026-11-11 and is regenerated at the next build. Earlier, settled on 2026-11-11: 26 fortnights spread over the eight years open, so the score meets the dry and
the wet years, with the test rows of the 26 fortnights of the last year kept.

**Horizon:**

* **Verdict:** keep the 14-day windows without a gap (medium confidence): no source gives a refit cadence, and two weeks
  is the house convention for weather.
* **Length:** 14 days, a model refit every two weeks and used each morning in between; each prediction is for the next
  24 hours (rain from 9 am to 9 am). No source names a refit cadence: rattle's documentation calls weatherAUS a "sample
  dataset for illustrating analytics, data mining, and data science" that is "regularly updated" from the Bureau of
  Meteorology ([rattle, weatherAUS](https://rdrr.io/cran/rattle/man/weatherAUS.html)), and the source defines no task.
  The two weeks are copied from climate_model_weather_forecasting, where you wrote "For weather this is a bit much. I
  would argue for one or two weeks at most?" against TabReD's month. The actor (a farmer or local forecaster at 9 am)
  could refit every day, since each label is read the next morning.
* **Gap:** none. The label of the last training day is the rain up to 9 am on the first test day, read at that 9 am
  observation, before the first prediction; no late labels or revisions are documented.
* **Time frame:** the data runs from 1 November 2007 to 30 January 2026, with no rows from 27 January 2016 to 28
  February 2017 (nor in April 2011, December 2012 and February 2013). The 208 fortnights that keep half the rows for
  training start from 10 February 2018, all after that break, so every candidate meets the same recording (Sunshine and
  Evaporation missing in 66-79% of the rows). Today's windows cover one year, February 2025 to January 2026.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | 14 days (implemented) | 14-day windows, no gap: 208 candidates above the floor, from 10 February 2018 | 26 windows of 606 to 669 location-days (issue 7's B; today's 26: 619 to 642) | the one to two weeks you set for weather (climate_model_weather_forecasting); 619 to 642 location-days per window | no source names a refit cadence; the actor could refit every day |
  | B | 7 days | a weekly refit: 416 candidates from February 2018, 280 to 340 location-days each | 416 candidates of 280 to 340 location-days | within the one to two weeks you set for weather | halves the rows per window; no documented cadence |
  | C | One calendar month | a monthly refit: 95 candidates, 1,223 to 1,472 location-days each | 95 candidates of 1,223 to 1,472 location-days | more location-days per window | leaves up to a month of next-morning labels unused; a month mixes weeks of different weather; longer than the one to two weeks you set for weather |

* **Recommendation:** A: two weeks is the length you set for weather, and no source names a cadence that would set
  another. **Decision:** A, B or C?

**Lennart (2026-11-11, ok):** As implemented (A).

**Resolved (2026-11-11, Lennart):** A, the 14-day windows without a gap stay. `splits_comment` gives the reason from
this block: no source names a refit cadence (rattle's file is a sample dataset and defines no task), so the length is
the one or two weeks set for weather; the no-gap sentence stays. The record has the horizon CC line. `dataset check`:
0 errors, 0 warnings (README not regenerated).

**Issues for Andrej and Lennart:**

7. **Which fortnights should the 26 test windows be?**

   * **Problem:**
     - The 26 test windows are the fortnights of the last year (1 February 2025 to 30 January 2026), as you decided on
       2026-10-26 for the count of test rows, while fortnights that keep half the rows for training reach back to
       February 2018.
     - Since 2026-11-10 the newest window always stays and the others are chosen from the use case and statistics of
       the data, preferring other years over the windows just before the newest[^ra-split15].
     - The share of rain days moves between years, from 17.8% (February 2019 to January 2020) to 27.2% (February 2022
       to January 2023), while the tested year sits at 21.5%, so the score meets neither a dry nor a wet year.
   * **Background:**
     - Your decision of 2026-10-26 (issue 2 of the October file) chose 26 back-to-back fortnights over nine spaced six
       weeks apart, both within one year, because 16,457 test rows halve the standard error of the mean score. B keeps
       the count, the length and the test rows (16,484) and moves only the dates.
     - The Bureau of Meteorology called 2019 "Australia's warmest and driest year on record"
       ([Annual Climate Statement 2019](https://media.bom.gov.au/releases/739/annual-climate-statement-2019-periods-of-extreme-heat-in-2019-bookend-australias-warmest-and-driest-year-on-record)),
       and the three twelve-month blocks from February 2020 to February 2023, the Bureau's La Niña years, hold the most
       rain days of the candidates (23.1% to 27.2%).
     - One window every 16 weeks (112 days) moves the season by about 3.7 months each time, so B's 26 windows start in
       every calendar month two or three times, as A's do.
     - PSI, the population stability index, compares a feature's distribution in the window with its train side; above
       0.25 is usually read as a large shift. Here it does not tell the candidates apart: a fortnight of one season
       against all earlier years gives a median PSI of 0.59 to 1.47 and a largest one of 4.7 to 10.2 (on the other
       locations' 9 am readings) in every candidate, and no test row has a category its train side lacks.
   * **Statistics:** from the candidate table, grouped into twelve-month blocks of 26 fortnights (February to
     January); rain days from every test row, the train side's from a 100,000-row sample.

     | Twelve months | Fortnights in A | Fortnights in B | Test rows | Rain days, test | Rain days, train side | Train share | Largest PSI |
     |---|---|---|---|---|---|---|---|
     | Feb 2025-Jan 2026 | 26 | 4 | 16,457 | 21.5% | 21.7-22.1% | 93.8-99.8% | 5.7-9.2 |
     | Feb 2024-Jan 2025 | 0 | 3 | 16,212 | 20.5% | 21.7-22.1% | 87.7-93.5% | 6.2-9.1 |
     | Feb 2023-Feb 2024 | 0 | 3 | 16,317 | 20.7% | 21.8-22.2% | 81.5-87.4% | 6.8-10.1 |
     | Feb 2022-Feb 2023 | 0 | 3 | 16,170 | 27.2% | 21.6-22.3% | 75.4-81.3% | 7.7-10.2 |
     | Feb 2021-Feb 2022 | 0 | 4 | 15,985 | 24.6% | 21.3-21.8% | 69.3-75.1% | 4.7-10.1 |
     | Feb 2020-Feb 2021 | 0 | 3 | 16,681 | 23.1% | 21.1-21.5% | 63.0-69.1% | 4.8-10.2 |
     | Feb 2019-Feb 2020 | 0 | 3 | 17,077 | 17.8% | 21.1-21.8% | 56.6-62.8% | 5.5-10.2 |
     | Feb 2018-Feb 2019 | 0 | 3 | 17,112 | 19.4% | 21.5-21.9% | 50.1-56.3% | 6.4-9.9 |

   * **Effect on the task:** A ranks models on one year of near-average rain, so a model that does well in that year's
     weather and worse in a drought or a wet year is not seen. B scores as many fortnights spread over eight years, the
     2019 drought and the wet La Niña years among them, with each refit trained on 51.8% to 99.8% of the rows instead
     of 93.8% to 99.8%.
   * **Consistency:** B departs from your call of 2026-10-26 only in "over the last year"; its reason, the count of test
     rows, stays. climate_model_weather_forecasting_1m, the other weather task, tests its three newest weeks
     (`n_windows=3`).
   * **Sources:** the definition `datasets/_dev/tabarena-v0pt2/rain_in_australia/dataset.py` (`temporal`,
     `splits_comment`, the window decision table in `_decisions`); the record `curation/records/rain_in_australia.md`
     (CC 2026-10-26, issue 2); the candidate table `.venv/bin/python -m data_foundry.curation.cli dataset windows
     rain_in_australia --root datasets/_dev/tabarena-v0pt2` (208 fortnights).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | The last year (implemented) | tests the 26 fortnights from 1 Feb 2025 to 30 Jan 2026 | the year closest to deployment; each refit trains on 93.8% or more | one year of near-average rain; no dry or wet year |
     | B | One every 16 weeks over eight years | tests 26 fortnights from 19 May 2018 to 30 Jan 2026, every eighth candidate | the same count and test rows; the 2019 drought and the wet 2020-2022 years; every month two or three times | departs from "over the last year" of your call; the oldest refit trains on 51.8% |

   * **Recommendation:** B: it keeps what your call of 2026-10-26 was for, 26 fortnights and their test rows, and
     spreads them over the eight years open, so the score covers the dry and the wet years a deployed forecaster meets.
     **Decision:** A or B?

   **Notes for the AI:** on B, `temporal = Temporal(on="Date", splits=TemporalSplits(window=14, unit="days",
   cutoffs=("2026-01-17", "2025-09-27", "2025-06-07", "2025-02-15", "2024-10-26", "2024-07-06", "2024-03-16",
   "2023-11-25", "2023-08-05", "2023-04-15", "2022-12-24", "2022-09-03", "2022-05-14", "2022-01-22", "2021-10-02",
   "2021-06-12", "2021-02-20", "2020-10-31", "2020-07-11", "2020-03-21", "2019-11-30", "2019-08-10", "2019-04-20",
   "2018-12-29", "2018-09-08", "2018-05-19")))` (the same windows as `n_windows=26, step=112`). From the candidate
   table, newest first: test 622, 640, 633, 625, 623, 641, 625, 641, 628, 612, 609, 615, 617, 606, 617, 606, 635,
   627, 664, 656, 663, 660, 652, 655, 669 and 643 rows (16,484); train 263,940, 258,901, 253,817, 248,740, 243,747,
   238,730, 233,729, 228,777, 223,729, 218,696, 213,746, 208,721, 203,707, 198,800, 193,990, 189,053, 184,058,
   179,005, 173,861, 168,710, 163,429, 158,199, 152,958, 147,681, 142,432 and 137,157 (99.8% to 51.8%). Then rewrite
   `task_summary.split` ("26 test windows of 14 days, one after the other from February 2025 to January 2026"),
   `splits_comment` (the windows, the reasons and the yearly rain shares above; the no-gap sentence stays; the
   2016-2017 break lies before every window) and the window decision in `_decisions` (its shipped row and title), add a
   CC line to the record and a dated CHANGELOG entry, and run `dataset check`.

   [^ra-split15]: **SPLIT-15** (Must for the newest window, Should for the others; amended 2026-11-10, Lennart and
     Andrej): "The newest window is always a test window ... The other windows are the curator's choice, per dataset,
     argued from the use case ... The evidence is statistics of the data, never a model's score ... Prefer windows in
     other years, then other seasons, then other months, weeks or days, over the windows just before the newest."

   **Lennart (2026-11-11, change):** Option B: One every 16 weeks over eight years.

   **Resolved (2026-11-11, Lennart):** B. `temporal` declares the 26 cutoffs of the notes above, from 2026-01-17 back to
   2018-05-19: test 606 to 669 location-days per window (16,484 in all, 55 to 202 rain days each), train 137,157 to
   263,940 rows (51.8% to 99.8%). `task_summary.split` and `splits_comment` name the spread and its reason (the yearly
   rain shares from 17.8% in 2019-20 to 27.2% in 2022-23, every calendar month two or three times) and say why 26
   windows rather than the nine folds a random split of this size gets: a 14-day window, the rule on short weather
   windows, holds about 630 location-days, so 26 windows keep the test rows. The window decision in `_decisions` shows
   the shipped spread and, as its own row, the 26 back-to-back fortnights of 2026-10-26; the standard errors of the
   CC of 2026-10-26 and the AUC figures of the notes are dated to the windows they were measured on. The record has the
   decision CC line. `dataset check`: 0 errors, 0 warnings.

8. **Say that a station's next-day row in the same test window carries the label?**

   * **Problem:**
     - The label is whether it rains tomorrow, and it equals "the station's next-day row records more than 1 mm of rainfall" in all 261,914 rows.
     - For 92.1% of the 16,484 test rows, that next-day row sits inside the same test window, so it is in the frame a participant is handed.
     - Neither the definition nor the record says that a method may not look at other test rows, which is the line four other datasets carry for the same mechanism.
   * **Effect on the task:** A model that reads each row on its own gains nothing, so the shipped 0.849 is honest. A method that looks a station up on the next date, or a nearest-neighbour method over the test rows, reads about 92% of the labels directly.
   * **Consistency:** bank_marketing, loan_default_prediction_imperial_college, frempl_french_motor_personal_line and santander_customer_satisfaction carry a protocol line for the same kind of channel. The mechanism is also the one raised across datasets for the rows after a test window, here inside the window rather than after it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Leave it as it is (implemented) | ships unchanged | no work | the channel is open and nowhere written down |
     | B | A protocol line in the splits comment and the record | says no step may use the other test rows | the mildest remedy; matches the four precedents | not enforced by the data |
     | C | Drop the rainfall and rain-today columns | the echo of the next day's label goes | removes the channel at its source | loses the last observation the task-value rule approved, and the same signal re-enters through other columns |

   * **Recommendation:** B, the precedent and the mildest remedy. **Decision:** A, B or C?

   **Andrej (2026-11-27, change):** Option B: A protocol line in the splits comment and the record.

   **Resolved (2026-11-27, Andrej):** B. The definition's `splits_comment` and `curation_comments` now carry the protocol line (each test row is predicted from the training rows and its own features only; no feature or model step may use other test rows; a method that reads another test row of the same station is called out and not benchmarked), with the 92.1% share and the 261,914-row identity. The record has the CC line. No column or row changed.

9. **Name the three stations that stop reporting inside the evaluation period?**

   * **Problem:**
     - The accepted warning about features missing in test gives the right count but an incomplete mechanism: whole stations end, not only instruments.
     - Katherine stops on 2019-03-22, Adelaide on 2020-07-30 and Newcastle on 2021-04-15, so the stations reporting each year fall from 49 to 46.
     - Ten further neighbour columns from these stations are entirely missing in test but stay under the check's threshold, so the warning does not name them.
   * **Effect on the task:** None on the score. The accepted text describes the gaps as instruments dropping out when part of it is stations closing, which a reader comparing windows would want to know.
   * **Experiments:**

     | Measure | Accepted text | Recomputed on the 26 shipped windows |
     |---|---|---|
     | columns the check's rule names | 12 | 12 |
     | their training coverage | 50 to 93% | 59 to 93% |
     | further columns empty in test, under the threshold | not named | 10 (training coverage 7 to 26%) |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep the accepted text (implemented) | nothing changes | you accepted it; the count is exact | omits the stations that end |
     | B | Add one sentence naming the three stations and their end dates | text only | accurate | edits accepted text, so it needs your line on the record |
     | C | Drop the ended stations' neighbour columns | fewer columns that go empty | cleaner | cuts information kept on purpose |

   * **Recommendation:** B, at low priority; it changes nothing but the account. **Decision:** A, B or C?

   **Andrej (2026-11-27, change):** Option B: Add one sentence naming the three stations and their end dates.

   **Resolved (2026-11-27, Andrej):** B. The accepted `splits_feature_missing_in_test` text and `curation_comments` now name Katherine (2019-03-22), Adelaide (2020-07-30) and Newcastle (2021-04-15), the stations reporting each year falling from 49 to 46; the count of 12 columns is unchanged. The record has the CC line that accepts the edited text.

## Reference

Kaggle
