---
unique_name: swan_sf_solar_flare
name: 'SWAN-SF: Multivariate time series dataset for space weather data analytics (SHARP active-region parameters with GOES flare labels)'
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
- 'Features: Read Later'
- Panel Data
original_source: Other
year: '2020'
collection_period: May 2010 - Aug 2018
domain: physics & astronomy
required_split:
- Temporal (NON-IID)
problem_type: Binary Classification
original_data_state: Other
source_links:
- https://doi.org/10.1038/s41597-020-0548-x
- https://doi.org/10.7910/DVN/EBCFKM
v2_path: datasets/_dev/tabarena-v0pt2/swan_sf_solar_flare/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: the SWAN-SF benchmark (Angryk et al. 2020): 51 SHARP magnetic-field parameters of 4,098 active regions from May 2010 to 2018 at a 12-minute cadence, labelled with the largest GOES flare in a prediction window after each observation window, in five time-segmented partitions; physics and astronomy has no accepted dataset, but the release is multivariate time series that we must cut into one row per forecast.
- Source: Angryk, Martens, Aydin, Kempton, Mahajan, Basodi, Ahmadzadeh, Cai, Filali Boubrahimi, Hamdi, Schuh and Georgoulis, "Multivariate time series dataset for space weather data analytics", Scientific Data 7:227, 2020 (doi 10.1038/s41597-020-0548-x; full text read through Europe PMC, PMC7351763); data on Harvard Dataverse, "SWAN-SF" (doi 10.7910/DVN/EBCFKM, version 1 released 2020-04-24, CC0): `partition1_instances.tar.gz` to `partition5_instances.tar.gz` (0.7 to 1.5 GB each, 5.7 GB together), `SWAN.tar.gz` (735 MB, the per-region series) and `addenda.tar.gz` (34 MB); not opened. As published (abstract, Methods): "4,098 MVTS data collections from active regions occurring between May 2010 and December 2018, includes 51 flare-predictive parameters, and integrates over 10,000 flare reports" (the SHARP series used runs 2010-05-01 to 2018-08-31); each instance is a slice with an observation window, a latency and a prediction window, "labeled with the magnitude of the largest flare (if any) that occurred in that HARP during the prediction window"; 730 M-class and 50 X-class flares, "Among 4,098 MVTS, only 27 contain X-class flares and 178 have M-class flares"; five partitions with "non-overlapping time segments" and about 90 M- and X-class flares each; the binary schema "M- or X-class flares (≥M1.0) are considered flaring".
- Use case: a space-weather forecast centre issues the chance of an M- or X-class flare from an active region over the next hours from the magnetograms seen so far; the paper: "Successful flare predictions via machine learning models trained and tested on this dataset intend to (1) tackle a central problem in space weather forecasting", with "operational (research-to-operations)" benefits; fit direct (features up to the issue time, the label in the window after it). Regime temporal (the source's time-segmented partitions, SPLIT-19), with the active region as a group inside it (SPLIT-13). Event prediction from current measurements, not future values of a series, so in scope by SEL-11.
- Siblings and duplicates: `solar_flare` (`TBD -> 2nd Tier`, Outdated and Data Quality Issue; UCI 1989, McIntosh classes, 1,389 rows): the same target from another source, no duplicate (PROV-4). No other flare record. External collections: none found.
- Better data: found as better data for `solar_flare`; no further search this round. The record's third link (Zenodo 15570399) is not SWAN-SF but another dataset, "Solar Flare Prediction Dataset: SHARP Magnetic Field Parameters for Machine Learning" (Žilinskas, Imperial College London, 2025: processed SHARP parameters for 2023-01-01 to 2025-05-31, normalisation parameters, a chronological 90/10 split); moved here from the links (PROV-12).
- Papers and pages: the Scientific Data paper and the Dataverse page; the paper's references 52 and 53 on under- and oversampling for flare prediction.
- Metric: none found in the data paper (its text discusses partitions, class imbalance and sampling and names no score), so the fallback `roc_auc` for M or X against the rest (MET-1, MET-8). The flare-forecasting field often reports the true skill statistic at a threshold; the source fixes none (MET-6); inputs none.
- Risks for /add-dataset: scope: each instance is a slice of time steps by 51 parameters; a tabular row takes the parameters at the end of the observation window or summaries of the window, and SEL-12 asks whether tabular models stay competitive with time-series models on it (judged per dataset; `Time-series (Classification)` to weigh); the window lengths of the released partitions to confirm from the files (the paper makes them user-defined); slices of one region overlap in time within a partition (SPLIT-29); rare positives (5% of the regions have an M or X flare); the addenda's undersampled set is not the population (keep the natural class mix); 5.7 GB of per-slice files (`Needs extensive data wrangling`).
- Priority: gap + (physics & astronomy has no accepted dataset), use case + (space-weather forecasting named by the source, direct fit), source + (a Scientific Data paper and a Dataverse release), shape + (thousands of regions over eight years, temporal and grouped), risk - (a time-series release to cut into rows, rare positives).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through better data for `solar_flare`.
- as published: 4,098 active-region (HARP) time series, May 2010 to Dec 2018, 51 flare-predictive SHARP magnetic-field parameters at 12-minute cadence (over 520,000 hours of activity), more than 10,000 ...; target: Largest GOES flare class produced by the active region in the next 24 h (X, M, C, B, flare-quiet); usually binarised as M/X vs rest; access: open.
- Why: Same target as solar_flare (flares of class C/M/X from one active region within the next 24 h) and use case; the features describe the same object at the prediction point, measured better: vector-magnetogram SHARP parameters instead of the McIntosh sunspot classification
- Adds: Thousands of active regions over a solar cycle instead of 1,389 rows (about 350 unique), real time order and region IDs for a temporal/grouped split, a published partition scheme, rare M/X labels from cross-checked GOES reports. Risks: delivered as multivariate time series; a tabular task takes the point-in-time ...

**Assessment (AI, 2026-11-27):** built from the release (dataset-builder, not yet reviewed). Collection facts set from the files and the paper: `Panel Data` (active regions on one calendar, an instance every hour), `Samples: Over Time`, `Time: Dated` (the observation window's dates in each file name), `Target: Fixed Delay` (the largest flare in the 24 hours after the window), `Entities: Recur` (3,205 regions, a median of 94 and at most 240 hourly instances each), `Features: Read Later` (the definitive SHARP series, reprocessed after the region has crossed the disk: its final identity and calibration; the paper: "we have used the definitive series ... The NRT series is useful for space weather forecasting in an operational context"). The release holds 331,185 instances from 2010-05-01 to 2018-08-17, 1.9% M or X, with holes of months after April 2016.

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (text fixes made: the LEAK-9 protocol line, the definitive-series mechanism and its measurement on the 2014-09 window, flare counts per window, the helicity note, `n_missing_steps`, the history counts, the date's cost as a note); disputed: LEAK-10 (keep the definitive SHARP series unmeasured; now measured, +0.002 ROC AUC for the model, +0.025 for the raw helicity), MET-8/MET-10 (ROC AUC or `log_loss`); for the curator: issues H, 1-3, 5-6. Priority 3: gap +, use case 0, source +, shape +, risk - (use case: the fit is approximate, the inputs are the definitive series; risk: an open Must issue on the later-read series and the TP-4 step-2 call on untuned evidence).

CC (2026-12-09, Andrej): issue 2, B ("Option B: Tuned runs first."): tuned runs made on the five shipped windows (24 LightGBM configurations and the logistic C chosen on each training side's last six months, 3 seeds); by log loss a tuned logistic regression beats `TOTUSJH_last` fitted alone on four windows by 6% to 13% and ties on 2014-09, a tuned LightGBM on three; the ship call that follows is issue 7.

CC (2026-12-09, Andrej): the declared metric (log_loss) is checked, issue 3, B ("Option B: Log loss."): `Metric.from_context("log_loss")` replaces the ROC AUC fallback, for operational verification of probabilities, the event rate's shift across the cycle (1.6% to 4.2%) and the ROC AUC ceiling (0.92 to 0.98 for every method).

CC (2026-12-09, Andrej): issue 5, ok: `xr_max_12h` kept as implemented (A), under the protocol line.

CC (2026-12-09, Andrej): issue 6, B ("Option B: Run one first."): a 1D convolutional network on the 60 steps of the 24 SHARP parameters scores within a mean of 0.0001 log loss of LightGBM on their 120 statistics (ahead on four windows, behind on 2013-09 by 0.011), so tabular models stay competitive and the task stays in scope.

**Assessment (AI, 2026-12-09):** metric changed to log loss; `dataset check` 0 errors, 2 warnings (`C_flares_12h = 0`, 5 windows against 9), 1 info; 309,907 rows, 128 features, 5 windows. Task probe on log loss: dummy 0.112, linear 0.059, `TOTUSJH_last` 0.060, random forest 0.062, untuned LightGBM 0.092. Tuned logistic regression against the fitted helicity: -0.0045 log loss on average (SD 0.0030 over the windows), ahead on 4 of 5; untuned LightGBM and CatBoost behind it on all 5. Sequence model against the 120 statistics: a mean difference under 0.0001. Refit check for H (LightGBM refit monthly, September 2013 to February 2016): without the date the pooled log loss is 0.0565 to 0.0568 for refits every 1, 3, 6 or 12 months and a 12-month-old model scores as a fresh one; with the date 0.0622 monthly to 0.0678 yearly. Notes on the helicity, the series and the date in `curation_comments` updated with these numbers.

CC (2026-12-09, Andrej): the declared horizon (3 months, gap 24 h, ten windows starting 2015-12-01, 2015-09-01, 2015-06-01, 2015-03-01, 2014-12-01, 2014-09-01, 2014-06-01, 2014-03-01, 2013-12-01 and 2013-09-01) is checked, B ("Reply (B): 3 months, gap 24 h"): a monthly refit check finds no ageing of the relation without the date (pooled log loss 0.0565 to 0.0568 for refits every 1 to 12 months), so the cadence follows what the windows can score; ten quarterly windows reach the nine-window target, train on 50.3% to 95.8% of the rows, and the gap is the label's day; the newest window rests on 2 flaring regions and 6 flares.

CC (2026-12-09, Andrej): issue 1, ok: the definitive SHARP series kept with the measured note, as implemented (A).

**Assessment (AI, 2026-12-09):** windows changed to ten quarters (September 2013 to February 2016, gap 24 h); `dataset check` 0 errors, 1 warning (`C_flares_12h = 0`, as before; the window-count warning cleared at 10 of 9), 1 info; 309,907 rows, 128 features, 10 windows of 10,990 to 20,102 test rows (131 to 653 M or X rows, 1.0% to 4.2%). Task probe on log loss (10 windows): dummy 0.113, linear 0.060, random forest 0.060, `TOTUSJH_last` 0.063, untuned LightGBM 0.093. Tuned runs (3 seeds): a tuned logistic regression beats `TOTUSJH_last` fitted alone on 8 of 10 windows by 7% to 18% and is within 0.0012 on 2014-09 and 2014-12 (mean -0.0050, SD 0.0035); a tuned LightGBM on 7 of 10 (mean -0.0009, SD 0.0089); untuned LightGBM behind on 9, CatBoost on all 10. Figures measured on the five six-month windows (the near-real-time comparison, the sequence model, the protocol probe) are dated as such in the definition.

CC (2026-12-09, Andrej): issue 7, ship (A), as implemented: a tuned logistic regression beats `TOTUSJH_last` fitted alone on 8 of the 10 quarterly windows by 7% to 18% of its log loss and is within 0.0012 on the other two, so the record keeps `TBD -> Yes` and the helicity note gives the tuned numbers.

CC (2026-12-09, Andrej): the declared split (temporal on `obs_end`, ten three-month windows from September 2013 to February 2016, each trained on every instance up to 24 hours before the window, the label's day) is checked, as implemented.

CC (2026-12-09, Andrej): verdict ship; every review issue and the horizon are resolved, the definition stays as built (M or X flare in the next 24 hours, 309,907 hourly instances, 128 features, ten quarterly windows on `obs_end`, log loss).

**Assessment (AI, 2026-12-09):** issue 7, the split and the verdict as implemented: nothing changes in `dataset.py` (309,907 rows, 128 features, 10 windows of 10,990 to 20,102 test rows, 1.0% to 4.2% M or X; `dataset check` 0 errors, 1 warning, `C_flares_12h = 0`); nothing is left open in the review.

## Review

**Outcome:** added. SWAN-SF (Angryk et al. 2020, CC0): will an active region produce an M- or X-class flare in the
next 24 hours, from 12 hours of its SHARP magnetic-field parameters summarised by the source authors' own statistics;
309,907 hourly instances (May 2010 to February 2016, 1.96% M or X), ten three-month test windows (September 2013 to
February 2016; five six-month windows until 2026-12-09) with a 24-hour gap, scored by log loss (ROC AUC until
2026-12-09). The review panel recommends shipping after changes, and its
text changes are made. Validity: the label is "M or X in the region in the 24 hours after the window" on all 216,180
rows where it can be checked; the flare and X-ray history columns are past-only. Two leaks were found: a
region's later test rows give its outcome away (log loss 0.0595 to 0.0149 by linking a region's rows, 0.0253
without linking), now covered by a protocol line; and the SHARP values are the definitive series, made after the
region crossed the disk, kept with a measured note (issue 1): on one six-month window, trained and tested on the
near-real-time series, a tuned LightGBM's log loss is 4% lower and the fitted helicity's 18% higher. Value: the total current
helicity alone scores ROC AUC 0.915 to 0.989; by log loss, a tuned logistic regression leads it on eight of ten
quarterly windows by 7% to 18% (H; issue 2 on the five six-month windows; the ship call in issue 7), and a sequence
model on the 60 steps does no better than the source's statistics (issue 6). Decided 2026-12-09: log loss (3),
`xr_max_12h` kept (5), the definitive series kept (1), ten quarterly windows after a refit check that finds no decay
with model age without the date (H), shipped over the helicity (7), the declared split checked, verdict ship.
Weighed: a peer-reviewed CC0 source and a large table (+) against few flares per window (-).

**Main points:** Ships (2026-12-09): the tuned methods lead the helicity on eight of ten quarterly windows (7, A);
the metric, the split and the horizon are signed off. Nothing is open. Second round (2026-12-12, for Andrej): no
issue reopened.

**Record judgment:** valid. Real instrument data (SDO/HMI vector magnetograms) with GOES flare labels, a use case the
source names (operational flare forecasting), a split that matches it. The fit is approximate: the inputs are the
definitive series a forecaster does not have at the time. The panel's text fixes are made in the definition's notes. The date stays a feature: the framework leaves a time column out of
the inputs only when it dates the label, and `obs_end` is the prediction point, so the note gives its cost (on the
ten windows, a tuned LightGBM's log loss is higher with the date on five, by up to 0.025).

**Horizon:**

* **Verdict:** three-month windows, a 24-hour gap and the history cut at 2016-03-01, signed off 2026-12-09 after a
  refit check (medium confidence: the newest windows rest on few regions).
* **Problem:**
  - The source fixes the forecast horizon (24 hours) and latency 0, but not how often a model is refit.
  - Six months is the shortest length at which every window holds at least 9 flaring regions and 25 M or X flares.
  - On seismic_bumps the cadence was settled only after a refit was measured against the window's model[^seismic].
* **Length:** 3 months, a quarterly refit: a model refit monthly scores the same as one refit every 3, 6 or 12 months
  without the date, so the length follows what the windows can score. Each M or X flare labels about 15 consecutive
  hourly rows, so a window's score rests on its flares (6, 19, 21, 18, 27, 35, 18, 22, 43 and 40, newest first) and
  its 2 to 14 flaring regions, not its rows.
* **Gap:** 24 hours, the label's delay: the label window closes a day after the prediction point. With it, no
  training row has a label still open at a window's start and no M or X flare is shared between training and test.
* **Time frame:** ten quarterly test windows, 2015-12 back to 2013-09 (10,990 to 20,102 test rows each), training
  from May 2010 on 95.8% down to 50.3% of the rows. The data ends in February 2016 because the release thins out after
  it (holes of months, 3 flaring regions in 30 months). A window before September 2013 would train on under half of
  the rows, below the 50% floor[^split50]. The windows cover the solar cycle's peak (4.2% M or X in the oldest window)
  and its decline (1.0% in the newest).
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | 6 months, gap 24 h, history to February 2016 (implemented until 2026-12-09) | five windows, training 92%, 82%, 71%, 60% and 50.3% of the rows | 5 windows of 23,788 / 31,250 / 36,327 / 32,402 / 30,242 rows; 25 / 39 / 61 / 40 / 83 flares; 9 / 12 / 17 / 23 / 24 flaring regions | covers the peak and the decline; every window scorable | 5 of the 9 windows the rules aim for; the cadence is ours |
  | B | A, after a measured refit check | a monthly refit against the window's model on 2 to 3 windows, then A or a shorter window | as A | the same footing as seismic_bumps | compute; the shorter windows it might favour fail on events (C) |
  | C | 3 months (implemented) | ten windows | 10 windows; newest 12,798 rows, 6 flares, 2 regions; 6 of 10 under 25 flares | close to the 9-window target | the newest window rests on 2 regions and 6 flares |
  | D | 12 months | two windows (a third at 40% training by exception) | 55,038 rows / 64 flares; 68,729 / 101 | many flares per window | below 3 windows without an exception; a yearly refit |
  | E | Source partitions P3 to P5 | the source's five region-balanced partitions as periods | 3 periods; P3 trains on 48.9% | the source's periods | the partitions overlap by 10 to 11 days and are not refit periods; P5 runs mostly past the history cut |

* **Recommendation:** A. B only if you want the cadence measured, as on seismic_bumps; the shorter windows it could
  favour leave the newest window too few flares to score[^split12][^split14]. **Decision:** A, B, C, D or E?

**Notes for the AI:** B: refit LightGBM monthly inside the 2014-09 and 2015-03 windows (training on everything before
each month, 24-hour gap) and compare its ROC AUC per window against the window's single model; report in a table.
C: `TemporalSplits(window=3, ...)` with the ten newest quarterly cutoffs; D: `window=12` with cutoffs 2015-03-01 and
2014-03-01. Then `dataset check`, rewrite `splits_comment` and `task_summary.split`.

[^seismic]: seismic_bumps (2026-11-19/20): the window length was rethought from the use case and settled after a
  daily refit did not beat the window's model.
[^split12]: **SPLIT-12** (Should): the horizon is a human judgment from the source: how far ahead the actor predicts,
  the refit cadence; choose the test windows to match it and write the reasoning down.
[^split14]: **SPLIT-14** (Must): at least 3 test windows, each with enough scored units (33) to score.
[^split50]: **SPLIT-14** (Must): "Every window trains on at least 50% of the data. A window under 50% is the
  curator's exception for that dataset, down to 30% and never below".

**Andrej (2026-12-09, discuss):** Do a refit check and then suggest a split that respects the gap while providing a reasonable refit schedule for this task

**Answer (AI, 2026-12-09):** How fast does a model age on this task, and which windows give a refit schedule with the label's delay as the gap?

* **The label's delay (the gap):**
  - The label is the largest flare peaking in the 24 hours after the window (latency 0); the latest label flare
    peaks 24 h 11 min after `obs_end`, and the GOES event list that names it is issued in near real time. A row's
    label is known about one day after its prediction point, so the gap stays 24 hours[^h1].
  - The inputs come later than the label: the definitive SHARP series is processed after the region has crossed the
    disk (up to about two weeks; issue 1). That delays when a training row exists as shipped, not when its label is
    known. A model one month older than the fresh one scores the same (the decay table, age 1), so a gap of two
    weeks to a month would cost nothing measurable.
* **Refit check:** regularised LightGBM (400 trees, 2 seeds), refit at every month start from September 2013 to
  February 2016 on the rows ending 24 hours before it, each model scored on every later month; once without the date
  and once with it (the shipped inputs). A cadence of c months predicts each month with the model of the newest
  refit point on its c-month grid; all cadences score the same 154,009 rows (September 2013 to February 2016).

  | Refit cadence | Log loss (ROC AUC), without the date | Log loss (ROC AUC), with the date |
  |---|---|---|
  | 1 month | 0.0566 (0.971) | 0.0622 (0.966) |
  | 3 months (implemented) | 0.0567 (0.971) | 0.0650 (0.964) |
  | 6 months (implemented until 2026-12-09) | 0.0565 (0.971) | 0.0657 (0.963) |
  | 12 months | 0.0568 (0.971) | 0.0678 (0.967) |

  Decay: a model k months old against the fresh model on the same month, mean over the 18 to 29 refit points with
  that age (the log-loss difference, then the mean relative difference):

  | Months since refit | Without the date | With the date |
  |---|---|---|
  | 1 | -0.0001 (-0.2%) | -0.0003 (0.0%) |
  | 3 | 0.0000 (-0.2%) | -0.0004 (+2.8%) |
  | 4 | +0.0002 (+0.2%) | +0.0020 (+3.3%) |
  | 6 | +0.0007 (+0.9%) | 0.0000 (+1.9%) |
  | 9 | -0.0001 (-0.4%) | +0.0003 (+1.3%) |
  | 12 | -0.0002 (-0.6%) | +0.0011 (+3.5%) |

  - Without the date, a model 12 months old scores as a fresh one, and the cadence moves the pooled log loss by 0.6%
    (0.0565 to 0.0568): the relation between the magnetic parameters and the flares does not drift measurably over
    the 30 months.
  - With the date as an input, the score depends on the cadence (0.0622 monthly, 0.0678 yearly, 9% apart) and a
    model loses 2% to 3.5% after three months: the trees extrapolate the date past the training range. The date is
    an input by the framework (the date note in the definition), so the shipped task rewards frequent refits for that
    reason only.
* **What each cadence leaves to score** (every window trains on at least 50.3% of the rows; the target for 309,907
  rows is 9 windows[^h2]):

  | Window length | Windows | Rows per window | M or X flares per window | Flaring regions per window | Newest window |
  |---|---|---|---|---|---|
  | 1 month | 30 | 2,835 to 7,791 | 0 to 27; 12 of 30 under 5 | 0 to 8 | 3,791 rows, 4 flares, 1 region |
  | 3 months (implemented) | 10 | 10,990 to 20,102 | 6 to 43; 6 of 10 under 25 | 2 to 14 | 12,798 rows, 6 flares, 2 regions |
  | 6 months (implemented until 2026-12-09) | 5 | 23,788 to 36,327 | 25 to 83 | 9 to 24 | 23,788 rows, 25 flares, 9 regions |
  | 12 months | 3 (the newest a half-year: the data ends in February 2016) | 23,788 to 67,577 | 25 to 123 | 9 to 46 | as 6 months |

  - Three-month windows, newest first (start, training share, M or X rows, flares, flaring regions): 2015-12, 95.8%,
    131, 6, 2; 2015-09, 92.3%, 290, 19, 7; 2015-06, 87.6%, 317, 21, 6; 2015-03, 82.2%, 190, 18, 6; 2014-12, 75.7%,
    463, 27, 9; 2014-09, 70.5%, 452, 35, 9; 2014-06, 65.6%, 263, 18, 9; 2014-03, 60.0%, 267, 22, 14; 2013-12,
    54.9%, 653, 43, 13; 2013-09, 50.3%, 604, 40, 11.
  - One month leaves September 2013 without any M or X row, 12 of 30 months with under 5 flares and 6 with a single
    flaring region; a monthly window's score turns on one or two regions.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | A | 6 months, gap 24 h (implemented until 2026-12-09) | five half-year windows, September 2013 to February 2016 | 25 to 83 flares and 9 to 24 flaring regions per window; a half-yearly refit | 5 of the 9 windows the rules aim for; the refit check does not favour six months over three |
  | B | 3 months, gap 24 h (implemented) | ten quarterly windows, cutoffs 2015-12-01 back to 2013-09-01, training 50.3% to 95.8% | reaches the 9-window target; a quarterly refit, which the refit check shows costs nothing against six months; follows the cycle's decline in finer steps | the newest window rests on 2 regions and 6 flares, and 6 of 10 windows hold under 25 flares, so a window's score turns on a few regions |
  | C | 1 month, gap 24 h | thirty monthly windows | the cadence that best serves the date input | a month without M or X rows; 12 of 30 months under 5 flares, 6 with one flaring region |
  | D | 12 months, gap 24 h | two years and the final half-year | 100 to 123 flares in the full years | 3 of 9 windows; a yearly refit; the newest window is not a year |

* **Recommendation:** B: the refit check finds no ageing of the physical relation, so the cadence is set by what the
  forecaster can refit and what the windows can score; a quarterly refit reaches the 9-window target with every
  window above the 50% floor, and the gap stays the label's day. A if a window's score should rest on at least nine
  flaring regions. **Decision:** keep A, or change to B, C or D?

**Notes for the AI:** B: `TemporalSplits(window=3, unit="months", gap=24, gap_unit="hours", cutoffs=("2015-12-01",
"2015-09-01", "2015-06-01", "2015-03-01", "2014-12-01", "2014-09-01", "2014-06-01", "2014-03-01", "2013-12-01",
"2013-09-01"))`; rewrite `splits_comment` (the quarterly counts above, the refit check), `task_summary.split` and
this block's Verdict, Length and Options; `dataset check` (the window-count warning should clear at 10 of 9). C and
D: the same with `window=1` and 30 monthly cutoffs, or `window=12` and cutoffs 2015-09-01, 2014-09-01, 2013-09-01.
Evidence: the run folder (`refit.py`, the logs of 2026-12-09).

[^h1]: **SPLIT-10** (Must): train only on rows whose outcome is known by the window's start, with a gap of about the
  label's delay.
[^h2]: **SPLIT-15**: the count aims at the splits an IID split of the scored units would get (here 9); **SPLIT-14**
  (Must): every window trains on at least 50% of the rows and holds at least 33 scored units.

**Andrej (2026-12-09, change):** Reply (B): 3 months, gap 24 h

**Resolved (2026-12-09, Andrej):** B applied: ten three-month windows, cutoffs 2015-12-01 back to 2013-09-01, with the
24-hour gap.

* `dataset.py`: `TemporalSplits(window=3, unit="months", gap=24, gap_unit="hours")` with the ten quarterly cutoffs;
  `splits_comment` (the refit check, the quarterly flares and flaring regions, the training shares),
  `task_summary.split`, `fit_reason` and the metric reason's event rates (1.0% to 4.2%) rewritten; the helicity and
  date notes measured again on the ten windows; the near-real-time comparison (issue 1), the sequence model (issue 6)
  and the later-rows probe are dated as measured on the six-month windows used before 2026-12-09.
* `dataset check`: 0 errors, 1 warning (`C_flares_12h = 0`, as before), 1 info; 309,907 rows, 128 features, 10
  windows. The window-count warning cleared (10 windows against the 9 an IID split would get), so no warning needs
  accepting. Task probe on log loss, mean of the ten windows: dummy 0.113, linear 0.060, random forest 0.060,
  `TOTUSJH_last` 0.063, untuned LightGBM 0.093; every family beats the dummy on every window.
* Baselines on the ten windows, set up as issue 2's (tuning on the training side's last six months, 3 seeds; all
  features as shipped, the date included); log loss, ROC AUC in brackets:

| Window | Training share | Test rows | M or X rate | Dummy | `TOTUSJH_last`, fitted alone | Logistic, tuned | LightGBM, tuned | LightGBM, default | CatBoost, default |
|---|---|---|---|---|---|---|---|---|---|
| 2015-12 | 95.8% | 12,798 | 1.0% | 0.0601 | 0.0267 (0.989) | 0.0241 (0.991) | 0.0257 (0.988) | 0.0283 (0.985) | 0.0376 (0.981) |
| 2015-09 | 92.3% | 10,990 | 2.6% | 0.1230 | 0.0614 (0.970) | 0.0552 (0.974) | 0.0548 (0.974) | 0.0587 (0.973) | 0.0926 (0.969) |
| 2015-06 | 87.6% | 14,413 | 2.2% | 0.1058 | 0.0485 (0.984) | 0.0452 (0.985) | 0.0449 (0.986) | 0.0665 (0.976) | 0.0855 (0.975) |
| 2015-03 | 82.2% | 16,837 | 1.1% | 0.0642 | 0.0403 (0.960) | 0.0329 (0.972) | 0.0328 (0.974) | 0.0475 (0.966) | 0.0561 (0.966) |
| 2014-12 | 75.7% | 20,102 | 2.3% | 0.1099 | 0.0519 (0.981) | 0.0531 (0.978) | 0.0680 (0.972) | 0.1118 (0.961) | 0.1190 (0.960) |
| 2014-09 | 70.5% | 16,225 | 2.8% | 0.1289 | 0.0454 (0.987) | 0.0449 (0.985) | 0.0503 (0.983) | 0.0691 (0.969) | 0.0789 (0.973) |
| 2014-06 | 65.6% | 15,140 | 1.7% | 0.0878 | 0.0644 (0.915) | 0.0559 (0.947) | 0.0587 (0.938) | 0.0761 (0.921) | 0.1067 (0.918) |
| 2014-03 | 60.0% | 17,262 | 1.5% | 0.0804 | 0.0597 (0.918) | 0.0529 (0.942) | 0.0551 (0.947) | 0.0770 (0.931) | 0.0763 (0.938) |
| 2013-12 | 54.9% | 15,913 | 4.1% | 0.1823 | 0.0959 (0.948) | 0.0886 (0.960) | 0.0840 (0.965) | 0.1354 (0.957) | 0.1494 (0.956) |
| 2013-09 | 50.3% | 14,329 | 4.2% | 0.1902 | 0.0921 (0.967) | 0.0835 (0.976) | 0.1033 (0.984) | 0.1712 (0.976) | 0.1936 (0.977) |

* `TOTUSJH_last` is the best single column on every training side (raw ROC AUC 0.915 to 0.989). Against it, the tuned
  logistic regression is ahead on eight windows by 7% to 18% and within 0.0012 on 2014-09 (-0.0005) and 2014-12
  (+0.0012); mean -0.0050, SD 0.0035 over the windows. The tuned LightGBM is ahead on seven and behind on 2014-12,
  2013-09 and 2014-09 (by 31%, 12% and 11%; mean -0.0009, SD 0.0089); without the date it is ahead on eight (mean
  -0.0048). Untuned LightGBM is behind on nine windows (by up to 115%), CatBoost on all ten (by 28% to 129%). Skill
  against the dummy: the helicity 0.26 to 0.65, the tuned logistic regression 0.34 to 0.65.
* With the date, the tuned LightGBM's log loss is higher on five windows (by 0.0018 to 0.025, 2013-09) and lower on
  five (by at most 0.004). Untuned LightGBM without the date scores 0.617 on 2014-03 against 0.077 with it (its
  other nine windows 0.028 to 0.124).
* Issues 2, 6 and 7 keep their numbers, measured on the five six-month windows used before 2026-12-09; the table
  above is the same comparison on the ten windows.

**Issues for Andrej:**

1. **Keep the definitive SHARP series, now with a measured note?**

   * **Problem:**
     - The SHARP parameters come from the definitive series, reprocessed after the region has crossed the disk (its final identity after later merges and the final calibration); a forecaster reads the near-real-time series.
     - A later read stays with a note only when the part that can be traced shows no gain, and that is your case-by-case call[^leak10].
     - Measured on one window, the definitive series lifts the fitted model by 0.002 ROC AUC, within the rebuild's own error of about 0.003, and the single best parameter by 0.025.
   * **Background:** the near-real-time series (`hmi.sharp_cea_720s_nrt`) is archived at JSOC from 2012-09-14, so it
     covers every test window but not the training rows before it, and it has no keywords for the six Lorentz-force
     parameters (the SWAN-SF authors computed them from the maps). The mediator rebuilt the 18 other parameters of the
     2014-09 window (36,327 test rows, 915 positives, 333 regions) from it, matching each region at the same time by
     its flux-weighted centre (238k of 266k records within 2 degrees, median 0.002 degrees), with the shipped
     statistics. A control rebuilt the same way from the definitive series: `TOTUSJH_last` matches the shipped value
     on 99.2% of rows.
   * **Effect on the task:** the scores are slightly optimistic for a fitted model, and the definitive series
     flatters the no-fit baseline: near-real-time values run about 20% higher (median ratio 1.20, 10th to 90th
     percentile 1.07 to 1.51, Spearman 0.978), unevenly across regions, so ranking regions on the raw parameter is
     worse.
   * **Experiments:** the 2014-09 window; LightGBM (regularised, 3 seeds, SD at most 0.002) trained on the shipped
     (definitive) training side; only the test inputs change. ROC AUC, average precision in brackets:

     | Model | Test inputs | All test rows | Rows with at least 48 of 60 near-real-time steps (90.2%, 786 of 915 positives) |
     |---|---|---|---|
     | LightGBM | definitive, shipped | 0.971 (0.50) | 0.969 (0.45) |
     | LightGBM | definitive, rebuilt (control) | 0.975 (0.50) | 0.973 (0.45) |
     | LightGBM | near-real-time | 0.940 (0.50) | 0.967 (0.47) |
     | `TOTUSJH_last` as it is | definitive, shipped | 0.983 (0.62) | 0.982 (0.59) |
     | `TOTUSJH_last` as it is | near-real-time | 0.920 (0.57) | 0.957 (0.55) |

     On comparable rows the model loses 0.002 (0.005 against the control), and the order of the methods flips:
     on definitive inputs the raw parameter leads LightGBM by 0.013, on near-real-time inputs LightGBM leads by 0.010.
     The all-rows drop comes from the 10% of rows without near-real-time coverage (missing inputs). Limits: one
     window, a model trained on definitive data, the six Lorentz-force parameters still definitive.
   * **Consistency:** perth_house_prices and mortgage kept a later read after a measured near-zero gap;
     sberbank_housing_market_forecasting kept one unmeasured only because nothing could be traced.
   * **Panel:** the critic asked that the note rest on a number, which it now does; the advocate and the domain
     practitioner keep the series (the SHARP parameters are the task, and a rebuild from the near-real-time series is
     another dataset); the mediator recommends keeping it with the measured note.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the measured note (implemented) | definitive series; the note gives the mechanism, the archive and the 2014-09 measurement | the gain to a fitted model is at the noise level; follows perth_house_prices and mortgage | one window measured; the single-feature baseline is flattered by 0.025 |
     | B | Keep, after a second window is measured | as A, the same rebuild on a second window (2013-09, the cycle's peak) before sign-off | firms up the size on another phase of the cycle | about 20 minutes of download and a node run; delays the sign-off |
     | C | Rebuild the test inputs from the near-real-time series | training stays definitive, the test windows read near-real-time keywords | mirrors operations | 10% of test rows lose their inputs; the six Lorentz-force parameters stay definitive; a new prepare step; no longer SWAN-SF as released |

   * **Recommendation:** A; B if you want the size on a second window. **Decision:** A, B or C?

   **Notes for the AI:** B: rerun the mediator's comparison (JSOC `jsoc_info` keyword export, both series, day by
   day) for the 2013-09 window and add its row to the note and this issue. On A or B, the bullet keeps its heading
   "Potential leak, kept on purpose". C: a new raw file from the near-real-time export joined in `_clean` for test
   rows only; rerun `dataset check`, the probes and the participant kit.

   [^leak10]: **LEAK-10** (Must), later-pull clause: a value read at a later pull "stay[s] with a note only when the
     part that can be traced shows none" of a gain; each clause is "a case-by-case judgment of the curator, never a
     default".

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A kept: the definitive SHARP series stays, under the "Potential leak, kept on
   purpose" bullet with the near-real-time measurement, now dated as made on the six-month window from September 2014
   (the windows used before 2026-12-09); `dataset.py` otherwise unchanged for it.

2. **Ship over the helicity baseline after tuned runs?**

   * **Problem:**
     - The total unsigned current helicity at the window's end, used as it is, scores ROC AUC 0.917 to 0.983; regularised LightGBM and logistic regression are clearly ahead on three of five windows, tied on one and behind on one.
     - So the methods' gain is real but small, and whether it matters is your step-2 call[^tp4].
     - The evidence is untuned: an unregularised LightGBM is behind the raw parameter on two of four windows.
   * **Background:** the helicity is the field's top-ranked SHARP parameter (Bobra and Couvidat 2015), so it is
     expected in the task, not a leak; whether the methods gain enough over it is still the question. Most of the score ranks large regions above small
     ones; the hard decisions lie among the flaring regions.
   * **Experiments:** the shipped windows (builder's run, LightGBM 3 seeds):

     | Window | Flaring regions | `TOTUSJH_last` | LightGBM (regularised) | Logistic | Within flaring regions: `TOTUSJH_last` / LightGBM |
     |---|---|---|---|---|---|
     | 2015-09 | 9 | 0.979 | 0.980 | 0.980 | 0.828 / 0.807 |
     | 2015-03 | 12 | 0.973 | 0.978 | 0.981 | 0.799 / 0.845 |
     | 2014-09 | 17 | 0.983 | 0.971 | 0.981 | 0.809 / 0.745 |
     | 2014-03 | 23 | 0.917 | 0.935 | 0.945 | 0.627 / 0.703 |
     | 2013-09 | 24 | 0.956 | 0.972 | 0.968 | 0.732 / 0.833 |

     On near-real-time inputs (2014-09, issue 1) the order flips: LightGBM 0.967, the raw helicity 0.957.
   * **Consistency:** sepsis_survival and ljubljana_breast_cancer were judged on tuned methods; aps_failure and expresso_churn were
     kept with the methods ahead.
   * **Panel:** the critic and the precedent checker ask for tuned runs before the call; the advocate concedes the
     three-of-five wording and the tuned run.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship now (implemented until 2026-12-09) | the gain and the within-region ranking stay in the notes | the methods are ahead where the decision lies; the near-real-time flip | untuned evidence; a gain of 0.006 on average |
     | B | Tuned runs first (implemented) | tuned LightGBM and a foundation model with `--feature auto` on the 5 windows, then A or C | the same footing as sepsis and ljubljana_breast_cancer | compute |
     | C | Retire as `Trivial` | the record gets `No` | none if the tuned gain stays at 0.006 | the field's standard task; the baseline's lead is partly a definitive-series artefact |

   * **Recommendation:** B, then A if the tuned methods stay ahead. **Decision:** A, B or C?

   **Notes for the AI:** B: run the task probe with tuned configurations and `--feature auto` on the 5 windows through
   the node wrapper; report per window against `TOTUSJH_last` chosen on each training side, with the paired SD.

   [^tp4]: **TP-4** (Must): when the methods beat the feature on most splits, step 2: "The curator may, case by case,
     retire a task whose gain over the feature or rule is too small to change the decision the use case makes".

   **Andrej (2026-12-09, change):** Option B: Tuned runs first.

   **Resolved (2026-12-09, Andrej):** B applied: tuned runs on the five six-month windows used before 2026-12-09,
   scored by log loss (issue 3); the same runs on the ten quarterly windows are in H's Resolved turn.
   * The single feature was chosen on each training side by ROC AUC: `TOTUSJH_last` on all five. Log loss needs a
     probability, so it is fitted by a logistic regression on its signed log; its raw ROC AUC is unchanged.
   * Tuning: 24 random LightGBM configurations and five logistic C values, chosen by log loss on the training side's
     last six months (the inner training side ends 24 hours before them), early stopping for LightGBM; the choice is
     refit on the whole training side, 3 seeds (seed SD of the tuned LightGBM at most 0.0008, 0.0023 on 2013-09).
     Untuned LightGBM (3 seeds) and CatBoost (1 seed) with library defaults. All features as shipped, the date
     included, unless the column says otherwise. A foundation model was not run.

   | Window | M or X rate | Dummy | `TOTUSJH_last`, fitted alone | Logistic, tuned | LightGBM, tuned | LightGBM, tuned, without the date | LightGBM, default | CatBoost, default |
   |---|---|---|---|---|---|---|---|---|
   | 2015-09 | 1.8% | 0.0891 | 0.0428 (0.979) | 0.0384 (0.980) | 0.0388 (0.981) | 0.0376 (0.983) | 0.0440 (0.979) | 0.0646 (0.974) |
   | 2015-03 | 1.6% | 0.0834 | 0.0440 (0.973) | 0.0383 (0.980) | 0.0376 (0.980) | 0.0370 (0.981) | 0.0503 (0.973) | 0.0733 (0.973) |
   | 2014-09 | 2.5% | 0.1184 | 0.0489 (0.983) | 0.0494 (0.981) | 0.0541 (0.978) | 0.0536 (0.976) | 0.0759 (0.961) | 0.0995 (0.969) |
   | 2014-03 | 1.6% | 0.0839 | 0.0621 (0.917) | 0.0544 (0.943) | 0.0576 (0.941) | 0.0565 (0.943) | 0.0801 (0.925) | 0.0801 (0.935) |
   | 2013-09 | 4.2% | 0.1877 | 0.0936 (0.956) | 0.0884 (0.969) | 0.1060 (0.975) | 0.0827 (0.973) | 0.1755 (0.968) | 0.1798 (0.968) |

   Log loss, ROC AUC in brackets.
   * Against the fitted helicity, window by window: the tuned logistic regression is ahead on four windows by 6% to
     13% and ties on 2014-09 (+0.0004); mean -0.0045, SD 0.0030 over the windows. The tuned LightGBM is ahead on
     three and behind on 2014-09 (+0.0051) and 2013-09 (+0.0124); mean +0.0005, SD 0.0080. Without the date it is
     ahead on four (mean -0.0048, SD 0.0058).
   * Skill against the dummy: the helicity 0.26 to 0.59, the tuned logistic regression 0.35 to 0.58.
   * Untuned LightGBM and CatBoost are behind the helicity on every window, by 3% to 103%: their probabilities do not
     follow the shift of the event rate between the training side and the window.
   * The definition's helicity note now gives these numbers. The ship call this option leads to (A or C) is issue 7.

3. **Score by ROC AUC or by log loss?**

   * **Problem:**
     - The source fixes no metric; its authors' benchmark reports thresholded scores (TSS, HSS2) without a fixed threshold, so the binary fallback ROC AUC is declared[^met8].
     - ROC AUC sits at 0.92 to 0.98 for every method, and models differ by 0.003 to 0.02.
     - Operational flare forecasts are verified as probabilities (Brier skill score, reliability), which spread the models by 0.03 to 0.21 and rank them differently[^met10].
   * **Effect on the task:** the M or X rate moves from 1.6% to 4.2% across the windows; calibration under that shift
     is what the forecaster's users act on, and ROC AUC does not score it.
   * **Experiments:** domain practitioner, the shipped windows (one seed; issue 2's runs use three); BSS against the training climatology:

     | Window | Test rate | ROC AUC: helicity logistic / LightGBM | BSS: helicity logistic / LightGBM / LightGBM without the date |
     |---|---|---|---|
     | 2015-09 | 1.8% | 0.979 / 0.980 | 0.296 / 0.321 / 0.353 |
     | 2015-03 | 1.6% | 0.973 / 0.978 | 0.189 / 0.272 / 0.295 |
     | 2014-09 | 2.5% | 0.983 / 0.972 | 0.408 / 0.293 / 0.333 |
     | 2014-03 | 1.6% | 0.917 / 0.937 | 0.025 / -0.009 / 0.041 |
     | 2013-09 | 4.2% | 0.956 / 0.972 | 0.297 / 0.154 / 0.362 |

   * **Consistency:** seismic_bumps kept ROC AUC against average precision, whose floor moves with the event rate;
     log loss was not weighed there, so it does not settle this.
   * **Panel:** the domain practitioner proposes `log_loss`; the critic supports it; the advocate keeps ROC AUC; the
     mediator: either ships.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | ROC AUC (implemented until 2026-12-09) | the binary fallback | the fallback for binary tasks; reported by the field among its scores; holds for any threshold | near its ceiling; leaves calibration under the cycle's shifting rate unscored |
     | B | Log loss (implemented) | a strictly proper score on the probabilities, by context | how operational forecasts are verified; separates the methods; adds diversity to the collection | not the binary fallback; dominated by the rare positives and by drift in the rate |

   * **Recommendation:** B: the metric is near its ceiling for every method, operational verification scores
     probabilities, and when the call is in doubt the metric that adds diversity wins. **Decision:** A or B?

   **Notes for the AI:** B: `metric = Metric.from_context("log_loss", reason=...)`, the reason naming operational
   verification (Barnes et al. 2016; Leka et al. 2019) and the ROC
   AUC ceiling; rerun `dataset check` and update the README's metric block.

   [^met8]: **MET-8** (Should): with no threshold metric fixed, score by a strictly proper rule or a ranking metric:
     "the fallback, `roc_auc` for binary and `log_loss` for multiclass tasks".
   [^met10]: **MET-10** (Weigh): factors include "the ceiling: a metric near its best for every method no longer tells
     methods apart" and "when the call stays in doubt, the metric that adds diversity to the collection wins".

   **Andrej (2026-12-09, change):** Option B: Log loss.

   **Resolved (2026-12-09, Andrej):** B applied: `metric = Metric.from_context("log_loss", ...)`, its reason naming
   the source's thresholded scores (rejected, MET-6), operational verification of probabilities (Barnes et al. 2016;
   Leka et al. 2019), the M or X rate's move from 1.6% to 4.2% across the windows and the ROC AUC ceiling.
   * `dataset check`: 0 errors, 2 warnings (the `C_flares_12h = 0` value and five windows against nine, as before),
     1 info; 309,907 rows, 128 features, 5 windows; README rewritten with the log-loss metric block.
   * Task probe on log loss (mean over the five windows): dummy 0.112, linear 0.059, `TOTUSJH_last` 0.060, random
     forest 0.062, untuned LightGBM 0.092; the linear family beats the dummy on every window by 47% of its loss.
   * Tuned runs (issue 2): by ROC AUC the methods were 0.003 to 0.02 apart; by log loss the tuned methods lead the
     helicity by 6% to 13% on four windows and the untuned ones trail it by 3% to 103%, which ROC AUC did not show.

5. **Drop `xr_max_12h`?**

   * **Problem:**
     - `xr_max_12h` is the full-disk GOES flux, the same for every region at one time, so any test row 12 or 24 hours later holds the flux of the prediction window: the one later-row channel that needs no region linking.
     - Dropping it costs an honest model nothing (0.9665 without against 0.9659 with, both without the date).
     - The protocol line already rules out reading other test rows[^leak9].
   * **Effect on the task:** none for an honest method; it narrows what a method breaking the protocol could gain.
   * **Experiments:** task gamer, untuned LightGBM, the 5 windows (mean ROC AUC):

     | Inputs | Honest | Reading rows 12 and 24 hours later |
     |---|---|---|
     | all features | 0.963 | 0.998 (flare counts and flux) |
     | the flux of later rows only | 0.963 | 0.989 |
     | without `obs_end` | 0.966 | not run |
     | without `obs_end` and `xr_max_12h` | 0.9665 | flare-count channel only (needs region linking) |

   * **Consistency:** loan_default_prediction_imperial_college kept its columns with the protocol line.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | the flux stays, the protocol line covers it | a real-time input a forecaster has; follows loan_default | an easy channel for a method that breaks the protocol |
     | B | Drop | one column fewer | closes the channel that needs no linking, at no cost | removes a real input; the flare-count channel stays |

   * **Recommendation:** A. **Decision:** A or B?

   **Notes for the AI:** B: add `xr_max_12h` to the `drop_columns` list in `_clean` and remove it from `known`, the
   history bullet and the protocol lines; rerun `dataset check` and the leak probe.

   [^leak9]: **LEAK-9** (Should): an evaluation leak where "a model can read other test rows" is fixed "by a protocol
     line the benchmark checks, not in the data".

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A kept: `xr_max_12h` stays an input and the protocol line covers the channel
   through later test rows; `dataset.py` unchanged for it.

6. **Ship without a time-series baseline?**

   * **Problem:**
     - Each row summarises a 60-step series, so the task is tabular only where tabular models stay competitive with time-series models[^sel12].
     - No time-series model on the 60 steps was run.
     - The summary statistics are the source authors' own benchmark input.
   * **Effect on the task:** if a sequence model on the 60 steps clearly beat the statistics, the task would be out
     of scope as tabular; the last-state result suggests little is left in the series' shape.
   * **Experiments:** LightGBM, 3 seeds, the four newest windows (2013-09 not run); ROC AUC of the 24 last values
     alone minus the 120 statistics:

     | Window | Last values minus 120 statistics |
     |---|---|
     | 2015-09 | -0.0015 |
     | 2015-03 | +0.0017 |
     | 2014-09 | -0.0018 |
     | 2014-03 | +0.0044 |

   * **Consistency:** cardiotocography was kept without a time-series baseline.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship without it (implemented until 2026-12-09) | the last-state fact stands as the evidence | the source's own representation; little signal in the series' shape | untested against a sequence model |
     | B | Run one first (implemented) | a time-series classifier (e.g. ROCKET or a small recurrent net) on the 60 steps, 5 windows | settles the scope question with a number | compute; the per-region series need the raw instance files |

   * **Recommendation:** A. **Decision:** A or B?

   [^sel12]: **SEL-12** (Must): "Vectorized image, text, audio or time-series data is fine where tabular models are
     competitive."

   **Andrej (2026-12-09, change):** Option B: Run one first.

   **Resolved (2026-12-09, Andrej):** B done: a time-series model on the 60 steps, on the five six-month windows used
   before 2026-12-09 (not run again on the ten quarterly windows), log loss (issue 3).
   * Both sides read only the 24 SHARP parameters (no flare history, no date), so the comparison is the series
     against its summary. Time series: a 1D convolutional network (three convolution layers of 64 channels, mean and
     max pooling plus the last step), inputs on a signed log scale, standardised on the training side, with a
     missing-step channel; epochs chosen by log loss on the training side's last six months, then refit on the whole
     side, the mean of 3 seeds. Tabular: the regularised LightGBM of the panel on the 120 statistics and on the 24
     last values, 3 seeds.

   | Window | 1D CNN on the 60 steps | LightGBM on the 120 statistics | LightGBM on the 24 last values | CNN minus 120 statistics |
   |---|---|---|---|---|
   | 2015-09 | 0.0386 (0.982) | 0.0392 (0.980) | 0.0391 (0.981) | -0.0006 |
   | 2015-03 | 0.0404 (0.973) | 0.0405 (0.978) | 0.0405 (0.978) | -0.0001 |
   | 2014-09 | 0.0507 (0.979) | 0.0571 (0.974) | 0.0571 (0.973) | -0.0064 |
   | 2014-03 | 0.0561 (0.941) | 0.0601 (0.934) | 0.0603 (0.935) | -0.0040 |
   | 2013-09 | 0.1005 (0.957) | 0.0892 (0.969) | 0.0910 (0.967) | +0.0113 |

   Log loss, ROC AUC in brackets.
   * The sequence model is ahead on four windows and behind on 2013-09; the mean difference is under 0.0001 log loss.
     Its seeds spread more than the trees' (0.050 to 0.062 on 2014-09, 0.099 to 0.125 on 2013-09; LightGBM at most
     0.002).
   * Tabular models on the source's statistics are competitive with a sequence model on the steps, so the task stays
     in scope as tabular[^sel12]. The 24 last values stay within 0.002 log loss of the 120 statistics on every window.
   * The definition's series note now gives these numbers.

7. **Ship now that tuned methods lead the helicity on four of five windows?**

   * **Problem:**
     - By log loss, a tuned logistic regression on all features beats `TOTUSJH_last` fitted alone on four of five
       windows by 6% to 13% and ties on 2014-09 (+0.0004); a tuned LightGBM is ahead on three and behind on two
       (issue 2).
     - Whether that gain changes the forecaster's decision is the curator's step-2 call[^tp4c].
     - Untuned LightGBM and CatBoost are behind the helicity on every window by log loss, so the task now tells tuned
       methods from untuned ones.
   * **Effect on the task:** the methods' mean gain over the single parameter is 0.0045 log loss (SD 0.0030 over the
     windows); skill against the dummy is 0.35 to 0.58 for the tuned logistic regression and 0.26 to 0.59 for the
     helicity. On the near-real-time inputs a forecaster
     reads, the helicity loses more than a fitted model (issue 1: ROC AUC 0.957 against 0.967 on 2014-09).
   * **Experiments:** issue 2's table (log loss, the five shipped windows, tuned on each training side).
   * **Consistency:** aps_failure and expresso_churn were kept with the methods ahead of a raw feature;
     sepsis_survival and ljubljana_breast_cancer were judged on tuned methods.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Ship (implemented) | the helicity note gives the tuned numbers | the methods lead on four of five windows with a paired SD of 0.003; the metric separates tuned from untuned methods; the field's standard task | the lead over one raw parameter is 6% to 13% of its log loss |
     | C | Retire as `Trivial` | the record gets `No` | none beyond the size of the gain | the tuned methods lead on most windows; the helicity's own lead is partly the definitive series (issue 1) |

   * **Recommendation:** A: the tuned methods lead on four of five windows and tie on the fifth, and the lead does not
     rest on one window. **Decision:** A or C?

   **Notes for the AI:** A: no change to `dataset.py`; the record keeps `TBD -> Yes`. C: the record gets `No` with
   `Trivial`, the claim is released and the folder leaves the working copy.

   [^tp4c]: **TP-4** (Must): when the methods beat the feature on most splits, step 2: "The curator may, case by case,
     retire a task whose gain over the feature or rule is too small to change the decision the use case makes".

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A as implemented: the dataset ships over the helicity and the record keeps
   `TBD -> Yes`. On the ten quarterly windows a tuned logistic regression beats `TOTUSJH_last` fitted alone on 8 of
   10 by 7% to 18% of its log loss and is within 0.0012 on 2014-09 and 2014-12 (mean -0.0050, SD 0.0035); the
   helicity note in the definition gives the tuned numbers. `dataset.py` is unchanged; CC line in the record.

**Review panel:** ship after text changes (second-round mediator, 2026-12-12). Second round: no issue reopened;
issues 1, 2, 3, 5, 6, 7 and H stand. Issue 1: trained and tested on the near-real-time series (training January to
August 2014, the six-month test window from September 2014), a tuned LightGBM scores log loss 0.0716 against 0.0747
on the definitive rebuild (-4%) and the fitted helicity 0.0603 against 0.0512 (+18%), so the definitive series
flatters the helicity baseline, not a fitted model; the first round's comparison trained on definitive and tested on
near-real-time inputs, a mismatch that costs a fitted model +2.3% (LightGBM) to x3.8 (logistic regression) in log
loss, and its ROC AUC "order flip" does not hold in log loss. Issue 7: a region bootstrap keeps the tuned logistic
regression's pooled lead over the helicity (-8.5% log loss, 95% CI -13.9% to -3.8%). Issue 5: the later rows'
whole-disk flare counts leak without region linking too (log loss 0.0266 when read, against 0.0595 for an honest
model), so dropping `xr_max_12h` would not have closed a channel. The task gamer's later-row channel is the known protocol one, now sized in log loss
(0.0595 to 0.0149 by linking a region's rows, 0.0253 without linking; 78% of positives reached), and the protocol line
is restated. The rest are text fixes (the GOES 0.7 scaling of the M1.0 threshold, the `n_missing_steps` drift, the
known-region share of test rows). First round: ship after changes (mediator). Claim audit: 35 claims, 28 hold, 4 partly wrong or overstated
(reworded), 1 fragile (the helicity lead, reworded), 2 untested (the definitive-series effect, since measured; the
time-series baseline, issue 6). Blind review: include with changes; main concerns the cut at February 2016 and the
few independent flares behind the positive rows (both now stated). Task gamer: later test rows of a region give its
outcome away (0.963 to 0.998), now under the protocol line. Debate: agreed on the split, the protocol line and the
text fixes; disputed: whether the definitive series may be kept unmeasured (measured by the mediator, issue 1) and
the metric (issue 3).

<details><summary>Mediator</summary>

**Mediator: `swan_sf_solar_flare` (2026-11-27)**

```text
Verdict: ship after changes.
Validity: SEL-12/SEL-15 hold (source's own summary of physical quantities); USE-1, USE-5 hold; LEAK-10 holds for the
  history columns; LEAK-10 later-pull clause triggered by the definitive SHARP series, now measured (small gain to the
  shipped model, large to the single-feature baseline), kept-with-note is the curator's case-by-case call; LEAK-9
  triggered (later test rows), fixed by the protocol line; SPLIT-10 to SPLIT-15 hold.
Value: TP-4 at step 2 (curator's, on tuned runs); TP-9 holds (25 to 83 M/X events per window).
Quality: notes out of step with code and data (fix the text); date as an input costs up to 0.012 AUC (CLEAN-2).
Weighed: source + (CC0, peer-reviewed), use case +, size +, ROC AUC ceiling -, few events per window -.
For the curator: issue 1, keep the definitive series with the measured note or rebuild the test inputs from NRT.
```

**The disputed fact, measured: definitive against near-real-time SHARP inputs**

**Feasibility.** JSOC's public `jsoc_info` keyword export answered without an account. One six-month window (the
2014-09 window, September 2014 to February 2015) took 364 day-queries (both series), 174 MB and about 20 minutes.
NRT coverage: every day has records except 2014-11-06.

**Set-up.**
- Test rows of the 2014-09 window: 36,327 rows, 915 positives, 333 regions.
- Each definitive record was matched to the NRT region at the same `T_REC` with the nearest flux-weighted centre:
  237,994 of 265,953 definitive records matched within 2 degrees (median distance 0.002 degrees). No two definitive
  regions shared one NRT region at a time.
- The 18 SHARP keyword parameters were rebuilt from NRT over each instance's 60 steps, with the shipped statistics
  (last, median, std, skew, kurtosis). The six Lorentz-force parameters (TOTFX/Y/Z, EPSX/Y/Z) have no NRT keyword
  (the SWAN-SF authors computed them from the maps) and stay definitive.
- The model: the panel's regularised LightGBM on all shipped features plus the date, trained on the shipped training
  side (definitive), 3 seeds. Same model, only the test inputs change.
- Control: the same rebuild from JSOC's definitive series. `TOTUSJH_last` matches the shipped value on 99.2% of rows;
  the higher moments differ more (74% of all rebuilt cells within 0.1%). The control's error is about 0.003 ROC AUC.

**Results (ROC AUC; AP in brackets).** 90.2% of test rows have at least 48 of 60 NRT steps; they hold 786 of the 915
positives. The rest have gaps or regions the NRT tracking did not hold, and they get missing values.

| Model | Inputs | All test rows | Rows with >= 48 NRT steps |
|---|---|---|---|
| LightGBM (3 seeds, SD <= 0.002) | definitive, shipped | 0.971 (0.50) | 0.969 (0.45) |
| | definitive, JSOC rebuild (control) | 0.975 (0.50) | 0.973 (0.45) |
| | NRT | 0.940 (0.50) | 0.967 (0.47) |
| `TOTUSJH_last` as it is | definitive, shipped | 0.983 (0.62) | 0.982 (0.59) |
| | NRT | 0.920 (0.57) | 0.957 (0.55) |

**What it shows.**
- On comparable rows, the shipped model loses 0.002 ROC AUC on NRT inputs (0.005 against the control rebuild), and
  its AP rises (0.45 to 0.47). For the model, the later read is worth about the size of the reconstruction error.
- The single feature loses 0.025. NRT values are higher (NRT/definitive `TOTUSJH_last`: median 1.20, 10th to 90th
  percentile 1.07 to 1.51, Spearman 0.978). The inflation is uneven across regions, so the ranking of regions on the
  raw parameter is worse.
- The order of the methods flips on this window. Definitive: the raw feature leads LightGBM by 0.013. NRT: LightGBM
  leads by 0.010. The definitive series flatters the no-fit baseline, and that bears on TP-4 more than on the leak.
- The all-rows drop (0.971 to 0.940) comes from the 10% of rows without NRT coverage (missing inputs). It measures
  archive gaps and tracking, not the later read.
- Limits: one window; the model is trained on definitive data (an NRT-trained model was not run); the six Lorentz-force
  parameters stay definitive.

**Ruling on the dispute.** The dispute was whether the note may stand unmeasured. It is now measured, so that question
is closed. What remains is the LEAK-10 later-pull clause: a later read stays with a note "only when the part that can be
traced shows none". The traced part shows a gain of 0.002 to 0.005 for the model (within the control error) and 0.025
for the raw parameter. Dropping or blanking is not possible, because the SHARP parameters are the task. The clause is
"a case-by-case judgment of the curator, never a default", so this is issue 1 below. My recommendation: keep, with the
measured note. The gain to a fitted model is at the noise level, and the precedents perth_house_prices and mortgage
were kept on a measured near-zero gap.

**Changes to make now (no decision needed)**

All are in `datasets/_dev/tabarena-v0pt2/swan_sf_solar_flare/dataset.py` and are text only, except item 6.

1. **LEAK-9 protocol line** in `curation_comments` (new bullet) and `splits_comment` (closing sentence), on the
   seismic_bumps wording. Each test row is predicted from the training rows and its own features only. No feature or
   model step may read other test rows. A method that does is called out and not benchmarked. Measured: a region's
   later test rows carry its outcome in their flare counts and in `xr_max_12h`, which lifts ROC AUC from 0.963 to
   0.998. Both sides agree; precedents seismic_bumps, loan_default_prediction_imperial_college.
2. **Definitive-series bullet and `fit_reason`** (LEAK-10, USE-8):
   - Replace the box-flux mechanism ("the box of an early instance can so already enclose flux that emerges later").
     SHARP keywords use only pixels inside the HARP and above the noise mask. The later reads are the region's identity
     after later merges and the final calibration.
   - Delete "The near-real-time series is not in the release". Name `hmi.sharp_cea_720s_nrt` (archived from
     2012-09-14, which covers all test windows).
   - Add the measurement above: on the 2014-09 window, the model scores 0.969 with definitive and 0.967 with NRT inputs
     on the 90% of rows with NRT coverage; `TOTUSJH_last` alone scores 0.982 and 0.957; NRT values run about 20% higher.
   - In `fit_reason`, drop "whose fixed region box is drawn over its whole passage" for "reprocessed after the region
     has crossed the disk (final identity and calibration)".
   - The bullet's heading ("kept on purpose") waits for issue 1.
3. **Event counts per window** in `splits_comment`, next to the flaring-region counts: 25, 39, 61, 40 and 83 M/X
   events, newest first (TP-9, SPLIT-14).
4. **The TOTUSJH note** (TP-4). Replace "beat it on four of five windows" with "clearly ahead on three of five, tied on
   2015-09 (within seed noise); an unregularised LightGBM is behind on two of four". Add: "on NRT inputs (2014-09
   window) the order flips: LightGBM 0.967, the raw helicity 0.957".
5. **Writing fixes** (writing.md):
   - Name `n_missing_steps` in `known` and in a bullet (ROC AUC alone 0.509).
   - History bullet: March 2016 had 6.1 regions a day against 6.6 to 8.6 before (not "as many"); 2016Q4 had 3 regions;
     "120 to 190 before" holds from 2011Q4 on (45 to 73 a quarter in 2010 to 2011Q1).
   - `splits_comment`: partition 5 is "mostly the thin release" by calendar span only (28% of its rows, 3 of 23
     flaring regions).
   - Add the SEL-15 sentence: the parameters are physical quantities (flux, current, helicity, force) integrated over
     the region, not image shape descriptors.
   - Add the limb cut (`HC_ANGLE_last` at most 70.7 degrees) and the totals of 0 with missing means for regions with no
     strong-field pixel (0.6% of rows).
6. **The date as an input** (CLEAN-2; both sides agree). If the v2 `Temporal` API lets `obs_end` be the time column
   without being a feature, make it so. Otherwise keep it, and add a note with its cost: up to 0.012 ROC AUC on the
   2014-03 window, about 0 elsewhere; BSS lower on all 5 windows, by up to 0.21.

**Issues for the curator, ranked**

1. **Definitive SHARPs: keep with the measured note, or rebuild from NRT** (validity; LEAK-10 Must, later-pull clause,
   the curator's case-by-case call).
   - Effect: a gain of 0.002 to 0.005 ROC AUC for the fitted model, and 0.025 for the raw helicity, on one window.
   - Advocate: keep. There is no task without the SHARP parameters, the direction is not one-way (arXiv 2512.13417),
     and NRT would be another dataset.
   - Critic: the note must rest on a number. It now does.
   - Recommendation: keep, with item 2's note. A second window would firm up the size (same recipe, about 20 minutes of
     download). A rebuild from NRT is not possible for training rows before 2012-09-14, and it lacks the six
     Lorentz-force parameters.
2. **TP-4 step 2** (value; Must). Run tuned methods with `--feature auto` on the 5 windows before the call, as on sepsis.
   The new fact: on NRT inputs the raw helicity falls behind the model (0.957 against 0.967), so its dominance is
   partly a definitive-series artefact.
3. **Metric: ROC AUC or `log_loss`** (value; MET-10 Weigh). For ROC AUC: MET-8's binary fallback, and the field reports
   four scores. For `log_loss`: the ceiling (models within 0.003 to 0.02 AUC), and operational verification scores
   probabilities (BSS spreads 0.03 to 0.21). seismic_bumps ruled out AP, not log loss, so it does not settle this.
   Either ships.
4. **Six-month refit cadence** (SPLIT-12, a sign-off). It rests on scorability: shorter windows leave the newest one
   with 2 regions and 6 flares. The optional check is a monthly refit against the window model on 2 to 3 windows, as
   asked on seismic_bumps. Sign off, or ask for the check.
5. **Drop `xr_max_12h`?** (LEAK-9 Should, optional). Dropping it closes the one channel that needs no region linking,
   at no honest cost (0.9665 against 0.9659). Against: it is a real-time input, and the protocol line already covers
   it. Recommendation: keep (loan_default).
6. **A time-series baseline for SEL-12** (optional evidence; precedent issue A). The 24 last values are within 0.005 of
   the 120 statistics. cardiotocography was kept without one.

**Agreed facts**

- Label: M/X in (e, e+24 h] on 216,180 of 216,180 rows. History columns past-only (the label flare is in the window's
  counts on 0 of 1,424 FL instances).
- The gap of 24 h shares 0 M/X events between train and test. 0.4% to 1.3% of test rows are from regions seen in
  training. Every window holds 421 to 1,257 positive rows from 25 to 83 events.
- Later test rows give the label away (0.963 to 0.998). No column of a row carries its own outcome.
- The history cut at 2016-03 stands on holes of months in the release.
- The task gamer's exploits E1 to E3 map to LEAK-9. They are new: no `Potential leak` note covers them. Item 1 fixes
  them.

**Consistency with precedent**

- The protocol line follows seismic_bumps and loan_default.
- Keeping the definitive series after a measurement follows perth_house_prices and mortgage (measured, near-zero gap).
  The sberbank route (kept unmeasured) no longer applies.
- ROC AUC follows seismic_bumps only in part (see issue 3).
- No recommendation departs from a precedent.

Evidence: the comparison was run on the JSOC keyword export of both series (one file per series and day), kept with
the raw data.

</details>

<details><summary>Claim audit</summary>

**Claim audit: `swan_sf_solar_flare` (2026-11-27)**

**Verdict:** 35 claims checked. 28 hold, 4 are partly wrong or overstated (none changes validity), 1 is fragile, 2 are
untested. The decisive one held: the label matches the region's own flare counts in the 24 hours after the window on
all 216,180 instances where both are known. No claim that would change ship / don't ship was refuted. One verifier
item fails: a shipped feature (`n_missing_steps`) is in no note.

Tests ran on a compute node against the prepared `swan_sf_instances.parquet` (all 331,185 instances) and the
definition's own frame and splits (`dataset_io.from_definition`). Paper quotes were checked against Angryk et al. 2020
(PMC7351763) and Ahmadzadeh et al. 2021 (arXiv 2103.07542). The licence was checked through the Dataverse API.

**Claims table**

| # | Claim (where) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 1, 4, 16 | Target: Yes iff largest flare in 24 h after the window is >= M1.0; latency 0 (task_summary, comments) | Folder vs class letter on all rows. Then the label against M+X counts in the same region's instances ending at e+12 h and e+24 h, which together cover (e, e+24 h] | **holds** | FL = M or X exactly (5,689 M + 545 X), NF = FQ/B/C. Label = "M/X in (e, e+24 h]" on 216,180 of 216,180 rows (4,493 positive, 0 disagreements). P(Yes \| M/X in window ending e+12 h or e+24 h) = 1.0; ending e+36 h: 0.50, so latency is 0 | USE-5, LEAK-24 |
| 10 | Prediction point at window end, 60 steps of 12 min, instances 1 h apart | Window length, n_steps, gaps between a region's instances | holds | all 331,185 have 60 steps and 11.8 h start-to-end; 323,377 of 327,980 gaps = 1 h; Ahmadzadeh 2021: "12 and 24 hours ... τ = 1 hour" | LEAK-37 |
| 9, 31 | 331,185 files, Dataverse v1, CC0, seven files | Count; Dataverse API | holds | CC0 1.0; seven file ids match `download_description`. The record's date "released 2020-04-24" is the v1 version time; the dataset's publicationDate is 2020-04-04 (minor) | PROV-8, EV-4 |
| 11 | 309,907 rows after the cut, 1.9% M or X | Recount | holds | 309,907; 1.96% | — |
| 17 | History: 21,278 dropped (6.4%); March 2016 73/day vs 108-162 "with as many regions a day"; holes; "8 to 40 regions a quarter" vs "120 to 190 before"; 151 flaring instances from 3 regions | Per-day, per-month, per-quarter counts | **partly overstated** | 21,278 dropped ✓. Mar 2016 73.2/day ✓ against 107.9-161.9 (Sep 2015-Feb 2016) ✓. The three holes are as stated ✓, plus a fourth one, 2017-08-01 to 08-27. 151 / 3 ✓. Wrong: regions per day in Mar 2016 were 6.1, against 6.6-8.6 before, so fewer, not "as many". 2016Q4 had **3** regions, not 8-40. "120 to 190 before" is true only from 2011Q4 on; 2010Q2-2011Q1 had 45-73, near the last solar minimum, so part of the drop in the region count can be the Sun's. The holes of months cannot | PROV-13 |
| 12 | The source's practice: median, SD, skewness, kurtosis, last value of 24 parameters = 120 | Ahmadzadeh 2021, section 3.1 | holds | "median, standard deviation, skewness, and kurtosis"; "This is precisely the last value of each time series"; dimensionality 120 | SEL-12 |
| 13 | Flare counts, `xr_max_12h`, `HC_ANGLE_last` are among the paper's 51 parameters and known at the prediction point | Raw sample; one xr value per timestamp | holds | Flares are marked once per flare, at one 12-min step. `xr_max_12h` has one value per timestamp across all regions (92,269 of 92,281 multi-region timestamps), so it is the full-disk flux, as "the Sun's" says. The 51 parameters also include location and quality columns, so "among the 51" says little about predictiveness. Ahmadzadeh 2021 used only the 120 statistics, not these | USE-3 |
| 13b | `-99999` = missing in XR_MAX; no other sentinels | Search for values <= -9999 | holds | 0.4% of XR_MAX steps are -99999. The TOTFX/FY/FZ values below -9999 are physical (Lorentz-force totals of order 1e23-1e25), not sentinels | CLEAN-10 |
| 14, 8 | Definitive SHARP series, box fixed over the whole passage; NRT not in the release | Paper quotes | holds (quotes); effect **untested** | "processed after observing a HARP for its entire rotation", "maximal bounding box", "The NRT series is useful for space weather forecasting in an operational context" ✓. The size of the optimism needs the NRT series from JSOC | LEAK-10, USE-8 |
| 15 | Columns left out: location, quality, `_LOC`, label strings, harp, partition | Definition's feature list | holds | 128 features = 120 statistics + `obs_end`, `n_missing_steps`, 4 flare counts, `xr_max_12h`, `HC_ANGLE_last` | — |
| 5 | "Known": the statistics, flare counts, X-ray peak, disk-centre distance, date | Feature list against the text | **incomplete** | `n_missing_steps` (all-missing steps in the window) is shipped but named in no note and not in `known`. It is harmless: ROC AUC alone 0.509; 9.6% of rows have at least one such step, at 2.2% Yes against 1.9% | writing.md |
| 18 | TOTUSJH_last alone 0.917-0.983; LightGBM and logistic beat it on 4 of 5 windows by 0.006 / 0.009 (SD 0.012); within flaring regions LightGBM better on 3 of 5 | Recomputed TOTUSJH per split on the definition's splits; re-read the builder's CSVs and scripts | holds as computed, **fragile** | TOTUSJH 0.9794 / 0.9727 / 0.9829 / 0.9174 / 0.9559 ✓. Means +0.0057 and +0.0092, 4 of 5 ✓. But on 2015-09 the leads are +0.0008 (LightGBM) and +0.0003 (logistic), which is seed noise (seed SD about 0.0007), so clear leads are 3 of 5. The claim depends on the regularised configuration: the builder's other LightGBM (feature_sets.py, default-like, shipped features) loses to TOTUSJH on 2 of 4 windows (2015-09 0.9792 vs 0.9794; 2014-09 0.9697 vs 0.9829). The task probe's LightGBM averages 0.963 against 0.959 for the single feature | TP-4, TP-3 |
| 19 | 24 last values within 0.005 of the 120 statistics on the four newest windows; history adds -0.001 to 0.004 | feature_sets.csv | holds (rounding) | last-only minus 120 statistics: -0.0015, +0.0017, -0.0018, +0.0044. All minus without-history: +0.0015, -0.0006, +0.0016, **+0.0045** (rounds to 0.005). Only 4 windows; 2013-09 was not run | — |
| 20, 28 | `C_flares_12h = 0`: 92% of rows, 0.5% Yes vs 2.0% | Recount | holds | 91.7%, 0.50%, 1.96%. Number-format probe 0.949 not re-run (probe output only) | LEAK-39 |
| 21 | SWAN.tar.gz and addenda hold no new rows | — | untested | not opened; plausible from the paper (SWAN.tar.gz = per-region series the instances were cut from) | — |
| 6, 23 | Five 6-month windows Sep 2013-Feb 2016; train ends 24 h before each window | Definition's splits: max train time vs min test time | holds | gaps 24.2-24.4 h; test windows start 2015-09-01 ... 2013-09-01 00:00 (2014-03-01 00:12) | SPLIT-10, LEAK-24 |
| 24, 27 | Test windows hold 23,788-36,327 rows, 9/12/17/23/24 flaring regions; train 92/82/71/60/50.3%; a sixth window would train on 40% | Definition's splits | holds | n_test 23,788 / 31,250 / 36,327 / 32,402 / 30,242; train shares 0.923 / 0.822 / 0.705 / 0.600 / 0.503; Mar-Aug 2013: 0.403. The "5 of 9 IID windows" part was not tested | SPLIT-15 |
| 25 | Partitions keep regions whole, overlap in time at the edges; partition 5 would leave the newest test period "mostly to the thin release" | Regions per partition; partition time spans; P5 composition | **partly wrong** | 0 regions in 2+ partitions ✓; each pair of neighbours overlaps by 10-11 days ✓ (e.g. P4 ends 2015-03-18, P5 starts 2015-03-07). But P5's rows are mostly **not** the thin tail: 21,278 of 75,365 (28%) come after Feb 2016, and the tail holds 3 of P5's 23 flaring regions. "Mostly" is true only of P5's calendar span (30 of 42 months). The argument for calendar cuts still stands on the time overlap and the tail's holes | SPLIT-19 |
| 26 | A region crossing a cut has its earlier instances in training | Follows from the time split | holds | by construction; 0.0% exact copies across splits (probe) | SPLIT-29 |
| 22 | Leaf L-ORDER.windows | — | holds (no counter-evidence) | left to the split auditor | SPLIT-12 |
| 29 | `splits_below_target` | — | holds | see 27 | — |
| 30 | Metric fallback ROC AUC; the data paper names no score; Ahmadzadeh 2021 reports TSS/HSS2 of hard labels with no fixed threshold | Both papers; dummy score per fold | holds | Data paper: no metric. Ahmadzadeh: "we invariably provide TSS, and show HSS2 only if the class-imbalance ratio remains unchanged", SVM hard labels, no threshold given. Prior-rate dummy scores 0.500 on every fold; positives per fold 421-1,257, so every fold is scorable. No scoring columns needed | MET-1, MET-2, MET-6 |
| 32 | 4,098 MVTS, 51 parameters, 27 with X, 178 with M; partitions are "non-overlapping time segments" | Paper | holds | quotes confirmed. The instances cover 3,205 of the 4,098 HARPs (not a contradiction: not every HARP yields an instance) | — |
| 33 | Use-case quotes | Paper | holds | "tackle a central problem in space weather forecasting"; "operational (research-to-operations)" | USE-1 |
| 34 | Sibling `solar_flare` is another source | — | holds | UCI 1989, McIntosh classes; no shared rows possible | PROV-4 |
| 35 | 3,205 regions, median 94, max 240; 2010-05-01 to 2018-08-17; 1.9% | Recount | holds | 3,205; 94; 240; first window starts 2010-05-01 00:00, last ends 2018-08-17 05:36; 6,234 Yes (1.88%) | — |
| 2, 3, 7 | Use case, row, changes | — | holds | consistent with the tests above | — |
| implied | Every feature known at the prediction point | Label/count timing, xr per timestamp, HC_ANGLE at the window end | holds, except the definitive-series point (14) | flare counts end at the window end; the label window starts there | LEAK-10 |
| implied | No copies across the split | Probe | holds | 0.0% exact copies, near copies 0.1% | LEAK-16 |

Labels use only Primary (5,783) and Secondary (300) verified flares among the positives. "Non-verified" flares appear only in the flare-count columns.

**Verifier check (builder's checklist)**

| Item | Builder | Audit |
|---|---|---|
| Notes match code ("every step has a bullet") | pass | **fails**: `n_missing_steps` is a shipped feature in no bullet and not in `known` |
| Worth benchmarking (TP-4) | concern | evidence present; the "ahead on 4 of 5" behind it depends on the configuration (claim 18) |
| Reproducibility | pass | file ids match Dataverse v1; md5s in `md5.txt` (builder) |
| Target, spans, circular, copies, dtypes, metric | pass | each confirmed by a test above |
| Uniqueness, ethics, real data, source | pass | evidence adequate (citations) |

No other pass lacked evidence.

**Refuted, fragile and untested claims, ranked**

1. **Definitive-series optimism (claims 8, 14), untested** (validity, LEAK-10/USE-8 Should). The size of the optimism
   is unknown. The quotes and the mechanism hold. Mildest remedy: as implemented, kept leak plus `fit: approximate`.
   It is already issue 1.
2. **"Models beat TOTUSJH on 4 of 5" is fragile (claim 18)** (TP-4 Must, step 1). On 2015-09 the lead is within seed
   noise. With a default-like LightGBM on the shipped features, the model loses on 2 of 4 windows. This changes how
   strong issue 2's option A is, not the facts the curator weighs. Remedy: reword the note to "clearly ahead on 3 of 5
   windows (2015-03, 2014-03, 2013-09), tied on 2015-09, behind on 2014-09; with an unregularised LightGBM, behind on
   2 of 4", and give that to the curator in issue 2.
3. **`n_missing_steps` undocumented (claim 5; verifier item)** (writing.md). It changes nothing in the scores (AUC
   0.509). Remedy: one clause in the "Left out"/features bullet and `known` ("the number of 12-minute steps with no
   reading"), or drop the column. The bullet is enough, and dataset.py does not need to change for it unless it is
   dropped.
4. **History note overstated (claim 17)** (PROV-13). March 2016 had fewer regions a day (6.1 vs 6.6-8.6), not "as
   many". 2016Q4 had 3 regions, not 8-40. "120-190 before" leaves out 2010-11's 45-73. The cut still stands on the
   holes of months and the 3 flaring regions. Remedy: fix the numbers in the note.
5. **"Partition 5 mostly the thin release" (claim 25)**. True of its calendar span, not of its rows (28%) or flaring
   regions (3 of 23). Remedy: say "most of its calendar span" in `splits_comment` and in issue 3, option C.
6. Minor: claim 19's upper bound is 0.0045 (say 0.005), and only 4 windows were run. The record's release date
   2020-04-24 is the v1 version time, while the dataset's publicationDate is 2020-04-04.
7. **Untested**: the contents of SWAN.tar.gz and addenda (claim 21), and the number-format probe (not re-run).


</details>

<details><summary>Column audit</summary>

**Column audit: `swan_sf_solar_flare`**

**Verdict:** no new leak and no cleaning error. The one timing problem is the known one, already kept on purpose: the
SHARP values come from the definitive series (LEAK-10, USE-3). The flare and X-ray history columns are past-only, which
I checked against the flare catalogue. One feature, `n_missing_steps`, ships without any mention in the notes.

Prediction point (USE-3): the end of the 12-hour window (`obs_end`, the 60th step). Cleaned frame: 309,907 rows, 128
features (126 float, 1 int, 1 datetime), checked on a compute node.

**Files of the release**

The release has 7 files, all accounted for: the 5 `partition*_instances.tar.gz` are read. `SWAN.tar.gz` holds the
per-region series the instances were cut from, so no new rows. `addenda.tar.gz` holds the flare catalogues, the GOES
XRS flux and the NOAA region table used to make the labels, again no new rows. No file is left out without a reason.

**How the window columns are timed (checked on partition 3: all 1,424 FL instances and every 20th NF, 2,054)**

The `Integrated catalogue` below is `addenda/integrated_flare_data/goes_flares_integrated.csv`.

| Check | Result |
|---|---|
| Last step's timestamp = `obs_end` | 3,478 of 3,478 |
| When the label flare peaks, from `obs_end` (Integrated catalogue) | 12 min to 24 h 11 min, median 12 h 14 min |
| When the label flare starts, from `obs_end` | before `obs_end`: 7 of 1,424 (0.5%, up to 24 min before); within 12 min after: 16 (1.1%) |
| Label flare's id among the window's flare labels (`*FLARE_LABEL`) | 0 of 1,424 |
| Step a window flare is counted at | the step nearest its start time (e.g. start 05:59 is counted at 06:00, 03:38 at 03:36) |
| Window's X-ray peak at the last step | FL 2.3%, NF 2.4% |
| For the 16 label flares starting within 12 min of the end: X-ray peak at the last step | 0 of 16 |
| An M flare counted at the last step | FL 0.35%, NF 0% |

The label is defined by the flare's peak time, which comes at least one step after the window ends. The window's flare
counts never include the label flare. The rise of a label flare that starts before the end leaves no visible peak at the
last step. So the flare and X-ray history is known at the prediction point.

**Column table**

There is one row per SHARP parameter, and it covers that parameter's five columns `_last`, `_median`, `_std`, `_skew` and
`_kurtosis`. "AUC" is the best of the five columns used alone on all rows, a measure of how much it ranks, not a leak
test. The meanings follow Bobra et al. 2014 and the source paper's Table 1.

| Column(s) | Meaning | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| TOTUSJH_* | total unsigned current helicity | the value is observed by then, but read from the definitive series (fixed box, made after the disk passage) | float; never NaN; 0 in 0.57% (`_last`), see problem 3 | kept leak (known) | LEAK-10, USE-8 |
| TOTBSQ_* | total magnitude of the Lorentz force (sum of B squared) | as above | float; 0 in 0.57% | kept leak (known) | LEAK-10 |
| TOTPOT_* | total photospheric free magnetic energy density | as above | float; 0 in 0.57% | kept leak (known) | LEAK-10 |
| TOTUSJZ_* | total unsigned vertical current | as above | float; 0 in 0.57% | kept leak (known) | LEAK-10 |
| ABSNJZH_* | absolute net current helicity | as above | float; 0 in 0.57% | kept leak (known) | LEAK-10 |
| SAVNCPP_* | sum of the net current per polarity | as above | float; 0 in 0.57% | kept leak (known) | LEAK-10 |
| USFLUX_* | total unsigned flux | as above; this is the total most exposed to the fixed box | float; 0 in 0.57% | kept leak (known) | LEAK-10 |
| TOTFZ_*, TOTFX_*, TOTFY_* | total Lorentz force, z, x and y components (signed) | as above | float, signed by meaning; 0 in 0.57% | kept leak (known) | LEAK-10 |
| MEANPOT_* | mean free energy density | as above | float; NaN 0.33% (the rows with no strong-field pixel); NaN never class-linked (0% of Yes) | kept leak (known) | LEAK-10 |
| EPSZ_*, EPSX_*, EPSY_* | normalised Lorentz force components (signed) | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| MEANSHR_* | mean shear angle | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| SHRGT45_* | share of the area with shear above 45 degrees | as above | float; 0 in 3.0% (a genuine 0%) | kept leak (known) | LEAK-10 |
| MEANGAM_* | mean inclination angle | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| MEANGBT_*, MEANGBZ_*, MEANGBH_* | mean gradient of the total, vertical and horizontal field | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| MEANJZH_* | mean current helicity (signed) | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| MEANJZD_* | mean vertical current density (signed) | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| MEANALP_* | mean twist parameter alpha (signed) | as above | float; NaN 0.33% | kept leak (known) | LEAK-10 |
| R_VALUE_* | Schrijver's R: log of the flux near strong-gradient polarity inversion lines | as above | float; 0 in 56% (no such line: a real 0, the field's convention) | kept leak (known) | LEAK-10 |
| n_missing_steps | number of the 60 steps with all 24 parameters missing (data gaps), 0 to 6 | yes | int, a count; Yes 2.3% when above 0 against 1.9% at 0; AUC 0.509 | fine, but not documented (problem 2) | writing.md |
| B_flares_12h, C_flares_12h, M_flares_12h, X_flares_12h | the region's flares of each class in the window (Integrated catalogue, matched by NOAA number) | yes: past flares only; the label flare is never counted (0 of 1,424). The flare-to-region assignment is the catalogue's reworked one (SSW and Hinode cross-checks), a mild case of a value read later | float counts (0-13), missing set to 0 as "no flare" (correct for a count); M = 1 gives 41% Yes, C = 0 gives 0.5% Yes: persistence | fine | LEAK-34 |
| xr_max_12h | peak GOES 1-8 Angstrom full-disk flux in the window, not the region's own | yes (GOES is real time); no excess peak at the last step for positives | float; -99999 set to NaN (0.01%), correct by CLEAN-10; range 1e-9 to 7e-4 W/m2, plausible | fine | CLEAN-10 |
| HC_ANGLE_last | the region's angle from disk centre at the window's end | yes (geometry) | float; 0.2 to 70.7 degrees (the source keeps regions within about 70 degrees); Yes rate rises from 1.5% under 30 degrees to 4.3% over 70 degrees | fine | - |
| obs_end | end of the window, the date | yes | datetime; also the split column | fine | - |

Dtype probe: 0 of 127 columns flagged, which I agree with. No column is a code typed as a number or a quantity typed as a
category. No column is infinite. The skewness and kurtosis columns are missing exactly where the means are missing
(0.35%), and they sit at their bounds for 60 values (|skew| 7.746, kurtosis 60) where one step stands out. For R_VALUE
and SHRGT45 that is physical (mostly 0, one non-zero step). Only 71 rows show it for TOTUSJH.

No temporal shift: the NaN share of the mean parameters is 0 to 2.9% per half-year (5.8% in 2013Q1 only, a training
quarter of every window). No column starts or stops being recorded inside the history.

**Problems, ranked (principles.md)**

1. **Known, kept on purpose: every SHARP column and `HC_ANGLE_last` come from the definitive series** (LEAK-10, USE-3,
   fit approximate USE-8). This covers 121 of the 128 columns. The window's own statistics are causal: they summarise
   the steps up to `obs_end` only. But the region box is fixed at its largest extent over the whole passage, so the
   totals, `USFLUX_*` most of all, can include flux that emerges later. The note in the definition is right. I found
   nothing that measures the size of this effect inside the release. *Remedy:* none beyond the existing note. A related
   point the curator may want added to the same note: the flare counts use the catalogue's reworked flare-to-region
   assignment (SSW and Hinode cross-checks), a mild case of a value read later of the same kind.
2. **`n_missing_steps` is shipped but never named.** `_clean` drops `n_steps` and keeps `n_missing_steps`. Neither
   `task_summary.known` nor any `curation_comments` bullet mentions it, so the stated "128 features" includes one the
   text does not cover. It is known at the prediction point and almost uninformative (AUC 0.509; Yes 2.3% against
   1.9%). *Remedy:* add it to `known` and the flare-history bullet ("the number of steps without data"), or drop it.
   Either is fine; it is a writing fix, not a leak.
3. **The magnetic totals read 0 where the means are missing (note, no change).** For 1,016 rows (0.33%) the whole
   12-hour series has totals of 0 and means NaN. For another 761 rows the last step is 0, so `_last` is 0, because
   `ffill` skips NaN but keeps 0. All 1,777 rows are No (about 35 Yes would be expected at the 2% base rate). In the
   partition-3 sample the zero steps are contiguous runs at a series' start or end (5 instances: 1 all 60 steps, 2
   ending in zeros, 2 elsewhere, none isolated), and the means are NaN at every one of them. That fits SHARP's
   definition, where a box with no strong-field pixel has totals of 0 and undefined means. It does not look like a
   placeholder (CLEAN-10). *Remedy:* none needed. Optionally one sentence in the notes: "totals are 0 and means
   missing when the region has no strong-field pixel (0.6% of rows)".
4. **Label window wording (minor).** The label flare peaks 12 minutes to 24 h 11 minutes after `obs_end`, so the outcome
   window starts one step after the end and runs about 24 h 12 min. 0.5% of label flares start before `obs_end` (up to
   24 min) and peak after it, with no measurable trace in `xr_max_12h`. The 24-hour gap leaves at most about 11 minutes
   of a training label open at a window's start, which does not matter. *Remedy:* optional wording, "the largest flare
   peaking in the 24 hours after the next step"; no code change.

No other findings. Tested and found nothing:
* any column known only after the outcome;
* missingness that depends on the class (NaN share 0% for Yes against 0.35% for No, and only in the no-pixel rows);
* proxy missing codes other than -99999, which is already handled;
* reversed encodings;
* identifiers left in (`harp`, `partition`, file-name parts all dropped);
* columns that start or stop being recorded over time;
* a file of the release left out without a reason.


</details>

<details><summary>Split audit</summary>

**Split auditor: `swan_sf_solar_flare` (2026-11-27)**

**Verdict: right with notes.** Five six-month windows with a 24-hour gap fit the leaf and the data. The gap is exact and
cheap. Almost no region and no M/X flare event spans a cut, and the newest period is complete. The notes concern how
few flare events each window's score rests on, and the source partitions, which overlap in time.

Measured on the shipped 309,907 rows and the participant kit's splits. The label timing was checked against the
release's own flare catalogue (`addenda.tar.gz`, `goes_flares_integrated.csv`).

**Tree walk (SPLIT-36)**

`Panel Data` → PAN.when: the model predicts after the period (the next 24 h) → PAN.units: regions it has watched
and new ones → PAN.calendar: one shared calendar → ORDER.order: yes, dated (`obs_end` in every file name) →
ORDER.windows: yes, five windows of six months clear the floor → ORDER.small: no (a large table) → **L-ORDER.windows**.
This is the same leaf the definition names, and it ships that leaf's split. No forced leaf and no new branch.

**Findings, ranked**

| # | Rank | Finding | Evidence | Rule | Remedy |
|---|---|---|---|---|---|
| 1 | P4 | **The 24 h gap is right and costs almost nothing.** The label is the flare that peaks in the 24 h after the window. | Labelled flare peak minus `obs_end`: 0.2 to 24.2 h, 99.1% within (0, 24]. With the gap, 0 training rows have a labelled flare that starts after the cut, and 0 M/X events are shared between train and test. Without the gap, 2, 7, 17, 10 and 0 training rows (none of them M/X) would have a label still open. The gap drops 62 to 139 rows per window. | SPLIT-10, SPLIT-12 | none: keep 24 h |
| 2 | P4 | **The 12 h observation window needs no extra gap.** A test row's 12 h of features may overlap the period of a training row's label. That only means the forecaster has seen the past. No label crosses the cut (row 1). | as row 1 | SPLIT-10 | none |
| 3 | P4 | **Overlapping hourly instances do not leak across the cut.** Regions are short-lived compared with a six-month window, so a test window holds almost only new regions. | 0.4% to 1.3% of test rows come from a region with training instances. 0 test positives do, except in the window starting 2014-03: 3 regions, 5.5% of its positives. M/X events shared train/test: 0 in every window. Exact copies: 0.0%; near copies: 0.1% (hidden-group probe). | SPLIT-13, SPLIT-29, LEAK-16 | none. In practice the test windows score new regions. This matches the use case, where most regions on the disk at a refit are new |
| 4 | P6 | **Each window's score rests on few flare events.** Every M/X flare labels about 14.6 consecutive hourly rows (1 to 48). | Newest first: 421 / 507 / 915 / 530 / 1,257 positive rows come from 25 / 39 / 61 / 40 / 83 M/X events in 9 / 12 / 17 / 23 / 24 regions. SPLIT-14's 33 scored units count rows, so every window passes. Measured in flare events, the newest window has 25. | SPLIT-14, SPLIT-17 | none in the split. State it in the splits comment (events next to regions) so readers know the per-window spread is driven by a few dozen flares |
| 5 | P4 | **The newest period is complete. The history cut at 2016-03-01 is right.** | Sep 2015 to Feb 2016: 108 to 162 rows a day against 146 to 239 a year earlier. Regions a day fell the same way (6.6 to 8.6 against 8.4 to 12.7), which follows the declining solar cycle. The target rate is 1.8%, against 1.6% to 2.5% in the earlier windows. After the cut: March 2016 has 73 rows a day and 0 M/X; April has 13 days of data; June has 2; then months with no data. | LEAK-24, PROV-13 | none |
| 6 | P4 | **The windows cover the cycle's peak and its decline.** Training includes the quiet rise, which is a real shift the model must handle. | M/X rate by half-year: 0.4% (2010), 2.2% (2011), 2.9% (2014 H1, the peak), 1.9% (2015 H2), 1.4% (2016 H1). The oldest test window (Sep 2013 to Feb 2014) holds the peak at 4.2%, against 1.6% on its train side. `xr_max_12h` drifts most (PSI 0.13 to 0.86), because the Sun's X-ray background follows the cycle. | SPLIT-15 | none. Covering other phases of the cycle is the reason for five windows over three |
| 7 | P5 | **The source partitions are not a cleaner choice.** They overlap in time, and P5 runs into the thin tail. | P1..P5 end/start overlaps: 10 days (P2/P3), 11 days (P3/P4), 11 days (P4/P5). The paper says "non-overlapping time segments". P5 spans Mar 2015 to Aug 2018, with 28% of its rows after the history cut. The partitions balance flare counts (64 to 96 M/X events each); they do not mark refit periods. As windows they give 3 test periods, and P3 trains on 48.9%. | SPLIT-19, SPLIT-5, SPLIT-36 | none. The calendar windows are the better choice, and the splits comment already gives the reason |
| 8 | P4 (minor, for the column auditor) | **A few positive rows have their flare already under way at the prediction point.** | 32 of 6,083 positive rows (30 events, 0.5%): the labelled flare started up to 1.9 h before `obs_end` and peaked after it. Its rising flux can be in `xr_max_12h`. | USE-3 | none at this size. Could be a note |

A correction to my own scratch output: `audit.out` shows 634 rows with a duplicated (region, end). This is an artefact
of how I aligned the rows; the release has no such duplicates (re-checked on the prepared file: 0).

**Horizon (for the record's review)**

- **Verdict:** sign off six-month windows, a 24 h gap and the history cut at 2016-03-01 (implemented).
- **Length:** 6 months. The source states the 24 h forecast horizon and latency 0 (file names, paper). It is silent on
  how often a model is refit; six months is our assumption. It is the shortest length at which every window holds at
  least 9 flaring regions and 25 M/X events.
- **Gap:** 24 h, equal to the label window (source-stated). Measured cost is 62 to 139 rows per window. Without it,
  at most 17 training rows per window would carry an open label.
- **Time frame:** test windows from Sep 2013 to Feb 2016, newest first. Training starts May 2010. The newest data is
  Feb 2016, because the release breaks up after it (row 5). A sixth window (Mar to Aug 2013) would train on 40.3% of
  the rows, below the 50% floor. Five windows against a target of 9 (`splits_below_target`).

| Option | Windows ≥ 50% train | Test windows, newest first: rows / M/X events / flaring regions | Train share | Pro | Con |
|---|---|---|---|---|---|
| **A: 6 months, gap 24 h, history to Feb 2016 (implemented)** | 5 | 23,788/25/9; 31,250/39/12; 36,327/61/17; 32,402/40/23; 30,242/83/24 | 92%, 82%, 71%, 60%, 50.3% | covers peak and decline; every window scorable | 5 of 9 target windows |
| B: 3 months | 10 (Sep 2013 to Feb 2016) | newest: 12,798/6/2; 10,990/19/7; 14,413/21/6; 16,837/18/6 … oldest 14,329/40/11 | 96% … 50.3% | 10 windows, close to the target | newest window rests on 2 regions and 6 flares; 6 of 10 windows under 25 events |
| C: 12 months | 2 (+1 at 40.3% by exception) | 55,038/64/21; 68,729/101/40; (61,195/100/37) | 82%, 60%, (40%) | many events per window | below SPLIT-14's 3 windows without an exception; yearly refit |
| D: source partitions P3, P4, P5 | 2 (P3 at 48.9%) | 42,510/96/36; 51,261/86/25; P5 to Feb 2016: 54,087/–/– | 48.9% and up | the source's periods | partitions overlap 10 to 11 days; not refit periods; P5 mostly beyond the cut |
| E: A with the tail kept (builder's B, 3 × 18 months) | 3 | newest 17,467 rows, 3 regions | 95/86/56% | keeps 6.4% more rows | newest window 3 regions; 18-month refit |

**Recommendation:** A. One optional addition to the splits comment: the M/X event counts per window (25 to 83).

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: `swan_sf_solar_flare`**

Role: a space-weather forecaster at an operational centre (e.g. NOAA SWPC) issuing the probability of an M or X flare
in the next 24 hours for each numbered active region on the disk.

**Fit: approximate** (agree with the definition). The target, the horizon and the forward-in-time windows are my
decision; the inputs are the definitive SHARP series, which I never have at forecast time.

**Metric scores my decision: partly.** I issue a probability, and it is verified by the Brier skill score and
reliability. ROC AUC sits at 0.92 to 0.98 for every method, a single raw parameter included. On these windows it hides
a calibration failure that the Brier skill score (BSS) shows. I would score this task with `log_loss` (USE-5, MET-1,
MET-8, MET-10).

**The task as I would meet it (USE-1, USE-3)**

- **Actor, moment, decision.** I issue per-region M/X probabilities once a day, near 00 UT, and update them when a
  region changes. Users set their own thresholds: satellite operators, aviation, grid operators. One row is one region
  at one hour, so it is finer than my issue cadence. That is harmless (measured below).
- **Target (USE-5).** "Largest GOES flare assigned to the region in the next 24 h is >= M1.0" is the event I forecast.
  It is the event definition of the operational comparisons (Barnes et al. 2016; Leka et al. 2019). I want a
  probability, not a class. Flares that the catalogue assigns to no NOAA region are lost from the label. A 2025
  data-quality study (arXiv 2512.13417) finds that about 37% of science-quality flares are unmatched or assigned to
  AR 0. That gap is shared by every region-level product, so I accept it.
- **Test data.** Later half-years are scored on the past, which is my situation. The regions in a test window are the
  regions on the disk then: some I have watched for days, some new. The split matches that.

**Gaps between the dataset and my decision, ranked**

| Rank | Gap | Effect on the task | Evidence |
|---|---|---|---|
| 1 | **Inputs are definitive SHARPs, not near-real-time (NRT) (USE-3, LEAK-10).** | Scores are likely optimistic by an unknown amount. | The paper: "The NRT series is useful for space weather forecasting in an operational context". See the details below. |
| 2 | **The date (`obs_end`) is a feature.** | I would never feed the calendar date to a flare model. The solar cycle is not monotone, and the test date always lies outside the training range. | BSS cost on the shipped windows, in the table below: up to 0.21 BSS, against at most about 0.01 ROC AUC. |
| 3 | **Regions I always forecast are missing.** | The data covers part of my workload, not all of it. | `HC_ANGLE_last` never exceeds 70.7 degrees (0.14% of rows above 70), so limb regions are absent. Regions rotating on at the east limb, which are often the big producers, have no SHARP yet. The McIntosh and Mount Wilson (beta-gamma-delta) classes, SWPC's core inputs, are absent; the SHARP parameters stand in for them. |
| 4 | **Row unit: hourly, not my daily issue.** | No material effect. | I kept only the windows ending at 23:48 (one row per region-day: 1,041 to 1,569 rows and 17 to 51 positives per window). TOTUSJH_last ROC AUC was then 0.987, 0.977, 0.986, 0.907 and 0.954, against 0.979, 0.973, 0.983, 0.917 and 0.956 hourly. LightGBM moved by 0.01 or less. |

**Details on gap 1: definitive versus NRT inputs**

The definition's stated mechanism needs a correction. It says the fixed bounding box "can already enclose flux that
emerges later". SHARP keywords are computed only from pixels that lie both inside the HARP and above the noise
threshold (the `CMASK` count; Bobra et al. 2014). The size of the cut-out box alone does not add flux.

The real differences are these:

- **Region identity.** Definitive HARP boundaries are set after the disk transit. Two regions that merge later can
  already form one HARP early on, so its totals (TOTUSJH, USFLUX) sum what I saw as two regions. The NRT box grows with
  the data available at the time, and NRT and definitive HARP numbers differ.
- **Calibration.** NRT uses preliminary calibration.

arXiv 2512.13417 reports that NRT lowered TSS during the solar maximum and raised it during the minimum, and that it
varied more across bootstrap runs. It gives numbers only in figures.

**New fact for the options:** NRT SHARPs are archived from 2012-09-14 (JSOC; arXiv 2512.13417). That covers all five
test windows, which start in September 2013. The builder's option B is therefore feasible. One cheaper variant mirrors
operations exactly: train on definitive data and score the test windows on NRT inputs. It needs our own labels, joined
by NOAA number, because the HARP numbers do not match. It is still another dataset, so I would keep A now and name the
NRT archive in the note.

**Is TOTUSJH dominating expected? Yes**

Total unsigned current helicity is the top-ranked SHARP parameter in the field: Bobra and Couvidat 2015 rank it first,
and Ahmadzadeh et al. 2021 use it too. Large, current-carrying regions are the ones that flare. Ranking big regions
above small ones is the easy part, and it is what row-level ROC AUC mostly measures.

My hard decisions are among the big regions. There the builder's within-flaring-regions ROC AUC is 0.63 to 0.83, and
the skill scores below are far from solved. That supports keeping the dataset (TP-4 step 2). It also supports a metric
that does not sit at its ceiling.

**The metric: what I would choose (MET-1, MET-6 to MET-10)**

- **TSS and HSS** are what ML papers report, SWAN-SF's benchmark (Ahmadzadeh et al. 2021) included. They score a hard
  label at a threshold the source does not fix, so rejecting them under MET-6 is right.
- **Operational verification** scores probabilities: BSS and reliability diagrams, with ROC as a secondary view (Crown
  2012 for SWPC; Barnes et al. 2016; Leka et al. 2019). In those comparisons, no operational method exceeds BSS 0.4,
  and for large events the best are near 0.2. ROC AUC is not wrong, but it ignores the half of my product that users
  act on: whether 30% means 30%.

I measured this on the shipped windows (one seed, the builder's LightGBM
settings). The BSS reference is the training climatology, as an operational centre would compute it, since it cannot
know the test-period climatology in advance (Leka et al. 2019).

| Window (start) | Test M/X rate | Train rate | ROC AUC: TOTUSJH logistic | ROC AUC: LightGBM shipped (with date) | ROC AUC: LightGBM without date | BSS: TOTUSJH logistic | BSS: LightGBM shipped | BSS: LightGBM without date | Mean forecast / observed, shipped LightGBM |
|---|---|---|---|---|---|---|---|---|---|
| 2015-09 | 1.8% | 2.0% | 0.979 | 0.980 | 0.980 | 0.296 | 0.321 | 0.353 | 1.05 |
| 2015-03 | 1.6% | 2.0% | 0.973 | 0.978 | 0.979 | 0.189 | 0.272 | 0.295 | 1.13 |
| 2014-09 | 2.5% | 1.9% | 0.983 | 0.972 | 0.973 | 0.408 | 0.293 | 0.333 | 0.56 |
| 2014-03 | 1.6% | 2.0% | 0.917 | 0.937 | 0.940 | 0.025 | -0.009 | 0.041 | 1.27 |
| 2013-09 | 4.2% | 1.6% | 0.956 | 0.972 | 0.972 | 0.297 | 0.154 | 0.362 | 0.20 |

What the table shows:

- **ROC AUC spread.** Across models, ROC AUC differs by 0.003 to 0.02. BSS differs by 0.03 to 0.21, and it ranks the
  models differently. The one-parameter logistic beats the shipped LightGBM on 3 of 5 windows by BSS, but on only 1
  of 5 by ROC AUC.
- **Base-rate shift.** The test M/X rate moves from 1.6% to 4.2% across the cycle. Calibration under that shift is the
  operational problem, and ROC AUC cannot see it. In 2013-09 the shipped model forecasts a fifth of the observed rate.
- **Log loss** agrees with BSS. In 2013-09 it is 0.124 for shipped LightGBM, 0.086 without the date, and 0.094 for the
  TOTUSJH logistic.
- **Daily rows** give the same picture: BSS 0.04 to 0.41 without the date.
- **TSS max** (the best threshold, from the ROC curve) is 0.73 to 0.91, in line with the definitive-data literature.

Caveat: our harness turns the datetime feature into model inputs its own way, which may differ from my numeric date.
The direction is still the forecaster's expectation.

**What I would use:** `log_loss`, the strictly proper rule the registry has. Brier would match operations most
closely, but it is not in the registry. It falls under MET-8 and MET-11 `context`: operational flare forecasts are
verified as probabilities. MET-10 supports it too: ROC AUC is near its ceiling for every method, and a proper score adds
diversity. If ROC AUC stays, the reason should say that operational verification uses BSS and reliability, and that
ROC AUC leaves calibration under the cycle's base-rate shift unscored.

**What an expert would change**

1. **Metric:** `log_loss` instead of `roc_auc`, with the evidence above.
2. **Date:** take `obs_end` out of the features and keep it only as the time column, if the framework allows that.
   Otherwise accept it with a note giving the BSS cost. Any cycle information belongs in physical inputs (flare
   history, `xr_max_12h`), which are already there.
3. **Kept-leak note and `fit_reason`:** correct the mechanism (retrospective HARP identity and merging plus final
   calibration, not flux inside the box) and name the NRT archive from 2012-09-14 as the route to an operational
   version.
4. **Use case:** keep the hourly rows; per-day rows change nothing. Optionally, the use case could say "issued daily
   and updated hourly".

**Sources**

- Angryk et al. 2020, Scientific Data 7:227 (definitive versus NRT quote; partitions).
- Ahmadzadeh et al. 2021, ApJS 254:23 (the 120 summary statistics; TSS/HSS2).
- Bobra et al. 2014, Sol. Phys. 289:3549 ([link](https://link.springer.com/10.1007/s11207-014-0529-3)): keywords from
  pixels inside the HARP and above noise; NRT boxes from the data so far, regions can merge before the definitive
  product; NRT and definitive HARP numbers differ.
- [arXiv 2512.13417](https://arxiv.org/html/2512.13417v2): NRT archived since 2012-09-14; NRT lowers TSS near the
  maximum and raises it in the minimum; flare-to-AR assignment gaps; limb data quality, with a ±70 degree cut used in
  practice.
- Barnes et al. 2016, ApJ 829:89 ([arXiv 1608.06319](https://arxiv.org/pdf/1608.06319)) and Leka et al. 2019, ApJS
  243:36 ([arXiv 1907.02905](https://arxiv.org/pdf/1907.02905)): operational comparisons by BSS, ApSS, ROC and TSS; BSS
  at most 0.4; reference climatology issues.
- From memory, not fetched in this session: Crown 2012, Space Weather 10, S06006 (SWPC verification); Bobra and
  Couvidat 2015, ApJ 798:135 (TOTUSJH top-ranked).
- Measurements: the operational-metric runs on the 5 shipped windows, 24-hour gap, LightGBM and the helicity
  logistic.

</details>

<details><summary>Blind review</summary>

**Blind review: swan_sf_solar_flare**

Worked only from the clean room (`data.parquet`, a 200,000-row sample, and `task.md`) and the public web. All models ran on a compute node. I did not open any other local file.

**Verdict**

**Include with changes.** This is a real, widely used operational task: forecast whether an active region produces an M- or X-class flare in the next 24 h, from SHARP magnetogram summaries over the past 12 h. The temporal split is honest: a 1-day or 14-day embargo leaves the score unchanged. The changes are documentation and scope: say the data stops in February 2016, and say the per-row positive count overstates the number of independent events. One raw feature nearly matches a tuned GBDT, but that is a known property of the domain, not a defect.

**What the task is**

- Each row is one active region (HARP) at `obs_end`. Features are summaries (last, median, std, skew, kurtosis) of 25 SHARP parameters over a 12 h window at 12-min cadence. They also include past-12 h flare counts per class, the full-disk GOES X-ray maximum over the past 12 h, the heliocentric angle and the number of missing steps.
- The target is whether an M or X flare occurs in the next 24 h. A space-weather forecaster would make this prediction (NOAA SWPC, for example), to issue flare probabilities or all-clear calls. The source is CC0 on Harvard Dataverse. Angryk et al. (2020, Sci Data) describe "4,098 MVTS data collections from active regions occurring between May 2010 and December 2018".
- In the sample, the positive rate is 1.95% (3,895 of 200,000). The time span is 2010-05-01 to 2016-02-29.

**Concerns, ranked**

1. **The data stops on 2016-02-29, but the source runs to August/December 2018.**
   - In the 200k random sample, the last `obs_end` is 2016-02-29 23:48, and 2016 has only 5,179 rows.
   - The source partitions (P1-P5) cover May 2010 to 2018. The remaining ~2.5 years are the declining phase of solar cycle 24, with few M/X flares.
   - Either the preparation dropped part of partition 5, or the full table (309,907 rows, against roughly 331k slices in SWAN-SF) excludes it on purpose. I could not tell which.
   - Fix: state the cut and its reason in the record, or add the missing period. Adding it would give the most realistic test window (low activity, where rare-event forecasting is hardest), but that window would have few positives.

2. **The effective number of events is much smaller than the positive row count.**
   - Windows slide hourly, so one flare makes about 24 consecutive positive rows for its region.
   - Grouping the 3,895 sampled positives by time gaps gives only about 154 episodes (gap > 24 h) or 362 (gap > 3 h).
   - Per test block of one-sixth of the time span, that is 19-38 episodes (gap > 24 h) or 31-91 (gap > 3 h).
   - The block with the fewest events has about 19-31 independent flaring episodes. AP per fold swings from 0.24 to 0.49.
   - This is fine for a benchmark at this size, but the scores carry wide uncertainty that row counts hide. Fix: document it. If the 5 test windows are of a similar size to my blocks, check that each holds at least ~30 independent episodes.

3. **A single raw feature is about as good as a tuned model.**
   - On the 5 expanding-window folds I built (6 equal time blocks), mean results were:

     | Model or feature | AUC | AP |
     |---|---|---|
     | LightGBM, all features | 0.965 | 0.382 |
     | Raw `TOTUSJH_last` (untrained) | 0.961 | 0.367 |
     | Raw `R_VALUE_last` (untrained) | 0.956 | 0.336 |
     | LightGBM, 4 `_last` features | 0.961 | 0.385 |

   - In fold 4, raw `TOTUSJH_last` gets AP 0.564 against 0.434 for LightGBM.
   - The flare literature has long reported this: active-region size and current helicity dominate. AP around 0.4 at a 2% base rate leaves real headroom, so the task is not trivial. But method differences will be small relative to fold-to-fold noise. Fix: none needed for inclusion. Weigh it when choosing among similar flare tasks.

4. **The split is sound and leakage is ruled out empirically.**
   - A random 80/20 split gives AUC 0.996 and AP 0.884, against 0.965 and 0.38 on the temporal split. Consecutive overlapping windows of the same region are near-duplicates, so a random or IID split would be badly inflated.
   - The temporal split on `obs_end` is therefore essential, and the task already uses it.
   - Label horizons straddle split boundaries, and a region carries over across a boundary. Neither matters in practice: dropping training rows within 1 or 14 days before each test start changed AP by at most ±0.02, within seed noise.
   - No region id is present, so no grouping by region is possible. None is needed under a temporal split.

5. **Past-flare features are legitimate but strong.**
   - With `M_flares_12h` ≥ 1, the positive rate is 42-84%. With `X_flares_12h` = 1, it is 70%.
   - These counts cover the observation window, before `obs_end`, so a forecaster has them. `xr_max_12h` has one value per `obs_end`, so it is the full-disk GOES flux, also past.
   - Without these history features, AUC falls only from 0.965 to 0.962. History features alone give 0.882.
   - Nothing looks like future information. Keep them.

6. **Smaller points about the preparation.**
   - `HC_ANGLE_last` ≤ 70.7°, so near-limb regions were removed. This is the usual practice against projection effects, but it means the task does not cover limb regions, which forecasters also need. Document it.
   - `R_VALUE_last` is 0 in 56.5% of rows. That is physical (no strong-gradient polarity inversion line), not missing data.
   - About 0.34% of rows have NaN in the `MEAN*`/`EPS*` stats, and some windows have zero std. These are minor and left as NaN, which is fine.
   - `n_missing_steps` is 0-6 of 60.
   - Raw flux columns reach ~1e23-1e24. That is harmless for trees, but say so for neural or linear baselines.
   - The target is stored as a category with values "Yes" and "No". Fine.
   - There are no exact duplicate rows.
   - Rows sharing an `obs_end` are different regions at the same moment, so test rows are not independent. This is inherent.

**What I could not check**

- Whether the full 309,907-row table also ends in February 2016, and why. I only had the 200k sample, and I could not read the paper's partition table: Nature and Springer redirect to login, and the PDF mirrors were too large to fetch.
- The exact 5 test windows. `task.md` gives only "temporal on `obs_end`, 5 test windows", so my folds are an approximation.
- Flare-to-region association quality, such as GOES flares without a location being dropped from the labels. This needs the raw SWAN-SF labels.
- Whether the summary statistics were computed only over the observation window. Their values are consistent with that, but I could not verify it against the raw MVTS.
- Licence: Dataverse lists CC0 1.0. I checked it via the Dataverse API.

</details>

<details><summary>Task gamer</summary>

**Task gamer: swan_sf_solar_flare (m_or_x_flare_24h, ROC AUC, 5 temporal test windows)**

**Verdict:** the task can be gamed almost to a perfect score. The table holds an hourly row for every active region, so test rows dated 12 h and 24 h after a test row carry that row's outcome in their own flare-history columns. Reading those columns lifts the mean AUC from 0.963 to 0.998. Recovering the region identity takes one nearest-neighbour link per hour.

Model: untuned LightGBM, 200 trees, lr 0.05, the full training set (no subsampling), with `score.py` on the 5 shipped splits. Folds are listed in the order r0f0..r4f0.

**Honest baselines**

| Model | Per split | Mean |
|---|---|---|
| `features()` incl. `obs_end` as seconds | 0.9799 0.9754 0.9698 0.9192 0.9711 | 0.9631 |
| without `obs_end` | 0.9788 0.9774 0.9706 0.9309 0.9715 | 0.9659 |
| baseline + random column (2 seeds) | 0.9799/0.9799 0.9754/0.9758 0.9694/0.9696 0.9205/0.9192 0.9713/0.9715 | 0.9633/0.9632 |

Noise spread from a random column: about ±0.001 per split. The task is easy by its nature: `TOTUSJH_last` alone has AUC 0.962. That is signal, because the size of a region's currents is the textbook flare predictor.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | E1+E2 combined | attack1.py | 0.9631 | 0.9981 | +0.019 to +0.075 (0.9991 0.9990 0.9991 0.9943 0.9992) | No | see below |
| 2 | E2: link rows of the same active region hour by hour (HC_ANGLE + log USFLUX/TOTUSJH medians, 97% of rows linked at exactly +60 min), then read `M_flares_12h+X_flares_12h` of the same region's rows at t+12 h and t+24 h | attack1.py | 0.9631 | 0.9965 | +0.017 to +0.071 (0.9972 0.9986 0.9979 0.9905 0.9983) | No: those rows are dated after the prediction point | drop the flare-count columns, or thin the test rows |
| 3 | E1: full-disk GOES `xr_max_12h` read from any row dated t+12 h and t+24 h (the column is identical for all rows at one `obs_end`) | attack1.py | 0.9631 | 0.9890 | +0.016 to +0.055 (0.9960 0.9952 0.9922 0.9747 0.9869) | No | drop `xr_max_12h` |
| 4 | E3: the same region's SHARP values (TOTUSJH, USFLUX, R_VALUE, TOTPOT `_last`) at t+12 h and t+24 h | attack2.py | 0.9659 | 0.9687 | +0.000 to +0.006 | No | only test-row thinning removes it; small |
| 5 | E5: number of regions observed at t+24 h | attack2.py | 0.9659 | 0.9669 | -0.001 to +0.003 | No | about noise level |
| 6 | E4: flag that the region is still observed 12 h / 24 h later | attack2.py | 0.9659 | 0.9662 | -0.000 to +0.001 | No | noise level |

**E2: same-region successor flare counts**

- **Mechanism.** A row's label is "M/X flare in this region during (t, t+24 h]". The same region's rows at t+12 h and t+24 h count that region's M/X flares in (t, t+12] and (t+12, t+24] through `M_flares_12h` and `X_flares_12h`.
- **How well it recovers the label.** On rows with a 24 h chain (62%), "successor count > 0" against the label gives 230,625 / 18 / 179 / 4,762, i.e. near-identity. The rest come from 149 links that two rows claimed and from 24 h chain breaks.
- **Linking is trivial.** Rows come hourly per region. The next hour's row of a region differs by under about 0.5° in `HC_ANGLE_last`, and its 12 h-window medians barely move. My chain rebuilt 7,930 region tracks.
- **Mildest fix.** Drop the four flare-count columns and `xr_max_12h`. Honest cost: the SHARP-only model scores 0.9640 against 0.9659 (-0.002). This kills E1 and E2. The future-SHARP leak (E3, about +0.003) remains.
- **Full fix.** Thin the test rows. With one row per region every 36 h, E2 is dead (0.9674 against honest 0.9720). With one global issue time every 36 h, E1+E2 gives 0.9667 against honest 0.9678. But this leaves only 10-41 positive test rows per fold (663-1,591 rows), which is too few for a stable AUC. Dropping the columns is the practical fix.

**E1: future full-disk X-ray maximum**

- **Mechanism.** `xr_max_12h` is the GOES full-disk maximum over the 12 h observation window, the same value for every region at one timestamp. A deployed model has it at t, and as a current feature it is signal. Any row dated t+12 h or t+24 h, whichever region it belongs to, holds the full-disk maximum over the prediction window. A flux of 1e-5 or more means an M flare happened somewhere on the disk.
- **Numbers.** On its own as a rule the future maximum has AUC 0.82-0.91; the current-window maximum has 0.75. Added to the model, it scores 0.989.
- **Fix.** Drop `xr_max_12h`. Honest cost: none, 0.9665 against 0.9659 without it.

**Flaws that hurt an honest model**

| Flaw | Honest choice | Baseline | Honest-choice score | Fix |
|---|---|---|---|---|
| `obs_end` is in `features()`. With a forward-in-time test, trees extrapolate on it, which hurts most on r3f0 (2014-03..08). | drop `obs_end` as an input | 0.9631 | 0.9659 (+0.012 on r3f0, -0.001 on r0f0) | exclude the time column from the inputs, or leave it as is: the difference is small |
| A shorter, more recent training history does not help. | train on the last 2 years / last 1 year | 0.9659 | 0.9633 / 0.9544 | none needed |

The splits are built well:
- Each test window starts after a gap of at least 24 h, so no training label reaches into the test period.
- Positive rates are 1.6-4.2% per window.
- Training rows are hourly overlapping 12 h windows of the same regions. This is not a defect for an honest model.

**Attacks that found nothing**

- **Formats.** Decimal counts plus NaN flags alone give 0.9596. Significant digits plus last digit give 0.9554.
  - These features are value proxies, not recording artefacts. A significant-digit count of 0 means the value is exactly 0: R_VALUE=0 has 174,857 negatives and 8 positives. For the large columns (TOTBSQ) the digit count tracks magnitude.
  - No format feature separates the classes once the value is known. The strongest are `C_flares_12h` (zero vs nonzero, AUC 0.85) and `R_VALUE` (zero, 0.79).
- **Missingness.**
  - `n_missing_steps` with the kurtosis NaN flag scores 0.506.
  - The 1,102 rows with NaN kurtosis are all negative, which looks like a constant series in a small region. A model learns it from the values anyway.
  - `xr_max_12h` is NaN on 21 rows only.
- **Exact copies.** There are no exact duplicate feature rows.
- **Copies across the split boundary.** The 24 h gap means training labels stop before the test window starts, so the same region's training label is not usable.
- **Order.** Rows are sorted by `obs_end`. Order adds nothing beyond `obs_end` itself, and E1 and E2 already exploit time.
- **Weight.** The task has no training weight.

**What I could not check**

- **Lookup in the source.** I did not download the Harvard Dataverse source (large) to look rows up. HARP numbers are dropped from the kit, but rows could be matched to the published MVTS files. That is a property of every public dataset, not a flaw of this task.
- **Label tie-breaks.** I did not check whether the label rule matches the counts exactly at window edges, such as a flare peak at exactly t. The 18 + 179 off-diagonal rows in E2 suggest small boundary or attribution differences.
- **Paper's notes on leakage.** The paper (PMC7351763) describes labelling by the largest flare of that HARP in the prediction window, and flare-history series per HARP at 12-minute resolution. It does not discuss this leakage. I found no competition or "leak" write-ups for SWAN-SF.

</details>

<details><summary>Precedents</summary>

**Precedent check: `swan_sf_solar_flare`**

**Verdict:** most decisions follow precedent. One fix is due with no decision needed: the LEAK-9 protocol line for
later test rows (seismic_bumps). Two departures rest on reasons that are weaker than their precedents: the definitive
SHARP series is kept without a measurement (perth_house_prices, mortgage), and the six-month refit cadence is offered
without the refit check that seismic_bumps got.

**Decisions against precedent**

| Decision | Closest precedents | Standing |
|---|---|---|
| Summarise each 60-step series into the source's statistics (SEL-12) | cardiotocography (`Yes`, Lennart; the program's measures, raw traces not released); legacy `No` for har, eeg_eye_state, nasa_phm2008 (no CC lines); kepler_dr24_tce_vetting and alerce_ztf (same batch, unsettled) | consistent, evidence thin (see A) |
| SHARP parameters as inputs (SEL-13 / SEL-15) | magic_gamma_telescope `No` (image moments of a camera shower, SEL-13); infrared_thermography_temperature (a physical quantity read through an imager is a measurement, SEL-15) | consistent with SEL-15: flux, current, helicity and Lorentz force are physical quantities integrated over the region, not shape descriptors. The notes don't say this yet |
| Definitive SHARP series kept, fit `approximate` (LEAK-10 later-pull clause, USE-8) | perth_house_prices (features as of the scrape → approximate; the school rank was kept after a measurement: RMSE 0.1623 vs 0.1622); mortgage (GDP of unknown vintage kept, its drop measured); sberbank_housing_market_forecasting (Andrej, 2026-11-11: an undated read kept **without** a measurement because it "cannot be dated row by row"); kick (MMR "as of current day" dropped, Andrej, 2026-11-10) | departs with a reason that only partly holds (issue C) |
| TOTUSJH_last near the models (TP-4) | sepsis_survival (+0.001 on 9/9 tuned → step 2, retired by Andrej); ljubljana (a match → retired); aps_failure (single feature 0.970 below all configs, kept); expresso_churn (natural core, untuned LGBM ahead 3/3, kept); california (kept) | consistent: methods are ahead on 4 of 5 → step 2, which is the curator's call. The evidence is untuned (see B) |
| 24 h gap = label horizon (SPLIT-10) | 2_month_survival_rate_prediction (60-day gap = label delay, review issue 3 B); SPLIT-10's fixed-horizon clause (a fixed horizon removes selection, not the delay) | consistent |
| Cut the newest 30 months, 6.4% (SPLIT-15) | g_research_crypto (Lennart, 2026-11-11: newest months **appended**, "the newest test window stands for deployment"); coffee_rating_prediction (Lennart, 2026-11-11: the scrape's partial last month dropped, 2 reviews) | departs from g_research with a stated reason: the collection thins (holes of months, 3 flaring regions in 30 months). SPLIT-15 names "a change of the data collection" as a reason. Reasonable; no prompt |
| 5 × 6-month windows walking back from the newest | SPLIT-15 (walking back needs its reason): the 50% floor leaves only the newest half, which the 5 windows cover | consistent |
| Window length / refit cadence of 6 months | seismic_bumps (Andrej, 2026-11-19 "rethink"; resolved 2026-11-20 after a measured daily refit vs the window's model) | departs in evidence (issue D) |
| ROC AUC fallback for a rare binary event (MET-6, MET-8) | seismic_bumps (Andrej, 2026-11-20: ROC AUC stays; average precision ruled out because its floor moves with each window's event rate; no alarm budget or costs); heart_disease, ljubljana (MET-6) | consistent: TSS and HSS2 need a threshold the source does not fix, and here the event rate moves 1.4% to 4.2% across windows |
| `no_spread` read as no verdict | house rule; amex_non_iid, acquire_valued_shoppers (kept) | consistent |
| Flare/X-ray history added beyond the source's 120 | rosbank1, g_research (top-solution features added, CLEAN-19) | consistent; all known at the prediction point |
| Fact `Features: Read Later` | splits.md: `Read Later` = a later read joined onto older rows; `Revised Later` = rows rewritten after their date (sf_permit_time) | minor: the definitive series is a later reprocessing of values that first existed as NRT, so it is closer to `Revised Later`. Either one triggers the same LEAK-10 as-of check |

**Issues**

**A. Does SEL-12 need a time-series baseline here?**

**Problem:**
- The raw 60 × 24 series ship in the release. Unlike cardiotocography, where the traces were not released, a
  time-series model could be run, and the notes say none was.
- In favour of the summary: LightGBM on the 24 last values scores within 0.005 ROC AUC of all 120 statistics on four
  of five windows, so the summaries carry little that the last state does not.

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep. Add a note that the last state ≈ the full statistics, and add the SEL-15 sentence on physical quantities (magic_gamma_telescope as the counter-case) | follows cardiotocography; no work | SEL-12 asks to judge each dataset, and a time-series model was not tried |
| b | Run a MiniRocket-type baseline on the 60-step series on 1-2 windows, then decide | the measured fact kepler's panel used | an hour of compute |

**Recommendation:** a, with the note. If the curator wants the measurement, b.[^sel12]

**B. TP-4 step 2 rests on untuned models**

**Problem:**
- LightGBM (regularised) and logistic regression are ahead of TOTUSJH_last on 4 of 5 windows by +0.006 and +0.009,
  with a paired SD of 0.012. LightGBM is behind by 0.012 on the 2014-09 window.
- The settled TP-4 cases were judged against tuned methods: sepsis on BeyondArena's tuned folds; ljubljana and
  audiology rechecked with tuned methods on 2026-11-11 and 2026-11-12.
- The probe picked TOTUSJH_last on each training side (5 of 5), as TP-4 requires. It is also the field's known top
  SHARP predictor, which makes it the natural core (as expresso's REGULARITY).

| | Option | Pro | Con |
|---|---|---|---|
| a | Keep (as implemented); the gain and the within-region timing are reported for the curator's step-2 call | follows aps_failure and expresso | the gain is small and untuned |
| b | Re-run tuned LightGBM (and one foundation model) on the 5 windows before the step-2 call | the same footing as sepsis and ljubljana | compute |

**Recommendation:** a for now. Make the step-2 call on tuned results after the build, as sepsis was.[^tp4]

**C. The definitive-series leak: measure where the NRT series allows?**

**Problem:**
- The notes keep the definitive series as a "potential leak, kept on purpose" with no measurement: "the NRT series is
  not in the release".
- Under LEAK-10's later-pull clause, a later read stays with only a note when its traceable part shows no gain. Perth
  and mortgage measured. Sberbank was kept unmeasured only because nothing could be traced.
- Here a trace exists outside the release: JSOC's hmi.sharp_cea_720s_nrt. Whether it covers the test windows is to be
  checked.
- USE-8 (amended on kick and african_credit_scoring_challenge): a kept leak does not make a fit approximate. The
  approximate fit here should rest on the stand-in (a definitive product standing in for the operational one, as in
  perth's "as of the scrape"), and `fit_reason` already words it that way.

| | Option | Pro | Con |
|---|---|---|---|
| a | Pull NRT SHARPs for a sample of regions in the test windows, compare TOTUSJH and USFLUX at matched times, and score the definitive-trained model on NRT inputs | follows perth and mortgage; turns "unknown size" into a number | JSOC export work; NRT coverage of 2013-2016 to confirm |
| b | Keep unmeasured with the note (as implemented) | follows sberbank (Andrej, 2026-11-11) | sberbank had no trace to measure; here one exists |
| c | Rebuild from NRT | operational inputs | another dataset, not SWAN-SF |

**Recommendation:** a if NRT covers the test windows. Otherwise b, with the coverage fact as the distinguishing reason
written in the note.[^leak10]

**D. Six-month refit cadence without a refit check**

**Problem:**
- The use case issues forecasts every hour. The 6-month window is "our proposal for sign-off", argued from the counts
  of flaring regions.
- On seismic_bumps, Andrej asked to rethink the cadence from the use case and settled it only after a measurement
  (a daily refit did not beat the window's model, ROC AUC better in 1-4 of 9 windows).

| | Option | Pro | Con |
|---|---|---|---|
| a | Measure: within 2-3 windows, a monthly refit vs the window's model. State the result in `splits_comment` | the seismic_bumps footing | compute |
| b | Sign off as proposed | no work | the curator is likely to ask, as on seismic_bumps |

**Recommendation:** a.[^split12]

**Fix without a decision: LEAK-9 protocol line for later test rows**

- Inside a test window, the same region's test rows 12 h and 24 h later hold its outcome. Their `M_flares_12h` and
  `X_flares_12h` count flares in the earlier row's 24-hour label window.
- Flagging a row when either later row counts an M or X flare gives the following (measured here):

| Window | Rows with a later test row | ROC AUC | Recall | Precision |
|---|---|---|---|---|
| 2015-09 | 87.5% | 0.882 | 0.765 | 1.000 |
| 2015-03 | 86.6% | 0.905 | 0.811 | 1.000 |
| 2014-09 | 87.4% | 0.946 | 0.893 | 1.000 |
| 2014-03 | 87.3% | 0.901 | 0.802 | 1.000 |
| 2013-09 | 86.8% | 0.949 | 0.898 | 1.000 |

- This is seismic_bumps' case exactly: the next test row holds the label. There the line was applied without a
  decision (Assessment 2026-11-19). The protocol line in `curation_comments` reads: each test instance is predicted
  from the training rows and its own features only, no step may read other test rows, and a method that does is called
  out and not benchmarked. Further cases: bank_marketing, fremtpl2, medical_facility_operational_data.[^leak9]

[^sel12]: SEL-12 (Must), SEL-13 (Must), SEL-15 (Must).
[^tp4]: TP-4 (Must, amended 2026-11-12): step 1 is the test; step 2 is the curator's.
[^leak10]: LEAK-10 (Must), later-pull clause; USE-8 (Must).
[^split12]: SPLIT-12, SPLIT-15 (Must for the newest window).
[^leak9]: LEAK-9 (Should, amended 2026-11-05).

</details>

<details><summary>Advocate</summary>

**Advocate: `swan_sf_solar_flare` (2026-11-27)**

**Position: ship, after text-only changes in the notes.** It is a real forecasting task. The label and every
history column are past-only, which was checked row by row. The split mirrors the forecast centre. The real problems
found are an evaluation-level leak, which a protocol line handles (as on seismic_bumps), and an inherited stand-in
(definitive SHARPs), which `fit: approximate` already declares. Neither problem needs a change to the data.

**1. The task is real, and its label and inputs hold at the prediction point (P3, P4)**

- **Use case.** A forecast centre gives each region on the disk the probability of an M or X flare in the next 24 h.
  The domain practitioner calls this "the event I forecast", the event used in the operational comparisons (Barnes
  et al. 2016; Leka et al. 2019). The data is CC0, from a peer-reviewed release (Scientific Data 7:227).
- **Label.** The claim auditor checked it on 216,180 of 216,180 rows: it means "M/X flare in the region in (e, e+24 h]",
  with 0 disagreements. Latency is 0.
- **History columns.** The column auditor found the label flare counted among the window's flares on 0 of 1,424 FL
  instances. Its X-ray peak shows at the last step on 0 of 16 instances whose flare starts within 12 minutes of the
  end. `xr_max_12h` is the full-disk GOES flux, which a forecaster has in real time.
- **No new leak.** No column is known only after the outcome. No missingness depends on the class. No identifiers are
  left in.
- **Rules:** USE-1 and USE-5 (Must) hold. LEAK-10 (Must) holds for the 7 non-SHARP columns. The SHARP columns are
  point 4.

**2. The task gamer's exploit is an evaluation leak: add the protocol line, keep the data (LEAK-9, Should)**

- **The exploit is real.** Later test rows of the same region hold its outcome in their flare counts and in
  `xr_max_12h`. Reading them lifts ROC AUC from 0.963 to 0.998. The precedent checker's flag reaches precision 1.000.
- **No honest model can use it.** A deployed model never has those rows. The rows are dated after the prediction
  point, and no column of a row carries its own outcome (point 1).
- **What the rule says.** LEAK-9 is explicit: a model that reads other test rows is "fixed in the scoring ... or by a
  protocol line the benchmark checks, not in the data".
- **Precedent: seismic_bumps.** There the next test row gives the label away at ROC AUC 1.000 in every window. The
  protocol line was applied without a decision, and the data was kept.
- **Precedent: loan_default_prediction_imperial_college** (Andrej, 2026-11-10). The next row's flags lift the Gini
  from 0.20 to 0.63. The columns were kept with a protocol line, because "a drop would not close the channel".
- **The same holds here.** Dropping the flare counts and `xr_max_12h` kills E1 and E2. It still leaves E3: the same
  region's later SHARP values, worth +0.003. Only thinning the test rows closes every channel, and that leaves 10 to
  41 positives per window, which is too few for a stable score (TP-9).
- **Mildest fix.** Add the seismic_bumps wording to `curation_comments` and `splits_comment`: each test instance is
  predicted from the training rows and its own features only; no feature or model step may use other test rows; a
  method that does is called out and not benchmarked. This is a text change only.
- **Why it outranks dropping columns.** A drop costs honest models signal the forecaster really has. The history
  columns alone score 0.83 to 0.93, and C_flares_12h = 0 marks a rate of 0.5% against 2.0%. A drop also does not end
  the leak. The remedy ladder puts "keep with a documented note" above a fix that fails.

**3. The split is right, and measured clean (P4: SPLIT-10, SPLIT-12, SPLIT-14, SPLIT-15)**

- **Same leaf, same split.** The split auditor's tree walk reaches L-ORDER.windows, the leaf the definition names,
  and the definition ships that leaf's split.
- **The gap.** The 24 h gap equals the label window. With it, 0 M/X events are shared between train and test. It
  costs 62 to 139 rows per window.
- **Test windows hold new regions.** Only 0.4% to 1.3% of test rows come from a region seen in training, which is
  what a centre faces after a refit.
- **A random split would inflate the score.** The blind reviewer, who did not see our notes, measured 0.996 on a
  random split against 0.965 on a temporal one. A 1-day or 14-day embargo changed the score by at most ±0.02 AP.
- **The history cut is justified.** The split auditor confirms the newest period is complete. The cut at 2016-03 rests
  on holes of months in the release and on 3 flaring regions in 30 months (PROV-13, and SPLIT-15's "a change of the
  data collection"). The claim auditor's corrections (6.1 vs 6.6 to 8.6 regions a day; 2016Q4 had 3 regions) change
  wording, not the cut.
- **Every window can be scored.** Each holds 421 to 1,257 positive rows, from 25 to 83 M/X events (TP-9, SPLIT-14).
- **The refit cadence** (precedent issue D) is a sign-off, not a defect. Six months is the shortest length that keeps
  at least 9 flaring regions and 25 events in every window. Three-month windows leave the newest window with 2
  regions and 6 flares.
- **Fix:** add the event counts per window to `splits_comment`.

**4. Definitive SHARPs: a declared stand-in, not a reason to drop (LEAK-10 and USE-8, Must; the field's standard)**

- **The concern is real, and already declared.** The definition keeps it as "Potential leak, kept on purpose" with
  `fit: approximate`, and `fit_reason` rests on the stand-in, as USE-8 (amended) asks.
- **The mechanism is weaker than the note says.** SHARP keywords use only pixels inside the HARP and above the noise
  threshold (Bobra et al. 2014), so a larger box adds no flux. What remains is region identity (later merges) and
  final calibration.
- **The direction is not one-way.** arXiv 2512.13417 finds NRT inputs lowered TSS near the solar maximum and raised
  it at the minimum. The size of the optimism is unknown, and it need not inflate the score.
- **These values are not a later pull** of an attribute that changed (the LEAK-10 clause). They are the same
  magnetograms, reprocessed. This is closer to `Revised Later`, and to perth_house_prices' "as of the scrape" stand-in
  (approximate, kept).
- **Dropping is not an option.** Without the SHARP parameters there is no task. Rebuilding from NRT would make
  another dataset (builder's option B).
- **Mildest fix.**
  - Correct the mechanism in the note: identity and calibration, not flux inside the box.
  - Name the NRT archive (from 2012-09-14, which covers all test windows) as the route to an operational version.
  - If the curator wants the precedent checker's measurement (option a, as on perth and mortgage), it is a follow-up
    that changes no row now.

**5. Not Trivial: the methods are ahead, and the gain lies where the decision lies (TP-4, Must; step 2 is the curator's)**

- **Concession.** The claim auditor is right that "4 of 5" is fragile. Counting clear leads, it is 3 of 5, and the
  2015-09 lead is seed noise. With default-like LightGBM, the models lose on 2 of 4 windows. Issue 2's wording should
  say so.
- **Step 1 still goes to step 2.** The regularised LightGBM and the logistic regression average +0.006 and +0.009 over
  TOTUSJH_last. Their leads on 2015-03, 2014-03 and 2013-09 are clear: 0.005 to 0.028, against a seed SD of about
  0.0007. The task probe gives 0.963 against 0.959.
- **TOTUSJH is the natural core.** It is the field's top-ranked SHARP parameter (Bobra and Couvidat 2015). That rules
  out a leak and makes its dominance expected.
- **The forecaster's hard decisions are among large regions.** There, ROC AUC within flaring regions is 0.63 to 0.83,
  and LightGBM is ahead on 3 of 5 windows. BSS separates the methods by 0.03 to 0.21 where ROC AUC separates them by
  0.003 to 0.02. AP is about 0.38 at a 2% base rate (blind reviewer).
- **Precedents:** aps_failure and expresso_churn (natural core, kept). sepsis_survival was retired on +0.001 on 9 of
  9 tuned splits, a far smaller gap.
- **Fix:** none now. Re-run tuned methods after the build for the curator's step-2 call, as on sepsis (precedent
  issue B).

**6. Scope: the source's own tabular summary of physical quantities (SEL-12, SEL-13, SEL-15, Must)**

- **It is the source's own summary.** The 120 statistics are exactly what the SWAN-SF authors feed their benchmark
  models (Ahmadzadeh et al. 2021, confirmed by the claim auditor).
- **The inputs are physical quantities.** Flux, current, helicity and Lorentz force are integrated over the region:
  measurements read through an imager (SEL-15, infrared_thermography), not shape descriptors (magic_gamma_telescope).
- **Little sequence information is left.** The 24 last values alone score within 0.005 of all 120 statistics on 4 of
  4 windows.
- **Fix.** Add the SEL-15 sentence and the last-state fact to the notes. A MiniRocket check (precedent issue A,
  option b) is optional evidence, not a condition (cardiotocography was kept on the program's own measures).

**7. What remains is quality and weighing, fixed in the text or left to the curator (P6, P7)**

- **Date as a feature.** It costs honest models up to 0.012 ROC AUC on 2014-03 and about 0 elsewhere (task gamer,
  builder). seismic_bumps keeps its order column out of the inputs. Mildest fix: take `obs_end` out of the inputs if
  the framework allows it as the time column alone; otherwise note the cost. This is a quality issue, not a validity
  issue.
- **Metric.** `roc_auc` is the declared fallback for binary tasks (MET-8, Should). It follows seismic_bumps (Andrej,
  2026-11-20: a rare binary event, a moving event rate, no threshold or costs: ROC AUC stays). The practitioner's case
  for `log_loss` (BSS spread, the ceiling) is a MET-10 weighing factor (Weigh), not a failure. Either metric ships, so
  it is the curator's call.
- **Writing fixes.** These are text only and need no rerun of prepare:
  - name `n_missing_steps` (AUC 0.509) in `known` and the notes;
  - correct the March 2016 and 2016Q4 counts;
  - "most of its calendar span" for partition 5;
  - the limb cut (HC_ANGLE ≤ 70.7 degrees);
  - totals of 0 with missing means for regions with no strong-field pixel (0.6% of rows).

**Judgment record (advocate's):** validity: SEL-12, USE-1 and USE-5 hold; LEAK-10 holds for the history columns, and
the definitive SHARPs are a declared stand-in (USE-8 approximate); LEAK-9 is triggered and handled by a protocol line;
SPLIT-10 to SPLIT-15 hold. Value: TP-4 is at step 2 (the curator's), and TP-9 holds. Quality: the date input and the
missing notes are cheap text or feature-list fixes.

</details>

<details><summary>Critic</summary>

**Critic: `swan_sf_solar_flare` (opening brief, 2026-11-27)**

**Position: ship after changes.** The task is real and the split is sound. Nothing here calls for exclusion. Two
validity points are not settled as the definition stands. First, the kept definitive-series leak rests on a reason
("the NRT series is not in the release") that no longer holds. Second, the test windows let a participant read each
row's outcome from later test rows of the same region, and the definition has no protocol line against it. On value,
the case for "not Trivial" and the choice of ROC AUC both rest on untuned or ceiling-bound evidence.

Points in rank order (validity before value before quality, Must before Should):

**1. The definitive-series leak is kept unmeasured, but a trace exists, and the note gets the mechanism wrong (P4, LEAK-10 Must, later-pull clause; USE-3, USE-8)**

- **Problem.** The note keeps the definitive SHARP series "on purpose" because the near-real-time (NRT) series "is not
  in the release". LEAK-10's later-pull clause allows a later read to stay with only a note when the part that can be
  traced shows no gain. The domain practitioner found that JSOC has archived NRT SHARPs since 2012-09-14 (arXiv
  2512.13417), which covers all five test windows (Sep 2013 to Feb 2016). So a trace exists outside the release.
- **The note's mechanism is also wrong.** SHARP keywords are computed only from pixels inside the HARP and above the
  noise mask (Bobra et al. 2014), so a larger fixed box does not add flux. The real later reads are these:
  - Retrospective HARP identity: regions that merge later can already be one HARP early on, so the TOTUSJH and USFLUX
    of an early instance sum what a forecaster saw as two regions.
  - Final calibration.
- **Effect.** TOTUSJH is the feature that nearly sets the score (0.917 to 0.983 alone). The later read sits in exactly
  the column the task rests on, and its size is unknown.
- **Precedents.** perth_house_prices and mortgage were kept after a measurement. sberbank was kept unmeasured only
  because nothing could be traced (precedent checker, issue C).
- **Remedy (mildest).** Measure before signing off the note:
  - Pull NRT SHARPs for the test-window regions of one or two windows, joined by NOAA number, since HARP numbers differ.
  - Score the model trained on definitive data on NRT inputs.
  - Keep the dataset with the measured gap in the note.
  - In any case, correct the mechanism in the note and in `fit_reason`, and name the NRT archive.
  - If NRT coverage turns out not to reach the test windows, keep the dataset as it is, with that coverage fact as the
    stated reason.

**2. Later test rows give each row's label away; the definition has no protocol line (P4, LEAK-9 Should)**

- **Problem.** Every region has a row every hour. The same region's test rows at t+12 h and t+24 h count, in
  `M_flares_12h` and `X_flares_12h`, the M/X flares of row t's own 24-hour label window. `xr_max_12h` is the full-disk
  value, identical for every row at one `obs_end`. So any test row dated t+12 h or t+24 h carries the disk's peak flux
  over row t's label window, and no region linking is needed to read it.
- **Evidence.** Three agents measured it independently:
  - Task gamer (untuned LightGBM on the shipped splits): honest 0.963; with the E2 successor counts 0.9965; with E1, the
    future `xr_max_12h`, 0.989; both together 0.998 (+0.019 to +0.075 per window). Linking a region hour by hour from
    `HC_ANGLE_last` and the medians worked for 97% of rows.
  - Claim auditor: the label equals "M/X in the successors' windows" on 216,180 of 216,180 rows.
  - Precedent checker: the rule "a later test row counts an M/X flare" gives precision 1.000 and recall 0.77 to 0.90
    on every window.
- **Effect.** A transductive method, or one that builds features across the test rows, can reach a near-perfect score
  with no forecasting skill. Nothing in the notes or `splits_comment` rules it out.
- **Precedents.** seismic_bumps (line applied without a decision, 2026-11-19), loan_default_prediction_imperial_college
  (Andrej, 2026-11-10: next row found from shipped columns, Gini 0.20 to 0.63) and spanish_motor_insurance_coverage
  (Andrej, 2026-11-09). All three got the protocol line.
- **Remedy (needs no decision).** Add the LEAK-9 protocol line to `curation_comments` and `splits_comment`, with the
  measured size. The line says:
  - each test row is predicted from the training rows and its own features only;
  - no feature or model step may read other test rows;
  - a method that does is called out and not benchmarked.
- **For the curator, optional.** Drop `xr_max_12h`.
  - For: it closes E1, the channel that needs no linking, at no honest cost (0.9665 without against 0.9659 with,
    task gamer).
  - Against: it is a legitimate input at t.
  - Keep the flare counts: dropping them costs 0.002 and the E3 channel (future SHARP values, about +0.003) stays open
    anyway, as on loan_default.

**3. The six-month refit cadence is proposed without the refit check, and each window rests on few flares (P4, SPLIT-12, SPLIT-14, SPLIT-15)**

- **Problem.** The use case forecasts hourly. "Six months" is our assumption, argued only from counts of flaring
  regions. On seismic_bumps, Andrej asked to rethink the cadence from the use case and settled it only after measuring
  a daily refit against the window's model (precedent checker, issue D).
- **Few flares per window.** Each M/X flare labels about 14.6 consecutive positive rows. The newest window's 421
  positives come from 25 flare events in 9 regions. The windows hold 25, 39, 61, 40 and 83 events, newest first (split
  auditor). The blind reviewer saw the same thing independently: AP swings from 0.24 to 0.49 across folds.
- **Remedy.**
  - (a) On 2 or 3 windows, compare a monthly refit with the window's single model, and state the result in
    `splits_comment`.
  - (b) Whatever the curator decides on the cadence, add the M/X event counts per window next to the region counts.
    The scores' spread is set by a few dozen flares, not by hundreds of positive rows.

**4. The "not Trivial" step rests on untuned models and a fragile 4-of-5 (P6, TP-4 Must)**

- **Problem.** The note says LightGBM and logistic regression beat `TOTUSJH_last` on 4 of 5 windows, but the evidence
  is weaker than that:
  - The claim auditor found that on 2015-09 the leads are +0.0008 and +0.0003, within seed noise (about 0.0007). Clear
    leads: 3 of 5.
  - The builder's unregularised LightGBM loses to the raw feature on 2 of 4 windows (2014-09: 0.9697 against 0.9829).
  - The blind reviewer: the raw feature scores 0.961 against LightGBM's 0.965, and has the better AP on one fold
    (0.564 against 0.434).
  - The domain practitioner: by Brier skill score, the one-parameter logistic beats the shipped LightGBM on 3 of 5
    windows.
- **Effect.** Step 1 sits between "methods ahead on most splits" and "matches". The curator's step-2 call would rest
  on untuned evidence, where sepsis, ljubljana and audiology were judged against tuned methods.
- **Remedy (no exclusion).**
  - Run tuned methods on the 5 windows, with the feature chosen on each training side (`tuned_results.py --feature
    auto`), before the step-2 call.
  - Reword the note now to "clearly ahead on 3 of 5, tied on 2015-09; an unregularised LightGBM is behind on 2 of 4".
- The natural-core reading (TOTUSJH is the field's top predictor) is right and rules out a leak, not the test.

**5. ROC AUC sits at its ceiling and leaves the operational product unscored (P6, MET-8 Should, MET-11 `context` Must, MET-10 Weigh)**

- **Problem.** Every method, a raw parameter included, scores ROC AUC 0.92 to 0.98, and the models differ by 0.003 to
  0.02 (MET-10: the ceiling). Operational flare forecasts are issued and verified as probabilities: Brier skill score
  and reliability (Crown 2012 for SWPC; Barnes et al. 2016; Leka et al. 2019). The M/X rate moves from 1.6% to 4.2%
  across the windows.
- **Measured (domain practitioner, shipped windows).**
  - BSS separates the models by 0.03 to 0.21 and ranks them differently from ROC AUC.
  - In 2013-09 the shipped LightGBM forecasts a fifth of the observed rate (mean forecast / observed 0.20; BSS 0.154
    against 0.362 without the date). Log loss agrees (0.124 against 0.086).
- **Rule.**
  - MET-8 asks for a strictly proper rule or a ranking metric.
  - MET-11 `context` covers a source with no metric when the task makes one obvious. Here the field's operational
    verification makes probability scoring obvious.
  - MET-10's ceiling and diversity factors also point to the proper rule.
- **Precedent.** seismic_bumps kept ROC AUC (Andrej, 2026-11-20), but against average precision, ruled out because its
  floor moves with the event rate. Log loss has no such floor, so that reason does not carry over.
- **Remedy (the curator's call).**
  - (a) Declare `log_loss` with origin `context`, with the reason above.
  - (b) Keep ROC AUC, and write in the reason that operational verification scores probabilities and that ROC AUC
    leaves calibration under the cycle's base-rate shift unscored.

**6. The date as an input costs the honest model and invites extrapolation (P7, CLEAN-2; timing is fine)**

- **Problem.** `obs_end` is a feature. A forecaster holds the date, so it passes the timing test. But the test date
  always lies outside the training range, and the solar cycle is not monotone.
- **Measured.**
  - ROC AUC without the date: +0.010 on the 2014-03 window (builder), +0.012 there and +0.003 on average (task gamer).
  - BSS without the date: higher on all 5 windows, by up to 0.21 (2013-09; domain practitioner).
- **Remedy.**
  - (a) Keep `obs_end` as the time column only, if the framework allows it.
  - (b) Otherwise keep it, with a note giving the measured cost.
  - This becomes material only if point 5 moves to a proper score.

**7. Notes that do not match the code or the data (writing.md; verifier "notes match code" fails)**

- `n_missing_steps` is shipped but named in no bullet and not in `known` (claim and column auditors; AUC 0.509).
- History note:
  - March 2016 had 6.1 regions a day against 6.6 to 8.6 before, not "as many".
  - 2016Q4 had 3 regions, not 8 to 40.
  - "120 to 190 before" holds only from 2011Q4 on (45 to 73 in 2010 to 2011Q1).
  - The cut still stands on the holes of months.
- `splits_comment`: partition 5 is "mostly the thin release" only by calendar span. By rows it is 28%, and by flaring
  regions 3 of 23.
- Add the SEL-15 sentence: the SHARP keywords are physical quantities (flux, current, helicity, force) integrated over
  the region, not image shape descriptors (the counter-case is magic_gamma_telescope). Name the SEL-12 evidence: the
  24 last values are within 0.005 of the 120 statistics, and no time-series model was run.
- Optional, from the column auditor: the flare counts use the catalogue's reworked flare-to-region assignment, a mild
  later read of the same kind as point 1.
- **Remedy.** Fix the text. No code change except an optional drop of `n_missing_steps`.

Sources: the panel reports (task-gamer, claim-auditor, column-auditor, split-auditor, domain-practitioner,
blind-reviewer, precedent-checker) and the builder's report; `dataset.py` read, not edited.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate rebuttal: `swan_sf_solar_flare` (2026-11-27)**

The critic and I agree on the verdict: ship after changes, with no exclusion. Of the critic's seven points, I concede
five as written and part of a sixth. Two disputes remain, both about order and weighing, not validity:

- whether the NRT measurement gates the sign-off (point 1);
- which metric (point 5).

**1. Definitive-series leak: I concede the mechanism, and dispute that the measurement gates the sign-off**

- **Conceded.**
  - The note's box-flux mechanism is wrong. It should say retrospective HARP identity (later merges) and final
    calibration.
  - The reason "NRT is not in the release" no longer holds as a reason. JSOC has archived NRT SHARPs since
    2012-09-14.
  - Both fixes go into the note and into `fit_reason`, and the note should name the NRT archive.
- **Disputed: the measurement as a condition.** LEAK-10's later-pull clause decides between blanking a column, dropping
  it and keeping it with a note. Here neither blanking nor dropping exists: the SHARP parameters are the task.
  - Even the critic keeps the dataset whatever the measurement shows ("keep the dataset with the measured gap in the
    note").
  - The measurement can change the size written in the note. It cannot change the definition or the verdict.
  - The ladder (repair > fix > note > exclude) is therefore already at "note". The only alternative is a rebuild from
    NRT, which would be another dataset.
- **What follows.** The NRT measurement is worth doing as a follow-up. It should not hold the sign-off. Two facts
  from the panel support that:
  - The direction is not one-way: NRT lowers TSS near the maximum and raises it at the minimum (arXiv 2512.13417).
  - The sberbank, perth and mortgage measurements decided whether a droppable column stays. This one cannot decide
    that.

**2. Protocol line: conceded. I dispute the optional drop of `xr_max_12h`**

- **Conceded.** Add the LEAK-9 line, with the measured size (0.963 → 0.998), to `curation_comments` and
  `splits_comment`. This needs no decision, as on seismic_bumps.
- **Disputed: dropping `xr_max_12h`.**
  - LEAK-9 fixes an evaluation leak "in the scoring ... or by a protocol line ..., not in the data".
  - The column is a real-time input at t. The column auditor found no class-linked trace at the last step.
  - Its honest cost is 0 (0.9665 without, 0.9659 with). That makes dropping it costless, not required.
  - Dropping it closes E1 but leaves E2 and E3 open. A protocol line is still needed, and once it is in place it
    covers E1 too.
- **What follows.** Keep the column. This matches loan_default_prediction_imperial_college ("a drop would not close
  the channel").

**3. Refit cadence and events per window: I concede (b), and (a) is a cheap check I do not oppose**

- **(b), event counts per window: conceded.** Add the M/X event counts per window (25, 39, 61, 40, 83) to
  `splits_comment`.
- **(a), the monthly refit check.**
  - seismic_bumps is a precedent for the curator asking for this check. The check is cheap.
  - Evidence so far points the same way as on seismic: shorter recent training histories score worse (task gamer:
    0.9633 for the last 2 years and 0.9544 for the last year, against 0.9659).
  - The six-month length itself rests on scorability: shorter windows leave the newest one with 2 regions and 6
    flares (TP-9, SPLIT-14). A refit result would not change that.
- **What follows.** Run (a) if the curator asks, and sign off six months otherwise.

**4. Not Trivial: conceded on the wording and the tuned run**

- **Conceded.**
  - Reword the note to "clearly ahead on 3 of 5, tied on 2015-09; an unregularised LightGBM behind on 2 of 4".
  - Make the step-2 call on tuned results with `--feature auto`, as on sepsis.
- **What I keep from my opening.**
  - Step 1 does not land on "matches". The clear leads on 2015-03, 2014-03 and 2013-09 are 0.005 to 0.028, against a
    seed SD of 0.0007.
  - Within flaring regions, LightGBM is ahead on 3 of 5 windows.
  - The blind reviewer's AP flip (0.564 against 0.434) is on one fold of their own split, not the shipped windows.

**5. Metric: disputed. This is a MET-10 weighing call, not a MET-11 `context` Must**

- **What MET-11 `context` needs.** The task must make the metric obvious. Here it does not make one metric obvious.
  - The source's authors report TSS and HSS2 (Ahmadzadeh et al. 2021).
  - The operational comparisons the critic cites report BSS, ApSS, ROC and TSS side by side (Barnes et al. 2016;
    Leka et al. 2019).
  - A field that reports four scores has not fixed one. MET-5 and MET-6 send a source with no unique metric to the
    fallback, and MET-8 names `roc_auc` as that fallback for binary tasks.
- **The BSS evidence.** The calibration failure it shows comes mostly from the date input. In 2013-09, BSS is 0.154
  with the date against 0.362 without. Point 6 fixes that cause directly.
- **Conceded.**
  - ROC AUC is near its ceiling, and the critic is right that seismic_bumps ruled out average precision, not log
    loss. MET-10's ceiling and diversity factors lean to `log_loss`.
  - Under MET-10 (Weigh), that is a factor, not a decision. Both options ship.
- **What follows.** My preference is (b): keep ROC AUC, and write the operational-verification sentence into the
  reason. If the curator weighs diversity higher, (a) is defensible.

**6. Date as an input: conceded**

- Option (a) is best if the framework allows it: keep `obs_end` as the time column only, as seismic_bumps does with
  its order column.
- Otherwise (b): keep it, with a note giving the measured cost (+0.010 to +0.012 ROC AUC on 2014-03, BSS up to 0.21).

**7. Notes against code and data: conceded in full**

- Name `n_missing_steps`.
- Correct the history counts: 6.1 regions a day; 2016Q4 had 3 regions; 45 to 73 regions a quarter in 2010 to 2011Q1.
- Say "by calendar span" for partition 5.
- Add the SEL-15 sentence and the last-state fact.
- Optionally, note the reworked flare-to-region assignment.

All of these are text fixes, with no re-run of prepare.

**Where we stand**

- **Agreed.** Ship after changes:
  - the LEAK-9 protocol line;
  - the mechanism correction and the NRT archive named;
  - event counts in `splits_comment`;
  - the TP-4 rewording;
  - the date out of the inputs, or a note on its cost;
  - the writing fixes.
- **For the curator:**
  - whether the NRT measurement is a follow-up (my position) or a gate (the critic's);
  - ROC AUC (my position) against `log_loss`;
  - whether to run the refit check;
  - the tuned step-2 call.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal: `swan_sf_solar_flare` (2026-11-27)**

We agree on most points. Neither side asks to exclude the dataset. Both sides want the LEAK-9 protocol line, the
corrected definitive-series mechanism, the event counts per window, the text fixes, and tuned methods before the
TP-4 step-2 call. One real dispute remains: whether the definitive-series note may stand without a measurement. Two
smaller points are the curator's call: the metric and dropping `xr_max_12h`.

| Advocate's point | Answer | Why |
|---|---|---|
| 1. Task real, label and history columns past-only | **concede** | 216,180 of 216,180 labels match; the label flare is never in the window's counts (0 of 1,424). I raised no point against it. |
| 2. Exploit is an evaluation leak: protocol line, keep the data | **concede**, one narrowing | The protocol line is the fix I asked for (LEAK-9; seismic_bumps, loan_default). I never asked to drop the flare counts. The advocate's reason against a drop ("costs honest signal the forecaster has") does not cover `xr_max_12h`. Dropping it costs nothing (0.9665 without, 0.9659 with) and closes E1, the one channel that needs no region linking: any row at t+12 h works. That stays an option for the curator, not a requirement. |
| 3. Split right; refit cadence is a sign-off, not a defect | **concede it is no defect**; the measurement still stands as a recommendation | The gap, the windows, the history cut and the new-region test rows all hold. My point was the evidence behind the sign-off: on seismic_bumps the curator settled the cadence only after a refit measurement (precedent issue D). Without it, expect the same question. Event counts go into `splits_comment`, as we both ask. |
| 4. Definitive SHARPs: declared stand-in; measurement a follow-up | **dispute** the follow-up part; concede the rest | See below. |
| 5. Not Trivial; tuned run after the build | **concede the remedy**, dispute one argument | We agree on the 3-of-5 rewording and on a tuned re-run before the step-2 call. The advocate cites BSS "separating the methods" as support. The same table (domain practitioner) has the one-parameter logistic beating the shipped LightGBM by BSS on 3 of 5 windows (e.g. 2014-09: 0.408 against 0.293). On the probability score the methods are not ahead. That makes the tuned run necessary before the curator weighs step 2, not optional. |
| 6. Scope: source's own summary, physical quantities | **concede** | SEL-15 sentence plus the last-state fact in the notes; a time-series baseline is optional. |
| 7a. Date as a feature | **agree** | The same remedy as mine: the time column only if the framework allows it, otherwise a note with the cost. |
| 7b. Metric: ROC AUC follows seismic_bumps, the curator's call | **agree it is the curator's call**; dispute the precedent | seismic_bumps kept ROC AUC against **average precision**, ruled out because AP's floor moves with the event rate (Andrej, 2026-11-20). `log_loss` was not the alternative there, and that reason does not apply to it. The precedent does not settle this case. Both sides' evidence goes to the curator: the ceiling (0.003 to 0.02 AUC spread) and the operational practice of verifying probabilities (BSS spread 0.03 to 0.21) against MET-8's binary default. |
| 7c. Writing fixes | **concede** | The same list as my point 7, plus the limb cut and the zero-totals sentence, which I accept. |

**The dispute: may the definitive-series note stand unmeasured? (LEAK-10 Must, later-pull clause)**

The advocate's reasons, answered:

- **"Not a later pull but a reprocessing (`Revised Later`)."**
  - The precedent checker notes that `Read Later` and `Revised Later` trigger the same LEAK-10 as-of check.
  - The values a forecaster read at t (NRT) differ from the ones shipped. One named difference is the region's
    identity, fixed only after later merges.
  - Under LEAK-10, a kept later read needs its traceable part to show no gain.
- **"The direction is not one-way."**
  - arXiv 2512.13417 compares NRT-trained with definitive-trained models. It does not measure what our scores lose
    when the test inputs are the forecaster's own.
  - A sign that is not known is a reason to measure, not a reason to skip.
- **"Like perth's as-of-the-scrape stand-in."**
  - perth was kept **after** a measurement (RMSE 0.1623 against 0.1622), and so was mortgage.
  - The one case kept unmeasured, sberbank (Andrej, 2026-11-11), had nothing to trace.
  - The fact that sets this case apart cuts against the advocate: a trace exists (NRT from 2012-09-14), and both
    briefs now say so.
- **"No task without the SHARPs; the measurement changes no row now."** True. I do not ask to drop them or to rebuild.
  I ask only that the kept-leak note rest on a number, scored on NRT inputs for 1 or 2 test windows, before the
  curator signs it off.

**Fallback if the curator defers the measurement.** The note says, in so many words:

- the gap to operational inputs is unmeasured;
- the NRT archive covering the test windows exists;
- the measurement was deferred by the curator's decision.

The note then no longer says "the near-real-time series is not in the release" as the reason. The curator decides
between measuring now and deferring with that wording. I hold that the rule asks for the first.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

**Mediator: swan_sf_solar_flare (second round, 2026-12-12)**

**Recommendation: ship after text changes.** Every past decision stands, and no issue goes to the curator. The one
disagreement left, issue 1, is settled by the near-real-time-trained run. A forecaster who trains and tests on
near-real-time (NRT) inputs gets a fitted model that is no worse than one trained and tested on the definitive series:
LightGBM log loss is 4% better on NRT. The definitive series flatters only the raw helicity baseline, by 18%. The gap
the devil's advocate measured was a train/test mismatch (train on definitive, test on NRT), not read-later optimism.

**1. Facts settled by experiment**

**1a. The NRT-trained comparison (issue 1, LEAK-10 later-pull clause)**

**Set-up.** I fetched JSOC keywords for 2012-09-13 to 2014-08-31 (`hmi.sharp_cea_720s_nrt` and
`hmi.sharp_cea_720s`, 1,434 day files). They sit next to the first round's 2014-09 rebuild. The 18 SHARP keyword parameters (x 5 statistics) are rebuilt two ways through one
pipeline: from NRT, with each region matched to its definitive HARP by the nearest flux-weighted centre at the same
T_REC (as the earlier rebuild did), and from JSOC's definitive series as the control. The control's `TOTUSJH_last`
matches the shipped value on 99.0% of rows. The six Lorentz-force parameters, the flare history, `xr_max_12h`,
`HC_ANGLE_last`, `n_missing_steps` and the date stay as shipped. Rows: those with at least 48 of 60 steps in both
rebuilds.

The test side is the same as the devil's advocate's: 2014-09-01 to 2015-03-01, 32,749 rows, 786 positives. The shipped
quarter, 2014-09 to 2014-11, is a subset of it: 14,026 rows, 331 positives. Every arm uses the same rows. Models:

- LightGBM tuned as in the 12-09 tuned runs: 24 random configurations, early stopping on the training side's last
  months, then a refit with 3 seeds.
- Logistic regression on signed-log inputs, with C chosen on the same validation months.
- The fitted helicity: a logistic on the signed log of `TOTUSJH_last`.

**A fact the run turned up first.** Before 2014 the NRT keywords are a different product. Per quarter, from 2012Q3 to
2013Q4, the median NRT/definitive ratio of `TOTUSJH_last` is 0.002 to 0.28, 20% to 40% of NRT values are 0 (shipped: 0%),
and `R_VALUE` is missing. From 2014Q1 on, the ratio is a steady 1.19 to 1.22 (10th to 90th percentile 1.06 to 1.52),
the same relation as on the test window. So a consistent NRT training side exists only from 2014-01: 37,945
rows and 821 positives, training on January to August 2014 with the last two months as validation. I also ran the
2012-09 start the critic and the devil's advocate proposed; its NRT side mixes the two products.

**Main result, consistent-NRT era (training 2014-01 to 2014-08), log loss (ROC AUC):**

| Model | Trained and tested on: definitive rebuild | NRT | NRT minus definitive | Trained definitive, tested NRT (the earlier set-up) |
|---|---|---|---|---|
| LightGBM tuned, six months | 0.0747 (0.968) | **0.0716** (0.967) | **-0.0031 (-4%)** | 0.0730 |
| LightGBM tuned, shipped quarter | 0.0550 (0.981) | 0.0529 (0.979) | -0.0021 (-4%) | 0.0522 |
| Fitted helicity, six months | 0.0512 (0.982) | 0.0603 (0.957) | **+0.0091 (+18%)** | 0.0599 |
| Fitted helicity, shipped quarter | 0.0419 (0.987) | 0.0436 (0.987) | +0.0017 (+4%) | 0.0443 |
| Logistic tuned, six months | 0.0633 | 0.0924 | unstable (C chosen on 55 validation positives) | 0.199 |
| Logistic tuned, shipped quarter | 0.0500 | 0.0456 | -0.0044 | 0.254 |
| Dummy | 0.1134 | 0.1134 | 0 | |

LightGBM seeds: definitive 0.0749 / 0.0758 / 0.0751; NRT 0.0725 / 0.0721 / 0.0708. All three NRT seeds beat all three
definitive seeds.

**Brief's set-up, training from 2012-09-15 (the NRT side before 2014 is the other product):**

| Model, six months | Definitive rebuild | NRT | Shipped values, same rows | Trained definitive, tested NRT |
|---|---|---|---|---|
| LightGBM tuned | 0.0652 | **0.0639** | 0.0630 | 0.0667 (+2.3%, as the DA found) |
| Fitted helicity | 0.0492 | 0.0977 (broken by the pre-2014 zeros) | 0.0492 | 0.0598 |
| Logistic tuned | 0.0496 | 0.0560 | 0.0498 | 0.188 (x3.8, as the DA found) |

Reference: shipped inputs with the full history from 2010 give LightGBM 0.0544, logistic 0.0503 and helicity 0.0489 on
the same rows.

**What it shows.**

- A fitted model gains nothing from the definitive series when it is trained the way a forecaster would train it. On
  NRT it is 4% better in the consistent era, and 2% better even with the mixed 2012-13 NRT side. The
  6.5% to 11% gap the devil's advocate measured came from training on one series and testing on another that runs
  about 20% higher: the level shift that log loss scores. The two runs reproduce that gap (+2.3%, the logistic
  collapsing x3.8), and it goes away once training and testing share a series. The advocate's point (a) holds.
- The definitive series flatters the no-fit helicity baseline: +18% log loss when it is refitted on NRT (ROC AUC 0.982
  to 0.957), +4% on the shipped quarter. This is the TP-4 reference, so the flattery favours shipping: the baseline
  the methods must beat is easier in operation than in the task.
- Limits:
  - One test window.
  - The consistent NRT training side is 8 months long. That is why every fitted model there trails the helicity,
    whatever the inputs; it is the same in the shipped arm (LightGBM 0.0694, logistic 0.0730).
  - The six Lorentz-force parameters stay definitive.
  - 9.8% of test rows have no NRT coverage and are left out.
- Rule: LEAK-10's later-pull clause keeps a late value with a note "only when the part that can be traced shows none"
  of a gain. Traced in the declared metric with the forecaster's own training, it shows none for a fitted model. Keep
  (A) holds, with the note restated.

**1b. GOES 0.7 scaling of the label threshold (domain practitioner's note)**

- The addenda's minute GOES flux (dated June 2019) matches the catalogue's class
  strings at the flare peak. Median ratio 1.02 (10th to 90th percentile 1.00 to 1.06) on 8,024 C/M/X flares
  2010-05 to 2016-02; the same in every year and class.
- NCEI's reprocessed, unscaled GOES-15 science flux (`xrsf-l2-avg1m_science`, v2-2-1, 22 to 26 October 2014) is 1.413
  times the addenda flux (5th to 95th percentile 1.398 to 1.433; 7,140 minutes above C1). 1/0.7 = 1.429.
- So the release's classes carry the 0.7 scaling, and its M1.0 is about 1.4e-5 W/m^2 true flux (about M1.4 today).
  The practitioner's +34% positives under the unscaled threshold, with the model order unchanged, stands as a note
  (USE-5: the source's own schema). This is a text fix, not an issue.

**2. Past decisions**

| Decision | Ruling | One line |
|---|---|---|
| 1. Keep the definitive SHARP series with a measured note | **stands** | The NRT-trained run (1a): fitted LightGBM -4% log loss on NRT against definitive, so no gain to trace; the helicity is the one flattered (+18%). The note's ROC AUC evidence is restated in log loss (text fix). The precedent checker's departure from melbourne/zillow now has the fact that sets it apart: the as-deployed value was swapped in and measured, not just removed. Blanking would remove the task, and option C (test on NRT, train definitive) is the mismatch that costs +2% to x3.8. |
| 2. Tuned runs before the call | **stands** | The devil's advocate reproduced the ten-window tuned numbers exactly. |
| 3. Log loss | **stands** | Method order survives an oracle intercept (DA) and the full-disk unit (practitioner); the blind reviewer asks for the same change. |
| 5. Keep `xr_max_12h` | **stands** (on firmer ground) | The recorded premise is false: the critic's split shows the counts leak at whole-Sun level without linking (0.0266) and the later flux leaks through other rows even with the own column dropped (0.0392), so dropping it never closed a channel. Text fix. |
| 6. Tabular stays in scope (CNN) | **stands** (stronger) | Tuned logistic on the same 120 statistics beats the CNN on 4 of 5 windows (DA). |
| 7. Ship over the helicity | **stands** | Region bootstrap: pooled -8.5% (95% CI -13.9% to -3.8%). The critic's condition (reopen if NRT-trained models fall behind the helicity) did not occur: on NRT the helicity loses 18% and LightGBM gains 4%. The "order flips" sentence is still wrong as worded (text fix). |
| H. Ten quarters, 24 h gap | **stands** | Split auditor: gap 24.2 to 24.4 h, floor 50.3%, newest quarter complete. Per-window CIs are wide, pooled ones are not. |
| Split checked (`L-ORDER.windows`) | **stands** | Same leaf on a fresh walk. A read-later-free training side moves log loss -0.0029 to +0.0006. |
| Choices no issue argued (rows, columns, target, prediction point, history cut, date as input, `C_flares_12h` warning) | **stand** | Label = NOAA-assigned M/X count on 309,907 of 309,907 rows (DA); the claim audit holds. |
| LEAK-9 protocol line | **stands**, size restated | See 3. |
| Verdict ship | **stands** | |

No decision falls. None is reopened: on issue 1 both sides made the keep conditional only on the run (critic's
rebuttal: "whether B is optional or the condition for the keep"), and the run supports the keep.

**3. Overlooked problems and new findings**

| Finding | Source | Ruling | Rule |
|---|---|---|---|
| Later test rows give the label: linking a region's later rows takes log loss from 0.0595 to 0.0149; without linking, whole-Sun later counts and flux give 0.0253; reaches 78% of all positives (34% to 89% per window) | task gamer (exploits 1 to 3), critic | Known LEAK-9 channel whose measured size differs (first measured in log loss on the shipped splits). **Change now without a decision:** keep the frame and splits; restate the protocol line in log loss with both channels and the 78% share; say that the region key can be rebuilt from shipped columns (96.7% next-hour link) and that `probe later-rows` shows 0 flags only because `harp` is dropped. Both sides agree; mortgage, rain_in_australia and loan_default precedents: the size never changes the remedy. | LEAK-9 |
| Exploit 4: later magnetic changes and track-end flags, 0.0611 to 0.0603 | task gamer | Not an issue (about 4x the noise floor, unusable by a deployed model; covered by the same protocol line). | LEAK-9 |
| Issue 5's premise ("the one channel that needs no linking") | critic, both sides agree | Text fix to the issue's background and the protocol bullet; the decision stands. | LEAK-9 |
| Issue 7's NRT sentence | DA, critic, advocate | Text fix: replace "the order flips" with the log-loss facts in 1a. | TP-4 |
| GOES 0.7 scaling of the threshold | domain practitioner; verified in 1b | Change now: one note in the target bullet. No relabel. | USE-5 |
| A 4-feature logistic (helicity plus C/M/X counts) gets 69% of the tuned gain | DA | Not an issue (information for TP-4 step 2; a fitted model, not a rule). One clause in the helicity note at most. | TP-4 |
| `n_missing_steps` recording drift (5-9% to 12-16% from 2014; eclipse seasons; AUC 0.509) | claim auditor, DA | Change now: one sentence. | CLEAN |
| Known-region share of test rows 0.8% to 5.0% (M/X rows 0% in seven windows) | split auditor | Change now: one clause in `splits_comment`, and say that pooled scores separate the methods. | SPLIT-13, SPLIT-16 |
| `collection_period` May 2010 - Aug 2018 against the shipped Feb 2016 | claim auditor | Not an issue: records.md says the field gives the release. | - |
| M/X rate rises with disk angle | DA (untested) | Not an issue (plausibly physical; no option offered). | - |
| `xr_max_12h` is full-disk; coverage ends 2016-02 | blind reviewer | Already in the definition. | - |

**4. Issues for the writer**

None. Issue 1 does not meet the bar after the run: the evidence the critic said was missing now exists in the declared
metric, and it supports the decision. A second curator could still prefer to see a second window. But the only
remedies (blank, or test on NRT) either retire the task or create the mismatch measured above, so neither is an option
a curator could reasonably take on this evidence.

**5. Text fixes**

1. LEAK-10 note in the definition, `fit_reason` and issue 1's record text: replace "+0.002 ROC AUC, within the rebuild's
   error; single parameter +0.025" with the log-loss facts from 1a:
   - Trained and tested on NRT (2014-01 to 2014-08 training, 2014-09 six-month test), tuned LightGBM is 0.0716
     against 0.0747 on the definitive rebuild (-4%).
   - The fitted helicity is 0.0603 against 0.0512 (+18%).
   - Training on definitive and testing on NRT costs a fitted model through the 20% level shift (+2.3% LightGBM, x3.8
     logistic).
   - NRT keywords before 2014 are a different product, so the as-deployed series cannot cover the training years
     before 2014.
   - Limits: one window, 8 months of training, Lorentz-force parameters definitive.
2. Helicity note and issue 7 (option C's con): drop "on near-real-time inputs the ROC AUC order flips: LightGBM 0.967,
   the raw helicity 0.957". Say instead that the definitive series flatters the helicity baseline (+18% log loss on
   NRT) and not a fitted model.
3. LEAK-9 protocol bullet:
   - Give the sizes in log loss: 0.0595 to 0.0149 by region linking, 0.0253 without linking, 78% of positives (34% to
     89% per window).
   - Say that both the flare counts and the flux leak at whole-disk level.
   - Say that the region key can be rebuilt from shipped columns, so `probe later-rows`' 0 flags are not "no channel".
   - Remove the old 0.963 to 0.998 ROC AUC figures.
4. Issue 5 background and option B: drop "the one later-row channel that needs no region linking" and "closes the
   channel".
5. Target bullet: the M1.0 threshold is on the release's 0.7-scaled GOES classes, about M1.4 on today's scale (verified:
   addenda flux / class 1.02; NCEI unscaled / addenda 1.41).
6. `n_missing_steps`: one sentence on the 2014 rise and the eclipse seasons, not tied to the label (AUC 0.509).
7. `splits_comment`: the known-region share (0.8% to 5.0% of test rows; M/X rows 0% in seven windows), and that pooled
   scores, not per-window ones, separate the methods.
8. Small figures:
   - "1.9% of them" becomes 2.0%.
   - "totals of 0 and missing means (0.6%)" becomes "totals 0 on 0.6%, means missing on 0.3%".
   - Dataverse version 1.2.
   - The 12-09 CC line's "1.6% to 4.2%" is the five-window figure (ten windows: 1.0% to 4.2%).
   - The prediction point is the end of the last 12-minute bin; 84 of 6,083 positives (1.4%) have a label flare
     already started then, scored as operational forecasts score them.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

**Devil's advocate: swan_sf_solar_flare (second round, 2026-12-12)**

**Verdict.** The ship verdict stands. One decision is weakened: issue 1 (keep the definitive SHARP series). It was
measured by ROC AUC, but the metric became log loss the same day. By log loss the near-real-time (NRT) gap is no
longer at the noise level, and the record's "on NRT inputs the helicity loses more than a fitted model" is reversed.
That sentence also supports issue 7. Issue 7 itself stands on the shipped data: a region bootstrap keeps the tuned
logistic regression's lead. Every other decision stands. No new validity problem turned up.

**Part 1: overlooked problems**

**Confirmed**

**1. Issue 1's measurement and issue 7's supporting claim rest on ROC AUC. By log loss (the shipped metric) the NRT
gap is real, and the method order on NRT inputs reverses.** (validity/fit, LEAK-10 later-pull clause; EV-1)

- Test: the first-round mediator's own rebuild, rerun with log loss added. Same set-up: the 2014-09 six-month
  window, models trained on the shipped (definitive) training side, only the test inputs change. Rows with at least
  48 of 60 NRT steps: 32,749 rows, 786 positives.

| Model | Definitive, shipped | Definitive, JSOC rebuild (control) | NRT | NRT minus control |
|---|---|---|---|---|
| LightGBM (the mediator's, 3 seeds): log loss | 0.0630 | 0.0657 | 0.0700 | +0.0043 (+6.5%) |
| LightGBM: ROC AUC (as recorded) | 0.969 | 0.973 | 0.967 | -0.005 |
| `TOTUSJH_last`, logistic on its log: log loss | 0.0489 | 0.0489 | 0.0601 | +0.0112 (+23%) |
| Logistic, all features (C 0.1, signed log): log loss | 0.0504 | 0.0575 | 0.198 | x3.4 |

- What it shows. By ROC AUC the model loses 0.002 to 0.005, which the record calls within the rebuild's error. By log
  loss LightGBM loses 6.5% against the control and 11% against the shipped inputs. That is the same size as the gain
  that decided issue 7 (7% to 18%).
- On NRT inputs the fitted helicity (0.0601) beats LightGBM (0.0700) by log loss. An all-feature logistic regression
  collapses (0.198), because NRT values run about 20% higher and its signed-log inputs extrapolate. So the record's
  sentence "On near-real-time inputs the ROC AUC order flips: LightGBM 0.967, the raw helicity 0.957" (definition
  helicity note; issue 7, Effect on the task) holds only for ROC AUC.
- Limits:
  - The rebuild control is poor for the logistic regression (0.0504 against 0.0575), so its NRT number includes some
    rebuild error.
  - One window only.
  - Every model is trained on definitive data, so this measures a train-on-definitive, test-on-NRT shift. It does not
    measure the optimism of a task that trains on NRT too: the NRT archive starts 2012-09-14, so a test window from
    2014-09 could train on NRT.
- Effect on the task: the shipped scores do not change. The fit gap that `fit = approximate` covers is larger than the
  note says, and the "helicity is flattered" argument used for issue 7 does not hold by the metric the task uses.
- Options:
  - **A. Text fix.** Restate the NRT measurement by log loss in the "Potential leak, kept on purpose" bullet. Drop or
    qualify the "order flips" sentence in the helicity note and in issue 7.
    - Pro: honest at no cost.
    - Con: one window, a shift measurement only.
  - **B. A as well, then measure the NRT-trained case.** Train on NRT from 2012-09-14 and score the 2014-09 window on
    NRT inputs, against the same model trained and tested on definitive inputs.
    - Pro: separates the read-later optimism from the series shift; this is the number LEAK-10's clause asks for.
    - Con: about two years of JSOC exports (about 1.4 GB at the mediator's rate of 174 MB per half-year) and a few
      hours of jobs.
  - **C. Rebuild the test inputs from NRT** (issue 1's old option C).
    - Pro: as before, it mirrors operations.
    - Con: the cons recorded there, plus the log-loss collapse above unless training is on NRT too.
- Recommendation: A now. B if the curator wants LEAK-10 settled on a number in the declared metric.
- Reflection: evidence missing because of the order of decisions. Issues 1 and 3 were decided the same day (12-09).
  Issue 1's evidence was never re-measured under the metric issue 3 adopted, and issue 7 carried a ROC AUC fact into
  a log-loss decision. A rule that would have caught it: "when the declared metric changes, re-measure every number a
  decision rests on in the new metric, or date it as measured in the old one" (verification.md would be the place).

**2. The 126 other features add little over the helicity plus the flare history.** This is information for TP-4 step
2, not a defect.

- Test: a 4-feature logistic regression (log `TOTUSJH_last` and the C, M and X flare counts), fitted on each training
  side, on the ten quarterly windows. Mean log loss:

| Model | Mean log loss over the 10 windows |
|---|---|
| Helicity alone | 0.0586 |
| 4-feature logistic | 0.0552 |
| Tuned logistic, all features | 0.0536 |

- The 4-feature model reaches 69% of the tuned model's gain over the helicity.
- It beats the tuned logistic on 2014-09 (0.0435 against 0.0449) and 2013-12 (0.0882 against 0.0886), ties on 2013-09
  and 2014-12, and trails on the other six.
- It is fitted, so it is not a TP-4 "rule not fitted on the data". The result does not reopen issue 7, but the
  curator weighing step 2 should know that most of the gain is persistence (recent flares) plus helicity.
- Reflection: a question nobody asked. TP-4 step 1 compared only one feature.

**Looked at and found sound**

- Label ascertainment, NOAA number against location. I rebuilt both labels for all 309,907 instances from the 4,098
  per-HARP series in `SWAN.tar.gz`. The shipped label equals the NOAA-assigned M/X count in (e, e+24 h] on 309,907 of
  309,907 rows. Location-based assignment disagrees on 156 rows (59 No with a location M/X, 97 Yes without one),
  0.05%. 66 HARPs have flares only by location, and none of their 6,641 instances has a location M/X. The 37%
  unmatched-flare gap cited from arXiv 2512.13417 does not show up as missed labels here.
- One flare labelling several regions: 1 of 418 labelling M/X flares labels two HARPs (48 rows), never at the same
  time. No double counting.
- Check info, `n_missing_steps` rate shift (r5f0, 8% to 18%). The share of rows with a missing step peaks in March
  (16%) and September (17%) against 6% to 10% in the other months: SDO's eclipse seasons, a recording pattern. Yes
  rate 2.3% with a missing step against 1.9% without; AUC 0.51. Harmless.
- Check info, `B_flares_12h` rate shift (r0f0). The quarterly share of rows with a B flare follows the X-ray
  background inversely (correlation -0.78 with log median `xr_max_12h`; 0.3% in 2014Q4 at the maximum, 9.9% in
  2016Q1). B flares hide under a high background, so this is a detection effect of the solar cycle, a real shift the
  windows test. The `M_flares_12h` shift follows the cycle the same way.
- Check warning, `C_flares_12h = 0`: persistence, known at the prediction point; the definition's note holds.
- `collection_period: May 2010 - Aug 2018` against data ending in February 2016: records.md says the field is "the
  release the record uses ... a definition that keeps only some years does not change it". Correct as it is.
- The task probe sampled 5 of 10 splits: the tuned baselines behind issues 2 and 7 ran on all ten (reproduced exactly
  below).
- Later-rows probe skipped (`harp` dropped): the first task gamer measured the channel (0.963 to 0.998), and the
  LEAK-9 protocol line covers it, as in the 11-30 sweep cases.
- The date as an input: `Temporal(time_of="prediction")` makes the prediction time a model input by design, and the
  forecaster holds the date (the actor test). The cost is in a note.
- Open question, not tested: the M/X rate rises with the angle from the disk centre (1.6% under 30 degrees, 2.8% at
  45 to 60, 3.5% at 60 to 71). Plausibly physical (large regions live long and are seen across the disk), possibly
  the source's selection of instances. For the mediator, if anyone cares.

**Part 2: the decisions**

| Decision (Andrej, 2026-12-09 unless noted) | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|
| 1. Keep the definitive SHARP series, with the measured note | The gain was measured by ROC AUC; by log loss it is not noise | Mediator rebuild with log loss | ROC AUC -0.002 / -0.005 against LightGBM log loss +11% / +6.5%; helicity +23% | **weakened** | LEAK-10 later-pull clause |
| 2. Tuned runs before the call | none of weight | reproduced the 10-window tuned numbers | helicity 0.02667 ... 0.09209 and logistic 0.02409 ... 0.08349: identical | stands | TP-4, EV-1 |
| 7. Ship over the helicity | 8 of 10 windows could be noise: few regions per window | region (HARP) bootstrap, 2,000 reps; leave one flaring region out; oracle intercept | pooled relative gain -8.5%, 95% CI -13.9% to -3.8%, P(better) 1.00; per window P 0.31 to 0.995; dropping one flaring region flips a window's sign only on 2014-09 (already a tie, -0.0005); the lead survives an oracle intercept on the eight windows it held by more than 0.001 | stands (but see finding 1 on its NRT sentence) | TP-4 step 2 |
| 3. Log loss | Under the cycle's rate shift log loss partly scores a guess of the window's rate | oracle intercept per window | oracle shifts up to 0.8 logit (2013-09, both models under-forecast the peak); the method order is the same after it | stands | MET-8, MET-10 |
| 6. Tabular stays in scope (CNN within 0.0001) | CNN ahead on 4 of 5 | tuned logistic on the same 120 statistics | logistic beats the CNN on 4 of 5 windows (0.0381/0.0386, 0.0358/0.0404, 0.0550/0.0561, 0.0901/0.1005; CNN ahead by 0.0002 on 2014-09) | stands, stronger | SEL-12 |
| 5. Keep `xr_max_12h` | closes a no-linking channel at no cost | none new (the first round's numbers stand) | honest 0.9659 against 0.9665 | stands | LEAK-9 |
| H. Ten quarterly windows, gap 24 h | windows rest on few regions | positive-row concentration | top region holds 66% / 45% / 39% / 47% / 27% / 47% / 32% / 21% / 25% / 22% of positive rows (newest first); the newest window is 2 regions; per-window bootstrap CIs cross 0 on 7 of 10 | stands (as recorded: few regions; scores per window are noisy, pooled ones are not) | SPLIT-12, SPLIT-14 |
| Split checked, leaf L-ORDER.windows | source partitions first (source-task rule) | partitions are region-balanced, overlap 10 to 11 days, P5 runs past the cut | as recorded | stands | SPLIT-19 |
| History cut 2016-03-01 | drops the cycle's minimum (the hardest regime) | first round's counts (holes of months, 3 flaring regions in 30 months) | as recorded | stands | PROV-13, SPLIT-14 |
| Target M/X against the rest, latency 0 | ascertainment by NOAA number | the ascertainment check above | label = NOAA counts on 309,907 of 309,907 rows | stands | USE-5 |
| Columns kept/dropped, date as feature | — | framework `time_of` | as recorded | stands | CLEAN-2 |
| Accepted `C_flares_12h` warning | — | — | — | stands | LEAK-39 |
| Verdict ship | — | — | — | stands | — |

**Issue 1, weakened**

- The case: the clause keeps a later read with a note "only when the part that can be traced shows none" of a gain.
  The trace was read by ROC AUC, a metric the task no longer uses.
- The evidence: the table under finding 1. By log loss the fitted model loses 6.5% to 11% on NRT inputs, and the
  helicity 23%.
- Options:
  - **A. Keep, with the note restated by log loss** (the earlier decision with a text fix).
    - Pro: the SHARP parameters are the task, and NRT cannot cover training before 2012-09.
    - Con: the measured gap is no longer near zero.
  - **B. Keep after an NRT-trained measurement** (finding 1, B).
    - Pro: gives the clause its number.
    - Con: hours of download.
  - **C. Rebuild the test inputs from NRT.**
    - Pro: as before.
    - Con: as before, worse under log loss.
- Recommendation: A, with the text fix. B before a final word on LEAK-10.
- Reflection: evidence missing; issues 1 and 3 were decided together, and the measurement was not redone under the new
  metric.

**Issue 7: stands, with one correction**

The lead is robust to the regions behind each window. The supporting sentence "the helicity's own lead is partly the
definitive series" (option C's con) is false by log loss, and should be removed from the definition's helicity note.

Sources: [arXiv 2512.13417](https://arxiv.org/html/2512.13417v2) (searched for later critiques of SWAN-SF; none
on labels found).

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

**Advocate: swan_sf_solar_flare (second round, 2026-12-12)**

Side: the earlier curator's decisions (Andrej, 2026-12-09). No new compute: every number below is from a panel report.

**Position.** Ship stands. One concession: issue 1's note rests on ROC AUC and must be restated in log loss, and the
sentence "on NRT inputs the order flips" goes. The keep of the definitive series itself still holds. The task gamer's
within-window channel is the known LEAK-9 channel, now measured in the declared metric; it gets the protocol line it
already has plus its log-loss size and the key rebuild. It does not need a change to the data or the split.

**1. The task gamer's later-test-row channel is the known LEAK-9 channel. The rule's remedy is the protocol line, and it is in place. (LEAK-9, Should)**

* **Known.** The first round's task gamer found the same channel (ROC AUC 0.963 to 0.998 from a region's later rows).
  The definition already names it (curation notes and splits comment): "a region's later test rows carry its outcome in their flare counts
  and in `xr_max_12h`". Each test row is predicted from the training rows and its own features only, and a method
  that reads other test rows is called out and not benchmarked.
* **New: the size in the declared metric.** Log loss 0.0595 to 0.0149 (link on 5 magnetic totals plus `HC_ANGLE`;
  96.7% next-hour link; 0 false positives where both later rows link). Without linking, whole-Sun later counts give
  0.0253. This is the first log-loss measurement of the channel. It is not a different channel.
* **Precedent: the protocol line whatever the size.** mortgage 0.179/0.276 to 0.025/0.032 log loss (LEAK-9 amendment,
  2026-11-29). loan_default_prediction_imperial_college normalized Gini 0.20 to 0.63 (Andrej, 2026-11-10).
  rain_in_australia: the next day's `RainToday` carries 0.96 of the label's entropy. In all three the frame and the
  splits stayed as shipped ("no frame per split"). Swan's 75% cut sits inside that range.
* **The honest score does not move.** The deployed forecaster does not hold the next 24 h of counts (gamer: "Deployed
  model has it? No"). The 24 h gap closes the train-to-test side. The rule puts an evaluation leak in the scoring,
  not in the data.
* **Why the data fixes lose.**
  * Dropping B/C/M/X counts and `xr_max_12h` costs the honest model 0.0016 (0.0595 to 0.0611, worse on 8 of 10
    windows). That is about a third of the tuned margin over the helicity that decided issue 7 (mean 0.0050). The
    domain practitioner's persistence evidence and the devil's advocate's 4-feature model (69% of the gain from
    helicity plus counts) show the counts are real signal.
  * Thinning to one test row per region per 24 h needs the HARP key. It cuts test rows by about 24x, leaving positives
    near the flare count (6 to 43 per window; SPLIT-16, TP-9). It also drops the hourly forecast the use case
    describes.
* **Concession (text fix).** The protocol bullet should give the log-loss size and state that the region key is
  rebuildable from shipped columns. `probe later-rows` reports 0 flags only because `harp` is dropped (devil's
  advocate, column auditor). A reader should not take that 0 as "no channel".

**2. Issue 7 / issue 2 (ship over the helicity after tuned runs) stands. (TP-4, Must, step 2)**

* **Reproduced exactly** by the devil's advocate on all ten windows: helicity 0.02667 to 0.09209, tuned logistic
  0.02409 to 0.08349.
* **Robust to the few regions per window.** Region (HARP) bootstrap with 2,000 reps: pooled gain -8.5%, 95% CI -13.9%
  to -3.8%. Leaving out one flaring region flips the sign only on 2014-09, which was already a tie. The lead survives
  an oracle intercept.
* **Independent rerun** by the domain practitioner: `lr_all` 0.0530 against `helicity_lr` 0.0586 (mean rank 1.3
  against 2.7). The order is the same at the full-disk unit.
* **Consistent with precedent** (precedent checker): sepsis_survival and breast_cancer_prediction were retired at
  +0.001 / -0.0002 with no spread; pheochromocytoma and deafness were kept at a clear margin. Swan's 7% to 18% on 8 of
  10 windows is the keep side.
* **The 4-feature finding** is information for the step-2 weighing, not a defect. A fitted 4-feature model is not a
  TP-4 rule, and it still trails the tuned model on 6 of 10 windows.
* **Concession.** Option C's con, "the helicity's lead is partly the definitive series", is wrong by log loss (see
  point 3). Remove it. The ship call never rested on it: the region bootstrap is on the shipped data.

**3. Issue 1 (keep the definitive SHARP series): I concede the evidence, not the keep. (LEAK-10, Must, later-pull clause; LEAK-7, smallest fix)**

* **What falls.** The note's "+0.002 ROC AUC" is in the old metric. By log loss on the same 2014-09 rebuild (rows with
  48 or more NRT steps), LightGBM goes from 0.0657 on the control to 0.0700 on NRT (+6.5%), and the fitted helicity
  goes from 0.0489 to 0.0601 (+23%). The "order flips" sentence in the helicity note and in issue 7 is false by log
  loss.
* **Why the keep still stands.**
  * (a) The measurement is a shift: train on definitive, test on NRT. NRT runs about 20% higher, and that shift moves
    the level of a model fitted on another series. A forecaster refits on what they read. The first-round mediator's
    LightGBM already under-forecasts on the control (mean p / rate 0.43), and the gap moves it to 0.38. Part of the
    6.5% is calibration under a level shift, not information from the future.
  * (b) The as-deployed substitute does not exist for the training side before 2012-09-14, nor for the six
    Lorentz-force parameters.
  * (c) The clause's strict form (blank, as melbourne and zillow did) removes every input and retires the task
    (precedent checker, option d). The smallest fix that keeps the task is a measured note (LEAK-7).
* **Mildest remedy.** Option A: restate the note by log loss with the numbers above and its limits (one window,
  shift only). Option B, the NRT-trained measurement, is the curator's if they want LEAK-10 settled on a number in the
  declared metric. I do not oppose B. I oppose C, rebuilding the test side from NRT while training stays definitive:
  the devil's advocate shows the all-feature logistic collapses to 0.198 under exactly that mismatch.

**4. Issue 3 (log loss) stands. (MET-8, MET-10, MET-6)**

* **Tested from two directions, and it held.**
  * Domain practitioner: region-hour and full-disk-hour log loss give the same mean model order on ten windows (table
    A), and the order also holds under the unscaled GOES threshold (table B).
  * Devil's advocate: an oracle intercept per window leaves the method order unchanged, so log loss is not just
    scoring a guess of the cycle's rate.
* **The blind reviewer, without our notes, asks for the same change** ("score with AP or log loss, not AUC"). ROC AUC
  is at 0.96 to 0.97 for every method, one raw feature included (MET-10 ceiling).

**5. Issue 6 (tabular in scope without a sequence model) stands, stronger. (SEL-12)**

The devil's advocate fitted a tuned logistic regression on the same 120 statistics. It beats the 1D CNN on 4 of 5
windows (2013-09: 0.0901 against 0.1005). The CNN's only edge is 0.0002 on 2014-09. The domain practitioner found
that a longer flare history adds noise only (+0.0004 / -0.0002). The 12 h window summarised by statistics is
sufficient.

**6. The split (H: ten quarters, 24 h gap, `L-ORDER.windows`) stands. (SPLIT-10, SPLIT-14, SPLIT-15, SPLIT-16, SPLIT-36)**

* **Checked.** The split auditor walked the tree to the same leaf. Training shares are 50.3% to 95.8% (no exception).
  There are 10 windows, against 9 needed. The realised gap is 24.2 to 24.4 h, and every training label peaks before
  the window opens (claim auditor: maximum peak obs_end + 24 h 11 min). The newest quarter is complete. No observation
  step is shared across the cut.
* **A training side without read-later rows** (dropping HARPs open at the cut) moves log loss -0.0029 to +0.0006, so
  definitive training rows carry no shortcut (SPLIT-9).
* **Few flaring regions per window** (2 to 14) is inherent and already stated (SPLIT-16). Pooled scores are tight
  (point 2).
* **Text only:** add the known-region share of test rows (0.8% to 5.0%; M/X rows 0% in seven windows).

**7. Issue 5 (keep `xr_max_12h`) and the remaining choices stand. The fresh findings are notes. (LEAK-9, USE-5, CLEAN-10)**

* **`xr_max_12h`.** The gamer's strongest attack (0.0149) reads the region's own later M/X counts, not
  `xr_max_12h`. Dropping the flux alone would leave it open, which is the loan_default reasoning ("a drop would not
  close the channel"). The first round's honest cost of the drop was nil (0.9659 against 0.9665). The flux is a
  real-time input the forecaster watches.
* **Fresh notes, each a text fix with no task change:**
  * The GOES 0.7 scaling of the label threshold (domain practitioner; +34% positives at true flux, model order
    unchanged in table B). The source's own schema stays (USE-5).
  * The `n_missing_steps` recording drift from 2014 (AUC 0.509; the devil's advocate traced it to SDO eclipse
    seasons).
  * 84 of 6,083 positives had a flare already rising at the last bin (column auditor; operational convention, A).
  * 1.9% should read 2.0%, "totals 0" should read 0.6% / 0.3%, and Dataverse is v1.2.
* **Confirmed.** The label equals the NOAA-assigned M/X count on 309,907 of 309,907 rows (devil's advocate), so
  ascertainment is clean.

**Summary for the mediator**

| Decision | Advocate |
|---|---|
| 1 keep definitive series | keep; evidence restated in log loss (A); B acceptable, C not |
| 2 tuned runs / 7 ship | stands |
| 3 log loss | stands |
| 5 keep `xr_max_12h` | stands |
| 6 no sequence model needed | stands |
| H / split | stands |
| Task gamer channel (new size, known channel) | protocol line kept; add log-loss size and the key-rebuild note |

**Rebuttal (to the critic's opening brief)**

**1. Issue 1: conceded in part.**

- Agreed:
  - The ROC AUC trace does not carry over to log loss.
  - The note and `fit_reason` are restated in log loss (a).
  - The NRT-trained comparison (b) is the measurement LEAK-10's clause asks for.
  - Under "the bar for an issue" a second curator could reasonably want (b) before the keep is final. I accept issue 1
    going back to the curator, with A (keep, restated note) as the implemented row and B as the alternative.
- Disputed: the "+24% on all test rows" figure.
  - It includes the 9.8% of rows with fewer than 48 of 60 NRT steps. On those rows the NRT inputs are partly missing
    and get filled, so their loss is a coverage artefact, not read-later optimism. On the same rows LightGBM's ROC AUC
    drops to 0.940 against 0.967 on the comparable rows.
  - The comparable-rows figure (+6.5% against the control) is the one for the note.
- Still my position: no exclusion and no option C. The critic agrees on both.

**2. Issue 7's NRT argument: the text fix is conceded; the inference is disputed.**

- Conceded: both sentences go, the "order flips" sentence and "the helicity's lead is partly the definitive series".
- Disputed: "on the forecaster's own inputs the fitted models no longer lead".
  - That rests on the mediator's untuned LightGBM, which already under-forecasts on the control (mean p / rate 0.43),
    and on an all-feature logistic regression with signed-log inputs. Neither is the tuned logistic regression that
    decided issue 7.
  - The tuned model was never scored on NRT.
  - The helicity also loses more on NRT (+23%) than LightGBM does (+6.5%). A train-on-definitive, test-on-NRT shift
    hurts every fitted model; it is not evidence on the step-2 margin.
- Agreed: the conditional link. Issue 7 reopens only if 1(b) shows NRT-trained models fall behind the helicity.

**3. Task gamer channel: agreed, with one qualification.**

- Agreed:
  - It is a known channel whose measured size differs: first measured now in the shipped metric, on the shipped
    splits.
  - Remedy: keep the frame and the splits, and restate the protocol line in log loss with the share of positives it
    reaches (78% of all positives; 34% to 89% per window).
- Qualification: "9 times the TP-4 gap" compares an exploit no honest or deployed method can use with an honest
  margin.
  - Under LEAK-9 and its precedents the size of an evaluation leak does not change the remedy. mortgage was cut by 86%
    and kept with the protocol line.
  - So the multiple should not appear in the issue as a reason to weigh.

**4. Issue 5's premise: conceded.**

- My opening point 7 had the same gap: I said dropping the flux leaves the region-linked counts open.
- The critic's split shows more. Whole-Sun counts with no linking reach 0.0266 alone. The later flux still leaks
  through other rows when the row's own `xr_max_12h` is dropped (0.0392).
- So option B never closed a channel. The decision stands on stronger ground, and the issue text and protocol bullet
  need the fix.

**5 to 7: agreed.**

- GOES scaling note: verify the scaling against the addenda flux first, then write the note. No relabel.
- Known-region share, and pooled rather than per-window scores, in `splits_comment`.
- All text fixes as listed.

**Where we end:**

- Same outcome: ship after text changes, nothing in the data or splits.
- Issue 1 goes to the curator: A (restated keep) recommended, B (NRT-trained measurement) as the alternative.
- Remaining difference: whether the NRT shift says anything against issue 7's margin. I say no: wrong models, wrong
  train/test pairing.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Critic: swan_sf_solar_flare (second round, 2026-12-12)**

**Ask: ship after changes.** Issue 1 (definitive SHARP series) should go back to the curator. It was settled on ROC
AUC. By log loss, the metric the task ships with, the gap is not near zero, and the same measurement weakens one of
issue 7's supporting arguments. The task gamer's exploit is the known LEAK-9 channel, but the recorded size is stale
and issue 5 rests on a false premise. Both are fixed with text and need no change to the data. I found no Must problem
that would stop the dataset from shipping.

New evidence of mine: one run that splits the task gamer's no-link attack 3 into its two parts. The model is the gamer's regularised LightGBM on all
ten shipped splits. Everything else is cited from the panel reports.

**1. Issue 1 (keep the definitive series) is weakened: the trace was read in the wrong metric (LEAK-10, Must)**

- **Problem.** LEAK-10's later-read clause allows a late value with a note "only when the part that can be traced
  shows none" of a gain. The trace was measured by ROC AUC: 0.969 against 0.967 on the 2014-09 window, read as
  within the rebuild's error. Issue 3 switched the metric to log loss on the same day, and nobody measured the trace
  again.
- **Evidence.** Devil's advocate: the first-round mediator's rebuild with log loss added, on the rows with at
  least 48 of 60 NRT steps (32,749 rows, 786 positives).

  | Model | Shipped (definitive) | Rebuilt control | NRT | NRT minus control |
  |---|---|---|---|---|
  | LightGBM | 0.0630 | 0.0657 | 0.0700 | +0.0043 (+6.5%) |
  | Fitted helicity | 0.0489 | 0.0489 | 0.0601 | +0.0112 (+23%) |
  | All-feature logistic | 0.0504 | 0.0575 | 0.198 | x3.4 |

  - On all test rows, LightGBM goes from 0.0631 to 0.0783 (+24%).
  - NRT values run about 20% higher (median ratio 1.20) and the ratio differs from region to region. That level
    shift is what log loss scores and ROC AUC leaves out.
- **Precedents.** Three of them point the same way:
  - The precedent checker places this keep against melbourne_housing_market and zillow_prize. There the late values
    could be located and were blanked at a cost of +0.0011 to +0.0016 RMSE.
  - In credit_g, an issue was not called harmless because the metric ignores it.
  - In aegis and sarcoma, a null gap did not clear a mechanism that had been shown.
- **Limits, stated honestly.**
  - The test covers one window.
  - The models are trained on definitive data and tested on NRT. That measures a series shift, not the optimism of
    a forecaster who trains on NRT. NRT exists from 2012-09, so that experiment is possible.
  - The logistic regression's control is poor (0.0504 against 0.0575).
- **Remedy (mildest first).**
  - (a) Reopen issue 1 and restate the note's measurement and `fit_reason` in log loss.
  - (b) Before the keep is final, run the NRT-trained comparison: train on NRT from 2012-09-14 and test on NRT for
    2014-09, against the same comparison on definitive data. That gives the clause its number in the declared metric.
  - Excluding the dataset is not asked for. NRT cannot cover the training years before 2012-09, and the parameters
    are the task.

**2. Issue 7 (ship over the helicity) stands on the shipped data, but its NRT argument is reversed (TP-4 step 2, Must)**

- **Problem.** The issue 7 text and the helicity note say: "on near-real-time inputs the order flips: LightGBM 0.967,
  the raw helicity 0.957", that is, the helicity is flattered by the definitive series. By log loss the opposite
  holds. On NRT inputs the fitted helicity (0.0601) beats LightGBM (0.0700) and the all-feature logistic regression
  (0.198).
- **Why it matters.** The best method is the tuned logistic regression. Its lead over the helicity is 0.0050 on
  average (SD 0.0035), about the size of the NRT shift (+0.004 to +0.011). On the forecaster's own inputs, with
  models trained on definitive data, the fitted models no longer lead.
- **What does hold.**
  - The devil's advocate's region bootstrap keeps the lead on the shipped data: pooled -8.5%, 95% CI -13.9% to
    -3.8%.
  - The domain practitioner sees the same order at the full-disk unit.
  - A 4-feature logistic regression (helicity plus C/M/X counts) gets 69% of the gain, so most of the gain is
    persistence plus helicity.
- **Remedy.**
  - Remove the "order flips" sentence and issue 7's "the helicity's own lead is partly the definitive series" (a
    text fix now).
  - Reopen issue 7 jointly with issue 1 only if experiment 1(b) shows that NRT-trained models also fall behind the
    helicity.

**3. Task gamer: a known LEAK-9 channel with a stale size; the protocol line is still the remedy (LEAK-9, Should)**

- **Problem.** Test rows give away other test rows' labels.
  - The label at t is the region's M/X count at t+12 h plus its count at t+24 h, so a method that links rows of one
    region recovers the label.
  - Linking the region's own later rows takes log loss from 0.0595 to 0.0149 (-75%, 0.018 to 0.076 per split).
  - This exploit gain is 9 times the gap that decided TP-4 step 2.
- **The record's protocol line states the old measurement:** ROC AUC 0.963 to 0.998 on the six-month windows. The
  measured size differs, in the shipped metric and on the shipped splits, so this counts as a changed known channel.
- **The two fixes are worse than the protocol.**
  - **Drop the 4 flare counts and `xr_max_12h`.**
    - The honest model loses 0.0016 (0.0595 to 0.0611), a third of the tuned method's lead over the helicity.
    - It removes persistence, an input the forecaster holds (USE-6).
    - Attack 4 still keeps 0.0008.
  - **Thin test rows by region.**
    - It needs `harp`, which is not shipped.
    - It cuts most test rows.
    - It leaves the no-link channel in point 4 open.
- **Precedent.** mortgage (log loss 0.179 to 0.025 with the successor row), rain_in_australia and loan_default were
  all kept with the protocol line, and the 11-30 LEAK-9 sweep did the same. Our channel has the same shape.
- **Remedy.**
  - Keep the frame and the splits.
  - Restate the protocol line in log loss for the ten quarters: 0.0595 to 0.0149 by linking, and 0.025 without
    linking.
  - Give the share it reaches: 78% of all positives, 34% to 89% of test positives per window.

**4. Issue 5 (keep `xr_max_12h`) stands, but its premise is false: the flare counts need no linking either (LEAK-9)**

- **Problem.** Issue 5 framed the flux as "the one later-row channel that needs no region linking", with the
  flare-count channel "needing region linking". Option B (drop) offered to "close the channel that needs no linking".
- **Evidence.** My job splits the task gamer's attack 3 (whole-Sun information from any row 12 h and 24 h later, no
  region link). Mean log loss over the 10 splits, honest model 0.0595:

  | Later-row signal added | Mean log loss |
  |---|---|
  | Any region's M/X count > 0 at t+12 h / t+24 h (no flux) | 0.0266 |
  | Later full-disk flux >= M level (no counts) | 0.0379 |
  | Later flux >= M, own `xr_max_12h` dropped | 0.0392 |
  | Both (the task gamer's attack 3) | 0.0253 |

- **What it shows.**
  - The counts read at the whole-Sun level are the deeper no-link channel.
  - Dropping `xr_max_12h` would close neither channel: the counts remain, and the later flux still leaks through
    other rows.
  - So option B never had the advantage the issue gave it. That makes keeping the column stronger, but the issue's
    text is wrong.
- **Remedy.**
  - Text fix in the protocol bullet: say that both the counts and the flux leak at the whole-disk level without
    linking.
  - Issue 5's decision stands.

**5. Label threshold on the scaled GOES catalogue: an unstated part of the target (USE-5, Should)**

- **Problem.** The 2010-2016 classes in a catalogue released in April 2020 most likely carry the GOES-13/15 0.7
  scaling that NOAA removed later that year. The release's M1.0 is about M1.4 on today's scale.
- **Evidence (domain practitioner).**
  - Relabelled at the unscaled flux, positives rise from 1.96% to 2.62% (+2,045 rows, +34%).
  - The model ranking is unchanged, both region-hour and full-disk.
- **Remedy.**
  - One note in the target bullet: the threshold is M1.0 on the catalogue's scaled classes, as the source defines
    it.
  - First check the catalogue's scaling from the addenda's GOES flux against the class strings.
  - No relabel.

**6. Splits: per-window scores rest on a handful of regions (SPLIT-16 and SPLIT-14, accepted as inherent; text only)**

- **Evidence.**
  - The newest window has 2 flaring regions and 6 flares, and the top region holds 66% of its positive rows.
  - Per-window bootstrap CIs of the TP-4 gain cross 0 on 7 of 10 windows (devil's advocate).
  - Only 0.8% to 5.0% of test rows (0% of M/X rows in 7 windows) come from regions seen in training (split
    auditor), against the comment's "both regions it has watched and new ones".
- **Remedy.**
  - Accept with the split decision.
  - Add the known-region share to `splits_comment`.
  - Say that pooled scores, not per-window ones, separate the methods.

**7. Text fixes (no decision)**

- Positive rate: "1.9% of them" should be 2.0% (1.96%).
- "Totals of 0 and missing means (0.6%)" should read: totals 0 on 0.6%, means missing on 0.3%.
- `n_missing_steps`:
  - The rate rises from 5-9% per quarter to 12-16% from 2014, on top of SDO's March and September eclipse seasons.
  - It is not tied to the label (AUC 0.509).
  - It deserves one sentence.
- The prediction point is the end of the last 12-minute bin.
- 84 of 6,083 M/X instances (1.4%) have a label flare already started by then. They are scored as operational
  forecasts score them; one clause.
- Dataverse version is 1.2.
- The 12-09 CC line's "1.6% to 4.2%" is the five-window figure.
- Issue 7's NRT sentence (point 2) and issue 5's linking premise (point 4).

**Not contested**

- Issue 2: the tuned runs reproduce exactly.
- Issue 3: log loss. The method order survives an oracle intercept.
- Issue 6: the CNN. The tuned logistic beats it on 4 of 5 windows.
- Issue H: ten quarters, 24 h gap, 50.3% floor.
- The split: leaf, gap, newest period complete.
- The history cut.
- The target ascertainment: 309,907 of 309,907 labels match the NOAA counts.
- The date as an input.
- The `C_flares_12h` warning.

**Rebuttal (to the advocate's opening brief)**

**Advocate 1: the task gamer's channel is the known LEAK-9 channel, and the protocol line stays.** Conceded.

- We agree on the facts, the precedents (mortgage, loan_default, rain_in_australia) and the remedy: no change to the
  frame or the splits, and the protocol line restated with the log-loss size.
- I accept the advocate's added text fix. `probe later-rows` shows 0 flags only because `harp` is dropped. The region
  key can be rebuilt from shipped columns (96.7% of rows link to the next hour), so the note should say so.
- One addition from my point 4: the no-link channel runs mainly through the later rows' flare counts (0.0266 without
  the flux), not only through `xr_max_12h`. The bullet should name both.

**Advocate 2: issues 2 and 7 stand.** Conceded on the shipped data.

- The region bootstrap and the domain practitioner's rerun settle the lead.
- One part I still dispute: "the ship call never rested on" the NRT sentence. Issue 7's option C con and the helicity
  note used it as support. By log loss, models trained on definitive data lose to the fitted helicity on NRT inputs
  (0.0700 and 0.198 against 0.0601).
- That does not overturn issue 7. It makes issue 7 depend on the result of experiment 1(b), as my point 2 says. It is
  not a separate issue.

**Advocate 3: issue 1, the evidence restated but the keep holds.** Partly conceded.

- I concede (a): a model trained on one series and scored on a series that runs 20% higher loses calibration. So the
  +6.5% is an upper bound on the read-later optimism, not its size. The control's mean p / rate moves from 0.43 to
  0.38. I concede (b) and (c), and agree that option C (test on NRT, train on definitive) is the wrong fix.
- I dispute that option A alone settles it.
  - The advocate's own argument (a) says the experiment that measures what LEAK-10 asks is NRT-trained against
    definitive-trained. Nobody has run it.
  - LEAK-10 is a Must, and its clause keeps a later read only when the traced part "shows none". The only
    measurement in the declared metric shows a gap of 6.5% to 23%, larger than the margin issue 7 rests on.
  - So this is a weighing call the second curator could reasonably take otherwise: reopen, recommend A now, and run
    B before calling the keep final.
- Where we still differ: whether B is optional (advocate) or the condition for the keep (critic).

**Advocate 4: issue 3 (log loss) stands.** Conceded. It was never contested.

**Advocate 5: issue 6 (tabular in scope) stands.** Conceded. It was never contested.

**Advocate 6: the split stands.** Conceded, with the known-region share as a text fix. We agree.

**Advocate 7: issue 5 and the fresh notes.** Conceded on the keep and on all the notes. Two narrowings:

- Issue 5's recorded premise ("the one channel that needs no region linking"; option B "closes" it) is false. Both
  sides now agree that dropping the flux closes nothing. That is a text fix to the issue and the protocol bullet, not
  a reopening.
- The GOES 0.7 scaling should be checked against the addenda flux before the note is written. The domain
  practitioner inferred it from the release date and did not verify it.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Claim audit: swan_sf_solar_flare (second round, fresh panel)**

Data: the prepared instance table (the definition's own cache of the five partition archives), the addenda's integrated
flare catalogue and the participant kit's shipped split. Rows checked: all 309,907 (no sample; the best-single-column
check uses an 80,000-row sample of each training side).

**Verdict: the definition's factual claims hold on the data.** No validity or Must finding. Four small text findings
and one undiscussed recording shift; the large measured claims (tuned runs, CNN, refit, NRT) are untested here.

**Table**

| # | Claim (claim no.) | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 1 | 331,185 instance files (9) | count rows of the prepared parquet | holds | 331,185; obs_end 2010-05-01 11:48 to 2018-08-17 05:36 | PROV |
| 2 | 309,907 rows after cut; 21,278 dropped (6.4%) (11, 18) | filter obs_end < 2016-03-01 | holds | 309,907 / 21,278 (6.42%) | - |
| 3 | "1.9% of them M or X" (11) vs "2.0% overall" (13, 22) | rate on kept rows | **refuted (wording)** | 1.963% kept (1.88% on the raw 331,185); 1.9% is the raw rate, the kept rate rounds to 2.0% | WRITE |
| 4 | 12 h window of 60 steps; consecutive instances 1 h apart (10) | obs_end - obs_start, n_steps, diff within harp | holds | all 309,907: 11h48 span, 60 steps; 302,571 diffs = 1 h, rest are 13-15 h gaps | - |
| 5 | Label = largest flare in the 24 h after the window; folder FL == M/X (10, 17, 43) | join label flare id to the integrated flare catalogue | holds, with nuance | 6,083 positives all matched, class string agrees 100%; label peak 0.2 h to 24.18 h after obs_end (never <= obs_end); 47 rows peak 24.0-24.18 h after obs_end (window really runs to the 12 h mark + 24 h); 36 positives (0.6%) have a label flare that *started* up to 1.9 h before obs_end; B/C labels same 0.2-24.18 h | CLEAN-25 |
| 6 | Flare history past-only (14, 43) | among the 36 positives whose label flare started inside the window, share with M/X count > 0 vs other positives | holds | 25% vs 29%: counts do not pick up a flare that began in the window and peaks after it | LEAK |
| 7 | `xr_max_12h` full-disk, same for every row at one time (19) | unique values per obs_end | holds | max 1 distinct value per timestamp | - |
| 8 | `n_missing_steps` alone ROC AUC 0.509 (12) | AUC | holds | 0.5091 | - |
| 9 | No region beyond 70.7 deg (13) | max HC_ANGLE_last | holds | 70.67, no missing | - |
| 10 | "totals of 0 and missing means (0.6% of rows)" (13) | TOTUSJH_last == 0; MEANGAM missing | **partly refuted (wording)** | totals 0 on 0.57%; totals 0 *and* missing means on 0.33% (MEANGAM_last missing on exactly 0.33%); 0.24% have zero totals with means present | WRITE |
| 11 | `C_flares_12h = 0`: 92% of rows at 0.5% vs 2.0% (22, 34) | shares | holds | 91.7%, 0.50% vs 1.96% | - |
| 12 | Ten windows: test rows 10,990-20,102, 131-653 positives, 1.0%-4.2% (41, 29) | kit splits + own split | holds | identical row counts kit vs own split; 131..653; 1.02%..4.22% | - |
| 13 | Flaring regions 2,7,6,6,9,9,9,14,13,11; flares 6,19,21,18,27,35,18,22,43,40 (29) | unique harp / unique flare id among positives per window | holds exactly | per-window table | - |
| 14 | ~15 hourly rows per flare (29) | positives / flares in windows | holds | 3,630 / 249 = 14.6 | - |
| 15 | Training shares 95.8 ... 50.3% (32); gap 24 h, train labels closed before window (6, 27) | kit train max obs_end vs cutoff | holds | 95.84..50.26%; train max obs_end = cutoff - 24h12m on every fold, label peaks at most obs_end + 24h11m, so every training label peaked before the window opens | SPLIT-10 |
| 16 | No duplicate rows across the split (implied) | hash of all 127 feature columns | holds | 0 duplicated full feature rows. 1,908 rows share all 24 `_last` values with another (210 with non-zero helicity): consecutive instances whose last steps are missing, ffill repeats; their other statistics differ | SPLIT/LEAK |
| 17 | `TOTUSJH_last` best single column on every training side; ROC AUC 0.915-0.989 as is; log-reg on its log 0.027-0.096; dummy 0.060-0.190 (20) | per window: training-side AUC rank of every column; test AUC; unregularised LR on log1p; train-prior dummy | holds | best on all 10 training sides (by AUC; the task probe's own selector picked `ABSNJZH_std` on 1 of 5 probed splits); AUC 0.915-0.989; LR 0.0267-0.0959; dummy 0.0601-0.1902 | TP-4 |
| 18 | `Entities: Recur` 3,205 regions, median 94, max 240 (39) | counts | holds for the release, not the shipped table | 3,205 raw, median 94, max 240; the shipped table has 2,974 regions | - |
| 19 | 30 months after the cut hold 151 flaring instances from three regions (18) | counts | holds | 151 / 3 | - |
| 20 | Record `collection_period: May 2010 - Aug 2018` (44) | compare with shipped | **mismatch** | the task ships May 2010 to Feb 2016 (task_summary.row says so); the record field gives the release's span | record/definition drift |
| 21 | CC (12-09) "event rate shift 1.6% to 4.2%" vs metric reason "1.0% to 4.2%" (42, 36) | window rates | the CC figure is the five-window number; the ten windows give 1.02%-4.22% | historic CC line, the definition is right | - |
| 22 | Info: rare-rate shift of `n_missing_steps` (34): "the definition does not discuss it" | share of rows with a missing step per quarter | **real recording shift, undiscussed** | 5-9% of rows per quarter 2011Q4-2013Q4, 12-16% from 2014Q1 to 2015Q4 (16.4% in 2014Q1; mean missing steps 0.12-0.16 -> 0.21-0.33). Label rate 1.92% vs 2.33% with/without a missing step; alone AUC 0.509. `B_flares_12h` non-zero falls to 0.3-4% at solar maximum (2013Q4-2015Q2) from 5-15%: physical (B flares hidden under a high X-ray background) | check rule on rare-rate shift / CLEAN |
| 23 | Metric: log loss, no source metric (36) | not re-fetched; field knowledge | holds as far as checked | Angryk 2020 names no score; Ahmadzadeh 2021 reports TSS/HSS2 (threshold metrics); dummy is computable on every fold (>=131 positives) | MET-1, MET-6 |
| 24 | Tuned LR/LightGBM/CatBoost numbers (20, 41), CNN (21), refit check (28, 47-48), NRT comparison (15), date effect (23), number-format AUC 0.949 (22), later-row lift 0.963 -> 0.998 (19) | - | **untested** | each needs a multi-hour model run or the JSOC NRT rebuild; not repeated in this audit's budget. The facts they rest on (windows, rates, helicity baseline) all reproduce | - |

**Refuted and untested, ranked (validity first, Must first)**

No refuted claim bears on validity: the label, the history columns, the gap, the windows and the absence of copies across the split all reproduce.

1. **Undiscussed recording shift in `n_missing_steps`** (22). The share of instances with a missing step doubles from 2014 on (7% -> 12-16%), matching the window that fires the info (8.2% train vs 17.9% test). It barely moves the label (AUC 0.509), so it is a note, not a task change. Options: (A, mildest) one sentence in the `n_missing_steps` bullet: share 5-9% per quarter to 2013, 12-16% from 2014, not tied to the label (rate 1.9% vs 2.3%); (B) accept the info without a note; (C) drop the column (costs nothing measurable, but drops an honest quality signal). Recommend A.
2. **Positive rate wording** (3): "309,907 after the history cut, 1.9% of them M or X" -> 2.0% (1.96%); the 1.9% is the release's rate. Remedy: change the number; `predicted` "about 2%" already fits.
3. **Record `collection_period`** (20): "May 2010 - Aug 2018" is the release; the shipped task covers May 2010 to Feb 2016. Options: (A) keep the release span (the field describes the source) and leave it; (B) set it to the shipped span. Needs the convention for this field; flag only.
4. **"Totals of 0 and missing means (0.6%)"** (10): 0.57% have totals 0, only 0.33% also have missing means. Remedy: "totals of 0 (0.6% of rows), and missing means on 0.3%".
5. **Label window nuance** (5): the label flare peaks up to 24 h 11 min after `obs_end` (the window is anchored at the 12 h mark, `obs_end` is the last 12-min step), and 0.6% of positives are flares that began up to 1.9 h before `obs_end`. Harmless (training rows end 24 h 12 min before every window; counts do not include these flares), worth at most a clause.
6. **Untested** (24): the tuned-model, CNN, refit, NRT and date numbers; their base facts reproduce. Re-running is a devil's-advocate or reproducibility task, not needed for a ship call.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Column audit: swan_sf_solar_flare (second round, fresh panel)**

Data: the cleaned frame through the definition (309,907 x 129), per-column statistics, missing share and level by
quarter, the label flare's catalogue times against `obs_end`, a step sample of 600 instance files of partition 3 (300
flaring, 300 quiet), `XR_MAX` against the addenda's minute GOES flux, and the flare catalogues (14,401 flares).

**Files of the release**

Dataverse doi:10.7910/DVN/EBCFKM lists 7 files (API, latest version 1.2, released 2020-04-24): `partition1..5_instances.tar.gz`
(read), `SWAN.tar.gz` (left out: the per-region series the instances were cut from) and `addenda.tar.gz` (left out: the
flare catalogues and GOES flux that labelled them). Every file left out has a reason; sizes match the warehouse copies.
Only nit: `curation_comments` says "version 1"; the server's version is 1.2 (same files, same sizes).

**Prediction point, as the data defines it**

* `XR_MAX` at step t is the maximum of the minute GOES 1-8 A flux over [t-6 min, t+5 min]: exact on 3,000 of 3,000
  sampled steps ([t-12, t]: 34%; [t, t+12]: 30%; [t-6, t+6]: 88%).
* A flare is counted (`BFLARE` ... `XFLARE`) at the step whose 12 minutes hold its GOES peak: peak minus step time 0 to
  11 min (all C/M flares of the step sample), start minus step time -281 to +8 min.
* The label flare peaks from obs_end + 12 min to obs_end + 24 h 11 min (52,880 labelled rows through 2016-02, all
  matched in the catalogue; min 0.2 h, max 24.18 h); no label flare peaks inside the window.

So the observation window is the 60 steps' 12-minute bins, from obs_start - 6 min to obs_end + 6 min (HMI's 720 s
magnetogram is centred on its time stamp, the flux bins and the flare bins match it), and the label window starts at
the next bin. Features and label do not overlap and no flare is counted twice. The definition's "the label is the
largest flare in the 24 hours from that moment (latency 0)" is right up to one step: the prediction point is the end
of the last 12-minute bin (about obs_end + 6 to 12 min), and the label assigns a flare by its peak, not its start.

**Column table**

128 features (126 float64, `n_missing_steps` int64, `obs_end` datetime) and the target. The 24 SHARP parameters x 5
statistics are grouped by kind.

| column(s) | meaning | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| `TOTUSJH`, `TOTUSJZ`, `TOTBSQ`, `TOTPOT`, `ABSNJZH`, `SAVNCPP`, `USFLUX` x {`_last`, `_median`, `_std`, `_skew`, `_kurtosis`} | region totals of the SHARP keywords (current helicity, vertical current, field energy proxy, free energy, net current helicity, net current, unsigned flux; Bobra et al. 2014), integrated over HARP pixels above the noise mask | yes in time; values from the definitive series (read later: final HARP identity and calibration) | float64, none missing, no negatives, 0.56% exact zeros at `_last` (no pixel above the mask; all means then missing); skew bounded by sqrt(60)=7.746 and kurtosis by about 56 (a single spike in 60 values), as the statistics allow | fine for the cleaning; definitive series: see problem 1 | LEAK-10 (read later), CLEAN-10 |
| `TOTFX`, `TOTFY`, `TOTFZ` x 5 | total Lorentz-force components (signed, up to 1e25) | as above; no NRT keywords exist for them (record) | float64, signed by meaning, none missing | fine | - |
| `MEANPOT`, `MEANSHR`, `SHRGT45`, `MEANGAM`, `MEANGBT`, `MEANGBZ`, `MEANGBH`, `MEANJZH`, `MEANJZD`, `MEANALP`, `EPSX`, `EPSY`, `EPSZ` x 5 | pixel means and fractions (free-energy density, shear angle, share sheared > 45 deg, inclination, gradients, mean current/twist, Lorentz-force ratios) | as above | float64; missing 0.33% (`_last`, `_median`) to 0.36% (`_kurtosis`), only where all totals are 0 (no pixel to average), 0 of the M or X rows (the mask-empty regions are tiny); ranges physical (SHRGT45 0-76%, MEANGAM 14-70 deg) | fine (missing by meaning, a property of the region at the time, not of the outcome) | LEAK-10 missingness clause: not met |
| `R_VALUE` x 5 | Schrijver's R: log flux near strong-gradient polarity inversion lines | as above | float64; 56% of `_last` = 0 (no strong PIL; rate 0.005% M or X), 40% of rows with `_std` = 0 | fine: a 0 is a value (no PIL), not a missing code | CLEAN-10 |
| `n_missing_steps` | steps of 60 with no reading of any parameter | yes | int64, 0 to 6 | fine; its info flag (8% to 18% non-zero) is a slow drift by quarter (2.7% to 16.4%), no step | - |
| `B_flares_12h`, `C_flares_12h`, `M_flares_12h`, `X_flares_12h` | GOES flares of the region (NOAA number) whose peak lies in the window's bins | yes: the integrated catalogue's NOAA numbers equal the base GOES list's on all 14,401 flares, so no later re-matching enters the counts; 16% of the list's flares carry no NOAA number and are counted nowhere | float64 counts (numeric, fine); X non-zero on 259 rows | fine. `C_flares_12h = 0` warning: an effect of a value known at the prediction point (LEAK-36/37). B info flag: GOES cannot see B flares above a B-level background, so the B share follows the cycle (15.1% non-zero 2010Q4, 0.26% 2014Q4), an instrumental property known at the time, not a change of recording | LEAK-37 |
| `xr_max_12h` | peak full-disk GOES 1-8 A flux over the window's bins | yes (to obs_end + 5 min, inside the last bin); the full-disk value is shared by all regions at one time, so a later test row reads a region's outcome: the record's protocol line | float64, -99999 to missing (0.007%) | fine with the protocol line; see problem 2 for the 1.4% of positives whose flare is already rising | LEAK-9 |
| `HC_ANGLE_last` | angle of the region from disk centre at the last step | yes | float64, 0.17 to 70.7 deg (no limb regions, the record says so) | fine | - |
| `obs_end` | time of the last step | yes | datetime; the framework's time column, also an input (the record measures its cost) | fine as a column; its use as an input is the record's open-eyed note | USE-6 |
| `m_or_x_flare_24h` | M1.0 or stronger peak in the label window | target | decoded No/Yes, assert FL = M or X holds | fine | CLEAN-25 |
| left out: `harp`, `partition`, `label`, `folder`, `obs_start`, `n_steps`, coordinates, quality flags, `*_LOC`, label strings | ids, labels, constants (`n_steps` = 60 on every row) | - | - | fine; `harp` stays out as a group id (LEAK-33) | CLEAN-3, CLEAN-5 |

Per quarter (2010Q2 to 2016Q1), no feature starts or stops being recorded: the means' missing share is 0 to 0.24% in
every quarter but 2013Q1 (5.8%), `xr_max_12h` 0 to 0.06%, all others 0. The 2013Q1 bump: 18% (February) and 15% (March
2013) of rows have all-zero totals against under 1% elsewhere, 35 of 45 regions of early February. They are tiny HARPs
(unsigned flux 7e19 to 2.4e20 when non-zero, against a median 2e21) that flicker across the noise mask (HARP 2448: zero,
7 h non-zero, zero; HARP 2468: seven switches in three days), so a zero is a genuine "no pixel above the mask" value;
1,774 of the 1,777 zero rows are flare-quiet, and the months lie in every window's training side, none in a test window.
Fine; at most a line in the coverage note.

Minor cleaning observation, fine: `_last` is the last non-missing value per column, so on the 0.25% of rows whose last
step has zero totals the totals read that step (0) while the means fall back to an earlier step; harmless (no M or X
row, consistent with what a forecaster would have).

**Problems, ranked (principles.md: Must before Should; leak before cleaning)**

1. **Question for the curator (LEAK-10, Must): the definitive series was measured against near-real-time on ROC AUC
   only, and the metric is now log loss.** The record's measurement (2014-09 six-month window, ROC AUC 0.969 definitive
   vs 0.967 NRT) predates the switch to log loss; it reports NRT values running about 20% higher (median ratio 1.20,
   10th to 90th percentile 1.07 to 1.51), unevenly across regions. A level shift of that size leaves a ranking almost
   intact and moves probabilities: the metric now scores exactly what the ROC AUC comparison could not see. LEAK-10's
   "read later" clause keeps a late value with a note only when the traceable part shows no gain; the gain on the
   declared metric is unmeasured. This is a question, not a finding (no test run here; the NRT rebuild is the first
   round's work). Options: (A) measure log loss of the same models on definitive vs NRT inputs on the 2014-09 rows
   (and, if the rebuild allows, a quarterly window), and keep with the note's numbers on log loss if the gap is small
   (recommended); (B) keep as is, the ROC AUC gap standing in for the metric; (C) if log loss differs materially, state
   in `fit_reason` that the scores are optimistic for an operational forecaster and by how much. Recommended (A): the
   mechanism is located and the measurement exists for another metric.
2. **Question (LEAK-10, Weak): a label flare already rising at the prediction point.** The label is assigned by peak
   time, so a flare whose GOES start precedes obs_end labels the instance: 32 of 6,083 M or X instances through
   2016-02 (0.5%; start up to 3.5 h before obs_end), and 52 more start in the next 12 minutes (84, 1.4%, within the last
   bin). Their `xr_max_12h` can read the rise (the last bin reaches obs_end + 5 min). Measured: the 6 minutes after
   obs_end raise the window's maximum flux on 1.3% of 300 flare-quiet and 1.7% of 300 flaring sampled instances, no
   class difference; no other feature reaches past the last bin. Operational flare probabilities also count a flare
   in progress at the issue time (a flare peaking after the issue time is an event of the forecast period), so this is
   how the use case scores. Options: (A) keep, one sentence in the prediction-point bullet: "the label takes a flare
   by its peak; on 84 of 6,083 M or X instances it had started by the end of the last step" (recommended); (B) drop the
   84 rows (or relabel by start time), which departs from the source's labels.
3. **Text fix (no rule, Weak): the prediction point is the end of the last 12-minute bin, not obs_end.** `XR_MAX` at a
   step covers [t-6, t+5] min (3,000/3,000), a flare is counted at the bin of its peak (0 to 11 min after the step's
   stamp), and the label starts at obs_end + 12 min. "latency 0" holds bin to bin; the first `curation_comments` bullet
   could say "the end of the observation window (the last 12-minute step, obs_end + about 6 to 12 minutes)". No effect
   on the split (24 h gap).
4. **Nit:** Dataverse version 1.2, not 1 (same files).

No column is a leak to drop, none is typed against its meaning, no proxy missing code survives (the -99999 of
`XR_MAX` is cleaned; zeros of totals and `R_VALUE` are values), and no feature starts or stops being recorded within the
history. The dtype probe flags 0 of 127; the later-rows probe finds no unit key in the features (the regions' later rows
carry the outcome through `xr_max_12h` and the counts, already covered by the protocol line).

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Split audit: swan_sf_solar_flare (second round, fresh panel)**

Frame and splits are the definition's own (309,907 rows, region id `harp` traced from the raw table).

**Verdict: right, with notes**

The split matches the use case, the leaf the tree gives, the label delay and the floor. None of the checks found a
problem that needs a change. The notes below are text (numbers for the splits comment) and one inherent warning.

**Tree walk (SPLIT-36)**

Panel data → [PAN.when] predict after the period (the forecast centre forecasts the next day) → [PAN.units] the same
and new regions (both on the disk at a refit) → [PAN.calendar] shared calendar (`obs_end`, `Time: Dated`) →
[ORDER.order] yes, recorded → [ORDER.windows] yes (ten quarterly windows above the floor) → [ORDER.small] no (309,907
rows, the 3-repeat tier) → **L-ORDER.windows**. Same as `split_leaf` and the shipped `temporal` split. No forced leaf,
no departure.

**The shipped windows**

| test window | train share | realised gap (h) | test rows | M/X rows | rate | regions | flaring regions | test rows of a region seen in training | M/X rows of a region seen in training |
|---|---|---|---|---|---|---|---|---|---|
| 2015-12 to 2016-02 | 95.8% | 24.2 | 12,798 | 131 | 1.0% | 122 | 2 | 1.5% | 0% |
| 2015-09 to 11 | 92.3% | 24.4 | 10,990 | 290 | 2.6% | 115 | 7 | 2.7% | 0% |
| 2015-06 to 08 | 87.6% | 24.4 | 14,413 | 317 | 2.2% | 151 | 6 | 2.6% | 0% |
| 2015-03 to 05 | 82.2% | 24.2 | 16,837 | 190 | 1.1% | 177 | 6 | 0.8% | 0% |
| 2014-12 to 2015-02 | 75.7% | 24.2 | 20,102 | 463 | 2.3% | 175 | 9 | 4.0% | 13.0% |
| 2014-09 to 11 | 70.5% | 24.2 | 16,225 | 452 | 2.8% | 169 | 9 | 2.7% | 0% |
| 2014-06 to 08 | 65.6% | 24.2 | 15,140 | 263 | 1.7% | 149 | 9 | 1.3% | 0% |
| 2014-03 to 05 | 60.0% | 24.4 | 17,262 | 267 | 1.6% | 175 | 14 | 1.5% | 10.9% |
| 2013-12 to 2014-02 | 54.9% | 24.2 | 15,913 | 653 | 4.1% | 153 | 13 | 5.0% | 3.7% |
| 2013-09 to 11 | 50.3% | 24.2 | 14,329 | 604 | 4.2% | 149 | 11 | 2.7% | 0% |

* Floor (SPLIT-14): every window trains on at least 50.3%; no window under half, no exception needed. Least test
  window 10,990 rows (scored unit = row, log loss has no group input), far above 33.
* Count (SPLIT-15): target 9 (two thirds of 309,907 rows → 3 repeats → 9 splits); 10 reached, each with its own
  training side. A window before 2013-09 would train under half. The newest window is a test window.
* Window choice: consecutive quarters walking back from the newest. SPLIT-15 asks for a reason for a walk-back; here
  the floor is the reason (the eligible history is 2013-09 to 2016-02, and ten quarters fill it), and the windows
  span the cycle maximum (2014) and the decline. The rising phase (2010 to mid-2013) cannot be tested above the
  floor: inherent, nothing to change.
* Gap (SPLIT-10): the label is the largest flare in the 24 h after `obs_end`; the newest training row ends 24.2 to
  24.4 h before each window, so every training label is closed at the cut. The 24 h gap also exceeds the 12 h
  observation window, so no training instance shares an observation step with a test instance. Flare reports (GOES
  event lists) arrive within hours, so no further label delay; `label_known_by="train_end"` not needed (the source
  states no snapshot lag).
* Time column = prediction point (USE-3): `obs_end` is the end of the observation window, the moment the forecast is
  issued. No input is issued ahead of it (no forecast-type input), so no planning gap.

**Newest period complete**

| month | rows/day | regions/day | M/X rate |
|---|---|---|---|
| 2015-09 | 107.9 | 7.77 | 5.2% |
| 2015-10 | 123.6 | 6.65 | 1.5% |
| 2015-11 | 130.7 | 7.17 | 1.6% |
| 2015-12 | 156.7 | 8.30 | 0.5% |
| 2016-01 | 133.8 | 7.32 | 0.5% |
| 2016-02 | 130.7 | 8.57 | 2.3% |
| 2016-03 (excluded) | 68.5 | 6.07 | 0% |
| 2016-04 (excluded) | 52.7 | 6.54 | 0% |
| a year earlier: 2014-12 / 2015-01 / 2015-02 | 239.5 / 207.5 / 223.1 | 12.7 / 11.0 / 12.5 | 3.8% / 2.1% / 0.8% |

The newest quarter has as many rows and regions a day as the quarter before it (more, in fact), and February 2016 has
a normal M/X rate, so no download cut and no dropped open outcomes; the fall against a year earlier follows the
cycle's decline that already shows in Sep to Nov 2015. The history cut at 2016-03-01 sits right where the release
halves (68.5 rows a day in March 2016), as the definition says. `time_newest_period_short` would not fire.

**Regime: known and new regions (SPLIT-13)**

The splits comment says the forecaster predicts "both regions it has watched and new ones", and that a region
crossing a cut has its earlier rows in training. Measured: only 0.8% to 5.0% of the test rows (median about 2.6%)
belong to a region with training rows, and 97% or more of the M/X rows in eight of ten windows come from regions
first seen in the window (0% known in seven windows; 13%, 11% and 4% in the other three). A HARP's instances span a
median of about four days (94 hourly instances), so few regions straddle a quarterly cut. In effect each window
scores new regions; that is also what the forecast centre faces most of the time (regions emerge on the disk or rotate
on), so the leaf and the split stand. Text note only: the comment could give this share so a reader does not expect a
known-entity task.

**Training side under "features read later"**

The definitive SHARP series of a region is processed after its passage, so at a refit the rows of regions still on
the disk would not exist yet in this form. Alternative training sides that drop the rows of HARPs whose last instance
is at or after the cut (0.10% to 0.39% of the training rows), or within 14 days before it (0.6% to 2.7%), change a
regularised LightGBM (no date, 2 seeds) by -0.0029 to +0.0006 log loss per window and the fitted helicity by at most
0.0005 (shipped / at cut / 14 d, newest window: 0.0241 / 0.0235 / 0.0231; oldest: 0.0782 / 0.0794 / 0.0801). No
shortcut through the region's own rows: SPLIT-9 is met by the shipped split. (The test-side question, definitive vs
near-real-time inputs, is a column/LEAK-10 matter, measured in the definition; not re-run here.)

**Notes, ranked**

1. **Few flaring regions per window (inherent; SPLIT-16).** The newest window's 131 M/X rows come from 2 regions
   (both new), and six windows rest on 6 to 9 flaring regions, so a window's score turns on a handful of regions.
   SPLIT-16: few positives are part of the task, log loss is defined on every window; the splits comment already says
   it. Accept with the split decision, no new item.
2. **Event-rate shift across the windows (inherent).** M/X rate 4.2% in the oldest window, 1.0% in the newest,
   training sides about 2.0%: a model is scored on calibration under the cycle's shift. Part of the use case
   (operational forecasts face it); already in the metric reason.
3. **Text: the known-region share.** "both regions it has watched and new ones" is true but the measured share of
   known-region test rows (0.8% to 5.0%) and M/X rows (0% in seven windows) is not given; mildest remedy: one clause
   in the splits comment. No split change.

Nothing found on: gap, floor, window count, newest-period completeness, time column meaning, training rows with open
labels, overlap of observation windows across the cut, rows read later on the training side.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

**Domain practitioner: swan_sf_solar_flare (second round, fresh panel)**

Actor: the duty forecaster of a space-weather forecast centre (NOAA SWPC, UK Met Office MOSWOC style) who issues the
probability of an M- or X-class flare in the next 24 h, per active region and for the whole disk, for satellite,
aviation (HF/polar routes) and grid operators.

**Verdict**

**Fit: approximate** (agree with the definition). One sentence: the row, label timing and later-quarter split are
the forecaster's own hourly per-region forecast, but the inputs are the definitive (later-read) SHARP series and the
M1.0 threshold sits on the pre-2020 scaled GOES catalogue, so the task is a close stand-in rather than the operational
forecast. **Metric scores the decision: yes** (log loss is the right choice; Brier skill score would be the field's
habit, but it ranks the same family of proper scores; see 5).

**My answers as the forecaster**

1. **Inputs at the prediction point.** I have every column at the end of the 12 h window, in its near-real-time
   form: SHARP NRT keywords (not the definitive ones; the definition measures this, 0.969 vs 0.967 ROC AUC on one
   six-month window), the GOES event list and flux, the region's position. I would not have the six Lorentz-force
   parameters in NRT (named in the note). I would *also* always have: the McIntosh and Mount Wilson classes from the
   daily SRS (beta-gamma-delta is my strongest single cue), and the region's flare record beyond 12 h. The flare
   record I tested (below): a longer history adds nothing. McIntosh/Mt Wilson is not in the release; the SHARP
   parameters carry the same size/complexity information, so I would not ask for it (not tested).
   The date `obs_end` I would not feed a flare model (the definition says so and measures the cost).
2. **Target.** Yes, the M-or-X-in-24 h event is what my product states and what operators act on; I want a
   probability, not a class. One definitional gap the definition does not name: the flare classes of 2010-2016 in the
   catalogue SWAN-SF used (released April 2020) are almost certainly on the GOES-13/15 fluxes scaled by 0.7, which NOAA
   removed in 2020; today's operational M1.0 is 1e-5 W/m^2 true flux, the release's M1.0 is 1.43e-5. Measured on the
   label magnitudes in the file names: the positive share goes from 1.96% to 2.62% of the 309,907 rows (+2,045 rows, +34%) under the
   unscaled threshold. Model ranking does not change (table B), so this is a note, not a rebuild.
3. **One row = one decision; test data.** A region-hour is one issue of a per-region forecast (research systems
   issue hourly; SWPC issues daily). The quarter-ahead windows trained on the past are what I face: the regions on the
   disk next quarter, new and already watched. The 24 h gap is the label's own delay. My headline product, though,
   is the full-disk probability, and the release lacks regions beyond 70.7 degrees and flares not assigned to a
   numbered region, so the disk view built from it is partial (it cannot be fixed from this release).
4. **Would I use it?** I would trust a model that is calibrated across the cycle (rates 1.0% to 4.2% per window) and
   beats the persistence/helicity baseline; I would distrust one trained on definitive inputs until checked on NRT
   (the definition did that check on one window), and any model reading the date.
5. **Metric.** Log loss of M-or-X vs rest per region-hour, from context. Operational verification uses probabilistic
   scores (BSS, reliability; Leka et al. 2019 also report TSS/ApSS), at the full-disk, once-a-day level. Proper and
   probability-based, so MET-8 holds and MET-6 rightly rejects TSS/HSS (no fixed threshold). The unit question
   (MET-1, MET-2): I tested whether region-hour log loss picks the same models as full-disk-hour log loss (disk
   probability 1 - prod(1 - p_i) over the regions in the hour; disk label = any region flares). Same mean order on the
   ten windows (table A); per-window orders swap between close models on 7 of 10 windows, as expected for near ties.
   MET-18 does not apply: I choose between regions (which region to warn on), the regions are not groups I work
   inside. Metric I would choose: log loss (or Brier, equivalent in intent); no change proposed.

**Gaps, ranked by how much they change the task**

1. **Definitive vs NRT SHARP inputs** (Features: Read Later). Already named, measured (one window) and the reason
   for `approximate`. Small for a model, larger for the raw helicity. No new finding.
2. **Label threshold on the scaled GOES catalogue** (new). +34% positive rows under today's calibration; model ranking
   unchanged (table B). Options: A ship as is with a note in `curation_comments` (the threshold is M1.0 on the
   catalogue's scaled classes, about M1.4 on today's scale; the source's own definition), B relabel at true flux
   (departs from the source's binary schema, MET-2/USE-5 for little gain). Recommendation: **A**, one note. To verify
   before writing: that the SWAN-SF labels come from the scaled NOAA list (the Dataverse release date, 2020-04-24,
   predates NOAA's May 2020 change).
3. **Unit: region-hour vs the full-disk daily product.** Measured: no change in mean model order (table A). An
   inherent stand-in, no action; at most a half-sentence in the metric reason.
4. **Inputs a forecaster always holds but the release lacks** (McIntosh/Mt Wilson). Not testable from the release;
   no action. Longer flare history (the region's previous 12 h window, hours tracked): tested, no gain (table C), so
   the 12 h history is enough.
5. **Coverage <= 70.7 degrees from disk centre.** Operational SHARP-based systems use the same cut; matches the
   setting of a SHARP region model (USE-8 selection paragraph: setting shares it). No action.

**What an expert would change**

Only the note on the GOES scaling (gap 2). The rest of the definition (task, split, metric, the measured NRT note,
the date note, the LEAK-9 protocol line) is what I would have written.

**Evidence**

Models refit per window on every row with obs_end + 24 h <= cutoff, tested on the following three months, the ten
shipped cutoffs; features = the 127 shipped columns minus `obs_end`. `lr_all`: logistic regression (C 0.05) on
sign-log1p, median-imputed, standardised features; `lgb_reg`: LightGBM (15 leaves, lr 0.03, 400 trees, min child 300,
subsample 0.8, colsample 0.5, lambda 5); `lgb_default`: LightGBM defaults; `helicity_lr`: logistic on
log1p(`TOTUSJH_last`); `dummy`: training rate. One seed.

Table A. Mean log loss over the ten windows, and mean rank (1 = best), shipped label:

| model | region-hour LL | rank | full-disk-hour LL | rank |
|---|---|---|---|---|
| lr_all | 0.0530 | 1.3 | 0.3158 | 1.5 |
| lgb_reg | 0.0564 | 2.0 | 0.3343 | 2.0 |
| helicity_lr | 0.0586 | 2.7 | 0.3436 | 2.6 |
| lgb_default | 0.0713 | 4.0 | 0.4248 | 4.2 |
| dummy | 0.1132 | 5.0 | 0.4707 | 4.7 |

Full-disk hours per window 1,713 to 2,043; share of disk-hours with an M/X flare in 24 h: 6.9% (2015-12) to 29.5%
(2013-09). Per-window rankings differ between the two units on 7 of 10 windows (swaps among close models).

Table B. Same, label at unscaled GOES flux (class magnitude / 0.7 >= M1.0):

| model | region-hour LL | rank | full-disk-hour LL | rank |
|---|---|---|---|---|
| lr_all | 0.0645 | 1.3 | 0.3606 | 1.3 |
| lgb_reg | 0.0671 | 2.0 | 0.3740 | 2.1 |
| helicity_lr | 0.0714 | 2.9 | 0.3948 | 2.7 |
| lgb_default | 0.0834 | 3.8 | 0.4740 | 4.2 |
| dummy | 0.1417 | 5.0 | 0.5442 | 4.7 |

Positive rows: 1.96% shipped, 2.62% unscaled (+2,045 rows); per window 131 to 653 shipped, 193 to 847 unscaled.

Table C. Longer flare history: the B/C/M/X counts of the region's window
ending 12 h earlier plus hours since its first instance (both known at obs_end), log loss difference (with - without),
LightGBM mean of 2 seeds:

| model | mean diff | windows better |
|---|---|---|
| lr_all | +0.0004 | 5 of 10 |
| lgb_reg | -0.0002 | 6 of 10 |

Noise-level; no change.

**Rules cited**

USE-1, USE-3 (prediction point holds), USE-5 (label: the source's M1.0 schema; the scaling note), USE-6 (NRT
inputs, flare history), USE-8 (approximate for the definitive series; coverage selection shared by the setting),
USE-10 (known regions, temporal split); MET-1, MET-2 (unit tested), MET-6 (TSS/HSS rejected, correctly), MET-8 (proper
score), MET-9 (no case for PR AUC), MET-10 (ceiling of ROC AUC), MET-18 (not applicable).

**Sources**

Angryk et al. 2020, Sci. Data 7:227 (via the definition); Ahmadzadeh et al. 2021 ApJS 254:23 (via the definition);
Leka et al. 2019 ApJS 243:36 (full-disk 24 h comparison, BSS/ApSS/TSS); GOES XRS scaling: NOAA GOES-17 EXIS XRS L1b
readme (https://www.noaasis.noaa.gov/pdf/ps-pvr/goes17/EXIS/XRS/Full/GOES-17_EXIS_XRS_L1b_Full_Maturity_Readme.pdf),
sunpy issue 4376 (https://github.com/sunpy/sunpy/issues/4376), Hudson et al., "The greatest GOES soft X-ray flares"
(https://arxiv.org/pdf/2310.11457).

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Blind review: swan_sf_solar_flare**

**Verdict: include with changes.** The task is real and the time-ordered evaluation holds; one current-size feature already matches the full gradient-boosted model, so method separation depends on the metric and the number of folds.

Method: clean-room 200k-row sample (2010-05-01 to 2016-02-29, 2.0% positive), 10 expanding time windows (first 50% train, ~10k-row test windows 2013-08 to 2016-02), LightGBM 400 trees. Publisher pages refused fetches; source facts from search snippets and the arXiv 1911.09061 abstract.

**Concerns, most serious first**
1. **One feature matches the full model.**

| Model (mean of 10 windows) | AUC | AP |
|---|---|---|
| LightGBM, all 127 features | 0.967 | 0.419 |
| `TOTUSJH_last` alone (no fitting) | 0.962 | 0.424 |
| Logistic regression, 5 log features | 0.970 | 0.462 |
| LightGBM without flare/X-ray history | 0.965 | 0.428 |
| Flare-history score | 0.884 | – |

The ~120 skew/kurtosis/std columns add nothing measurable. Change: score with AP or log loss, not AUC.
2. **Few independent positives.** 95–420 positive rows per test window, consecutive hourly windows of a few regions; LightGBM AP per window 0.155–0.657. Keep all 10 windows, report the spread.
3. **No region identifier; random split leaky.** Random 80/20: AUC 0.998, AP 0.942 vs 0.967/0.419 on time split. 36-hour gap changes nothing; 0.2% of test rows have a training neighbour within 48 h. Document that only time-ordered splits are valid; HARP number as non-feature group column would make it checkable.
4. **`xr_max_12h` is full-disk, not the region's.** Identical across regions at each timestamp; 12.4% of rows without own M/X history show M-level flux. No leak (past 12 h), single-feature AUC ~0.72. Document; unclear whether `*_flares_12h` are region or full-disk counts.
5. **Coverage shorter than source.** SWAN-SF reportedly spans five partitions to 2018; table stops 2016-02 (2016 = 2.6% of rows). State the selection.
6. **Minor.** ~0.4% missing in skew/kurtosis; `n_missing_steps` 0–6; HC_ANGLE 0.2°–70.7° (±70° cut); no exact duplicates; no weight column in task.md.

**Could not check**
Full source paper; flare-to-region assignment and 24-h edge rule; rows outside the sample; region vs full-disk flare counts.

Sources: https://link.springer.com/10.1038/s41597-020-0548-x, https://arxiv.org/abs/1911.09061, https://arxiv.org/pdf/2103.07542

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Task gamer: swan_sf_solar_flare**

**Verdict: gameable, badly.** On the test windows the label is recovered exactly for most positive rows from the flare-history columns of the same active region's later test rows: log loss 0.0595 → 0.0149 (mean of 10 splits).

**Honest baseline:** untuned LightGBM unstable (0.1289 overall; split r7 0.641). Reference: regularised LightGBM (300 trees, lr 0.03, min_child 200, subsample 0.8, colsample 0.5) mean **0.0595**; training prior 0.1132; noise column moves mean 0.0001–0.0002 (noise floor).

| # | Exploit | Honest | Exploited | Gain (per split range) | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Link each row to its region's rows 12 h and 24 h later (nearest match on 5 magnetic totals + HC_ANGLE), read M_flares_12h+X_flares_12h; p=1 if >0, ≈0 if both later rows exist and are 0, else model | 0.0595 | **0.0149** | 0.045 (0.018–0.076) | No (reads next-24 h flare counts) | Drop the 5 flare-history columns, or thin test rows |
| 2 | Same as 1 as LightGBM features (arfut12, arfut24, has12, has24) | 0.0595 | 0.0179 | 0.042 (0.015–0.075) | No | same |
| 3 | No linking: whole-Sun M/X count and GOES max 12 h/24 h later from any region's rows | 0.0595 | 0.0253 | 0.034 (0.005–0.054) | No | same |
| 4 | Future magnetic changes + track-end flags, flare columns dropped | 0.0611 (no-history honest) | 0.0603 | 0.0008 | No | small (~4x noise floor) |

**Mechanism.** Rows are hourly 12-h windows per region; region id not shipped. Label = M/X flare in next 24 h; M/X_flares_12h count that region's flares in the last 12 h. So label(t) = count(t+12h)+count(t+24h) > 0. Where both later rows were linked: 0 false positives, 2 false negatives of 173,614 rows. Consecutive-hour rows of a region sit close on log magnetic totals and HC_ANGLE: 96.7% get a next-hour link, labels agree 99.89%. Rule covers 78% of all positives, 34–89% of test positives per split (rest: regions leaving the disk within 24 h). Without linking, whole-Sun later counts give 0.025 because flare counts and xr_max_12h are nearly identical across regions at a time.

**Mildest fixes:** drop B/C/M/X_flares_12h and xr_max_12h (honest model loses 0.0016, 0.0595→0.0611; attack 4 shrinks to 0.0008); or thin test windows so no test row has a later same-region test row within 24 h (needs HARP number). A temporal split alone cannot fix it: the leak is inside each test window.

**No flaw hurting an honest model:** ~24 h gap train→test; dropping flare history does not help (0.0611 vs 0.0595), so those columns are real signal for a deployed model.

**Found nothing:** row order (next-row label agreement 0.9628 vs 0.9615 chance); obs_end as feature (0.0717, worse); format-only model 0.0619 (values, not recording: R_VALUE_last==0 rate 0.005% vs 4.5%); minute-of-hour weak region proxy; 21 NaNs in xr_max_12h, no class pattern; copies across split none (1-day gap).

**Could not check:** lookup in Dataverse partitions (trivial, not ranked); flares at window edge; no write-up of the within-test leak found (arXiv 1911.09061, 2206.07197 note >91% window overlap).

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Precedent check: swan_sf_solar_flare (second round, fresh panel)**

Decision register: 7,307 decisions, 108 flags. Its flags for this dataset's rules are the generic `opposite_outcomes`
on LEAK-10 (67 keep / 4 exclude) and TP-4 (15 keep / 5 exclude); I read the cases behind the pairs that share this
dataset's mechanism. For SPLIT-10 I also read a pending rewrite of the rule that makes it a Must.

**Verdict**

One real departure: the definitive SHARP series kept under LEAK-10 (Must) on a null gain measured in ROC AUC on one
window, where the closest precedents with locatable late values (melbourne_housing_market, zillow_prize) blanked them
at a gain as small, and where the declared metric is now log loss. Every other decision follows its precedents.

**Per decision**

| # | Decision (from the definition and CC lines) | Rule | Status | Closest precedents |
|---|---|---|---|---|
| 1 | Definitive SHARP series kept, `Potential leak, kept on purpose:` note, fit approximate | LEAK-10 (Must), LEAK-7 | **departs, reason stated but incomplete** (below) | melbourne_housing_market and zillow_prize (blanked, Lennart 2026-10-21); onlinenewspopularity, medical_facility_operational_data (kept, late cells not locatable); london_passenger_mode_choice (kept under the fourth clause, Andrej 2026-12-09); economic_well_being_prediction_challenge (Myunghwan 2026-10-31: "later-created measurements of past states are acceptable; fields describing a later state ... are not"); oilseed_rape_tissue_ftnir (spectra read later, kept) |
| 2 | Ship over `TOTUSJH_last` (tuned logistic -0.0050 log loss, SD 0.0035, ahead on 8 of 10; tuned LightGBM -0.0009, SD 0.0089, 7 of 10) | TP-4 (Must), step 1 then 2 | consistent | breast_cancer_prediction retired on a match (-0.0002, sd 0.0005, 17 of 30; 2026-11-30); sepsis_survival_minimal_clinical_records retired at +0.001 AUC with no spread (Andrej 2026-11-10); pheochromocytoma kept at +0.023 AUC (2026-11-29); deafness_gene_carrier kept (Andrej 2026-11-26); california_house_prices_2020, expresso_churn_prediction_1m (natural core kept). The helicity is the field's top SHARP parameter (natural core) and the best method's gain is about 8% of the log loss, far from a match. The tree models only match the feature; TP-4 compares against the best methods, so this does not change the step-1 outcome |
| 3 | `log_loss` from context instead of the ROC AUC fallback | MET-8, MET-10, MET-6 | consistent | danish_ed_triage_30day_mortality, gusto_i_mi_mortality, heart_disease, nhamcs_ed_death_after_triage (binary log loss from context where absolute risk is acted on and the field verifies calibration); pump_it_up (Andrej, 2026-12-01). The MET-10 ceiling factor (AUC 0.92-0.99 for every method, one raw column included) is argued with numbers |
| 4 | `xr_max_12h` and the flare counts kept, protocol line | LEAK-9 | consistent | mortgage, rain_in_australia, bias_correction (amended 2026-11-29; sweep 2026-11-30): protocol line, no change to frame or splits. This round's `probe later-rows`: 0 of 1 flagged |
| 5 | In scope after the 1D CNN check (mean difference < 0.0001 log loss) | SEL-12, SEL-15 | consistent | SEL-15's infrared_thermography_temperature (a physical quantity read through an imaging device is a measurement, not an image descriptor); SHARP keywords are integrated physical quantities. SEL-12's per-dataset test was run, not assumed |
| 6 | Temporal windows on `obs_end`, leaf `L-ORDER.windows`; regions that cross a cut stay on both sides | SPLIT-13, USE-10, split tree | consistent | the leaf's examples (diabetes_130_us, hotel_booking_demand); the use case names both watched and new regions, which SPLIT-13 treats as part of the task |
| 7 | Ten 3-month windows, 50.3% to 95.8% training, newest window 2 flaring regions / 6 flares | SPLIT-12, SPLIT-14, SPLIT-15, SPLIT-16, SPLIT-17 | consistent, stated reason | The source is silent on cadence; SPLIT-12 asks to say so and what is assumed, and the refit check (no ageing without the date) is the stated reason the cadence is free. SPLIT-15's ban on shortening concerns a length the use case sets, which it does not here. SPLIT-16: "Few positives in a test window are part of the task", a window without a positive matters only for a ranking metric (log loss is not one). Scored unit is the row (SPLIT-33), every window holds 10,990+ rows. Walking back from the newest is forced by the 50% floor (a window before 2013-09 trains on under half), which SPLIT-15 accepts as a reason |
| 8 | Gap 24 h = the label's delay | SPLIT-10 (Should; Must in the pending rewrite) | consistent | The label (GOES event list) is known about a day after the prediction point; the pending rewrite's "train as deployed" wording is met. The later existence of definitive rows (up to about two weeks) is not a label delay: as deployed, a forecaster's recent rows are near-real-time and exist at once, so it belongs to decision 1, not to the gap. If decision 1 ends with a rule that treats the definitive rows as "the forecaster's rows", the gap question returns (a HARP-completed-by-cutoff filter, the exact form the pending rewrite prefers) |
| 9 | History cut at 2016-03-01 (a thinning release, holes of months) | SPLIT-20, SPLIT-15 | consistent | brazilian_ecommerce (orders after the last survey cut), ames_housing (the extract's cut month): a collection change at the release's end cut off with a decision table. `collection_period` keeps the source's span (records.md: never the built container), as ames and brazilian do |
| 10 | Date `obs_end` kept as an input although it hurts | definitions.md `time_of` | consistent | "the score with or without the column does not [decide]"; the actor holds the date. The note gives the cost; no precedent drops a prediction-time date on a score |
| 11 | Pure-value warning `C_flares_12h = 0` accepted | evidence.md pure-value row, case 2 | consistent | amazon_employee_access, aps_failure: an ordinary category effect on a 94-98% base rate (here 98.0%), a feature known at the prediction point |

No drift found: Andrej's TP-4 calls (audiology, ljubljana, sepsis retired; deafness, swan kept) line up with the size of
the gain over the rule; his metric calls (pump_it_up, swan) both move to log loss on calibration grounds. No third
exception of one kind found.

**Decision 1: where it departs**

* **Which clause.** The definitive series is the same magnetograms reprocessed after the region's passage: final
  calibration (a later-created measurement of a past state, which Myunghwan's 2026-10-31 call and oilseed_rape accept)
  and the HARP's identity after the whole passage ("regions that merge later can already be one HARP early on": part
  of a later state of the unit). The fourth clause (a service's later value, london_passenger) does not cover it: its
  test (1) fails (the HARP is tracked on images after the prediction point) and so does test (2) (the series is
  computed per unit, the HARP itself). So the keep rests on the second clause, "a value read at a later pull".
* **Locatable or not.** The second clause blanks late cells "where [they] can be located" and keeps with a note only
  where they cannot, "when the part that can be traced shows none". Here every row is late and the as-deployed value
  exists for every test window (NRT archived from 2012-09-14, 90% of the 2014-09 test rows with 48+ of 60 steps). By
  the clause's letter the cells are locatable; blanking would remove the task, so the analogue of melbourne's fix is a
  substitution, not a blank. The record states why it keeps instead: the swap moved LightGBM's ROC AUC 0.969 to 0.967
  (rebuild error 0.004), NRT lacks the six Lorentz-force parameters and the training rows before 2012-09.
* **The opposite outcome.** melbourne_housing_market and zillow_prize (Lennart, 2026-10-21): late values located and
  blanked at a measured cost of +0.0011 to +0.0016 RMSE, with the line "a 'removing it changes no score' test alone is
  still no reason to keep". Swan's test is better than a removal test (it swaps in the as-deployed value), which is a
  real distinguishing fact, but the size of the effect alone kept it.
* **The metric.** The swap was measured on ROC AUC, on one six-month window, before the metric changed to log loss.
  NRT values run about 20% higher (median ratio 1.20, 10th to 90th percentile 1.07 to 1.51, uneven across regions): a
  scale shift that ROC AUC ignores and log loss scores. The record's own 12-09 metric reason is calibration. Andrej's
  standing objections apply: an issue is not harmless because the metric ignores it (credit_g 2026-10-15), and a null
  gap does not clear a shown mechanism (aegis / sarcoma, 2026-12-03).
* **Under the ranking.** LEAK-10 is a Must. Neither the note nor the CC line names a higher Must the keep serves; the
  reasons given are a measurement and the cost of the alternative. That is the shape the principles treat as an
  amendment, not a silent exception.

**Draft issue (review shape)**

Keep the definitive SHARP series under LEAK-10 when the swap to the near-real-time series was measured only in ROC AUC?

**Problem:**
* Every feature comes from the definitive series, processed after the region's passage (final calibration and the
  HARP's identity after the whole passage); the near-real-time series a forecaster reads exists for every test window
  (from 2012-09-14), so the late values are locatable.
* LEAK-10's later-read clause blanks locatable late values (melbourne_housing_market, zillow_prize, blanked at +0.0011
  to +0.0016 RMSE, 2026-10-21) and keeps with a note only where they cannot be located; the fourth clause
  (london_passenger_mode_choice) fails its tests (1) and (2) here.
* The kept note rests on one six-month window (2014-09) in ROC AUC: 0.969 definitive, 0.967 NRT, 0.973 rebuilt
  definitive. The declared metric is now log loss, and NRT values run about 20% higher, unevenly by region: a
  calibration shift ROC AUC cannot see.
* The NRT rebuild for 2014-09 exists (from the first round, 174 MB), so a log-loss re-measure costs one job.

| Option | What | Pro | Con |
|---|---|---|---|
| a | Keep, recorded as an exception with its fact: the late part is a reprocessing of the same observations (calibration, tracking), blanking removes the task, and the as-deployed swap was measured; re-measure the 2014-09 swap in log loss and state it in the note | follows the evidence the record has; one job; makes the note hold for the declared metric | an exception to a Must with no higher Must; if log loss moves, it reopens |
| b | Test windows on NRT inputs for the 18 parameters it has (train on definitive, test as deployed), the six Lorentz parameters dropped | as deployed: train on the archive, predict on the real-time feed; removes the leak at its source | a task change (own PR); 10% of test rows lack 48 NRT steps; NRT must be fetched for all ten windows; drops six physical parameters |
| c | Amend LEAK-10: a reprocessed (definitive) science series stays with a note when swapping in its real-time counterpart on a test window leaves the declared metric unchanged and the reprocessing uses no outcome | turns a one-off into a rule the next instrument dataset can use (other HMI, GOES, satellite products) | a rule change on one case; must state what "unchanged" means against the seed spread |
| d | Treat it as melbourne/zillow: drop or blank the definitive values | strict reading of the Must | there is nothing left to predict from; retires the dataset |

**Recommendation:** (a) with the log-loss re-measure, and (c) if it holds, so the next definitive/NRT dataset does
not need a fresh exception. If the log-loss gap exceeds the seed spread, (b).

Footnotes: LEAK-10 (Must; second and fourth clauses), LEAK-7 (smallest fix), MET-8 (the declared metric), principles.md
"Exceptions and amendments".

**Smaller observations (no departure)**

* `TP-4`: the comparison runs on the definitive inputs, where the raw helicity is 0.025 ROC AUC stronger than on NRT;
  this favours the baseline, so the ship call is conservative on that axis.
* The screening named SPLIT-13 (region as a group); the shipped split leaves regions on both sides of a cut. The
  use case (regions on the disk now, watched and new) is the stated reason; consistent with SPLIT-13's wording.
* Sibling `solar_flare` (UCI, `TBD -> 2nd Tier`, Outdated): same target, different source, no duplicate (PROV-4); no
  retirement for better data is implied by this record and none is on record as decided.

</details>
