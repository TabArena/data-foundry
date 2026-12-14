---
unique_name: slf_avalanche_danger_level
name: Weather, snowpack and danger ratings data for automated avalanche danger level predictions (SLF, Switzerland)
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
tags:
- AI-Filled (Verify)
- Panel Data
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- Non-IID (Temporal)
original_source: Other
year: '2022'
collection_period: Nov 1997 - May 2020
domain: environmental science & climate
required_split:
- Temporal (NON-IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://doi.org/10.16904/envidat.330
- https://doi.org/10.5194/nhess-22-2031-2022
- https://renkulab.io/gitlab/deapsnow/predictions_avalanche_danger-level_switzerland
v2_path: datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: SLF's published station-day table (IMIS weather and SNOWPACK-derived snowpack features, winters 1997/98 to 2019/20) with the bulletin's dry-snow danger level in four classes, an NHESS task with a test on later winters and an operational decision-support use; the label is a human forecast, and the snowpack features are model output driven by the measured weather.
- Source: Pérez-Guillén, Techel, Hendrick, Volpi, van Herwijnen, Olevski, Obozinski, Pérez-Cruz, Schweizer (WSL Institute for Snow and Avalanche Research SLF and the Swiss Data Science Center), "Weather, snowpack and danger ratings data for automated avalanche danger level predictions", EnviDat 2022 (https://doi.org/10.16904/envidat.330; WSL Data Policy; data_rf1_forecast.csv 186 MB and data_rf2_tidy.csv 17 MB, read through the EnviDat API), with the paper "Data-driven automated predictions of the avalanche danger level for dry-snow conditions in Switzerland", NHESS 22:2031-2056 (2022, https://doi.org/10.5194/nhess-22-2031-2022); code on RenkuLab. As published: D_forecast 256,398 station-days after filtering (500,545 before), D_tidy 25,541 with quality-checked labels; per IMIS station "the meteorological variables (resampled 24-hour averages) and the profile variables extracted from the simulated profiles" (EnviDat), 47 features after correlation pruning and 30 selected; target the danger level 1 Low to 4 High (5 merged into 4; about 41% Moderate, 36% Considerable, 2% High).
- Use case: the avalanche forecaster sets the danger level of the bulletin, with the models as "decision support tools for avalanche forecasters" (Sec. 6.6); both ran in real time in winter 2020/21 (Sec. 6.5); fit direct (the model reproduces the published level); regime temporal: training winters 1997/98 to 2017/18, test 2018/19 and 2019/20, tuning on blocks of consecutive winters (SPLIT-3), with the station as a group to weigh.
- Siblings and duplicates: none (grep: avalanche, snowpack, danger level). External collections: none found.
- Better data: no new search; found through the gap scout for multiclass tasks.
- Papers and pages: Pérez-Guillén et al. 2022 (NHESS full text: Sec. 3 data, Sec. 4.1 model selection, Sec. 6.5 operational testing); the EnviDat record.
- Metric: macro-F1, the paper's deliberate selection criterion (Sec. 4.1: "we used cross-validation maximizing the macro-F1 score"; accuracy is the abstract's headline, per-class precision, recall and F1 reported too); a threshold metric on hard labels, and the forecaster publishes one level, so `f1_macro` is the source's metric if the curator accepts the hard decision (MET-5, MET-6), otherwise the fallback `log_loss` (MET-8). Inputs: none.
- Risks for /add-dataset: the SNOWPACK features are simulated from the measured weather, the field's standard input (rows and target are real, so not SEL-16; say so in the notes); the 24-hour windows against the time the forecast is issued (the bulletin is issued the evening before, from memory: the prediction point to check in the CSV, LEAK); the label's noise (the paper compares its accuracy with the agreement rate between forecast and nowcast assessments, "estimated to be 76 %"); which set ships (D_forecast or D_tidy); class 4 at about 2%; serial correlation of station-days (split by winter).
- Priority: gap + (multiclass is thin; natural hazards are absent), use case + (the paper names the forecaster's decision, tested in operation), source + (SLF data on EnviDat with an NHESS paper), shape + (256,398 station-days, about 50 features, 23 winters, stations), risk - (a noisy human label; the window timing to check).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for multiclass tasks.
- as published: 256,398 station-days (D_forecast, after filtering; 25,541 in the quality-checked D_tidy) at the IMIS automatic weather stations (about 120 snow stations), winters 1997/98 to 2019/20; 24-hour, 3-day ...; target: dry-snow avalanche danger level from the official bulletin at the station's location: 1 Low, 2 Moderate, 3 Considerable, 4 High (4 and 5 merged); access: open.
- Why: Real station measurements and a human-set danger level with an operational use and a paper-defined temporal test (2018/19, 2019/20); the snow-profile variables come from the SNOWPACK model driven by the measured weather, the field's standard input (rows and target are real, so not SEL-16 simulated data, but say so in ...
- Adds: A 4-class ordinal task with a temporal (23 winters) and grouped (station, region) structure; natural hazards and geophysics are absent

**Assessment (AI, 2026-11-27):** collection facts set from the raw file at /add-dataset: Panel Data (130 IMIS stations observed daily, one row per station and day, a shared calendar); Samples: Over Time and Time: Dated (`datum`, 1997-11-11 to 2020-05-04); Entities: Recur (each station has up to 23 winters of rows); no Target tag (the level is published with the day it describes). Features left untagged: the SNOWPACK variables may come from a re-run of the simulations for the study, which the source does not date (Features: Revised Later would apply if so).

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (text fixes made: the COSMO-1 and D_tidy wordings, the weak-layer missing step, the row make-up as a leak kept on purpose, the persistence numbers, the `datum` hint, the sentinels); disputed: USE-3/LEAK-10 (perfect prognosis or a one-day shift), LEAK-10 (a station cut at 2200 m against the row make-up), TP-10/USE-10 (add the previous level, record an exception or retire), MET-5/MET-6/MET-8 (`f1_macro` or `log_loss`); for the curator: issues H, 1-5. Priority 3: gap +, use case 0, source +, shape +, risk - (use case: the fit is approximate, not direct; risk: open Must issues on scope, timing and the row make-up, and an unverified licence).

CC (2026-12-09, Andrej): the declared horizon (one winter, no gap, nine windows starting 2011-09-01 to 2019-09-01) is checked, as implemented (A): one winter is the source's unit of use, a model refit between winters when no bulletin is issued, and the summer without rows is wider than any planning lead; the oldest window trains on 52.3% of the rows.

**Assessment (AI, 2026-12-09):** issue 1 (timing) measured on the nine shipped windows, LightGBM tuned per window for macro-F1 (2 configurations with balanced class weights, early stopping on the last training winter), all test rows: shipped inputs 0.630; every weather and snowpack input taken from the station's row of the day before (all but the last hour known at the 17:00 issue) 0.560, behind in 9 of 9 windows; only the snow profile moved 0.630, only the weather moved 0.603; issue-time inputs with yesterday's level 0.662, and on the 92% of test rows with a previous day 0.705 against persistence 0.704 (ahead in 6 of 9 windows). The source publishes only daily aggregates ending 18:00 and no forecast-mode (COSMO-1) features; SLF's 30-minute IMIS files hold the sensor columns only.

CC (2026-12-09, Andrej): issue 1, C, "Reply (C): Issue-time inputs": every weather and snowpack input is taken from the station's row of the day before (the window 18:00 D-1 to 18:00 D, the profile at 12:00 D), so it exists at the 17:00 issue but the last hour of the weather window; missing where the station has no row that day (7.2% of rows).

CC (2026-12-09, Andrej): issue 3, as implemented (B): yesterday's level is not a feature; the task is kept without it, as the source built it.

CC (2026-12-09, Andrej): the declared metric (f1_macro) is checked, as implemented (A): the source's tuning and selection criterion, and the bulletin publishes one level (issue 4).

CC (2026-12-09, Andrej): issue 5, as implemented (A): shipped under the WSL Data Policy as stated, with a one-line note that its text could not be read.

**Assessment (AI, 2026-12-09):** issue-time inputs applied and measured (dataset check: 292,837 rows, 68 features, 9 windows, 0 errors); 21,146 rows (7.2%, 4.4-10.1% of a test window) have no previous-day row and carry the 65 columns missing. LightGBM tuned per window for macro-F1 (2 configurations, balanced class weights, early stopping on the last training winter), `datum` as day of season: 0.562 on all test rows (0.630 with the inputs of the 24 hours after the issue); on the 92% of test rows with a previous day 0.589 against persistence 0.704, behind in 9 of 9 windows (-0.115 +- 0.013), and 0.707 with yesterday's level (+0.003 +- 0.010, 6 of 9). Change-day accuracy 0.465 (0.173 with the level). Row make-up (issue 2): the date's make-up read from the other rows of the date +0.053 +- 0.008 (9 of 9); masking the previous-day gap a row carries -0.002 +- 0.002. Task probe: dummy 0.134, best single feature 0.399, best family (linear) 0.523; leak probe: all features ROC AUC 0.862, missing indicators at most 0.523; dtype probe: 0 of 67 columns flagged.

CC (2026-12-12, Andrej): issue 2, B, "Reply (B): Keep all rows; the protocol line instead of the leak note": the date's station make-up (+0.053 macro-F1) is counted from the other test rows and is out of the protocol, not a leak kept on purpose; no definition carries it after issue 6.

CC (2026-12-12, Andrej): `No` / `Time-series (Forecasting)` (review issue 6, C: "Option C: Retire."; TP-10). On issue-time inputs every model loses to a copy of each station's level of the day before in 9 of 9 windows (macro-F1 0.589 against 0.704), and adding that level only ties it (+0.003 ± 0.010); crms_phragmites_cover was retired on a smaller gap. The definition leaves the working copy for `datasets/_maintenance/_out_of_scope/_time_series_forecasting/slf_avalanche_danger_level/`.

**Assessment (AI, 2026-12-12):** retired on the curator's mark: `suggestion` `No`, marker `Time-series (Forecasting)`, `v2_path` cleared (it names only the v0.2 working copy), the definition moved unchanged to `datasets/_maintenance/_out_of_scope/_time_series_forecasting/slf_avalanche_danger_level/`, where no build or collection reads it. The evidence is issue 6's persistence test (LightGBM tuned per window, the nine shipped windows, the 92% of test rows with a previous day).

CC (2026-12-12, Andrej): `Yes`, the task returns (review issue 7, B: "Option B: Return the task: yesterday's level as a feature, log_loss as a fallback naming macro-F1 as the source's."): yesterday's level at the station becomes a feature (issue 3 now A), the metric is `log_loss` as a fallback with macro-F1 named as the source's criterion (issue 4 now B), and the retirement of issue 6 is undone; issue 2's protocol line is written into the definition.

**Assessment (AI, 2026-12-12):** issue 7 B applied: the definition moved back to `datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level/`, `v2_path` set, `suggestion` `Yes`, priority 3 restored, the marker `Time-series (Forecasting)` removed; `previous_level` added (ordered like the target, missing on the 21,146 rows, 7.2%, without the station's row the day before; equal to the day's level on 82.5% of the others); `Metric.fallback` (`log_loss`) with the source's macro-F1 named; issue 2's protocol line in the `elevation_th` bullet and `splits_comment`. dataset check: 292,837 rows, 69 features, 9 windows, 0 errors, 1 warning (the horizon note on the first window's 176 days, as before). Naive-forecast test (LightGBM, 4 configurations per window picked by log loss on the last training winter, the nine windows): log loss 0.464 against calibrated persistence 0.545 on the 92% of test rows with a previous level (-0.081 ± 0.007, 9 of 9 windows), 0.520 against 0.594 on all test rows (-0.073 ± 0.007, 9 of 9); change days 1.779 against 2.228 (-0.449 ± 0.019, 9 of 9), stable days 0.180 against 0.182 (-0.001 ± 0.004, 5 of 9), so the gain sits on the change days; without the level 0.673 (+0.128 ± 0.022, 0 of 9). Macro-F1 of the log-loss-picked model 0.687 against 0.704; change-day accuracy 0.160 with the level, 0.469 without. Task probe (log loss): dummy 1.202, best single feature (`previous_level`) 0.605, linear 0.537, LightGBM 0.619; leak probe: all features ROC AUC 0.909 (0.862 without `previous_level`, 0.871 for it alone), missing indicators at most 0.523; dtype probe: 0 of 68 columns flagged.

## Review

**Outcome:** added. Recommended: ship after changes (review panel). SLF's station-day table of the Swiss avalanche bulletin (D_forecast of EnviDat 10.16904/envidat.330,
Pérez-Guillén et al. 2022): 292,837 station-days at 130 IMIS stations, winters 1997/98-2019/20, the bulletin's dry-snow
danger level in four ordered classes (5 merged into 4 as the source did), 65 weather and SNOWPACK snowpack features
taken from the station's row of the day before so that they exist at the 17:00 issue (issue 1 C, 2026-12-09), nine
one-winter windows 2011/12-2019/20 (signed off 2026-12-09); since 2026-12-12 (issue 7 B) yesterday's level at the
station is a feature and the metric is `log_loss`, with the source's macro-F1 named. The licence ships as stated
(issue 5 A). Validity: the label
is the published level, the decision itself; the split holds (every cutoff falls in the empty summer); the date's
station make-up gains +0.053 macro-F1 only when read from the other test rows of the date, which the protocol forbids
(issue 2 B, a protocol line). Value: with yesterday's level a tuned LightGBM scores log loss 0.464 against 0.545 for
calibrated persistence on the rows with a previous level, ahead in 9 of 9 windows, the gain on the change days
(issue 7 B). Not trivial: dummy 1.202, `previous_level` alone 0.605, linear 0.537 (task probe, log loss).

**Main points:** All issues are decided. Issue 7 B (2026-12-12) returned the task with yesterday's level as a feature
and `log_loss`: the model beats calibrated persistence in 9 of 9 windows (-0.081 ± 0.007 on the rows with a previous
level), the gain over it on the change days (on stable days it ties persistence but beats the best forecast built from
the station's own level series, -0.019 ± 0.002, 9 of 9); the row make-up is a protocol line (issue 2 B). Nothing is
open. Third round (2026-12-13): no issue reopened or raised; its changes are text fixes.

**Horizon:**

* **Verdict:** keep one winter per window, no gap, nine windows 2011/12-2019/20 (high confidence on the length and the
  gap; the refit each summer is our assumption).
* **Length:** one winter. A model trained on all past winters is used for the next winter's daily levels; the source
  tested once on its two newest winters after training on 21 and tuned on blocks of 3 to 5 consecutive winters (Sec.
  3.4, 4.1). The source does not say how often a model is refit; a refit each summer, when no bulletin is issued, is
  ours. Labels arrive daily, so a monthly refit is possible, but the source never did it, and with yesterday's level
  as a feature a monthly refit gains only 0.002 log loss over the refit each summer (0.5858 against 0.5880, better in 9
  of 17 months, three newest winters, split auditor); it would also test windows inside a season.
* **Gap:** none. The label is final when published, the inputs run at most one day past `datum`, and the summer
  between winters (5 months or more without rows; last training row at most 20 May, first test row at least 30
  October) is wider than any planning lead.
* **Time frame:** the nine newest winters, back to the oldest one that trains on at least half the rows (2011/12,
  52.3%). They cover low-snow winters (1 Low at 34-35%: 2013/14, 2015/16, 2016/17, 2019/20) and high-snow winters (1 Low
  at 5-6%: 2012/13, 2017/18). The newest winter is complete (104.1 rows a day in January-March against 107.1 a winter
  earlier). A station cut (issue 2) keeps the windows and shrinks them.
* **Experiments:** the shipped windows (split auditor, on the raw file):

  | Test winter | Training share | Test rows | Bulletin days | Stations | New stations (test rows) |
  |---|---|---|---|---|---|
  | 2019/20 | 94.0% | 17,447 | 173 | 121 | 3 (2.6%) |
  | 2018/19 | 88.2% | 17,155 | 186 | 120 | 4 (2.7%) |
  | 2017/18 | 83.4% | 13,908 | 155 | 116 | 0 |
  | 2016/17 | 77.7% | 16,685 | 181 | 118 | 0 |
  | 2015/16 | 72.3% | 15,820 | 171 | 118 | 0 |
  | 2014/15 | 67.0% | 15,601 | 176 | 118 | 2 (1.0%) |
  | 2013/14 | 61.5% | 16,155 | 157 | 118 | 1 (0.8%) |
  | 2012/13 | 56.7% | 14,074 | 159 | 117 | 3 (2.2%) |
  | 2011/12 | 52.3% | 12,902 | 149 | 114 | 6 (6.3%) |

  About 80% of the stations carry the day's most common level, so the effective test size is the number of days (149
  to 186 a window), above the 33 scored units the rules ask for.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | One winter, nine windows, no gap (implemented) | refit each summer; training 52.3-94.0% of the rows | 9 windows of 12,902 to 17,447 rows (149 to 186 days); with the 2200 m cut of issue 2 at least 10,192 rows | the season is the natural unit; meets the target of 9 | the refit cadence is ours |
  | B | Two winters, the source's test length | refit every second summer | 4 windows of 30,229 to 34,602 rows; oldest trains on 56.7% | the source's test length | below the 9 splits the rules ask for; one model scored on two winters at once |
  | C | One winter, adding 2010/11 | ten windows | the added window holds 13,627 rows and trains on 47.6% | one more winter tested | needs a floor exception; not needed to reach 9 |
  | D | One month, refit monthly | windows inside the winters | many windows of about 2,500 to 3,500 rows | uses the daily labels | the training side holds the same winter's snowpack; a cadence the source never used |

* **Recommendation:** A: one winter is the source's unit of use and the summer gap needs no planning lead[^h-split12][^h-split15].
  **Decision:** A, B, C or D?

**Notes for the AI:** B: `window=24`, cutoffs `2018-09-01`, `2016-09-01`, `2014-09-01`, `2012-09-01` and `horizon=24`
in `Temporal`; C: add `"2010-09-01"` to the cutoffs and record the floor exception; D: `window=1`, monthly cutoffs.
Then `dataset check`, the windows table, and rewrite `splits_comment` and `task_summary.split`.

[^h-split12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor
  predicts, the refit cadence); choose the test windows to match it and write the reasoning down.
[^h-split15]: **SPLIT-15** (Must for the newest window, Should for the others): the newest window is always a test
  window; the other windows are the curator's choice, argued from the periods a deployed model must handle.

**Andrej (2026-12-09, ok):** As implemented (A).

**Resolved (2026-12-09, Andrej):** A: one winter per window, no gap, nine windows 2011/12-2019/20 (training 52.3% to
94.0% of the rows), as declared; `dataset.py` unchanged. The windows hold whichever inputs issue 1 settles on, since
moving the inputs a day keeps every row.

**Issues for Andrej:**

1. **Accept the measured weather of the bulletin's validity window as a stand-in for the forecast (perfect prognosis)?**

   * **Problem:**
     - Every weather and snowpack input covers the 24 hours after the 17:00 bulletin (weather averaged 18:00 to 18:00, the profile read at 12:00 the next day), so at 17:00 none of it exists yet[^p2-use3].
     - The notes put the prediction point at the window's end, but then the label was published 25 hours earlier and the use case becomes a cross-check of a known label[^p2-use1].
     - The source trains on measured weather and runs the model on COSMO-1 forecasts of the same window ("perfect prognosis", the standard design in meteorology), and found the two modes about equal.
   * **Effect on the task:** the model gets perfect weather where the forecaster has a forecast, so scores run higher than in operation (the source's forecast mode agreed with the
     bulletin on 70.4%, see Experiments); the look-ahead to later days adds nothing.
   * **Experiments:** untuned LightGBM (400 trees), the nine windows, paired rows, macro-F1 mean (domain practitioner);
     look-ahead from the task gamer (untuned LightGBM, honest model 0.597); operational agreement from the 2025 paper
     (Pérez-Guillén et al., NHESS 25:1331):

     | Inputs | Macro-F1 | Against persistence (0.704) |
     |---|---|---|
     | Shipped (validity window) | 0.595 | behind in 9 of 9 |
     | Previous day's rows (all known at 17:00) | 0.550 | behind in 9 of 9 |
     | Shipped + previous level | 0.723 | ahead on average |
     | Previous day's rows + previous level | 0.672 | behind in 9 of 9 |

     | Check | Result |
     |---|---|
     | tomorrow's weather added | +0.001 |
     | the next two days' weather added | +0.004 |
     | forecast mode: agreement with the bulletin | 70.4% (66.3-74.0% by aspect) |
     | forecast mode against nowcast mode: agreement | 85-86% |

   * **Consistency:** rain_in_australia moved its after-9-am columns to the day before although the source file held
     them; 2024_lusaka_mobility_prediction_hackathon lagged its weather join; glioma_grading rejected a cross-check of
     a known label. B departs from rain_in_australia on the fact that the source runs the model on a forecast of the
     same quantities and measured the gap; no record has accepted this yet.
   * **Panel:** the advocate and the critic both ask for B, with C as the fallback if B is refused; the precedent
     checker agrees.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Window's end as the prediction point (implemented) | as built: the same rows and columns, the notes name the end of the 24-hour window | no change | the label exists before that point |
     | B | Perfect prognosis | the same rows and columns; the prediction point 17:00, the measured weather standing for the forecast; `fit_reason` gives the 70% and 85-86%; a new case row | the source's operational design; the look-ahead to later days adds nothing | scores the model with perfect weather; a first exception of this kind |
     | C | Shift every input a day back | each row's inputs from the station's row of the day before | every input known at 17:00; follows rain_in_australia | the forecaster never uses yesterday's weather for today; costs 0.045; with the level 0.672 against 0.704, likely retirement under issue 3 |

   * **Recommendation:** B: it describes how the source used the model, and the measured gap is small. **Decision:** A, B or C?

   **Notes for the AI:** B: rewrite the prediction-point bullet ("Prediction point: 17:00 on `datum`, when the
   bulletin is issued; the measured weather of the validity window stands for the COSMO-1 forecast the operational
   chain feeds the model (perfect prognosis)", then the window facts), `task_summary.known`, `use_case` and
   `fit_reason` (forecast-mode agreement 70.4%, 85-86% between modes, Pérez-Guillén et al. 2025, NHESS 25:1331), and
   add a case row to USE-3 in `use_case.md` (main session). C: in `_clean` replace every weather and snowpack column
   by the same station's value on `datum` - 1 (merge on `station_code`, `datum` + 1 day), drop the rows without a
   previous day or keep them missing, rewrite the notes; re-run `dataset check` and the probes.

   [^p2-use3]: **USE-3** (Must): name the prediction point; a value that did not exist at that point is a leak.
     **LEAK-10** (Must): a feature holds only what existed at the prediction point.
   [^p2-use1]: **USE-1** (Must): a use case is an actor, a moment and a decision, and every column, filter, target
     and split choice is checked against it; a label settled before the features are taken leaves only a cross-check
     of a known label and fits no decision. glioma_grading_clinical_and_mutation_features (Lennart, 2026-10-26): "a cross-check
     of a known label is no use case".

   **Andrej (2026-12-09, discuss):** This sounds like you made some weird decisions and recommendations. We want this to be as close to the real use case scenario as possible so only information that is actually available is used for the training. What is needed for that?

   **Answer (AI, 2026-12-09):**
   * Asked: what it takes for every input to be what the forecaster holds when the bulletin is issued, and what that
     costs on the shipped windows and metric.
   * The moment: the bulletin is issued at 17:00 on `datum` and is valid to 17:00 the next day; where an 08:00 update
     exists (since 2013), the label is the update, which changes the level in under 3% of cases (Sec. 2.2, 3.1.1). At
     17:00 the forecaster holds the station measurements (sent to SLF hourly), the SNOWPACK runs on them (every 3 h),
     yesterday's bulletin, and weather-model forecasts of the next 24 h (2025 paper, Sect. 3).
   * What each column group of a row holds (65 weather and snowpack columns, plus the station, its elevation and
     `datum`, all known at 17:00):

     | Columns | Count | Covers (row of `datum` D) | Hours after the 17:00 issue | The station's row of D-1 covers |
     |---|---|---|---|---|
     | 24-hour weather and energy balance (`TA`, `RH`, `VW`, `HN24`, `Qs`, `HS_mod` ...) | 39 | means or sums 18:00 D to 18:00 D+1 | all 24 | 18:00 D-1 to 18:00 D: the last hour after the issue |
     | 3- and 7-day sums (`HN72_24`, `HN24_7d`, `wind_trans24_3d`, `wind_trans24_7d`) | 4 | the days ending 18:00 D+1 | the last day | ending 18:00 D: the last hour |
     | simulated snow profile (`Sn`, `Ss`, `pwl_*`, `sk38_pwl`, `Pen_depth` ...) | 22 | the profile at 12:00 D+1 | 19 hours | 12:00 D: 5 hours before the issue |

     So as shipped none of the 65 existed at 17:00. The station's row of the day before holds them all, except the
     hour from 17:00 to 18:00 of the weather window.
   * What the sources hold: the EnviDat record has only the two daily tables (measured weather and the profiles
     simulated from it, windows ending 18:00); no forecast-mode features. The source ran a COSMO-1-driven forecast
     mode in winter 2020/21, but its inputs were not published (the 2025 paper points to the same EnviDat data).
     SLF's open IMIS files hold 30-minute measurements back to 1997 for the sensor columns only (air temperature,
     humidity, wind, snow surface temperature, snow depth, reflected shortwave, snow temperatures), under SLF's own
     terms; the SNOWPACK columns cannot be cut at 17:00 without re-running SNOWPACK.
   * The source's own nowcast in operation used "features based on averaged measurements from the previous 24 h"
     (2025 paper, Sect. 3): that is the row of the day before.
   * Run: LightGBM tuned per window for macro-F1 (2 configurations with balanced class weights, early stopping on the
     last training winter, refit on the whole training side), `datum` as day of season, the nine shipped windows,
     macro-F1 on all test rows (mean, difference against the shipped inputs with its SE over the windows); the last
     column on the 92% of test rows whose station has a row the day before, against persistence (0.704 there):

     | Inputs | Macro-F1, all test rows | Against shipped (windows ahead) | Paired rows: against persistence (windows ahead) |
     |---|---|---|---|
     | shipped: the validity window (A, B) | 0.630 | - | -0.073 ± 0.014 (0 of 9) |
     | only the profile from D-1 | 0.630 | -0.000 ± 0.003 (4 of 9) | -0.074 (1 of 9) |
     | only the weather (24-hour and multi-day) from D-1 | 0.603 | -0.027 ± 0.005 (0 of 9) | -0.093 (0 of 9) |
     | issue time: every input from D-1, missing where D-1 has no row (C) | 0.560 | -0.070 ± 0.004 (0 of 9) | -0.117 (0 of 9) |
     | issue time, gaps filled from the station's last row and its age | 0.569 | -0.062 ± 0.005 (0 of 9) | -0.118 (0 of 9) |
     | shipped + yesterday's level | 0.736 | +0.106 ± 0.006 (9 of 9) | +0.044 ± 0.011 (9 of 9) |
     | issue time + yesterday's level | 0.662 | +0.032 ± 0.008 (8 of 9) | +0.001 ± 0.010 (6 of 9) |

   * What it shows: the later profile adds nothing over the 12:00 profile of the issue day; the cost sits in the
     weather of the validity window, mostly the snowfall and drift still to come, which the D+1 profile also carries
     (moving the weather alone costs 0.027, both together 0.070). Of the shipped 0.630, about 0.07 is knowledge of the
     coming day's weather, which at 17:00 exists only as a forecast. 4-10% of test rows have no row the day before
     (the station lay below the bulletin's band then); filling them from the station's last row (median 3 days old)
     recovers 0.009.
   * With issue-time inputs, yesterday's level is what carries the task: the model with it ties persistence on the
     paired rows (+0.001 ± 0.010), so the naive-forecast test of issue 3 is no longer passed clearly[^a1-tp10].
   * Options:

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Window's end as the prediction point (implemented until 2026-12-09) | as built | no change | the label is published 25 hours before that point; inputs of the 24 hours after the issue |
     | B | Perfect prognosis | as built; the prediction point 17:00, the measured weather standing for the forecast | the source's training design | every one of the 65 columns comes after the issue; scores about 0.07 above issue-time inputs |
     | C | Issue-time inputs (implemented) | each row's 65 weather and snowpack columns from the station's row of D-1, missing where it has none; the hour 17:00-18:00 named in the notes | every input exists at 17:00 except one hour of the weather window; the source's operational nowcast input | macro-F1 0.630 to 0.560; with yesterday's level the model only ties persistence, so issue 3 leans to retirement |
     | D | C, with the last hour cut from SLF's 30-minute files | C, then the sensor columns recomputed to 17:00 from the IMIS files | the sensor columns end at the issue | a second source with its own terms; the SNOWPACK columns keep the 18:00 end; one hour of 24 |
     | E | Forecast-time weather | the 24-hour columns from a weather-model forecast, as the source's forecast mode did | the forecaster's own information | not published; COSMO-1 forecasts start in 2016 and SNOWPACK would have to be re-run: not buildable from the source |

   * Recommendation: C. It is the only buildable option where the inputs are what the forecaster holds at 17:00; the
     one hour left is stated, and D removes it for only the sensor columns at the price of a second source. B keeps a
     score that a deployed model cannot reach. Decide issue 3 after this one: under C the previous level is the main
     input and the model does not clearly beat yesterday's bulletin. **Decision:** A, B, C, D or E?

   **Notes for the AI:** C: in `_clean`, build `prev` from the 65 weather and snowpack columns with `datum` + 1 day,
   merge on `station_code` and `datum` (left), and replace those columns; keep the rows without a previous day with
   the columns missing (state the share). Rewrite the prediction-point bullet (17:00 on `datum`; the columns from the
   window 18:00 D-1 to 18:00 D and the profile at 12:00 D; the last hour after the issue), `task_summary.known`,
   `use_case`, `fit_reason` and the persistence bullet; re-run `dataset check`, the leak, task and dtype probes, and
   the persistence test of issue 3 on the new inputs. Then issue 3 needs a fresh options table.

   [^a1-tp10]: **TP-10** (Must): a panel with one series per entity is a tabular task only when a model on the
     features clearly beats each entity's naive forecast on the shipped windows, measured by the declared metric.
     **USE-3** and **LEAK-10** (Must): name the prediction point; a feature holds only what existed at it.

   **Andrej (2026-12-09, change):** Reply (C): Issue-time inputs

   **Resolved (2026-12-09, Andrej):** C. `_clean` now takes the 65 weather and snowpack columns of each row from the
   same station's row of the day before (the window 18:00 D-1 to 18:00 D, the profile at 12:00 D), so every input
   exists at the 17:00 issue except the last hour of the weather window; the 21,146 rows (7.2%, 4.4-10.1% of a test
   window) whose station has no row the day before keep the columns missing. The prediction-point bullet, the
   missing-values and persistence bullets, `task_summary` (question, `use_case`, `known`, `changes`, `fit_reason`) are
   rewritten. Dataset check: 292,837 rows, 68 features, 9 windows, 0 errors (the horizon-length warning as before).
   Tuned LightGBM: 0.562 macro-F1 on all test rows, against 0.630 on the old inputs. Probes: task (dummy 0.134, best
   single feature 0.399, linear 0.523), leak (all features ROC AUC 0.862; a missing indicator alone at most 0.523),
   dtypes (0 of 67 flagged). What this leaves for the naive-forecast test is issue 6.

2. **Keep only the stations at or above 2200 m, to remove the leak through which rows exist?**

   * **Problem:**
     - The source kept a station-day only when the station lies at or above the elevation band the bulletin issues with the level, and Low bulletins usually have no band, so low stations appear mostly on Low days[^p3-leak10].
     - A participant who reads which stations have a row on a test date gains +0.060 macro-F1, positive in 9 of 9 windows; a deployed model predicts for every station and never sees that selection.
     - The filtered station-days and their levels are not released, so the selection cannot be undone, only reduced by keeping stations that are almost always present.
   * **Background:** stations at or below 1900 m have a row on 39% of a winter's bulletin days, above 2500 m on 94%;
     Low is 55.4% of the low stations' rows against 19.9% of the high ones'. Part of that is climate.
   * **Experiments:** the task gamer's make-up features (which stations are present on the date, the lowest elevation
     present, row counts), untuned LightGBM, recomputed inside each subset on the shipped splits. Gain A: the make-up
     on top of the honest model (day of season for `datum`); gain B: the make-up without any weather, against station,
     elevation and day of season. Macro-F1, mean ± SE over the 9 splits; a random column moves the mean by ±0.003.

     | Stations | Rows kept | Stations kept | Median presence (10th percentile) | Smallest test window (4-High rows) | Honest macro-F1 | Gain A (splits > 0) | Gain B (splits > 0) |
     |---|---|---|---|---|---|---|---|
     | all (implemented) | 292,837 (100%) | 130 | 86% (45%) | 12,902 (140) | 0.598 | +0.060 ± 0.008 (9/9) | +0.124 ± 0.014 (9/9) |
     | at or above 2200 m | 232,189 (79%) | 93 | 91% (74%) | 10,192 (131) | 0.565 | -0.013 ± 0.016 (4/9) | +0.028 ± 0.017 (6/9) |
     | at or above 2500 m | 105,752 (36%) | 40 | 98% (91%) | 4,658 (33) | 0.530 | -0.039 ± 0.018 (3/9) | +0.001 ± 0.019 (3/9) |

     Per split, gain A at 2200 m ranges from -0.094 to +0.049; gain B has one split at +0.12. Persistence still beats
     the honest model in 9 of 9 windows on both subsets, so the cut does not change issue 3.
   * **Consistency:** no earlier record cut stations for this; fixing the definition before a note follows the remedy
     order of the leak rules[^p3-ladder].
   * **Panel:** the column auditor first proposed a note; the task gamer, the advocate and the critic asked for a cut
     measured at 2200 m and 2500 m; the mediator recommends 2200 m with the residual stated.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all rows, with the note (implemented) | 292,837 rows; the leak named as kept on purpose with its gain | the source's rows; the most data | a participant gains +0.060 by reading the make-up |
     | B | Stations at or above 2200 m | 232,189 rows, 93 stations | the make-up no longer pays on top of the weather; keeps 79% of the rows | a weak residual without weather (+0.028); drops the low stations' easy Low days (honest 0.598 to 0.565) |
     | C | Stations at or above 2500 m | 105,752 rows, 40 stations | the make-up gives nothing in either test | loses 64% of the rows; the smallest window has 33 4-High rows, so that class's F1, a quarter of the score, is noisy |

   * **Recommendation:** B: it removes the gain on top of the weather at a cost of a fifth of the rows. **Decision:** A, B or C?

   **Notes for the AI:** B or C is a task change and goes into its own commit. In `_clean`, keep
   `df["elevation_station"] >= 2200` (the column is rounded to 100 m in D_forecast); rewrite the `elevation_th`
   bullet (the cut and its reason, the residual +0.028 ± 0.017), the row counts in the notes, `task_summary.row`,
   `splits_comment` (training shares and window sizes) and the Horizon numbers; re-run `dataset check`, the windows
   table, the leak and task probes, and the make-up exploit on the shipped result.

   [^p3-leak10]: **LEAK-10** (Must): out are "targeting or pointing ids that encode pre-selection", "missingness
     that encodes the outcome"; fix it in the definition first.
   [^p3-ladder]: The remedy order of the leak rules: fix the definition, then a `Potential leak, kept on purpose:`
     note with the measured gain, exclusion last.

   **Andrej (2026-12-09, discuss):** You say "A participant who reads which stations have a row on a test date gains +0.060 macro-F1", but this is transductive learning which is not allowed in the benchmark, so this is not a real issue, right?

   **Answer (AI, 2026-12-09):**
   * Asked: whether the +0.060 needs reading other test rows (forbidden) or comes from a row's own columns, and
     whether any route remains that the protocol does not cover.
   * The make-up features (stations with a row on the date, the lowest elevation among them, the stations below
     2200 m among them) are counted over all rows of a date. Every row of a test date is a test row (each window is a
     whole winter), so on test dates they are counted from the other test rows only: transductive. The protocol
     reads only the fold's training side and each test row's own features; a method that learns from the test block
     is called out and not benchmarked[^a2-leak9].
   * Re-measured on the issue-time inputs of issue 1 (tuned LightGBM, the nine windows, macro-F1 on all test rows,
     difference against the shipped inputs):

     | Inputs | Macro-F1 | Difference (windows ahead) | Route |
     |---|---|---|---|
     | shipped (issue-time) | 0.562 | - | - |
     | + the date's make-up, read from the other rows of the date | 0.615 | +0.053 ± 0.008 (9 of 9) | transductive |
     | shipped, the previous-day gap masked (filled from the station's last row) | 0.560 | -0.002 ± 0.002 (4 of 9) | a row's own columns |
     | + yesterday's make-up as a per-row column (not shipped) | 0.588 | +0.027 ± 0.006 (8 of 9) | would be per-row |

   * A row's own columns: `station_code`, `elevation_station` and `datum` say nothing about which other stations
     report that day. Since issue 1 a row's 65 columns are missing where its station had no row the day before, which
     is yesterday's bulletin band, public at 17:00; it is worth -0.002, nothing. So no non-transductive route to the
     date's make-up is left in the shipped data. Yesterday's make-up would be worth +0.027 if a column carried it, and
     it is the forecaster's own information (yesterday's bands), but no column does.
   * What the protocol does not cover: the selection itself. The scored rows are only the station-days at or above
     the bulletin's band, so low stations are scored mostly on Low days, while a deployed model would also be asked on
     the days the band lies above them. That is a property of the scored population, not a gain a participant takes;
     it cannot be undone (the filtered station-days are not released), only reduced by the 2200 m cut.
   * So the +0.060 (+0.053 now) is not a leak of the data but an evaluation-level one the protocol closes; the note
     should say that instead of "kept on purpose".
   * Options:

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep all rows, with the note (implemented until 2026-12-12) | 292,837 rows; the make-up named as a leak kept on purpose with its gain | the source's rows | calls a gain the protocol already forbids a leak of the data |
     | B | Keep all rows; the protocol line instead of the leak note (decided) | the note says the make-up gain (+0.053) needs other test rows, which the protocol forbids (each test row predicted from the training rows and its own features), names the per-row residual (-0.002) and the selected population | states what is measured; follows the earlier protocol-line cases | the scored population stays the selected one |
     | C | Stations at or above 2200 m | 232,189 rows, 93 stations | the selection also shrinks for the population, not only for the exploit | loses a fifth of the rows and the low stations; measured on the old inputs only |

   * Recommendation: B. The gain needs the other test rows, the shipped columns carry none of it, and the
     population effect is a fact to state, not a reason to cut. **Decision:** A, B or C?

   **Notes for the AI:** B: in the `elevation_th` bullet replace "Potential leak, kept on purpose:" by a protocol
   line ("each test row is predicted from the training rows and its own features only; the date's station make-up is
   counted from the other test rows of the date and is out of the protocol (+0.053)"), add the population sentence,
   and the same protocol line to `splits_comment`; re-run `dataset check`. C: as the issue's notes say.

   [^a2-leak9]: **LEAK-9** (Should): an evaluation-level leak, where a model can read other test rows, is fixed by
     a protocol line the benchmark checks, not in the data; a method that learns from the test block is called out
     and not benchmarked.

   **Andrej (2026-12-12, discuss):** Reply (B): Keep all rows; the protocol line instead of the leak note

   **Resolved (2026-12-12, Andrej):** B: all rows stay, and the station make-up is a protocol matter, not a leak of
   the data: its +0.053 needs the other test rows of a date, which the protocol forbids (each test row is predicted
   from the training rows and its own features only), and the per-row residual is -0.002. Issue 6 C retired the
   record the same day, so no definition carries the line; it is the wording for the `elevation_th` bullet and
   `splits_comment` if the task returns.

3. **Add each station's previous-day level as a feature?**

   * **Problem:**
     - On the shipped features, copying each station's level of the day before (persistence) beats a tuned LightGBM in all nine windows, on macro-F1 and on log loss, so the benchmark would rank models on a task that a copy of yesterday's level wins[^p1-tp10].
     - The forecaster holds yesterday's bulletin at 17:00 and starts from it, and for a station seen before its last outcome is a legitimate feature[^p1-use10].
     - The source tried the level as a feature (RF1*) and left it out because the model then "failed to predict the situations of increasing or decreasing avalanche hazard" (Sec. 6.4).
   * **Background:** the level is the same on about 82% of a station's consecutive days, so persistence is right on
     all of those and wrong on every change day. A decision support earns its keep on the change days.
   * **Effect on the task:** without the level the scores rank models that all lose to a rule with no fitting; with it
     the scores rise and mostly reward agreeing with yesterday's bulletin.
   * **Experiments:** the mediator's paired test on the nine shipped windows. LightGBM tuned per window (2 leaf counts
     x 2 minimum leaf sizes x class weights none or balanced; early stopping on the last training winter, then a refit
     on the whole training side), one configuration chosen for macro-F1 and one for log loss; `datum` replaced by the
     day of season. Every score is on the same rows: the test rows whose station has a row the day before (92%).
     Persistence for log loss is calibrated: the share of each level given yesterday's level, fitted on the training
     side. Macro-F1 higher is better, log loss lower is better; change days are the rows whose level differs from the
     day before, scored by accuracy (the macro-F1-selected model).

     | Test winter | Test rows | Paired rows | Change days | Macro-F1: persistence | LightGBM | + previous level | Log loss: persistence | LightGBM | + previous level | Change-day accuracy: LightGBM | + previous level |
     |---|---|---|---|---|---|---|---|---|---|---|---|
     | 2019/20 | 17,447 | 16,201 | 19.9% | 0.664 | 0.658 | 0.735 | 0.579 | 0.573 | 0.375 | 0.588 | 0.358 |
     | 2018/19 | 17,155 | 15,755 | 23.9% | 0.687 | 0.681 | 0.769 | 0.672 | 0.652 | 0.462 | 0.598 | 0.354 |
     | 2017/18 | 13,908 | 12,796 | 21.7% | 0.690 | 0.625 | 0.777 | 0.627 | 0.635 | 0.428 | 0.633 | 0.422 |
     | 2016/17 | 16,685 | 15,516 | 11.8% | 0.733 | 0.628 | 0.760 | 0.419 | 0.562 | 0.293 | 0.606 | 0.329 |
     | 2015/16 | 15,820 | 14,441 | 15.6% | 0.741 | 0.636 | 0.758 | 0.499 | 0.610 | 0.344 | 0.602 | 0.316 |
     | 2014/15 | 15,601 | 14,025 | 16.7% | 0.686 | 0.609 | 0.725 | 0.518 | 0.685 | 0.400 | 0.595 | 0.310 |
     | 2013/14 | 16,155 | 15,446 | 14.8% | 0.750 | 0.662 | 0.764 | 0.503 | 0.634 | 0.357 | 0.557 | 0.262 |
     | 2012/13 | 14,074 | 12,844 | 14.6% | 0.678 | 0.528 | 0.679 | 0.472 | 0.558 | 0.354 | 0.571 | 0.275 |
     | 2011/12 | 12,902 | 11,813 | 21.5% | 0.706 | 0.650 | 0.768 | 0.613 | 0.652 | 0.427 | 0.614 | 0.360 |
     | Mean | 15,527 | 14,315 | 17.8% | 0.704 | 0.631 | 0.748 | 0.545 | 0.618 | 0.382 | 0.596 | 0.332 |

     Summary over the nine windows (difference = model minus persistence, standard error over windows):

     | Model | Macro-F1 difference | Windows ahead | Log loss difference | Windows ahead | Accuracy |
     |---|---|---|---|---|---|
     | Persistence | - | - | - | - | 0.822 |
     | LightGBM, shipped features | -0.073 ± 0.016 | 0 of 9 | +0.073 ± 0.023 | 2 of 9 | 0.718 |
     | LightGBM + previous level | +0.045 ± 0.011 | 9 of 9 | -0.162 ± 0.013 | 9 of 9 | 0.843 |

     Tuning narrows the gap but does not close it (untuned 0.595, domain practitioner). With the
     level, change-day accuracy falls in all nine windows, as the source found. Not run: TabPFN (no GPU run).
   * **Consistency:** crms_phragmites_cover was retired with a model 1.1% ahead of its naive forecast (the rule
     read as written); here the shipped model is 0.073 behind. tunisian_fraud_detection_challenge added a previous outcome the
     source lacked, and rain_in_australia kept yesterday's rain. ashrae_great_energy_predictor_iii asked for a stronger
     model before a verdict, which the tuned run now is. Option B would be the first exception of its kind.
   * **Panel:** the critic and the precedent checker want the level (the actor holds it); the advocate and the domain
     practitioner want it left out (a tool that echoes the bulletin goes quiet on the days it is needed); the mediator
     recommends adding it, since two Musts point that way and the counter is the source's aim.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Add `previous_level` (implemented) | the station's published level on the day before, an ordered category, missing where that station-day has no row (8%) | beats persistence in 9 of 9 windows on both metrics; the input the forecaster starts from | change-day accuracy falls from 0.596 to 0.33; departs from the source's design |
     | B | Keep without it, with an exception (implemented until 2026-12-12) | as built; a case row "a human decision taken from conditions, not a series" | the source's task; the model's value on change days | loses to persistence in 9 of 9 windows; a first exception of its kind |
     | C | Retire | `No`, `Time-series (Forecasting)` | follows crms_phragmites_cover | loses a real decision task whose inputs are its drivers |

   * **Recommendation:** A: the forecaster holds the level, and with it the task clearly beats each station's naive
     forecast; the change-day numbers go into the notes either way. **Decision:** A, B or C?

   **Notes for the AI:** A is a task change and goes into its own commit. In `_clean`, after decoding the target: build
   `prev = df[["station_code", "datum", target]]` with `datum + 1 day`, merge it on `station_code` and `datum` as
   `previous_level`, ordinal with `ORDERED_LEVELS`; add it to `_feature_types`. Rewrite `task_summary.known`,
   `changes`, the persistence bullet (yesterday's level now a feature, the RF1* quote kept) and the decision text; re-run
   `dataset check`, the leak, task and dtype probes. With issue 2 B, compute it before the station cut (a station's
   own previous day is unaffected) and note that a missing previous level means the bulletin's band lay above the
   station the day before, which is public at 17:00. B: add the TP-10 and USE-10 case row in `task_probes.md` and
   `use_case.md` with the fact above. C: `suggestion` `No`, marker `Time-series (Forecasting)`, remove the folder.

   [^p1-tp10]: **TP-10** (Must): a panel with one series per entity is a tabular task only when a model on the
     features clearly beats each entity's naive forecast on the shipped windows, measured by the declared metric;
     crms_phragmites_cover (Andrej, 2026-11-02): "TP-10 stays as written".
   [^p1-use10]: **USE-10** (Must): for a known entity, its history is legitimate: the split is temporal and the
     previous outcome is a feature. TP-10 leg 2 (amended 2026-10-26, Lennart, rain_in_australia) keeps the last
     observation when it is known at the prediction point and the actor reads it.

   **Andrej (2026-12-09, ok):** As implemented (B).

   **Resolved (2026-12-09, Andrej):** B: yesterday's level stays out, as the source built the task; `dataset.py`
   keeps "It is not a feature here" in the persistence bullet, with the figures measured again on the issue-time
   inputs of issue 1. Measured result under C (tuned LightGBM, the nine windows, the 92% of test rows with a previous
   day): the model scores 0.589 against persistence 0.704, behind in 9 of 9 windows (-0.115 ± 0.013); with
   yesterday's level it would score 0.707 (+0.003 ± 0.010, ahead in 6 of 9), with change-day accuracy 0.173 against
   0.465 without. The task no longer passes the naive-forecast test with or without the level; this conflicts with
   that rule as written, and is put as issue 6. The case rows for the exception (naive-forecast test and the
   previous outcome) wait on issue 6.

   **Resolved (2026-12-12, Andrej):** A, reopened and decided through issue 7 (B): `previous_level` is a feature, the
   station's level in the bulletin of the day before, ordered like the target and missing on the 21,146 rows (7.2%)
   without the station's row the day before, which means the bulletin's band lay above it then (public at 17:00).
   With it and `log_loss` the model beats calibrated persistence in 9 of 9 windows (0.464 against 0.545, -0.081 ±
   0.007); change-day accuracy falls from 0.469 to 0.160, as the source found (RF1*, Sec. 6.4), and the persistence
   bullet says so. No case row for an exception is needed.

4. **Keep `f1_macro`, the source's tuning criterion, or take `log_loss`?**

   * **Problem:**
     - The source tuned and selected its models by macro-F1 (Sec. 4.1: "we used cross-validation maximizing the macro-F1 score"), one deliberate criterion, and the bulletin publishes one level[^p4-met5].
     - Macro-F1 scores hard labels without a cost from the source, and on this data the gap between methods is mostly where they put the threshold for the rare 4-High class[^p4-met6].
   * **Background:** macro-F1 gives each of the four levels a quarter of the score, so 4-High (2.1% of the rows, 140
     to 755 test rows a window) weighs as much as Moderate. Forecasters read the model's class probabilities and the
     expected level (2025 paper). 969 of our 6,137 4-High rows (15.8%) are low-snow rows the source filtered out, so
     that class is not the paper's.
   * **Experiments:** class weighting on the nine windows (paired rows):

     | Comparison | Macro-F1 | Log loss | 4-High F1 |
     |---|---|---|---|
     | untuned LightGBM, plain (domain practitioner) | 0.595 | 0.642 | 0.274 |
     | untuned LightGBM, balanced class weights | 0.622 | 0.639 | 0.394 |
     | tuned for macro-F1 (picked balanced weights in 9 of 9 windows) against tuned for log loss | +0.028 | no better | - |

     The naive-forecast test of issue 3 gives the same verdict under both metrics.
   * **Consistency:** covertype gave up a deliberate hard-label accuracy for `log_loss` (Lennart, 2026-10-21), but
     that was a reported habit; open_soil_spectral_library kept the criterion its source tuned by. No v0.2 definition
     declares `f1_macro` yet.
   * **Panel:** the advocate keeps `f1_macro` (the source's criterion, the rare dangerous class weighted equally); the
     critic and the domain practitioner take `log_loss` (the probabilities the forecaster reads); the mediator leaves
     it as a weighing call.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `f1_macro` (implemented until 2026-12-12) | hard labels, each level a quarter of the score | the source's tuning and selection criterion; weights the rare 4-High class | partly scores the 4-High threshold; 4-High is not the paper's class; the first v0.2 `f1_macro` |
     | B | `log_loss` (fallback) (implemented) | the class probabilities | a proper score of what forecasters read; serves any later threshold | not the source's; ignores the order as A does |

   * **Recommendation:** A: the source named macro-F1 as the criterion it tuned and selected by, one deliberate choice that suits a one-level bulletin[^p4-met5]; B if you weigh the probabilities the forecaster reads higher. **Decision:** A or B?

   **Notes for the AI:** B: `metric = Metric.fallback("log_loss", ...)` with the reason (no cost from the source,
   the 4-High threshold effect, the 15.8%), rewrite the metric definition text; re-run `dataset check`.

   [^p4-met5]: **MET-5** (Should): a paper's metric is the source's when it is one deliberate choice: the paper names
     it as the criterion it ranks, tunes or selects models by. The metric rules' tension table: "A paper's one
     deliberate metric that suits the decision: it".
   [^p4-met6]: **MET-6** (Should): a threshold metric is declared from a paper only when the source fixes the decision
     (threshold, k or costs) and the task acts on hard decisions there; **MET-8** (Should): otherwise prefer the
     probabilities, `log_loss` for multiclass.

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A: `f1_macro`, the source's tuning and selection criterion, stays the declared
   metric; `dataset.py` unchanged.

   **Resolved (2026-12-12, Andrej):** B, reopened and decided through issue 7 (B): `metric = Metric.fallback(...)`
   (`log_loss`); the reason names macro-F1 as the source's tuning and selection criterion (Sec. 4.1) and says why it is
   not taken: the source fixes no threshold or cost, the forecaster reads the model's class probabilities, and
   macro-F1 turns mostly on the 4-High threshold (2.1% of the rows, 15.8% of them rows the source filtered out). The
   line "the naive-forecast test of issue 3 gives the same verdict under both metrics" held only for the inputs before
   2026-12-09: on the issue-time inputs with the level the model ties persistence on macro-F1 (0.687 against 0.704
   for the model picked by log loss) and beats it on log loss in 9 of 9 windows.

5. **Ask SLF or EnviDat for the licence text before a build?**

   * **Problem:**
     - EnviDat gives the licence as `wsl-data` with `isopen: false`, and the WSL Data Policy page it links to returns a 404; no text of the terms was found.
     - So whether the data may be redistributed in the benchmark is not confirmed; a licence never decides the verdict[^p5-ev4].
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship as stated (implemented) | `license="WSL Data Policy"`; no note that the text could not be read | no delay | redistribution unconfirmed |
     | B | Ask SLF or EnviDat before a build | the definition stays; a build waits for the answer | the terms known before the data is redistributed | a wait on an outside answer |

   * **Recommendation:** B: the terms page is gone and the record says `isopen: false`, so redistribution should be
     confirmed before the data ships; the verdict does not wait on it. **Decision:** A or B?

   **Notes for the AI:** either option: add a one-line licence note to `curation_comments`. B: write to the EnviDat contact of the record (the data's authors at SLF) asking for the WSL
   Data Policy text and whether redistribution in a benchmark is allowed; record the answer in `Source.license` and a
   CC line.

   [^p5-ev4]: **EV-4**: a licence or redistribution term is a one-line note (what the terms are and where they are
     stated), never the reason for a `No` or a marker (Lennart, 2026-09-23).

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A: shipped as stated, `license="WSL Data Policy"`; a licence bullet in
   `curation_comments` says EnviDat marks the record `isopen: false` and the policy page it links returned a 404, so
   redistribution in a benchmark is not confirmed.

6. **On issue-time inputs the model loses to yesterday's level: ship, change what is scored, or retire?**

   * **Problem:**
     - With every input taken at the 17:00 issue (issue 1 C), a tuned model scores macro-F1 0.589 where copying each station's level of the day before scores 0.704, behind in 9 of 9 windows[^p6-tp10].
     - Adding yesterday's level (issue 3, kept out) would only tie persistence (+0.003 ± 0.010, 6 of 9 windows), so neither form of the task clearly beats the naive forecast.
     - The change days, where a forecaster needs a tool, are 11.8% to 23.9% of the rows; there the model is right on 46.5% and persistence never.
   * **Experiments:** LightGBM tuned per window for macro-F1 (2 configurations, balanced class weights, early
     stopping on the last training winter), `datum` as day of season, the nine shipped windows, the 92% of test rows
     whose station has a row the day before:

     | Model | Macro-F1 | Against persistence (windows ahead) | Change-day accuracy |
     |---|---|---|---|
     | persistence | 0.704 | - | 0.000 |
     | shipped issue-time inputs | 0.589 | -0.115 ± 0.013 (0 of 9) | 0.465 |
     | + yesterday's level | 0.707 | +0.003 ± 0.010 (6 of 9) | 0.173 |
     | on the inputs before 2026-12-09 (24 hours after the issue) | 0.631 | -0.073 ± 0.016 (0 of 9) | 0.596 |

   * **Consistency:** crms_phragmites_cover was retired with a model 1.1% ahead of its naive forecast, the rule read
     as written; issue 3 kept this task without the level as a first exception when the model was 0.073 behind; it
     is now 0.115 behind.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship as is (implemented until 2026-12-12) | issue-time inputs, no previous level; the exception of issue 3 written with these numbers as case rows | the source's task on inputs a forecaster holds; models are ranked on the change days that matter | every model loses to a copy of yesterday's level in 9 of 9 windows; an exception to a Must rule |
     | B | Score against persistence | yesterday's level as a scoring column (not a feature); the metric is macro-F1 on the change days, or a skill score over persistence | ranks models where persistence is uninformative; keeps the inputs | departs from the source's metric; the change days are 12-24% of rows, 1,800 to 3,800 a window; needs a scoring column |
     | C | Retire (implemented until 2026-12-12) | `No`, marker `Time-series (Forecasting)`, the folder removed | follows crms_phragmites_cover and the naive-forecast rule as written | loses the only avalanche task; the inputs are the hazard's drivers |

   * **Recommendation:** C: on inputs that exist at the issue, the task does not beat a copy of yesterday's level in
     any window, with or without that level, and crms_phragmites_cover was retired on a smaller gap; B if you want
     the change days kept as a task, at the price of a metric the source did not use. **Decision:** A, B or C?

   **Notes for the AI:** A: write the case rows (naive-forecast test: "a human decision taken from conditions, not a
   series", 0.589 against 0.704; previous outcome: the source left it out for the change days) in the task-probe and
   use-case knowledge files (main session). B: a scoring column `previous_level` (yesterday's level, missing on 7.2%
   of rows) and a metric of the definition's own on the change days, measured again. C: `suggestion` `No`, marker
   `Time-series (Forecasting)`, CC line, release the claim, remove the folder.

   [^p6-tp10]: **TP-10** (Must): a panel with one series per entity is a tabular task only when a model on the
     features clearly beats each entity's naive forecast on the shipped windows, measured by the declared metric;
     crms_phragmites_cover (Andrej, 2026-11-02): "TP-10 stays as written".

   **Andrej (2026-12-12, change):** Option C: Retire.

   **Resolved (2026-12-12, Andrej):** C. The record is `No` with the marker `Time-series (Forecasting)` (TP-10): on
   inputs that exist at the 17:00 issue, a tuned model scores macro-F1 0.589 where each station's level of the day
   before scores 0.704, behind in 9 of 9 windows, and with that level as a feature it only ties (+0.003 ± 0.010).
   `v2_path` is cleared and the definition moved unchanged to
   `datasets/_maintenance/_out_of_scope/_time_series_forecasting/slf_avalanche_danger_level/`; the CC line is in the
   comments. Issue 2 (B) stays recorded for a return of the task.

   **Resolved (2026-12-12, Andrej):** reopened by issue 7 and decided there (B): the retirement is undone and none of
   A to C stands as written. The task ships, as in A, but with yesterday's level as a feature and `log_loss` (issues 3
   A and 4 B), which pass the naive-forecast test: 0.464 against calibrated persistence 0.545 (-0.081 ± 0.007, 9 of 9
   windows); scoring against persistence (B) is not used. The record is `Yes` without the marker, `v2_path` points to
   `datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level/dataset.py` again, and issue 2's protocol line is in the
   definition.

7. **Add yesterday's level and score `log_loss` (reopen issues 3 and 4 together), so the task returns?**

   * **Problem:**
     - On the issue-time inputs with yesterday's level, a tuned LightGBM beats the calibrated copy of yesterday's level on log loss in 9 of 9 windows (-0.081 ± 0.007 with the level alone, up to -0.091 with more inputs; about 15% of its loss), while on macro-F1 it only ties (+0.007 ± 0.010), so the retirement holds only while issues 3 B and 4 A hold together[^s7-tp10].
     - Issue 4 kept `f1_macro` partly on the line "the naive-forecast test of issue 3 gives the same verdict under both metrics", which was measured on the inputs before 2026-12-09 and is false on the issue-time inputs of issue 1 C.
     - The source fixes no threshold or cost for macro-F1, and the forecaster reads the model's class probabilities, so the metric rules can be read either way here[^s7-met5][^s7-met6][^s7-met8].
   * **Reopens:** issue 3, settled by Andrej on 2026-12-09 as option B (the level not a feature); issue 4, settled by Andrej on 2026-12-09 as option A (`f1_macro`); and with them issue 6, settled by Andrej on 2026-12-12 as option C (retire).
   * **Background:**
     - The naive-forecast test judges the model by the task's declared metric, so the metric has to be settled on its own grounds before the test is read; choosing it so that the task passes would game the test.
     - For `f1_macro`: the source tuned and selected its models by macro-F1 (Sec. 4.1), and the bulletin publishes one level.
     - For `log_loss`: macro-F1 fixes no threshold or cost, and by issue 4's own background (2025 paper) the forecaster reads the model's class probabilities and the expected level; the hard level is the forecaster's output, not the model's.
     - The forecaster holds yesterday's bulletin at the 17:00 issue, and the naive-forecast rule allows the last observation the actor reads[^s7-tp10]. The source tried the level (RF1*) and left it out because the model then "too strongly favours persistency" and missed the changes (Sec. 6.4).
   * **Effect on the task:** with the level and `log_loss`, the task ranks models mostly on how well they calibrate the step from yesterday's level: accuracy rises slightly above persistence's, but change-day accuracy falls well below the model without the level (table under Experiments). Where the log-loss gain sits (change days or stable days) was not measured on the issue-time inputs.
   * **Experiments:** LightGBM, 4 configurations per window (31 or 127 leaves, with or without balanced class weights), early stopping on the last training winter, then a refit; the nine shipped windows; the 92% of test rows whose station has a row the day before. Difference = model minus persistence, ± standard error over the windows, windows ahead in brackets. Persistence for log loss is calibrated (the share of each level given yesterday's level, fitted on the training side). Recorded: issue 3, issue 6 and the assessment of 2026-12-09; second round: the devil's advocate.

     | Inputs | Macro-F1 vs persistence 0.704: recorded | second round | Log loss vs calibrated persistence 0.545: recorded | second round |
     |---|---|---|---|---|
     | issue-time inputs (shipped before retirement) | -0.115 ± 0.013 (0 of 9) | -0.117 ± 0.014 (0 of 9) | not measured | +0.129 (0 of 9) |
     | + yesterday's level | +0.003 ± 0.010 (6 of 9) | +0.000 ± 0.009 (5 of 9); +0.007 ± 0.010 (5 of 9) with a tuned decision rule | not measured | -0.081 ± 0.007 (9 of 9) |
     | + level + trailing summaries (change from D-2 to D-1, run length) | not run | +0.003 ± 0.010 (5 of 9) | not run | -0.083 ± 0.007 (9 of 9) |
     | + level + weather change since the last bulletin | not run | +0.002 ± 0.011 (5 of 9); all rows +0.010 ± 0.008 (6 of 9) | not run | -0.091 ± 0.006 (9 of 9) |
     | inputs before 2026-12-09 + level (issue 3) | +0.045 ± 0.011 (9 of 9) | not re-run | -0.162 ± 0.013 (9 of 9) | not re-run |

     Accuracy and change days (devil's advocate, the same rows):

     | Model | Accuracy | Change-day accuracy |
     |---|---|---|
     | persistence | 0.822 | 0.000 |
     | issue-time inputs | 0.693 | 0.47 |
     | + yesterday's level, picked for log loss | 0.833 (ahead in 8 of 9) | 0.16 to 0.19 |

     The source's RF1* (the level plus the inputs of the coming 24 hours) reached 0.82 accuracy (NHESS 22:2031, Sect. 5.6, Table 3b), in line with persistence here.
   * **Consistency:** rain_in_australia kept the previous day's rain and passed with the full model ahead in 9 of 9 windows; ashrae_great_energy_predictor_iii was kept at about 8% ahead of its naive forecast, smaller than the 15% here; crms_phragmites_cover was retired at 1.1% ahead (0.9 standard errors), which matches the macro-F1 tie here. covertype gave up a deliberate hard-label accuracy for `log_loss`[^s7-cov]; open_soil_spectral_library kept the criterion its source tuned by.
   * **Panel:** the devil's advocate recommends staying retired (the source's deliberate criterion, and the level-plus-`log_loss` task does worst on the change days a forecaster needs); in the first round the critic and the domain practitioner took `log_loss` and the advocate `f1_macro`, which the first mediator called a weighing; the second-round mediator recommends returning the task, narrowly, and calls the choice a weighing either curator could make.
   * **Reflection:** evidence went stale: the cross-issue fact (the naive-forecast verdict under both metrics) was measured before issue 1 C moved the inputs and never measured again, and issue 6 then offered no option that combined 3 A with 4 B; the first mediator's lines that the test fails, and gives the same verdict, under both metrics date from those inputs too. A rule gap sits behind it: the naive-forecast rule says "by the declared metric" but not what to do while the metric is still open (report the test under each candidate metric, and decide the metric on its own grounds first).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Stay retired (implemented until 2026-12-12) | issues 3 B, 4 A, 6 C stand; issue 4's evidence corrected in the record | the source's metric and feature set; no model clearly beats persistence on them | the verdict rests on a metric choice whose stated tie-breaker was wrong; loses the only avalanche task |
     | B | Return the task: yesterday's level as a feature, `log_loss` as a fallback naming macro-F1 as the source's (implemented) | yesterday's level added as an input; scored by log loss, with macro-F1 named as the source's criterion; the task ships again | the forecaster reads probabilities and the source fixes no threshold or cost; the level is an observation the rule allows; ahead in 9 of 9 windows by about 12 standard errors, a larger margin than ashrae_great_energy_predictor_iii's | departs from the source twice (metric and feature set); the source left the level out for favouring persistence (Sec. 6.4); change-day accuracy only 0.16 to 0.19 |
     | C | Yesterday's level as a feature, keep `f1_macro` | the level added, the source's metric kept | the source's metric | ties persistence (+0.007 ± 0.010), so the naive-forecast test still fails: the same verdict as A |

     Effort for B: the definition moves back into the working copy, a rebuild, `dataset check`, the probes and the naive-forecast test again on the shipped build.

   * **Recommendation:** B, narrowly: the source fixes no threshold or cost and the model's reader uses probabilities, so the metric rules point to `log_loss`, and with it the level the rule explicitly allows passes clearly and in every window, as rain_in_australia did; before shipping, measure where the log-loss gain sits (change days against stable days) and write issue 2's protocol line back into the definition. A if you weigh the source's deliberate criterion and its rejection of the level higher. **Decision:** A, B or C?

   **Notes for the AI:** B is a task change and goes into its own commit: move the definition from `datasets/_maintenance/_out_of_scope/_time_series_forecasting/slf_avalanche_danger_level/` back to `datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level/`, set `v2_path`, `suggestion` `Yes`, remove the marker `Time-series (Forecasting)`; add `previous_level` as issue 3's notes describe (an ordered category, missing where the station has no row the day before); `metric = Metric.fallback("log_loss", ...)` with the reason (no threshold or cost from the source, the forecaster reads probabilities) and macro-F1 named as the source's criterion; write issue 2's protocol line back into the notes; rewrite the persistence bullet, `task_summary` and the metric text; run `dataset check`, the leak, task and dtype probes, and the naive-forecast test on the shipped build, with the log-loss difference split by change days and stable days; CC line. A: no definition change; a CC line that issue 4's "same verdict under both metrics" held only for the inputs before 2026-12-09 and that `f1_macro` stays on the source's-criterion ground alone. C: no definition change (the task fails the naive-forecast test as in A); CC line with the tie (+0.007 ± 0.010).

   [^s7-tp10]: **TP-10** (Must): a panel with one series per entity is a tabular task only when (1) a model on the
     features clearly beats each entity's naive forecast on the shipped windows, measured by the task's declared
     metric, and (2) no feature is a lag of the target, apart from its last observation when it is known at the
     prediction point and the actor reads it (amended 2026-10-26, Lennart, rain_in_australia).
   [^s7-met5]: **MET-5** (Should): a paper's metric is the source's when it is one deliberate choice: the paper names
     it as the criterion it ranks, tunes or selects models by.
   [^s7-met6]: **MET-6** (Should): a threshold metric is declared from a paper only when the source fixes the decision
     (the threshold, the k, or the cost matrix) and the task acts on hard decisions at that point.
   [^s7-met8]: **MET-8** (Should): for the same goal, prefer the probabilities: when no threshold metric is fixed,
     score multiclass classification by `log_loss`.
   [^s7-cov]: covertype: `log_loss` taken over the source's hard-label accuracy (Lennart, 2026-10-21).

   **Andrej (2026-12-12, change):** Option B: Return the task: yesterday's level as a feature, log_loss as a fallback naming macro-F1 as the source's.

   **Resolved (2026-12-12, Andrej):** B. The definition is back in the working copy
   (`datasets/_dev/tabarena-v0pt2/slf_avalanche_danger_level/`), the record `Yes` with `v2_path` set and without the
   marker. `previous_level` is a feature (issue 3 A); `metric = Metric.fallback(...)` scores `log_loss`, its reason
   naming macro-F1 as the source's criterion (issue 4 B); issue 2's protocol line and the rewritten persistence
   bullet, `task_summary` and metric text are in the definition; issue 6's retirement is undone. dataset check: 292,837
   rows, 69 features, 9 windows, 0 errors. Naive-forecast test on this build (LightGBM, 4 configurations per window
   picked by log loss on the last training winter):

   | Rows (nine windows) | Model with `previous_level` | Calibrated persistence | Difference (windows ahead) | Model without the level |
   |---|---|---|---|---|
   | all test rows | 0.520 | 0.594 | -0.073 ± 0.007 (9 of 9) | 0.716 |
   | with a previous level (92%) | 0.464 | 0.545 | -0.081 ± 0.007 (9 of 9) | 0.673 |
   | change days (11.8-23.9% of those) | 1.779 | 2.228 | -0.449 ± 0.019 (9 of 9) | 1.163 |
   | stable days | 0.180 | 0.182 | -0.001 ± 0.004 (5 of 9) | 0.565 |

   The gain sits on the change days; on stable days the model ties persistence. Its most likely level is right on
   16.0% of the change days (46.9% without the level), and its macro-F1 is 0.687 against persistence's 0.704. Task
   probe (log loss): dummy 1.202, `previous_level` alone 0.605, linear 0.537; leak probe: all features ROC AUC 0.909,
   0.862 without `previous_level`; dtype probe: 0 of 68 columns flagged.

**Review panel:** ship after text fixes (third-round mediator, 2026-12-13). Third round: every decision stands and no
issue is raised; the shipped model also beats the best forecast built from the station's own level series (-0.079 ±
0.008, 9 of 9 windows), and a feature counting the days since the station's previous row (which separates the causes
of a missing previous level) gains nothing (+0.0001 ± 0.0007 log loss, ahead in 3 of 9 windows); the rest are text
fixes. Second round (mediator, 2026-12-12): return the task with yesterday's level and `log_loss`, narrowly; issues 1,
2, 5 and the horizon stand, and so does the choice not to score against persistence (issue 6 B: a skill score over
persistence ranks models as macro-F1 does, and change-day scoring picks test rows by the label); issues 3 and 4 reopen
together and the retirement follows them (issue 7); the devil's advocate would stay retired. First round: ship after
changes (mediator). Claim audit: 33 claims, 27 hold, 3 in part (reworded), 1 refuted
(reworded), 2 untested. Blind review: would include with changes; main concerns the nowcast timing and the row
filtering. Task gamer: the date's station make-up gains +0.060 (issue 2). Agreed: the label, the split, D_forecast, the
kept rows, the merge of level 5. Disputed: the prediction point (issue 1), the station cut (issue 2), the previous level
(issue 3), the metric (issue 4).

<details><summary>Mediator</summary>

**Mediator: slf_avalanche_danger_level (2026-11-27)**

Tier: full (7 evidence agents, advocate, critic, one rebuttal each). I ran both decisive experiments that the two sides
asked for, on the shipped 9 winter windows.

**Judgment record**

**Verdict: ship after changes. Two Must-level decisions are open for the curator (issues 1 and 2).**

- **Validity.** USE-1 and USE-5 hold: the label is the published level, which is the decision itself. SPLIT-12..15 hold
  (agreed by every agent). USE-3 / LEAK-10 (timing) holds only if the curator accepts perfect prognosis as a new case
  (issue 2). LEAK-10 (row make-up) is fixed by a station cut at 2200 m (issue 3).
- **Scope and value.** TP-10 leg 1 **fails** without `previous_level` and **passes** with it, on both candidate metrics
  (issue 1). USE-10 (Must) also asks for the column. On the ranking of the rules, adding the column wins. Leaving it
  out needs an exception to two Musts that only the curator can record.
- **Metric.** MET-5 against MET-6/MET-8 is a weighing call (issue 4). It does not change the scope result.
- **Procedure.** The licence cannot be verified (issue 5).

**Decisive experiment 1: the TP-10 paired test**

- **Setup.** LightGBM tuned per window. Grid: 2 leaf counts x 2 `min_child_samples` x class weight none or balanced.
  Early stopping on the last training winter, then a refit on the full train side. A separate configuration was chosen
  for macro-F1 and for log loss.
- **Features.** The shipped features with `datum` replaced by day-of-season (the honest choice the task gamer found;
  raw `datum` costs 0.06).
- **`previous_level`.** The station's published level on `datum` - 1. It is missing when that station-day has no row.
- **Rows.** Every score is on the same rows: the 92% of test rows that have a previous level (11,813 to 16,201 per
  winter).
- **Persistence.** For macro-F1, the label is yesterday's level. For log loss it is calibrated: P(level | yesterday's
  level), fitted on the training side.

Mean of 9 winters. The difference is model minus persistence, with SE over winters.

| Model | macro-F1 | diff, winters ahead | log loss | diff (lower is better), winters ahead | accuracy | accuracy on change days |
|---|---|---|---|---|---|---|
| Persistence | 0.704 | - | 0.545 (calibrated) | - | 0.822 | 0.000 |
| Tuned LightGBM, shipped features | 0.631 | -0.073 ± 0.016, **0 of 9** | 0.618 | +0.073 ± 0.023 worse, **2 of 9** | 0.718 | **0.596** |
| Tuned LightGBM + `previous_level` | 0.748 | **+0.045 ± 0.011, 9 of 9** (min +0.002) | 0.382 | **-0.162 ± 0.013, 9 of 9** | 0.850 | 0.321-0.332 |

- Change days (yesterday's level differs from today's) are 11.8% to 23.9% of paired rows per winter.
- On change days alone the log loss is 0.88 for the shipped model, 1.41 for the model with the level and 2.23 for
  persistence.
- Tuning lifts the shipped model from 0.595 to 0.631 but leaves it 0.07 behind persistence. The ashrae-style "try a
  stronger model" condition is now met.
- With the level added, the model's change-day accuracy halves (0.596 to 0.33, lower in all 9 winters). This
  reproduces the source's RF1* finding.
- Tuning for macro-F1 picked balanced class weights in **9 of 9** winters. That choice adds +0.028 macro-F1 over the
  log-loss-selected model, and the log loss is no better.

**What this settles:**

- On the shipped features, leg 1 fails on both metrics, so "the metric decides scope" (critic) is moot.
- Adding `previous_level` passes leg 1 clearly on both: 9 of 9 winters, 4 SE on macro-F1 and 12 SE on log loss. The
  gain is far beyond crms_phragmites_cover's 1.1%.
- Not tested: TabPFN (no GPU run here) and the D-1 inputs with the level, tuned. Untuned, the practitioner measured
  0.672 against persistence 0.704, behind in 0 of 9 winters.

**Decisive experiment 2: does a fixed high station set remove the row make-up leak?**

- **Exploit.** The task gamer's exact features (the make-up run) and its untuned LightGBM, with the composition
  features recomputed inside each subset and the shipped splits restricted to the subset's rows.
- **Gain A.** The date's make-up plus the presence matrix, on top of the honest model.
- **Gain B.** The make-up with no weather, against station + elevation + day-of-season.
- **Noise.** A random column: per split -0.02 to +0.03, mean within ±0.003.

| Stations | Rows kept | Stations | Median presence (p10) | Min. 4-High test rows | Honest macro-F1 | Gain A (splits > 0) | Gain B (splits > 0) |
|---|---|---|---|---|---|---|---|
| all (shipped) | 292,837 (100%) | 130 | 86% (45%) | 140 | 0.598 | **+0.060 ± 0.008 (9/9)**, +0.023..+0.087 | +0.124 ± 0.014 (9/9) |
| >= 2200 m | 232,189 (79%) | 93 | 91% (74%) | 131 | 0.565 | -0.013 ± 0.016 (4/9), -0.094..+0.049 | +0.028 ± 0.017 (6/9), -0.043..+0.121 |
| >= 2500 m | 105,752 (36%) | 40 | 98% (91%) | 33 | 0.530 | -0.039 ± 0.018 (3/9) | +0.001 ± 0.019 (3/9) |

**What this settles:**

- The gamer's +0.061 is confirmed on the shipped rows.
- At 2200 m the exploit no longer pays on top of the weather. Gain A is negative on average and the per-split range
  straddles zero.
- A residual remains in the no-weather test at 2200 m: +0.028, 1.7 SE, one split +0.12. It is weak, not zero.
- At 2500 m the exploit is gone, but 64% of the rows go with it and the smallest test window keeps 33 4-High rows. With
  33 rows, that class's F1, a quarter of the macro-F1 score, is noisy (MET-2).
- Persistence still beats the honest model on both subsets (0 of 9 winters), so a cut does not change issue 1.

**Changes to make now (no decision needed)**

All are in `dataset.py`, `curation_comments`, unless noted. Every one is agreed by both sides, or uncontested and
backed by a test.

1. **COSMO-1 sentence (prediction-point bullet).** Replace "in operation drove the same model with COSMO-1 weather
   forecasts (Sec. 6.5)" with "in operation ran it both as a nowcast on measured data and as a 24 h forecast driven by
   COSMO-1 (Sec. 6.5)". Cite the nowcast quote to Sec. 1, not Sec. 4. (Claim audit, claim 10; PROV-6.)
2. **D_tidy bullet.** Replace "with identical features" with "with identical weather and snowpack columns; D_forecast
   rounds `elevation_station` to 100 m (exact in D_tidy), `elevation_th` differs on 74% of matched rows, and D_tidy has
   5 more columns". (Claim 11, refuted; PROV-6.)
3. **Missing-values bullet.** Add: "the weak-layer block (`pwl_*` flags and indices, `Pen_depth`, `min_ccl_pen`) is
   missing for 31 stations all of 2018/19 (28% of rows) and 13 in 2019/20 (11%), at most 2.5% before; missingness
   does not track the label (AUC 0.50)". (Column audit, problem 2; minimal preprocessing.)
4. **`elevation_th` bullet.** Add what the row filter does, whatever issue 3 decides:
   - stations at or below 1900 m have a row on 39% of a winter's bulletin days, above 2500 m on 94%;
   - Low is 55.4% against 19.9% of their rows;
   - a participant who reads each date's station make-up gains +0.060 macro-F1 (9 of 9 windows).

   Its label is "Potential leak, kept on purpose:" if all rows stay, or the reason for the cut if issue 3 takes it.
   (LEAK-10; both sides: "saying nothing is not an option".)
5. **New bullet on persistence.** Add the result of experiment 1: the persistence scores, the change-day share and
   accuracies, and the RF1* quote (Sec. 6.4). It is needed whichever way issue 1 goes. (TP-10; both sides.)
6. **New bullet for participants on `datum`.** "`datum` as an absolute day count costs a tree model about 0.06
   macro-F1 against day-of-season; it stays a feature because the date is known at the prediction point." (Task gamer,
   flaw A; both sides: note only.)
7. **Sentinels (one line, optional).** `Sclass2` = -1 ("no class") is averaged into the daily mean. `DW` = 0 with
   `VW` ≈ 1 on 6,814 rows looks like a fill for missing wind. Both are kept as published. (Column audit 3b, 3c;
   uncontested.)
8. **Not "pass".** The builder's checklist marks scope and circular features "pass", but both are open (issues 1 and
   3). Nothing in the record states them as passed, so no record edit is needed. The Review block must not repeat
   them as passed.

**Issues for the curator, ranked**

**1. Add `previous_level`? (Scope: TP-10 leg 1 and USE-10, Must; against the source's design, Should)**

- **Problem.** Each station's naive forecast beats a tuned model on the shipped features, on both macro-F1 and log loss.
- **Effect.** The benchmark would rank models on a task that a copy of yesterday's level beats.
- **Advocate's best evidence.**
  - The target is a human decision taken from conditions, not a series.
  - The source rejected the level as a feature (RF1*: "failed to predict the situations of increasing or decreasing
    avalanche hazard").
  - With the level added, change-day accuracy falls from 0.596 to 0.33.
- **Critic's best evidence.**
  - USE-10 is a Must: the forecaster reads yesterday's bulletin at 17:00.
  - tunisian_fraud_detection_challenge and rain_in_australia added or kept the previous outcome.
  - crms_phragmites_cover was retired under TP-10 "as written" with a model 1.1% *ahead*. Here the tuned model is 0.073
    *behind*, in 0 of 9 winters.
- **Rule outcome.**
  - Two Musts point the same way, and the advocate's counter is a Should (the source's aim). USE-1 does not reject the
    column: the actor named in the use case (the forecaster) holds it.
  - With the level added, the task passes leg 1 clearly: +0.045 macro-F1 and -0.162 log loss, 9 of 9 winters.
  - Mediator: **add it**, and put the change-day numbers in the notes (change 5). This is a task change, so it goes in
    its own commit or PR.
- **Options.**
  - (a) Add `previous_level`: recommended.
  - (b) Keep without it, and record "a human decision from conditions, not a series" as a TP-10 / USE-10 case row. This
    would be the first such exception.
  - (c) Retire (`Time-series (Forecasting)`), as crms_phragmites_cover was.

**2. Accept perfect prognosis for the validity-window weather? (USE-3 / LEAK-10, Must; new case)**

Both sides now ask for the same thing:

- state the prediction point as 17:00;
- treat the measured weather of the window as standing for the COSMO-1 forecast;
- quantify the gap in `fit_reason`: 70% forecast-mode agreement, 85-86% agreement between the two modes (2025
  paper);
- drop the "window's end" wording (glioma_grading).

Evidence:

- The look-ahead buys little: shifting to D-1 costs 0.045 (paired). Tomorrow's weather adds +0.001 and the next two
  days +0.004 (task gamer).
- If the curator refuses, the fallback is the D-1 shift (rain_in_australia). D-1 + the level scored 0.672 against
  0.704 (untuned, 0 of 9 winters), so the fallback likely ends in retirement under issue 1.

Decision: accept perfect prognosis as a case row, or shift to D-1.

**3. Fix the row make-up leak with a station cut? (LEAK-10, Must; remedy ladder)**

- Experiment 2: a cut at 2200 m removes the exploit on top of the weather. Gain A is -0.013 (4 of 9 splits); a weak
  no-weather residual of +0.028 ± 0.017 remains.
- The cut keeps 79% of the rows, 93 stations and at least 131 4-High test rows. The honest score falls from 0.598 to
  0.565, partly because it drops the low stations' easy Low days.
- A cut at 2500 m removes the exploit fully, but keeps only 36% of the rows and 33 4-High test rows.
- The ladder puts fixing the definition before a note. Mediator: **cut at 2200 m**, with the residual stated.
- The alternative is to keep all rows with change 4 as a kept-on-purpose note (+0.060). This is a task change, so it
  gets its own commit or PR.

**4. Metric: `f1_macro` or `log_loss`? (MET-5 against MET-6 / MET-8, Should against Should: a weighing call)**

- **For `f1_macro`.** It is the source's tuning and selection criterion (Sec. 4.1), and it gives the rare 4-High class
  a quarter of the score.
- **For `log_loss`.**
  - Tuning for macro-F1 chose balanced weights in 9 of 9 winters, for +0.028 macro-F1 with no better log loss, so
    method gaps partly measure 4-High thresholding.
  - 15.8% of our 4-High rows are rows the source filtered out.
  - Forecasters read the probabilities. covertype went to `log_loss`.
- The TP-10 verdict is the same under both metrics, so this choice is independent of issue 1.

**5. Licence (PROV-10, procedure)**

EnviDat gives `wsl-data` with `isopen: false`, and the policy page is a 404. Ask SLF or EnviDat before any build. Both
sides agree.

**Agreed facts**

- The label is the published bulletin level, the actor's decision (USE-5).
- Nine one-winter windows; every cut falls in the empty summer (SPLIT-12..15).
- D_forecast is the right file over D_tidy. Level 5 is merged into 4 as the source did. `elevation_th` is dropped
  (LEAK-10).
- Rows the source dropped for missing values or low snow stay (minimal preprocessing).
- No copies, no format or missing-value leak. Future rows of the test window add nothing (+0.001).
- The dataset is not trivial: dummy 0.134, best single feature 0.434, tuned model 0.631.
- The station make-up leak is real: +0.060, 9 of 9.
- The licence is unverified.

**Exploits of the task gamer, mapped**

| Exploit | Rule | Known? | Measured |
|---|---|---|---|
| Date station make-up / presence matrix | LEAK-10 (pre-selection by a part of the label) | new: no note in the definition | +0.060 (all), -0.013 (>= 2200 m), -0.039 (>= 2500 m) |
| Raw `datum` hurts trees | not a leak; CLEAN note | new | -0.062 for the shipped choice (change 6) |
| Same-day cross-station means | signal, not a leak | - | +0.044, partly contaminated by the make-up |
| Future weather, rank, gaps, row order | nothing found | - | at most +0.004 |

**Consistency with precedent**

- **Issue 1.** Following crms_phragmites_cover (TP-10 as written) and tunisian / rain_in_australia (previous outcome
  as a feature) leads to (a). Option (b) departs from all three; the fact offered to set it apart is the human-decision
  label, which no record has accepted.
- **Issue 2.** This departs from rain_in_australia (D-1). The fact that sets it apart is the source's operational
  forecast-mode run, measured as about equal to nowcast mode. It would be a new case row.
- **Issue 3.** No precedent for a station cut. Fixing before a note follows the remedy ladder.
- **Issue 4.** `f1_macro` departs from covertype, with the fact that sets it apart: a tuning criterion, not a reported
  habit (as open_soil_spectral_library). It would be the first v0.2 `f1_macro`.

</details>

<details><summary>Claim audit</summary>

**Claim audit: slf_avalanche_danger_level (2026-11-27)**

I ran my own tests on the raw `data_rf1_forecast.csv` and `data_rf2_tidy.csv`, scored dummy predictions with the shipped `score.py` on all 9 splits, and read the NHESS paper and the EnviDat API. I did not rely on the builder's own probe numbers.

**Verdict:** 33 claims. 27 hold, 3 hold only in part (wording to fix), 1 is refuted and 2 are untested. Nothing I refuted is a validity problem. The open questions are the ones the builder already raised (nowcast timing, persistence, metric, D_tidy, filtered rows). I add one number to them: the 969 low-snow 4-High rows that the source removed make up 15.8% of the class that macro-F1 weights at 25%.

**Table**

| # | Claim (short) | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1-4 | Question, row, predicted label: the bulletin's dry-snow level per station-day | task_summary | Paper Sec. 2.2, 3.1.1; raw file | holds | 292,837 rows, 130 station codes; target 1-5 | USE-5 |
| 2 | The source ran it as decision support in real time in 2020/21 | task_summary | Paper Sec. 6.5, 6.6 | holds | "both RF models were tested in an operational setting providing a nowcast"; "decision support tools" | USE-1 |
| 5, 8, 10 | Weather is the 18:00-18:00 window after the 17:00 issue; profile read at 12:00; label is the 08:00 update where one exists; the source calls it a nowcast | task_summary, comments | Paper Sec. 1, 2.2, 3.1.1, 3.2.1, 3.2.2, Fig. 4; `forecast_initial_date` against `datum` | holds | `forecast_initial_date` = `datum` 17:00 and `forecast_end_date` = +1 day on 100% of rows. Quotes match. The 08:00 update exists only "since 2013" (Sec. 2.2). The nowcast phrase is in Sec. 1, not Sec. 4 as cited | USE-3 |
| 10 | "In operation drove the same model with COSMO-1 weather forecasts" | comments | Paper Sec. 6.5, 6.2 | partly | The operational test ran both chains: a nowcast from AWS measurements and a 24 h forecast whose snow cover simulations are "driven with ... COSMO-1". The comment reads as if COSMO-1 was the only input. Sec. 6.2: "The RF models, however, were trained using 'nowcast' data" | USE-8 |
| 3, 31 | 130 IMIS stations; record: "about 120 snow stations" | task_summary, record | Raw file; paper Sec. 2.1 | holds (record loose) | 130 codes in the file. The paper gives 124 snow stations in 2020. The record's "about 120" is the paper's count, not the file's | - |
| 6, 21, 24 | Nine one-winter windows 2011/12-2019/20, expanding train side, test sizes 12,902-17,447 | task_summary, splits_comment | `score.py` splits | holds | test 12,902 / 14,074 / 16,155 / 15,601 / 15,820 / 16,685 / 13,908 / 17,155 / 17,447. Every train side ends before its test winter (e.g. train max 2019-05-20, test from 2019-11-11) | SPLIT-12..15 |
| 7 | Changes: missing-value rows kept, per-winter test, 5 merged into 4 | task_summary | Code + raw | holds | `_clean` removes 0 rows; `DANGER_LEVELS` maps 5 to "4 High" | - |
| 9 | 292,837 station-days, 1997/98-2019/20 | comments | Raw | holds | `datum` 1997-11-11 to 2020-05-04 | - |
| 11 | D_tidy: 29,296 rows from 2001/02 to 2019/20; 28,625 match a D_forecast station-day "with identical features" | comments | Merged on station and `datum`, compared column by column | **refuted (in part)** | The row and match counts hold, and 69 of 71 shared columns agree on every row. `elevation_station` does not: it agrees on only 6.8% of matched rows. D_forecast rounds it to 100 m on 100% of rows, while D_tidy holds the exact elevation (differences of -50 to +50 m). `elevation_th` also differs on 74% (a relabelled band). D_tidy has 5 more columns (`Qg_mean`, `TS3_mean`, `TS4_mean`, `mAlbedo_mean`, `MS_Soil_Runoff_mean`). Labels agree on 94.9% | PROV-6 |
| 12 | Level 5: 226 rows, 28 in 2018/19 and none in 2019/20; shares 21.1 / 41.2 / 35.7 / 2.1%; merge quote (Sec. 3.1.1) | comments | Counts | holds | Level 5 by winter: 1998/99 128, 2017/18 59, 2018/19 28, 2019/20 0. Shares after the merge 21.08 / 41.17 / 35.66 / 2.10. The quote is verbatim | CLEAN-25 |
| 13 | `elevation_th` is missing on 11.5%, "normally the case at 1-Low"; no station below it | comments | Counts | holds | 11.51% missing, of which 32,539 rows are 1 Low and 1,153 are other levels; 0 rows have the station below the threshold | LEAK-10 |
| 14 | `warnreg` is one map version per period of winters, 21 only in 2019/20; `sector_id` has up to 3 ids per station; the date columns are bookkeeping | comments | Per-winter crosstab | holds | Every winter has one `warnreg` (15: 1997-2004, 16: 2005-2010, 17: 2011, 18: 2012, 19: 2013-2016, 20: 2017-2018, 21: 2019). Stations by number of sector ids: 101 have 1, 28 have 2, 1 has 3 | LEAK-10 |
| 15 | `zS5` constant; `zS4` = `zSs` | comments | Raw | holds | 1 unique value; equal on 100% of rows | CLEAN-9 |
| 16 | 234,730 complete rows; 969 4-High rows with <30 cm; the paper's 256,398 matches neither | comments | Raw; paper Sec. 3.1.2, 3.2.1, 3.3 | holds | 234,730 complete over the features (211,772 if `elevation_th` is counted); 969 rows have level >= 4 with `HN72_24` or `HS_meas` < 30. The paper gives 256,398 after filtering and 500,545 before. TS0/TS1/TS2 missing 8.8 / 9.9 / 10.4% | - |
| 17 | Snowpack columns simulated by SNOWPACK; rows and label real | comments | Paper Sec. 3.2.2 | holds | Profiles are extracted from SNOWPACK simulations at 12:00 | SEL-16 |
| 18 | The three weak-layer flags hold 0/1 only | comments | Raw | holds | {0, 1} plus NaN | CLEAN-14 |
| 19 | No duplicate station-days, no identical feature rows | comments | Raw | holds | 0 and 0, also with `datum` and `station_code` left out | LEAK-16 |
| 20 | 206,875 region-days, each with a single level; 1.4 stations per region-day | comments | Grouped by `sector_id` and `datum` (also with `warnreg`) | holds | 206,875 region-days, 0 with more than one level, 1.4155 stations each | LEAK-17 |
| 22 | Source tested on 2018/19 and 2019/20 after 21 winters; tuning on blocks of consecutive winters | splits_comment | Paper Sec. 3.4, 4.1 | holds / blocks untested | The test winters and the 21 training winters are confirmed. The page text I read did not show the "blocks of consecutive winters" detail | SPLIT-3 |
| 23 | Oldest window trains on 52.3%; adding 2010/11 would drop it to 47.6% | splits_comment | Row shares | holds | 0.523 and 0.476 | SPLIT-14 |
| 25 | No gap; no rows in summer | splits_comment | Months present | holds | Rows fall only in Oct-May (Oct 234 rows, May 7,446) | SPLIT-10 |
| 26 | Leaf `L-ORDER.windows` | splits_comment | Shared calendar, stations recur | holds | Unseen stations per test winter: 0-6.4% | SPLIT-12 |
| 27 | Warning: the first window spans 176 days | warning | Spans per window | holds | 2019/20 spans 176 days; the others span 152-203 days (2018/19 starts 30 Oct) | - |
| 28 | Metric `f1_macro` is the source's: CV maximized macro-F1 (Sec. 4.1), reported on the test winters (Sec. 5.1) | metric | Paper | holds | "we used cross-validation maximizing the macro-F1 score". Table 1 reports accuracy, macro-F1 and per-class scores (RF 1 on D_forecast: accuracy 0.74, macro-F1 0.70) | MET-5 |
| 28 | Computable on every fold (MET-2) | metric | Shipped `score.py` on all 9 splits | holds | Every fold has all 4 classes; the smallest 4-High count is 140 (2016/17), the largest 755. Majority-class macro-F1 is 0.118-0.174 and prior-random 0.234-0.249. No scoring columns needed | MET-2 |
| 28 | Means the same as on the source's task (same classes and balance) | metric | Class balance against the source's filter | holds in part | Same 4 classes. But the 969 low-snow 4-High rows the source removed are 15.8% of our 4-High class (6,137), and macro-F1 gives that class 25% of the score. So the score on 4-High is not the paper's. This number belongs with issue 5 | MET-2 |
| 29 | Ordinal target; the metric ignores the order | metric | `task.json`, container dtype | holds | Categories are in level order | MET-10 |
| 30 | Screening sizes and the 76% agreement | record | Paper | holds; feature counts untested | 256,398 / 500,545 / 25,541 confirmed. "76 %" is in the abstract; Sec. 5.2 gives 75% (N=5,099). "47 features ... 30 selected" not checked | - |
| 32 | `collection_period` Nov 1997 - May 2020; Panel Data, Entities: Recur | record | Raw | holds | Dates 1997-11-11 to 2020-05-04; stations recur across up to 23 winters | - |
| 33 | Licence "WSL Data Policy" | record | EnviDat API; policy URL | untested | `license_id` is `wsl-data` and `isopen` is false. The policy URL redirects to a 404, and a web search found no terms text | PROV-10 |
| - | Not written down: the weather rows are consecutive daily windows aligned with `datum` | implied | `HN72_24` against the sum of `HN24` over rows d, d-1, d-2 of the same station | holds | Correlation 0.99999, median absolute difference 0 | USE-3 |

**Refuted and untested, ranked**

1. **Licence untested (claim 33, P5 procedure, PROV-10).** The policy text could not be reached, and EnviDat marks the record `isopen: false`. **What it changes:** redistribution in the benchmark is not confirmed. **Mildest remedy:** keep "cannot verify" and ask SLF or EnviDat for the policy text before shipping.
2. **D_tidy "identical features" refuted (claim 11, PROV-6).** The weather and snowpack columns are identical, but `elevation_station` is rounded to 100 m in D_forecast (exact in D_tidy), and `elevation_th` differs. **What it changes:** nothing in the shipped task. The comment needs one more fact for issue 4 (D_tidy is not a column-for-column copy) and for the column auditor (the shipped elevation is rounded). **Remedy:** reword to "identical weather and snowpack columns; D_forecast rounds the station elevation to 100 m".
3. **COSMO-1 wording (claim 10, partly holds).** The operational test produced both a nowcast from measurements and a COSMO-1-driven forecast. **Remedy:** "in operation ran it both as a nowcast on measured data and on COSMO-1 forecasts (Sec. 6.5)". Also cite the nowcast quote to Sec. 1, not Sec. 4.
4. **Metric balance (claim 28, part).** The 969 rows the source filtered out are 15.8% of the 4-High class, which carries a quarter of macro-F1. This adds a number to issue 5 rather than raising a new issue.
5. **Untested details:** "tuning on blocks of consecutive winters" (claim 22) and "47 features, 30 selected" (claim 30). Neither affects a decision.

**Verifier check of the builder's checklist (items marked pass)**

Most passes cite a measurement, and I reproduced those that rest on counts: copies, region-days, spans, target by winter and dtypes. Three passes have thin or no evidence:

- **P5 "Damage and repair: pass, file read as published."** This is not a test. Comparing with D_tidy shows that `elevation_station` in D_forecast is rounded to 100 m. It is probably deliberate, to compare with the 100 m elevation bands, so it is not damage, but the pass had no evidence behind it. It should cite this comparison.
- **P2 "Scope: pass ... (persistence question in issue 2)."** The pass depends on an open issue. TP-10, which reads a forecasting-like panel as in when a model beats each entity's naive forecast, is not met by the untuned models (persistence 0.66-0.75 against 0.53-0.62). It should be "concern, see issue 2" until that issue is settled.
- **P4 "Irreversible / all-row leakage: pass ... SNOWPACK runs per station."** The per-station claim holds, but the builder also says the date of the SNOWPACK re-run is unknown (`Features: Revised Later` left open). It should be "pass with cannot-verify on the re-run date".

The licence is correctly marked cannot-verify. "Notes match the code" holds: every drop and the merge in `_clean` has its bullet, and I found no undocumented change.

</details>

<details><summary>Column audit</summary>

**Column audit: slf_avalanche_danger_level (2026-11-27)**

**Verdict:** no feature carries the forecaster's judgement, apart from `elevation_th`, which is already dropped. The timing gap (inputs measured after the 17:00 issue) is the builder's issue 1 and covers every weather and profile column in the same way. There are three new findings. (1) Which rows exist depends on the bulletin's elevation band. (2) The weak-layer block is 11-28% missing in the two newest test winters, against about 2% before. (3) Several columns contain source fill values (sentinels): the "no weak layer" maximum, `Sclass2` = -1 averaged over the day, and `DW` = 0 with `VW` = 1. None of these is a leak that needs a drop.

Codebook: NHESS 22:2031 Tables C1/C2 (XLSX on the article page), which give each feature's name, description and whether it is measured, modelled, extracted or profile-based. Sect. 3.2: weather is the "24 h averages ... from 18:00 LT of a given day to the following day at 18:00 LT"; the profile is taken at 12:00 within that window; SNOWPACK is driven by the station measurements, and MeteoIO fills gaps "by temporal or spatial interpolation". The fill rule for "no weak layer": "we assigned the respective maximum value of ccl, Sn38, Sk38, and the SSI observed within the entire data set".

Files: the EnviDat API lists 2 resources, `data_rf1_forecast.csv` (read) and `data_rf2_tidy.csv` (left out, with the reason given in the notes). No file is missing.

All checks on the raw file, all 292,837 rows.

**Columns**

Timing codes. **W**: a 24 h mean or sum over 18:00 d to 18:00 d+1, all of it after the 17:00 issue. Known at the end of the window, which is the declared prediction point, so it passes the nowcast test and fails at the time of issue (builder issue 1). **W+**: a 3- or 7-day sum that ends with the W window, so 2/3 or 6/7 of it is before the issue. **P**: the simulated profile at 12:00 on d+1, after the issue. **S**: static or calendar.
None of these columns is set by a forecaster. M/Mod/E/Pr = Measured / Modelled / Extracted / Profile, as in Table C1/C2.

| Column | Meaning (C1/C2) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `station_code` | IMIS station id (130) | S | categorical; new stations join over time | fine | CLEAN-9 |
| `datum` | day the bulletin was issued | S | datetime; season trend only | fine | - |
| `elevation_station` | station elevation, 1500-3000 m | S | numeric | fine as a value. Row presence depends on the bulletin (finding 1) | LEAK-10, SEL |
| `Qs`, `Ql` | sensible / latent heat (Mod) | W | numeric; 32 rows `Ql` < -500, 3 rows `Qs` > 500 W/m² | fine (outliers left as published) | CLEAN |
| `TSG` | ground temperature (M) | W | numeric; 2.0% missing | fine | - |
| `Qg0` | ground heat flux (Mod) | W | numeric; 45 rows > 500 W/m², max 28,378 (not physical) | fine; outliers noted | CLEAN |
| `Qr` | rain energy (Mod) | W | numeric; 92-100% zero | fine | - |
| `OLWR`, `ILWR`, `LWR_net` | long-wave radiation (Mod) | W | numeric | fine | - |
| `OSWR` | reflected short-wave (M) | W | numeric | fine | - |
| `ISWR`, `ISWR_h`, `ISWR_diff`, `ISWR_dir`, `Qw` | short-wave radiation (Mod) | W | numeric; `ISWR` ≈ `ISWR_h` (not an exact copy) | fine | - |
| `pAlbedo` | parametrised albedo (Mod) | W | numeric; capped at 0.9 on 14% of rows (model cap) | fine | - |
| `TA` | air temperature (M) | W | numeric | fine | - |
| `TSS_mod`, `TSS_meas` | surface temperature, modelled / measured | W | numeric | fine | - |
| `T_bottom` | snow-bottom temperature (Mod) | W | numeric; 833 rows < -10 °C (thin or absent snowpack) | fine | - |
| `RH`, `VW`, `VW_drift` | humidity, wind, drift wind (M) | W | numeric; `VW` ≈ 1.0 on the `DW` = 0 rows (finding 3c) | fine; filler noted | CLEAN |
| `DW` | wind direction, degrees (M) | W | numeric, circular (0 and 360 are the same direction); 0 on 6,814 rows (2.3%; 14.7% in 1997/98), together with `VW` ≈ 1.0: a filler | question (finding 3c) | CLEAN |
| `MS_Snow`, `MS_water`, `MS_Wind`, `MS_Rain`, `MS_SN_Runoff`, `MS_Sublimation`, `MS_Evap` | mass fluxes (Mod) | W | numeric; mostly zero | fine | - |
| `HS_mod`, `HS_meas` | snow height, modelled / measured | W | numeric; r = 0.9993 (SNOWPACK forced by measured HS), not a copy | fine | - |
| `hoar_size` | surface hoar size (Mod) | W | numeric | fine | - |
| `wind_trans24` | 24 h wind drift (Mod) | W | numeric; capped at 120 on 188 rows | fine | - |
| `wind_trans24_3d`, `wind_trans24_7d` | 3 d / 7 d wind drift (E) | W+ | numeric | fine | - |
| `HN24` | 24 h new snow (Mod) | W | numeric | fine | - |
| `HN72_24`, `HN24_7d` | 3 d / 7 d new-snow sums (Mod/E) | W+ | numeric (r = 0.974 with a 3-day rolling `HN24`) | fine | - |
| `SWE` | snow water equivalent (Mod) | W | numeric | fine | - |
| `TS0`, `TS1`, `TS2` | snow temperature at 0.25 / 0.5 / 1 m (M) | W | numeric; missing 0.1-6% in 1997/98, 10-15% from 2007/08 on, steady in the test winters (sensor above the snow or absent) | fine | - |
| `Sclass2` | stability class (Mod) | P | numeric; values -1 to 5, 14.3% not whole numbers (a code averaged over the day); -1 on 24,822 rows (8.5%), and -1 averaged with real classes gives values like -0.5 or 0.5 | question (finding 3b) | CLEAN |
| `zSd_mean`, `Sd` | deformation-rate index and its depth (Mod) | P | numeric; `Sd` 5.3% missing, capped at 6 | fine | - |
| `zSn`, `Sn` | natural stability index and its depth (Mod) | P | numeric; `Sn` 5.3% missing, 5.8% at the cap of 6 | fine | - |
| `zSs`, `Ss` | Sk38 skier index and its depth (Mod) | P | numeric | fine (`zS4` = `zSs` already dropped) | - |
| `S4` | structural stability index (Mod) | P | numeric | fine | - |
| `S5` | stability index 5 (Mod) | P | numeric (its depth `zS5` is constant and dropped) | fine | - |
| `pwl_100`, `pwl_100_15`, `base_pwl` | weak layer in the top 100 cm / at 15-100 cm / at the base (Pr) | P | categorical 0/1 | fine; missing step in test (finding 2) | CLEAN-14 |
| `ssi_pwl`, `sk38_pwl`, `sn38_pwl`, `ccl_pwl` | indices at the deeper weak layer (Pr) | P | numeric; "no weak layer" = data-set maximum (6, 6, 6, 4) on 32-39% of rows; 86 rows `ccl_pwl` < 0 (a cut length cannot be negative) | fine (finding 3a) | CLEAN |
| `ssi_pwl_100`, `sk38_pwl_100`, `sn38_pwl_100`, `ccl_pwl_100` | indices at the near-surface weak layer (Pr) | P | as above, 34-42% at the maximum | fine (finding 3a) | CLEAN |
| `Pen_depth` | skier penetration depth (Pr) | P | numeric | fine | - |
| `min_ccl_pen` | minimum cut length below the penetration depth (Pr) | P | numeric; 200 rows < 0 | fine | - |

What no column turns out to be: an outcome-dependent window (the windows are fixed clock times), a target of another row stored as a lag, a value looked up later for a station, or a value fitted over the whole release (no z-scoring; SNOWPACK runs per station).
A forward-looking component exists only through MeteoIO's temporal gap filling (the size of which the source does not say) and the 12:00 profile. Both belong to builder issue 1.
Lag check (Spearman, level of day d against each feature of the same station on d-1 / d / d+1): `HN24` 0.562 / 0.558 / 0.441, `Pen_depth` 0.619 / 0.643 / 0.593, `wind_trans24` 0.479 / 0.485 / 0.417. Row d correlates as well as or better than row d+1. This is consistent with the stated alignment and shows no extra shift.

**Problems, ranked**

**1. Which rows exist depends on the bulletin's elevation band (P4, LEAK-10 on the row population)**

- The source kept a station-day only if the station is at or above `elevation_th`. `elevation_th` is issued with the level and is missing on 52.7% of level-1 rows but on only 0.4-2.6% of the others. As a result, a low station gets a row mostly on days with no band, which are Low days.
- Evidence:
  - Share of a winter's bulletin days on which a station has a row: 39% for stations at ≤1900 m, 71% at 1900-2200 m, 87% at 2200-2500 m, 94% above 2500 m.
  - Low share on the same days: 55.4% on the rows of stations at ≤1900 m, against 19.9% on the rows of stations above 2500 m.
  - `elevation_station` alone separates Low from the rest with AUC 0.58-0.78 in each of the nine test winters.
  - The low stations hold 3.8-7.4% of each test winter's rows.
- Part of this is real climate. The selection explains the rest, and the test side is selected the same way, so a model learns "a low station is present, so the level is Low" and is rewarded for it. This also holds under macro-F1, where Low is one of the four classes weighted equally.
- In the source's use case (checking a published bulletin) the band is already known, so the selection is available at the declared nowcast point. For a forecast it is not.
- Options:
  - A: keep as the source built it, and add a note in `curation_comments` with the numbers above.
  - B: keep only stations at or above 2200 m (87-94% of days present; drops about 35% of rows). This shrinks the effect but does not remove it.
  - C: no fix is possible from this file, because the rows below the band and their level (usually one step lower) are not released.
- Recommendation: A, as a note in `curation_comments` next to the `elevation_th` bullet. The selection is the source's, it is modest in size, and in the nowcast framing the bulletin's band is known.

**2. The weak-layer block is 28% missing in 2018/19 and 11% in 2019/20, against ≤2.5% in every earlier winter (P7, partial missing step)**

- Columns: `pwl_100`, `pwl_100_15`, `base_pwl`, the 8 `*_pwl*` indices, and `Pen_depth` / `min_ccl_pen` with them.
- Pattern: all 31 of the 120 stations in 2018/19 that are missing are missing for the whole winter (13 of 121 in 2019/20), at the same level in every month. The missing share is the same for every label (missing-indicator AUC 0.496-0.498). Every other column is present on those rows.
- Effect: two of the nine test windows, among them the source's own test winters, ask models trained on nearly complete profiles to score rows without them. `dataset check` does not flag this, because missingness is below its 95% threshold. It is not a leak.
- The source's test dropped these rows, because it removed every row with a missing value, so the paper's scores do not cover them.
- Recommendation: keep the rows as published (minimal preprocessing), and add one sentence to the missing-values bullet: "the weak-layer block is missing for 31 stations in 2018/19 and 13 in 2019/20 (28% and 11% of rows, ≤2.5% before)".

**3. Fill values (sentinels) in the source (P7, CLEAN; all mild)**

- **a. "No weak layer" is set to the data-set maximum.** This is the source's documented rule. Values: `ssi`/`sk38`/`sn38` = 6 and `ccl` = 4, on 31-42% of rows. Of the rows with `ccl_pwl_100` = 4, 99,153 have `pwl_100` = 0 and only 103 have `pwl_100` = 1. For the stability indices, 6 is also SNOWPACK's cap (23,739 rows with a weak layer are at 6). The fill can therefore not be separated from the cap, and the 0/1 flags already mark the case. Verdict: keep as published (the meaning "very stable" is the intended one).
- **b. `Sclass2` = -1 is averaged into the daily mean.** -1 is a code ("no class"), not a stability level. Its share varies by winter (0.8% to 22.5%), and averaging creates values such as -0.5 or 0.5 that are a mix of codes, not a class. The class order is also not monotone in the label (class 3 rows are 27% Low, class 2 rows 10%). Options:
  - A: keep (the source dropped it by recursive feature elimination; trees cope).
  - B: set exact -1 to missing (8.5% of rows), leaving the averaged values.
  - Recommendation: A, with a note. B only fixes the pure days.
- **c. `DW` = 0 together with `VW` ≈ 1.0 on 6,814 rows** (median `VW` 1.00, maximum 1.11). This looks like a fill for missing wind: 14.7% in 1997/98, about 1-2% from 2001/02. `DW` is also circular, typed as a plain number. Recommendation: keep (the source dropped `DW`; the rows are few). Option: set `DW` to missing where it is 0 and `VW` ≤ 1.11.
- **d. Impossible values left in:** `Qg0` > 500 W/m² (45 rows, maximum 28,378), negative cut lengths (`ccl_pwl` 86 rows, `min_ccl_pen` 200 rows). Too few to matter. Leave them as published.

**Confirmed as built**

- Dropped columns: `elevation_th` (part of the label, LEAK-10), `sector_id` and `warnreg` (calendar-coded map version, IDs renumbered), `set`, the forecast dates, the row number, the constant `zS5`, and the copy `zS4`. All correct.
- No other column is issued with the bulletin.
- Dtypes: the dtype probe flags 0 of 67, which I confirm, except `Sclass2` (an averaged code, finding 3b) and `DW` (circular, finding 3c). Both are left as the source shipped them.

</details>

<details><summary>Split audit</summary>

**Split audit: slf_avalanche_danger_level (2026-11-27)**

**Verdict: right with notes.** Nine one-winter windows on `datum` (2011/12 to 2019/20), expanding train side, no gap,
leaf `L-ORDER.windows`. The nowcast prediction point is a fit question (issue 1 of the builder), not a split problem:
every cutoff falls in the empty summer, so no input or label crosses a cut. Same-day correlation between stations stays
inside one window. Accept `meta_time_horizon_mismatch` as proposed.

Numbers from the raw `data_rf1_forecast.csv`.

**Tree (SPLIT-36)**

Panel Data (stations observed daily, `Entities: Recur`) → [PAN.when] after: the next winter of the network → [PAN.units]
the same stations plus a few new ones (0 to 6 per winter) → [PAN.calendar] shared (`datum`) → [ORDER.order] dated →
[ORDER.windows] yes, 23 winters → [ORDER.small] no (292,837 rows) → **`L-ORDER.windows`**. This is the leaf the
definition names and the split it ships.

**Prediction point and gap (USE-3, SPLIT-10)**

- Source timing: the bulletin is published at 17:00 and is valid until 17:00 the next day (Sec. 2.2). Since 2013 it is
  updated at 08:00 the next morning, and the source labels with that update where one exists (Sec. 3.1.1; Fig. 4: "The
  avalanche forecast updated on 6 March 2020 at 08:00 LT is used for labelling the danger rating over the entire RF
  window"). The weather is averaged from 18:00 on `datum` to 18:00 the next day (Sec. 3.2.1). The snow profile is read
  at 12:00 within that window (Sec. 3.2.2).
- So the inputs end up to 25 h after the bulletin and 10 h after its morning update. The rows are a nowcast: the source
  says the models "were trained using 'nowcast' data" (Sec. 6.2). In the 2020/21 pre-test the source also ran a "24 h
  forecast" driven by COSMO-1, and "the overall predictive performance in forecast and nowcast mode ... was similar"
  (Sec. 6.5, preliminary). That supports `fit="approximate"` as declared.
- Row timing checks out inside the data: a station's day-to-day change in measured snow depth matches `HN24` of the
  same row (r = 0.44; the row before 0.08, the row after 0.23).
- **No gap is needed, and this is measured, not assumed.** The time column runs up to one day ahead of the inputs. The
  label is final when it is published. Every cutoff is 1 September. The last training row is at most 20 May (2018/19)
  and the first test row at least 30 October, so the summer leaves a natural gap of 5 months or more. A one-day planning
  gap (SPLIT-10) would remove no row.
- Remedy for the prediction point: none in the split. The use-case text should say that the model's level comes from
  the conditions measured over the validity window and is checked against the published level (a nowcast). As worded,
  it could be read as a check made at 17:00. This is an editorial point for issue 1.

**Stations, regions and same-day correlation (SPLIT-13, LEAK-16..21)**

| Test winter | Train share | Test rows | Days | Region-days | Stations | New stations (test rows) | Rows/day Jan-Mar | Rows at the day's modal level |
|---|---|---|---|---|---|---|---|---|
| 2019/20 | 94.0% | 17,447 | 173 | 11,489 | 121 | 3 (2.6%) | 104.1 | 81.5% |
| 2018/19 | 88.2% | 17,155 | 186 | 11,612 | 120 | 4 (2.7%) | 107.1 | 78.0% |
| 2017/18 | 83.4% | 13,908 | 155 | 9,255 | 116 | 0 | 88.4 | 80.5% |
| 2016/17 | 77.7% | 16,685 | 181 | 11,092 | 118 | 0 | 97.1 | 79.1% |
| 2015/16 | 72.3% | 15,820 | 171 | 10,466 | 118 | 0 | 99.4 | 81.2% |
| 2014/15 | 67.0% | 15,601 | 176 | 10,594 | 118 | 2 (1.0%) | 98.6 | 80.8% |
| 2013/14 | 61.5% | 16,155 | 157 | 10,845 | 118 | 1 (0.8%) | 105.7 | 85.5% |
| 2012/13 | 56.7% | 14,074 | 159 | 9,642 | 117 | 3 (2.2%) | 94.8 | 83.8% |
| 2011/12 | 52.3% | 12,902 | 149 | 9,120 | 114 | 6 (6.3%) | 93.1 | 79.3% |

- Stations recur across winters, which is the task: the use case scores next winter's days for the same network. A few
  stations join each winter (up to 6.3% of the test rows), and the leaf covers that mix of known and new units. No
  grouping by station is needed.
- On one day, about 80% of the stations across the whole Alps carry the day's most common level, and stations of one
  region-day share one label (1.4 stations per region-day). A day is therefore a strong cluster. Whole winters keep every
  day on one side, so this does not leak across the split. The effective test size is the day count, 149 to 186 days a
  window. That is well above SPLIT-14's 33 scored units, but noisier than the 13k to 17k rows suggest.
- Note for participants (no change needed): random folds inside a training side put copies of one bulletin decision on
  both sides. Tuning should use folds by winter, as the source did (blocks of 3 to 5 consecutive winters, Sec. 3.4).

**Floor, count and window choice (SPLIT-14, SPLIT-15)**

- Every window trains on 50% or more; the lowest is 2011/12 at 52.3%. There is no exception to raise.
- Target: 9, the IID count for 292,837 rows. Reached: 9. One more window (2010/11) would train on 47.6% and need the
  curator's exception. The target is met without it.
- The newest winter is window 0, and the other eight are consecutive winters. Walking back is justified here: each
  window is a different year, and the winters differ strongly. The 1 Low share runs from 4.9% (2017/18) to 35.3%
  (2016/17), and `base_pwl` drifts with PSI 1.05 in 2018/19. The windows are chosen from statistics, not from a model
  score.
- The newest period is complete. 2019/20 has 104.1 rows a day in Jan-Mar against 107.1 a winter earlier, and it ends on
  4 May, inside the other winters' range of 3 to 20 May. Its 1 Low share (34.9%) matches 2013/14, 2015/16 and 2016/17.
  This is not a cut (LEAK-24).
- Side observation: 2017/18 ends on 14 April, 3 to 5 weeks before every other recent winter, and has the fewest rows a
  day (88.4). The source does not explain it. It is not the newest window and does not change the split. Ask the
  source only if a curator wants the season complete.
- Each window is a whole season (1 September to 31 August, rows in about November to May). No test window is cut by
  season.

**Horizon (for the record's review)**

Draft block for the record:
- **Verdict:** right. One winter per window, no gap, nine windows, 2011/12 to 2019/20.
- **Length:** one winter. A model trained on all past winters is used for the next winter's daily danger levels. The
  source tested once on its two newest winters after training on 21 (Sec. 3.4) and tuned on blocks of 3 to 5
  consecutive winters. The source is silent on how often the model is refit. A refit each summer, when no bulletin is
  issued, is our assumption. Labels arrive daily, so a weekly or monthly refit would be possible operationally. The
  source never did that, and it would test windows inside a season.
- **Gap:** none. The label is final when published. The inputs run at most one day past `datum`, and the summer between
  winters (5 months or more without rows) is wider than any planning lead.
- **Time frame:** the nine newest winters, back to the oldest one that trains on at least half the rows. The windows
  cover low-snow winters (1 Low at 34 to 35%: 2013/14, 2015/16, 2016/17, 2019/20) and high-snow winters (1 Low at 5 to
  6%: 2012/13, 2017/18).

| Option | Windows ≥ 50% train | Test window size | Periods covered | Note |
|---|---|---|---|---|
| **One winter (implemented)** | 9 (2011/12 to 2019/20; oldest 52.3%) | 12,902 to 17,447 rows; 149 to 186 days | 9 single winters | meets the IID target of 9 |
| Two winters (the source's test length) | 4 (2012-14 to 2018-20; oldest 56.7%) | 30,229 to 34,602 rows | 8 winters, as 4 pairs | below the target; one model scored on two winters at once |
| One winter, adding 2010/11 | 10 (2010/11 at 47.6%) | 13,627 rows for the added window | adds 2010/11 (1 Low 28%, High 0.3%) | needs the curator's floor exception; not needed to reach 9 |
| One month, refit monthly | many | about 2,500 to 3,500 rows | months within winters | season-shaped test windows; the train side holds the same winter's snowpack; a refit cadence the source never used |

- **Recommendation:** keep one winter, no gap, nine windows (implemented).

**Ranked findings**

1. (P3/P4, USE-3, USE-8) The inputs are a nowcast: they reach up to 25 h past the 17:00 bulletin. This is not a split
   defect, because the summer gap absorbs any lead. The remedy is editorial: name the nowcast in the use-case text. The
   source's Sec. 6.5 (forecast and nowcast mode performed alike) is evidence for keeping it with `fit="approximate"`.
2. (P4, SPLIT-13) Same-day clustering (about 80% of stations at the day's modal level) makes days the effective unit:
   149 to 186 per window, above the floor. There is no leak across the split. Optional: a note for participants to
   tune with folds by winter.
3. (P7, SPLIT-12) The refit-each-summer cadence is our assumption; the source is silent on it. Accept the
   `meta_time_horizon_mismatch` warning with the builder's proposed text.

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: slf_avalanche_danger_level**

Role: an avalanche forecaster at the national warning service. I set the next day's dry-snow danger level per warning
region at about 17:00, starting from yesterday's bulletin, the measured station data, observer reports and the weather
forecast, and I would use a model as a second opinion.

**Fit: approximate (agree with the definition).** The label is my own published decision, the inputs are the measured
weather of the bulletin's validity window. In operation the same model reads a forecast of that window. This is the
"perfect prog" pattern used in meteorology: train on observed weather, run on forecast weather. SLF measured the gap
operationally: about 70% agreement with the bulletin in forecast mode, "equally well" as nowcast mode (Pérez-Guillén et
al. 2025). So the shipped inputs stand in for the forecast inputs I would have, with a known and small gap (USE-3,
USE-8).

**Metric scores my decision: partly.** I publish one level, but I read the model as probabilities and an expected
level. On the shipped folds, the macro-F1 differences between methods mostly come from where the 4-High threshold
sits. I would use `log_loss` (MET-8). An ordinal proper score (the ranked probability score) would fit better, but it
is not in the library.

**1. Inputs at the moment of the decision (USE-3)**

| Input | Do I have it at 17:00? |
|---|---|
| Station, elevation, date | yes |
| 24 h weather 18:00 to 18:00 (new snow `HN24`, `HN72_24`, wind, temperatures) | no, only a forecast (COSMO-1). This is the window I am forecasting |
| SNOWPACK profile at 12:00 the next day | no. In operation it is a forecast run started from the nowcast state, driven by COSMO-1 (2025 paper, Sect. 2) |
| Yesterday's published level at the station's region | yes, always. It is my starting point, and it is not in the data |
| Observer reports, avalanche activity, field profiles | yes, but not in the data. They matter most for persistent weak layers, where the 2025 paper says the model is weakest |

- The builder's option B (shift every input by one day) mirrors what I have at 17:00 worse than the shipped data does.
  In operation I never feed yesterday's measured weather in place of today's forecast; I feed the forecast of the
  coming window. The shift costs 0.06 macro-F1 on average (table below). That is the price of having no forecast at
  all, not the nowcast-forecast gap. SLF measured the real gap as small. **Keep A.**
- The label includes the 08:00 morning update, which falls inside the window. I see this as part of the nowcast
  framing, not a separate gap.

**2. Target**

- The target is the level I publish: the decision itself, not a proxy (USE-5). It carries my known bias (bulletins
  over-forecast by about one level against later nowcast assessments, source introduction). A model trained on it
  learns my bias. That is fine for a "second opinion on my bulletin", the use SLF ran.
- I want probabilities. The operational interface shows the class probabilities and the expected level Σ p·level. Since
  2016/17 forecasters set sub-levels (minus, neutral, plus), and SLF maps the expected level onto them (2025 paper,
  Sect. 3). A hard argmax label throws away exactly what I use to tell a "low 3" from a "high 3".

**3. Rows and test data**

- One row is a station-day. I decide per warning region and elevation band. Stations of one region-day share one label
  (1.4 stations per region-day). Regions with more stations count a little more. Minor.
- Testing winter by winter, trained on all earlier winters, matches my use: the model is refit in summer and used the
  next winter. Agree with the split.

**4. Persistence and yesterday's level: would I use this model?**

On average 17.8% of station-days (11.8% to 23.9% per winter) carry a different level from the station's previous day.
The other 82% are the days persistence gets right by construction. My work, and the model's value, is on change days.
The source tried yesterday's level as a feature (RF1*, Sect. 6.4): the model "too strongly favours persistency" and
"failed to predict the situations of increasing or decreasing avalanche hazard". The authors judged it of "limited
usefulness in operational avalanche forecasting". The 2025 paper says forecasters valued the model most where it saw
changes, rising "several hours earlier" than the bulletin at the onset of snowfall.

I re-ran it on the shipped folds. Setup: LightGBM, 400 trees, fixed settings, one seed, 9 winters, trained on all
earlier winters. All metrics are on the 92% of rows that have a previous-day level, so persistence and the models are
scored on the same rows.

| Model (mean of 9 winters) | macro-F1 | accuracy | QWK | RPS (lower better) | log loss | accuracy on change days |
|---|---|---|---|---|---|---|
| Climatology (training shares) | 0.138 | 0.387 | 0.000 | 0.146 | 1.166 | 0.423 |
| Persistence (yesterday's level) | **0.704** | 0.822 | 0.833 | 0.061 | n/a | **0.000** |
| LightGBM, shipped features | 0.595 | 0.716 | 0.731 | 0.068 | 0.642 | **0.585** |
| LightGBM, shipped + yesterday's level | 0.723 | 0.847 | 0.859 | 0.039 | 0.399 | 0.348 |
| LightGBM, previous day's rows (everything known at 17:00, no forecast) | 0.550 | 0.696 | 0.699 | 0.074 | 0.700 | 0.472 |
| LightGBM, previous day's rows + yesterday's level | 0.672 | 0.826 | 0.831 | 0.047 | 0.498 | 0.200 |

- On the shipped task, persistence beats the model on macro-F1 in 9 of 9 winters. On RPS the model beats persistence in
  4 of 9 winters (2011/12, 2017/18, 2018/19, 2019/20).
- Adding yesterday's level lifts every average score. It also halves the model's accuracy on change days (0.585 to
  0.348, lower in all 9 winters). The model then mostly echoes my bulletin, which is the RF1* finding again. As a
  forecaster I would not want that tool: it agrees with me on the 82% of days I get right anyway and goes quiet on the
  days I need it.
- **I support the builder's option A** (no `previous_level`). A `_prev` sibling would benchmark agreement with
  persistence, not the decision support SLF built. The persistence numbers belong in the notes.
- For the curator, a rule tension rather than a practitioner question: TP-10 leg 1 asks a model on the features to
  "clearly beat each entity's naive forecast ... measured by the task's declared metric". On macro-F1 it does not (0 of
  9 winters, by 0.07 to 0.13). On a proper score it is level with persistence (4 of 9). My reading: the label is a
  decision from conditions, not a series forecast, and persistence scores well because the snowpack changes slowly.
  The model's value lies where persistence scores zero. Options: (a) accept the task as a conditions-to-level
  classification and note the persistence gap; (b) add the previous level and accept that the task becomes
  "agree with persistence"; (c) retire under TP-10. I recommend (a).

**5. Metric (MET-1, MET-5, MET-6, MET-8)**

- The source chose macro-F1 deliberately: it tuned and selected by it (Sect. 4.1). It also reports accuracy and
  per-class scores. The 2025 operational evaluation reports agreement rates, one- and two-level differences, and MAE
  on the expected level. It does not report macro-F1. Macro-F1 therefore has a MET-5 claim. It also is a threshold
  metric without a cost from the source (MET-6), and argmax over four ordered classes is not the decision I make with
  the tool.
- **Macro-F1 scores the 4-High threshold, not the model.** LightGBM with balanced class weights beats plain LightGBM on
  macro-F1 in 8 of 9 winters (0.622 against 0.595). On a proper score they are tied: RPS 0.068 against 0.068 (4 against
  5 winters), log loss 0.639 against 0.642. The whole gap comes from the 4-High class: its F1 is 0.394 against 0.274,
  and (0.394 - 0.274) / 4 = 0.030, the macro-F1 gap. 4-High has 140 to 755 test rows per winter (0.9% to 5.4%). In a
  macro-F1 ranking, a method's class weighting or threshold choice for one rare class counts as much as its model of
  the snowpack. For me, catching 4-High matters, but the source fixes no cost for missing it, so the weight of 1/4 is
  not my cost (MET-6, MET-7: never invent a cost).
- **Ordinal structure is a small issue here.** Two-level errors are 0.3% to 0.6% of rows for every fitted model (the
  source says under 3%). QWK and accuracy rank the models the same way. Ordinal awareness changes little. The real
  choice is between a hard label and a probability.
- **What I would choose:** `log_loss` (MET-8, the fallback). It scores the probabilities I actually read and from which
  the expected level and the sub-level are derived. The ranked probability score is the field's ordinal proper score
  for categorical forecasts and would fit best, but it is not in the metric library, and adding it is a MET-13 change
  for one dataset. The 2025 paper's MAE on the expected level is another candidate, but it scores a summary of the
  probabilities, not the probabilities themselves. **Verdict on `f1_macro`: partly**: it is the source's choice and
  weights the rare dangerous class, but it measures threshold handling as much as the model.

**6. What an expert would change, ranked**

1. Metric: `log_loss` instead of `f1_macro` (or keep `f1_macro` and note in the metric definition that method gaps are
   dominated by the 4-High threshold). This changes the ranking of methods. Curator's call (MET-5 against MET-6/MET-8).
2. Notes: give the persistence numbers and the change-day share (17.8%). State that yesterday's level is left out on
   purpose, citing the source's RF1* finding (Sect. 6.4), so a reader does not take its absence for an oversight.
3. `fit_reason`: name the perfect-prog framing and the operational evidence (forecast mode about 70% agreement, equal
   to nowcast; 2025 paper), so the approximate fit is quantified.
4. No change to the inputs (keep option A over the one-day shift), to the split, or to the label file (D_forecast over
   D_tidy: the published level is the decision I make, and D_tidy is mostly a subset of the same station-days).

**Sources**

- Pérez-Guillén et al. (2022), NHESS 22:2031-2056, <https://nhess.copernicus.org/articles/22/2031/2022/>: Sect. 3.2.1
  (window), 4.1 (macro-F1 tuning), 5.1 (results, "rarely two danger levels (<3 %)"), 6.2 (nowcast bias), 6.4 (RF1*
  with the previous level), 6.5 (real-time nowcast and 24 h forecast with COSMO-1).
- Pérez-Guillén, Techel, Volpi, van Herwijnen (2025), "Assessing the performance and explainability of an avalanche
  danger forecast model", NHESS 25:1331, <https://nhess.copernicus.org/articles/25/1331/2025/>: forecast-mode
  agreement 70.4% (66.3% to 74.0% by aspect); nowcast and forecast modes about equal (85% to 86% agreement between
  them); the expected level and sub-levels from the class probabilities; forecasters' "second opinion", early rise at
  snowfall onset, weakness with persistent weak layers.
- Own run on the shipped folds. The builder's persistence run agrees: its persistence was on covered rows and its
  models on all rows; my table puts both on the same rows.
- Rules: USE-3, USE-5, USE-8; TP-10; MET-1, MET-5, MET-6, MET-7, MET-8, MET-13.

</details>

<details><summary>Blind review</summary>

**Blind review: slf_avalanche_danger_level**

**Verdict**

Include with changes. This is a real, published and non-trivial task: about 72% temporal accuracy against a 31-47% majority baseline. It is big, and the split is temporal. It needs two changes. First, describe it honestly as a **nowcast** of the forecasters' danger level from measured weather over the validity window. Second, reconcile the row filtering with the paper.

**What the task is**

- The target is the regional avalanche danger level from the Swiss bulletin (SLF), on 4 classes. 5-Very High is merged into 4-High, which matches the paper: "Since danger level 5-Very High is rarely forecast (<0.1 %), we merged it with danger level 4-High" (Pérez-Guillén et al. 2022, sect. 3.1.1).
- Each row is one IMIS station on one day. The features are SNOWPACK-simulated and measured snow and weather at that station.
- Use: an automated second opinion for the avalanche forecaster. The SLF runs this model operationally, driven by numerical weather forecasts.

**Evidence (my own runs on the 200k sample)**

**Temporal LightGBM baseline**

Each row trains on all earlier winters and tests on the winter named. Settings: 200 trees, 63 leaves.

| test winter | n | accuracy | macro-F1 | accuracy without station_code | majority-class accuracy |
|---|---|---|---|---|---|
| 2012 | 8,768 | 0.704 | 0.632 | 0.695 | 0.444 |
| 2014 | 11,005 | 0.704 | 0.624 | 0.703 | 0.313 |
| 2016 | 10,810 | 0.712 | 0.575 | 0.693 | 0.321 |
| 2018 | 9,470 | 0.721 | 0.605 | 0.711 | 0.465 |
| 2019 | 11,833 | 0.700 | 0.628 | 0.697 | 0.411 |
| 2020 | 11,895 | 0.749 | 0.645 | 0.746 | 0.332 |

The paper reports 0.74 accuracy and 0.70 macro-F1 for RF 1 on 2018/19-2019/20, so these numbers are consistent with it.

**Feature-window shift test**

Features are shifted per station; train winters before 2018, test 2018-2020, n=20,973.

| feature day | accuracy |
|---|---|
| aligned (as shipped) | 0.7195 |
| previous day's features | 0.6927 |
| next day's features | 0.6997 |

**Other checks**

| check | result |
|---|---|
| duplicate station-day rows | 0 |
| duplicate feature vectors | 0 |
| class counts (1 / 2 / 3 / 4) | 42,148 / 82,233 / 71,482 / 4,137 (4-High = 2.1%) |
| oracle: the day's modal label across stations | 0.810 accuracy |
| persistence: same station's label the previous day | 0.825 accuracy (n=126,653) |

**Concerns, ranked**

**1. Feature timing: a nowcast, not a forecast (moderate; document it, or change the task)**

- The paper says the meteorological features are aggregated "for a time window from 18:00 LT of a given day to the following day at 18:00 LT". Profiles are taken "at 12:00 LT, which we consider the time representative of the forecast window".
- The label is the forecast published at 17:00 LT. The paper also says: "Whenever a morning forecast update was available [08:00 LT], we considered this update."
- So the inputs are *measured* conditions over the validity period, which nobody has at issue time. The paper calls this a "nowcast mode" task.
- Measured effect: replacing the features with the previous day's costs 2.7 accuracy points (0.7195 to 0.6927). The look-ahead helps, but it does not make the task easy.
- What I would change:
  - Keep the task, but state in task.md / README that it is a nowcast. The task maps observed conditions to the danger level the forecasters assigned. It is not a forecast from data available at 17:00.
  - Alternatively, use the previous window's features to get an honest issue-time task.
  - I could not tell exactly which calendar day `datum` marks: the start or the end of the 18-18 window. The shift test only shows that the shipped alignment is the most informative one.

**2. Row filtering differs from the paper (moderate; verify)**

- The full data have 292,837 rows. The paper's filtered D_forecast has 256,398 cases, per a non-verbatim summary of the paper.
- The paper drops stations below the bulletin's critical elevation, rows with missing inputs, and rows with snow height under 30 cm.
- Here, 6.3% of rows have HS_mod < 30 cm (some at 0 cm). TS0-TS2 are about 9-10% missing, and the PWL/stability features 3.6-5%.
- Rows on snow-free or wet-snow days carry a dry-snow regional label that does not describe that station.
- What I would change:
  - Find out which EnviDat file and which filters produced the 292,837 rows.
  - Apply the paper's filters (elevation, HS ≥ 30 cm, dry-snow only), or state why not.

**3. The label is a human forecast, not a verified danger level (minor; document it)**

- The target is what the forecasters published, and it is shared across the stations of a region. The paper's tidy subset changes about 5% of labels, per a non-verbatim summary.
- The day-mode oracle reaches 0.81, so stations on one day largely share a label.
- Per-station rows on one date are strongly correlated. This is fine under a date-based temporal split, as long as no date straddles train and test; task.md says each test window comes after its training rows.
- The ceiling is limited by forecaster noise. This is acceptable, but say so.

**4. Metric: an ordinal 4-class target with a 2% top class (minor)**

- The danger level is ordinal, and off-by-one errors matter less than off-by-two. 4-High is only 2.1% of rows, yet it is the most consequential class.
- Plain accuracy or log-loss ignores the order and under-weights class 4.
- I would report macro-F1 or quadratic-weighted kappa, or at least per-class recall for 4-High.

**5. Persistence beats the model (informational)**

- Yesterday's label at the same station is right 82.5% of the time, against 72% for the model.
- Yesterday's bulletin is known at prediction time but is not a feature. The source deliberately builds a model independent of the human bulletin, so leaving it out is a defensible choice. Note it, though, so nobody reads 72% as weak.

**6. Preparation details (minor)**

- `station_code` (130 levels) is categorical. Dropping it costs about 1 point, so it does not dominate.
- There is no warning-region column. Station code and elevation are the only location proxies. That is fine.
- `Sclass2` uses -1 as a code. The stability indices use 6.0 as a "no weak layer" cap alongside NaN, which is the source's convention and is fine for trees.
- Qg0 reaches a maximum of 10,972 W/m², which is implausible. It is a single extreme simulated value; I would leave it.
- 166 rows come from October. The data run from 1997-11-11 to 2020-05-04, over 23 winters.
- The station network grows from 34 to 121 stations over the period, so early test windows are small. With 9 windows on ~290k rows, every window is still well above any size floor.

**7. No training weight is named**

task.md names no training-weight column. Nothing to check.

**Not found**

- No leak column: nothing derived from the label, no bulletin field, no "forecast_initial"-type column.
- No duplicates.
- Values look plausible for SNOWPACK output. Nothing looks generated.

**Could not check**

- The EnviDat licence, the file list and the exact file used: the EnviDat page is a JavaScript shell, and the Renku repository returned no README content. The article itself is CC BY 4.0.
- Which day `datum` denotes relative to the 18:00-18:00 window.
- Whether the paper's Data availability section restricts reuse.
- Whether the rows are limited to dry-snow days and to stations above the critical elevation.
- The exact 9 test windows of the task: I used whole winters instead.
- I only used the 200k sample, not the full 292,837 rows.
- Parts of the paper (sections 4 and 6, the appendices) were read only through a summary. The quotes above are verbatim from sections 1, 2.2, 3.1 and 3.2.

</details>

<details><summary>Task gamer</summary>

**Task gamer: slf_avalanche_danger_level**

Kit: the participant kit (data, splits and scorer). Model everywhere: untuned LightGBM (300 trees, lr 0.08, 63 leaves), all training rows, no subsampling, 9 shipped splits (one test winter each, 2011/12 to 2019/20), macro-F1 from `score.py`.

**Verdict:** the task can be gamed moderately. Which stations have a row on a given date depends on the bulletin's critical elevation, so the make-up of the test set leaks the label. Without any weather data, the date's station make-up alone adds +0.12 macro-F1. On top of the best honest model it adds +0.03 to +0.06. Nothing else I tried leaks.

**Baselines**

| Model | Script | Mean macro-F1 (9 splits) |
|---|---|---|
| Baseline: `features()` as shipped, `datum` as a day count | baseline run (base) | 0.5356 |
| Same, `class_weight="balanced"` | baseline run (balanced) | 0.5387 |
| Better honest model: `datum` replaced by day-of-season | baseline run (nodatum) | **0.5972** |
| Honest + same-day means/maxima of 18 weather and snowpack columns over all stations | make-up run (datecross_clean) | **0.6411** |
| Noise: honest + one random column (2 seeds) | noise run | 0.5922 / 0.5952 (gain -0.005 / -0.002, per split -0.021 to +0.011) |

**Exploits, ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Date make-up: which of the 130 stations have a row on the date, plus min elevation present, row count (absolute and relative to the season's maximum), and the same per station-code prefix | make-up run (presence) | 0.5972 | 0.6585 | +0.061 (+0.023 to +0.087) | No: rows were dropped when the bulletin's critical elevation lay above the station | Rebuild without the label-derived elevation filter, or keep only stations rarely filtered; otherwise accept as inherent |
| 2 | Same make-up features, without the per-station presence matrix | make-up run (comp) | 0.5972 | 0.6321 | +0.035 (-0.012 to +0.067) | No (same reason) | Same |
| 3 | Make-up features on top of the stronger honest model with same-day cross-station aggregates | make-up run (datecross_comp) | 0.6411 | 0.6676 | +0.027 (-0.021 to +0.090) | No | Same |
| 4 | Make-up alone, no weather (vs station + elevation + day-of-season alone) | make-up run (comp_only) vs station_doy | 0.3135 | 0.4378 | +0.124 (+0.078 to +0.187) | No | Same |

Per-split gains for #1, against noise of about ±0.02 per split: positive on all 9 splits.

**Flaws that hurt an honest model**

| # | Flaw | Script | Shipped-features score | Honest choice score | Gain | Fix |
|---|---|---|---|---|---|---|
| A | `datum` is shipped as a feature. As an absolute time, trees put every test winter in the leaf of the latest training winter and copy that winter's label mix. | baseline run (base) vs `nodatum` | 0.5356 | 0.5972 (day-of-season instead) | +0.062 (+0.007 to +0.140) | Ship day-of-season (or month) instead of the raw date, or drop `datum` from `features()`. The time column can still define the split. |

**Findings**

**1-4. The bulletin's elevation filter leaks through which rows exist.** The source paper (Pérez-Guillén et al. 2022, Sec. 3) drops a station on days when the forecast's critical elevation is above the station. A Low bulletin usually has no elevation, so all stations stay. The kit keeps this filter: the number of stations per date and the lowest elevation present move with the level.

- Dates with at least 95% of the season's maximum station count are 47.5% Low.
- Dates with 80-95% of stations are about 13% Low and 37-47% Considerable.
- A deployed model predicts for every station and cannot know which stations the bulletin excluded. Every test row of one test date is in the kit, so a participant can count them (`datum` or day-of-season groups them).

Mildest fix: put the rows the elevation filter removed back in, with the bulletin's regional level as the label. This changes the label's meaning below the critical elevation, so it is a judgement call. Alternatives:

- Keep only stations above a fixed elevation that is almost never filtered, giving a constant station set per date.
- Accept the leak as inherent and document it.

Dropping `datum` does not fix it: day-of-season still groups the test rows of one winter by date.

**Context: same-day cross-station aggregates are signal, not an exploit (+0.044).** These are means and maxima over all stations measured that day, which a deployed model has. They are somewhat contaminated by #1, because the averages run only over the stations still present.

**A. Raw `datum` hurts.** See the table: 0.536 with the raw date against 0.597 with day-of-season, worst on r6 to r8 (+0.07 to +0.14). An honest participant would make this choice anyway; flagged because the shipped feature list invites the mistake.

**Attacks that found nothing**

| Attack | Script | Score | Gain vs 0.5972 |
|---|---|---|---|
| Tomorrow's weather at the same station (future rows in the test window; also probes whether the 08:00 morning-update label sees later weather) | attack run (lead1) | 0.5983 | +0.001 (-0.008 to +0.015) |
| Next two days' weather | attack run (lead12) | 0.6011 | +0.004 (-0.013 to +0.015) |
| Tomorrow's same-day cross-station means on top of today's | attack run (datecross_lead) | 0.6416 | +0.000 vs 0.6411 |
| Yesterday's weather (honest) | attack run (lag1) | 0.6051 | +0.008 (-0.006 to +0.029), signal |
| Row count per date + days to the season's last bulletin | attack run (nstat) | 0.6001 | +0.003 (-0.056 to +0.033) |
| Station present yesterday / tomorrow (gaps in the station's series) | make-up run (gaps) | 0.6003 | +0.003 |
| Percentile ranks over all rows (train + test) of 18 columns | attack run (rank) | 0.5973 | +0.000 |

Probes:

- **Row order.** Rows are sorted by `datum`. Within a date, label is uncorrelated with position (Spearman 0.0002). Next-row label agreement is 0.734, against 0.734 for a shuffle.
- **Copies.** No exact duplicate feature rows, with or without station. The test window is a whole later winter, so no labelled copy of a test date sits in training.
- **Formats.** Decimal counts and whole-number shares differ by class only where the values do (for example HN24 = 0 is whole). No format-only signal beyond value.
- **Equal columns.** `TSS_mod == TSS_meas` in 41% of Low rows against 77% of High rows. Physical (the model is forced by the measured surface temperature), both available.
- **Missing-value patterns.** Rows with 10 or more missing columns lean Low (33%, against 21% overall). No snowpack, physical.
- **Sentinels (6 / 4 = no weak layer).** Track Low. Physical.
- **High filter.** The paper's removal of High days with less than 30 cm of new snow or snow depth is not applied in the kit (High rows go down to HN72_24 = 0 and HS = 0), so it gives no lookup rule.

**Not checked**

- Matching the kit against the EnviDat file. Lookups in it would work but are not a task flaw. The kit (292,837 rows) sits between the paper's unfiltered 500,545 and filtered 256,398 cases, so missing-row and dry-snow filtering may also differ.
- Region-level make-up. Station-code prefixes stand in for warning regions; with the real region of each station, flaw #1 would likely be stronger.
- Smoothing predictions over future test days. Skipped because future-day features gained nothing.
- No public competition, forum or leak thread exists for this dataset.

</details>

<details><summary>Precedents</summary>

**Precedent check: slf_avalanche_danger_level (2026-11-27)**

Checked against the decision register (6,873 decisions), the sibling records and the Cases tables of
`use_case.md`, `leak_checks.md`, `task_probes.md`, `metrics.md` and `split_tree.md`. Numbers on SLF are the builder's
(LightGBM untuned, one seed, macro-F1).

**Verdicts**

| # | Decision (builder's recommendation) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Ship the weather of the bulletin's validity window (after the 17:00 issue) as inputs, "nowcast" (issue 1 A) | departs, the stated reason does not set it apart | rain_in_australia, 2024_lusaka_mobility_prediction_hackathon, climate_model_weather_forecasting, glioma_grading |
| 2 | No previous-day level as a feature (issue 2 A) | departs from a Must (USE-10); not reasonable under the ranking as argued | tunisian_fraud_detection_challenge, rain_in_australia |
| 2b | Scope: persistence beats the models; builder files it under TP-4 and passes scope | wrong rule cited; TP-10 leg 1 is the test, and it fails as measured | crms_phragmites_cover, ashrae_great_energy_predictor_iii, rain_in_australia, seismic_bumps |
| 3 | `f1_macro`, the source's tuning criterion (issue 3 A) | departs from the outcome of covertype, with a stated reason that partly sets it apart | covertype, chicago_traffic_crashes, ai4d_lab_tanzania_tourism, open_soil_spectral_library |
| 4 | One-winter test windows, not the 14-day weather convention | departs with a stated reason (the source's cadence) | rain_in_australia, climate_model_weather_forecasting |
| 5 | Accept `meta_time_horizon_mismatch` (a winter's rows span ~6 months of a 12-month window) | consistent | cardiotocography, miami_housing, perth_house_prices, zillow_prize, tunisian_fraud_detection_challenge |
| 6 | D_forecast, not D_tidy (issue 4 A); keep the rows the source filtered (issue 5 A); level 5 merged into 4; `elevation_th` dropped | consistent | USE-5 (the label the actor acts on); rain_in_australia issue 5 (rows dropped only where the label means something else); TP-7 (source's merge); LEAK-10 (part of the target) |

**1. Inputs measured after the prediction point (issue 1)**

- **Precedents.**
  - rain_in_australia (shipped, Lennart 2026-10-26): the ten columns measured inside the label's window (after 9 am)
    were moved to D-1; ROC AUC 0.846 against 0.900 as published. The source's own framing was not kept where it
    put later measurements in.
  - 2024_lusaka_mobility_prediction_hackathon (Lennart 2026-11-05, LEAK-10): the weather join lagged 3 hours so the
    joined row precedes the trip start.
  - climate_model_weather_forecasting (Lennart 2026-11-11): inputs are weather-model forecasts, with a 3-day gap "so
    each window trains only on what was measured when its forecasts were issued".
  - bias_correction_r_bias_correction_r_2 (USE-6): the forecast itself is the input.
  - glioma_grading_clinical_and_mutation_features (Lennart 2026-10-26, USE-1): "a cross-check of a known label is no
    use case". This bites the builder's wording of A ("prediction point stated as the end of the window"): at the
    window's end the bulletin being predicted was already published 25 hours earlier.
- **Stated reason:** the source calls it "nowcast mode" and ran the model on COSMO-1 forecasts in operation. That is
  a Should (the source's task) against two Musts (USE-3, LEAK-10). rain_in_australia had the same situation (the
  as-published file held the later columns) and was decided the other way.
- **A fact that could set it apart:** the source trains on measured weather to apply the model to forecasts
  (perfect-prognosis, the field's standard practice). No record has decided this yet; it would be a new case.

**Keep the validity-window weather (nowcast), or shift the inputs to what is known at 17:00 as rain_in_australia did?**

- **Problem:**
  - Every input is weather of the 24 hours after the 17:00 issue; rain_in_australia moved such columns to D-1, and
    lusaka and climate_model ship only what existed when the decision was made.
  - Calling the prediction point the window's end avoids the leak but leaves a label that already exists then
    (glioma's "cross-check of a known label").
  - Shifted rows score macro-F1 0.48-0.57 against 0.53-0.62 for the shipped rows (9 winters).

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep, as a perfect-prognosis stand-in: prediction point 17:00, the measured weather standing for the forecast the forecaster holds; name it in `fit_reason` and as a potential leak kept on purpose | the source's data and its operational design; a distinguishing fact for the case table | scores the model with perfect weather; a new exception to USE-3 / LEAK-10 (Must) |
| b | Shift to D-1 (builder's B), as rain_in_australia | follows the precedent; every input known at 17:00 | measured past weather, not the forecast the operation uses; lower scores; persistence then wins 9 of 9 (section 2) |
| c | Keep with the prediction point at the window's end (builder's A as worded) | no leak in the letter | the label is published before that point (glioma) |

- **Recommendation:** (a) if the curator accepts perfect-prognosis as the fact that sets it apart (record it as a case
  row); else (b). Not (c).
- [^1]: USE-3, LEAK-10 (Must); USE-1; USE-8.

**2. The previous day's level (issue 2) and scope (TP-10)**

- **USE-10 (Must):** "For a known entity, its history is legitimate: the split is temporal and the previous outcome
  is a feature." The stations recur (`Entities: Recur`) and the split is temporal. LEAK-34 adds that history carrying
  labels forward is legitimate.
- **Precedents.**
  - tunisian_fraud_detection_challenge (Lennart 2026-11-05): `previous_target` was built and added although the source
    had no such column.
  - rain_in_australia (Lennart 2026-10-26): `RainToday` (yesterday's label) kept; TP-10 leg 2 amended: "the last
    observation of the target column may stay when it is known at the prediction point and the actor reads it". The
    forecaster reads yesterday's bulletin.
- **Stated reason for A:** the source's task, a level "independent of the forecasters' history". This is a Should and
  cannot override USE-10. The source's reason is about what the paper wanted to study, not about what the actor holds.
- **The rule cited is wrong.** The builder cites TP-4, but TP-4 tests a feature or a published rule against the
  methods. Persistence reads a column the data does not ship. The rule for "each entity's naive forecast" is TP-10
  leg 1, and it applies whether or not the previous level ships. As measured:

| Inputs | Model macro-F1 (9 winters) | Persistence | Model ahead |
|---|---|---|---|
| Shipped (nowcast) | 0.529-0.623 | 0.664-0.750 | 0 of 9 |
| Nowcast + previous level | 0.630-0.754 (mean 0.709) | (mean 0.703) | 6 of 9 |
| D-1 rows + previous level (all known at 17:00) | 0.574-0.693 | | 0 of 9 |

- **Closest TP-10 outcomes:**
  - crms_phragmites_cover (Andrej 2026-11-02, "TP-10 stays as written"): a random forest within 1.1% of a shrunk last
    value led to `No` (`Time-series (Forecasting)`).
  - ashrae_great_energy_predictor_iii: the default LightGBM lost, 1,000 trees won, and the task was kept. So a stronger
    model is due before a verdict.
  - rain_in_australia: 0.849 against persistence 0.661, 9 of 9.
  - seismic_bumps: persistence 0.488 against models 0.59-0.64.
- **Caveat on the numbers:** persistence is scored on the 90-96% of rows with a previous day; the models on all rows.
  The comparison is not paired (TP-4 as amended asks for paired per split).

**Add the previous level, and does the task pass TP-10 leg 1?**

- **Problem:**
  - USE-10 (Must) makes a known station's previous level a feature, and tunisian_fraud_detection_challenge added one
    the source lacked. The source's preference for independence is a Should.
  - Each station's naive forecast beats LightGBM on the shipped features in 9 of 9 winters. With the level added, the
    models only match it (6 of 9; mean 0.709 against 0.703). This is the situation crms_phragmites_cover was retired
    for (Andrej, "as written").
  - Distinguishing fact (best guess): the target is a human decision driven by measured conditions, not a physical
    series. The use case asks what the conditions imply, which a copy of yesterday cannot answer.

| | Option | Pro | Con |
|---|---|---|---|
| a | Add `previous_level`; the case passes TP-10 only if a tuned model clearly beats persistence on paired rows; otherwise argue the fact above as an exception | follows USE-10 and tunisian; tests the task honestly | may end like crms_phragmites_cover |
| b | Keep A (no previous level) with the TP-10 result in the notes | the source's task | departs from USE-10 (Must) without a higher Must; leg 1 still fails, so scope stays open |
| c | Retire, `Time-series (Forecasting)`, as crms_phragmites_cover | consistent with the 2026-11-02 reading | loses a real decision task whose inputs are the drivers |

- **Recommendation:** (a): run a tuned model (and TabPFN on a subsample) on paired rows first. Leg 1 decides.
- [^2]: USE-10, LEAK-34, TP-10 (Must); SEL-10.

**3. Metric `f1_macro`**

- **MET-5:** the source tuned and selected by macro-F1 (Sec. 4.1), which makes it a deliberate choice. This is like
  open_soil_spectral_library, where the tuning criterion was kept.
- **MET-6:** the bulletin acts on one hard level, but the source gives no costs.
- **Nearest outcome:** covertype (Lennart 2026-10-21): "Fallback log loss, not the paper's accuracy". Its case row
  had called it "a single deliberate accuracy, hard labels per map cell".
- **Ordered classes elsewhere:**
  - chicago_traffic_crashes (KABCO): `log_loss` checked 2026-11-05; RPS was declined (no source, MET-13).
  - ai4d_lab_tanzania_tourism: log loss; RPS ranked the models the same.
  - No v0.2 definition declares `f1_macro` yet; this would be the first.
- **Verdict:** departs from covertype, with a fact that partly sets it apart: an explicit tuning and selection
  criterion, not a reported habit. The class order is ignored by both options, as in chicago. No reflection prompt is
  needed beyond the builder's issue 3. The covertype outcome belongs in its Problem bullets, as the curator's last
  word on a deliberate hard-label paper metric.

**4. Windows of one winter**

The rain_in_australia horizon is "two weeks is the house convention for weather", applied where "no source gives a
refit cadence". This source names one: trained on earlier winters and run all of winter 2020/21; no bulletins in
summer. The leaf is `L-ORDER.windows`, as for 58 other definitions, including rain_in_australia. Departs with a stated
reason; consistent.

**5-6. Consistent**

- **Horizon warning:** accepted where the timestamps span less than the declared window by the data's structure
  (monthly dates, an end of data); a winter season is the same kind.
- **Label:** the published level is what the actor acts on (USE-5).
- **Kept rows:** keeping the source-filtered rows follows minimal preprocessing. rain_in_australia dropped rows only
  where the label meant another quantity.
- **Merge and drop:** level 5 into 4 is the source's convention (TP-7). `elevation_th` is issued with the level, a part
  of the target (LEAK-10).

**Drift**

TP-10 was read by Lennart (amended 2026-10-22 and 2026-10-26) and by Andrej (as written, 2026-11-02). They agree that
leg 1 decides; no drift. Decision 1 would be the first perfect-prognosis exception to USE-3. If accepted, record it as
a case row so the next weather dataset with forecast-mode deployment meets it.

</details>

<details><summary>Advocate</summary>

**Advocate: slf_avalanche_danger_level (opening brief, 2026-11-27)**

**Position:** ship, with notes and one possible definition change. The task is real, the label is the actor's own
decision, the split is agreed by every agent that checked it, and the models are far from trivial. Two problems are real
and I do not deny them: the station make-up per date leaks the bulletin's elevation band (point 3), and persistence
beats the shipped models on macro-F1 (point 4). For each I name the mildest remedy that keeps the dataset.

**1. A real decision task whose label is the decision itself; the split is agreed (P3, P4)**

- **Claim:** the use case holds (actor: the SLF forecaster; moment: the daily bulletin; decision: the danger level),
  and the target is that published level, not a proxy.
- **Evidence:** SLF ran this model in real time in winter 2020/21 as decision support (Sec. 6.5, 6.6; claim audit
  claim 2 holds). The 2025 follow-up paper (NHESS 25:1331) reports forecasters using it as a "second opinion"
  (domain practitioner). Split: the split auditor finds the leaf `L-ORDER.windows` right, every cutoff in the empty
  summer (last train row at most 20 May, first test row at least 30 October), all 9 windows train on 52.3% or more,
  and 149 to 186 test days per window, above SPLIT-14's 33 units. The precedent checker finds the split and horizon
  warning consistent. Claim audit: 27 of 33 claims hold; the one refuted (D_tidy "identical features") is wording.
- **Rules:** USE-1 (Must), USE-5 (Must, the target the actor acts on), SPLIT-12..15, SPLIT-36.
- **Why it outranks the objections:** the objections below are fit, value and metric questions; none of them says the
  label or the split measures the wrong thing.

**2. The validity-window weather is a perfect-prognosis stand-in, not a leak of the label (P3/P4; USE-3, USE-8, LEAK-10)**

- **Claim:** the inputs are measured weather of the 24 h the bulletin covers. At 17:00 the forecaster holds a forecast
  of exactly these quantities (COSMO-1), and SLF's operational chain feeds that forecast into the same model. Training
  on observed weather and running on forecast weather is the field's standard design ("perfect prog").
- **Evidence:**
  - SLF measured the gap: forecast mode agrees with the bulletin about 70%, nowcast and forecast mode agree with each
    other 85-86% and perform "similar" (2022 Sec. 6.5; 2025 paper, via domain practitioner).
  - The look-ahead is small on our data: the blind reviewer's shift test costs 2.7 accuracy points (0.720 to 0.693);
    the builder's D-1 rows cost 0.04-0.09 macro-F1 per winter.
  - No weather column is set by a forecaster (column audit); `elevation_th`, the one bulletin field, is dropped.
  - The task gamer's direct test of look-ahead found nothing: tomorrow's weather +0.001, next two days +0.004,
    tomorrow's cross-station means +0.000.
- **Rules:** USE-3 and LEAK-10 (Must) against USE-8 (Must: write the fit). The weather is not "a part, a consequence or
  another encoding of the target"; it is the driver, and its forecast exists at the prediction point.
- **The objection (precedent checker: rain_in_australia moved such columns to D-1):** the fact that sets this case
  apart is the operational design. In rain_in_australia nobody runs the model on a forecast of the later columns;
  here the source did, and measured the two modes as equivalent. Option B (D-1) mirrors the actor worse: the forecaster
  never uses yesterday's measured weather in place of today's forecast (domain practitioner).
- **Remedy (mildest):** keep; state the prediction point as 17:00 with the measured weather standing for the forecast
  the forecaster holds; fix the two wordings the claim auditor found (COSMO-1 and nowcast both ran; nowcast quote is
  Sec. 1); quantify the gap in `fit_reason` (70% forecast-mode agreement, 85-86% between modes). Record it as a new
  case row (first perfect-prog case), which the curator must accept since USE-3 is a Must. I do not claim the
  builder's wording "prediction point at the window's end": glioma's "cross-check of a known label" bites it.

**3. The station make-up leak is real; fix it in the definition if it is strong, keep with a note if weak (P4; LEAK-10)**

- **Concession:** the task gamer's exploit is genuine and new. The source drops a station-day when the bulletin's
  critical elevation is above the station; which stations are present on a date therefore encodes the band, which is
  issued with the level. +0.061 macro-F1 (0.597 to 0.659) on all 9 splits; +0.124 with no weather at all. The column
  auditor finds the same mechanism per row: stations at or below 1900 m are present on 39% of days, and their rows are
  55.4% Low against 19.9% above 2500 m.
- **What limits it:**
  - It needs the per-station presence matrix over each test date: without it the gain falls to +0.035 (one split
    negative), and the row count per date alone gives +0.003. On top of the stronger honest model it is +0.027, negative
    on some splits. An ordinary model on the shipped columns does not get it.
  - Part of the per-row signal is climate: low stations really are more often Low.
  - It cannot be repaired from the origin: the rows below the band and their labels are not in the release.
- **Remedy ladder:** fix the definition before a note. The mildest fix: keep only stations that are almost always
  present (column auditor's option B, 2200 m and above: present on 87-94% of a winter's days; drops about 35% of rows,
  leaving about 190k), which removes most of the variable make-up. If the curator judges the residual weak, a
  `Potential leak, kept on purpose:` note with the measured gain, as the LEAK-30 tension row does for weak
  transductive leaks. Exclusion is not on the ladder: the leak is fixable or weak.
- **Decisive experiment (for the mediator):** re-run the gamer's the make-up run against the honest day-of-season model on the
  2200 m subset. If the gain falls inside the noise band (about ±0.02 per split), ship the subset; if not, the subset
  does not fix it and the note is the honest fallback.

**4. Persistence: the task is a conditions-to-level decision, not a series forecast (P2 informed by P3; TP-10, USE-10)**

- **Concession:** TP-10 leg 1 as written fails on macro-F1: persistence 0.66-0.75 against 0.53-0.62 (0 of 9 winters).
- **Why the task is still in scope:**
  - Principles: "P3 informs P2: when a scope rule seems to exclude a dataset, check how the prediction is made in
    practice and let the use case decide." SEL-10 targets "future values of a series (demand, sales or a price)". The
    target here is a regional human decision shared by the stations of a region-day, and every input is a driver of
    the same window, not a lag of the target.
  - 82% of station-days repeat yesterday's level; persistence scores 0.000 on the 17.8% of change days, where the
    shipped model scores 0.585 (domain practitioner). The value of the decision support is on those days.
  - On a proper ordinal score the model already ties persistence (RPS ahead in 4 of 9 winters).
  - The models are untuned: the gamer's honest model with day-of-season and same-day cross-station means reaches 0.641,
    closing about half the gap. ashrae_great_energy_predictor_iii was kept after a default LightGBM lost and a stronger
    one won; a tuned run is due before a TP-10 verdict (precedent checker agrees).
- **On USE-10 (previous level as a feature):** the source tested exactly that (RF1*, Sec. 6.4) and rejected it: the
  model "too strongly favours persistency" and "failed to predict the situations of increasing or decreasing avalanche
  hazard". Our data reproduces it: adding the level halves change-day accuracy (0.585 to 0.348, all 9 winters). TP-10
  leg 2 keeps the last observation when "the actor reads it"; the tool SLF built is designed not to. This is the
  curator's weighing call, not a reason to retire.
- **Remedy:** keep as shipped; put the persistence and change-day numbers in `curation_comments` with the RF1* quote;
  run the tuned paired comparison (rows with a previous day) before the verdict. A `_prev` sibling stays possible.

**5. Metric `f1_macro` is the source's deliberate criterion (P6; MET-5 over MET-6)**

- **Evidence:** "we used cross-validation maximizing the macro-F1 score" (Sec. 4.1): tuned and selected by it, reported
  on the test winters (claim audit holds). MET-5 makes that a deliberate choice; open_soil_spectral_library kept its
  tuning criterion. The bulletin publishes one hard level, and macro-F1 gives the rare, most dangerous 4-High class a
  quarter of the score (computable on every fold: at least 140 4-High rows, MET-2 holds).
- **Objection (MET-6, covertype):** the source fixes no cost, and the method gap is driven by the 4-High threshold
  (domain practitioner: 0.030 of macro-F1 from class weighting alone). That is the MET-6 tension, a Should against a
  Should; the tension row lets "one deliberate choice that suits the decision" win. covertype differs: an accuracy
  reported as the field's habit, not a tuning criterion. A weighing call for the curator; I recommend keep.

**6. The data choices follow the source and minimal preprocessing (P5, P7)**

- D_forecast (the published decision, 292,837 rows) over D_tidy (29,296 relabelled rows, 97.7% of them station-days
  already here): USE-5 and PROV-6.
- Rows the source dropped for missing values stay (minimal preprocessing); the weak-layer block missing in 2018/19
  (28%) and 2019/20 (11%) carries no label signal (missing-indicator AUC 0.496-0.498, column audit): a note, not a
  drop. The 969 low-snow 4-High rows stay: the source's filter is feature-based on the label, and applying it would make
  4-High easier on the test side too.
- Level 5 merged into 4 (source, TP-7); `elevation_th` dropped (LEAK-10). Precedent checker: consistent.
- **Remedy:** notes only (claim auditor's three rewordings; the weak-layer missing step; sentinels as published).

**7. Worth benchmarking; the small faults are cheap to fix (P6, P7, procedure)**

- Dummy 0.134, best single feature 0.434, untuned models 0.53-0.62, paper 0.70: a real, graded signal with room
  between methods (TP-2). No avalanche or snowpack task exists in the collection (PROV-4..7).
- Raw `datum` as a feature costs honest trees 0.062 (gamer flaw A); the split still runs on it. A note for
  participants, or ship day-of-season as the feature: CLEAN, cheap and safe.
- Licence (PROV-10) is unverified: the WSL policy page is a 404 and EnviDat marks `isopen: false`. I concede this is
  open; it is a question to SLF before the build, not a reason against the definition.

**Judgment record (advocate's):** Verdict: ship after changes. Validity: USE-1, USE-5 hold; USE-3/LEAK-10 kept as a
perfect-prog stand-in (curator to accept as a new case); LEAK-10 station make-up fixed by a station subset or kept with
a note, per the decisive experiment; SPLIT-12..15 hold. Value: TP-10 leg 1 to be re-run tuned and paired; TP-2 holds.
Metric: MET-5 keep. Quality: notes. Procedure: licence to confirm.

</details>

<details><summary>Critic</summary>

**Critic: slf_avalanche_danger_level (opening brief, 2026-11-27)**

**Position: do not ship as defined.** Ship only if a tuned model with the previous level clearly beats persistence on paired rows (point 1), and after the fixes in points 2 to 5. If that test fails, retire it as `crms_phragmites_cover` was retired. Points are in rank order: scope, then validity, then value, then quality.

**1. Each station's naive forecast beats every model on the declared metric (TP-10 leg 1, Must; SEL-10)**

- **Problem:** stations recur daily and the split is temporal, so this is the forecasting-like panel TP-10 covers. Leg 1 asks that "a model on the features clearly beats each entity's naive forecast ... measured by the task's declared metric". It does not.
- **Evidence:**

| Inputs (LightGBM, untuned, 9 winters) | Model macro-F1 | Persistence | Model ahead |
|---|---|---|---|
| Shipped (builder, unpaired) | 0.529-0.623 | 0.664-0.750 | 0 of 9 |
| Shipped (practitioner, paired rows, mean) | 0.595 | 0.704 | 0 of 9, behind by 0.07-0.13 |
| Shipped + previous level (paired mean / builder unpaired) | 0.723 / 0.709 | 0.704 / 0.703 | 6 of 9 (unpaired) |
| Previous day's rows + previous level (all known at 17:00) | 0.672 (paired mean) | 0.704 | 0 of 9 |

  On RPS the shipped model beats persistence in only 4 of 9 winters, so leg 1 is not met on a proper score either.
- **Precedent:** `crms_phragmites_cover` (CC 2026-11-02, Andrej, "TP-10 stays as written"): a model 1.0-1.1% ahead of a shrunk last value (0.9 SE) was too little, so `No` (`Time-series (Forecasting)`). Here the shipped model is 10-20% *behind*, a clearer fail. `ashrae_great_energy_predictor_iii` shows that a stronger model must be tried before a verdict.
- **The best counter-argument, and why it does not settle the question:** the practitioner says the model's value is on the 18% of days when the level changes (accuracy 0.585 there, persistence 0). TP-10 names the declared metric, and change-day accuracy is not that metric. Choosing a metric so that the task passes the rule is not a reason under the rule. "The label is a human decision, not a physical series" is a candidate fact for an exception. No case row records it yet, and only the curator can grant it.
- **Remedy (decisive experiment first):** add the previous level (point 2). Run a tuned GBDT and TabPFN (on a subsample) on paired rows, all 9 winters, with the SE over winters. Ship only if the model is clearly ahead. Otherwise retire (`No`, `Time-series (Forecasting)`), or the curator records the human-decision exception as a TP-10 case row. The builder's checklist marks scope "pass" while leg 1 fails; it should read "concern" until this is settled.

**2. The station's previous level is left out, against a Must (USE-10, Must; LEAK-34)**

- **Problem:** USE-10: "For a known entity, its history is legitimate: the split is temporal and the previous outcome is a feature." Yesterday's bulletin is public at 17:00 and it is the forecaster's starting point (practitioner, input table). The reason given for leaving it out is the source's aim, a level "independent of the forecasters' history" (RF1*, Sec. 6.4). That is a Should (follow the source's task), and a Should does not override a Must.
- **Precedents:** `tunisian_fraud_detection_challenge` built `previous_target` that the source lacked (2026-11-05). `rain_in_australia` kept `RainToday` and amended TP-10 leg 2 for exactly this ("the last observation ... known at the prediction point and the actor reads it").
- **Effect:** without the previous level, the benchmark ranks models on a task that a rule with no fitting beats by about 0.1 macro-F1. The scores say little about practical value.
- **Remedy:** add `previous_level` (the station's level on `datum` - 1, ordered category, missing on the first day of a station and at gaps, about 7%). Put the source's RF1* finding and the drop in change-day accuracy in the notes. Leaving it out needs a curator exception, written as one.

**3. Every input is measured after the bulletin it is labelled with (USE-3, LEAK-10, Must; USE-1)**

- **Problem:** the weather is 18:00 on `datum` to 18:00 the next day, and the profile is read at 12:00 the next day. The label is the 17:00 bulletin, or its 08:00 update inside that window (claim audit, rows 5/8/10: `forecast_initial_date` = `datum` 17:00 on 100% of rows).
- **The definition's two framings both fail a Must.** At 17:00 the inputs do not exist yet (USE-3, LEAK-10). At the window's end (the builder's wording of A) the label was published 25 h earlier, so the use case "checks the danger level ... against a model's level" is a cross-check of a known label. That is no use case (`glioma_grading`, USE-1).
- **Precedent:** `rain_in_australia` moved its after-9-am columns to D-1 although the source file held them, with ROC AUC 0.900 to 0.846.
- **What sets this case apart:** perfect prognosis. The model is trained on measured weather and run on COSMO-1 forecasts, and SLF found forecast mode about equal to nowcast mode (2025 paper, 70% agreement). That fact is real, but no record has accepted it yet, so it would be a new exception to a Must. The measured cost of the look-ahead is modest: the D-1 shift costs 0.045 macro-F1 on average (0.595 to 0.550, paired), and the task gamer's next-day rows gain nothing (+0.001).
- **Remedy (mildest):** state the prediction point as 17:00. Keep the measured window weather as a stand-in for the forecast, with a `Potential leak, kept on purpose:` note that gives the 0.045 gap and cites the 2025 paper. Record perfect prognosis as a case row for the curator to accept. If the curator does not accept it, apply the builder's option B (shift to D-1). Do not ship the "window's end" wording.

**4. Which rows exist depends on the bulletin's elevation band (LEAK-10, Must: "missingness that encodes the outcome", "pre-selection")**

- **Problem:** the source kept a station-day only where the station sits at or above `elevation_th`. That value is issued with the level and is missing on 52.7% of Low rows but on only 0.4-2.6% of the others. `elevation_th` was dropped as part of the label (LEAK-10), but the row filter it drove stays in the data. The builder's checklist marks "circular features: pass" and misses this.
- **Evidence:**
  - Stations at or below 1900 m have a row on 39% of bulletin days, stations above 2500 m on 94%. The Low share is 55.4% against 19.9% on the same days (column audit).
  - Task gamer, all 9 shipped splits: the date's station make-up adds +0.061 macro-F1 (+0.023 to +0.087, positive on 9 of 9, against noise of about ±0.02). The make-up alone, with no weather, adds +0.124.
  - `elevation_station` alone separates Low from the rest with AUC 0.58-0.78 per test winter, partly through the selection.
- **Effect:** both a row-wise model and a participant are rewarded for reading the bulletin through the row population. A deployed model predicts for every station and cannot see which stations the bulletin excluded.
- **Remedy (mildest that works):** the filtered rows are not released, so a full repair is impossible. Options:
  - (a) keep only stations above about 2500 m, which are present on 94% of days. This removes most of the selection. The row loss is not measured (a 2200 m cut drops about 35%, column audit), so measure both what is kept and what the gamer's make-up run still gains.
  - (b) keep all rows with a `Potential leak, kept on purpose:` note giving +0.061 and the presence-by-elevation table.

  Ask the curator to choose. Not silence: today the notes say nothing about this.

**5. `f1_macro` mostly scores the 4-High threshold (MET-6, MET-8, Should, against MET-5, Should)**

- **Evidence:** LightGBM with balanced class weights beats plain LightGBM on macro-F1 in 8 of 9 winters (0.622 against 0.595). The whole gap is the 4-High F1 (0.394 against 0.274; 0.12 / 4 = 0.030). On a proper score the two are tied (RPS 0.068 and 0.068; log loss 0.639 and 0.642). The 4-High class has 140-755 test rows a winter. It is also not the paper's class: the 969 low-snow 4-High rows the source removed are 15.8% of ours (claim audit), so the score does not carry the source's meaning (MET-2). The 2025 operational paper reports agreement and MAE on the expected level, not macro-F1.
- **Precedent:** `covertype` (Lennart 2026-10-21): a deliberate hard-label paper metric gave way to the `log_loss` fallback. The forecaster reads probabilities and the expected level (practitioner). No v0.2 definition declares `f1_macro` yet.
- **Remedy:** `log_loss`. The TP-10 test in point 1 should then also be run on log loss, against a calibrated persistence (yesterday's level with probabilities per level fitted on the training side).

**6. Notes that are wrong or missing (writing; CLEAN; PROV-6)**

- D_tidy "with identical features" is refuted. In D_forecast `elevation_station` is rounded to 100 m, and it agrees with D_tidy on 6.8% of matched rows. D_tidy also has 5 more columns.
- "In operation drove the same model with COSMO-1" leaves out that the operation ran a nowcast too (Sec. 6.5). The nowcast quote is from Sec. 1, not Sec. 4.
- The weak-layer block (11 flags and indices, plus `Pen_depth` and `min_ccl_pen`) is missing for 31 stations a whole winter in 2018/19 (28% of rows) and for 13 in 2019/20 (11%), against at most 2.5% before. These are two of the nine test windows. The notes do not say so.
- Raw `datum` as a numeric feature costs an honest untuned model 0.062 macro-F1 against day-of-season (task gamer). Add a sentence for participants; no change to the definition.
- **Remedy:** reword these four in `curation_comments`; no change to the task.

**7. The licence is unverified and the record is marked not open (PROV, procedure)**

- **Evidence:** EnviDat gives `license_id` `wsl-data` and `isopen: false`. The policy URL redirects to a 404, and no text of the terms was found (claim audit, builder).
- **Effect:** redistribution in the benchmark is not confirmed.
- **Remedy:** obtain the WSL Data Policy text, or ask SLF/EnviDat, before shipping. Until then the record keeps "cannot verify".

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate: slf_avalanche_danger_level (rebuttal, 2026-11-27)**

**Summary:** I concede points 3, 4, 6 and 7. Their remedies are close to my brief's, so the open differences are small:
what the cut-off elevation is in point 4 and which wording to use in point 3. I dispute two things: point 1's "retire
if the test fails", and point 2's claim that USE-10 forces `previous_level` into this task. On point 5 I concede part:
I keep the metric, and I adopt the critic's calibrated-persistence test. No new facts came up, so I add no new points.

**Point 1 (TP-10 leg 1): I concede the test, and dispute the retirement as the only outcome**

- **Conceded:** leg 1 as written fails on the shipped model, by 0.07-0.13 macro-F1 on paired rows in 0 of 9 winters.
  The builder's checklist "scope: pass" should read "concern". The decisive experiment is the critic's: a tuned GBDT
  and TabPFN on paired rows over 9 winters, with the SE over winters.
- **Disputed: whether `previous_level` must be in that run.** Run the test both with and without it.
  - With the level added, the model's change-day accuracy falls from 0.585 to 0.348, lower in all 9 winters
    (practitioner). A model can then pass leg 1 by echoing persistence. That passes the rule and empties the task. The
    source measured this (RF1*, Sec. 6.4: "failed to predict the situations of increasing or decreasing avalanche
    hazard").
  - Leg 1 is meant to show that the features carry more than the series. A run without the level tests that directly.
- **Disputed: "otherwise retire" as the default.** By the remedy ladder, exclusion comes after a documented exception.
  The fact that sets the case apart exists, and the critic grants it is "a candidate fact": the target is a human
  decision shared by the stations of a region-day, not a future value of a physical series (SEL-10 lists "demand,
  sales or a price"). Principles also say "P3 informs P2: ... let the use case decide".
- **crms_phragmites_cover differs.** There, the target is a measured physical cover. Its last value is the series
  itself, and the model added nothing beyond it. Here the model is right on 58.5% of the change days, where persistence
  is right on none.
- **What follows:** if the tuned runs still fail leg 1, the curator must either grant the human-decision exception as
  a TP-10 case row or retire. That is the curator's call; it is not settled for retirement.

**Point 2 (USE-10, previous level as a feature): disputed**

- **The Must's scope.** The TP-10 leg 2 amendment of 2026-10-26 is the curator's own reading of how USE-10 applies to
  a panel: the last observation "may stay when it is known at the prediction point and the actor reads it". That is
  permission, conditioned on the actor. It is not an order to construct the column.
- **Who reads it here.** In this use case the reader is a decision support built to be independent of the bulletin
  (source, Sec. 6.4). USE-1 (Must, rank P3, above the P4 leak rules) checks every column against the use case. A column
  that makes the tool echo the forecaster fails that check: change-day accuracy halves.
- **The precedents differ.**
  - tunisian_fraud: a past fraud label is evidence about the entity.
  - rain_in_australia: RainToday is a measurement.
  - Here: yesterday's level is the same forecasters' earlier judgement of the same region. It carries their known bias
    (they over-forecast by about one level against nowcasts, source introduction) into the input.
- **What I concede:** this is a conflict between rules, not a settled one. If the curator reads USE-10 literally, the
  remedy is a `_prev` sibling or an added column, not retirement. I recommend keeping the task as shipped, writing the
  persistence numbers and the RF1* quote into the notes, and recording the departure as the curator's decision.

**Point 3 (the timing): conceded, and the remedies now match**

- The critic's remedy is the one in my brief:
  - state the prediction point as 17:00;
  - treat the measured weather as perfect-prog's stand-in for the forecast;
  - add a perfect-prog case row for the curator, with option B as the fallback;
  - drop the "window's end" wording.
- I also accept its 0.045 paired cost (0.595 to 0.550) for the note.
- On the label: a note under `Potential leak, kept on purpose:` or a line in `fit_reason`; either serves.

**Point 4 (station make-up): conceded**

- Mine was a 2200 m cut, the critic's 2500 m. Measure both, for the share of rows kept and for the gain from the
  gamer's make-up run (presence). Choose the lowest cut whose gain falls inside the noise (about ±0.02 per split).
  If no cut does, keep all rows with the note.
- I agree the builder's "circular features: pass" missed this, and that saying nothing is not an option.

**Point 5 (metric): partly conceded, keep `f1_macro`**

- **Conceded:**
  - The method gap from class weighting is almost all 4-High (0.030).
  - The 969 low-snow 4-High rows make our class differ from the paper's. That belongs with issue 5 (rows), as the
    claim auditor said.
  - The critic's calibrated persistence on log loss is a good extra test for point 1, and I adopt it.
- **Disputed:**
  - MET-5 against MET-6 is a tension between two Shoulds. Its row lets "one deliberate choice that suits the decision"
    win, and that is what this is: the source tuned and selected by macro-F1 (Sec. 4.1), and the bulletin publishes one
    level. covertype's accuracy was a reported habit (MET-6 lists it among "proposed" cases), not a tuning criterion.
    open_soil_spectral_library kept its tuning criterion.
  - Equal weight for the rare, most dangerous class is part of why the source chose macro-F1. That is not the same as
    a threshold a method happened to pick.
- **What follows:** a weighing call for the curator. I recommend `f1_macro`; `log_loss` is the stated alternative.

**Points 6 and 7 (notes, licence): conceded**

- The four rewordings match the claim and column audits. My brief listed the same ones.
- The licence stays "cannot verify" until SLF or EnviDat confirms it. This holds up the build, not the definition.

</details>

<details><summary>Critic rebuttal</summary>

**Critic: rebuttal to the advocate (slf_avalanche_danger_level, 2026-11-27)**

I concede four of the advocate's seven points, agree on the remedy for one more, and dispute two. On the disputed ones we
agree on the decisive experiment and disagree only on what follows if it fails.

| Advocate's point | Answer | Rule that decides |
|---|---|---|
| 1. Real decision task, label = decision, split agreed | **concede** | USE-1, USE-5, SPLIT-12..15 |
| 2. Perfect-prognosis stand-in, prediction point 17:00 | **concede the remedy** (same as my point 3) | USE-3 / LEAK-10 (Must), new case row for the curator |
| 3. Station make-up leak | **agree, one amendment** | LEAK-10 (Must) |
| 4. Persistence: in scope; no previous level | **dispute** | TP-10 (Must, as written), USE-10 (Must) |
| 5. Keep `f1_macro` | **dispute, but it is a weighing call** | MET-5 against MET-6 / MET-8 / MET-2 |
| 6. D_forecast, kept rows, merges, notes | **concede** | USE-5, minimal preprocessing |
| 7. Worth benchmarking; `datum`; licence | **concede** (licence open on both sides) | TP-2, PROV |

**Point 2: agreed**

We both now ask for the same thing:

- the prediction point stated as 17:00;
- the measured weather kept as a stand-in for the forecast, with the gap quantified;
- a new case row that the curator must accept, because USE-3 is a Must;
- not the "window's end" wording (glioma).

One condition remains: if the curator does not accept perfect prognosis, the fallback is the D-1 shift (option B), not
"keep anyway".

**Point 3: agreed, with one amendment**

The advocate's decisive experiment is right: re-run the make-up run against the honest day-of-season model on a station subset.
Run it at two cut-offs, not one:

- **2200 m and above** still leaves stations present on 87% of days, against 94% above 2500 m (column audit). A make-up
  that varies on 13% of days may still carry the band.
- **2500 m and above** as the second cut-off.

Ship the lowest cut-off whose gain falls inside the ±0.02 noise band. If neither does, keep all rows with the
`Potential leak, kept on purpose:` note.

I accept the advocate's limit: an ordinary row-wise model gets only part of the gain. Two qualifications:

- `elevation_station` alone reaches AUC 0.58-0.78 on Low against the rest. That is a row-wise channel, part climate and
  part selection.
- A note with numbers is still owed even if no subset is shipped.

**Point 4: disputed**

1. **"P3 informs P2" does not displace TP-10 here.**
   - TP-10 is the specific rule for exactly this structure: "a panel with one series per entity (a meter, a store,
     **a station**, a coin)". Its leg 1 is measured "by the task's declared metric".
   - The curator applied it "as written" on 2026-11-02 (`crms_phragmites_cover`). That case was retired with the model
     1.0-1.1% *ahead* of a naive forecast. Here the model is 0.07-0.13 *behind* on all 9 winters.
   - "The label is a human decision, not a series" is the best candidate for an exception. It is a fact for the curator
     to accept as a new TP-10 case. It is not a reading that makes the rule pass.
2. **Change-day accuracy and RPS are not the declared metric.**
   - Choosing the score on which the task passes the rule is the move TP-10's wording closes.
   - RPS ahead in 4 of 9 winters is not "clearly beats" by any reading.
3. **The gamer's 0.641 does not close the gap.**
   - It is still 0.06 below persistence's 0.704, and that comparison is unpaired, with persistence on 92% of rows.
   - The gamer says its same-day cross-station means are "somewhat contaminated" by the make-up leak.
   - I agree that a tuned run is due (ashrae). It is the test, not a pass.
4. **USE-10 and the RF1\* finding.**
   - The source rejecting the previous level is the source's design aim, a Should. USE-10 is a Must, and the
     precedents (tunisian, rain_in_australia) added the history column the source lacked.
   - TP-10 leg 2 keeps the last observation when "the actor reads it". The actor is the forecaster, who reads
     yesterday's bulletin as "my starting point" (practitioner's input table). The SLF tool is not the actor.
   - The drop in change-day accuracy (0.585 to 0.348) is what an untuned model does when it optimises the declared
     metric on persistent data. It is a reason to report change-day numbers, not to withhold an input the actor holds.
5. **The difference between us is the default if the tuned, paired test fails.**
   - The advocate keeps the task with notes.
   - The precedent (`crms_phragmites_cover`, CC 2026-11-02, Andrej) and the Must say: retire (`Time-series
     (Forecasting)`), unless the curator records the human-decision exception.
   - The test should run both with and without `previous_level`. Without the level the task fails USE-10. With it,
     untuned, the model is 2.7% ahead (0.723 against 0.704), a little more than crms's 1.1%, so the SE over winters
     decides.

**Point 5: disputed, a weighing call**

- I accept the advocate's distinction from covertype: here macro-F1 is a tuning criterion, not a reported habit, so
  MET-5 has a real claim.
- Two facts still weigh against it:
  - The method gap it measures is the 4-High threshold. Balanced weights add +0.030, entirely from 4-High, while RPS
    and log loss tie.
  - Our 4-High class is not the paper's: 15.8% of it is the rows the source filtered out (MET-2, same meaning).
- **New consequence (no new point):** TP-10 is scored on the declared metric, so the metric decision must come before
  the scope test. Under `log_loss`, persistence needs calibrated probabilities to be scored at all.
- I keep `log_loss` as my recommendation and leave the call to the curator.

**Points 6 and 7: conceded**

- Point 6: the notes, the weak-layer missing step and the kept rows are as the advocate says.
- Point 7: the advocate agrees the licence is open. Both briefs ask that it be confirmed with SLF or EnviDat before the
  build.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

I ran no new experiment: the devil's advocate's runs reproduce the recorded numbers (C 0.587 against 0.589; C + level
+0.000 to +0.007 against +0.003), and no fact is in dispute. The open point is a weighing, not a fact.

**Recommendation:** the retirement does not stand on its own. It holds only while issues 3 B (level out) and 4 A
(`f1_macro`) hold together, and issue 4 cited a fact that is now false. One issue for the curator: reopen 3 and 4 as
a pair.

**Rulings on the past decisions**

| # | Decision | Ruling | Why |
|---|---|---|---|
| 1 | C: issue-time inputs | **stands** | Re-run (0.587 vs 0.589). The source's other timing (perfect prognosis) scores about 0.07 of the coming day's measured weather that no forecaster holds at 17:00 (USE-3 Must, LEAK-10). |
| 2 | B: all rows, protocol line | **stands** | Not re-run; moot while retired. It applies again if the task returns. |
| 3 | B: level not a feature | **reopen (with 4)** | TP-10 leg 2 allows the last observation the actor holds (amended on rain_in_australia). The first mediator and the recommendation wanted it added. Alone it changes nothing (macro-F1 ties), with `log_loss` it passes. |
| 4 | A: `f1_macro` | **reopen (weakened)** | One of its three grounds, "the TP-10 verdict is the same under both metrics", was measured on the old inputs. On issue-time inputs with the level: macro-F1 +0.007 ± 0.010 (5/9), log loss -0.081 to -0.091 ± 0.007 (9/9). MET-5 still holds, but MET-6 cuts against it (below). |
| 5 | A: licence as stated | **stands** | EV-4; moot. |
| 6 | C: retire | **reopen (follows 3 + 4)** | It stands on 3 B + 4 A (devil's advocate: no feature set or decision rule clearly beats persistence on macro-F1, best +0.010 ± 0.008 on all rows). Under 3 A + 4 B leg 1 passes clearly. |
| 6-B | B not taken | **stands** | A skill score ranks the same as macro-F1. Change-day macro-F1 picks test rows by the label. The record gives no reason for this; the reason is the devil's advocate's finding 2. |
| H | one winter, 9 windows | **stands** | Not argued. |

**The metric on its own grounds (before reading TP-10)**

TP-10 judges leg 1 "by the task's declared metric", so the metric has to be settled on MET grounds first. Choosing it
so the task passes would game the rule.

* **For `f1_macro`:** MET-5. The source tuned and selected by macro-F1 (Sec. 4.1), and the bulletin publishes one level.
* **For `log_loss`:** MET-6 lets a threshold metric come from a paper only when the source fixes the decision (a
  threshold, a k or costs) and the task acts on hard decisions at that point. Macro-F1 fixes no threshold or cost. The
  actor of the use case is the forecaster, who uses the model as decision support and, by the record's own issue 4
  Background (2025 paper), "read[s] the model's class probabilities and the expected level". The hard level is the
  forecaster's output, not the model's. MET-8 then prefers the probabilities. In round 1 the critic and the domain
  practitioner took `log_loss`, and the first mediator called it a weighing.

Both readings are defensible. That is the bar: a second curator could reasonably decide otherwise, and the choice
decides the verdict.

**Issue for the curator**

**Title:** Add yesterday's level and score `log_loss` (reopen issues 3 and 4 together), so the task returns?

* **Reopens:** issue 3 (B, Andrej, 2026-12-09), issue 4 (A, Andrej, 2026-12-09) and therefore issue 6 (C, Andrej,
  2026-12-12).
* **Experiments (recorded vs second round):** paired rows, 9 windows, LightGBM with 4 configurations

  | Inputs | Macro-F1 vs persistence 0.704 | Log loss vs calibrated persistence 0.545 | Accuracy vs 0.822 |
  |---|---|---|---|
  | issue-time inputs (recorded) | -0.115 ± 0.013 (0/9) | not measured; now +0.129 (0/9) | 0.693 |
  | + level (recorded) | +0.003 ± 0.010 (6/9) | not measured | - |
  | + level (second round, log-loss pick) | -0.018 (2/9) | **-0.081 ± 0.007 (9/9)**, about 15% of persistence's loss | 0.833 (+0.011, 8/9) |
  | + level + trailing summaries | +0.003 ± 0.010 (tuned rule) | -0.083 ± 0.007 (9/9) | 0.825-0.833 |

* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | A | Stay retired (implemented) | 3 B, 4 A, 6 C; issue 4's evidence corrected | the source's metric and feature set; no model clearly beats persistence on them | the verdict rests on a metric choice whose stated tie-breaker was wrong; loses the only avalanche task |
  | B | Return the task: level as a feature, `Metric.fallback("log_loss")` naming macro-F1 as the original | rebuild, dataset check, re-test TP-10 on the shipped build | MET-6/MET-8: the forecaster reads probabilities; TP-10 leg 2 allows the level (rain_in_australia); leg 1 margin 12 SE, 9/9, larger than ashrae's (about 8%) | departs from the source twice (metric, feature set); the source rejected the level for favouring persistence (Sec. 6.4); change-day accuracy only 0.16-0.19 |
  | C | Level as a feature, keep `f1_macro` | - | the source's metric | ties persistence: fails leg 1, same verdict as A |

* **Recommendation:** B, narrowly. MET-6 as written does not support a threshold metric here: the source fixes no
  threshold or cost, and the model's reader uses probabilities. With MET-8's metric, the level that leg 2 explicitly
  allows passes leg 1 clearly and consistently, as rain_in_australia did. A, if you weigh the source's deliberate
  criterion and its rejection of the level higher. If B: before shipping, measure where the log-loss gain sits (change
  days vs stable days) and write issue 2's protocol line back into the definition.
* **Reflection:** evidence went stale. The cross-issue fact (TP-10 under both metrics) was measured before issue 1 C
  moved the inputs and was never measured again. Issue 6 then offered no option that combined 3 A with 4 B. Rule gap
  (devil's advocate): TP-10 should say that while the metric is open, leg 1 is reported under each candidate metric
  and the metric is decided on MET grounds first.

**Text fixes (no decision)**

* Issue 4's evidence line "The naive-forecast test of issue 3 gives the same verdict under both metrics" holds only
  for the old inputs. Cover this in the new issue's Reopens/Experiments, and do not edit the closed issue.
* Review text "On the shipped features, leg 1 fails on both metrics" and "The TP-10 verdict is the same under both
  metrics, so this choice is independent of issue 1" (first panel) are old-input statements. Mark them as such.
* The retirement CC line "adding that level only ties it" should read "only ties it on macro-F1 (on log loss it beats
  calibrated persistence, -0.083, 9 of 9)".
* Issue 6 gives no reason for not taking B. Add the devil's advocate's finding 2: a skill score ranks the same as
  macro-F1, and change-day scoring selects test rows by the label.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Verdict:** the retirement (issue 6 C) stands on the declared metric. A stronger attempt than the first round's
(more features that TP-10 leg 2 allows, a decision rule tuned for macro-F1, an all-rows naive forecast) still only
ties persistence. One fact behind the retirement no longer holds. On the issue-time inputs, `log_loss` with
yesterday's level passes leg 1 clearly (-0.083 ± 0.007, 9 of 9 windows). Issue 4 kept `f1_macro` partly because "the
TP-10 verdict is the same under both metrics", and that was measured on the old inputs. So the retirement rests on two
decisions together: issue 3 B (level out) and issue 4 A (`f1_macro`). Nobody weighed them as a pair after the inputs
moved.

The data is the issue-time build of 2026-12-09; its labels match the source's raw forecast-mode file on 100% of rows in
every window. Model: LightGBM, 4 configurations per window (31 or 127 leaves, with or without balanced weights),
early stopping on the last training winter, then a refit. Three picks: the best macro-F1 by argmax; the best macro-F1
with class multipliers tuned on the validation winter (the "tuned rule"); the best validation log loss.

**The decisive experiment**

The question: can any model on inputs held at the 17:00 issue clearly beat each station's level of the day before?
Scores are on the paired rows (92%, as recorded) and on all rows. On all rows, the naive forecast falls back to the
region's level of the day before, then the station's last level. Difference = model minus persistence, ± SE over
the 9 windows, with the number of windows the model is ahead.

| Inputs | Pick | Macro-F1, paired | vs persistence 0.704 | Macro-F1, all rows (naive 0.668) | Accuracy, paired (naive 0.822) | Log loss, paired (calibrated persistence 0.545) |
|---|---|---|---|---|---|---|
| issue-time as shipped (C) | argmax | 0.587 | -0.117 ± 0.014 (0/9) | -0.108 (0/9) | 0.693 | 0.674, +0.129 (0/9) |
| C + yesterday's level | argmax | 0.704 | +0.000 ± 0.009 (5/9) | -0.005 (4/9) | 0.824 | - |
| C + level | tuned rule | 0.710 | +0.007 ± 0.010 (5/9) | +0.006 (6/9) | 0.823 | - |
| C + level | log-loss pick | 0.686 | -0.018 (2/9) | -0.016 (2/9) | 0.833 (8/9) | **0.464, -0.081 ± 0.007 (9/9)** |
| + trailing summaries (change D-2 to D-1, run length) | tuned rule | 0.707 | +0.003 ± 0.010 (5/9) | +0.004 (5/9) | 0.825 | 0.462, -0.083 ± 0.007 (9/9) |
| + yesterday's bulletin around the station (region's level, all-station shares) | tuned rule | 0.703 | -0.001 ± 0.011 (4/9) | +0.007 (5/9) | 0.823 | 0.455, -0.090 ± 0.006 (9/9) |
| + weather change since the last bulletin (65 deltas) | tuned rule | 0.706 | +0.002 ± 0.011 (5/9) | +0.010 ± 0.008 (6/9) | 0.826 | 0.453, -0.091 ± 0.006 (9/9) |

The recorded numbers reproduce: C 0.587 against the recorded 0.589, and C + level +0.000 to +0.007 against the
recorded +0.003. Change-day accuracy is 0.16 to 0.19 for every model with the level and 0.47 without it.

What it shows:

* **Macro-F1, the declared metric:** no model clearly beats persistence. The best is +0.010 ± 0.008 on all rows (6 of
  9 windows). The added features carry nothing beyond the level: the region's level of the day before, which needs
  `sector_id` (a column the definition drops), adds -0.004 to +0.004. A tuned decision rule adds at most +0.007. This
  matches crms_phragmites_cover (1.1% ahead, 0.9 SE, retired).
- **Accuracy:** at most +0.013 (9 of 9), which is small. It agrees with the field: the source's RF1* (the level plus the
  inputs of the coming 24 hours) reached 0.82 accuracy (NHESS 22:2031, Sect. 5.6, Table 3b), the same as persistence's
  0.822. The source never reports a persistence baseline (TP-11: the field's number is in line with ours).
* **Log loss:** with the level, the model beats calibrated persistence in 9 of 9 windows. The difference is -0.08 to
  -0.09, 12-15 SE, about 15% of persistence's loss. That is "clearly" by the precedents (ashrae about 8% and
  rain_in_australia, both kept). Without the level it is +0.129 (0 of 9).

**Overlooked problems confirmed**

**1. The metric decision (issue 4 A) rests on a fact that the input change (issue 1 C) made false, and it decides the
retirement.**

* **Evidence:** the record's issue 4 lists among its evidence "TP-10 verdict same under both metrics". That was
  measured on the old inputs: there the model was behind without the level and ahead with it, on both metrics. On the
  issue-time inputs the table above shows something different. With the level, macro-F1 ties (+0.000 to +0.010) and
  log loss passes (-0.081 to -0.091, 9 of 9). Issue 4 was signed on 12-09, the same day the inputs moved. Issue 6
  offered A (ship), B (score against persistence) and C (retire). No option was "add the level and score log loss",
  and log loss on the issue-time inputs was never measured.
* **Effect:** under TP-10 as written ("measured by the task's declared metric"), the verdict depends on which metric is
  declared. With the level out (issue 3 B), it fails on both metrics.
* **Options:**
  * **(a) Keep the retirement (as implemented).** The source chose macro-F1 deliberately (MET-5). With the level, a
    log-loss task mostly scores how well a model calibrates around yesterday's bulletin: change-day accuracy 0.16 to
    0.19, the "too strongly favours persistency" result that made the source reject RF1* (Sect. 6.4).
  * **(b) Reopen issues 3 and 4 together: add the level (TP-10 leg 2 allows it, since the forecaster holds it at
    17:00) and declare `log_loss` (MET-8 fallback).** The critic and the domain practitioner asked for `log_loss` in
    round 1. Pro: leg 1 passes clearly, and the only avalanche task stays in the benchmark. Con: the task departs from
    the source twice (its metric and its feature set), and what it ranks is mostly calibration of the transition from
    yesterday's level. The round-1 change-day log loss (old inputs: model 1.41 against persistence 2.23) suggests part
    of the gain sits on change days, but that split was not measured on the issue-time inputs.
* **Recommendation:** (a). Choosing a metric so that a task passes a scope rule is the kind of choice the rule should
  not reward. The source's metric fits the published hard level. And the use case the advocate defended (a tool for
  the change days) is the one the level-plus-log-loss task does worst. The curator should still see that (b) exists
  and why it was not taken. Today the record reads as if no form of the task passes.
* **Reflection:** evidence went stale. A cross-issue fact (the TP-10 result under both metrics) was measured once and
  never measured again after a decision that changed the inputs. A rule gap sits behind this. TP-10 says "by the
  declared metric", but it does not say what to do when the metric itself is still open. It could say: "when the
  metric is undecided, report leg 1 under each candidate metric, and decide the metric on its own grounds (MET-5 to
  MET-8) before reading leg 1."

**2. Option B of issue 6 ("score against persistence") would not have saved the task in either form it was offered.**

* **Evidence:** this is a fact of the metrics, not a run. A skill score over persistence (model macro-F1 minus
  persistence macro-F1 on the same window) shifts every model by the same constant per window. It ranks models exactly
  like macro-F1, and every model still sits at or below 0. The other form, macro-F1 on change days only, scores the
  rows whose label differs from yesterday's. A participant can tell those rows apart only by the target, which no
  deployed model knows at 17:00. That is a test subset selected on the outcome. Persistence then scores 0 by
  construction, and the model is asked "which other level", not "will it change".
* **Recommendation:** none needed. Not taking B was right, though the record gives no reason. If the change days are
  ever wanted, the honest form is a scoring column that weighs rows by a change known in advance, which does not
  exist.
* **Reflection:** a question nobody asked. The option table listed B's cost (a metric the source did not use) but not
  that it conditions the test on the label.

**Looked at and found sound:**

* Label alignment: the parquet's level equals the raw file's (level 5 merged into 4) on 100% of rows.
- Label timing: where an 08:00 update exists, the label is the update issued the morning after the 17:00 prediction
  point (Sect. 3.1.1, Fig. 4). It changes the level in under 3% of cases, and the definition's notes already say so.
  It does not change the persistence comparison, because yesterday's label is final before 17:00 either way.
* Persistence scored on 92% of rows: an all-rows naive forecast (fallback to the region's level, then the station's
  last level) scores 0.668, and the best model ties it on all rows too (+0.010 ± 0.008).
* The dropped `sector_id`/`warnreg`: the region's level of the day before adds nothing measurable.
- Only one model family: still true here (LightGBM only, more configurations and decision rules than round 1). TabPFN
  cannot take 270k training rows unsampled, and no GPU run was made. This remains a question, not a finding. The
  ceiling the source reports (RF1* at 0.82 accuracy with the inputs of the coming day) makes a clear win unlikely.

**Decisions on trial**

| # | Decision (who, when) | Case against | My test | Recorded / mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 6 | C: retire, `Time-series (Forecasting)` (Andrej, 12-12) | a stronger model with leg-2-allowed inputs and a tuned decision rule beats persistence; or the metric decides | 5 feature sets × 3 picks, 9 windows | +0.003 ± 0.010 / best +0.007 ± 0.010 paired, +0.010 ± 0.008 all rows; log loss -0.083 (9/9) | **stands** on `f1_macro`; rests on issues 3 B + 4 A together (finding 1) | TP-10, SEL-10 |
| 6-B | B not taken (score against persistence) | a skill score or change-day macro-F1 keeps the task | metric reasoning | - | **stands** (B ranks the same, or conditions on the label) | MET-1, LEAK-10 |
| 4 | A: `f1_macro` (Andrej, 12-09) | `log_loss` (MET-8), the critic's and practitioner's choice; its cited "TP-10 same under both" is now false | log loss on issue-time inputs | "same" / differs: F1 ties, log loss -0.083 (9/9) | **weakened** (the reason went stale; the MET-5 ground still holds) | MET-5, MET-6, MET-8 |
| 3 | B: level not a feature (Andrej, 12-09) | the forecaster holds it at 17:00 (USE-10, TP-10 leg 2) | C + level | 0.707 / 0.704-0.710 | **stands** for the verdict: with or without the level, macro-F1 does not pass; moot after retirement. Its exception case rows were never written; correctly so, since nothing ships | TP-10 leg 2, USE-10 |
| 1 | C: issue-time inputs (Andrej, 12-09) | B, perfect prognosis: the source's operational design, forecast mode ≈ nowcast mode (85-86%); with the level it passed (+0.045, 9/9) | reproduced C (0.587 vs 0.589); B not re-run | 0.630 vs 0.560 recorded | **stands**: B scores the coming day's measured weather (about 0.07 of the score), which no forecaster holds at 17:00 (LEAK-10, USE-3 Must); the source's own nowcast used the previous 24 h | USE-3, LEAK-10 |
| 2 | B: keep all rows, protocol line (Andrej, 12-12) | 2200 m cut | not re-run | - | **stands**, moot after retirement | LEAK-10 |
| 5 | A: licence as stated (Andrej, 12-09) | ask SLF first | - | - | **stands** (EV-4), moot | PROV-10 |
| H | one winter, 9 windows, no gap (Andrej, 12-09) | two-winter source test | - | - | **stands** | SPLIT-12..15 |
| unargued | `sector_id`/`warnreg` dropped | the region's yesterday level as input | region feature | - / -0.004..+0.004 | **stands** | - |
| unargued | persistence scored on 92% of rows | unfair against the model | all-rows naive with fallback | - / model ties on all rows | **stands** | TP-10 |

**Issue 4 (weakened)**

* **Case:** the decision cites three grounds: MET-5 (the source's criterion), balanced weights not helping log loss,
  and "TP-10 the same under both metrics". The third is false on the inputs that were finally shipped.
* **Options:** A `f1_macro` (implemented; the task stays retired). B `log_loss` together with issue 3 A (the level as
  a feature): leg 1 passes, -0.083 ± 0.007, 9 of 9; the task returns, ranking calibration around yesterday's level.
* **Recommendation:** A, with the record corrected. Issue 4's evidence line should say that on the issue-time inputs
  the TP-10 result differs between the metrics, and that `f1_macro` was kept on the MET-5 ground alone.
* **Reflection:** evidence missing after an input change. The fact was measured before issue 1 C and never measured
  again.

</details>

<details><summary>Third round 2026-12-13: Mediator</summary>

Read: every fresh-panel report (claim, column and split auditors, domain practitioner, precedent checker, devil's
advocate, blind reviewer, task gamer), the advocate and the critic with their rebuttals, the record's review (Main
points, Horizon, first split audit) and the definition.

**Recommendation: ship after text fixes.** No curator issue. Every decision stands. The fixes are words and stale
numbers only, handed to the editor.

**Facts first**

The two sides disagree on no fact: the advocate and the critic cite the same numbers, and each concedes the other's
text fixes. One fact was open: whether a `days_since_previous_row` feature (the column auditor's option B, which
separates the causes of a missing `previous_level`) gains anything. The debate agreed on a bar: a curator issue only
if the gain is at least 2 SE and in at least 7 of 9 windows, otherwise a note.

**Decisive experiment.** One run per window, with the protocol of the shipped model as the devil's advocate
reproduced it: LightGBM, 4 configurations, early stopping on the last training winter, picked by log loss, refit on
all training rows, `datum` as day of season. The feature: days since the station's previous row in the same winter
(missing on the winter's first row).

| Rows (mean of 9 windows, log loss) | Shipped | + `days_since_previous_row` | Difference ± SE | Windows ahead |
|---|---|---|---|---|
| All test rows (the scored metric) | 0.5203 | 0.5205 | +0.0001 ± 0.0007 | 3 of 9 |
| Rows with a previous level | 0.4640 | 0.4646 | +0.0006 ± 0.0005 | 4 of 9 |
| Rows without one (mean 1,212 a window) | 1.1738 | 1.1715 | -0.0024 ± 0.0111 | 4 of 9 |
| Network-gap rows (899 in all test windows; 5 windows have any) | 1.7456 | 1.7541 | +0.0086 ± 0.0401 | 3 of 5 |
| First row of a winter (~118 a window) | 1.2171 | 1.2269 | +0.0098 ± 0.0220 | 4 of 9 |

The shipped model reproduces the recorded figures exactly (0.520 all rows, 0.464 paired). The same configuration was
picked in 9 of 9 windows for both variants. Per-window differences on all rows run from -0.0036 to +0.0022.

**Result: no gain.** The feature is ahead in 3 of 9 windows, at 0.2 SE. That is far below the agreed bar (2 SE, 7 of
9), so option B is **not an issue**. It is a note: the column stays as published, and the note on a missing value is
corrected (option A, a text fix). The other causes already carry their signal through the station's other columns,
and the network-gap rows are too few (0.8% of rows) to move the score.

**Past decisions**

| # | Decision | Verdict | What was tried |
|---|---|---|---|
| horizon | one winter, nine windows, no gap (12-09) | **stands** | blind tree walk reaches `L-ORDER.windows`; every window trains on at least 50% (2010/11 would be 47.6%); newest winter complete; no label crosses a cutoff; a monthly refit gains only -0.0023 log loss (9 of 17 months) (split auditor) |
| 1 | C: issue-time inputs (12-09) | **stands** | blind reviewer found the one-day lag on 100% of rows from the raw CSV; the claim auditor confirms it on every row; the task gamer finds only the stated last hour |
| 2 | B: all rows, protocol line (12-12) | **stands** | the make-up channel needs other test rows, so it is no leak under amended LEAK-9; the scored-row selection is stated; no new fact |
| 3 | A via 7: `previous_level` as a feature | **stands** | construction exact on 271,691 of 271,691 rows, known at 17:00, no cross-winter reads (column, split auditors); USE-6 (amended), TP-10 leg 2; the 16% vs 47% change-day figure is an alarm-rate difference: change-detection AUC 0.740 with the level vs 0.699 without (domain practitioner) |
| 4 | B via 7: `log_loss` fallback, macro-F1 named | **stands** | MET-6 (no threshold or cost), MET-8; grounds predate issue 7 and do not cite the leg (precedent checker); RPS ranks the three candidates as log loss does (0.0452 < 0.0515 < 0.0718). One stated ground is overstated ("reads the class probabilities"): a text fix |
| 5 | A: licence as stated | **stands** | EV-4: one-line note; precedents london_passenger_mode_choice, pump_it_up_tanzania_water_points |
| 6 | C retire, undone by 7 | **stands** (undone) | follows 7; macro-F1 tie is reported as the amendment asks |
| 7 | B: return the task | **stands** | three independent series-only tests: best series forecast 0.539-0.550, shipped model ahead by -0.076 to -0.083 in 9 of 9 windows (devil's advocate, precedent checker, claim auditor); 15% relative lead, with the kept precedents (rain_in_australia), not crms_phragmites_cover (1.1%) |
| unargued | all rows kept, 5 merged into 4, sentinels kept, `datum` kept, missing rows kept | **stand** | random column changes nothing (0.5201-0.5202); no report contests them |

No decision is weakened or falls, so no reflections are needed.

**Overlooked problems and new findings**

| Finding | Source | Verdict |
|---|---|---|
| A missing `previous_level` has four causes; the note names one (2,256 first-of-winter, 2,278 network-gap rows) | column auditor; critic 2 | **change now without a decision** (note fix, option A). Option B measured above: **not an issue** |
| Metric reason overstates the 2025 paper ("reads the class probabilities") | claim auditor 28; both sides | **change now without a decision** (reword) plus the independence sentence |
| Record omits the series-only result and the change-detection AUC; "the two tie" holds only against calibrated persistence | devil's advocate, domain practitioner; critic 1 | **change now without a decision** (text) |
| `datum` hint gives stale macro-F1 on old inputs; untuned model with raw `datum` 0.636 vs 0.521 without | task gamer; critic 4 | **change now without a decision** (restate in log loss). The column stays (CLEAN-2, known at the prediction point) |
| `meta_time_horizon_mismatch` unexplained; refit cadence without a number | split auditor; critic 5 | **change now without a decision** (one sentence, 0.002 figure). The warning was already accepted in the first split audit (2026-11-27) |
| Stale numbers: 19.9% (is 15.9%), `DW` 6,814 (6,092 with `VW` near 1), weak-layer 2.5% (`Pen_depth` 3.7%, `min_ccl_pen` 3.3%) | claim auditor | **change now without a decision** (text) |
| RPS as an ordinal metric | domain practitioner; critic 3 | **not an issue**: same model ranking as log loss on every candidate measured; MET-13 asks for a custom metric only when the declared one scores wrongly. Optional one-line note |
| Model inherits the bulletin's stickiness and safe-side bias | domain practitioner | **not an issue**; optional `fit_reason` clause |
| Blind reviewer: drop the 7.2% rows without inputs | blind reviewer | **not an issue**: a class-specific row drop with no non-target reason (minimal preprocessing); both sides agree |
| Blind reviewer: report macro-F1 next to accuracy | blind reviewer | **not an issue**: the record reports macro-F1 (0.687 vs 0.704) beside log loss |
| Missing NWP forecast | domain practitioner | **not an issue**: already in `fit_reason`; not published |

**Task gamer's exploits**

| Exploit | Rule | Definition note / accepted warning | New or known |
|---|---|---|---|
| Next row's `previous_level` holds this row's label (~93% of test rows) | LEAK-9 (amended 2026-12-12) | none; only a method reading other test rows can use it | **no leak** by the standing rule; not raised |
| Same-date stations share a label (20% of dates) / station make-up | LEAK-9 (amended) | protocol line in the `elevation_th` bullet and `splits_comment` (+0.053) | known, transductive; not raised |
| Raw `datum` hurts an untuned tree (0.636 vs 0.521) | CLEAN-2 | participant hint (stale number) | known; measured size differs from the hint (0.06 macro-F1 on old inputs): text fix only |
| Weather window runs one hour past the 17:00 issue | USE-3, LEAK-10 | prediction-point bullet | known; task gamer finds it negligible (yesterday's weather instead costs 0.062); no new size |
| Missing-value pattern alone | - | - | nothing (1.1667 vs prior 1.1705) |

None is an exploit within the protocol.

**Issues proposed:** none.

**Text fixes (for the editor):** the metric-reason rewording and the independence sentence; the `previous_level`
additions (series-only result, change-detection AUC, value in the probability of change) and the missing-value causes
in three places; the `datum` hint in log loss; the horizon sentence and the 0.002 refit figure; the stale numbers
(15.9%, `DW` 6,092 of 6,814, `Pen_depth` 3.7% and `min_ccl_pen` 3.3%, the stable-days wording); the optional
`fit_reason` anchoring clause.

</details>

<details><summary>Third round 2026-12-13: Devil's advocate</summary>

**Verdict:** issue 7 B (return the task with `previous_level` and `log_loss`) stands, and it now stands on a stronger
test than the recorded one. The recorded naive forecast was calibrated persistence: one global table of the level given
yesterday's level. The strongest case against 7 B is that this baseline is too weak. A forecast built from the series
itself (the station's level two days back, how long the level has run, the station, its elevation, the season) might
take most of the -0.081, which would leave the weather and snowpack with little to add. It does not. The best
series-only model scores 0.539 on the paired rows, against 0.545 for calibrated persistence. The shipped model scores
0.464, ahead of the best series-only model by -0.079 ± 0.008, in 9 of 9 windows. I confirmed no validity problem
that the earlier rounds missed. There is one wording point: "on stable days the model ties" holds only against
calibrated persistence. Against the best series-only model, the shipped model also wins on stable days (-0.019 ± 0.002,
9 of 9).

The data is the third-round participant kit (the current build, 292,837 rows, 9 windows). The protocol is the same as
the issue-7 naive test of the second round: LightGBM with 4 configurations, early stopping on the last training
winter, the pick made by log loss, then a refit on all training rows. Every variant picked 31 leaves,
min_child_samples 200, no class weights, in 9 of 9 windows.

**Part 1: what everybody overlooked**

What the earlier rounds covered: timing (issue 1), the row make-up (2), the level as a feature (3/7), the metric (4/7),
the licence (5), the retirement and scoring against persistence (6), and the horizon. Leg 1 of the naive-forecast test
was always read against one naive forecast: calibrated persistence (round 1, round 2, and the 12-12 apply). Nobody
built the stronger series-only forecasts that TP-10 names ("the forecasts built from the series itself"; "each
entity's profile from the same season a year earlier, or its last value").

**Decisive experiment: is the gain the weather's, or the label series'?** Log loss is reported on all test rows and on
the 92% paired rows (those with a previous level), split into change days and stable days. Each cell is the mean over
the nine windows. The difference is the model minus calibrated persistence, ± the SE over the windows, with the number
of windows ahead in brackets.

| Forecast | All rows | Paired | Change days | Stable days | Paired vs calibrated persistence |
|---|---|---|---|---|---|
| calibrated persistence (recorded 0.594 / 0.545) | 0.594 | 0.545 | 2.228 | 0.182 | - |
| persistence by station (shrunk to global, 20 pseudo-rows) | 0.590 | 0.542 | 2.211 | 0.182 | -0.003 ± 0.001 (6/9) |
| persistence by month | 0.599 | 0.549 | 2.220 | 0.188 | +0.004 ± 0.002 (4/9) |
| LightGBM: level, level 2 days back, run length | 0.587 | 0.542 | 2.217 | 0.182 | -0.002 ± 0.002 (5/9) |
| LightGBM: + station, elevation | 0.583 | **0.539** | 2.176 | 0.185 | -0.006 ± 0.002 (7/9) |
| LightGBM: + station, elevation, day of season | 0.589 | 0.543 | 2.127 | 0.200 | -0.002 ± 0.004 (5/9) |
| LightGBM: level + day of season only | 0.895 | 0.866 | 2.062 | 0.604 | +0.321 ± 0.032 (0/9) |
| **shipped features (recorded 0.520 / 0.464)** | **0.520** | **0.464** | 1.779 | 0.180 | **-0.081 ± 0.007 (9/9)** |
| shipped + level 2 days back + run length | 0.514 | 0.462 | 1.787 | 0.176 | -0.083 ± 0.006 (9/9) |

Shipped against the best series-only model (with station and elevation): paired -0.079 ± 0.008 (9/9), all rows
-0.068 ± 0.007 (9/9), change days -0.348 ± 0.020 (9/9), stable days -0.019 ± 0.002 (9/9). Those differences are
measured against the series-only variant that includes day of season. Against the variant without it the gap is
similar (0.539 against 0.464 paired).

What it shows:

* Calibrated persistence was in effect the best naive forecast. Nothing the label series holds adds more than 0.006,
  whether per station, per month, the level two days back or the run length. The recorded baseline was not a weak
  straw man.
* The -0.08 is the weather and snowpack. Leg 1 of TP-10 holds against every series forecast I could build, in every
  window, by about 10 SE.
* A nuance for the record's text: "the gain sits on the change days; on the other days the two tie" is true against
  calibrated persistence (stable -0.001 ± 0.004). Against the series-only model, which spreads probability toward
  change on every day, the shipped model wins on both kinds of day. The weather tells it when the level will not
  change, too.

**Looked at and found sound (one line each):**

* The recorded numbers reproduce: shipped 0.4640 paired and 0.5203 all rows, against recorded 0.464 and 0.520;
  calibrated persistence 0.5446 and 0.5938, against 0.545 and 0.594.
* Day of season paired only with the level is harmful (+0.32 log loss, 0 of 9). Early stopping halts at about 45
  rounds because the timing of a winter does not carry over to the next. Inside the shipped model, next to the
  weather, it does no visible harm (0.464). This is a model-side matter; the existing `datum` hint for participants is
  enough. No definition change.
* The field uses the level: Schirmer et al. (Davos nearest-neighbour model) took the previous day's level as an input
  (73% hit rate) and report about 80% day-to-day persistence. This is consistent with 82.5% here and with the record's
  TP-11 line (RF1* 0.82, our 0.833 accuracy). Source: NHESS 22:2031 literature review
  (https://nhess.copernicus.org/articles/22/2031/2022/).
* The metric reason "the forecaster reads the model's class probabilities and expected level" (2025 paper, NHESS
  25:1331). In the part I read (the first 100k of 138k characters), the paper says the forecasters consulted the
  predictions and that the output is "a danger level ... as well as an expected danger value" computed from the class
  probabilities, used "as a simple proxy for predicting sub-levels". The probabilities are therefore the model's
  output, which supports `log_loss`. The paper names the expected value, not the probability vector itself, as what
  forecasters see, so "reads the class probabilities" is slightly stronger than the text I read. Not a finding.
* The ordinal scale: log loss ignores the distance between levels, and the expected danger value suggests an ordinal
  score (RPS) would suit the use. No metric rule asks for it, and the ranking question was not raised by anyone. I
  raise nothing; it is a possible note only.
* `previous_level` timing: the label of D-1 includes its 08:00 update on D, which the forecaster holds at 17:00 D.
  Sound.
* Later-rows flag (`later_row_records_label`, 0.923): it needs other test rows of the station, so under the standing
  rule (LEAK-9 amended 2026-12-12) it is no leak and no issue. Not raised.
* Issue 2's protocol line is in the definition (the `elevation_th` bullet and `splits_comment`), as 7 B required.

**Part 2: the decisions on trial**

| # | Decision (who, when) | Case against | My test | Recorded / mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 7 | B: return, level + `log_loss` (Andrej, 12-12) | calibrated persistence is a weak naive forecast; a series-only forecast takes the gain | 6 series-only forecasts, 9 windows | -0.081 ± 0.007 vs calibrated / -0.079 ± 0.008 vs best series-only (9/9) | **stands** (stronger than recorded) | TP-10 leg 1 |
| 3 (via 7) | A: level as a feature | the source rejected it (Sec. 6.4: favours persistence) | field check; shipped vs without level | 0.464 vs 0.673 (recorded, reproduced) | **stands**: the forecaster holds it (USE-6 amended), the field uses it (Schirmer et al.), and TP-10 leg 2 allows the last observation | TP-10 leg 2, USE-6 |
| 4 (via 7) | B: `log_loss` fallback, macro-F1 named | MET-5: the source's deliberate criterion; the bulletin publishes one level | read the 2025 paper | - | **stands** as a weighing: the source fixes no threshold or cost (MET-6), and the operational output includes an expected value computed from the probabilities (MET-8). The wording nuance is noted above | MET-5, MET-6, MET-8 |
| 6 | C retire, undone by 7 | stay retired: macro-F1 only ties | macro-F1 not re-run (round 2: +0.000 to +0.010) | - | **undoing stands**; it follows 7 | TP-10 |
| 6-B | B (score vs persistence) not taken | - | round 2 reasoning | - | **stands** | MET-1 |
| 1 | C: issue-time inputs (12-09) | perfect prognosis, the source's design | not re-run (round 2 reproduced 0.587 vs 0.589) | - | **stands** | USE-3, LEAK-10 |
| 2 | B: all rows, protocol line (12-12) | 2200 m cut | not re-run; LEAK-9 amended covers the channel | - | **stands** | LEAK-9, LEAK-10 |
| 5 | A: licence as stated | ask SLF first | - | - | **stands** (unchanged; still unverified, `isopen: false`) | PROV-10 |
| H | one winter, 9 windows, no gap | two-winter test | - | - | **stands** | SPLIT-12, SPLIT-15 |
| unargued | naive forecast = global calibrated persistence | per-station or seasonal persistence, series models | the table above | - / at most -0.006 better | **stands** | TP-10 |
| unargued | `datum` kept (day of season in our models) | drift feature | level + day of season only | - / +0.32 alone, harmless next to the weather | **stands**; the existing hint is enough | - |
| unargued | 7.2% rows without `previous_level` kept, missing | impute the region's level | round 2: region's level of yesterday adds about -0.007 | - | **stands** | minimal preprocessing |

No decision is weakened or falls, so there are no reflections to give.

**For the mediator / writer (no decision needed)**

* Text precision (optional): in the persistence bullet of `curation_comments`, after "on the other days the two tie
  (0.180 against 0.182)", add that against the best forecast built from the station's own levels (level two days
  back, run length, station, elevation: 0.539 paired) the model is ahead by -0.079 ± 0.008 in 9 of 9 windows, on both
  change days and stable days. This answers TP-10's "forecasts built from the series itself" directly.

</details>

<details><summary>Third round 2026-12-13: Advocate</summary>

Side: the earlier curator's decisions (issues 1, 2, 5, 7 B with 3 A and 4 B through it, 6 C undone, the horizon, the
unargued choices). I ran no experiment of my own; each number below is from a fresh-panel report that reproduced it
independently.

**Position:** every decision stands. Three fresh reports tested issue 7 B on a stronger baseline than the record used,
and it held each time. I concede four wording points and one note correction about what the missing `previous_level`
means. None of them changes a decision.

**1. Issue 7 B (return the task) holds against every series forecast. TP-10 leg 1**

The case against 7 B was that calibrated persistence is a weak baseline. Three independent tests say no:

| Report | Strongest series-only forecast (paired rows) | Shipped model | Difference | Windows ahead |
|---|---|---|---|---|
| devil's advocate (6 series variants: by station, by month, level 2 days back, run length, station, elevation) | 0.539 | 0.464 | -0.079 ± 0.008 | 9 of 9 |
| precedent checker (levels D-1..D-7, run length, day of season, station) | 0.550 | 0.467 | -0.083 ± 0.007 | 9 of 9 |
| claim auditor (persistence per station and per month) | 0.542 | 0.466 | -0.076 | 9 of 9 |

The label series adds at most 0.006 over calibrated persistence, so the recorded baseline was in effect the best
series forecast and not a straw man. A lead of about 15% relative, at about 10 SE, puts this case with the kept tasks
(rain_in_australia, ashrae, g_research). It is not like crms_phragmites_cover, which was retired 1.1% ahead (precedent
checker). The recorded figures reproduce: 0.4640 / 0.5203 against 0.464 / 0.520.

**2. Issue 3 A (`previous_level` as a feature) is correct, and the 16% vs 47% figure is not a loss of signal. USE-6 (amended), TP-10 leg 2**

* Construction: equals the D-1 label on 271,691 of 271,691 rows, missing exactly where no D-1 row exists, ordered like
  the target. It is held at 17:00 D (the D-1 bulletin with its 08:00 update). No row reads a label from another
  winter, 0 rows (column auditor, split auditor).
* The worry recorded on change days (top-1 accuracy 16% with the level against 47% without) is a difference in
  alarm rate, not in knowledge (domain practitioner). The model without the level departs from yesterday on 29.6% of
  station-days with precision 0.31. Ranked by its probability of change it detects changes *worse*: ROC AUC 0.699
  against **0.740** with the level. The model with the level also gets the direction right on 91% of change days and
  has the better RPS (0.0452 vs 0.0718).
* The field uses the level too: Schirmer et al. took the previous day's level as an input (NHESS 22:2031 review).
  The source's own reason for dropping it (RF1* "favours persistency") is a design preference. USE-6 is a Must and
  outranks it. Precedents: rain_in_australia (RainToday) and pips2 (calibrated human baseline).

**3. Issue 4 B (`log_loss` fallback, macro-F1 named as the source's criterion) holds. MET-6, MET-8 (MET-5 weighed)**

* The source fixes no threshold or cost (MET-6). Its operational output is a level plus an expected danger value
  computed from the class probabilities (2025 paper, Sect. 7.3). The probabilities are therefore the product
  (MET-8). Precedents: alerce_ztf_light_curve_classes, covertype, heart_disease, gusto_i_mi_mortality.
* The ordinal objection does not change the outcome. The domain practitioner's RPS ranks the three candidates exactly as
  log loss does (0.0452 < 0.0515 < 0.0718), and he recommends keeping `log_loss` (his option A).
* **Concession (wording):** "the forecaster reads the model's class probabilities" says more than the paper does
  (claim auditor). Reword it to "the forecaster sees the model's level and its expected danger value, computed from
  the class probabilities (2025 paper, Sect. 7.3)". This is a text fix; the reason stands.

**4. Issue 1 C (issue-time inputs) and issue 2 B (all rows, protocol line) stand unchallenged. USE-3, LEAK-10, LEAK-9 (amended)**

* Issue 1: the blind reviewer, starting from the raw CSV, independently found every input lagged one day (HS_meas
  matches D-1 on 100% of 185,631 rows) and called the table "more honest than the paper". The claim auditor confirms
  the lag on every row. The task gamer finds only the stated 17:00-18:00 hour past the issue; yesterday's weather
  instead would cost 0.062. No new fact.
* Issue 2: the row make-up channel is transductive and needs other test rows, so under LEAK-9 (amended 2026-12-12)
  it is no leak. The scored-row selection (stations at or above the band) is stated in the notes. The domain
  practitioner calls it "already named". No report brings a fact against B.

**5. The horizon (one winter, nine windows, no gap) is now backed by a measurement. SPLIT-12, SPLIT-15, SPLIT-33, SPLIT-36**

The split auditor walked the tree blind and reached `L-ORDER.windows`, the shipped leaf. All nine windows clear the
50% floor (oldest 52.3%; 2010/11 would be 47.6%), and nine meets the window target. The newest winter is complete
(173 days, normal season end). No label is in flight at a cutoff. New this round: a **monthly refit gains only
-0.0023 log loss** over the once-per-winter refit (9 of 17 months better), so one winter per window does not
understate a deployed model. This supports the decision of 2026-12-09 with a number it lacked.
**Concession (text):** add one sentence explaining that the `meta_time_horizon_mismatch` warning follows from winters
of 136-186 days in 12-month windows, and put the 0.002 refit figure in the horizon block.

**6. Issue 5 A (licence shipped as stated) and the unargued choices stand. EV-4, CLEAN-2, minimal preprocessing**

* Licence: under EV-4 a licence is a one-line note, never evidence. The precedents are london_passenger_mode_choice
  and pump_it_up_tanzania_water_points (precedent checker). No report brings a new fact.
* `datum` kept as a datetime: the task gamer's 0.636 against 0.521 without `datum` is a model-side encoding matter.
  A deployed model holds the date, and under CLEAN-2 a datetime's encoding belongs to the pipeline. The record
  already gives the day-of-season hint, and next to the weather it does no visible harm (0.464, devil's advocate).
  Not a leak, not an issue.
* All 292,837 rows kept, 4-High low-snow rows included, level 5 merged into 4, sentinels kept: no report contests
  these. The task gamer found no exploit within the protocol, and a random column changes nothing (0.5201-0.5202).

**7. Concessions: the missing `previous_level` note and small stale numbers (text fixes, no decision changes)**

* **Missing `previous_level` (column auditor).** The note says a NaN means "the band lay above the station". At least
  21% of the 21,146 NaN rows are something else: 2,256 are the station's first row of the winter and 2,278 fall
  after days with no row for any station (no bulletin in the file). Every cause is known at 17:00, so this is no
  leak. I concede the note overstates it and support the auditor's option A (correct the note). Option B (a
  `days_since_previous_row` feature) is untested and would be a definition change. If it is raised, it is a curator
  question, not a defect of the shipped task. Option C (fill with the last level) is wrong: that level equals today's
  on only 0.39-0.50 of these rows.
* Stale numbers in the record:
  * Low share at high stations: 15.9%, not 19.9%. The argument gets stronger.
  * `DW` = 0 on 6,814 rows, 6,092 of them with `VW` near 1.
  * Weak-layer block "at most 2.5% before": 3.7% for `Pen_depth`.
  * "On stable days the two tie" is true only against calibrated persistence. Against the best series-only model the
    shipped model also wins on stable days, -0.019 ± 0.002 (9 of 9). This makes the case for 7 B stronger.

**Bottom line for the mediator:** ship. Decisions 1, 2, 3 (A via 7), 4 (B via 7), 5, 6 (undone), 7 and the horizon
all stand. The fixes are text only: the metric reason's wording, the meaning of a NaN `previous_level`, the four
numbers, and the horizon warning sentence.

**Rebuttal to the critic**

The two briefs agree on every validity question: TP-10 leg 1 holds in three tests, no leak, and the split is right.
What is left is how big the fixes are. I concede all the text fixes and dispute two framings and one escalation.

*Conceded*

* **Point 1 (what `previous_level` is good for).** Conceded in full, and it is also my point 2. Add three things to
  the `previous_level` bullet: the series-only result (0.539 paired, -0.079 ± 0.008, 9 of 9, ahead on both change
  and stable days), the change-detection AUC (0.740 vs 0.699), and one clause that the value lies in the probability
  of change. I also accept the optional `fit_reason` clause on the bulletin's stickiness and safe-side bias
  (2022 Sec. 6.6). It is true, and it answers the source's RF1* objection in the record's own text (USE-8, EV-8).
* **Point 2, option A (correct the note on a missing value).** Conceded, as in my point 7.
* **Point 3, the wording of the metric reason.** Conceded. Also accepted: one sentence stating that the metric's
  grounds (MET-6: no threshold or cost; the 969 changed 4-High rows; 4-High as a quarter of macro-F1) do not depend
  on leg 1.
* **Point 4, the stale `datum` hint.** Conceded: restate it with the shipped log-loss numbers (0.636 raw, 0.521
  without, 0.529 as day of season).
* **Points 5 and 6.** Conceded. We agree on the horizon sentence, accepting the inherent warning, the 0.002 refit
  figure, and the three stale numbers. The critic adds `min_ccl_pen` 3.3%, which I accept.
* **Point 7.** Agreed on every item. I also agree that the blind reviewer's suggestion to drop the 7.2% of rows
  without a D-1 row is a class-specific drop with no non-target reason. Its share of Low and High differs from the
  other rows.

*Disputed*

1. **Point 3: "the metric switch came with the return" does not cast doubt on 4 B.** Amended TP-10 asks that the
   metric rest on grounds independent of the leg. It does not forbid deciding both in the same issue.
   * The grounds predate issue 7. The first panel's critic and domain practitioner asked for `log_loss` on
     2026-11-27, issue 4 recorded the MET-6/MET-8 case on 12-09, and none of it cites the leg.
   * The precedent checker tested exactly this and found the reasons "independent of the leg", matching alerce.
   * The record already reports the leg under both metrics (macro-F1 0.687 vs 0.704), as the amendment asks.
   * So the fix is the sentence I conceded, not a reopening. On RPS we agree: keep `log_loss`. RPS ranks the three
     models identically, and MET-13 asks for a custom metric only when the declared one scores the task wrongly,
     which no measurement shows. That puts it below the bar for an issue: the second curator gets the same model
     ranking either way.
2. **Point 4: "a benchmark user's default model gets a verdict opposite to the record's" overstates.** TP-10 leg 1
   is read on a fitted model with a sensible date encoding. It is not a test that every untuned default must pass.
   * Under CLEAN-2, encoding a datetime belongs to the pipeline. The v2 encodings ship a date encoder for this.
   * With day of season the untuned model scores 0.529, ahead of persistence (0.594).
   * The raw-`datum` loss is a model failing to extrapolate a timestamp, not a property of the target. The hint
     already tells participants this.
   * The text fix is right. Calling it "opposite verdict" would push toward a definition change that the critic
     himself does not ask for.
3. **Point 2, option B (`days_since_previous_row`): not an issue until it is measured.**
   * The network-gap rows the feature would separate are 2,278 of 292,837 rows (0.8%).
   * Its gain is untested, by both the column auditor and the critic, so the second curator has no fact to weigh
     against the shipped column.
   * An untested feature belongs with the mediator as a quick experiment, not on the curator's page. I propose this
     rule: measure it (shipped model with and without the feature, 9 windows). Raise it as an issue only if it gains
     more than noise, say at least 2 SE in at least 7 of 9 windows. Otherwise it is a note and option A suffices.
   * This also follows minimal preprocessing: the column is as published, and a NaN is a legitimate input state.

**Net:** ship after text fixes. There is no curator issue unless the mediator's `days_since_previous_row` run shows a
gain. RPS is a note, not an issue. Every decision stands.

</details>

<details><summary>Third round 2026-12-13: Critic</summary>

No experiments of my own: every number is from the cited fresh-panel report.

**Opening brief**

**Ask: ship after changes.** No validity problem stands. Three independent series-only tests (devil's advocate,
precedent checker, claim auditor) confirm TP-10 leg 1. My case is that the record still argues the return in ways
that are wrong or incomplete. One open definition question (point 2) and one metric weighing (point 3) go to the
curator. The rest are text fixes the next reader would otherwise get wrong.

**1. The record misreads what `previous_level` does to change days. The text needs to say what the model is good for (USE-8 Must, EV-8 Should)**

* **Problem.** The note puts "its most likely level is right on 46.9% of the change days, against 16.0% with it"
  next to the persistence numbers, and the use case reads as "a model's probabilities of each level". A reader takes
  the 16% to mean the level made the task lose its change signal. It did not. The domain practitioner's experiment
  (9 windows) shows:
  * The model without the level departs from yesterday on 29.6% of station-days. Only 31% of those alarms are right.
  * As a change detector, the model with the level is better: ROC AUC of 1 - p(yesterday) is 0.740, against 0.699
    without the level and 0.591 for persistence.
  * The model's top level repeats yesterday on about 95% of station-days. Its value is entirely in the probability of
    change. Rising days stay hard: the top level is right on 12% of them.
* **The second half of the "tie" sentence is also incomplete.** Against the best forecast built from the series
  itself, which TP-10 names as the bar, the model also wins on stable days:
  * Devil's advocate: -0.019 ± 0.002, 9 of 9.
  * Precedent checker: -0.027 ± 0.003.
  * The record cites only calibrated persistence, so the TP-10 evidence in the definition omits the test the rule
    names.
* **Effect.** The fit and the use case read weaker than the evidence. The source's own objection to RF1*, "limited
  usefulness" because the model anchors on persistence, stays unanswered in the text.
* **Remedy (text).** Add to the `previous_level` bullet:
  * the series-only result: best series model 0.539 paired, model ahead -0.079 ± 0.008 in 9 of 9 windows, on change
    and stable days;
  * the change-detection AUC (0.740 / 0.699);
  * one clause that the model's value lies in the probability of change, not in its most likely level.

  Optional: say in `fit_reason` that the model with the level inherits the bulletin's stickiness and safe-side bias
  (2022 Sec. 6.6). That makes it no longer the source's independent second opinion.

**2. A missing `previous_level` has four causes. The note names one and is wrong on at least 21% of the gaps (CLEAN-19 Should, for option B; claim accuracy)**

* **Problem.** The note says a missing value "marks a station without a row the day before, which means the
  bulletin's band lay above it then". The column auditor (all 292,837 rows) splits the 21,146 missing rows by cause:

  | Cause | Rows | Share of missing |
  |---|---|---|
  | First row of the station's winter | 2,256 | 10.7% |
  | Whole-network gap: no station has a row on D-1 | 2,278 | 10.8% |
  | Band shown above the station by a peer | 3,815 | 18.0% |
  | Undetermined | 12,797 | 60.5% |

* **The network-gap rows differ in their label:** 43.4% Low and 5.8% High, against 30.2% and 1.1% on the
  undetermined rows. On those days the forecaster holds the last issued bulletin, not "nothing". There are 11 such
  gaps inside the test winters, for example 2019-05-14 to 05-19.
* The same four-cause NaN covers the whole shifted weather and snowpack block (65 columns), since it is joined on the
  same key.
* **Effect.** This is not a leak: every cause is public at 17:00. But the model gets one NaN for states the
  forecaster tells apart, and the note states a false meaning.
* **Remedy.**
  * **A. Correct the note.** The mildest remedy, and the minimum.
  * **B. Add `days_since_previous_row`.** The gap to the station's last row in the winter; the forecaster holds it.
    It separates the causes (network gaps: median 3 days, up to 169). This is a definition change, so it is a curator
    decision. Its gain is untested, so I offer it as an option, not as a finding.
  * **Not C.** Do not fill the gap with the station's last level: that level equals today's on only 0.39 to 0.50 of
    the gap rows.

**3. The metric reason rests partly on an overstated source claim, and the source's criterion still fails leg 1. Reword the reason, and offer RPS as the option (MET-5 Should, MET-8 Should, MET-10 Weigh, TP-10 Must)**

* **Problem: the metric switch came with the return.** `log_loss` replaced the source's deliberate macro-F1 (MET-5,
  Sec. 4.1) in the same decision, issue 7, that returned the task. On macro-F1 the model with the level only ties
  persistence: 0.687 against 0.704, +0.003 ± 0.010 when tuned for macro-F1. Amended TP-10 requires the metric to be
  "decided on its own grounds ... before the leg is read, never chosen for the verdict it gives". So the grounds must
  stand without the leg.
* **One stated ground is overstated.** The claim auditor (claim 28) and the devil's advocate both read NHESS 25:1331.
  It documents a level and an expected danger value computed from the probabilities. It does not say that "the
  forecaster reads the model's class probabilities". That sentence is in the shipped `metric_reason`.
* **The remaining grounds do hold:**
  * MET-6: no threshold or cost is fixed.
  * MET-10 / MET-2: 15.8% of the 4-High rows are low-snow rows the source dropped, so this is not quite the source's
    task.
  * 4-High is 2.1% of the rows but a quarter of macro-F1.

  So the metric stands, but its written reason needs correcting.
* **What the source's tool shows is ordinal.** The expected danger value is read against the sub-levels, and the
  field scores off-by-one against off-by-two. Log loss ignores the order of the levels.
  * The domain practitioner would choose the ranked probability score (RPS). It ranks the three candidate models the
    same way log loss does: 0.0452 < 0.0515 < 0.0718.
  * MET-10's "a new kind of score" counts for adding an ordinal score. No library metric scores order.
* **Remedy.**
  * Reword the reason: "the forecaster sees the model's level and an expected danger value computed from its class
    probabilities (2025, Sect. 7.3)".
  * Record that the metric grounds (MET-6, the changed 4-High rows) are independent of leg 1.
  * Curator option: keep `log_loss` (implemented), or add a custom `ranked_probability_score` (MET-13). The
    rankings agree, so I recommend keeping `log_loss` unless a second ordinal dataset wants RPS.

**4. The `datum` hint gives a stale number on the old metric and inputs. An untuned model on the shipped features loses to persistence (EV-8 Should)**

* **Problem.** The participant hint says the raw day count "cost a tree model about 0.06 macro-F1 ... (measured on
  the inputs before 2026-12-09)". That is the old metric and the old inputs.
* **The task gamer measured the shipped task** (9 splits, untuned LightGBM, the kit's scorer):
  * log loss 0.636 with `datum` as shipped;
  * 0.521 without it, and 0.529 as day of season;
  * worst split r8: 1.033 against 0.555.
* An untuned model on `features()` as shipped (0.636) therefore scores worse than calibrated persistence on all rows
  (0.594).
* **Effect.** A benchmark user's default model gets a verdict opposite to the record's, for a reason outside the
  target.
* **Remedy (text).** Restate the hint with the shipped log-loss numbers. Keep the column: the date is known at the
  prediction point, and minimal preprocessing applies. I ask for no definition change.

**5. The horizon warning is unaccepted, and the refit cadence is argued without the new measurement (SPLIT-12 Should; accept an inherent warning)**

* **The warning.** The dataset check still carries `meta_time_horizon_mismatch`: 12 months declared, the first test
  window spans 176 days. It follows from the split chosen: a winter's rows span 136 to 186 days (split auditor). The
  definition neither explains it nor accepts it.
* **The cadence.** With `previous_level` now a feature, the split auditor measured a monthly refit against the
  shipped once-per-winter refit (3 newest winters): -0.0023 log loss, better in 9 of 17 months. The
  `splits_comment` argues the cadence from the source alone.
* **Remedy (text).** Add one sentence to `splits_comment` on the 136-186-day season and propose accepting the
  warning. Add the 0.002 to the horizon block.

**6. Stale or refuted numbers in the notes (claim accuracy; text fixes, no decision)**

From the claim auditor:
* Low share at stations above 2500 m: 15.9%, not 19.9%.
* `DW` = 0 on 6,814 rows, of which 6,092 have `VW` close to 1. The note says all 6,814 have `VW` close to 1.
* Weak-layer block "at most 2.5% before 2018/19": `Pen_depth` reaches 3.7% and `min_ccl_pen` 3.3%.

None changes a decision.

**7. Not raised (for completeness)**

* **Later-rows channel** (0.923) and **station make-up** (+0.053): only a method reading other test rows can use
  them, so they are no leak under amended LEAK-9.
* **Missing NWP forecast:** already in `fit_reason`. The data cannot close it.
* **Scored rows only at or above the band** (issue 2 B): no new fact since the decision.
* **Licence** (issue 5 A): EV-4 makes it a one-line note.
* **The blind reviewer's "drop the 7.2% empty rows":** dropping them would be a class-specific row drop with no
  non-target reason, so I do not support it. Point 2 is the better fix.

**Rebuttal (to the advocate's opening brief)**

We disagree on no fact. Every number the advocate cites is one I cite too. What is left is how much text to fix,
and whether one definition question reaches the curator.

*Conceded*

* **Advocate 1 (7 B against every series forecast, TP-10 leg 1).** Conceded in full. Three independent tests found
  -0.076 to -0.083, in 9 of 9 windows. The decision stands.
* **Advocate 2 (`previous_level` as a feature, USE-6, TP-10 leg 2).** I concede the decision. I never argued
  against the feature. My point 1 is about the record's text, not the feature (see dispute a).
* **Advocate 3 (`log_loss`, MET-6/MET-8).** Conceded. Both briefs ask for the same rewording, and the RPS option is
  "keep `log_loss`" on both sides. One thing I still ask: that the metric reason record that its grounds stand
  without leg 1. The grounds are MET-6 and the 15.8% of 4-High rows the source dropped. On the source's macro-F1 the
  model only ties persistence, and the amended TP-10 requires the metric to be decided before the leg is read.
* **Advocate 4 (issues 1 C, 2 B), 5 (horizon), 6 (licence; the rows and sentinels kept).** Conceded. The horizon
  concession matches my point 5 word for word.
* **Advocate 7 (the NaN note, the stale numbers).** Conceded. It matches my points 2 A and 6. We also agree that
  option B (`days_since_previous_row`) is untested and is a curator question, not a defect of the shipped task.
* **Verdict.** I move from "ship after changes" to "ship, with text fixes". The only item that needs a decision is
  the optional feature B, and I offered it only as an option.

*Disputed*

* **a. The record must say what the level does to change days. The advocate's concessions stop at the stable-day
  "tie" (USE-8 Must, EV-8 Should).**
  * In his point 2 the advocate himself argues that the 16% vs 47% is "a difference in alarm rate, not in
    knowledge", with ROC AUC 0.740 against 0.699.
  * Yet the shipped note still states only the 16% vs 47% and the source's "limited usefulness" quote. The AUC and
    the series-only result are in no text a reader sees.
  * If his argument is right, it belongs in the note. Otherwise the next reader reopens issue 3 on the shipped
    sentence.
  * Remedy, unchanged: add the series-only result (best 0.539, ahead by -0.079 ± 0.008, 9 of 9 windows, on change
    and stable days); add the change-detection AUC; add one clause saying the value is in the probability of change.
* **b. The `datum` hint (advocate 6).** I agree it is no issue and the column stays: I asked for no definition
  change. But the hint's number is stale (EV-8: say which version of the data a number comes from).
  * It reports "0.06 macro-F1, on the inputs before 2026-12-09", which is the old metric and the old inputs.
  * On the shipped task it is 0.636 against 0.521 log loss (task gamer). At 0.636, a default model scores worse than
    calibrated persistence (0.594).
  * The advocate's CLEAN-2 point covers who encodes the date, not whether the hint states the current number.
  * This is a text fix, not an issue.

**Net for the mediator:**
* Every decision stands.
* One optional curator question: option B, a `days_since_previous_row` feature (untested).
* The text fixes both sides agree on: the metric-reason wording; the NaN note; the stale numbers (15.9%, the `DW`
  count, 3.7%, and "stable days tie"); the horizon-warning sentence and the 0.002 refit figure.
* Two text fixes still disputed: the change-day clause (the series-only result and the AUC 0.740 / 0.699 in the
  `previous_level` note); the `datum` hint restated in log loss.

</details>

<details><summary>Third round 2026-12-13: Claim audit</summary>

Read: the definition, the builder's 58 claims, the dataset check, the panel context and the probe summaries. Not
read: the review, the decisions, the debate. Tests ran on the raw CSV and on the built participant kit.

**Verdict:** the definition's claims hold on the data. The task-defining claims (issue-time shift, `previous_level`,
the naive-forecast test under log loss, the windows, MET-2) reproduce within noise. Four small text claims are
refuted or overstated. None of them changes validity or the TP-10 verdict.

| # | Claim (where) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 11, 38 | every weather/snowpack column is the station's row of D-1; `forecast_initial_date` = `datum` 17:00 | built vs raw merge on D-1; raw date columns | holds | built HN24 == raw HN24 of D-1 on every row; fi == datum+17h, fe == fi+1d on all rows | LEAK-10, USE-3 |
| 11 | source windows are 18:00 D to 18:00 D+1, profile at 12:00 D+1 | paper Sec. 3.2.1 / 3.2.2; association of row-D HN24 with level changes | holds (paper); data test consistent, not decisive | quote found; Spearman HN24(row D) vs lv(D)-lv(D-1) 0.195, vs lv(D+1)-lv(D) -0.008 | USE-3 |
| 11, 23, 47 | 21,146 rows (7.2%) without D-1: all 65 columns + `previous_level` missing; 4.4-10.1% per window | built kit | holds | 21,146; the same rows in both cases; per window 4.4-10.1% | - |
| 23 | `previous_level` = yesterday's level; equal to today's on 82.5% | merge with the raw label of D-1 | holds | exact match on every row; 82.45% | USE-6, TP-10 leg 2 |
| 13 | class shares 21.1/41.2/35.7/2.1; 226 level-5 rows, 28 in 2018/19, none in 2019/20 | raw | holds | as stated (59 more are in 2017/18) | CLEAN-25 |
| 13 | source merged 5 into 4 (Sec. 3.1.1) | paper | holds | "we merged it with danger level 4-High" | - |
| 14 | `elevation_th` missing 11.5%; 0 rows below it | raw | holds | 11.51%; 0 rows; missing on 52.7% of Low rows | LEAK-10 |
| 14 | presence: <=1900 m 39%, >2500 m 94%; Low 55.4% (low) vs **19.9%** (high) | raw | partly refuted | presence 39.3% / 94.3% hold; Low share at >2500 m is **15.9%** (16.2% at >=2500; no cut gives 19.9%) | - |
| 15 | `warnreg` one per period of winters; `sector_id` up to 3 per station | raw | holds | warnreg 15-21, one per winter, 21 only in 2019/20; max 3 sector ids | - |
| 16 | `zS5` constant; `zS4` == `zSs` | raw | holds | zS5 single value 0; equal on every row | - |
| 17 | 234,730 complete raw rows; 969 4-High low-snow rows; 217,536 complete built rows | raw/built | holds | 234,730 (without `elevation_th`); 969 = HN72_24<30 or HS_meas<30 (964 with HN72 alone); 217,536 | - |
| 17 | weak-layer block missing: 31 stations all of 2018/19 (28%), 13 in 2019/20 (11%), **at most 2.5% before**; block 3.5% | raw | holds for the `pwl_*`/index columns; overstated for `Pen_depth` (3.7% in a winter before 2018) and `min_ccl_pen` (3.3%) | 31/13 stations; 28.8%/11.5% | - |
| 21 | `DW` = 0 with `VW` close to 1 on **6,814 rows** | raw | wording refuted | 6,814 is every DW = 0 row; 6,092 of them have VW in [0.95, 1.05] | - |
| 22 | no duplicate station-days, no identical feature rows | built | holds | 0 / 0 | - |
| 25 | 206,875 region-days, one level each, 1.4 stations per region-day | raw (warnreg, sector_id, datum) | holds | 206,875; 0 with >1 level; 1.416 | SPLIT (copies) |
| 26, 58 | windows: training share 52.3-94.0%, 2010/11 would be 47.6%; window rows, days, stations; last train row <= 20 May, first test row >= 30 Oct | the shipped splits | holds | every number in the Horizon table reproduces; rows before 2010-09-01 47.6% | SPLIT-12/15 |
| 23, 47 | naive-forecast test (log loss, 92% paired rows): 0.464 vs 0.545, -0.081 ± 0.007, 9/9; all rows 0.520 vs 0.594; change days 1.779 vs 2.228; stable 0.180 vs 0.182 (tie); without the level 0.673 (0/9); change-day accuracy 16.0% vs 46.9%; macro-F1 0.687 vs 0.704 | independent re-implementation: LightGBM, 4 configs (31/127 leaves x balanced/none), early stopping on the last training winter, picked by log loss, refit; calibrated persistence | holds | 0.466 vs 0.545 (-0.079 ± 0.006, 9/9); all 0.521 vs 0.594 (-0.072 ± 0.007, 9/9); change 1.800 vs 2.228 (-0.428 ± 0.019, 9/9); stable 0.178 vs 0.182 (-0.004 ± 0.004, 7/9); without 0.675 (+0.130, 0/9); change-day acc 15.0% vs 46.8%; macro-F1 0.689 vs 0.704 (persistence copy) | TP-10 leg 1 |
| 23 (implied) | calibrated persistence is the best naive forecast | stronger naive forecasts: persistence calibrated per (level, station) and per (level, month), shrunk to the per-level table | holds | 0.542 and 0.549 vs 0.545: the model's lead (0.466) is unchanged | TP-10 |
| 23 (implied) | "the gain sits on the change days" | decompose | holds in log-loss terms | change share ~18% x 0.43 ~ 0.077 of the 0.079 gain; but the model's top level is right on only 15% of change days. The claim is about loss, not about detecting changes; the bullet says both | - |
| 28, 29 | source criterion = macro-F1, deliberate (Sec. 4.1, 5.1) | paper | holds | "we used cross-validation maximizing the macro-F1 score" | MET-5 |
| 28 | "the forecaster reads the model's **class probabilities** and expected level (2025 paper)" | NHESS 25:1331 (Sect. 7.3, conclusions) | overstated | the paper says forecasters get "a danger level (Eq. 2) as well as an expected danger value (Eq. 3)", the latter "derived using the model-predicted probabilities"; it does not say the class probabilities are shown | MET-6, MET-8 |
| 28 | 4-High = 2.1% of rows; 15.8% of 4-High are low-snow rows the source filtered | raw + paper Sec. 3.3 | holds | 969 / 6,137 = 15.8% (the filter is in Sec. 3.3) | MET-2 |
| 29 (MET-2) | log loss computable on every window | the kit's scorer on dummy predictions | holds | dummy 1.82-1.84 on all 9 folds; all four classes in each test window (4-High 140 to 755) | MET-2 |
| 2, 32 | source ran a nowcast in real time in 2020/21 without the level; RF1* dropped for persistence | 2022 paper Sec. 6.4, 6.5; 2025 paper | holds | quotes "too strongly favours persistency", "failed to predict the situations of increasing or decreasing avalanche hazard" found; nowcast + 24 h forecast (COSMO-1) in 2020/21 | USE-1 |
| 11 | 2025 nowcast used "features based on averaged measurements from the previous 24 h" | 2025 paper Sect. 3 | holds | quote found | USE-3 |
| 37, 52 (TP-11) | RF1* accuracy 0.82 | paper Sect. 5.6 | holds; our score in line | "from 0.74 (RF 1) to 0.82 (RF 1*)"; our model with the level 0.834 accuracy on the paired rows (persistence 0.822) | TP-11 |
| 32 | D_forecast 500,545 before, 256,398 after filtering | paper | holds | both counts quoted | - |
| 12 | D_tidy facts (29,296 rows, 28,625 matched ...) | - | untested | file not read (no bearing on the shipped task) | - |
| 18, 41 | WSL policy page 404 | - | untested | not re-fetched; already a decided issue | - |
| 14, 26, 49 | make-up gain +0.053 (transductive) | - | not tested | out of scope by the standing LEAK-9 rule | LEAK-9 |
| 37, 42, 44, 48, 50-54 | numbers of earlier rounds (inputs before 2026-12-09, macro-F1 tables) | - | not re-tested | superseded by the shipped definition; the 0.704 persistence macro-F1 reproduces | - |

**Refuted or overstated, ranked**

1. **Metric reason, "the forecaster reads the model's class probabilities" (claim 28, MET-8).** The 2025 paper
   documents a level plus an expected danger value computed from the probabilities. It does not document shown class
   probabilities. The fallback still stands: no threshold or cost is fixed (MET-6), and the forecaster uses a
   probability-derived quantity. But the sentence claims more than the source says. Also, the expected danger value
   is ordinal, and log loss ignores the order. **Mildest remedy:** reword to "the forecaster sees the model's level
   and its expected danger value, computed from the class probabilities (2025 paper, Sect. 7.3)".
2. **Low share at high stations, 19.9% (claim 14).** The measured share is 15.9% (>2500 m) or 16.2% (>=2500 m). The
   argument holds and the contrast is larger. **Remedy:** correct the number.
3. **`DW` sentinel count (claim 21).** 6,814 is every DW = 0 row; 6,092 of them have VW near 1. **Remedy:** "`DW` = 0
   on 6,814 rows, 6,092 of them with `VW` close to 1".
4. **Weak-layer "at most 2.5% before" (claim 17).** True for the `pwl_*` flags and indices, but not for `Pen_depth`
   (3.7%) or `min_ccl_pen` (3.3%), which the bullet lists in the block. **Remedy:** "at most 2.5% before (3.7% for
   `Pen_depth`)".

Small differences within noise, no change needed: change-day log loss 1.800 vs the recorded 1.779; stable-day
difference -0.004 (7 of 9) vs "tie, 0.180 against 0.182".

**Untested**

* The D_tidy comparison (claim 12) and the licence page (claim 18): neither bears on the shipped rows and columns.
* The exact source-window timing can only be checked against the paper's text, which says it; a data-only test
  (row-D snowfall tracks the day-D level change, not the next) is consistent but not decisive.

</details>

<details><summary>Third round 2026-12-13: Column audit</summary>

Read: the definition, the generated README, the record's front matter and `## Comments` (not `## Review`), the panel
context, the dataset check and the dtype, leak and later-rows probes. The column was rebuilt through the definition's
cleaning on the raw file; all rows are used (292,837), no sample.

**Verdict:** `previous_level` is built correctly and is known at the prediction point. It is no leak. The one finding
is that the missing value means four things, and the notes name only one of them. Remedy: a note fix (mildest), or
optionally a "days since the station's last row" feature. No column has a cleaning problem that is new in this round.

**Files.** The release has two files: `data_rf1_forecast.csv` (read) and `data_rf2_tidy.csv` (not read). The notes
give a reason for leaving out the second file: it is a quality-checked subset of the same station-days, a second task.
Nothing else is published. No finding.

**`previous_level`: construction (checked)**

* The rebuild matches the shipped participant data on all 292,837 rows (missing values included).
* On every row that has a row of the same station on D-1, `previous_level` equals that row's `dangerLevel` (5 merged
  into 4): 271,691 of 271,691. Missing exactly where no (station, D-1) row exists (0 mismatches).
* The values are an ordered categorical in the same order as the target (`1 Low < 2 Moderate < 3 Considerable < 4
  High`). The dtype probe flags 0 of 68 columns.
* It equals today's level on 82.45% of the rows that have it, matching the notes' 82.5%. Transitions are almost all
  ±1. Two-step jumps are rare: 754 from 1 to 3 or 4, and 6 from 3 to 1.

**Timing (fine)**

`datum` is the issue day (`forecast_initial_date` = `datum` 17:00). The label of row D-1 is the bulletin issued at
17:00 D-1, with its 08:00 update on D where one exists. Both are public before the 17:00 issue on D. This is the
forecaster's own previous decision, held at the prediction point (USE-6 as amended), and the last observation of the
series (the naive-forecast rule).

* No crossing between windows: each window starts on 1 September and the summer has no rows, so the first test day
  never reads a training label.
* Inside a test window, row D reads the label of test row D-1. That is the published bulletin a deployed model holds,
  not a leak.
* The later-rows probe flag (`later_row_records_label`: the next row's `previous_level` explains 0.923) is the channel
  that LEAK-9 (amended) excludes. Following the standing rule, I raise no issue for it.

**Level by period (fine)**

| Measure (by winter) | Range | All winters |
|---|---|---|
| Missing share | 4.4% (2013/14) to 10.1% (2000/01, 2014/15) | 7.22% (21,146 rows) |
| Same as today's level | 0.76 to 0.88 | |

Neither measure has a trend or a step. No test window loses or gains the column, and the dataset check raised no
`splits_feature_missing_in_test`. The missing share by month follows the season's edges: October 66%, November 17%,
December to March 4% to 6%, April 11%, May 23%.

**Missingness: one NaN, four causes (finding, cleaning/notes)**

The notes say a missing `previous_level` "marks a station without a row the day before, which means the bulletin's
band lay above it then, public at 17:00" (with "or the winter's first row" in the code comment). I split the 21,146
missing rows by cause:

| Cause | Rows | Share | Today: 1 Low / 4 High | Station's last level this winter = today |
|---|---|---|---|---|
| First row of the station's winter | 2,256 | 10.7% | 22.8% / 1.5% | (none exists) |
| D-1 has no row of any station (a whole-network gap in the file) | 2,278 | 10.8% | 43.4% / 5.8% | 0.50 |
| Band above the station on D-1, shown by another station of the same region with `elevation_th` > this station's elevation | 3,815 | 18.0% | 23.5% / 1.5% | 0.39 |
| Undetermined: no other station of the region has a row on D-1 (mostly one-station regions, 1.4 stations per region-day) | 12,797 | 60.5% | 30.2% / 1.1% | 0.42 |

Only 6 rows contradict the band reading: a peer row on D-1 whose band lies at or below the station.

* The whole-network gaps are days within a winter with no row for any of the ~100 stations. There are 40 such gaps in
  all winters and 11 inside the test winters:

  | Kind | Dates |
  |---|---|
  | Mid-winter | 2012-02-24/25 |
  | Season start | 2012-11-02 to 11-26, 2018-11-12 to 11-22 |
  | Spring | 2012-04-28, 2013-04-15, 2013-04-18, 2015-04-18, 2015-04-25, 2019-05-14 to 05-19, 2020-04-19/20, 2020-04-25 |

  The band cannot lie above every station, since `elevation_th` is at most 3000 m. So these are days without a
  bulletin in the file: spring and early-season bulletins were not issued daily, and some may be archive gaps. On the
  day after such a gap, the forecaster holds the last issued bulletin, not "yesterday's level". The column reports it
  as missing.
* So at least 4,534 of the 21,146 missing values (21%; first of winter plus network gaps) are not "the band lay above
  the station". The note overstates what the missing value tells. The model treats one NaN for all four causes. The
  network-gap rows differ in their label (43% Low and 5.8% High, against 30% and 1.1% for the undetermined rows).
* This is not a leak: every cause is known at 17:00 on D (the file's calendar, the station's previous rows, the public
  band). The weather and snowpack block shifted from D-1 has the same missing pattern, because it is joined on the same
  (station, D-1) key. A station's measurements on a no-bulletin day exist in reality but are absent from the file.

Options, mildest first (for the curator):

* **A. Keep the column and correct the note.** The missing value covers the band above the station on D-1, the
  station's first row of a winter, and days without any row in the file (no bulletin issued, 2,278 rows). My
  recommendation, because the column is as published and the causes are public at the issue.
* **B. As A, plus a feature `days_since_previous_row`.** This is the gap to the station's last row in the winter;
  missing on the first row. It separates the causes (network gaps: median 3 days, up to 169). The forecaster holds this
  too. It is a definition change, so it gets its own decision.
* **C. Fill `previous_level` with the station's last level in the winter.** Not recommended: that level equals today's
  on only 0.39 to 0.50 of the missing rows (0.82 on present rows), so the filled value would claim a persistence that
  is not there.

I ran no model for B. Whether it helps log loss is untested, so B is a question, not a measured gain.

**Column table (69 features + target)**

| Column | Meaning | Known at 17:00 D? | Dtype and cleaning | Verdict |
|---|---|---|---|---|
| `dangerLevel` (target) | the bulletin's dry-snow level at the station, 5 merged into 4 | label | ordered category, order as EAWS | fine |
| `previous_level` | the station's level in the D-1 bulletin (with its 08:00 update) | yes | ordered category, same order; NaN on 21,146 rows | fine. Notes overstate the meaning of NaN (above, option A) |
| `station_code` | IMIS station | yes | categorical, 130 levels | fine |
| `elevation_station` | station elevation, rounded to 100 m in this file | yes | number | fine |
| `datum` | issue day | yes | datetime | fine (notes: day of season helps) |
| 37 weather/surface columns (`Qs` .. `HN24_7d`, `MS_*`, `VW`, `DW`, `RH`, `TA`, ...) | 24 h means 18:00 D-1 to 18:00 D, from the station's D-1 row | yes, except the last hour (17:00 to 18:00), stated in the notes | numbers. `DW`=0/`VW`~1 wind-fill sentinel on 6,814 rows kept as published (noted) | fine. Same four-cause NaN as `previous_level` |
| snowpack profile (`TS0`-`TS2`, `Sclass2`, `zS*`/`S*`, `SWE`, `HS_mod`, `hoar_size`, ...) | SNOWPACK profile at 12:00 D, from the D-1 row | yes | numbers. `Sclass2` = -1 averaged in (noted) | fine |
| weak-layer block (`pwl_100`, `pwl_100_15`, `base_pwl` flags; `ssi/sk38/sn38/ccl_pwl[_100]`, `Pen_depth`, `min_ccl_pen`) | persistent weak layer flags and indices at 12:00 D | yes | flags categorical 0/1. Indices hold the data maximum for "no weak layer" (source rule, noted) | fine. Recording gap in 2018/19 (28%) and 2019/20 (11%) is noted. Missing indicators reach ROC AUC at most 0.52 |
| dropped: `elevation_th`, `warnreg`, `sector_id`, `set`, row number, forecast dates, `zS5` (constant), `zS4` (copy of `zSs`) | | | | dropping is right (part of the label, calendar code, bookkeeping) |

The weather and snowpack groups were audited in earlier rounds, and this round's definition change did not touch
them. I checked only that they share `previous_level`'s join key and so its missing pattern.

**Problems ranked**

1. **The missing `previous_level` (and the shifted weather block) is not only "band above the station".** At least 21%
   of the NaN come from the first row of a winter (2,256) or from days without any row in the file (2,278: e.g.
   2012-02-24/25, 2019-05-14 to 05-19). There the forecaster holds the last issued bulletin. Severity: a wrong
   statement in the notes, not a leak. Remedy A (note fix); B is optional and untested.

Nothing else. The construction, the timing, the dtype, the order and the level over time of `previous_level` all
hold.

</details>

<details><summary>Third round 2026-12-13: Split audit</summary>

Fresh panel, unanchored: read the definition, the record's front matter and `## Comments`, the dataset check, the
panel context and the probes. Not read: `## Review`, the decisions, the debate.

**Verdict: right, with two small notes.** The split matches its leaf. It keeps the floor and reaches the window
target. The newest winter is complete. No label crosses a cutoff, including through the new `previous_level`. A
monthly refit inside a winter gains almost nothing over the shipped refit once per winter.

**1. Walking the tree (SPLIT-36)**

| Question | Answer | What it rests on |
|---|---|---|
| Collection type | Panel Data | The record's tags. One row per station and day; 130 IMIS stations. |
| `[PAN.when]` | Predict after the covered period | The use case: tomorrow's bulletin at each station, the next winter. |
| `[PAN.units]` | The same units, with new ones joining | Each test winter has 114 to 121 stations. Stations not seen in training are 0 to 6 per window, 0% to 6.3% of the test rows (2011/12 has the most). |
| `[PAN.calendar]` | A shared calendar | `datum` |
| `[ORDER.order]` | Yes, recorded | `datum` is the issue date of the bulletin (`forecast_initial_date` is `datum` 17:00 on every row). |
| `[ORDER.windows]` | Yes | Nine one-winter windows each train on at least 50% of the rows. |
| `[ORDER.small]` | No | 292,837 rows, so the small-table path does not apply. |

The walk ends at **L-ORDER.windows**, which is the leaf in `split_leaf` and the split the definition ships. The regime
is a stream over time for known stations, and that is what the definition declares. There is no departure, no forced
leaf and no question left without an answer.

**2. Windows, floor and count (SPLIT-14, SPLIT-15, SPLIT-33)**

| Window | Test winter | Train share | Test rows | Test dates | 4-High rows | New-station share of test rows |
|---|---|---|---|---|---|---|
| r0 | 2019/20 | 0.940 | 17,447 | 173 | 300 | 0.026 |
| r1 | 2018/19 | 0.882 | 17,155 | 186 | 704 | 0.027 |
| r2 | 2017/18 | 0.834 | 13,908 | 155 | 755 | 0 |
| r3 | 2016/17 | 0.777 | 16,685 | 181 | 140 | 0 |
| r4 | 2015/16 | 0.723 | 15,820 | 171 | 161 | 0 |
| r5 | 2014/15 | 0.670 | 15,601 | 176 | 208 | 0.010 |
| r6 | 2013/14 | 0.615 | 16,155 | 157 | 160 | 0.008 |
| r7 | 2012/13 | 0.567 | 14,074 | 159 | 253 | 0.022 |
| r8 | 2011/12 | 0.523 | 12,902 | 149 | 422 | 0.063 |

* **Floor.** Every window trains on at least 50% of the rows, so no exception is needed. The next candidate, 2010/11,
  would train on 47.6%.
* **Window count.** The target is 9: an IID split's training side is 2/3 × 292,837 = 195k units, under 250k, which
  gives 3 repeats × 3 folds. The definition reaches 9.
* **Test size.** Each test window holds 12,902 to 17,447 scored rows, far above the minimum of 33.
* **Choice of windows.** The windows are the nine newest winters in a row. The floor forces this: no older winter
  qualifies, so there is no other choice to make. The splits comment says so.
* **Each window is a season.** A test window is a whole winter, so every window holds a full season.

**3. Horizon, refit cadence and gap (SPLIT-12, SPLIT-10, SPLIT-18)**

What the source states: it trains on 21 winters and tests on 2018/19 and 2019/20; it tunes on blocks of consecutive
winters (Sec. 3.4, 4.1); its operational nowcast in 2020/21 ran a fixed model through the winter. What is assumed: the
model is refit between winters. One winter per window was signed off on 2026-12-09.

**New test: monthly refit against refit once per winter.**
* Setup: LightGBM with fixed parameters, `previous_level` included, `datum` as day of season. For each month of the
  three newest test winters, the same test rows are scored by two models: one trained on all earlier winters (the
  shipped cadence); one also trained on this winter's rows before that month (a monthly refit).
* Result: log loss 0.5880 once per winter against 0.5858 monthly. The difference is −0.0023 (row-weighted). The
  monthly refit is better in 9 of 17 months. On change days the difference is −0.009.
* So the label of the current winter adds almost nothing once yesterday's level is a feature. One winter does not
  understate a deployed model.
* SPLIT-18 (weather windows of two weeks at most) does not apply here. The danger level changes on 12% to 24% of days,
  but the recent state reaches the model through `previous_level`, and the measured gain from refitting more often is
  about 0.002.

**Other window lengths weighed:**

| Window length | Windows above 50% | Assessment |
|---|---|---|
| Two winters (the source's test block) | 4 (2018-20, 2016-18, 2014-16, 2012-14) | Below the target of 9. |
| Half a winter | More windows | Would need a mid-winter refit, which the source does not do, and the test above shows no gain. |
| One winter (implemented) | 9 | Recommended. |

**Gap: none needed.**
* The label is published with the day it describes.
* `previous_level` is the bulletin of D−1, published at 17:00 D−1.
* The last training row and the first test row are 5 to 7 months apart (the summer).
* There are 0 rows whose `previous_level` comes from a day of another winter, so no training label reaches a test row
  and no label is in flight at a cutoff.
* The forecast-lead check: the inputs end at 18:00 D, one hour after the 17:00 issue. That hour is inside the row, is
  stated in the notes, and is not a gap between training and test.

**USE-3.** The time column is the moment the prediction is made: `datum` is the issue date of the bulletin, and every
input is taken from the day before.

**4. The newest period is complete**

* **Length.** 2019/20 runs from 2019-11-11 to 2020-05-04, 173 days. Its end date is within the range of the other
  winters' last dates (04-14 to 05-24; median about 05-08).
* **Rows per day.**

  | Winter | Rows per day (whole winter) | Monthly range |
  |---|---|---|
  | 2019/20 | 100.8 | 88 to 112 |
  | Earlier winters | 86 to 103 | 2016/17 to 2018/19: 64 to 114 |

* **Last month.** May 2020 has 4 days at 39 rows per day, which is a normal season end (May 2019: 58 rows per day).
* **Label shares.** The shares in 2019/20 are 1 Low 34.9%, 2 Moderate 33.6%, 3 Considerable 29.8%, 4 High 1.7%. They
  are within the range of earlier test winters (2013/14, 2015/16 and 2016/17 had 34% to 35% Low).
* **No cut.** The release dates from 2022, two years after the season ended, and nothing points to a download cut.

**5. Entity checks (SPLIT-13, LEAK-44)**

* **Stations recur across cutoffs.** That is the use case: known stations, next winter.
* **The new `previous_level` is a lag column that carries the previous day's label forward.** That is the LEAK-44
  pattern. Under the temporal split it never carries a test label into a training row: 0 rows link across a winter
  boundary.
* **Inside a test window,** the next row's `previous_level` holds the row's label. The later-rows probe flags this:
  `previous_level` explains 0.923. Only a method that reads other test rows can use this channel, so under the amended
  LEAK-9 it is not a leak and gets no issue.
* **Stations of one region on one day share a label.** That pairing stays within one test winter and never crosses the
  split.

**6. Findings, ranked**

1. **The check warning `meta_time_horizon_mismatch` follows from the data (minor).** The windows are declared as 12
   months, but a winter's rows span 136 to 186 days (stations get bulletins only from October or November to May).
   That is why the newest window spans 176 days. The window is right; only the warning needs explaining. Mildest
   remedy: one sentence in `splits_comment`, for example: "a window is a 12-month season from 1 September, whose rows
   span 136 to 186 days (Oct/Nov to Apr/May); the check's horizon warning follows from this". The curator then accepts
   the warning as following from the chosen split.
2. **The comment does not argue the refit cadence with a number now that `previous_level` is a feature (SPLIT-12;
   optional).** The comment argues the refit between winters from the source alone. The measurement now supports it:
   a monthly refit within the winter gains 0.002 log loss (9 of 17 months better) on the three newest winters.
   Remedy: add the number to the `**Horizon:**` block or the `splits_comment`. No change to the split.
3. **Facts only, no issue.**
   * The share of 1 Low in the test windows (25% to 35% in 5 of 9 windows, from 2013/14 on) is higher than in their
     training sides (17% to 20%). This is a real shift between winters, and the windows test it; the calibrated
     persistence baseline would also see it.
   * In 2018/19 the weak-layer block is missing for 31 stations (`base_pwl` PSI 0.61). This is already in the notes.
   * 2017/18 is the shortest winter in the data: it ends on 2018-04-14, with only 14 April days. It is not the newest
     winter.

Nothing in the split needs a re-split, a gap or a filter.

</details>

<details><summary>Third round 2026-12-13: Domain practitioner</summary>

Role: the SLF avalanche forecaster who sets the bulletin's dry-snow level at 17:00 (valid to 17:00 the next day,
updated at 08:00). I read the definition, the README, the record front matter and `## Comments` (not `## Review`, the
decisions or the debate), the panel context, the participant kit, the use case and metric guides, and the papers below.
One experiment of my own.

**Verdict**

**Fit: approximate.** The label is my own published decision and every input is one I hold at 17:00 (USE-3, USE-6 as
amended: yesterday's level is my own earlier decision, held at the prediction point). The main gap is the weather
forecast for the coming night and day: I always have it, and it is what drives the change days. As built, with
yesterday's level as an input, the task is mostly "will the level stay the same?". The model's top level answers
that as yesterday's level on 95% of station-days. Its probabilities still carry real change information: it ranks the
station-days that will change better than any other variant (ROC AUC 0.740). **Metric: partly.** Log loss is a proper
score of the probabilities I would read, and it ranks the candidates the same way an ordinal score does. But it
ignores the order of the levels. I would choose the ranked probability score (RPS). The 16% vs 47% change-day figure
does not mean the model without the level knows more about change days. It means that model departs from yesterday
on 30% of station-days, and 69% of those departures are wrong.

**1. Inputs at the moment of decision**

| Input | Held at 17:00? | Note |
|---|---|---|
| station, elevation, date | yes | |
| `previous_level` | yes | the bulletin in force; I start every assessment from it. It is missing on 7.2% of rows where the band lay above the station. I do know the region's level then; the task gives only the gap itself (minor) |
| weather 18:00 D-1 to 18:00 D | yes, but the last hour | fine |
| SNOWPACK profile at 12:00 D | yes | the operational model ran every 3 h (Pérez-Guillén et al. 2025) |
| **NWP forecast (COSMO-1) for the night and the next day** | **I always have it; the task lacks it** | the largest gap. A rise in danger comes from the snowfall and wind still to come. The operational model ran a 24-h forecast mode on COSMO-1 for exactly this reason (2022 Sec. 6.5; 2025 Sect. 3). The source does not publish these inputs, so the gap cannot be closed |
| observations, avalanche activity, field reports | yes | the human holds these, the model never does (Techel et al. 2025, NHESS 25:3333). It is fair to leave them out of a model set beside me |

**2. Target**

The published level is what I act on: the decision itself (USE-5). Two small caveats:
* The label includes the 08:00 morning update, a revision after the 17:00 decision. The source says it changes the
  level in under 3% of cases (2022 Sec. 3.1.1).
* The published level has a known conservative bias and sticks: "the regional forecast by human experts occasionally
  tends to err on the safe side" (2022 Sec. 6.6). The 2025 paper shows the bulletin staying high through periods with
  a persistent weak layer while the model's expected danger fell from 3 to 1.5.

A model fed `previous_level` learns that stickiness as well as the snowpack. That is correct for "predict the
bulletin". It is the reason the source called RF1* of "limited usefulness in operational avalanche forecasting"
(Sec. 6.4).

I would want probabilities per level and an expected level. The operational tool showed a level and an expected danger
value, which forecasters read against the sub-levels −/=/+ (2025).

**3. Rows and test**

One row is a station on a day. I decide per warning region and elevation band, with about 1.4 stations per region-day.
That is close enough. The test on the next winter of the same station network matches my use: the model is refit in
summer and used all winter.

The scored rows are only station-days at or above the band, so low stations are scored mostly on Low days. A deployed
tool is asked at every station every day. The record already names this, and the filtered rows are not released.

**4. Would I use it? The change days**

The question I take to any tool is: **"Should I change the level today, and in which direction?"** On 82% of
station-days the level does not change, and on those days I need no model. Its value is entirely on the 18% that
change.

Own experiment:
* Models: one fixed LightGBM configuration per window, early stopping on the last training winter, then refit; `datum`
  as day of season.
* Comparison: calibrated persistence fitted on the training side.
* Scope: the nine shipped windows, on the test rows with a previous level (mean 14,315 per window, 17.8% change days).
* Output: means over the windows.

| measure (test rows with a previous level) | calibrated persistence | model with `previous_level` | model without it |
|---|---|---|---|
| log loss (declared metric) | 0.545 | **0.467** | 0.674 |
| RPS (ordinal, lower is better) | 0.0515 | **0.0452** | 0.0718 |
| accuracy | 0.829 | **0.833** | 0.700 |
| change days: top level right | 0.081 | 0.159 | **0.470** |
| stable days: top level right | 0.990 | 0.978 | 0.751 |
| rising days: top level right | 0.000 | 0.118 | **0.410** |
| falling days: top level right | 0.160 | 0.200 | **0.532** |
| share of station-days where the top level differs from yesterday ("alarms") | 2.4% | 4.8% | 29.6% |
| alarm precision (the level did change) | 0.67 | 0.61 | **0.31** |
| alarm recall (share of change days flagged) | 0.08 | 0.17 | **0.52** |
| **change detection: ROC AUC of 1 − p(yesterday's level)** | 0.591 | **0.740** | 0.699 |
| direction right on change days (expected level vs yesterday's) | 0.82 | **0.91** | 0.90 |
| mean p of the true level on change days | 0.15 | 0.27 | **0.45** |
| off by two or more levels | 0.54% | 0.46% | 0.73% |

My fixed configuration reproduces the record's figures: 0.464 against 0.545, and change days 16.0% against 46.9%.

What this means for my use:
* **The 47% without the level is mostly a higher alarm rate, not more knowledge.** The model without the level departs
  from yesterday on 30% of station-days, where the level really changes on 18%. Seven of ten of its "change" calls are
  wrong (precision 0.31), and it gets a quarter of the stable days wrong. Ranked by its probability of change, it is a
  worse change detector (AUC 0.699) than the model with the level (0.740). As a tool I would stop reading it within a
  week, unless I used it only as an independent second opinion (below).
* **The model with the level knows more about change than its top level shows.** Its top level almost always repeats
  yesterday, because a level change is rarely the most likely single outcome at 17:00 without the coming weather. Its
  probability of change still ranks the days best. It gives the right direction on 91% of change days and puts 0.30
  probability on change on change days against 0.15 on stable days. Read as "probability that the level changes, and
  which way", I would use it to triage the ~130 stations.
* **Rising danger is the costly miss, and here no issue-time model does well.** The model with the level puts the
  higher level on top on 12% of rising days. I would not trust it to warn me of a storm. That is the missing NWP input,
  not a modelling failure: the rise is in weather that has not fallen at 17:00. The source's operational answer was the
  COSMO-1 forecast mode, which this task cannot reproduce.
* **Anchoring.** A second opinion that starts from my own yesterday's level inherits my stickiness and my
  conservative bias. SLF deliberately ran the version without the level as an independent "second opinion" (2022 Sec.
  6.6; 2025 abstract and Sect. 7.3). In practice I would want both: the anchored model's probability of change for
  triage, and the unanchored one's level as an independent check.

For the benchmark, the task as built (with the level) is a legitimate and harder-than-it-looks probabilistic task. The
gain over persistence sits exactly where my decision lies, on the change days: 1.78 against 2.23 log loss in the
record. Its use case is "the probability that the bulletin's level changes at this station", not "the model's level
set beside mine". The `use_case` text ("checks the danger level of each warning region against a model's
probabilities of each level") is accurate as long as it is read as probabilities. Reading the model's most likely
level would be close to useless, because it repeats yesterday.

**5. Metric**

* **Macro-F1, the source's criterion, does not score my decision.** A hard level at an arbitrary threshold, dominated
  by the 2% 4-High class. The fallback under MET-5/MET-6/MET-8 is right: the source fixes no threshold or cost, and the
  operational tool was read as probabilities and an expected level.
* **Log loss: acceptable, not my first choice.** It is strictly proper (MET-8) and punishes a confident "no change" on
  a change day hard, which is the error I fear. It is also unit-correct (station-day, MET-2). But it is blind to the
  order of the levels: mass on 1-Low when the truth is 3 costs the same as mass on 2-Moderate. The field scores the
  danger scale ordinally: off-by-one vs off-by-two (2022 Sec. 5.1), and the 2025 paper's MAE on the expected danger
  value against the sub-levels.
* **My choice: the ranked probability score (RPS).** Strictly proper and ordinal; the standard score for categorical
  ordered forecasts in weather verification. On these data it ranks the three candidates exactly as log loss does
  (0.0452 < 0.0515 < 0.0718), so the choice does not change today's conclusions. The library has no RPS. MET-10's "a new
  kind of score" counts for adding one, as a custom metric under MET-13.

Options for the curator (not a finding against the shipped metric):
* A. Keep `log_loss` as the fallback (as shipped). Proper; agrees with RPS on every candidate measured here.
* B. Add a custom `ranked_probability_score` (MET-13) and declare it as the fallback, naming log loss and macro-F1 in
  the reason.

Recommendation: A. The ordering of models agrees, and the metric is already decided on its own grounds. B is worth it
only if a second ordinal dataset wants the same metric.

**Gaps ranked by how much they change the task**

1. No NWP forecast for the validity period. This makes rising-danger days nearly unpredictable at 17:00 (12% top-1 with
   the level). It is the source's forecast mode and cannot be rebuilt from the published files. Already named in
   `fit_reason`.
2. Rows only at or above the bulletin's band. Already named.
3. The anchoring of `previous_level`: the model learns the bulletin's stickiness and its safe-side bias. This is
   correct for the stated target, but it is no longer the independent second opinion the source built. I would add one
   clause to the notes: what the level does to change days (the ROC AUC 0.740 against 0.699 above), so that a reader
   does not take the 16% figure to mean the task lost its change signal.
4. The label includes the 08:00 revision (under 3% of cases). Negligible.

**What an expert would change**

Nothing in the rows or features. Two optional text points:
* State in the notes that the model's value lies in its probability of change. Its most likely level repeats
  yesterday's on about 95% of station-days. The alarm and ROC AUC figures above are evidence for that.
* Optionally, the ordinal metric (option B above).

**Sources**

* Pérez-Guillén et al. 2022, NHESS 22:2031: Sec. 2.2 and 3.1.1 (17:00 issue, 08:00 update, under 3% changed);
  Sec. 5.1 (off-by-one, under 3% off-by-two); Sec. 5.5 and 5.6 (RF1 vs RF1*: accuracy 0.74 to 0.82 overall, rising days
  0.67 to 0.43, falling days 0.59 to 0.29); Sec. 6.4 ("limited usefulness in operational avalanche forecasting"); Sec.
  6.5 and 6.6 (forecast mode on COSMO-1, second opinion, the bulletin errs on the safe side).
  https://nhess.copernicus.org/articles/22/2031/2022/
* Pérez-Guillén et al. 2025, NHESS 25:1331: run every 3 h; nowcast from the past 24 h and forecast from COSMO-1;
  expected danger value against sub-levels (MAE ≤ 0.37); "second opinion".
  https://nhess.copernicus.org/articles/25/1331/2025/
* Techel et al. 2025, NHESS 25:3333: forecasters had the model output during production; humans hold observations the
  model lacks. https://nhess.copernicus.org/articles/25/3333/2025/
* Rules: USE-3, USE-5, USE-6 (amended), USE-8; MET-1, MET-2, MET-5, MET-6, MET-8, MET-10, MET-13.

</details>

<details><summary>Third round 2026-12-13: Blind review</summary>

**Blind review: dangerLevel (Swiss avalanche danger, IMIS stations)**

**Verdict: include.** It is a real forecasting task with honest timing and a sound temporal split. Persistence is
strong, and that should be stated alongside the results. One small preparation change is optional.

**What the task is.** The model predicts the dry-snow danger level (1 to 4; level 5 merged into 4) of the Swiss
bulletin at an IMIS station on day *d*. The inputs are that day's measured weather, the SNOWPACK-simulated snowpack,
and the previous day's rating. A forecaster or the SLF's operational model makes this prediction to produce the
bulletin. The source is Pérez-Guillén et al. 2022 (NHESS), with data on EnviDat (292,837 rows, 0 duplicate
station-dates).

**Checks against the source (CSV downloaded from EnviDat, deleted after the check)**
- **Features are lagged by one day on purpose.** The prepared row (station, *d*) holds the source features of
  (station, *d*−1): HS_meas matches for 100% of 185,631 rows, against 1.3% for the same day. `previous_level` equals
  the source rating of *d*−1 in 99.9% of rows; the rest are level 5 merged into 4.
- **Every input is known at prediction time.** The source window runs from 18:00 on *d*−1 to 18:00 on *d*, about the
  time the bulletin for *d* is published at 17:00. The paper's own set-up instead pairs the label with the window that
  runs over the forecast's validity period, so it uses future weather. The prepared table removes that, which makes it
  more honest than the paper.
- **Columns published with the label are dropped**, as they should be: the critical elevation, the forecast dates, the
  warning region and the sector.

**Concerns, ranked**
1. **Persistence dominates.** In the table below, "persistence" copies `previous_level`, and the LightGBM columns are
   trained on all earlier seasons. Accuracy in the last two seasons (2019, 2020) is 0.75 to 0.80, which matches the
   paper's RF 1* result (0.82). The weather and snowpack features add about 1 point of accuracy and about 5 points of
   macro-F1 over `previous_level` alone. The only real difficulty is the 15 to 20% of days on which the level changes.
   On those days the model with `previous_level` gets 17 to 27% right, and the model without it gets 44 to 52% right.
   Change: none to the data; report macro-F1 or ordinal error next to accuracy.

   | test season | majority | persistence* | LightGBM, no `previous_level` | LightGBM, `previous_level` only | LightGBM, all features | macro-F1, all features |
   |---|---|---|---|---|---|---|
   | 2016 | 0.32 | 0.84 | 0.68 | 0.80 | 0.80 | 0.64 |
   | 2017 | 0.31 | 0.88 | 0.73 | 0.85 | 0.84 | 0.65 |
   | 2018 | 0.46 | 0.79 | 0.68 | 0.78 | 0.78 | 0.65 |
   | 2019 | 0.41 | 0.77 | 0.65 | 0.74 | 0.75 | 0.64 |
   | 2020 | 0.33 | 0.80 | 0.69 | 0.78 | 0.80 | 0.63 |

   *Persistence is scored only on rows with a previous day.

2. **7.2% of rows have no inputs.** In 14,369 of the 200k sampled rows, all 66 weather, snowpack and `previous_level`
   columns are missing, because the station's previous day is not in the source (the source had filtered it out).
   These rows carry only station, elevation and date. Change: drop them, or keep them knowingly as a missing-input
   case.
3. **The label is noisy by nature.** The bulletin is a regional human forecast, and the paper puts
   forecast-versus-nowcast agreement at about 75%. That caps achievable accuracy. All stations on one date share a few
   regional ratings (on average 2 distinct levels per date), so the effective sample is closer to about 3,800 forecast
   days than to 290k rows. The temporal split handles this correctly.
4. **Class imbalance.** "4 High" is 2.1% of rows and includes the 226 level-5 cases.
5. **Licence not confirmed.** EnviDat lists the "WSL Data Policy", not CC; I could not read its redistribution terms.
   The paper itself is CC BY 4.0.
6. **Small things.** HS_meas and HS_mod correlate at 0.999, which is harmless. `previous_level` is categorical where an
   ordinal encoding would also work. The task gives no weight column.

**Not checked**
- The full WSL licence text.
- The 9 test windows themselves; I used my own season-based folds.
- The source's filtering steps between the 500,545 raw cases and the published file.

</details>

<details><summary>Third round 2026-12-13: Task gamer</summary>

**Verdict: not gameable within the protocol.**

Mean log loss over the 9 season splits (2011/12 to 2019/20), untuned LightGBM, the kit's scorer.

| Model | Mean | Per split |
|---|---|---|
| Class prior | 1.1705 | 1.009 to 1.241 |
| Baseline on features() as shipped | 0.6359 | 0.486 to 1.033 |
| Baseline without `datum` | **0.5205** | 0.412 to 0.621 |
| Without `datum`, plus one random column (3 seeds) | 0.5201 to 0.5202 | each split within 0.003 |

**Exploits:** none within the protocol.

Side note, transductive (not allowed, no leak under LEAK-9): a station's next-day row holds `previous_level`, equal to
this row's label in 271,691 of 271,691 consecutive pairs; about 93% of test rows would score near 0. Other stations on
the same date share one label on 20% of dates.

**Flaw that hurts an honest model.** `datum` is a raw timestamp in features(). Every test season lies past the
training dates, so trees misjudge it. Dropping it: 0.636 -> 0.521 on all 9 splits (worst split r8f0 1.033 -> 0.555).
A deployed model has the date: a modelling issue, not a leak. Day-of-season instead: 0.529.

**Attacks that found nothing**

* Feature timing: on rising days row d+1's HN24 holds 12.8 cm, row d's 5.0 cm (average day 5.1). Features end about
  the 17:00 issue (24-h means to 18:00, profiles 12:00), about 1 h past the prediction point: negligible. Yesterday's
  weather instead costs 0.062 (staleness).
* Missing-value pattern alone: 1.1667 vs prior 1.1705.
* Formats (decimal counts + missing flags): 0.854 vs 0.636; the counts encode the values.
* `previous_level`: equals the previous day's label, known at 17:00; signal. Without it 0.892.
* Copies across the split: none (no duplicate station-date; 21,145 identical-feature rows are all-NaN).
* Training rows from the future: none (training ends 5-6 months before each test season).

**Could not check**

* Label-dependent filters in the source paper (drops some 4-High rows with little snow, dry-snow days only, stations
  at or above the critical elevation). 4-High rate 1.0% where HN72_24 < 30 cm, 7.6% elsewhere.
* 08:00 updates: labels from 2013 use the morning update where one exists; after the prediction point, changes < 3%
  of labels, no feature carries it.
* No competition/leak threads found; EnviDat row lookup not tried.

Sources: Pérez-Guillén et al. 2022, NHESS 22, 2031; follow-up NHESS 25, 1331 (2025).

</details>

<details><summary>Third round 2026-12-13: Precedents</summary>

Read: the definition, the record's front matter and `## Comments` (not `## Review`, the decisions or the debate), the
panel context, the dataset check, the claims, the probes; the decision register (7,373 decisions, 109 flags; this
dataset appears under opposite outcomes for TP-10, LEAK-10 and EV-4). Rules read: TP-10, MET-5/6/8, USE-6, EV-4.

**Verdict: every decision on trial is consistent with its precedents. The reversals of 2026-12-12 bring the record
back into line with them. I found no departure that lacks a reason, so this report has no reflection prompts.**

**One test run (TP-10 leg 1 against a fitted series forecast)**

In crms_phragmites_cover (2026-11-02, Andrej) the bar was the best forecast built from the station's own series,
"fitted ones included". The record compares the model with calibrated persistence (P(level | yesterday's level)) and
nothing stronger. So I fitted a LightGBM on the station's level series only and compared it with calibrated
persistence and with LightGBM on all shipped features:

* Series-only inputs: levels D-1 to D-7, run length, day of season, station.
* Full model: all shipped features, with `datum` as day of season.
* Both models: one configuration, early stopping on the last training winter, then refit.
* Windows: the nine shipped windows.

| Rows (mean of 9 windows, log loss) | Calibrated persistence | Series-only LightGBM | Full LightGBM | Full - series (± SE) | Full ahead |
|---|---|---|---|---|---|
| With a previous level (92%) | 0.545 | 0.550 | 0.467 | -0.083 ± 0.007 | 9 of 9 |
| All test rows | 0.594 | 0.594 | 0.523 | -0.071 ± 0.007 | 9 of 9 |
| Change days | 2.229 | 2.134 | 1.798 | -0.336 ± 0.026 | 9 of 9 |
| Stable days | 0.182 | 0.206 | 0.180 | -0.027 ± 0.003 | 9 of 9 |

* A week of the station's own levels adds nothing over calibrated persistence (0.550 against 0.545). So calibrated
  persistence is the strongest series forecast, and leg 1 holds against the crms bar.
* The full model reproduces the record's figures (0.467 here, 0.464 recorded).
* Its change-day accuracy is 9% to 26% per window, which matches the record's 16%.

**Decisions on trial**

1. **The task returns under TP-10 (issue 7 B undoes the retirement of issue 6 C): consistent.**
   * Closest precedents:
     * crms_phragmites_cover (2026-11-02, Andrej): retired; the forest came within 1.1% of a fitted last-value
       forecast.
     * rain_in_australia (2026-10-26, Lennart): kept; ROC AUC 0.849 against 0.754 for the best series forecast, 9 of
       9 windows.
     * ashrae_great_energy_predictor_iii (2026-10-15) and g_research_crypto_forecasting (2026-10-22): kept.
   * Here the lead over the best series forecast is 15% relative, in 9 of 9 windows (above). That puts the case with
     the kept tasks, not with crms.
   * The retirement of 12-12 read leg 1 on macro-F1. Both the retirement and the return name their fact.
2. **`previous_level` as a feature (issue 3 now A): consistent.**
   * USE-6 (Must) says anything known at the prediction point is an input; its amendment of 12-12 adds that the
     actor's own earlier decision counts if the actor holds it.
   * TP-10 leg 2 allows the target's last observation when the actor reads it (rain_in_australia, RainToday).
   * pips2_clinician_survival_predictions (2026-11-30, Andrej) added the clinicians' agreed estimate and was scored
     against band shares of the clinicians' levels. That is the same kind of calibrated human baseline used here.
   * The decision of 12-09, to leave the level out as the source built it, was the departure from USE-6. The return
     corrects it.
   * The source dropped the level (RF1*) because the model "too strongly favours persistency". USE-6 is a Must and
     outranks a preference for the source's own inputs.
   * The cost (change-day accuracy 16% with the level against 47% without) is stated in the notes. That matches how
     rain_in_australia recorded the with/without figures.
3. **Metric `log_loss` as a fallback, with macro-F1 named as the source's (issue 4 now B): consistent.**
   * Precedents: alerce_ztf_light_curve_classes (2026-11-30, Andrej): log loss over the paper's tuning criterion,
     because astronomers threshold the class probabilities; covertype (2026-10-21, Lennart): log loss as a fallback,
     not the paper's accuracy; heart_disease and gusto_i_mi_mortality: log loss from context.
   * MET-6 applies: the source fixes no threshold or cost, and the forecaster reads the model's probabilities (2025
     paper).
   * The f1_macro sign-off of 12-09 was the outlier against these. The reversal of 12-12 returns to them.
   * TP-10 as amended on 12-12 says the metric is decided before the leg is read, never for the verdict it gives. The
     metric change came in the same turn as the return. Even so, the stated reasons are independent of the leg (no
     fixed threshold, probabilities used, the 4-High threshold sensitivity), and they match alerce's.
   * The record reports the leg under both metrics, as the amendment asks. No issue.
4. **Licence shipped with a note (issue 5 A): consistent.** EV-4 (Must) says a licence is never evidence and is a
   one-line note. Same outcome as london_passenger_mode_choice (2026-11-30) and pump_it_up_tanzania_water_points
   (2026-12-01). In the register's EV-4 pairs, the two excludes are the Tanzanian duplicate choice, not licences.
5. **Split: nine one-winter windows, no gap, L-ORDER.windows: consistent.** It is the same shape as
   american_companies_bankruptcy: nine yearly windows, the oldest training on 52.3%, no gap with final labels. The
   horizon was signed off 12-09.
6. **The date's station make-up as a protocol line, not a leak (issue 2 B):** this follows the standing rule (LEAK-9
   as amended 12-12). It is not raised.

**Drift and amendments**

* The same curator reversed three positions on this dataset within 12-09 to 12-12: the metric, `previous_level`, and
  retire then return. Each reversal names its fact: the USE-6 and TP-10 amendments, the metric reason, and the
  log-loss persistence test. Each moves the record toward its precedents.
* No exception of a third kind: TP-10 is met as written.

</details>
