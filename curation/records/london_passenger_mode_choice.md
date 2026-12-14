---
unique_name: london_passenger_mode_choice
name: London Passenger Mode Choice (LPMC)
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 5
tags:
- AI-Filled (Verify)
- Non-IID (Temporal)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
- 'Features: Read Later'
- Survey
original_source: Website
year: '2018'
collection_period: Apr 2012 - Mar 2015
domain: social science
required_split:
- Temporal (NON-IID)
problem_type: Multiclass Classification
original_data_state: One Table
source_links:
- https://doi.org/10.1680/jsmic.17.00018
- https://transp-or.epfl.ch/data/lpmc.dat
- https://transp-or.epfl.ch/documents/technicalReports/CS_LPMC.pdf
v2_path: datasets/_dev/tabarena-v0pt2/london_passenger_mode_choice/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 5: the London Passenger Mode Choice dataset, 81,086 trips of 31,954 people in 17,616 households from Transport for London's travel diary survey (April 2012 to March 2015), each with the chosen mode (walk, cycle, public transport, drive) and the level of service of all four alternatives; a documented multiclass task built for the planner's mode-choice models, with survey years and households for a non-IID split.
- Source: Hillel, Elshafie and Jin, "Recreating passenger mode choice-sets for transport simulation: A case study of London, UK", Proceedings of the ICE, Smart Infrastructure and Construction 171(1):29-42 (2018, https://doi.org/10.1680/jsmic.17.00018; not readable here, ICE and CORE answered 403 or a bot wall); data and case study at EPFL's transport lab (https://transp-or.epfl.ch/data/lpmc.dat, file of 2019-10-24, previewed; https://transp-or.epfl.ch/documents/technicalReports/CS_LPMC.pdf, read). As published: one tab-separated table of 32 columns: ids (`trip_id`, `household_id`, `person_n`, `trip_n`), `travel_mode` (1 walk, 2 cycle, 3 public transport, 4 drive), purpose, fuel type, fare type, bus fare scale, `survey_year` and the travel date and start time, age, sex, licence, car ownership, straight-line distance, and the predicted durations, interchanges, costs and traffic variability of the four alternatives. "The approach uses an online journey planner to generate the routes for four transport modes"; "Expansion factors are provided for using the data for forecasting, though are not provided with the LPMC."
- Use case: the case study: "The objective was to be able to predict how people will react to changes to the transport network and conditions, to allow for more efficient transport network management and investment planning"; a transport planner, before a change to the network, predicts each traveller's mode from the options' times and costs. Fit direct for trip-level mode prediction (the level-of-service values are modelled, as in practice). Regime: temporal by survey year (the run's Assessment says Hillel's protocol trains on the first two years; not verified, paper unreadable), with households kept whole inside it (SPLIT-13); to settle.
- Siblings and duplicates: none (grep: mode choice, swissmetro, lpmc, travel mode). External collections: Biogeme's example data (https://biogeme.epfl.ch/) and the Zotero paper arXiv 2605.26559 ("Auditing and Fixing Economic Validity in Tabular Foundation Models for Discrete Choice", 2026, one of its two transport datasets), both moved here from the source links (PROV-12).
- Better data: from the curator's Zotero collection (item 201); no further search this round.
- Papers and pages: Hillel et al. 2018 (the data fusion and the models built on it); the case-study PDF (variable table, descriptive statistics); arXiv 2605.26559.
- Metric: none found in what could be read (the case-study PDF states none; the paper's evaluation section was not reachable), so the fallback `log_loss` for four classes (MET-1, MET-8), which also matches the log-likelihood that choice models are fit and compared on; check the paper's own criterion before adding. Inputs: none.
- Risks for /add-dataset: the paper's split and metric not read; trips of one person and household are correlated (SPLIT-29, keep households whole); level-of-service values come from a journey planner, not observation (a known approximation, no leak); licence "research and education" with a citation request (EV-4: no reason for a verdict).
- Priority: gap + (multiclass is thin; transport is a new domain), use case + (the source names the planner's decision), source + (a peer-reviewed paper and a variable codebook), shape + (81,086 trips, mixed features, years and households), no known risk.

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the curator's Zotero collection, item 201: "Auditing and Fixing Economic Validity in Tabular Foundation Models for Discrete Choice".
- as published: 81,086 trips by 31,954 people in 17,616 households, April 2012 - March 2015 (three survey years); 32 columns: trip purpose, date and start time, age, sex, licence, car ownership, fare type, distance ...; target: chosen travel mode: walk, cycle, public transport, drive (4 classes); access: open.
- Why: revealed-preference choices with level-of-service features known before the trip; the standard ML benchmark for mode choice; no record
- Adds: a transport mode-choice domain; household ids for grouped splits and survey years for a temporal split (Hillel's own protocol trains on the first two years). Level-of-service values are modelled from a journey planner, not observed; licence is 'research and education' with a citation request

**Assessment (AI, 2026-11-27):** collection facts set while building the folder, from the file and Hillel et al. 2018 (read at UCL Discovery, CC BY 4.0): `Survey` (LTDS, a rolling household travel survey; each household is surveyed on one day of the year), `Samples: Over Time` and `Time: Dated` (every trip carries its travel date, 2012-04-01 to 2015-03-31), `Entities: Recur` (17,616 households and 31,954 people with 1 to 33 trips; every household and person on one date, so no household spans two survey years), `Features: Read Later` (the level-of-service values were read from Google's directions API 'two weeks after the request', around 2016-17, and joined onto the 2012-2015 trips). No `Target:` tag: the diary records the mode with the trip. Corrections to the screening: the paper's split is found (train on April 2012 - March 2014, test on April 2014 - March 2015, 'to emulate the use case of predicting future trips') and its primary metric is the negative log-likelihood (log loss), chosen deliberately over accuracy; the EPFL page says 'can be used for research' (no 'education'), and the paper, which says the full dataset is its supplementary material, is CC BY 4.0.

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (text only, applied: LEAK-9 protocol line for co-travellers read from test rows, the late-read level of service relabelled a kept potential leak, the congestion-charge note, four sentences fixed); disputed: the window layout (SPLIT-12, SPLIT-15), the rule for the joint trips (LEAK-9, not LEAK-30) and the LEAK-10 reasoning (one later tariff, not no change), the last two settled; for the curator: issues H and 2. Priority 5: gap +, use case +, source +, shape +, risk 0 (the data file's licence is read only as "for research", no verdict by EV-4; the co-traveller channel is closed by the protocol line).

CC (2026-11-30, Andrej): the declared horizon (two months, no gap, windows starting 2015-02-01, 2014-12-01, 2014-10-01, 2014-08-01, 2014-06-01, 2014-04-01, 2014-02-01, 2013-12-01 and 2013-10-01) is checked, as the source names no refit cadence (it tests one held-out survey year), a model a year stale scores within 0.0025 log loss of a fresh one, so the length sets the count and not the difficulty, and nine two-month windows reach the target count with every window training on half the trips or more, as on sberbank_housing_market_forecasting ("Option B: Nine two-month windows."). The short newest period (every March is a fieldwork low) is accepted as a season.

CC (2026-11-30, Andrej): the data file's licence is accepted as read: ship with the note that the article is CC BY 4.0 and names the full dataset as its supplementary material, while the EPFL file's own terms say only "can be used for research" (issue 2, A).

**Assessment (AI, 2026-11-30):** `dataset check` on the nine two-month windows: 0 errors, 0 warnings (`time_newest_period_short` accepted), 81,086 rows, 23 features, 9 splits of 1 fold; test windows Feb-Mar 2015 back to Oct-Nov 2013 hold 2,623 / 4,397 / 5,097 / 4,306 / 5,330 / 4,567 / 2,822 / 4,303 / 5,121 trips and train on 96.8% / 91.3% / 85.1% / 79.7% / 73.2% / 67.5% / 64.1% / 58.8% / 52.4% of them, so none under half. Untuned LightGBM log loss 0.643 (SD 0.039) over the nine windows, against 0.643 (SD 0.037) on the six quarters; logistic regression 0.683 (SD 0.034). The co-traveller probe (0.638 to 0.607) was measured on the six quarters and is dated so in the definition.

**Assessment (AI, 2026-12-01):** issues 3 and 4 (open) measured on the nine two-month windows with the record's LightGBM (300 trees, learning rate 0.05; honest log loss 0.642). Without the 12 level-of-service columns (11 features left) it scores 0.713, worse on every window by 0.059 to 0.088. Co-travelling parties (household, date, start time and distance): 11,436 parties of 2 to 7 trips hold 26,348 trips (32.5%); party size and youngest age read from the other test rows lower log loss by 0.024 (0.015-0.030). Merged into one row per party (66,174 rows, with the party size, youngest age, members under 16 and licence holders as features) the honest model scores 0.626 per row and the same exploit gains 0.000 (-0.004 to 0.007).

**Assessment (AI, 2026-12-01):** issues 3 and 4 (open), second round of questions. Issue 3: the keep of the journey-planner columns rests on a ground the late-read rule does not name, and that rule is a Must, so it has no exceptions; an amendment drafted for the curator gives the ground three tests (every query input known at the prediction point, a service that holds no record of the unit, only an aggregate path from outcomes to the service) and excludes look-ups about the unit itself. Issue 4: a trip id (household, date, start time, distance; the file has no origin or destination) gives 11,436 parties of 2 to 7 trips holding 26,348 trips (32.5%), none with one person twice, and no party or household crosses any of the nine windows. Kept per trip with four party columns built from it (travellers, youngest age, members under 16, licence holders), LightGBM scores 0.609 against 0.642 (better on all nine windows, by 0.028 to 0.041), and reading the other test rows then gains 0.000 (-0.003 to 0.004); smoothing predictions within a party gains 0.0008 (0.0005 to 0.0010), down from 0.0075. Party size alone: 0.618. Scored once per party (weight 1/party size) the scores are 0.653 and 0.628.

CC (2026-12-09, Andrej): issue 3: the journey-planner columns stay under the amended late-read rule (option D, "Reply (D): Keep under the amended rule"): its new clause keeps a value a service computed later from inputs fixed at the prediction point when every query input is known before the trip, the service holds no record of the unit, and outcomes reach the service only in aggregate; the definition's note states the three tests for this dataset.

CC (2026-12-09, Andrej): issue 4: a trip id is built and party columns go on every trip (option E, "Reply (E): Trip id built, party columns on every trip"): the party key (household, date, start time, distance) is built in `_clean` and dropped, and four columns describe the party on all 81,086 trips (travellers, youngest age, members under 16, licence holders), taken as known when the mode is chosen; the protocol line stays.

**Assessment (AI, 2026-12-09):** issues 3 D and 4 E applied. `dataset check` 0 errors, 0 warnings (`time_newest_period_short` accepted as before): 81,086 rows, 27 features (23 plus the four party columns), 9 two-month windows. 11,436 parties of 2 to 7 trips hold 26,348 trips (32.5%); no party crosses a window. LightGBM (300 trees, learning rate 0.05) on the nine windows: log loss 0.609 (0.554 to 0.677) with the party columns against 0.642 without (better on 9 of 9 windows, by 0.020 to 0.041); logistic regression 0.650, class priors 1.140. Reading the party from the unlabelled test rows gains 0.028 (0.023 to 0.037) without the columns and 0.001 (-0.006 to 0.007) with them; averaging predictions within a party gains 0.0008 (0.0005 to 0.0012), left to the protocol line. The late-read note now cites the amended clause's three tests.

CC (2026-12-09, Andrej): the declared metric (`log_loss`, the source's negative log-likelihood) is checked, as implemented.

CC (2026-12-09, Andrej): the declared split (temporal on `travel_date`, nine two-month windows from Oct-Nov 2013 to Feb-Mar 2015, no gap, each trained on every earlier survey day) is checked, as implemented.

CC (2026-12-09, Andrej): verdict ship; every review issue and the horizon are resolved, the definition stays as built (four modes of `travel_mode`, 81,086 trips, 27 features, nine two-month windows on the travel date).

CC (2026-12-12, Andrej): issue 5: the four party columns stay on every trip with the actor named, as implemented (E): `use_case` names an activity-based simulation whose joint-travel step fixes the party before mode choice, and `fit_reason` and the party note say the party is our addition, not the source's, with 40% of its gain on solo trips.

CC (2026-12-12, Andrej): verdict ship; every review issue and the horizon are resolved, the definition stays as built in rows, features, split and metric (four modes of `travel_mode`, 81,086 trips, 27 features, nine two-month windows on the travel date, log loss).

**Assessment (AI, 2026-12-12):** issue 5 E applied, text only: `use_case` names the activity-based simulation whose joint-travel step fixes who travels together before each trip's mode is drawn; `fit_reason` says the source built the data for the per-trip mode choice and that the party columns are our addition, with 40% of their gain on solo trips (the fuel-cost scenario sentence moved to the level-of-service note to keep `use_case` at 61 and `fit_reason` at 69 words, under the summary-length check); the party bullet adds that 99.4% of parties share one mode (99.5% of member pairs, against 97.2% in Hillel et al. 2020), that the source's per-trip simulation does not hold the party, and the 40% on solo trips. `dataset check`: 0 errors, 0 warnings (`time_newest_period_short` accepted as before), 1 info; 81,086 rows, 27 features, nine two-month windows, unchanged; no probe re-run (no row or feature changed).

**Exception to LEAK-10 (2026-12-14, Andrej):** the level-of-service columns (`dur_*`, `pt_interchanges`, `cost_*`, `driving_traffic_percent`) stay although they were read from Google's directions API around 2016-17 for trips of 2012-15 and the congestion charge changed in June 2014, which the late-read clause would drop. What sets the case apart: every input of the query (origin, destination, weekday, start time) was fixed before the trip, the service holds no record of the trip, traveller or household, and outcomes reach the later network and tariff only in aggregate, so no trip's own mode can reach the values. Serves P3: they are the inputs the planner changes in its simulation; without them log loss rises from 0.642 to 0.713 on every window and the use case ends. This replaces the general clause added for this dataset on 2026-12-09 (issue 3 D), which is withdrawn from the rule.

## Review

**Outcome:** added; ship. 81,086 London trips of 2012-2015 with the mode each traveller took, the times and costs of
all four modes and the party each trip belongs to, tested on nine two-month windows (Oct-Nov 2013 to Feb-Mar 2015,
decided 2026-11-30) and scored by log loss, the source's own metric. Validity: a direct fit to the planner's simulation
the source built it for; no label crosses the split and every household sits on one date; the late-read
journey-planner values stay under the late-read rule's new clause for values a service computes from inputs fixed
before the trip (issue 3, D); the party is built from household, date, start time and distance and described on
every trip (issue 4, E), which leaves a test-row channel of 0.001 to 0.006 log loss (0.015 in one window) to the protocol line; issue 5 kept E on 2026-12-12 with the actor named, an activity-based simulation that fixes
the party before mode choice. Value: LightGBM 0.609 against 1.140 for
the class shares (logistic regression 0.650). Quality: at least 1,030 wrong congestion charges noted, four wrong
sentences fixed. The data file's licence ships with its note (issue 2, A).

**Main points:** Nothing open from the first round. Settled: nine two-month windows (H, B), the licence note (2, A), the journey-planner
columns under the amended late-read rule (3, D), and the party columns on every trip (4, E). Signed off 2026-12-09:
the declared metric (log loss) and split (nine two-month windows); verdict ship. Second round (2026-12-12): issue 5
decided E, the party columns stay with the actor named (an activity-based simulation that fixes joint travel before
mode choice); verdict ship. Nothing is open.

**Record judgment:** valid. A peer-reviewed dataset built for the planner's mode-choice simulation, with the source's
own later-year test and metric; no leak crosses the split, and every household sits on one date.

**Horizon:**

* **Verdict:** change to nine two-month windows (low confidence): the quarter is our assumption, the length barely
  changes the score, and with no cadence known the count decides, as on sberbank.
* **Length:** three months today, our assumption. The source tests a model trained on the first two survey years on
  the third ("a holdout sample from a future year", to emulate "predicting future trips") and names no refit cadence.
  The domain practitioner says a planner re-estimates every few years, never quarterly. Measured: the length sets the
  number of windows, not how hard they are (table below).
* **Experiments:** a model trained on a fixed 12 months, tested on each of the four newest quarters (April 2014 to
  March 2015) after a lag of 0 to 4 quarters; mean log loss over the four quarters, lower is better, untuned models.
  The season of the test quarter moves the score far more than the lag does (split audit, "Season").

  | Lag (quarters) | 0 | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|---|
  | LightGBM | 0.6776 | 0.6795 | 0.6801 | 0.6790 | 0.6782 |
  | Logistic regression | 0.6934 | 0.6940 | 0.6943 | 0.6944 | 0.6948 |

* **Gap:** none. The diary records the mode on the travel day, and a model a year stale scores the same (table above),
  so a gap for the survey's processing would change nothing measurable.
* **Time frame:** October 2013 to March 2015, every period that trains on at least half the trips; it holds the
  source's whole test year. The July-September 2013 quarter would train on 42.9% and is left out. Every March is a
  fieldwork low (860, 1,030 and 892 trips; March 2015's mode shares lie between those of 2013 and 2014), so the check's
  warning that the newest period is short is a season, not a cut.
* **Consistency:** on sberbank the source's test period was read as a benchmark hold-out, not the use case's horizon,
  and you chose the layout that reaches nine windows (issue 7, D)[^h-sber]. Here too the source gives a hold-out year
  and no cadence; no fact found sets this case apart. Six quarters stop short of nine[^h-count], and nine two-month
  windows all keep half the trips for training[^h-floor].
* **Panel:** the split auditor and the advocate keep the quarters (equal seasons, a larger newest window); the critic,
  the precedent checker and the mediator lean to nine two-month windows (option B); the domain
  practitioner leans to the source's year (C).
* **Options:** the training share of each window is the share of all trips before it; untuned log loss over each
  option's windows is information only, never used for the choice.

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | Six quarters (implemented) | `TemporalSplits(window=3, n_windows=6)`: Oct-Dec 2013 (train 52.4%), Jan-Mar 2014 (61.0%), Apr-Jun 2014 (67.5%), Jul-Sep 2014 (76.5%), Oct-Dec 2014 (85.1%), Jan-Mar 2015 (93.9%) | 6 windows of 6,942 / 5,304 / 7,248 / 6,955 / 7,134 / 4,983 trips; LightGBM 0.643 (SD 0.037) | equal seasons; the larger newest window; the split auditor's choice | 6 of the target 9; the quarter is as assumed as any length; the domain practitioner says planners never refit quarterly; departs from sberbank without a stated reason |
  | B | Nine two-month windows | `window=2, n_windows=9`: Oct-Nov 2013 (52.4%), Dec-Jan (58.8%), Feb-Mar 2014 (64.1%), Apr-May (67.5%), Jun-Jul (73.2%), Aug-Sep (79.7%), Oct-Nov 2014 (85.1%), Dec-Jan (91.3%), Feb-Mar 2015 (96.8%) | 9 windows of 5,121 / 4,303 / 2,822 / 4,567 / 5,330 / 4,306 / 5,097 / 4,397 / 2,623 trips; LightGBM not run | reaches the target of nine; follows sberbank; no overlap; no warning on the count | two months is just as assumed; the newest window (Feb-Mar 2015) holds 2,623 trips against 4,983, so the score on the deployment period is noisier |
  | C | The source's year, three 12-month windows a quarter apart | Oct 2013-Sep 2014 (52.4%), Jan-Dec 2014 (61.0%), Apr 2014-Mar 2015 (67.5%), overlapping | 3 windows of 26,449 / 26,641 / 26,320 trips; LightGBM 0.661 (SD 0.004) | the source's horizon; the domain practitioner's lean | neighbours share 9 of 12 months, close to one evaluation counted three times; overlap is allowed only where nothing else reaches three windows |
  | D | Half-years | Oct 2013-Mar 2014 (52.4%), Apr-Sep 2014 (67.5%), Oct 2014-Mar 2015 (85.1%) | 3 windows of 12,246 / 14,203 / 12,117 trips; LightGBM 0.644 (SD 0.039) | each window holds a winter and a summer half; the split auditor's compromise if a longer horizon is wanted | 3 of 9; no source names the half-year either |

* **Recommendation:** B, the mediator's lean: no cadence is known, the length barely changes the score, and the
  precedent then lets the count decide; A is consistent only if you name the quarter as the planner's cadence. With
  either, accept the check warning that the newest period is short (every March is a fieldwork low), and with A, C or D
  also the warning that the windows fall short of the target count, with the reason. **Decision:** A, B, C or D?

**Notes for the AI:** on B, set `TemporalSplits(window=2, unit="months", n_windows=9, min_train_fraction=0.5)`, check
that the test windows start 2013-10, 2013-12, ..., 2015-02 and that `splits_below_target` is gone. On A, the splits
comment names the quarter as the curator's cadence in place of "the quarter is an assumed cadence that the curator signs
off", and `splits_below_target` is accepted ("6 of 9; the quarter, signed off as the cadence, and the half-data floor
stop more"). On C, the leaf goes through `[ORDER.exception]` (overlapping windows), with a row in split_tree.md's
"Definitions that ship another split". Under every option accept `time_newest_period_short` in
`accepted_check_warnings` ("every March is a fieldwork low: 860 / 1,030 / 892 trips; March 2015's mode shares lie
between 2013's and 2014's"), rewrite `task_summary.split` and the count sentence of `splits_comment`, add the CC line to
the record, re-run `dataset check` and regenerate the README.

[^h-sber]: sberbank_housing_market_forecasting, issue 7, resolved 2026-11-19 (Andrej, D): nine one-month windows, "the
  use case ties no length"; the source's test period is how long one frozen model is scored, not how long a user keeps
  one.
[^h-count]: **SPLIT-15** (Should for the older windows, Must for the newest): the count aims at the target (nine here);
  fewer windows are accepted with the reason, and windows overlap only where the target cannot be reached otherwise.
  **SPLIT-12** (Should): the horizon, refit cadence, gap and time unit come from the use case and the source; where they
  are silent the splits comment says what is assumed, and the curator signs it off.
[^h-floor]: **SPLIT-14** (Must): at least three windows, each training on at least half the data (30% only as the
  curator's exception), with at least 33 scored units per test window.

**Andrej (2026-11-30, change):** Option B: Nine two-month windows.

**Resolved (2026-11-30, Andrej):** B: nine two-month windows, no gap, Feb-Mar 2015 back to Oct-Nov 2013, each trained
on every earlier day. `dataset.py` now declares `TemporalSplits(window=2, unit="months", n_windows=9,
min_train_fraction=0.5)`, accepts `time_newest_period_short` (every March is a fieldwork low) with the date of this
decision, and its `task_summary.split` and `splits_comment` name the nine windows and the reason (no cadence known, the
count decides, as on sberbank); the co-traveller probe's figures are dated to the six quarters. `dataset check`: 0
errors, 0 warnings, 81,086 rows, 23 features, 9 windows of 2,623 to 5,330 trips training on 52.4% to 96.8% (none under
half); untuned LightGBM 0.643 (SD 0.039) over the nine windows. The record carries the horizon's CC line.

**Issues for Andrej:**

2. **Ship with the data file's licence read only as "can be used for research"?**

   * **Problem:**
     - The CC BY 4.0 notice is on the article, which names the full dataset as its supplementary material, but the
       file we read is EPFL's copy, whose page says only that its choice data "can be used for research".
     - The publisher's supplement, where the CC BY notice might extend to the data, could not be read (it refuses
       automated access).
   * **Background:** the definition's licence note now says this.
   * **Effect on the task:** none; it decides only whether redistribution in a benchmark container is clean.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Accept with the note (implemented) | ship; the licence bullet states what is read and what is not | no delay; the article is CC BY and names the data as its supplement | the data file's own terms stay "research" |
     | B | Ask first | a person reads the publisher's supplement or asks the authors before a container ships | settles redistribution | shipping waits on a person |

   * **Recommendation:** A: the claim auditor, the advocate and the critic agree, and a licence alone decides no
     verdict[^l-ev4]. **Decision:** A or B?

   **Notes for the AI:** on B, the route is the supplement page of doi:10.1680/jsmic.17.00018 in a browser, or the
   corresponding author; record the answer in the `copy` source's `license` and the licence bullet.

   [^l-ev4]: **EV-4** (Must): a licence, another benchmark's use or a model's pretraining data is no evidence for a verdict on
     the task.

   **Andrej (2026-11-30, ok):** As implemented (A).

   **Resolved (2026-11-30, Andrej):** A: ship with the licence note as it stands (the article CC BY 4.0, naming the full
   dataset as its supplement; the EPFL file "can be used for research"; the supplement unread). No change to
   `dataset.py`; the record carries the CC line.

3. **Keep the journey-planner columns, read around 2016-17 for trips of 2012-15, on a ground the late-read rule does not name?**

   * **Problem:**
     - One later tariff and network stand for all three years: the times were read from Google's directions API "two
       weeks after the request" (Hillel et al. 2018, 2.1.4), the 10.5 GBP congestion charge (the Auto Pay rate from
       June 2014) sits on charged trips of 2012-13 too, and the full single bus fare is 1.50 on all 26,575 such trips.
     - The late-read rule[^l10-3] keeps such values only where the data shows they did not change, which fails here
       (the charge changed in June 2014), or with a note where the traceable part shows no gain, which was never tested.
     - The panel kept the columns on a third ground (a model output that no traveller's chosen mode feeds, read the
       same way by the planner's own model) and applied it as a text change (change 2 below) without asking you.
   * **Background:** the definition carries the note now (`Potential leak, kept on purpose (read after the
     outcome)`, with "revisit if dated level-of-service data is found"). Precedents for a kept late read: sberbank
     issue 4 (2026-11-11, Andrej, B: a district read of unknown date, kept with that bullet), house_sales (values as of
     July 2015), tunisian_fraud_detection_challenge (registry fields read at extraction, 2026-11-05, Lennart: no
     mechanism ties a change to the outcome).
   * **Effect on the task:** these columns are the inputs the task exists for (the times and costs of the four modes).
     A gain from a late read needs a channel from the outcome to the value; a 2016 query cannot see a 2013 trip's mode,
     and the only channel left is the network reacting to aggregate demand (a route added where use grew), which no
     row's own label drives. What the late read does cost: no window tests a response to a price or network change.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented) | ship as built; the CC line names the keep as a departure from the rule's text, on the ground above | matches the sberbank, house_sales and tunisian keeps; the values are what a planner's model reads | the ground is not in the rule; a later case could cite it for a value that does carry the outcome |
     | B | Keep after a no-gain test on the traceable part | price the 2012-13 trips at the rates of their own day (the charge before June 2014, each year's fares), refit, keep only if the score does not move | puts the keep on the rule's own late-pull clause, as onlinenewspopularity | the traceable part is the tariff only, a near-constant shift a model hardly uses, so the test would pass and still say nothing about the durations, which cannot be dated |
     | C | Drop the level-of-service columns | the 12 columns go (23 to 11 features) | the rule read strictly: no value read after the trips remains | log loss 0.642 to 0.713 on every window; the times and costs the task exists for are gone, so no input moves when the network or a price changes, the planner's use case; date, purpose, person and distance alone are a different, weaker task, so in practice a retirement |

   * **Recommendation:** A: no channel carries a trip's outcome into a later journey-planner query, B's test is weak by
     construction, and C ends the task. If the ground should bind later cases, the rule's late-pull clause would need a
     sentence for model outputs that no row's outcome feeds; that is a guideline change of its own.
     **Decision:** A, B or C?

   **Notes for the AI:** on A, add a CC line (kept, a departure from the rule's text, the ground). On B, the charge
   before June 2014 was 10 GBP standard and 9 GBP Auto Pay (TfL), and each survey year's fares come from TfL's fare
   archives; recompute `cost_driving_ccharge` and `cost_transit` for the trips before the change, run the nine windows
   on the cluster, and report the log-loss change with its spread across windows; keep only if it lies within the noise. On
   C, drop the columns, re-run the signal checks, and bring the result back before retiring.

   [^l10-3]: **LEAK-10** (Must): attributes looked up after the outcome go unless the data shows they did not change; a
     value read at a later pull that cannot be located row by row goes when it may carry a gain and stays with a note
     only when the part that can be traced shows none.

   **Andrej (2026-12-01, discuss):** You didn't name any con's for C, if it is such a good solution, why don't you
   recommend it?

   **Answer (AI, 2026-12-01):**
   * Asked: C's cons, and why C is not the recommendation.
   * The table's row C was broken: it had one cell too few, so its con ("removes the times and costs the task exists
     for ... in practice a retirement") sat in the Pro column and the Con column was empty. The row is fixed in the
     table above. C was never the recommendation: it ends the use case.
   * Run: the record's LightGBM (300 trees, learning rate 0.05, month in place of the date) on the nine shipped
     windows, with and without the 12 level-of-service columns (`dur_walking`, `dur_cycling`, `dur_pt_access`,
     `dur_pt_rail`, `dur_pt_bus`, `dur_pt_int`, `pt_interchanges`, `dur_driving`, `cost_transit`,
     `cost_driving_fuel`, `cost_driving_ccharge`, `driving_traffic_percent`). Log loss, lower is better:

     | Features | Log loss, mean | Range over the nine windows |
     |---|---|---|
     | all 23 (A) | 0.642 | 0.590-0.706 |
     | without the level of service, 11 (C) | 0.713 | 0.649-0.780 |
     | class shares | 1.140 | 1.089-1.175 |

     C is worse on every window, by 0.059 to 0.088 (mean 0.071).
   * What remains under C: the date and start time, the purpose, the traveller (age, sex, licence, fare type, bus
     fare scale), the household's cars and fuel type, and the straight-line distance. They carry 86% of the gain over
     the class shares (0.427 of 0.498), so the task stays learnable, but as "which mode does this person take for a
     trip of this length". The planner's question, how travellers react to a change of times, interchanges or
     prices, needs exactly the inputs C removes: no remaining column changes when the network or a fare does.
   * Recommendation: A, unchanged; C is the strict reading of the rule and, in effect, a retirement of the use case.
     **Decision:** A, B or C?

   **Andrej (2026-12-01, discuss):** How could we mitigate the cons of A: the ground is not in the rule
   a later case could cite it for a value that does carry the outcome?

   **Answer (AI, 2026-12-01):**
   * Asked: how to keep A without leaving a ground that a later case could stretch to a value that carries the
     outcome.
   * A one-dataset exception is not available: the late-read rule is a Must, and a Must takes no exceptions, only an
     amendment[^l10-am]. So A needs the ground written into the rule, with tests that a value carrying the outcome
     fails.
   * What sets this case apart from a late read that leaks: the value is the output of a service queried with inputs
     fixed before the trip (origin, destination, departure time; Hillel et al. 2018, 2.1.4), and the service holds no
     record of the trip, the traveller or the household. A property's current record, a firm's current status or a
     rating that includes the sale are look-ups about the unit itself: the outcome can reach them row by row.
   * Drafted amendment, a fourth clause of the late-read rule (for the knowledge file, not applied):

     > A value computed later by a service from inputs fixed at the prediction point (a journey planner's times and
     > fares for an origin, a destination and a departure time; a tariff table; a physical model) stays, with a
     > `Potential leak, kept on purpose:` note, when all three hold: (1) every input of the query is a feature of the
     > row or a constant of the service, and none was recorded after the prediction point (a realised route, a
     > recorded delay); (2) the service holds no record of the row's unit (no id, account, history or listing of it),
     > so no row's own outcome can reach the value; (3) the only path from outcomes to the service's later state is
     > aggregate (a network or tariff changed in response to demand over many units). The note names the query date,
     > what changed between the data's period and the query (a tariff, the network) and what the task therefore
     > cannot test. Out of scope, and judged by the clauses above: a value looked up about the unit itself, a value
     > whose inputs include anything recorded after the prediction point, and a service that learns from the rows'
     > own outcomes. Each condition is checked and stated in the notes; one that cannot be checked puts the value
     > back under the clauses above.
   * London against the three tests: (1) the queries used origin, destination and departure time, all known before
     the trip (2.1.4); (2) Google's directions service holds no record of a 2012-15 diary trip; (3) the only path is
     the network adapting to demand, aggregate over all travellers. The June 2014 congestion charge on 2012-13 trips
     is what the note must name: no window tests a response to a price change.
   * What the clause keeps out: house_sales-type look-ups (fail 2), noaa_storm_events_damage's wind entries
     estimated from the damage (fail 1), a value from a model trained on the data's own labels (fail 3). The kept
     late-read precedents (sberbank's district value, tunisian_fraud_detection_challenge's registry fields) are
     look-ups about the unit and stay under the existing clauses, so the amendment does not widen them.
   * Options (D is new; B and C as above):

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented until 2026-12-09) | ship as built; the CC line names the keep as a departure | no delay | the ground is not in the rule, and a Must takes no exceptions |
     | B | Keep after a no-gain test on the traceable part | as above | uses the existing clause | weak by construction (tariff only) |
     | C | Drop the level-of-service columns | as above | the strict reading | ends the planner's use case (0.642 to 0.713) |
     | D | Keep under the amended rule (implemented) | the clause above goes into the late-read rule as an amendment with this case; the definition's note cites its three tests | the keep stands on the rule; the three tests exclude a value that carries the outcome | a guideline change of its own |

   * Recommendation: D: the same data as A, with the ground in the rule and bounded by tests. **Decision:** A, B,
     C or D?
   * On D, the AI changes only the note's wording in `curation_comments` (the three tests, one line each); the
     clause and its Cases row go into the knowledge file with the guideline change.

   [^l10-am]: **LEAK-10** (Must) is the late-read rule; principles.md, "Exceptions and amendments": a Must has no
     exceptions, only a higher-ranked Must overrides it, and anything else is an amendment.

   **Andrej (2026-12-09, change):** Reply (D): Keep under the amended rule

   **Resolved (2026-12-09, Andrej):** D: the journey-planner columns stay. The drafted clause is the late-read rule's
   fourth clause, with this dataset as its Cases row: a value a service computed later from inputs fixed at the
   prediction point stays with a note when every query input is known before the trip, the service holds no record
   of the unit, and outcomes reach the service only in aggregate. The definition's late-read note now names the
   clause and states the three tests for this dataset (origin, destination, weekday and start time known before the
   trip; Google's directions service holds no record of a diary trip; only the network's aggregate response), the
   query date and what changed since. No row or feature changes; `dataset check` 0 errors, 0 warnings.

4. **Keep the co-traveller channel in the test rows open under a protocol line?**

   * **Problem:**
     - 32.5% of trips share date, start time and distance with another trip (household members travelling together),
       and 99.7% of such groups share one mode.
     - A method that groups the unlabelled test rows this way lowers log loss from 0.638 to 0.607 (0.024 to 0.035 per
       split, noise ±0.0025; tuned LightGBM on the six quarterly windows), with no label crossing the split.
     - The definition keeps this under a `Potential leak, kept on purpose:` note with a protocol line (each test trip
       predicted from the training rows and its own features only)[^l9-4]; the panel applied it without asking you.
   * **Effect on the task:** an honest method is unaffected; a method that reads other test rows gains about 0.03 log
     loss and is called out rather than prevented.
   * **Consistency:** spanish_motor_insurance_coverage_level_2022_2024 (2026-11-09, Andrej) and
     loan_default_prediction_imperial_college (2026-11-10, Andrej) keep such channels with the same protocol line.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Protocol line (implemented) | rows and features as now; the note and the protocol sentence in `curation_comments` and `splits_comment` | follows the two precedents; keeps every trip and the start time | relies on participants keeping the protocol |
     | B | One trip per household and day | keep one trip of each co-travelling group (the rest go) | closes most of the channel in the data | drops up to a third of the trips and changes the task's rows; persons stay rebuildable from date and profile |
     | C | Coarsen the start time | round `start_time` (e.g. to the hour) so groups no longer match exactly | keeps every trip | costs real signal (time of day drives the mode); distance and date still narrow the match |

   * **Recommendation:** A: it is the remedy both precedents took, and B and C each cost the task more than the
     channel is worth to an honest method. **Decision:** A, B or C?

   **Notes for the AI:** on A, add a CC line. On B, keep the trip with the lowest `trip_id` per (date, start time,
   distance) group, re-run `dataset check` and the probes, and record the new row count; on C, measure the cost of
   the rounding on the nine windows before applying it.

   [^l9-4]: **LEAK-9** (Should): an evaluation leak, where a model can read other test rows, is fixed in the scoring
     or by a protocol line the benchmark checks, not in the data; a method that learns from the test block is called
     out and not benchmarked.

   **Andrej (2026-12-01, discuss):** Couldn't the several rides of multiple people be merged into one sample with no.
   of household members riding as a feature? Or are the remaining features of the samples too different? How can
   there be a leak if with a temporal split we simply can make sure that same rides don't appear in both train and
   test?

   **Answer (AI, 2026-12-01):**
   * Asked: (a) how there is a leak when the temporal split keeps a ride on one side; (b) whether a party's trips can
     be merged into one row with the number of travellers as a feature.
   * (a) Nothing crosses from train to test: co-travellers share a date, so they always sit in the same test window.
     The channel runs between test rows. From the unlabelled rows of one window, a method sees that two rows are one
     party (same date, start time and distance) and reads the party's size and its youngest member's age, which no
     row's own features hold. No label leaks; the method uses context a per-trip prediction does not have. That is an
     evaluation leak[^l9-4], and it pays: 0.024 log loss below.
   * (b) The parties (household, date, start time and distance): 11,436 of 2 to 7 trips (8,906 of 2, 1,768 of 3, 762
     of 4 or more), 26,348 trips (32.5%). What the members share: the mode (it differs in 0.6% of parties), the
     purpose (differs in 2.8%), the level of service (each duration differs in under 0.5%, the fuel cost in 7%). What
     differs: the persons. Age differs in 94% of parties, sex in 73%, licence in 53%, fare type in 54% (and with it the
     transit fare, 52%); 47% include a child under 16, 51% span more than 20 years of age. So the trip is shared and
     the travellers are not: a merged row has to reduce them.
   * Merged row (D), as tested: the party's mode (the majority; the oldest member's on a tie), the oldest member's
     profile, purpose and fares, the shared level of service, and four party columns: travellers, youngest age,
     members under 16, licence holders. 81,086 trips become 66,174 rows (14,912 fewer, 18.4%).
   * Run: the record's LightGBM (300 trees, learning rate 0.05) on the nine shipped windows. The exploits add context
     read from the other rows of the same side (training rows for training, test rows for test): the party's size and
     youngest age, then the person-day (trips that day, their order, the longest). Log loss, lower is better; gain =
     honest minus exploited, mean (range) over the nine windows:

     | Data | Model | Log loss, mean | Gain from the other test rows |
     |---|---|---|---|
     | trips as shipped (A) | honest | 0.642 | |
     | | smoothing predictions within a party | 0.635 | 0.008 (0.005-0.010) |
     | | party size and youngest age from the test rows | 0.619 | 0.024 (0.015-0.030) |
     | | the same plus the person-day | 0.617 | 0.026 (0.020-0.030) |
     | merged parties (D) | honest, per row | 0.626 | |
     | | honest, each row weighted by its travellers | 0.604 | |
     | | party size and youngest age from the test rows | 0.626 | 0.000 (-0.004 to 0.007) |
     | | the same plus the person-day | 0.623 | 0.003 (-0.006 to 0.009) |

   * Merging closes the co-traveller channel in the data (0.024 to 0.000) and turns what the exploit read into
     declared features: on the same rows (each party's oldest member) the per-trip model scores 0.645 and the merged
     model 0.626. The person-day channel left is about the noise (0.003; five noise columns moved the score by
     ±0.0025 per window). The merged scores are not comparable with the per-trip ones: other rows, other targets.
   * Whether the party is known before the mode is chosen decides whether D's party columns are honest inputs. The
     source's simulation predicts one trip at a time and does not say; activity-based models that schedule joint
     tours before mode choice would have them. That is the cost of D's task change, next to the members' profiles.
   * Options:

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Protocol line (implemented) | rows and features as now; the note and the protocol sentence | follows the two precedents and LEAK-9's remedy; keeps every trip and each traveller's profile | the channel stays in the data (0.024), closed only if participants keep the protocol |
     | B | One trip per party | keep the trip with the lowest `trip_id` per party | closes most of the companion channel | drops 14,912 trips; the kept member is arbitrary; the party size is lost; persons stay rebuildable (not measured) |
     | C | Coarsen the start time | round `start_time` (e.g. to the hour) | keeps every trip | costs real signal; date and distance still match parties (not measured) |
     | D | Merge each party into one row | 66,174 rows; party mode; oldest member's profile; travellers, youngest age, members under 16, licence holders | closes the channel in the data (gain 0.024 to 0.000) and declares the party as features; honest 0.626 per row | the row becomes a party trip and the other members' profiles shrink to four counts (ages differ in 94% of parties); 18.4% fewer rows; assumes the party is known before the mode; departs from the source's per-trip task and LEAK-9's remedy ("not in the data") |

   * Recommendation: D, if the goal is no open channel: it is the only option measured to close it, at no loss of
     signal, and the party it declares is information a planner's joint-trip step can hold. A if the per-trip row of
     the source should stay; then the channel stays under the protocol line, as for the two precedents. D departs
     from LEAK-9's remedy (a protocol line, not the data), so a confirmed D is either an exception with the fact above
     or a change to that rule. **Decision:** A, B, C or D?
   * On D, the AI merges by household, date, start time and distance in `_clean` (the household read before it is
     dropped), adds the four party columns, rewrites `row`, `known`, `changes`, the counts and the LEAK-9 note, re-runs
     `dataset check` and the probes, and measures the windows' sizes again.

   **Andrej (2026-12-01, discuss):** Wouldn't adding a trip_id be the cleanest solution? That way we would provide
   the information of D while keeping all available samples.

   **Answer (AI, 2026-12-01):**
   * Asked: whether a shared-trip id, kept next to every trip, gives D's information without D's row loss.
   * Building it: the file has no origin or destination, so the key is the source's household, the date, the start
     time and the straight-line distance (the routed durations stand in for the destination).

     | Key | Shared trips | Trips in them | Share of trips |
     |---|---|---|---|
     | household, date, start time, distance (used) | 11,436 (8,906 of 2, 1,768 of 3, 762 of 4 to 7) | 26,348 | 32.5% |
     | the same plus four routed durations | 11,397 | 26,256 | 32.4% |
     | household, date, start time (no distance) | 12,701 | 29,251 | 36.1% |

     The durations change almost nothing, so distance already separates destinations; without it, trips that leave
     together for different places merge. No shared trip holds one person twice.
   * What the id does under the temporal split:
     - As a group column: nothing. A shared trip has one date, so no trip and no household crosses any of the nine
       windows (0 of 0); the inner hold-out is cut by time and keeps them whole too.
     - As a feature: nothing useful and one harm. No id of a test window occurs in training, so a model cannot learn
       from it, and it hands a method that reads the test rows the grouping for free. A group id is split metadata,
       never a feature[^l33-4].
     - As a scoring column: it can weight each trip by 1/travellers, so a party counts once (table below). The
       planner counts passenger trips, so per-trip scoring is the use case's; not recommended.
     - What carries D's information is what the id lets us build: party columns on every trip (E below), computed
       within the shared trip only, never from statistics over all rows[^l29-4].
   * Run: the record's LightGBM (300 trees, learning rate 0.05) on the nine shipped windows, 81,086 trips. Log loss,
     lower is better, mean (range):

     | Data | Model | Log loss | Gain from the other test rows |
     |---|---|---|---|
     | trips as shipped (A) | honest | 0.642 (0.590-0.706) | |
     | | smoothing predictions within a shared trip | 0.635 | 0.0075 (0.0055-0.0096) |
     | | party context read from the test rows | 0.615 | 0.027 (0.022-0.033) |
     | | honest, scored once per party | 0.653 | |
     | trips + party size only | honest | 0.618 | |
     | trips + four party columns (E) | honest | 0.609 (0.555-0.677) | |
     | | smoothing predictions within a shared trip | 0.608 | 0.0008 (0.0005-0.0010) |
     | | party context read from the test rows | 0.609 | 0.000 (-0.003 to 0.004) |
     | | honest, scored once per party | 0.628 | |

   * E beats A on all nine windows (by 0.028 to 0.041) and keeps every trip and each traveller's own profile, which
     D shrank to four counts. Reading the other test rows then gains nothing above noise (0.000); the only channel
     left is smoothing within a shared trip (0.0008), which the protocol line still covers. E's scores are comparable
     with A's (same rows, same targets); D's were not.
   * Does the actor hold it? The party size and its members are known to a traveller when choosing the mode, and in
     an activity-based model the joint-tour and escort steps fix the party before mode choice. But company and mode
     can be one decision (a parent driving a child counts as `drive` for both), and the source predicts one trip at a
     time and does not say. The party is rebuilt from the source's household, not recorded by the diary, so it is a
     key rebuilt from features, a call for you[^l42-4]. If the party is held at the prediction point, E's columns are
     ordinary inputs; if not, they are the outcome's company and stay out (A).
   * Options (E is new; B, C, D as above):

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Protocol line (implemented until 2026-12-09) | rows and features as now | the source's per-trip row; nothing assumed about the party | the channel stays in the data (0.027), closed only by the protocol |
     | B | One trip per party | as above | closes most of the channel | drops 14,912 trips |
     | C | Coarsen the start time | as above | keeps every trip | costs signal; parties still match |
     | D | Merge each party into one row | as above | closes the channel (0.000) | 18.4% fewer rows; members' profiles lost; scores not comparable |
     | E | Trip id built, party columns on every trip (implemented) | the trip id built in `_clean` from the household, date, start time and distance, then dropped; four columns added to every trip (travellers, youngest age, members under 16, licence holders); protocol line kept | every trip and profile kept; reading the test rows gains 0.000; honest 0.609 | assumes the party is known before the mode; the key is rebuilt, not recorded; 23 to 27 features |

   * Recommendation: E, if you hold the party as known when the mode is chosen (as the activity-based models and the
     traveller do): it gives D's information on all 81,086 trips and leaves only a 0.0008 channel to the protocol
     line. A if not. **Decision:** A, B, C, D or E?
   * On E, the AI builds the key in `_clean` before `household_id` is dropped, adds the four columns, rewrites `row`,
     `known`, the counts, the co-traveller note and the feature count, re-runs `dataset check` and the probes on the
     nine windows.

   [^l33-4]: **LEAK-33** (Must): a group id column is split metadata, never a feature.

   [^l29-4]: **LEAK-29** (Must): our own cleaning never computes a feature value from statistics over all rows.

   [^l42-4]: **LEAK-42** (Must): a key rebuilt from the features is a discussion point for the curator, decided by
     how certain the evidence is that it holds.

   **Andrej (2026-12-09, change):** Reply (E): Trip id built, party columns on every trip

   **Resolved (2026-12-09, Andrej):** E: `_clean` builds the party key from the household, date, start time and
   distance before the household id is dropped, and adds `party_travellers`, `party_youngest_age`, `party_under_16`
   and `party_licence_holders` to every trip, each from that trip's party only; the key is no feature. The party is
   taken as known when the mode is chosen; the protocol line stays. `dataset check`: 0 errors, 0 warnings, 81,086
   rows, 27 features, 9 windows; 11,436 parties hold 26,348 trips (32.5%), none crosses a window. LightGBM on the
   nine windows: 0.609 (0.554 to 0.677) against 0.642 without the columns, better on 9 of 9 by 0.020 to 0.041;
   logistic regression 0.650, class priors 1.140. Reading the party from the test rows gains 0.001 (-0.006 to
   0.007), against 0.028 without the columns; averaging predictions within a party gains 0.0008 (0.0005 to 0.0012).

5. **Keep the four party columns, which assume a simulation that knows who travels together, or return to the source's per-trip task?**

   * **Problem:**
     - On 2026-12-01 the review made the decision turn on whether the planner's simulation holds the party when it draws a trip's mode[^i5-call]; on 2026-12-09 the party was taken as known when the mode is chosen, with no source and no test[^i5-use3].
     - The definition's `use_case` and `fit_reason` still describe the source's per-trip simulation (Hillel et al. 2018), which predicts one trip at a time and does not hold the party.
     - The four columns lower log loss by 0.033 (0.646 to 0.613, better on 9 of 9 windows), half of what the 12 level-of-service columns add (0.069), and 40% of that gain sits on trips with no co-traveller.
   * **Reopens:** Issue 4, settled by Andrej on 2026-12-09 as option E (trip id built, party columns on every trip). The key and the columns reproduce exactly; the premise that the planner's simulation holds the party was never tested.
   * **Background:**
     - The key (household, date, start time, distance) holds as a key: 11,436 parties of 2 to 7 trips hold 26,348 trips (32.5%), none holds one person twice, none crosses a window, and 99.4% of parties share one mode (devil's advocate, claim auditor)[^i5-leak42].
     - What the key selects: member pairs share a mode in 99.5% of cases, against 97.2% of the shared trips in Hillel et al. 2020, which had the true origins and destinations (37.7% of trips shared there, 32.4% here); household pairs on the same date and distance 1 to 15 minutes apart are 74% drive-drive. Whether the key (same start minute and distance) selects pairs in one vehicle or only tighter pairs cannot be told from the file, which has no origins or destinations.
     - Where the gain sits: 40% on solo trips (`party_travellers` = 1, no household member left at the same minute for the same distance), and within parties 56% to 59% on `drive` trips (devil's advocate).
     - Practice: a trip-based model, as the source's, predicts each trip alone; an activity-based model fixes joint tours before tour mode choice (domain practitioner). TfL's strategic model is tour-based; whether it fixes joint travel before mode choice was not confirmed.
   * **Effect on the task:** if the planner's simulation does not hold the party, the score rewards knowing the company the mode was chosen with, which a deployed per-trip model lacks; if it does, the columns are ordinary inputs, and the task then beats the paper's tuned GBDT on the source's own split (0.632 against 0.651). Under A, the party read from the unlabelled test rows returns as a channel of 0.023 that only the protocol line closes[^i5-leak9].
   * **Experiments:** LightGBM (300 trees, learning rate 0.05, the month in place of the date), log loss over the nine shipped windows, lower is better; second-round numbers rerun by the devil's advocate and the claim auditor (domain practitioner 0.612 for the shipped task).

     | Measure | Recorded (2026-12-01 and 12-09) | Second round | Source |
     |---|---|---|---|
     | Shipped, 27 features (E) | 0.609 (0.554-0.677) | 0.613 (0.559-0.680) | devil's advocate, claim auditor |
     | Without the four party columns (A) | 0.642 | 0.646 | devil's advocate, claim auditor |
     | Gain of the party columns | 0.033 (0.020-0.041, 9 of 9) | 0.033 (0.021-0.043, 9 of 9) | devil's advocate, claim auditor |
     | Gain of the party columns without the level of service | | 0.034 (0.714 to 0.681) | devil's advocate |
     | Without the 12 level-of-service columns | 0.713 | 0.714 | devil's advocate, claim auditor |
     | Share of the party gain on solo trips | | 40% | devil's advocate |
     | Parties sharing one mode | "99.7% of such groups" | 99.4% of parties (99.5% of member pairs) | devil's advocate, claim auditor |
     | Under A: party read from the test rows | 0.024-0.028 | 0.023 (0.010-0.032) | devil's advocate |
     | Under E: residual channel | 0.0008 (averaging within a party) | 0.002 rebuilt, up to 0.006 with true households (0.015 in one window) | devil's advocate, task gamer |
     | Source's split (years 1-2 to 3): E / A / paper's tuned GBDT | 0.661 (23 features, first round) | 0.632 / 0.665 / 0.651 | devil's advocate, claim auditor |
     | A plus household composition (not offered) | | 0.0057 gain | devil's advocate |

   * **Consistency:** kepler_dr24_tce_vetting (2026-12-09, Andrej) ships a group's context computed in `_clean` in the same form; there the vetter holds the sibling candidates when vetting one, while here the source's actor is a per-trip simulator, so the precedent matches on form, not on what the actor holds (critic).
   * **Panel:** three reviewers who did not see our notes raise the condition: the blind reviewer ("document or drop"), the domain practitioner (the party columns held "only if my model generates joint tours before mode choice; activity-based models do, trip-based ones do not") and the first round's task gamer ("No for a per-trip simulator"); the devil's advocate keeps E with the assumption stated and calls A reasonable for a strict reading of the actor; the critic leans to A or to E with household composition; the advocate keeps E (near-certain key, the kepler form, the channel closed in the data) and concedes the text; the mediator calls it a weighing and recommends E with the actor named.
   * **Reflection:** a question nobody tested: the condition the review named as deciding on 2026-12-01 was assumed on 2026-12-09; the solo-trip share and what the key selects were not measured, and when E changed the inputs the `use_case` and `fit_reason` were not revisited, so the definition kept naming an actor that does not hold the party.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Protocol line only | drop the four party columns (23 features, as before 2026-12-09); the co-traveller protocol line covers the test-row channel | the source's per-trip task; nothing assumed about the party | the 0.023 test-row channel is closed only by the protocol; 0.033 of signal lost if the actor does hold the party |
     | E | Party columns on every trip (implemented), the actor named | keep the four columns (as built); new text: `use_case` names the actor that holds the party (an activity-based simulation whose joint-travel step fixes the party before mode choice); `fit_reason` and the party note say the party is our addition, not the source's, and that 40% of the gain is on solo trips | every trip and profile kept; the channel closed in the data, not left to participants; same form as kepler_dr24_tce_vetting; joint-tour steps before tour mode choice are real practice | the source does not support it; the key may in part mark a shared vehicle, which is the decision itself |

   * **Not offered:** E with household composition added as features (0.0057 gain on A, devil's advocate): a further task change nobody recommends; you can open it as its own item.
   * **Recommendation:** E, with the actor named in `use_case`: the question is whether some real actor holds the input, and activity-based models fix joint travel before tour mode choice, so such an actor exists; what failed was the text, which still names the per-trip simulator. A is the choice if you hold the benchmark to the source's per-trip actor. **Decision:** A or E?

   **Notes for the AI:** on E, no row or feature changes: rewrite `use_case` to name an activity-based simulation whose joint-travel step fixes who travels together before each trip's mode is drawn (Hillel et al. 2018 built the data for the per-trip step), `fit_reason` (the party is our addition and assumption, not the source's; 40% of its gain on solo trips), and the party bullet of `curation_comments` (the same, with 99.4% of parties on one mode and the 99.5% against Hillel et al. 2020's 97.2%); coordinate with the text fix on price scenarios in `use_case`; re-run `dataset check`. On A, remove the party block from `_clean` (`PARTY_KEY`, `PARTY_CHILD_AGE` and the four columns; 23 features), rewrite `known`, `changes`, `fit_reason`, the party bullet (built on 2026-12-09, dropped on this decision), the co-traveller protocol bullet and `splits_comment` with A's numbers (test-row channel 0.023, averaging within a party 0.0075), restate every model figure (0.646, logistic regression and class shares re-run), re-run `dataset check` and the leak probe on the nine windows. On either, the record gets the CC line.

   [^i5-call]: The review of 2026-12-01: "If the party is held at the prediction point, E's columns are ordinary
     inputs; if not, they are the outcome's company and stay out (A)".
   [^i5-use3]: **USE-3** (Must): "Name the prediction point: when the model is used and what is known then." **USE-6**
     (Must): "Anything known at the prediction point is a legitimate input". The actor test reads a column as an input
     only if the actor holds it when predicting.
   [^i5-leak42]: **LEAK-42** (Must): repeats of a unit the data does not record get one of four verdicts, stated in the
     notes with the evidence; a key rebuilt from the features is decided by how certain the evidence is that it holds.
   [^i5-leak9]: **LEAK-9** (Should): an evaluation leak, where a model can read other test rows, "is fixed in the
     scoring ... or by a protocol line the benchmark checks, not in the data".

   **Andrej (2026-12-12, ok):** As implemented (E).

   **Resolved (2026-12-12, Andrej):** E: the four party columns stay (81,086 trips, 27 features); `use_case` now names
   an activity-based simulation whose joint-travel step fixes who travels together before each trip's mode is drawn
   (`fit_reason`: the source built the data for the per-trip step); `fit_reason` and the party bullet say the party is
   our addition and assumption, not the source's, with 40% of its gain on solo trips, and the bullet gives 99.4% of
   parties on one mode (99.5% of member pairs against 97.2% in Hillel et al. 2020). Text only: `dataset check` 0
   errors, 0 warnings. The record has the CC line.

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: issue 4 E is reopened as a weighing (issue 5: whether the planner's simulation holds the party); issues 2, 3 D, H, the metric and the rows stand; the recorded figures reproduce (reruns 0.612-0.613 against the recorded 0.609); the rest are text fixes (the residual channel after E is 0.002 to 0.006, not 0.0008; the price and network scenarios of the use case are untested; about 281 persons with default-filled ages and fares get a note). First round: ship after changes (mediator). Claim audit: 42 claims, 35 hold, none refuted on substance, 3 wording
slips (fixed), 4 untested (the data file's licence among them, issue 2). Blind review: would include with small changes;
its concerns, grouped tuning folds and the day of week, are met (every household sits on one date; the date is a
feature). Task gamer: reading co-travellers and households from the unlabelled test rows lowers log loss from 0.638 to
0.607; now a protocol line. Agreed: the late-read journey-planner values stay with a potential-leak note, the protocol
line, the congestion-charge note. Disputed: the window layout (H).

<details><summary>Mediator</summary>

Tier `full`: all seven evidence agents, advocate and critic with one rebuttal each. No experiment of my own was
needed: the one disputed count (how many two-month windows are Feb-Mar windows) is settled by the precedent checker's
window list on `lpmc.dat` (two, not three), and the inner-fold question is settled by the harness text.

**Judgment record**

```text
Verdict: ship after changes (text only; the window layout is the curator's sign-off).
Validity: SEL-1, SEL-2 hold; USE-1, USE-8 hold (direct fit, the source built the data for this simulation); USE-5 holds
  (drive merges driver, passenger, taxi, van, motorbike: the source's target, noted); LEAK-10 triggered by the
  late-read level of service: kept, but under a `Potential leak, kept on purpose:` note, not "no leak" (change 2);
  LEAK-9 triggered (new, task gamer: joint trips and rebuilt households read from unlabelled test rows, gain 0.031
  log loss): protocol line (change 1); SPLIT-13/SPLIT-24 hold (0 households on two dates); SPLIT-14 holds (6 windows,
  52.4-93.9%); SPLIT-12/SPLIT-15: horizon and count open (issue H).
Value: TP-1..10 hold (linear 0.685 vs dummy 1.143, best single feature 0.949); MET-1/MET-4 hold (`log_loss`, the
  paper's deliberate primary NLL).
Quality: CLEAN-5: 1,028 congestion charges against the source's own rule, kept with a note (change 3); three wrong
  sentences (changes 4-5).
Weighed: size +, source + (peer-reviewed, codebook), gap + (multiclass, transport), data-file licence ? (EV-4).
For the curator: issue H (window layout, a weighing call under SPLIT-12/SPLIT-15); issue 2 (data-file licence,
  informational).
```

**Changes to make now (no decision needed)**

All in `datasets/_dev/tabarena-v0pt2/london_passenger_mode_choice/dataset.py`; regenerate `README.md` afterwards. None
changes a row, a feature, the target, the split or the metric.

1. **LEAK-9 protocol line (new exploit).** Add to `curation_comments` a bullet
   `Potential leak, kept on purpose: test rows reveal co-travellers.` 32.5% of trips share date, start time and
   distance with another trip (household members travelling together; 99.7% of such groups share one mode), and
   date plus profile rebuilds persons and households. A method that groups the unlabelled test rows this way lowers
   log loss from 0.638 to 0.607 (0.024 to 0.035 per split, noise ±0.0025); no label crosses the split. Each test row
   is predicted from the training rows and its own features only; no feature or model step may use other test rows; a
   method that reads them is called out and not benchmarked. Put the same protocol sentence in `splits_comment`.
   Rule and precedent: LEAK-9 (applied rows spanish_motor_insurance_coverage_level_2022_2024, 2026-11-09, and
   loan_default_prediction_imperial_college, 2026-11-10, Andrej). Not LEAK-30 (no transform over all rows). Cutting to
   one trip per household-day is a task change and not needed.
2. **Relabel the level-of-service note (LEAK-10).** Replace "Note: the level-of-service columns ... so no leak; it does
   mean ..." by `Potential leak, kept on purpose:` with: queried after the trips (the 10.5 GBP charge is the Auto Pay
   rate from June 2014, yet it sits on 2012-13 trips; the paper suggests about 2016-17), one tariff and network for all
   three years (full single bus fare 1.50 on all 26,575 such trips); kept because the values are a model output that
   does not depend on the chosen mode and are what a planner's model reads; effect: no window tests a response to a
   price or network change; revisit if dated level-of-service data is found. Do not say the data shows the values
   did not change (it shows one later tariff applied to every year). Precedents: sberbank issue 4 (2026-11-11, Andrej),
   house_sales, tunisian_fraud_detection_challenge.
3. **Congestion-charge note (CLEAN-5, data kept).** Add: the source says the charge is ignored on weekends, bank
   holidays and outside hours (Hillel 2018, 2.1.3.2), yet 1,028 of 8,272 charges break that rule (981 Saturday trips,
   34 weekday starts at 22:00 or later, 13 trips 25 Dec to 1 Jan), 1.3% of rows, in every survey year; not tied to the
   class (PT 67% of wrong charges vs 74% of all charges); kept as published.
4. **Fix three sentences in `curation_comments`.**
   - `fueltype`: "'average car' for every trip of a household without a car (61.7% of those by public transport) and
     for 1,537 trips of car-owning households (fuel unknown)" in place of "when it owns none (59% ...)".
   - Licence holders under 17: "10 trips of travellers aged 16 carry a driving licence (a provisional licence is legal
     at 16); kept" in place of "Anomaly: ... under 17".
   - Add one sentence on the data file's terms: the article is CC BY 4.0 and names the full dataset as its supplement;
     the EPFL file's own terms are "can be used for research"; the supplement's licence is unread (ICE blocks
     automated access).
5. **Fix `splits_comment` (SPLIT-12, SPLIT-15, writing).** Replace "they cover every season twice" by "Oct-Dec and
   Jan-Mar are tested twice, Apr-Jun and Jul-Sep once, and every training side holds every season". Delete "the
   half-data floor stops more" (true for quarters only: nine two-month windows fit above the floor); the reason that
   replaces it depends on issue H. Add the measured horizon: a model trained on 12 months scores within 0.0025 log
   loss whether it predicts 0 or 4 quarters ahead (LightGBM 0.6776 to 0.6801, test quarters Apr 2014 to Mar 2015), so
   the window length sets the count, not the difficulty.

Settled, no change: `person_n` and `trip_n` stay dropped (builder's issue 1: builder, domain practitioner, advocate
and critic agree; no documented meaning, the useful part, the previous trip's mode, is not a column; keeping them
would also make the LEAK-9 rebuild easier). `household_id` stays dropped (copy of time, LEAK-10; not needed as group
metadata: the adapter already builds the forward inner hold-out from the time column, `time_on_to_groups_data`
reading `X[time_on]`, and every household sits on one date, so inner folds keep households whole). `day_of_week` stays
dropped (`travel_date` is a datetime feature). Metric unchanged.

**Issues for the curator, ranked**

**H. Window layout and horizon (P4; SPLIT-12 Should, SPLIT-15 Should for the older windows; weighing call)**

- **Problem:** the quarter is our assumption; the source tests one survey year and names no refit cadence. The
  definition stops at 6 of the target 9 and justifies it with a sentence that is false for shorter windows.
- **Effect:** the length barely changes difficulty (staleness 0.6776-0.6801 for 0-4 quarters stale); it sets the
  number of windows and how noisy the newest one is.
- **Options and best evidence:**

  | | Option | For | Against |
  |---|---|---|---|
  | a | Nine two-month windows, Oct 2013 to Mar 2015 (`window=2, n_windows=9`), 52.4-96.8% train, 2,623-5,330 trips | reaches the target; follows sberbank issue 7 D (2026-11-19, Andrej: no cadence known, so the count decides); no `splits_below_target` (critic, precedent checker) | two-month cadence just as assumed; newest window (Feb-Mar 2015) 2,623 trips against 4,983, so the deployment-period score is noisier (SPLIT-15 Must on the newest) |
  | b | Six quarters (implemented), the curator names the quarter as the cadence | equal seasons; larger newest window; split auditor's recommendation (advocate) | 6 of 9; departs from sberbank D; the "March fieldwork low" fact does not set it apart, since both layouts hold the same Marches |
  | c | The source's year as the horizon: three 12-month windows a quarter apart, overlapping | the source's horizon; the domain practitioner (a planner re-estimates every few years) leans here | neighbours share 9 of 12 months (score SD 0.004 vs 0.037): close to one evaluation counted three times; overlap is offered only where the target cannot be reached otherwise (SPLIT-15), which holds only if the year is signed off as the use-case length; the leaf then goes via `[ORDER.exception]` (split auditor) |

- **My reading:** no fact sets this case apart from sberbank D, so the precedent points to (a); (b) is consistent if
  the curator signs off the quarter as the cadence and the splits comment says so. (c) only if the curator holds the
  year to be the deployment horizon. Every option ships.
- **Decision:** (a), (b) or (c). With it, accept `time_newest_period_short` (every March is a fieldwork low: 860 /
  1,030 / 892 trips; March 2015 shares in line) and, under (b) or (c), `splits_below_target`, in
  `accepted_check_warnings` with the CC line; rewrite `task_summary.split` and the splits comment's count sentence.

**2. The data file's licence (P5 procedure; EV-4, informational)**

- **Problem:** the CC BY 4.0 notice is on the article; the EPFL file says only "can be used for research"; the ICE
  supplement's terms are unread (403).
- **Effect:** none on the task; whether redistribution in a benchmark is clean.
- **Options:** (a) accept as is with the note of change 4 (claim auditor, critic, advocate agree); (b) try the ICE
  supplement or ask the authors before shipping a container. EV-4: no verdict follows from it.

No other open point: the merged drive class (USE-5) and the missing income, zones and expansion factors are the
source's design, noted, raised by no one as a decision.

**The task gamer's exploits, mapped**

| # | Exploit | Gain (mean log loss) | Rule | Definition's notes | New / known |
|---|---|---|---|---|---|
| 1 | All group context read from unlabelled test rows, plus smoothing within joint-trip groups | 0.638 → 0.607 (0.024-0.035 per split; noise ±0.0025) | LEAK-9 (model reads other test rows) | none: no `Potential leak, kept on purpose:` note, no protocol line; the duplicate bullet mentions shared trips only as 110 exact copies | **new** → change 1 |
| 2 | Joint-trip companions (same date, start time, distance): count and minimum age | 0.638 → 0.614 | LEAK-9 | as above | **new** (largest part) |
| 3 | Rebuilt household (persons, trips, ages, max distance) | 0.638 → 0.620 | LEAK-9; household composition would be a USE-6 input of a synthetic population, but it is not a shipped feature, so adding it is a task change, not raised | as above | **new** |
| 4 | Person-day context (trips that day, order, first/last start) | 0.638 → 0.633 (0.004-0.009) | LEAK-9 | as above | new, small |
| - | Source lookup of the public file | recovers 99.99% of labels | none (any public source) | - | not a flaw |

Attacks that found nothing: row order, formats, value counts, train-test shift, copies across the split, late columns,
transforms over all rows. No probe covers exploit 2; if a second dataset shows a co-traveller or co-member channel
read from test rows, it becomes a probe (review_panel.md).

**Agreed facts**

- 81,086 trips, 31,954 people, 17,616 households, 2012-04-01 to 2015-03-31; 0 missing values; source split = train
  Apr 2012-Mar 2014, test Apr 2014-Mar 2015; metric NLL, chosen over accuracy.
- Every household and person on one date: 0 overlap across all six folds; 0% exact feature copies across the split;
  110 duplicate rows are shared trips within a household, 0 label conflicts.
- `household_id` Spearman 0.9999993 with the date; `trip_id` is the row number.
- Six quarters train on 52.4, 61.0, 67.5, 76.5, 85.1, 93.9%; Jul-Sep 2013 would be 42.9%; survey-year windows give two,
  one at 33.9%; nine two-month windows fit above 50% (two of them Feb-Mar).
- Staleness 0-4 quarters: 0.6776-0.6801 (LightGBM); season moves quarter scores 0.608-0.702.
- Level of service read after June 2014 (10.5 GBP on 2012-13 trips), one tariff for all years, independent of the mode.
- 1,028 congestion charges against the source's rule, not class-linked.
- Task gamer best honest 0.638; exploits above; claim audit 42 claims, 0 refuted on substance, 3 wording slips, 4
  untested.

**Disputed points, settled**

| Point | Advocate | Critic | Settled |
|---|---|---|---|
| Joint-trip rule | LEAK-30 (weak transductive) | LEAK-9 | LEAK-9: LEAK-30 covers a transform fit over all rows; this is a method reading other test rows. Advocate conceded. |
| LEAK-10 reasoning | data shows no change | data shows one later tariff, not no change | critic: the charge did change in June 2014; the keep rests on the late-read clause (no traceable gain, mode-independent model output) and the precedents, not on "did not change". Outcome (keep, relabel) agreed. |
| "A third of nine windows are the thinnest" | yes | two of nine | two (Feb-Mar 2014: 2,822; Feb-Mar 2015: 2,623). |
| Inner folds keep households whole | yes, by fact | confirm | yes: the adapter's forward inner hold-out reads the time column today (`BENCHMARK_CHANGES_TODO.md`, first item); one date per household. No change. |
| Window layout | quarters | nine two-month | weighing call: issue H. |

**Consistency with precedent**

Followed: log_loss from the source (otto, bioresponse); duplicates as distinct units (ai4d_lab_tanzania_tourism,
LEAK-18); date-encoding id dropped (sdss_17 `plate`); no window under half (SPLIT-14 Cases, sberbank issue 7); late
reads kept with a note (sberbank issue 4, house_sales), once change 2 is made; LEAK-9 protocol line (spanish_motor,
loan_default_imperial), once change 1 is made. Departure: the six-window stop versus sberbank issue 7 D, with no
distinguishing fact found; it is issue H, with the reflection question: what sets LPMC apart from sberbank, (a) the
quarter as the planner's real cadence, recorded as the reason; (b) treat it like sberbank (nine windows); (c) reopen
sberbank; (d) amend SPLIT-15.

</details>

<details><summary>Claim audit</summary>

**Verdict:** 42 claims. 35 hold, none refuted on substance, 3 hold with a wording slip, 4 untested. No claim that
touches validity (target, prediction point, split, metric) failed its test. One new fact the definition does not state:
the congestion-charge column breaks the source's own costing rule on 981 Saturday trips.

Tests ran on the raw `lpmc.dat` and on the definition's frame and splits (`dataset_io.from_definition`).

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 3 | 81,086 trips, 31,954 people, 17,616 households, Apr 2012 to Mar 2015 | task_summary.row | count raw ids, date range | holds | 81,086 / 31,954 (household x person_n) / 17,616; 2012-04-01 to 2015-03-31 | PROV-13 |
| 2, 8 | Use case is probabilistic simulation; the source tests on a later survey year | task_summary, fit_reason | read Hillel 2018, 2.2 | holds | "primary use case ... probabilistic simulation of future trips"; train Apr 2012-Mar 2014, holdout Apr 2014-Mar 2015 | USE-1, USE-8 |
| 8 | fit = direct; the task is what the source scored | fit | LightGBM on the source's split (years 1-2 to year 3, our 23 features, early stopping on later households) | holds | log loss 0.661 vs the paper's tuned 0.651; prior 1.151 | USE-8, TP-1 |
| 4, 13 | Target = diary mode, 4 classes; drive includes passenger, taxi, van, motorbike | predicted, comments | paper 2.1.1, codebook | holds | both say so; mixed trips take the mode of most distance | USE-5 |
| 7, 11 | Dropped ids: `trip_id` is the row number; `household_id` follows the date; `person_n`, `trip_n` are ids | comments | compare with row index; Spearman; codebook Table 1 | holds | `trip_id` == row number on all rows; Spearman 0.9999993; codebook: "Id of the person (within household)", "Id of the trip (within person)" | LEAK-1 |
| 12 | `survey_year` and `day_of_week` follow from the date; `start_time` is hours from midnight | comments | derive both from the built date; start_time x 60 | holds | both match on 100% of rows; start_time x 60 integer on 100%, range 0 to 23.93 | CLEAN-12 |
| 13 | flags categorical, `bus_scale` in {0, 0.5, 1}, car_ownership ordered | comments | dtypes of the built frame | holds | as stated | CLEAN-14 |
| 14 | Congestion charge 10.5 GBP on every charged trip in all three years | comments | values by year | holds | only values 0 and 10.5, 10.5 in every year 2012-2015 | LEAK-10 |
| 14 | Level of service describes the query date (~2016-17), not the trip day | comments, Features: Read Later | paper 2.1.4; the charge value | holds (date approximate) | "departure time set for two weeks after the request"; 10.5 GBP is the CC Auto Pay rate in force from June 2014 (it was 9 GBP before), yet it is on 2012-13 trips: the cost model ran after June 2014. The exact query year is not stated anywhere | LEAK-10 |
| 15 | `fueltype` is "average car" when the household owns no car, "59% of those trips" by public transport | comments | crosstab fueltype x car_ownership | holds, wording slip | every no-car trip (23,707) is "average car", but so are 1,537 trips of car-owning households; 59.2% is the PT share of all "average car" trips; of no-car trips it is 61.7% | CLEAN-25 |
| 16, 29 | No two trips share every raw column; 110 duplicate rows, 219 trips in 109 sets, each within one household, same mode | comments, info | duplicates on raw and on features+target | holds | 0 raw duplicates (even without `trip_id`); 110 extra rows, 109 sets, 219 rows; 0 sets span two households; 0 label conflicts | LEAK-16, SPLIT-29 |
| 17 | 10 under-17 travellers carry a licence, an anomaly | comments | count by age | holds, wording slip | 10 trips, every one aged 16; a UK provisional licence is legal at 16 (moped), so this need not be an anomaly | CLEAN |
| 18 | Expansion factors not in the release; other modes < 0.5% dropped | comments | codebook; paper 2.1.1 | holds | codebook: "Expansion factors are provided ... not provided with the LPMC"; paper: "less than 0.5% of journeys" | PROV |
| 9, 32 | File of 2019-10-24 from EPFL, the only data file | comments, sources | HTTP HEAD on both URLs | holds | both return 200; lpmc.dat 13,652,718 bytes, Last-Modified 24 Oct 2019 | PROV-8 |
| 20, 21 | Source split by survey year; year windows give two, the older on 33.9% | splits_comment | counts per survey year | holds | 27,478 / 27,288 / 26,320 trips; 27,478 / 81,086 = 33.9% | SPLIT-19, SPLIT-14 |
| 6, 23 | Six quarters Oct 2013 to Mar 2015, every quarter training on >= 50% (52.4% to 93.9%) | splits_comment | train share and test dates per shipped fold | holds | 0.524, 0.610, 0.675, 0.765, 0.851, 0.939; Jul-Sep 2013 would be 0.429; 38,566 test trips | SPLIT-14, SPLIT-15 |
| 24, 27 | Target nine (3 x 3 for ~54,000 training trips), six reached | splits_comment, warning | SPLIT-33 tiers | holds | 2,500 < train < 250,000 gives 3 repeats x 3 folds | SPLIT-33 |
| 6, 26 | A household (and person) sits on one date, so never on both sides | task_summary, splits_comment | dates per household; household overlap per fold | holds | max 1 date per household; overlap 0 on all six folds | SPLIT-13 |
| 25 | No gap: the mode is recorded with the trip | splits_comment | design (diary) | holds | no outcome delay in a same-day diary | SPLIT-12 |
| 28 | Short newest period is a seasonal March low; Jan-Mar 2015 shares match train | warning | March counts; windows.txt | holds | March 860 / 1,030 / 892 in 2013-2015; Jan-Mar 2015 test vs train: walk 18.1/17.6, cycle 2.6/3.0, PT 34.9/35.3, drive 44.4/44.1 % | LEAK-24 |
| (P3) | Class shares flat by survey year | builder probe | crosstab | holds | walk 18.1/16.9/17.8, cycle 2.8/2.9/3.3, PT 35.2/34.6/36.1, drive 44.0/45.6/42.8 % | USE-5 |
| 30 | Metric `log_loss` = the paper's primary metric, NLL; test 0.651, CV 0.635 | metric | paper 2.2.2 and Table; computable on folds | holds | the paper argues NLL over CE ("reflects the use case"), ESE as the interpretable extra; table: CV 0.635, holdout 0.651 (choice-set model). No params, no scoring columns. Every fold holds all four classes (smallest 131 rows); prior log loss per fold 1.11 to 1.17 | MET-1, MET-2, MET-3 |
| 31 | Paper CC BY 4.0; full dataset is its supplementary material | sources | paper text | holds | footer "Published with permission by the ICE under the CC-BY license"; "The full dataset is available as supplementary material" | EV-4 |
| 36 | Case-study use case quote | screening | codebook text | holds | "predict how people will react to changes to the transport network" | USE-1 |
| 38 | No sibling in the collection | screening, checklist | re-ran the grep over `curation/records/` (mode choice, travel mode, lpmc, swissmetro, discrete choice, transport) | holds | only `yogurt_brand_choice` (brand choice, other task); the mobility hackathons are travel-time tasks | PROV-4..7 |
| 42 | Recur: 1 to 33 trips per household | assessment | trips per household | holds | min 1, max 33 | |
| (P4) | No missing values | checklist | NA count on raw | holds | 0 | LEAK-39 |
| 40 | EPFL page says "research" (not "education") | screening correction | not fetched | untested | builder's reading only | EV-4 |
| 32 | Data licence "research use" covers redistribution in a benchmark | sources | the ICE supplement's licence (ICE answers 403 to bots) | untested | the CC BY 4.0 notice is on the article; whether it covers the supplementary data file is not shown | EV-4 |
| 41 | "the standard ML benchmark for mode choice" | assessment (2026-10-31) | none possible on the data | untested | an opinion; no evidence cited | EV-6 |
| 14 | Query date "around 2016-17" | comments | none on the data | untested (bounded) | only bounded below: after June 2014 (the charge rate) | |

Claims 1, 5, 10, 19, 22, 33, 34, 35, 37, 39 are framing or restate the above; nothing in them is refuted.

**New fact (not a claim the definition makes): the congestion charge breaks the source's costing rule**

Hillel 2018, 2.1.3.2: "The charge is ignored for journeys on weekends, bank holidays and outside hours." In the file,
981 trips on Saturdays carry 10.5 GBP (8.6% of Saturday trips; weekdays 11.3% to 13.3%; Sunday 0), and 52 trips
starting 22:00-23:59 do too (the charge ran Mon-Fri 07:00-18:00 in 2012-15). Saturday-charged trips occur in all three
survey years (314 / 334 / 333), so train and test share the defect. It is a costing error in a computed feature, not a
leak: the target is not an input to the cost model, and a planner's model would read the same output. Mildest remedy: one
sentence in the level-of-service note of `curation_comments`. No change to rows or features.

**Refuted and untested claims, ranked**

Nothing refuted. In rank order (principles.md, validity first):

1. **Licence of the data file (claim 32), untested.** The article is CC BY 4.0; the data file's own terms are EPFL's
   "can be used for research", and the ICE supplement's licence is unread. Changes: whether redistribution is clean.
   Mildest remedy: record it as an open provenance point (already "noted, no verdict"); no build change.
2. **Congestion charge on Saturdays (new fact above).** Mildest remedy: one sentence in the comments.
3. **Fueltype wording (claim 15).** Changes nothing in the task. Remedy: "'average car' for every trip of a household
   without a car (61.7% of them by public transport) and for 1,537 trips of car-owning households".
4. **Under-17 licence "anomaly" (claim 17).** All ten are 16, a legal age for a provisional licence. Remedy: say
   "aged 16 (a provisional licence)" or drop the word anomaly.
5. **Query date ~2016-17 (claim 14), and "the standard ML benchmark" (claim 41).** Untested; neither changes the task.
   The charge rate bounds the query date to after June 2014, which is enough for the "read later" reading.

**Verifier stand-in: builder's checklist items marked pass**

| Item | Builder's evidence | Finding |
|---|---|---|
| P5 Uniqueness | "from screening grep; not re-run" (pass without fresh evidence) | re-run here: holds (only `yogurt_brand_choice`, a different task) |
| proc Reproducibility | two `wget`s | verified now: both URLs 200, size and date match |
| proc Licence and citation | "CC BY 4.0 article; EPFL research" | pass rests on the article's licence; the data file's terms are untested (item 1 above). Should read "concern (noted)", not pass |
| P1 Ethics | "no objection found" | thin but adequate: anonymised diaries, numeric ids dropped, no direct identifiers in the 23 features |
| P5 Damage and repair | "matches Table 2" | verified: counts and the 10.5 GBP maximum match the codebook's Table 2 |
| P4 Available at prediction time | pass (concern noted) | holds; add the Saturday-charge fact to the concern |
| P4 Recording by class | "no missing values" | verified: 0 missing |
| P6 Metric | computes on all windows, smallest class 131 | verified: 131 to 254 per fold |

Every other pass item has evidence in the builder report that I reproduced (copies across the split, split shares,
duplicates, the metric's source).

</details>

<details><summary>Column audit</summary>

**Verdict: no leak found. One data error in a source-computed column (the congestion charge) and one wrong sentence
in the notes. Neither changes the ship decision.** Prediction point: a planner simulates a trip of a later day, given
its origin, destination, date, start time and purpose and the traveller's profile, with each mode's level of service
read from a journey planner.

**Files**

`lpmc.dat` is the only data file on the EPFL page and the definition reads it. `CS_LPMC.pdf` is the codebook. The
paper's Table 1 also lists `ori_postcode`, `desti_postcode`, `dur_pt:total` and `traffic_var`. The postcodes were
not released. `dur_pt:total` is the sum of the four `dur_pt_*` legs. `traffic_var` is `driving_traffic_percent`.
No file is left out without a reason. I did not re-list the EPFL page and relied on the builder's file table for it.

**The level-of-service columns are of the query date (read later)**

The paper (2.1.4) says the times were queried "two weeks after the request", so about 2016-17. The costs come from a
cost model. The data confirms that every trip got one tariff and one network state, whatever its year:

| Check (raw file) | 2012 | 2013 | 2014 | 2015 |
|---|---|---|---|---|
| full-fare single-bus fare, most common value | 1.50 for all 26,575 such trips (607 at 0, 475 at 0.75) | same | same | same |
| full-fare trips with rail, mean `cost_transit` | 3.46 | 3.52 | 3.52 | 3.49 |
| `cost_driving_fuel` per straight-line km, median | 0.187 | 0.187 | 0.185 | 0.185 |
| congestion charge when charged | 10.5 | 10.5 | 10.5 | 10.5 |

The mean times by survey year are flat too: `dur_walking` 1.109 / 1.122 / 1.157 h, `dur_driving` 0.282 / 0.279 /
0.285 h, `driving_traffic_percent` 0.336 / 0.334 / 0.338.

What this means, column by column:

* None of these columns depends on the chosen mode, and none carries the trip's date. No row's outcome reaches them,
  so they are not a leak (LEAK-1, LEAK-10).
* The fares and the charge are one later tariff applied to every year. A real price change between 2012 and 2015
  (the bus fare, the June 2014 charge rise) is therefore not in the features. That makes them noise relative to the
  trip day, not information from the future. A planner's model reads the same planner output, so the use case is
  served. The definition's note already says this.
* Walking and cycling times do not depend on the departure time (paper 2.1.2), so their query date hardly matters.

**Column table**

| Column | Meaning (paper Table 1 / codebook) | Known at prediction? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| `travel_mode` (target) | the diary's main mode by distance; drive includes passenger, taxi, van, motorbike | outcome | category, 4 levels decoded | fine | USE-5 |
| `purpose` | trip purpose built from the origin and destination purposes | yes, a simulator's trip comes with its activity | category, 5 codes decoded | fine | CLEAN-12 |
| `fueltype` | the household vehicle's fuel type, used for the operating cost; "average car" if none | yes (household) | category, decoded | fine. The note is partly wrong, see problem 2 | CLEAN-12 |
| `faretype` | the passenger's PT fare type | yes (person, constant within all 31,954 persons) | category, nominal. The dtype probe's ordinal_like flag is wrong: full, 16+, child, disabled and free have no order | fine | CLEAN-14 |
| `bus_scale` | share of the full bus fare paid: 0, 0.5, 1 | yes (person, constant) | float. A real scale, so a number is right. It differs from `faretype` (1,741 full-fare trips have a reduced bus scale) | fine | CLEAN-14 |
| `travel_date` | travel date (from year, month, day) | yes, the planner knows the day it simulates | datetime, split column | fine | SPLIT-32 |
| `start_time` | trip start, hours from midnight | yes | float; all values whole minutes | fine. Times are heaped on :00/:30 (54% of walk trips, 67% of PT trips), but within commute trips the gap shrinks to 64-68% for every mode, so the mix of purposes explains it, not recording by class | LEAK-39 |
| `age` | age in years | yes | int, 5 to 99 (2 trips at 99, 6 at 94) | fine | |
| `female` | sex flag | yes | 0/1, categorical | fine | |
| `driving_license` | holds a licence | yes | 0/1, categorical. 10 trips under 17 have one, kept and noted | fine | CLEAN-5 |
| `car_ownership` | none / fewer cars than adults / one or more per adult | yes (household) | ordered category, order checked against the codebook. The open_end flag is expected: the top level is "or more" by name | fine | CLEAN-25 |
| `distance` | straight-line distance between origin and destination postcodes, m | yes | int, 77 to 40,941 | fine | |
| `dur_walking`, `dur_cycling` | journey-planner walk and cycle times, h | yes (planner) | float. Walking speeds 0.45 to 5.6 km/h, median 4.0 | fine | |
| `dur_pt_access`, `dur_pt_rail`, `dur_pt_bus`, `dur_pt_int` | PT route legs, h | yes (planner, query date) | float. 88 routes have no bus or rail leg; the paper's filter (c) should have removed them, but they are minor and kept | fine | |
| `pt_interchanges` | number of PT changes | yes (planner) | int count. Consistent with `dur_pt_int` (0 contradictions) | fine | |
| `dur_driving` | driving time under best-guess traffic, h | yes (planner) | float. 1 trip of 133 m at 1 s (479 km/h straight-line); 3 trips above 100 km/h, all short walk trips | fine (3 trips) | |
| `driving_traffic_percent` | traffic variability, (pessimistic − optimistic) / typical duration | yes (planner) | float, 0 to 1.25 (5 above 1, all very short drives) | fine | |
| `cost_transit` | PT fare from the TfL API and fare rules | yes (cost model, query-date fares) | float. 0 for all free-fare trips; 1.4% zero among full fare, flat across modes (1.1-1.7%) | fine | |
| `cost_driving_fuel` | vehicle operating cost (WebTAG) | yes (cost model) | float, 3 zeros on 133-157 m trips | fine | |
| `cost_driving_ccharge` | central London congestion charge on the driving route | yes (cost model) | float, 0 or 10.5. About 1,000 charges fall outside the charging hours, see problem 1 | data error in the source, question | CLEAN-5 |
| dropped: `trip_id`, `household_id`, `person_n`, `trip_n` | ids. The household id is issued in date order (Spearman 0.99999) | the household id is a copy of time | dropped | fine. The builder's issue 1 (keep `person_n`/`trip_n`) is a judgement I leave to it | LEAK-6 |
| dropped: `travel_year`, `travel_month`, `survey_year`, `day_of_week` | date parts | yes | folded into `travel_date`. `day_of_week` matches the date on all 81,086 rows | fine | |

There are no missing values in any column, so no column starts or stops being recorded within the history
(`splits_feature_missing_in_test` does not fire).

**Problems, ranked**

**1. The congestion charge is set on about 1,000 trips the charge never applied to (cleaning, P7)**

The paper (2.1.3.2) says the charge "is ignored for journeys on weekends, bank holidays and outside hours". From
2012 to 2017 the charge applied Monday to Friday, 07:00 to 18:00, and not from 25 December to 1 January. The file:

| Case | Charged trips | Share of that group charged |
|---|---|---|
| Sunday | 0 | 0% |
| bank holidays | 0 | 0% |
| **Saturday** | **981** | 8.6% (weekdays 11-13%), with an hour profile like a weekday's |
| weekday start at 22:00 or later | 34 | 23:00 starts charged at 4.5%, 22:00 at 0.1% |
| 25 Dec to 1 Jan, weekday daytime | 13 | |
| weekday start at exactly 18:00 | 483 | a boundary case, probably an inclusive rule; not counted as an error |

That is 1,028 wrong charges out of 8,272 (12%), 1.3% of the rows. Saturday is the bulk, so the most likely cause
is a weekday bug in the source's cost script. These charges do not depend on the class (PT is 67% of the wrongly
charged trips and 74% of all charged trips), so they are noise in one feature, not a leak. A journey planner used
in deployment would return no charge on a Saturday.

| | Option | Pro | Con |
|---|---|---|---|
| A | Keep as published and add a note (count, rule, likely cause) | the release as the source shipped it; minimal preprocessing (it does not separate classes) | about 1,000 training and test rows have a wrong cost |
| B | Set the charge to 0 on Saturdays, for starts at 22:00 or later, and from 25 Dec to 1 Jan (1,028 trips) | matches the source's own stated rule and the real tariff | an edit of a source value; the 18:00 boundary is left as is |

Recommendation: **A**. The error is small, it is not tied to the class, and the minimal-preprocessing rule fixes
only what separates classes for non-target reasons. B is a clean, rule-based alternative if the curator prefers
feature values that match the real tariff.

**2. One note in `curation_comments` is wrong: "average car" is not only for households without a car**

The note says `fueltype` is "average car when it owns none". In fact 1,537 of the 25,244 "average car" trips
(6.1%) come from households that own cars: 515 with fewer cars than adults and 1,022 with one or more per adult.
These are presumably households whose vehicle's fuel was unknown. Remedy: reword the note to "'average car' when it
owns none or its fuel is unknown (1,537 trips of car-owning households)". No change to the data.

**Checked, no finding**

* Copies of time: the level-of-service means are flat by year, and the only copy of time, the household id, is
  dropped.
* Columns set after the trip, or a span the outcome cuts short: none. The durations and costs are per alternative,
  not of the chosen trip.
* Recording by class: no missing values. `start_time` heaping is explained by purpose. Zero fares are flat across
  modes.
* Ordinal order (`car_ownership`) checked against the codebook.
* Flags (`female`, `driving_license`) are categorical and the codes are decoded.

</details>

<details><summary>Split audit</summary>

**Verdict: right with notes.** The temporal split on `travel_date` fits the use case: trips of later survey days, every household inside one day, no label delay. Six quarterly windows is a reasonable stand-in for the source's one-year test. On this data, how far ahead the model predicts (up to a year) barely changes the score, so the window length mostly decides how many windows we get, not how hard the test is. One claim in the splits comment is wrong ("every season twice"), and the leaf depends on the curator's horizon sign-off.

**Tree walk (SPLIT-36)**

Survey (LTDS, a rolling household survey) → `[SUR.meets]`: "the surveyed population at a later round" (paper 2.2, "to emulate the use case of predicting future trips") → `[ORDER.order]`: yes, every trip carries its travel date (2012-04-01 to 2015-03-31) → `[ORDER.windows]`: **yes for a quarter-long window, no for a year-long one** → `[ORDER.small]`: no (81,086 rows) → `L-ORDER.windows`. This matches the definition's `split_leaf` and the split it ships.

The leaf depends on the horizon. `[ORDER.windows]` asks for three test windows "of the use case's size". If the curator sets that size to the source's year, the answer is no. The walk then goes to `[ORDER.exception]` (overlapping or wider windows, or training below half, is a person's call) or to the forced step. So signing off the quarter (issue H) also signs off the leaf.

**Checks**

| Check | Result | Evidence | Rule |
|---|---|---|---|
| Entities across the split | pass | 0 households and 0 persons on more than one date (re-run on lpmc.dat), so any date cut keeps them whole | SPLIT-24, LEAK-42 |
| Regime | pass | known population, later trips; temporal is right | SPLIT-32 |
| Time column = moment of prediction | pass | the trip date; the planner simulates that day's trip | USE-3 |
| Inputs issued ahead of the time column | pass, noted | the level-of-service values were read from the journey planner around 2016-17, after every window. Train and test use the same query date, so no window sees later information than another. But the features carry no network change from 2012 to 2015 | SPLIT-10, LEAK-10 |
| Gap / late labels | pass, no gap | the diary records the mode on the travel day. The survey's data arrive by year (assumed, see the Horizon block), but a model a full year stale loses only 0.001 to 0.002 log loss (table below), so measurement shows no shortcut through recent labels | SPLIT-10 |
| Half-data floor | pass | train shares 52.4, 61.0, 67.5, 76.5, 85.1, 93.9%. Jul-Sep 2013 would train on 42.9% and is left out. No window under 50% | SPLIT-14 |
| Test window size | pass | 4,983 to 7,248 trips per window (needs at least 33) | SPLIT-14 |
| Count | 6 of 9 (warning `splits_below_target`) | target 9 (two thirds of 81,086 = about 54,000 units, the 3x3 tier). The half-data floor stops more quarters | SPLIT-15 |
| Choice of windows | pass | the six are every quarter above the floor, the newest included. Not a bare walk-back, and no model score chose them | SPLIT-15 |
| Newest period complete | pass (accept `time_newest_period_short`) | March is low in every year: 860 / 1,030 / 892 trips (27.7 / 33.2 / 28.8 a day), with Feb at 62 to 77 a day. March 2015's mode shares (walk .202, cycle .035, PT .389, drive .374) sit between March 2013 and March 2014. Jan-Mar 2015 holds 4,983 trips against 5,304 and 5,567 in the same quarter of earlier years (90-94%): a fieldwork season, not a cut | LEAK-24 |
| Season-shaped windows | **claim refuted** | the splits comment says the windows "cover every season twice". Oct-Dec and Jan-Mar are tested twice, but Apr-Jun and Jul-Sep only once (2014). Every training side holds every season at least once | writing |

**Horizon**

Measured on lpmc.dat with untuned LightGBM and logistic regression, features as shipped except the date, which enters as month of year.

**Staleness.** For each of the four newest test quarters, train on a fixed 12 months (about 27,000 trips) ending 0 to 4 quarters before the test starts. The table gives the mean test log loss over the four quarters.

| Lag (quarters) | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| LightGBM | 0.6776 | 0.6795 | 0.6801 | 0.6790 | 0.6782 |
| Logistic | 0.6934 | 0.6940 | 0.6943 | 0.6944 | 0.6948 |

A model one year stale loses about 0.001 log loss. The paired difference per quarter runs from -0.012 to +0.012, which is noise. Whether the model predicts 3 or 12 months ahead does not change the score. The source's own reason for a future-year test, "changes in unobserved explanatory variables" (paper 2.2.2), barely shows over 2012-15. The public-transport rise in late 2014 (probe 13) stays within this.

**Season.** The test season moves the score far more than the horizon does. Quarter scores range from 0.608 (Jan-Mar 2015) to 0.702 (Jul-Sep 2014, high cycling share). So short windows mainly add variety of seasons and test periods.

**Options, expanding training on all earlier days**

The log-loss columns are information only, never used for the choice.

| Option | Windows (test months) | Train shares | Test trips per window | Non-overlapping | LGBM mean (SD) | Logistic mean (SD) |
|---|---|---|---|---|---|---|
| **A quarters (implemented)** | 6: Oct 2013 to Mar 2015 | 52.4-93.9% | 4,983-7,248 | yes | 0.643 (0.037) | 0.682 (0.031) |
| H half-years | 3: Oct 13-Mar 14, Apr-Sep 14, Oct 14-Mar 15 | 52.4, 67.5, 85.1% | 12,246 / 14,203 / 12,117 | yes | 0.644 (0.039) | 0.682 (0.032) |
| B 12 months, step a quarter | 3: Oct 13-Sep 14, Jan-Dec 14, Apr 14-Mar 15 | 52.4, 61.0, 67.5% | 26,449 / 26,641 / 26,320 | no (neighbours share 9 of 12 months) | 0.661 (0.004) | 0.696 (0.004) |
| C survey years (source) | 2: Apr 13-Mar 14, Apr 14-Mar 15 | 33.9, 67.5% | 27,288 / 26,320 | yes | 0.663 (0.003) | 0.694 (0.002) |

**Horizon block for the record's review**

- **Verdict:** temporal, horizon to sign off (SPLIT-12).
- **Length:** a quarter, which is our assumption. The source gives a one-year test ("a holdout sample from a future year", paper 2.2.2) and no refit cadence. The data come as an April-March survey year; that the survey is processed and handed over by year is our assumption, not stated in the source.
- **Gap:** none. The mode is recorded on the travel day. A model trained up to a year earlier scores the same (staleness table), so a data-delivery gap would change nothing measurable.
- **Time frame:** Oct 2013 to Mar 2015, every quarter that trains on at least half the trips. It includes the source's whole test year (Apr 2014 to Mar 2015) and the half-year before it.
- **Why not the source's year (C):** two windows, one at 33.9%, so it fails the three-window minimum and the half floor (SPLIT-14, Must) and goes to the forced step.
- **Why not B:** its three windows share 9 of 12 months with their neighbours. Their scores differ by 0.004 SD against 0.037 for A, so they are close to one evaluation counted three times. Overlap is an option only where nothing else reaches three windows (SPLIT-15), and A and H do. B's one gain is the source's exact horizon, and the staleness table shows that horizon changes nothing.
- **Why not H:** a valid alternative. Each window holds a winter half and a summer half, so no window is a single season. But it gives 3 splits against A's 6, and the target is 9.
- **Recommendation:** A, six quarters. It keeps the most non-overlapping windows above the floor, and the horizon it gives up costs nothing measurable. Accept `splits_below_target` (6 of 9, the half floor stops more) and `time_newest_period_short` (March is a fieldwork low in every year) with it. If the curator wants the source's year as the deployment horizon, H is the honest compromise, not B.

**Problems, ranked**

1. **The horizon is our assumption, and the leaf rests on it** (P4, SPLIT-12, SPLIT-36). Not a defect, but a sign-off. Evidence: the staleness table, plus the tree walk above. Remedy: the curator signs off the quarter (issue H); the splits comment names the measurement as the reason.
2. **Refuted claim: "every season twice"** (writing; claims). Apr-Jun and Jul-Sep are tested only once. Remedy: change the splits comment to "Oct-Dec and Jan-Mar twice, Apr-Jun and Jul-Sep once, each training side holding every season".
3. **Splits comment should state the staleness result** (SPLIT-12: name where the length comes from). Remedy: add one sentence, e.g. "a model trained on 12 months scores within 0.002 log loss whether it predicts 0 or 4 quarters ahead (Apr 2014 to Mar 2015), so the quarter is chosen for the count, the year being the source's test".

No leak, entity or censoring problem found across the split.

</details>

<details><summary>Domain practitioner</summary>

Role played: a transport modeller at a city transport authority (TfL-style). I run a trip-based demand model: for each trip of a synthetic population I draw a mode from the model's probabilities, under the network and prices of a scenario, then assign the drive trips to the highway model and the PT trips to the transit model.

**Fit: direct** (agrees with the definition). One row is one trip whose mode I would draw, the inputs are the ones my synthetic population and network skims hold, and the source built the data for this simulation and validated it the way modellers do (holdout log-likelihood). The gaps below are real but none moves the task off my decision.

**1. Do I have these inputs when I simulate?**

| Input | Do I have it? | Note |
|---|---|---|
| purpose, start_time, travel_date | yes | the activity schedule of the synthetic person gives them |
| age, female, driving_license, car_ownership | yes | standard synthetic-population attributes |
| faretype, bus_scale | yes | concession entitlement follows from age and status |
| fueltype | mostly | synthetic populations rarely carry the household's fuel type; here it doubles as a no-car flag ("average car") |
| distance, dur_*, pt_interchanges, driving_traffic_percent | yes | in practice from my own network model's skims, here from Google queried around 2016-17; for both, the level of service belongs to a network other than the one the 2012-15 traveller faced |
| cost_transit, cost_driving_fuel, cost_driving_ccharge | yes | from my cost model; the charge is 10.5 GBP on all 10.2% of charged trips, so the June 2014 rise is not in the data |

What I would always have and the table lacks (not in the release, so nothing to fix): **household income** (my value of time), **origin and destination zone** (inner/outer London, parking, PT accessibility; only distance and the charge flag stand in), and the **tour context**. On the raw file, 60.6% of trips follow an earlier trip by the same person that day and 83% of those use the same mode as the previous trip; 81.7% of people use one mode all day. A tour-based model chooses mode per tour; this trip-based table sees each trip alone. That is the source's design and the norm for trip-based models, so I take it as a known gap, not a defect.

On review issue 1 (`person_n`, `trip_n`): `person_n` is a numbering within the household with no documented meaning, so I gain nothing from it. `trip_n` carries tour position, but purpose (home-based vs non-home-based) and start time already carry most of it, and the real gain, the previous trip's mode, is not a column. I agree with **A (drop both)**.

**2. Is the target what I act on?**

Mostly. I need a probability per mode, not a class: I draw from it (the source's stated use, Hillel et al. 2018, 2.2). The gap is the **drive class**: it merges car driver, car passenger, taxi, van and motorbike (paper 2.1.1). For highway assignment only the driver trips add vehicles; a passenger or taxi trip loads the network differently. The source made this merge and the release cannot undo it, so it stays, but it is the largest difference between this target and the one I feed onward.

**3. Does a row match my decision, and the test my deployment?**

The row does: one simulated trip, one mode draw. The test only partly: I estimate on a base-year survey and apply the model to scenarios **several years** out, re-estimating every few years when a new survey or a new model version arrives, never quarterly. The source's own holdout (train two survey years, test the third) is closer to that than quarterly refits. On issue H I lean to **B (12-month windows, the newest being the source's split)** on use-case grounds, and A is acceptable as a stricter-than-needed but valid temporal test. Neither test checks what I care about most, the response to a change in time or cost (elasticities): the level of service is one query for all three years, so no window holds a network or price change. This is the gap of every held-out mode-choice test, not of this dataset.

Missing expansion factors (the case study says they exist and were not released): my mode shares are weighted to the population; the benchmark is unweighted. A small gap.

**4. Would I use this model?**

Yes, as a mode-choice component, if it beats a multinomial logit on holdout log-likelihood **and** keeps sensible signs: the probability of driving falls as fuel cost or the charge rises, PT falls with interchanges and duration. A black-box model with a better NLL but a non-monotonic cost response would not get past a model audit, since my scenarios move exactly those inputs. The task probes fit that picture: linear 0.685 beats RF 0.699 and untuned LightGBM 0.725, near the paper's tuned GBDT 0.651.

**5. Does the metric score my decision?**

**Yes.** `log_loss` (the paper's NLL, primary metric) is a proper scoring rule on the probabilities I draw from, at the unit I simulate (a trip) (MET-1, MET-8). Accuracy would score a choice I never make (MET-6). I would also check mode shares by segment (purpose, car ownership) against the survey, but that is calibration a proper score already rewards, not a better single metric.

**Gaps, ranked by how much they change the task**

1. Drive merges driver, passenger, taxi, van and motorbike: the class I pass on to highway assignment is coarser than I need (USE-5; source's choice, not fixable).
2. Horizon: quarterly refits are not how a demand model is used; years are (issue H; favours B; USE-1, SPLIT-19).
3. Level of service from one later query: no window tests a response to a price or network change (USE-6; documented in the notes).
4. Missing income, zones and tour context (USE-6; not in the release).
5. No expansion weights: unweighted score (minor).

**What an expert would change**

Within the release: nothing beyond issue H; the definition already drops the ids, decodes the codebook and keeps the source's metric. Wording: the `fit_reason` phrase "as a planner's model would read them" is a fair analogy (a planner's skims also come from a network other than the trip's), I would keep it.

**Sources**

Hillel, Elshafie, Jin 2018 (doi:10.1680/jsmic.17.00018; sections 2.1.1, 2.1.4, 2.2); case study CS_LPMC.pdf via the definition's notes; Hillel et al. 2020 on shared and return trips (builder's papers); the raw `lpmc.dat` (tour-consistency and charge counts above); `task_probes.txt`; `use_case.md` (USE-1, USE-5, USE-6, USE-8), `metrics.md` (MET-1, MET-6, MET-8). Practice knowledge: trip-based and tour-based mode choice in strategic demand models (TfL's LTS / MoTiON class of models).

</details>

<details><summary>Blind review</summary>

**Verdict: include with small changes.** This is a real, well-documented mode-choice task with clear signal and no leak I could find. I would add day of week back (or confirm it can be derived from `travel_date`) and keep the household id as group metadata.

**What the task is**
London Passenger Mode Choice (LPMC; Hillel, Elshafie & Jin 2018, Proc. ICE Smart Infrastructure and Construction 171(1)) is built from trip diaries of the London Travel Demand Survey (LTDS), April 2012 to March 2015. Each trip diary is joined to Google Directions durations and to TfL / WebTAG costs for all four modes. The target is the chosen mode: walk, cycle, public transport, or drive. The paper says drive "includes car passenger, taxi, van and motorbike". Transport planners and modellers make this prediction from trip and traveller characteristics when they model demand, for example when they assess a fare, a congestion-charge or a service change. This is a real and classic use.

**Checks done**
| Check | Result |
|---|---|
| Rows vs. source (`lpmc.dat`, fetched 2026-11-27) | 81,086 = 81,086. The class counts match the source codes 1-4 = walk 14,268 / cycle 2,405 / PT 28,605 / drive 35,808 |
| Paper's stated size | "81 086 journeys across 3 years"; shares 17.6/3.0/35.3/44.2% match |
| Households / persons | 17,616 households, 31,954 persons, 2.54 trips per person; 81.7% of persons use a single mode |
| Households on more than one date | 0 (LTDS: "Each household is surveyed on one day of the year") |
| Co-traveller groups (same date, distance, start time, purpose) | 25,824 rows in 11,214 groups; 99.35% of groups share one mode |
| Exact duplicate rows | 110. These are co-travellers with identical attributes, not copies |
| Missing values | none |
| Mode shares by quarter | stable (drive 41-47%, PT 34-39%) |
| LightGBM (25k training rows before 2014-04, test 2014-04..2015-03) | log loss 0.667 vs. prior 1.151; accuracy 0.744; macro OvR AUC 0.867 |
| The same model on a random 70/30 split | log loss 0.626. The random split scores better because of co-traveller and household clustering plus some drift |
| Top gain features | car_ownership 0.19, distance 0.15, dur_walking 0.14, dur_driving 0.08, traffic 0.07, age 0.06 |

**Concerns, most to least serious**
1. **Clustered rows. The outer split is safe, but nothing protects inner validation.** About 32% of rows belong to groups of household members travelling together, and these groups almost always share a mode. Persons also contribute about 2.5 trips each. Every household has a single survey date, so a split on `travel_date` keeps each household on one side. The outer evaluation is therefore honest. However, `household_id` and `person_n` were dropped, so a method that tunes with random K-fold inside the training window will be optimistic: random-split log loss is 0.626 vs. 0.667 temporal. *Change:* keep `household_id` as a group/metadata column, not as a feature, so that inner CV can be grouped. The source authors did this: their folds were "grouped by household" (from a summary of the paper, not seen verbatim).
2. **Day of week and month were dropped.** The source has `day_of_week` and `travel_month`. Day of week matters: the congestion charge and traffic apply on weekdays only. It is recoverable only if `travel_date` is offered to models as a feature, and `task.md` does not say whether it is. *Change:* add `day_of_week` (and `travel_month` if wanted), or confirm that the date is a feature. A date used only to split would otherwise remove this information.
3. **The alternative attributes were computed after the trip.** The durations come from Google Directions requests made after the survey, "set for two weeks after the request date ... typical conditions". They are not the conditions the traveller faced. A planner would compute them the same way at prediction time, so this is not a leak. It is a fact to record, and it adds feature noise that is uniform across windows.
4. **The temporal split is acceptable but not strongly motivated.** The data is a repeated cross-sectional survey with stable shares. Holding out later survey years matches the source paper's evaluation (year 3, 2014/15, held out; from the summary, not seen verbatim) and a planner's forward use, so I accept it. I could not see the six window boundaries or the size of the first training window.
5. **Label semantics.** "drive" covers car passengers, taxis and motorbikes, which is why children aged 5+ appear as "drive". This should be documented, but it is not a defect.
6. **Minor plausibility points.** 10 rows have age <17 with a driving licence. `fueltype = average car` coincides almost exactly with `car_ownership = no cars` (23,707 of 25,244 rows), because the source imputes it by design ("If the household owns no vehicle, an average fuel type is used"). That makes it redundant but harmless. `distance` is straight-line distance.
7. **Licence not verified.** The article is CC BY 4.0. I could not find the dataset's own terms. The data is publicly hosted by EPFL TRANSP-OR (`lpmc.dat`, HTTP 200).

**What I could not check**
- The technical report CS_LPMC.pdf: no PDF text extractor was available. I relied on the paper's publisher page, which was partly truncated.
- The exact six test-window boundaries and whether `travel_date` is a model feature.
- The dataset licence.
- Whether rows were dropped or columns re-encoded beyond what I checked. I compared the row count, class counts and the source columns. I did not match rows one to one, because the prepared table is re-sorted by date.

</details>

<details><summary>Task gamer</summary>

**Verdict:** the task can be gamed only a little. No labels cross the split, because every test window holds whole travel dates. Rebuilding households, persons and joint trips from the unlabelled rows of the same window lowers mean log loss from 0.638 to 0.607 (about 5%). That information comes from the composition of the test set, which a deployed per-trip model would not have.


**Honest models.** Untuned LightGBM, with the date as ordinal plus day of week and month: mean log loss 0.681 (0.648 / 0.666 / 0.733 / 0.728 / 0.651 / 0.661 for r0..r5). It overfits, and a random-noise column moves it by up to ±0.013. The better honest model has no date ordinal, keeps day of week and month, uses lr 0.03, and picks its number of trees by early stopping on the last 10% of training rows before refitting. Its mean is **0.638** (0.604 / 0.633 / 0.698 / 0.666 / 0.623 / 0.605), and five noise columns move it by **±0.0025 per split**. All gains below are measured against this model.

**Exploits ranked by gain**

| # | Exploit | Script | Honest score (mean) | Exploited score (mean) | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | All group context from unlabelled rows (person + joint trip + household), then smoothing log-probs within joint-trip groups | v2.py, v3.py | 0.638 | 0.607 | 0.024 to 0.035 | Partly; see 2-4 | Decide whether a whole day / household is the unit; see below |
| 2 | Joint-trip companions: count of other rows with the same date, start time and distance, and the minimum age in that group | v2.py | 0.638 | 0.614 | 0.017 to 0.030 | No for a per-trip simulator (who travels with whom is not among the stated inputs). Yes only if the simulator schedules joint trips before choosing the mode | Add a "joint trip / party size" feature on purpose, or accept it as known |
| 3 | Rebuilt household (rows linked by person key or by same date and distance, within the same car ownership and fuel type): number of persons and trips, min/max age, max distance | v2.py | 0.638 | 0.620 | 0.013 to 0.025 | Household composition: arguably yes (a synthetic population has households). Members' trips that day: only if the day's schedule is simulated first | As for 2 |
| 4 | Person-day context (person key = date + profile): number of trips, total/max distance, trip order, first and last start | v2.py | 0.638 | 0.633 | 0.004 to 0.009 (noise ±0.0025) | Probably yes in a tour-based activity simulator, where the day's schedule exists before mode choice | Small; accept |

What decides 2-4 is whether the target use (a trip "to be simulated") runs after a full-day, household-level activity schedule has been generated. If it does, 3-4 are signal and only the joint-trip link (2) is questionable.

**Mechanisms**

- **Joint trips (2).** 32.5% of rows share date, start time and distance with another row: household members travelling together. Within such a group the mode agrees in **99.7%** of cases. The labels stay hidden, but the existence of a companion and their age (a child escorted, a group trip) say a lot about the mode (escorted children are driven). Smoothing predictions within these groups adds only 0.0017, because the features already capture the agreement. Mildest fix: none needed for leakage, since the split keeps groups together and no labels cross it. If the task means per-trip prediction from the stated inputs, the only clean fix is to keep exactly one trip per household-day, as several LPMC papers do. Rounding `start_time` to the hour would weaken the link, but it costs signal and `distance` still links trips.
- **Households and persons (3, 4).** The kit dropped `household_id`, `person_n` and `trip_n`, but date + age + sex + licence + car ownership + fuel type + fare type + bus_scale rebuilds 31,330 person-days, and these match the source's people. Linking by shared distance gives 24,232 households. Mode agreement with the group's first row is 86% within a person and 85% within a household. A deployed model would see these trips only if it simulates the whole day.

**Flaws that hurt an honest model**

None found. Training on only the last 365 days is worse (mean 0.719 vs 0.681 on the untuned model, worse on every split), so the old rows are not stale. Label rates by quarter are stable (drive 41-47%, PT 34-39%, walk 16-19%, cycle 2-4%). A date ordinal hurts the tuned model by 0.005-0.023, because the trees extrapolate flat into the test windows. That is a modelling choice, not a flaw in the task.

**Attacks that found nothing**

| Attack | Result |
|---|---|
| Row order: global position, rank within date (untuned model) | Within noise (-0.013 to +0.003, noise ±0.013). Rows are sorted by date and shuffled within a date; the Spearman correlation of kit order with source order within a date is 0.00 |
| Next-row label agreement | 0.385 vs 0.351 by chance; the small excess comes from same-date neighbours only |
| Formats: start-time minute rounding, distance last digit, seconds part of walking time, fuel-cost cents | Format-only model 1.12-1.17, about the prior entropy of 1.14, so no signal. Added to the honest model: mean 0.6375 vs 0.6383 (−0.0016 to +0.0044, noise ±0.0025) |
| Value counts over all rows (distance, date) | 0.6381 vs 0.6383, noise |
| Train vs test classifier, grouped by date, without month/day of week | AUC 0.50-0.53, no shift. With month: 0.82-0.92, trivially because each test window is one quarter |
| Copies across the split | None possible: train and test dates do not overlap, and households are surveyed on one date |
| Columns from after the prediction point | None seen. All mode times and costs are modelled (Directions-API style) for every alternative, not measured on the chosen mode |
| Weight | None in the task |
| Transforms over all rows | None: raw units, nothing scaled to 0-1 or standardised |

**Source lookup:** matching the kit to the public `lpmc.dat` on date + age + distance + start time + times recovers 99.99% of labels. This is not a flaw of the task. The preparation dropped ids, `survey_year`, `day_of_week`, the year/month/day parts (merged into `travel_date`) and nothing else; all 81,086 rows are kept and values are unchanged.

**Web**

Hillel et al. show that trip-wise CV on LPMC leaks through return, repeated and shared household trips (up to 96% of validation trips have a same-mode match in training), and recommend splitting grouped by household. The date-based temporal split here satisfies that, because households fall on one date. No competition or "magic feature" threads exist. Sources: https://transp-or.epfl.ch/documents/technicalReports/HillelNew2020.pdf ; https://discovery.ucl.ac.uk/10174117/2/Hillel_%20New%20perspectives%20on%20the%20performance%20of%20machine%20learning%20classifiers%20for%20mode%20choice%20prediction_VoR.pdf

**Not checked**

- Whether the intended simulator generates joint household trips before mode choice. This decides whether exploits 2-3 are signal.
- I did not read the technical report PDF in full.
- Tuned models other than LightGBM.

</details>

<details><summary>Precedents</summary>

Verdict: mostly consistent. One real departure: the window layout. The closest precedent is sberbank, 2026-11-19, Andrej. There the source's test period was read as a benchmark period, not as the use case's horizon, and the windows were chosen to reach SPLIT-15's target count. Here the same reading stops at 6 windows, although 9 windows that all train on half the data exist. One wording departure: the late-read level-of-service columns.

**Decisions checked**

| # | Decision (as built) | Standing | Closest precedents |
|---|---|---|---|
| H | Six quarterly windows, Oct 2013 to Mar 2015. The source tests one survey year. | **Departs without a stated reason, partly.** Using a shorter window than the source's year follows sberbank. Stopping at 6 does not: the claim "the half-data floor stops more" is true only for quarters. | sberbank_housing_market_forecasting, issue 7 (Resolved 2026-11-19, Andrej, D: nine one-month windows, "the use case ties no length"); issue 6 (2026-11-11, Lennart: seven months, the source's shortest, later replaced); medical_facility_operational_data (SPLIT-12/19 row: the source's two weeks followed where the source states a horizon) |
| H-c | Survey-year windows not used: 2 windows, the older one at 33.9% | **Consistent.** The 30% exception covers the training share only, never the three-window minimum. | anes_voting_2026 (2026-11-11, Lennart: rounds as windows, four of them at 40.0% to 49.2%, nine windows); ai4d_lab_tanzania_tourism (2026-11-18, Andrej: two survey waves are too few, so `ForcedIIDFromTemporal`). LPMC differs from tanzania in one fact: every trip has a day-level date, so windows below the survey year exist. |
| H-floor | No window under 50%; Jul-Sep 2013 (42.9%) not offered as an exception | **Consistent.** The exceptions down to 30% kept windows that added years, seasons or events the newer windows lack (mercedes 31.5%, ieee 38.9%). Jul-Sep 2013 adds no season that the six quarters do not already hold twice. | SPLIT-14 Cases rows (anes, ieee_fraud_detection, mercedes_benz, maps_router, 2026-11-11, Lennart); sberbank issue 7 (2026-11-19, Andrej: the under-half window dropped in favour of shorter windows) |
| LOS | Journey-planner times and costs read ~2016-17 and joined onto 2012-15 trips. Kept, written as "Note: ... so no leak". | **Consistent in substance, departs in form.** The keep matches the precedents. Those precedents write a `Potential leak, kept on purpose:` bullet with a condition for revisiting it, not "no leak". | sberbank issue 4 (Resolved 2026-11-11, Andrej, B: a district read of unknown date, kept with that bullet and a `fit_reason` clause); house_sales (values as of July 2015, the same bullet); tunisian_fraud_detection_challenge (LEAK-10 row, 2026-11-05, Lennart: registry fields read at extraction kept with a note, because no mechanism ties a change to the outcome) |
| Metric | `Metric.source("log_loss")`, the paper's primary NLL | **Consistent.** It is the paper's own deliberate choice, it equals the MET-8 multiclass fallback, and the use case asks for calibrated probabilities (MET-1). | otto_group_product_classification_challenge, bioresponse, numerai28_6 (`Metric.source("log_loss")` from the host) |
| Dups | 110 exact duplicate rows kept: 2-3 people of one household on the same trip, same mode | **Consistent.** These are distinct units that the features cannot tell apart, so they stay with the reason in the notes. | ai4d_lab_tanzania_tourism (LEAK-18, 2026-11-05, Lennart: 965 copies are distinct respondents); hiva_agnostic and qsar_tid_11 (LEAK-19, 2026-10-21, Lennart) |
| Ids | `household_id` dropped as a copy of time (Spearman 0.99999); households whole by construction | **Consistent.** Ids that encode the observation date are dropped (LEAK-10), and entities stay on one side (SPLIT-13, LEAK-17). | sdss_17 `plate`/`fiber_ID` (LEAK-10 row) |
| 1 | `person_n`, `trip_n` dropped | No close precedent found. Not a consistency question; it stays the builder's issue 1. | none |

No drift found: since the 2026-11-19 rules, the curators have decided SPLIT-12/14/15 the same way. A source's benchmark period is not the deployment horizon, the target count is met after the use case's length, and windows under half are dropped where shorter windows avoid them. No third exception of one kind (amendment due) applies to this dataset.

**Reflection prompt for issue H**

**Should the windows reach the target of nine, as on sberbank, now that the quarter is our own choice?**

* **Problem:**
  - The source's year is a benchmark holdout, like sberbank's 7-11 months. Andrej read those as "how long one frozen model is scored, not how long a lender uses one" and chose the layout that reaches the target (sberbank issue 7, D, 2026-11-19)[^p12].
  - Here the quarter is assumed ("the source silent on a refit cadence"). The definition stops at 6 of 9 and says "the half-data floor stops more". That holds for quarters only: Oct 2013 to Mar 2015 is 18 months, every month of it trains on at least 52.4%, so nine two-month windows fit[^p15].
  - Nine two-month windows (counted on lpmc.dat): Oct-Nov 2013 5,121 trips (train 52.4%), Dec-Jan 4,303 (58.8%), Feb-Mar 2014 2,822 (64.1%), Apr-May 4,567 (67.5%), Jun-Jul 5,330 (73.2%), Aug-Sep 4,306 (79.7%), Oct-Nov 2014 5,097 (85.1%), Dec-Jan 4,397 (91.3%), Feb-Mar 2015 2,623 (96.8%). Every window is far above 33 trips[^p14].
  - SPLIT-15 says a use-case length is never shortened to reach the count. The quarter is not a use-case length, so this rule does not block shorter windows. It would block them if the curator signs off a quarterly refit as the planner's real cadence.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Nine two-month windows (the distinguishing fact would be "no cadence is known, so the count decides", as on sberbank D) | Oct 2013 to Mar 2015 in 2-month steps, 52.4% to 96.8% train, 2,623 to 5,330 test trips | reaches the target; same reasoning as sberbank 2026-11-19; no overlap; every month tested; no warning `splits_below_target` | a two-month refit is as assumed as the quarter; Feb-Mar windows are small (every March is a fieldwork low) |
  | b | Six quarters (implemented), and the curator names the quarter as the planner's refit cadence | as built; the splits comment says why the quarter, not "the floor stops more" | calendar quarters are natural for survey processing; equal-length seasons | 6 of 9; a departure from sberbank D that needs this stated reason |
  | c | Three 12-month windows a quarter apart (builder's B) | the source's horizon, overlapping | the paper's own one-year horizon (SPLIT-19) | overlap is offered only where the target cannot be reached otherwise (SPLIT-15), and here it can; 3 of 9 |
  | d | Nine one-month windows, every other month (sberbank's exact layout) | Mar 2015, Jan 2015, Nov 2014, ... back to Nov 2013, all within the half-data span | the literal sberbank layout | leaves half the months untested; single months of 860-2,800 trips |

* **Recommendation:** (a). It applies the 2026-11-19 sberbank reasoning to a case whose facts match: a benchmark-year holdout and no stated refit cadence. Choose (b) only if the curator holds the quarter to be the real cadence, and then write that down. Either way, fix the sentence "the half-data floor stops more".
* **Notes for the AI:** on (a), `TemporalSplits(window=2, unit="months", n_windows=9, min_train_fraction=0.5)`. Check that the windows start 2013-10, 2013-12, ..., 2015-02 and that the `splits_below_target` warning is gone. Keep `time_newest_period_short` with the March-fieldwork reason. Rewrite `task_summary.split` and `splits_comment`.

[^p12]: **SPLIT-12** (Should): the horizon, refit cadence, gap and time unit come from the use case and the source; where they are silent the splits comment says what is assumed, and the curator signs off.
[^p15]: **SPLIT-15** (Must for the newest window): the count aims at SPLIT-33's target (9 here). Fewer windows are accepted with the reason, and windows overlap only where the target cannot be reached otherwise.
[^p14]: **SPLIT-14** (Must): at least 3 windows, every one on at least 50% (30% only as the curator's exception), at least 33 scored units per test window.

**Reflection prompt for the late-read level of service**

**Label the journey-planner columns `Potential leak, kept on purpose:`, as sberbank and house_sales do, or keep "no leak"?**

* **Problem:**
  - The times and costs were read around 2016-17 and joined onto trips of 2012-15 (`Features: Read Later`). LEAK-10 lets attributes looked up after the outcome stay only where the data shows they did not change, or with a curator's note[^l10].
  - The precedents keep such reads with a `Potential leak, kept on purpose:` bullet that names the mechanism and when to revisit (sberbank issue 4, 2026-11-11, Andrej; house_sales).
  - A fact that may set this case apart: the values come from a model (a journey planner), not from observing the row, and the planner's use case reads the same kind of output. Nothing about one traveller's chosen mode can change them. Tunisian fraud kept its registry fields on the same ground (no mechanism ties a change to the outcome, 2026-11-05, Lennart).
* **Options:**

  | | Option | Pro | Con |
  |---|---|---|---|
  | a | Keep "Note: ... no leak" (implemented), with the reason above added | states the fact that sets it apart; the values do not depend on the mode | departs from the label every other read-later keep carries |
  | b | Reword to `Potential leak, kept on purpose:` with the mechanism, the 10.5 GBP charge on every charged trip, and "revisit if dated level-of-service data is found" | follows sberbank and house_sales word for word | calls a model output a suspected leak, which may overstate it |

* **Recommendation:** (b). It is cheap, matches the precedents, and keeps the record searchable by the label.

[^l10]: **LEAK-10** (Must): attributes looked up after the outcome go unless the data shows they did not change. A late read that cannot be located row by row stays with a note only when the traceable part shows no gain.

</details>

<details><summary>Advocate</summary>

**Position: ship as defined (six quarterly windows), with text-only fixes to the notes.** No evidence agent found a
leak, a refuted claim on the target, the prediction point, the split or the metric, or a Must that fails. What they
found is wording, one costing error in a source-computed column, and a weighing call on the window length. Each has a
fix milder than changing the task.

**1. A real task with a direct fit, built by its source for exactly this use (P3; USE-1, USE-8, USE-5)**

- **Evidence.** Hillel et al. 2018, 2.2: the "primary use case for mode choice models is probabilistic simulation of
  future trips", and the paper itself holds out a later survey year "to emulate the use case of predicting future
  trips". Three agents reached `direct` on their own: the claim auditor (the paper's split, our 23 features, LightGBM
  0.661 against the paper's tuned 0.651), the domain practitioner ("Fit: direct ... none moves the task off my
  decision") and the blind reviewer, who had none of our notes ("a real and classic use ... include").
- **The objection it answers.** The domain practitioner's largest gap is that `drive` merges driver, passenger, taxi,
  van and motorbike. That is the source's own target (paper 2.1.1), the release cannot split it, and the simulator
  draws exactly these four classes. USE-5 asks for the target the actor acts on, and this one is it. The gap belongs
  in the notes, where it already is, not in the verdict.

**2. Honest evaluation: no label crosses the split, and every household is whole (P4; SPLIT-13, LEAK-16..21, SPLIT-24)**

- **Evidence.** Every household is surveyed on one date (17,616 of 17,616; claim and split auditors). Household and
  person overlap is 0 on all six folds. Exact feature copies across the split: 0.0% of 38,566 test rows. The 110
  duplicate rows are shared trips within one household and day, with 0 label conflicts. This is the grouping Hillel et
  al. 2020 recommend for LPMC after showing that trip-wise CV leaks, and the temporal cut gives it by construction.
- **The objection it answers.** The task gamer's best exploit gains 0.031 log loss (0.638 to 0.607, about 5%). It
  rebuilds households and joint trips from the unlabelled test rows. No label is used. Most of the gain is information
  a household-level activity simulator holds before it chooses the mode (household composition, the person's day); only
  the joint-trip link (0.017 to 0.030) is in doubt. This is the "weak transductive leak against the data as published"
  tension (P4, LEAK-30): keep it with a `Potential leak, kept on purpose:` note. A strong leak would make it `No`, and
  this one is not strong: its gain is smaller than the season-to-season spread of the honest score (0.608 to 0.702 by
  quarter, split auditor).
- **Mildest remedy:** one note bullet that names the mechanism, its size (0.017 to 0.035 per split) and that the split
  keeps every group on one side. No change to rows or features.

**3. The late-read level of service is not a leak, and the data shows it (P4; LEAK-10 Must, the "did not change" clause)**

- **Evidence.** LEAK-10 keeps attributes looked up after the outcome "where the data shows they did not change". The
  column auditor shows one tariff and one network for all years: the full-fare single-bus fare 1.50 for all 26,575 such
  trips in every year, fuel cost per km 0.187 / 0.187 / 0.185 / 0.185, the charge 10.5 in every year, mean
  `dur_driving` 0.282 / 0.279 / 0.285 h. None of these columns depends on the chosen mode or carries the trip's date.
  The planner's model reads the same planner output in deployment. Claim, column, split auditors and the task gamer
  ("None seen") agree: no leak.
- **The objection it answers.** The precedent checker notes that sberbank and house_sales carry the label
  `Potential leak, kept on purpose:` for a late read. I concede the form: relabel the note that way with "revisit if
  dated level-of-service data is found". It costs one line and keeps the record searchable. The substance, keeping
  the columns, is what every precedent did.

**4. Six quarters meet every Must; the horizon is measured not to matter (P4; SPLIT-14 Must, SPLIT-15, SPLIT-12 Should)**

- **Evidence.** Six non-overlapping windows, each with its own training side, 52.4% to 93.9% training share, 4,983 to
  7,248 test trips, the newest quarter included, the source's whole test year covered (claim and split auditors). The
  split auditor's staleness test: a model trained 0 to 4 quarters before the test scores 0.6776 / 0.6795 / 0.6801 /
  0.6790 / 0.6782 (LightGBM), within noise. So the window length decides how many windows we get, not how hard the
  test is.
- **Against the source's year (domain practitioner's B, builder's B).** Survey-year windows give two, one at 33.9%:
  they fail SPLIT-14 (Must). Twelve-month windows a quarter apart overlap 9 of 12 months, and SPLIT-15 offers overlap
  only "where the target cannot be reached otherwise". Their scores differ by 0.004 SD against 0.037 for quarters:
  close to one evaluation counted three times. The one thing B buys, the source's horizon, the staleness table shows
  to be worth nothing measurable.
- **Against nine two-month windows (precedent checker's (a), after sberbank D).** I agree it is valid and that the
  sentence "the half-data floor stops more" is true only for quarters: it must be rewritten. But quarters are the better
  window here. Two-month windows put a lone March half-window at the end of every year (Feb-Mar 2014: 2,822 trips;
  Feb-Mar 2015: 2,623), and every March is a fieldwork low (860 / 1,030 / 892 trips), so a third of the nine windows
  would be the survey's thinnest months. Quarters are equal seasons and give six full ones. SPLIT-15's target of nine
  is a Should; fewer is accepted with the reason named, never fewer than 3. This is a weighing call for the curator's
  sign-off (SPLIT-12), and the dataset ships under either answer.
- **Mildest remedy:** rewrite the splits comment: name the quarter as our assumption and give the staleness result as
  the reason the length costs nothing; correct "every season twice" to "Oct-Dec and Jan-Mar twice, Apr-Jun and Jul-Sep
  once, every training side holding every season"; replace "the half-data floor stops more" with "quarters above the
  half floor stop at six". Accept `splits_below_target` and `time_newest_period_short` (every March is low) with the
  sign-off.

**5. Worth benchmarking, scored by the source's deliberate metric (P6; TP-1..10, MET-1, MET-4)**

- **Evidence.** Linear model 0.685 against a dummy at 1.143: it beats the dummy on 100% of windows, by 40% of the
  dummy's loss (task probes). The best single feature reaches only 0.949, so the task is not trivial. Every fold holds
  all four classes, the smallest with 131 rows. `log_loss` is the paper's primary metric, argued over accuracy because
  it "reflects the use case", and the simulator draws from these probabilities (domain practitioner: "Yes ... a proper
  scoring rule on the probabilities I draw from"). This is "one deliberate choice that suits the decision" (MET-4
  tension row), and it also equals the multiclass fallback. No one disputes it.

**6. The dropped columns are right; the blind reviewer's two asks are already met (P4; LEAK-10 ids, LEAK-1)**

- **`household_id`.** Spearman 0.9999993 with the date: an id that encodes the observation date, dropped like sdss_17
  `plate` (LEAK-10 Cases row). The blind reviewer wanted it as group metadata for inner CV. The outer split is honest
  without it (point 2), and tuning inside the training window is the participant's business, not a property of the
  task.
- **`day_of_week`.** The blind reviewer asked whether the date is a feature: it is (`datetime=["travel_date"]`), so the
  weekday is recoverable, and the task gamer used it.
- **`person_n`, `trip_n`.** The codebook calls both ids; the domain practitioner, playing the actor, sees nothing to
  gain and agrees with dropping them (builder's issue 1, option A).

**7. The remaining findings are quality points with a note as their remedy (P7, P5; CLEAN, EV-4)**

- **Congestion charge on 1,028 trips it never applied to** (981 on Saturdays, the rest late or holiday trips). It is
  a costing error in a computed feature, in every survey year (314 / 334 / 333), and not tied to the class (PT is 67%
  of the wrongly charged trips and 74% of all charged trips). Minimal preprocessing fixes only what separates classes
  for non-target reasons, so keep it as published with a note (column auditor's option A). P7 under P3: "a very real
  task carries cleaning imperfections when they are written down".
- **Two wrong sentences.** `fueltype` is "average car" also for 1,537 trips of car-owning households (61.7% of no-car
  trips by PT, not 59%); the ten under-17 licence holders are all 16, the legal age for a provisional licence, so not
  an anomaly. Reword both.
- **Licence of the data file, untested.** The article is CC BY 4.0 and says "the full dataset is available as
  supplementary material" of that article; the authors' lab hosts the file publicly "for research". This is a
  provenance note to keep open (EV-4), not a reason to hold the task, the same status the builder gave it.

**What I concede**

The splits comment's "every season twice" and "the half-data floor stops more" are wrong as written. The
level-of-service note should carry the `Potential leak, kept on purpose:` label. The `fueltype` and under-17 sentences
need rewording. The Saturday charge and the joint-trip context each need a note. All of these are text in
`curation_comments` and `splits_comment`; none changes a row, a feature, the target, the split or the metric.

</details>

<details><summary>Critic</summary>

**Position: ship after changes.** The task is real, its metric is the source's own, and no leak crosses the split. I
do not argue for exclusion. What has to change before it ships: the window layout rests on a false sentence, the
late-read level of service is labelled the wrong way, and the test windows let a method read co-travellers from other
test rows without any note. The rest is wording. Points in rank order (P4 before P5 before P7).

**1. The window count stops at 6 for a reason that is false (P4; SPLIT-15 Should, SPLIT-12 Should)**

- **Problem:** The splits comment says "Six is below the target of nine ... the half-data floor stops more." That is
  true only for quarters. October 2013 to March 2015 is 18 months, and every day in it trains on at least 52.4%.
  Nine two-month windows fit: 2,623 to 5,330 test trips each, train shares 52.4% to 96.8% (precedent checker, counted
  on lpmc.dat).
- **Why the quarter does not bind:** The quarter is not from the use case. The source is silent on a refit cadence
  (splits comment: "assumed"). The source's own horizon is a year, and the domain practitioner says real refits happen
  every few years, never quarterly. The split auditor's staleness table shows the horizon barely matters on this data:
  a model 0 to 4 quarters stale scores 0.6776 to 0.6801 (LightGBM). So the length is a free choice, and SPLIT-15 says
  a free choice aims at the target count (9 here).
- **Precedent:** sberbank, issue 7 (2026-11-19, Andrej, option D). The source's test period was read as a benchmark
  holdout, not a horizon, and the windows were chosen to reach nine. Same facts here: a benchmark-year holdout and no
  stated cadence. The definition departs without naming a fact that sets it apart.
- **Remedy (mildest):** either nine two-month windows,
  `TemporalSplits(window=2, unit="months", n_windows=9, min_train_fraction=0.5)`, or keep the quarters and have the
  curator name the quarter as the cadence, with that reason written in place of "the half-data floor stops more".
  Either way, that sentence goes. I reject option B (12-month windows a quarter apart). Its three windows share 9 of 12
  months and differ by SD 0.004 against 0.037 for the quarters (split auditor). SPLIT-15 allows overlap only where the
  target cannot be reached otherwise, and here it can be.

**2. The late-read level of service is labelled "no leak"; the precedents label it a kept potential leak (P4; LEAK-10 Must)**

- **Problem:** Every `dur_*`, `cost_*`, `pt_interchanges` and `driving_traffic_percent` value was read after the
  trips. The data proves it. The congestion charge is 10.5 GBP on charged trips in 2012 and 2013, but that rate took
  effect in June 2014, so the cost model ran after June 2014 (claim auditor). The full single bus fare is 1.50 on all
  26,575 such trips in every year (column auditor). Each trip gets one later tariff, whatever its year. LEAK-10 puts
  "attributes looked up after the outcome" out "unless the data shows they did not change". Here the data shows the
  opposite: the real charge changed during the period, and the features do not show it.
- **Why it stays:** The values come from a model, do not depend on the chosen mode, and are the same kind of output a
  planner reads. I agree they should be kept. What I dispute is the label.
- **Precedent:** sberbank issue 4 (2026-11-11, Andrej) and house_sales keep late reads under a
  `Potential leak, kept on purpose:` bullet with a condition to revisit. This definition writes "so no leak" instead.
- **Remedy:** reword the note as `Potential leak, kept on purpose:`. Name the mechanism (queried after June 2014, one
  tariff for all years, the 10.5 GBP charge on 2012-13 trips) and the revisit condition ("if dated level-of-service
  data is found"). Add the effect the domain practitioner names: no window tests a response to a price or network
  change. No change to the data.

**3. Test rows reveal co-travellers, and nothing says so (P4; LEAK-9 Should)**

- **Problem:** 32.5% of rows share date, start time and distance with another row. These are household members on
  one trip, and 99.7% of such groups share a mode (task gamer). A participant can rebuild party size, companions' ages
  and household composition from the unlabelled rows of the same test window. That lowers the mean log loss from 0.638
  to 0.607 (gain 0.024 to 0.035 per split, against noise of ±0.0025). A per-trip simulator would not have this
  information unless it schedules joint trips before choosing the mode. The release does not say whether it does.
- **Rule:** LEAK-9 calls this an evaluation-level leak: "a model can read other test rows". The fix goes in the
  protocol or a note, not in the data. A method that learns from the test block is called out, not benchmarked.
- **Remedy (mildest):** add a `Potential leak, kept on purpose:` bullet. It should say that a third of the trips are
  joint household trips that agree on mode, so a method that groups test rows by date, time and distance learns from
  the test block. Give the measured gain. Do not cut to one trip per household-day: that is a task change, and the
  temporal split already keeps every group on one side.

**4. About 1,000 congestion charges break the source's own costing rule (P7; CLEAN, quality)**

- **Problem:** The paper says the charge "is ignored for journeys on weekends, bank holidays and outside hours"
  (Hillel 2018, 2.1.3.2). Yet 981 Saturday trips carry 10.5 GBP (8.6% of Saturday trips; Sundays 0). So do 34 weekday
  trips starting at 22:00 or later and 13 trips between 25 December and 1 January. In total, 1,028 of 8,272 charges
  (12%) are wrong, on 1.3% of the rows, in all three survey years (column and claim auditors). A planner's tool would
  return no charge on a Saturday, so this feature differs from what deployment reads.
- **Severity:** It is not tied to the class (PT is 67% of the wrong charges and 74% of all charges), so it is noise,
  not a leak. Under the minimal-preprocessing rule it does not need a data fix.
- **Remedy:** a note giving the count, the source's rule and the likely weekday bug. Setting these 1,028 charges to 0
  is a clean alternative if the curator wants values that match the tariff. I do not ask for it.

**5. Three statements in the definition are wrong (writing.md)**

- "they cover every season twice" (splits comment): refuted. Oct-Dec and Jan-Mar are tested twice, Apr-Jun and Jul-Sep
  once (split auditor).
- "average car when it owns none (59% of those trips are by public transport)": 1,537 "average car" trips come from
  car-owning households. The share by public transport is 61.7% for no-car trips and 59.2% for all "average car" trips
  (claim and column auditors).
- "Anomaly: 10 trips of travellers under 17 carry a driving licence": all ten are aged 16, the legal age for a UK
  provisional licence (claim auditor).
- **Remedy:** reword all three, together with point 1's sentence. These are text changes only.

**6. The data file's licence is marked pass without evidence (P5 procedure; EV-4)**

- **Problem:** The CC BY 4.0 notice is on the article. The data file's own terms are EPFL's "can be used for research".
  Whether the ICE supplement carries CC BY is unread (ICE returned 403). The builder's checklist marks the licence
  "pass"; the claim auditor holds it untested.
- **Remedy:** change the checklist item to "concern (noted)" and state the open point in the record. No build change,
  and no verdict follows from it (EV-4).

**7. Check that tuning folds keep households whole (P4; SPLIT-13 Should). This is a question, not a finding.**

- **Evidence:** `household_id` is dropped. A random 70/30 split scores 0.626 against 0.667 on the temporal split
  (blind reviewer), and Hillel et al. 2020 show that trip-wise CV on LPMC leaks through return and shared trips. The
  outer split is safe: every household has one date.
- **Open question:** The harness cuts inner validation folds on `split_columns` (definitions.md). If that includes
  `travel_date`, households stay whole in tuning and nothing needs to change. If it does not, tuning will be optimistic.
- **Remedy:** confirm which applies. Only if inner folds are random, record it in `BENCHMARK_CHANGES_TODO.md`. The
  household id must not come back as a feature, because it is a copy of time.

**Points I considered and dropped**

- The merged drive class (driver, passenger, taxi, van, motorbike) is coarser than a highway model needs (domain
  practitioner, USE-5). It is the source's choice, it cannot be undone from the release, and the definition already
  notes it.
- `day_of_week` and `month` were dropped, but `travel_date` is a feature, so the default pipeline recovers both.
- `person_n` and `trip_n` (builder's issue 1): the domain practitioner and I agree on dropping them (no documented
  meaning; the useful part, the previous trip's mode, is not a column).

</details>

<details><summary>Advocate rebuttal</summary>

The critic and I agree on the verdict: ship. We also agree that the task, the metric, the dropped ids and the outer
split are sound. Every change the critic asks for is text, except one window option it offers alongside the
quarters. One question is new, and it settles on a fact. One point is still a weighing call for the curator.

| # | Critic's point | Concede / dispute | What follows |
|---|---|---|---|
| 1 | Window count stops at 6 for a false reason | **Concede the sentence; dispute that nine two-month windows are the better layout** | see below |
| 2 | Level of service labelled "no leak" | **Concede the label; dispute one reading** | relabel as the critic writes |
| 3 | Co-travellers readable from test rows | **Concede, and take the critic's rule** | protocol note under LEAK-9 |
| 4 | 1,028 wrong congestion charges | **Concede** (same remedy as mine) | note, data as published |
| 5 | Three wrong statements | **Concede** | reword all three |
| 6 | Licence marked pass | **Concede** | checklist item to "concern (noted)" |
| 7 | Do tuning folds keep households whole? | **Settled by a fact: yes** | no change |

**1. Window count (SPLIT-15 Should, SPLIT-12 Should)**

I concede that "the half-data floor stops more" is false as written, and that the quarter is our assumption, not the
source's. Nine two-month windows are valid, so the sberbank precedent (issue 7, D) applies. I still recommend the
quarters, for a reason that sets this case apart from sberbank. This is a data fact, not a preference:

- **Every March is a fieldwork low:** 860 / 1,030 / 892 trips, about 28-33 a day against 62-77 in February. Two-month
  windows pair February with that March twice: Feb-Mar 2014 has 2,822 trips and Feb-Mar 2015 has 2,623, the two
  smallest of the nine. Sberbank's months have no such collection artefact.
- **Season shape:** two-month windows split winter across years (Dec-Jan twice), so no window is a whole season.
  Quarters give six equal seasonal units. SPLIT-15 prefers windows of "other seasons" first.
- **What nine would buy:** the staleness table shows the window length does not change how hard the test is
  (0.6776 to 0.6801). More windows cut the variance of a model comparison. Six non-overlapping windows with separate
  training sides already do that.

This stays a weighing call between two valid layouts, and SPLIT-12 gives the curator the sign-off. Whichever the
curator picks, the splits comment must state the reason: either "quarters: equal seasons, March fieldwork low" or
"two months: no cadence known, so the count decides". We agree on rejecting option B (12-month windows).

**2. Late-read level of service (LEAK-10 Must)**

I concede the label `Potential leak, kept on purpose:`, with the mechanism, the 10.5 GBP rate dating the query after
June 2014, and the revisit condition. I also accept the critic's added effect (no window tests a price or network
change) as a sentence.

I dispute one reading. The critic says "the data shows the opposite" of the did-not-change clause. LEAK-10's concern
is a later value that carries the outcome. Here the later read is one tariff for every trip in every year, and it
does not depend on the mode. What the data shows is that the read carries no trip-level information at all: it is
noise against the trip day, not information from after the outcome. That is why we both keep the columns. Only the
label changes.

**3. Co-travellers in the test block (LEAK-9 Should)**

I concede. The critic's rule fits better than mine (LEAK-30, which is about transforms fit over all rows). LEAK-9's
applied rows (spanish_motor_insurance_coverage_level_2022_2024, loan_default_prediction_imperial_college, 2026-11-09
and 11-10, Andrej) set the remedy: a protocol line in the notes and `splits_comment`. Each test row is predicted from
the training rows and its own features only, and a method that groups test rows by date, start time and distance is
called out and not benchmarked. The note gives the measured gain: 0.024 to 0.035 per split against noise of ±0.0025.
No data change. I agree that cutting to one trip per household-day would be a task change and is not needed.

**4-6. Charge, wording, licence**

I concede all three, with the remedies the critic and I both proposed: a note on the 1,028 charges (data kept,
minimal preprocessing, not tied to the class), three rewordings, and the licence item set to "concern (noted)" (EV-4).

**7. Tuning folds**

This is settled by a fact. The harness cuts inner validation folds on `split_columns(container)`, "the group and
time columns" (knowledge-data-foundry `definitions.md`). Here that is `travel_date`, and every household and person
sits on one date (17,616 of 17,616). So inner folds keep households whole, and `BENCHMARK_CHANGES_TODO.md` needs no
entry. We agree that `household_id` stays dropped as a copy of time (LEAK-10).

**Where this leaves us**

Agreed: ship, with text changes only. Those changes are the splits-comment sentences, the `Potential leak` label on
the level of service, a LEAK-9 protocol note, the charge note, three rewordings and the licence status.

For the curator: quarters (six windows, equal seasons, kept clear of the March fieldwork lows) or two-month windows
(nine, the sberbank reasoning). The dataset ships under either.

</details>

<details><summary>Critic rebuttal</summary>

We agree on more than we disagree. Both of us say ship, with no change to a row, a feature, the target or the metric.
We also agree on the five text fixes and the three new notes (late-read level of service, joint trips, congestion
charge). One point stays open: the window layout. It is a weighing call for the curator.

| Advocate's point | My answer |
|---|---|
| 1. Real task, direct fit; the merged `drive` class is the source's | **Concede.** I had already dropped the drive merge. |
| 2. No label crosses the split; the joint-trip exploit gets a note | **Concede the remedy, dispute the rule.** See (b). |
| 3. The late-read level of service: keep it, and relabel it `Potential leak, kept on purpose:` | **Concede the outcome.** I dispute one part of the reasoning. See (c). |
| 4. Six quarters rather than nine two-month windows | **Dispute.** The reason given rests on a miscount. See (a). |
| 5. Worth benchmarking; `log_loss` is the source's metric | **Concede.** I never disputed it. |
| 6. Dropped columns are right; inner CV is the participant's business | **Concede** the drops and `day_of_week`. **Partly dispute** inner CV. See (d). |
| 7. Charge errors, wording and licence each need only a note | **Concede.** That was my remedy for points 4 to 6. |

**(a) Window layout (SPLIT-15 Should, SPLIT-12 Should): disputed**

- The advocate says "a third of the nine windows would be the survey's thinnest months". That is wrong. The nine
  two-month windows include two Feb-Mar windows (Feb-Mar 2014 with 2,822 trips and Feb-Mar 2015 with 2,623), not
  three (precedent checker's list). The quarters hold the same Marches, inside Jan-Mar 2014 and Jan-Mar 2015. Both
  layouts put March in the newest window.
- Thin is not too small. The smallest two-month window has 2,623 trips, about 80 times SPLIT-14's floor of 33 scored
  units. The smallest class in a quarterly fold already has 131 rows. No rule penalises a seasonal low that every year
  repeats. The quarters also contain it.
- A fair part of the advocate's case, which I concede: the newest window is the deployment period (SPLIT-15, Must).
  Under two-month windows it would be the smallest, 2,623 trips against 4,983, so its score is noisier. That is a real
  cost on the other side of the scale.
- What still holds: SPLIT-15 says a free choice of length aims at the target. Fewer windows need a reason. The quarter
  is our assumption, and the staleness table shows the length costs nothing measurable. The advocate's own remedy
  sentence, "quarters above the half floor stop at six", names the choice, not a reason for it. sberbank (2026-11-19,
  Andrej) went to nine on matching facts.
- **Settles it:** the curator's sign-off under SPLIT-12. Either name the quarter as the cadence (6 windows, with that
  reason written down), or take nine two-month windows, which follows sberbank. The dataset ships either way. Each
  side's best evidence is in this table:

  | | Quarters (6) | Two-month (9) |
  |---|---|---|
  | Windows against the target of 9 | 6 | 9 |
  | Newest window, trips | 4,983 | 2,623 |
  | Smallest window, trips | 4,983 | 2,623 |
  | Precedent | none on these facts | sberbank D |

**(b) Joint trips: the remedy is agreed, the rule is not**

LEAK-30 covers a source's transform over all rows, which is not this case. Here, a participant's method reads other
test rows: party size and companions' ages, taken from the test window. LEAK-9 names exactly that ("a model can read
other test rows") and says such a method is called out, not benchmarked. The note should therefore cite LEAK-9 and
carry its protocol line, not only the LEAK-30 label.

The advocate says household composition is something a simulator holds. That covers exploit 3, at most. The largest
part of the gain (0.017 to 0.030) comes from the joint-trip link, which the advocate also calls "in doubt". The domain
practitioner's model is trip-based, not tour-based. The size the note states should be the full 0.024 to 0.035 per
split.

**(c) Late-read level of service: agreed outcome, one part of the reasoning disputed**

The advocate reads LEAK-10's "the data shows they did not change" as met, because the values are constant across
years. Constant values show that one tariff was applied to every year. They do not show that the tariff stayed the
same. The charge was 9 GBP before June 2014, yet 2012-13 trips carry 10.5 GBP (claim auditor). So the clause is not
met. The column stays on the other ground both of us accept: it is a model output, independent of the chosen mode,
and the same kind of output a planner reads. The note should say this rather than "the data shows it did not change".

**(d) Inner CV**

I concede that the outer split is honest and that `household_id` must not return as a feature. Inner folds, though,
are cut by the harness on `split_columns` (definitions.md, "What the benchmark harness does with a definition"), not
by the participant. This remains a question to confirm, not a finding. It changes nothing in the definition if
`travel_date` is a split column there, as it should be.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

No computation of my own (reason under "Facts").

**Recommendation: ship after changes.** One issue for the curator (issue 4, reopened); everything else is text.

**Facts**

The two sides agree on every number. Three reports reproduced the recorded model numbers (devil's advocate,
claim auditor, domain practitioner): shipped 0.612-0.613 against the record's 0.609; without the party columns
0.645-0.646 against 0.642; without the 12 level-of-service columns 0.714 against 0.713, worse on 9 of 9 windows.

One fact is read two ways: does the exact-minute party key select pairs that share a vehicle?
- Devil's advocate: 99.5% of member pairs share a mode, against 97.2% in Hillel 2020 with true origins and destinations.
- Advocate: a stricter key keeps tighter pairs.

Both readings fit the same numbers. The file has no origins or destinations, so no run here can tell them apart, and
the issue does not turn on it. The question is whether the actor holds the party, and the claim auditor puts that
correctly as "a judgement no test settles". So I ran no experiment.

**Past decisions**

| Decision | Ruling | Basis |
|---|---|---|
| Issue 3 D: journey-planner columns kept under the late-read rule's service-output clause | **stands** | Tried: dropping them (0.714, worse on 9 of 9 by 0.056-0.086), the tariff re-price (a constant shift within each period; bus 1.50 and charge 10.5 in every year), and a mode-dependent query input (none). The clause wording is a rule matter for the main session (below), not a dataset issue. |
| Issue 4 E: party key built, four party columns on every trip, protocol line kept | **reopen** | A weighing call; see issue 1 below. |
| Issue H B: nine two-month windows, no gap | **stands** | Tried: floor (52.4-96.8% training; the next window would train on 46.4%), count 9 of 9, staleness (0.6817-0.6830, no lag trend), quarters and the source's year (two windows only). The day-cluster finding supports the temporal split. |
| Issue 2 A: ship with the licence note | **stands** | Nothing new. Hillel 2020 repeats "supplementary material", and the blind reviewer's concern is the same open supplement. EV-4. |
| Metric `log_loss`, per trip | **stands** | It is the source's primary metric (Hillel 2.2). All 4 classes are in every window (cycle min 75). Per-party scores of 0.631/0.657 change no ranking argument. MET-1, MET-16. |
| Rows: all 81,086 trips (110 duplicate shared-trip rows; congestion-charge errors as published) | **stands** | The duplicates sit inside parties on one date and never cross a window. The charge errors (1,030, a lower bound) are not tied to the class. CLEAN-5. |
| Ids dropped, `household_id` treated as a copy of the date | **stands** | Spearman 0.9999994; one date per household. |
| Target: four classes (`drive` includes passenger and taxi) | **stands** | The source's target; no finer code in the file. USE-5. |
| Accepted warning `time_newest_period_short` | **stands** | March is a fieldwork low (860 / 1,030 / 892), which carries the acceptance. The second half of the stated reason is refuted (text fix). |
| `fit = direct` | **stands; `fit_reason` needs new text** | Direct for "later days under one network and tariff" (domain practitioner). The text overstates price scenarios and calls the party the source's (text fixes). |

**Overlooked problems and new findings**

| Finding | From | Ruling |
|---|---|---|
| The residual test-row channel after E is 0.002 rebuilt and up to 0.006 with true households (0.015 in one window), not the stated 0.0008 | devil's advocate, task gamer | Change now, no decision needed: text in the protocol line. No label crosses. |
| The channel is labelled `Potential leak, kept on purpose (LEAK-9)`; on slf_avalanche_danger_level the same kind of channel became a protocol line | precedent checker | Change now (text). Both sides accept the slf form. |
| The use case promises price and network responses. Doubling fuel cost moves the drive share by +0.07 pp, with the wrong sign on 6 of 9 windows; fuel cost has Spearman 0.976 with distance | domain practitioner | Change now (text): the score covers later days under one network and tariff. |
| The raw `travel_date` as a day count costs 0.030 (0.642 vs 0.612, worse on 9 of 9) | split auditor, task gamer, domain practitioner | Change now (text, option B). Shipping month and weekday instead of the date is a task change that nobody recommends: not raised. |
| A hidden day/area cluster: a household-grouped split is optimistic by about 0.06 (0.558 vs 0.618), and a SPLIT-32 contemporaneous test must group by day | split auditor | Change now (text in `splits_comment`). It confirms the split. |
| Default-filled ages and fares: 281 persons (about 670 trips, 0.8%) with full rail fare and free buses cluster at ages 18, 35 and 52 | column auditor | Change now: **A, keep with a note**. B (age missing) is not an issue. CLEAN-10 converts a proxy "when the encoding can be inferred". Here the source names no default, and which of age, fare type and bus scale was filled cannot be told from the file. The trips' mode shares match their neighbours' (no class link), and B would also blank real ages. Both sides chose A. |
| Ages start at 5, so `party_under_16` never counts a child under 5 | devil's advocate | Change now (text). |
| Household composition as declared features (+0.0057 on A) | devil's advocate (E') | Not raised. Nobody recommends it, and it would be a new task change with its own item. Issue 1's "Not offered" line explains why. |
| The blind reviewer's `day_of_week` and keeping `household_id` | blind reviewer | Not an issue. The weekday follows from the shipped date. The split keeps households whole without a group column. |

**Task gamer's exploits**

| # | Exploit | Gain over the tuned model | Rule | Note / warning | New or known |
|---|---|---|---|---|---|
| 1 | Person-day chain rebuilt from profile and date (98% purity) | 0.0018 (later-trip part 0.000) | LEAK-9 (test-row context) | co-traveller protocol bullet | Known, but the size differs from the note's 0.0008, so it counts: covered by the protocol-line text fix |
| 2 | Row position | -0.012 (hurts) | LEAK-24 row order | none | Not an issue |
| 3 | Format features | -0.0008 | none | none | Not an issue |
| 4 | Smoothing across one traveller's trips | worse | LEAK-9 | protocol bullet | Not an issue |
| 5 | Exact copies in training | 0 rows | duplicates | duplicate note | Not an issue |
| - | Lookup in the public source recovers the ids | not ranked | public-source lookup (protocol) | general protocol | Known; holds for every public dataset |
| - | Train-vs-test AUC 0.67-0.71 | - | drift | none | Not a leak |

**Issues for the writer**

**Issue 1: Keep the four party columns, which assume a simulation that knows who travels together, or return to the source's per-trip task?**

- **Problem (lead fact).** On 12-01 the record named the deciding condition: "If the party is held at the prediction
  point, E's columns are ordinary inputs; if not, they are the outcome's company and stay out (A)". The 12-09 decision
  took the party "as known when the mode is chosen" with no source. The definition's `use_case` and `fit_reason` still
  describe the source's per-trip simulation (Hillel 2018), which does not hold the party.
- **Evidence.**
  - The columns are 0.033 of the 0.10 the task measures beyond class shares and the source's features (recorded
    0.642 -> 0.609; second round 0.646 -> 0.613, 9 of 9 windows), about half of what the 12 level-of-service columns
    add (0.069).
  - 40% of that gain is on solo trips: the column says that no household member left at the same minute for the same
    distance. 56-59% of the gain within parties is on `drive` trips.
  - 99.4% of parties share one mode. Member pairs share a mode in 99.5% of cases here, against 97.2% of shared trips
    in Hillel 2020 with true origins and destinations. The key catches 32.4% of trips against Hillel's 37.7%. Whether
    the exact-minute key selects pairs in one vehicle or only tighter pairs cannot be told from the file.
  - Three reviewers who did not see our notes raise the condition. The blind reviewer says "document or drop". The
    domain practitioner holds the party "only if my model generates joint tours before mode choice; activity-based
    models do, trip-based ones do not". The first-round task gamer said "No for a per-trip simulator".
  - Against A: the party context read from the test rows comes back as a 0.023-0.028 channel left to the protocol
    line, against 0.001 now. With E, the shipped task beats the paper's tuned GBDT on the source's split (0.632 vs
    0.651).
- **Options.**

  | Option | What | For | Against |
  |---|---|---|---|
  | A | Protocol line only, as before 12-09: drop the four party columns | The source's per-trip task; nothing assumed about the party (actor test, USE prediction point) | The 0.023-0.028 test-row channel is closed only by the protocol; 0.033 of honest signal lost |
  | E (implemented) | Keep the four columns. `use_case` names the actor that holds the party (an activity-based simulation whose joint-travel step fixes the party before mode choice). `fit_reason` and the party note say the party is our addition, and that 40% of the gain is on solo trips | Every trip and profile kept; the channel closed in the data (LEAK-9 ranks that above a protocol line); same form as kepler_dr24_tce_vetting (12-09); joint-tour steps that precede tour mode choice are real practice | The source does not support it; the key may in part mark a shared vehicle, which is the decision itself |

  Not offered: E' (also adding household composition, +0.0057). It is a further task change that nobody recommends,
  and the curator can open it as its own item.
- **Recommendation: E, with the actor named in `use_case`.** The actor test asks whether some real actor holds the
  input. Activity-based models (TfL's strategic model is tour-based) fix joint travel before tour mode choice, so such
  an actor exists. What failed was the text, which still names the per-trip simulator. A is a reasonable alternative
  for a curator who holds the benchmark to the source's per-trip actor.
- **Numbers (recorded vs second round).** Gain 0.033 vs 0.033 (0.021-0.043, 9 of 9). Parties 11,436 / 26,348 trips
  both rounds. One mode in "99.7%" vs 99.4%. Residual channel 0.0008 vs 0.002-0.006. A's channel 0.024-0.028 vs 0.023.
- **Reflection.** A condition the record named as deciding was then assumed, not tested. The solo-trip share and the
  key's selection were not measured. When E changed the inputs, the `use_case`/`fit_reason` text was not revisited,
  so the definition kept describing an actor that does not hold the party.
- **Rules.** USE prediction point (time-column actor test), LEAK-42 (Must: rebuilt key), LEAK-9 (Should).

No other issue. Issue 3 D, H, 2, the metric and the rows stand. The default-ages question is a note (A).

**Cross-dataset item for the main session (not a dataset issue)**

LEAK-10, service-output clause, test (1). Reword it from "every input of the query is a feature of the row or a
constant of the service" to "every input of the query was known at the prediction point (a feature of the row, a
field the source holds but does not release, named with the source's statement, or a constant of the service), and
none was recorded after it". That is the wording of the 12-01 draft and the 12-09 decision. As committed, the
clause's own Cases row fails it: origin and destination are not shipped. The definition's note then cites the new
wording.

**Text fixes (no decision)**

1. Co-traveller bullet: rewrite it as a protocol line, as on slf_avalanche_danger_level, and drop the
   `Potential leak, kept on purpose (LEAK-9)` label. New numbers, also in `splits_comment` and the Review outcome:
   "party context 0.001; household and person-day context rebuilt from the test rows 0.002, up to 0.006 with true
   households (0.015 in one window); smoothing within a party 0.0008".
2. `use_case` / `fit_reason`: the score covers later days under one network and tariff. A price or network scenario is
   untested (fuel cost is a rescaled distance; wrong-sign response on 6 of 9 windows). The party is our addition and
   assumption, not the source's (wording depends on issue 1).
3. `splits_comment`, date sentence: every test date lies after the training range; the date as a day count costs
   0.030 (0.642 vs 0.612, worse on 9 of 9); the record's model numbers use the month.
4. `splits_comment`, day-cluster sentence: a household-grouped random split is optimistic by about 0.06 (0.558 vs
   0.618), from a day/area cluster (SPLIT-29); a contemporaneous SPLIT-32 test must group by day.
5. Default ages note: 281 persons (about 670 trips) with full rail fare and free buses cluster at 18, 35 and 52,
   likely the source's defaults (Hillel 2018, section 4, step (c)). They are kept as published, have no class link,
   and `party_youngest_age` inherits them.
6. Ages start at 5 (diaries only over 5), so `party_under_16` never counts a child under 5.
7. "99.7% of such groups share one mode" -> 99.4% of parties.
8. Congestion-charge breaks 1,028 -> at least 1,030 (15 Christmas-week trips). Optional: name 16 June 2014 and the
   6,102 earlier charged trips.
9. Bus count 26,575 -> 27,754 (single full-fare bus trips, all 1.50), with its definition, or drop the count.
10. "about 2016-17" -> "the paper does not date the queries (submitted October 2017)".
11. Accepted warning `time_newest_period_short`: drop "March 2015's shares lie between those of 2013 and 2014"; the
    fieldwork low carries it.
12. `fueltype`: set per person; differs within 614 households, contrary to the paper's household rule.
13. Decoding bullet: `public transport` merges bus, rail, Underground and tram.

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Model: LightGBM 300 trees, learning rate 0.05, month in place of
the date (the record's recipe), the nine shipped two-month windows (test starts 2013-10 ... 2015-02, training on
every earlier day), features rebuilt exactly as `_clean` does. Bagged-seed noise of the shipped model: per-window SD
0.0012.

**Reproduction of the recorded numbers**

| Quantity | Record | Mine | Verdict |
|---|---|---|---|
| A, 23 features (before 12-09) | 0.642 (0.590-0.706) | 0.6455 (0.600-0.707) | reproduces (recipe detail) |
| C, no level of service, 11 features | 0.713, worse by 0.059-0.088 on 9/9 | 0.7144, worse by 0.056-0.086 on 9/9 | reproduces |
| E, 27 features (shipped) | 0.609 (0.554-0.677), better than A by 0.020-0.041 on 9/9 | 0.6129 (0.559-0.680), better by 0.021-0.043 on 9/9 | reproduces |
| A + party size only | 0.618 | 0.6242 | reproduces (gap to A the same) |
| party size + youngest read from test rows, gain on A | 0.024-0.028 | 0.0231 (0.010-0.032) | reproduces |
| smoothing within party, gain on A / on E | 0.0075 / 0.0008 | 0.0075 / 0.0008 (9/9) | exact |
| scored once per party, A / E | 0.653 / 0.628 | 0.6567 / 0.6314 | reproduces |
| class shares | 1.140 | 1.1398 | exact |
| parties / trips / share | 11,436 / 26,348 / 32.5% | 11,436 / 26,348 / 32.49% | exact |
| parties with one person twice | 0 | 0 | exact |
| parties sharing one mode | "99.7% of such groups" | 99.4% of parties (99.5% of member pairs) | wording slip (the 12-01 answer's "differs in 0.6%" is right) |
| source split (years 1-2 -> 3) | 0.661 (first panel, early stopping) | A 0.6645; E 0.6324; C 0.7339; paper's tuned GBDT 0.651 | consistent |

**Part 1: overlooked problems**

**1. The protocol line's residual channel is larger than the record states (confirmed, quality / evaluation leak)**

- **Evidence.** After E the record says reading the other test rows "gains 0.001" and only "0.0008 log loss" is
  left to the protocol line (definition, `splits_comment` and the co-traveller note). That was measured for the
  party context only. The household and person-day channels the first task gamer found (exploits 3 and 4: 0.018 and
  0.005 before E) were never re-measured after E. With the household and person-day context computed from the test
  rows (oracle grouping by the true household, an upper bound for a reader who rebuilds households from date, profile
  and distance, as the task gamer did for 24,232 households):

  | On top of E (0.6129) | Gain, mean | Range over 9 windows | Windows better |
  |---|---|---|---|
  | smoothing within party (recorded) | 0.0008 | 0.0005-0.0011 | 9 |
  | household context (size, persons, ages, children, licences, longest trip) | 0.0050 | -0.0006 to 0.0150 | 8 |
  | person-day context (trips that day, order, first/last start, longest) | 0.0023 | -0.0089 to 0.0131 | 5 |
  | household + person-day | 0.0063 | -0.0021 to 0.0165 | 7 |

  Seed noise per window 0.0012, so the household channel is real: 4 to 8 times the 0.0008 the notes cite.
- **Effect.** No label crosses; an honest method is unaffected. The notes understate what a test-row reader gains,
  so a reviewer of submissions has the wrong threshold.
- **Options.** (a) Correct the numbers in both notes ("party context 0.001; household and person-day context
  rebuilt from the test rows up to 0.006, 0.015 in one window; smoothing 0.0008"); no data change. Pro: true, cheap.
  Con: none. (b) Also add household composition as declared features (below, problem 2). (c) Leave as is. Con: a
  false number in a shipped note.
- **Recommendation:** (a).
- **Reflection:** evidence missing: the re-measure after E covered only the channel E was built to close; the
  earlier exploits 3-4 were dropped from view.

**2. The party assumption has no source and carries a third of what the task now measures beyond the source (weighing, validity-adjacent)**

- **Evidence.**
  - The party columns add 0.033 log loss; without the level of service they add 0.034 (C' 0.6805 vs C 0.7144),
    half of what the 12 level-of-service columns (the inputs the use case exists for) add (0.069).
  - 40% of the party gain sits on **solo** trips (`party_travellers = 1`: a trip with no household member at the same
    time and distance), mostly by moving PT and cycle trips away from drive; 59% of the gain on adult-only parties and
    56% on parties with a child come from **drive** trips. So the columns mainly tell "travelling with a household
    member, therefore in the car" and "travelling alone, therefore less likely the car".
  - The key is enriched for shared-vehicle travel: Hillel et al. 2020, with the true origins and destinations, find
    37.7% of the 2012-14 trips shared and 97.2% of them same-mode; our key finds 32.4% of the same trips and 99.5%
    same-mode pairs. Pairs of household members on the same date and distance whose start times differ by 1-15
    minutes are 74% drive-drive and 94-96% same-mode; at 0 minutes 99.5%. Exact start-time equality marks, in part,
    "left together in one vehicle".
  - The source's simulation predicts one trip at a time (Hillel 2018); its Assessment, the task gamer (first round:
    "No for a per-trip simulator") and the 12-01 answer all say the source does not state that the party is known.
    TfL's own strategic model (MoTiON, RAND Europe, RR-A1217) is a tour-based mode-destination model; I could not
    confirm that it fixes joint household travel before mode choice (one web search, nothing found).
  - With the party columns, E beats the paper's tuned GBDT on the source's own split (0.632 vs 0.651), so the shipped
    task is no longer the one the source scored; `fit = direct` and the fit_reason ("the source built the data for
    this simulation") describe the source's task, not ours.
- **Effect.** If the planner's simulation does not hold the party, a third of the measured signal beyond the source
  is information the deployed model lacks, and the "direct" fit overstates the match.
- **Options.**
  - (a) Keep E (as decided) and say it: the fit_reason names the party as our addition and an assumption the source
    does not make, with the 40% solo-trip share. Pro: keeps every trip and the 0.033. Con: the assumption stays unverified.
  - (b) Keep E and add household composition (persons, children, licence holders, ages, `hh_*` above: +0.0057 on A
    alone), which a synthetic population certainly holds, so the "known" side is consistent. Pro: closes most of
    problem 1 in the data. Con: a further task change, needs its own decision.
  - (c) Revert to A (protocol line only). Pro: the source's per-trip task, nothing assumed. Con: the 0.023 test-row
    channel returns under the protocol line.
- **Recommendation:** (a) now; (b) as a separate decision item if the curator holds the party as known, because the
  household is more clearly known than the party.
- **Reflection:** a question nobody tested: "is the party known at the prediction point" was stated as the deciding
  condition (record, 12-01) and then taken as given ("taken as known") without a source or a test; the actor test
  (does the planner's simulation hold it?) was not run.

**3. The new late-read clause's first test fails on its own Cases row as worded (rule wording)**

- **Evidence.** The clause's test (1): "every input of the query is a feature of the row or a constant of the
  service". The queries used each trip's origin and destination (Hillel 2018, 2.1.4), which are **not** in the file
  ("the spatial data is omitted from the publicly available version of the data for privacy reasons", Hillel et al.
  2020, footnote 5). The definition paraphrases test (1) as "known before the trip", which the clause does not say.
  The clause ends "one that cannot be checked puts the value back under the clauses above": the origins and
  destinations can be checked only through the paper's text.
- **Effect.** None on the data; a later case could read the clause strictly and reach the opposite verdict on a
  look-up from unreleased inputs, or loosely and keep a value from inputs it cannot see.
- **Options.** (a) Amend test (1) to "every input of the query was known at the prediction point: a feature of the
  row, a field the source holds but did not release (named in the note, with the source's statement), or a constant
  of the service". (b) Leave it; the definition's paraphrase governs. Con: rule and case disagree.
- **Recommendation:** (a), a guideline edit.
- **Reflection:** the rule was drafted from the case and not checked back against it.

**4. Small text facts (quality)**

- "99.7% of such groups share one mode" (definition, co-traveller note): 99.4% of parties (99.5% of pairs). Fix to
  99.4% of parties.
- The first round's decision C says "trips by every traveller aged 0+"; ages run 5-99 (LTDS diaries only for members over 5,
  Hillel 2018, 2.1.1). So `party_under_16` never counts a child under 5 and `party_youngest_age` is never below 5: a
  parent with a toddler is "alone". One sentence in the party note.

**Looked at and found sound**

- `faretype`, `bus_scale`, `driving_license`, `age`, `female`: constant over every person's trips (0 of 31,954 vary),
  so no trip-level fare type set from the trip as made.
- `fueltype` varies within 614 households but never within a person (0 of 1,954): the person's vehicle, not the trip's;
  "differs from the household's usual" is 30-39% in every mode. Not mode-linked (it does contradict the paper's
  "lowest-cost fuel of the household"; harmless).
- Zero patterns of the PT and charge columns by mode follow geography (walk trips are short), not the chosen mode.
- Party columns computed within the party only (LEAK-29 holds); no party crosses a window.
- Source split and metric: log loss is the source's primary metric; our models land near the paper's 0.651.

**Part 2: decisions on trial**

| Decision | Who, when | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| Issue 4 E: party key built, four party columns on every trip, protocol line kept | Andrej, 2026-12-09 | the party is not known to the per-trip simulation; company and mode one decision; residual channel larger than stated | decomposition by party type; Hillel 2020 shared-trip rates; near-pair start times; oracle household/person-day exploit on E | gain 0.033 (rec. 0.033); residual 0.0008 (rec.) vs 0.0063 household+person-day (mine); 40% of the gain on solo trips | **weakened** | LEAK-9 (evaluation leak, protocol), LEAK-42 (rebuilt key), USE (prediction point) |
| Issue 3 D: keep the journey-planner columns under the new late-read clause | Andrej, 2026-12-09 | the strict reading (drop), or the tariff re-price (B) | dropped them; read the clause against the case | 0.713 / 0.059-0.088 vs 0.7144 / 0.056-0.086, 9/9 | **stands** (data); clause wording defect (problem 3) | late-read rule, fourth clause |
| Issue H B: nine two-month windows, no gap | Andrej, 2026-11-30 | quarters (A) or the source's year (C) | re-read the staleness table and window sizes | staleness 0.6776-0.6801 mean; per-quarter lag differences ±0.012 (single fits) | **stands** | splits rules on count and horizon, sberbank precedent |
| Issue 2 A: ship with the licence note | Andrej, 2026-11-30 | ask first (B) | Hillel 2020 repeats "available as supplementary material"; nothing new | - | **stands** (a licence decides no verdict) | EV-4 |
| All 81,086 trips kept (110 duplicate rows, distinct shared trips) | builder / first panel | dedupe | duplicates sit inside parties, one date, never across the split | 110 rows, 0 label conflicts | stands | duplicates rules |
| Ids dropped (`household_id` as copy of time) | first panel | keep the household as a group column | one date per household; inner hold-out by time keeps households whole | 0 households on 2 dates | stands | group id never a feature |
| Target: four classes, drive merges passenger/taxi/van | source | split driver/passenger | source's target; Hillel 2020 notes the merge raises same-mode shares | - | stands (it is why parties share one mode) | USE-5 |
| Metric `log_loss`, per trip | Andrej, 2026-12-09 | per party | per-party 0.631 vs 0.613; planner counts passenger trips | - | stands | MET-1 |
| Accepted warning `time_newest_period_short` | Andrej, 2026-11-30 | - | March counts 860/1,030/892 | as recorded | stands | - |
| Congestion-charge errors kept as published | first panel | repair | not class-linked (first panel) | not re-run | stands | CLEAN-5 |
| `fit = direct` | builder | partial: the party is our addition | source split: E 0.632 beats the paper's tuned 0.651 | - | **weakened** (with issue 4; text only) | USE-8 |

**Issue 4 E (weakened)**

- **Case.** The decision rests on "the party is known when the mode is chosen". Nothing tested it. The data show
  that the key picks up shared-vehicle travel more than shared trips in general (99.5% same-mode against Hillel's
  97.2% with true locations; 74% of near-miss pairs are drive-drive), that 40% of the gain is on solo trips, and that
  most of the rest is drive trips in company. That is the "company and mode can be one decision" con the record named
  and left untested. The residual test-row channel after E is 0.005-0.006 (oracle), not 0.0008.
- **Options.** (A) protocol line only, as before: the source's task, 0.023 channel left to the protocol. (E) as
  shipped, with the text fixes of problems 1-2. (E + household) as problem 2 (b). (D) merged rows: closes the channel,
  loses 18.4% of rows and the members' profiles; not better.
- **Recommendation.** Keep E, with the residual numbers corrected and the fit_reason naming the party as our
  assumption; offer E + household as a separate item. A curator who reads the actor test strictly (the planner's
  per-trip simulation does not hold the party) could reasonably choose A.
- **Reflection.** A question nobody tested (the deciding condition was named, then assumed) and evidence missing (the
  residual was measured for one of three channels).

**fit = direct (weakened, text only)**

- With E the shipped task holds information the source's simulation does not use; it beats the paper on its own
  split by 0.02. The fit_reason should say the party is our addition. Reflection: a weighing nobody revisited after E
  changed the task.

**Issue 3 D (stands, with problem 3)**

- Tried: the strict reading (drop: 0.069 worse on 9 of 9, reproduced), the tariff re-price (option B: the charge and
  bus fare are near-constant shifts, as the record says; not worth running), a mode-dependent input to the query (none:
  the query takes origin, destination, weekday and the diary's start time; fare type and fuel type are per person,
  not per trip). The only weak spot is the clause's wording.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

No computation of my own: every number below is a panel member's, and the
recorded model numbers were reproduced independently by three of them (devil's advocate, claim auditor, domain
practitioner: 0.612-0.613 shipped, 0.645-0.646 without party columns, 0.714 without level of service).

Position: **ship as decided; every past decision stands; the weak spots are text, and I concede them.**

**1. Issue 3 D (journey-planner columns kept) stands on reproduced data and on the field's own practice**

- Dropping the 12 columns: 0.714, worse on 9 of 9 windows by 0.056-0.086 (devil's advocate, claim auditor; recorded
  0.713, 0.059-0.088). Tariff facts reproduce: 10.5 on all 8,272 charges, bus 1.50 in every year (claim auditor,
  precedent checker: a repair would rescale a constant within each period, so option B buys nothing).
- The domain practitioner (a TfL demand modeller, unanchored) says the late-read skims "mirror my use rather than
  distorting it": a simulation reads skims of the scenario network, not of the trip's day. Zero patterns of the
  PT and charge columns follow geography, not the mode (devil's advocate); no class-dependent fill (claim auditor).
- Precedent checker: done the right way, as an amendment of a Must, not an exception; no earlier LEAK-10 fix or drop
  rests on a service output from fixed inputs, so nothing reopens.
- Concede: test (1) of the committed clause says "a feature of the row", and origin/destination are not shipped
  (devil's advocate 3, precedent checker CQ1). The 12-01 draft and the 12-09 decision said "known at the prediction
  point"; the committed text is narrower than what was decided. Mildest remedy: reword test (1) (guideline text);
  the decision itself does not change.
- Rule: LEAK-10 (Must, service-output clause); principles "Exceptions and amendments".

**2. Issue 4 E (party columns) stands: the key is exact, the columns stay inside one party, and it follows kepler**

- Every recorded fact reproduces exactly: 11,436 parties / 26,348 trips (32.5%), no person twice, no party across a
  window; 0.613 vs 0.646 on 9 of 9 (gain 0.021-0.043); test-row channel 0.023 before, smoothing 0.0075 -> 0.0008
  after (devil's advocate, claim auditor). Columns are computed within the party only (LEAK-29 holds), the key is
  dropped (LEAK-33).
- LEAK-42 asks how certain the rebuilt key is: 99.4% one mode, 0 persons twice, 40 of 11,436 parties move with float
  durations (claim auditor). That is a near-certain key.
- Same curator, same day, same form: kepler_dr24_tce_vetting ships the group's context computed in `_clean`
  (precedent checker: "Consistent with kepler").
- Prediction point: the domain practitioner holds the party "if my model generates joint tours before mode choice
  (activity-based models do...); acceptable, and the record states the assumption". The devil's advocate's "key is
  enriched for shared-vehicle travel" (99.5% vs Hillel's 97.2% same-mode) is what a joint tour carries: the tour's
  mode is shared. The 40% of gain on solo trips is the same fact from the other side (knowing one travels alone is
  part of knowing the party), not a second assumption.
- The alternative A returns a 0.023 test-row channel to a protocol line; D loses 18.4% of rows and scores worse
  (0.626). E is the option that closes the channel in the data, which the leak rules rank above a protocol line.
- Concede (text): `fit_reason` should say plainly that the party is our addition and an assumption the source does
  not make (it already says "taken as known"; add "the source's per-trip simulation does not state it").
  Rule: LEAK-42 (Must), LEAK-9 (Should), USE prediction point (time-column actor test).

**3. The residual channel is understated in the note: concede the numbers, not the decision**

- Devil's advocate: household context rebuilt from test rows (oracle) gains 0.005 (8 of 9), household + person-day
  0.006 on E, against the 0.0008 the note names. The task gamer, rebuilding persons and households without oracle
  keys, finds 0.0018-0.0019 over its tuned model, and the earlier-trips-only part (which a deployed model has)
  already gives it.
- Either way no label crosses, and the protocol line forbids every reading of other test rows already. Mildest
  remedy: correct both notes ("party context 0.001; household and person-day context from the test rows up to 0.006,
  0.015 in one window"). Option b (add household composition as features) is a new task change and needs its own
  item, not a condition for shipping.
- On the label (precedent checker CQ2: protocol line vs `Potential leak` as on slf_avalanche): either form forbids
  the same thing; I accept the newer form for this dataset as a text change. Rule: LEAK-9 (Should).

**4. Issue H (nine two-month windows) stands, and the split auditor's day cluster confirms the temporal split**

- Every window trains on 52.4%-96.8%; the next candidate (Aug-Sep 2013) would train on 46.4%, so the nine are every
  window the floor admits; 9 of 9 target count; 0 households or persons on both sides; PSI <= 0.044; staleness has no
  trend (lag 0 vs 4: -0.009 to +0.014; claim auditor 0.6817-0.6830) (split auditor, claim auditor).
- New support: a household-grouped random split is optimistic by about 0.06 (0.558 vs day-grouped 0.618); a temporal
  split holds whole days out (split auditor). Precedent: sberbank issue 7 (precedent checker: consistent).
- Rule: SPLIT-14 (floor), SPLIT-15 (count), SPLIT-13, SPLIT-29.

**5. `travel_date` as a feature is not a defect of the decision**

- The split auditor measures 0.030 lost when the date is a day count; the domain practitioner notes the definition
  declares a `datetime` and leaves the encoding to the harness; the task gamer calls it "a modelling choice, not a
  task flaw". The planner knows the day it simulates (USE-3, split auditor). Mildest remedy: the split auditor's
  option B, a sentence in the splits comment that every test date lies after the training range. Removing the date
  (option C) is a task change nobody's evidence requires.

**6. Metric, licence and rows stand**

- `log_loss` is the source's primary metric (Hillel 2.2: "model fit is primarily assessed using log-likelihood
  loss"); every window holds all four classes; per-trip suits a per-trip draw (claim auditor, domain practitioner).
  Rule: MET-1, MET-16.
- Licence (issue 2 A): nothing new (devil's advocate; blind reviewer's concern is the same open supplement licence the
  note states). Rule: EV-4.
- 110 duplicate rows are distinct shared trips on one side of every split; 1,028-1,030 out-of-rule charges are not
  class-linked (CLEAN-5). Column auditor P1 (about 281 persons with default-looking ages 18/35/52, 0.8% of trips,
  mode shares like their neighbours): no class link, so keep as published with a note (its option A). Rule: CLEAN-5.

**7. Text fixes I accept (none changes a decision)**

- 99.7% -> 99.4% of parties share one mode; 1,028 -> 1,030 charges (15 Christmas-week trips), "at least";
  bus count 26,575 not reproduced (27,754 by the plain definition): give the definition or drop the count; "about
  2016-17" is inference (the paper does not date the queries; submitted October 2017); accepted warning's "March
  2015 shares lie between 2013 and 2014" holds for public transport only: drop the clause (the fieldwork low carries
  the acceptance alone); `fueltype` set per person (differs within 614 households); ages start at 5, so
  `party_under_16` never counts a child under 5; `use_case` "under changes to the network and prices": the score
  covers later days on one network and tariff (domain practitioner's option B; fuel cost responds with the wrong
  sign on 6 of 9 windows); `public transport` merge (bus, rail, Underground, tram) named in the decoding bullet.

**Rebuttal (to the critic's opening brief)**

The critic and I agree on six of seven points and on every verdict except issue 4. Only the reading of issue 4 is in
dispute.

**Point 1 (issue 4 E weakened, reopen): disputed in part.**
- Conceded: the deciding condition (the party is held at the prediction point) was named on 12-01 and then taken as
  given on 12-09, with no source and no test. The blind reviewer, the domain practitioner and the first task gamer
  each raise it without being prompted. The text must say it is our assumption.
- Disputed: that the data "point the other way".
  - The 40% of the gain on solo trips is not a second channel. `party_travellers = 1` is the party column read for a
    lone traveller. If the actor holds the party, it holds "alone" too. The share measures where the information
    acts; it does not test whether the actor has it.
  - The 99.5% vs 97.2% comparison sets our exact-minute, same-distance key against Hillel 2020's true
    origin-destination matching, a looser definition of a shared trip. A stricter key keeps the tighter pairs, so
    the gap is expected without any mode-based selection. The pairs 1-15 minutes apart (74% drive-drive) sit outside
    our key by construction.
  - "Company and mode are one decision" is what a joint tour is. The practitioner, the panel's only modeller, calls
    the assumption "acceptable" for an activity-based model. TfL's own strategic model is tour-based (devil's
    advocate). Nobody showed that its joint-tour step follows mode choice.
- What follows: I accept that a second curator could weigh the actor test the other way. If the mediator applies
  that bar, issue 4 is a **reopen** (a weighing call), not a fall. My recommendation stays E with the assumption
  stated in `fit_reason` and the party note. A gives back a 0.023 test-row channel, eight times what E leaves (LEAK-9
  ranks closing a channel in the data above a protocol line). E' (adding household composition, +0.0057) is a new task
  change for its own item, not a condition for shipping.

**Point 2 (late-read clause test (1)): conceded.** We already agree: amend test (1) to "known at the prediction point"
and cite the amended wording in the note. The 12-01 draft and the 12-09 decision used that wording, so the edit
records what was decided; it is not a new departure. One correction to "without the edit it falls": the edit is a
text fix to the clause that fixes nothing in the data. The 0.069 on 9 of 9 windows and the practitioner's reading
carry D either way.

**Point 3 (residual channel numbers and label): conceded.** Use the critic's wording for the corrected numbers:
"0.002 rebuilt, up to 0.006 with true households, smoothing 0.0008". Rewrite the bullet as a protocol line as on
slf_avalanche_danger_level. No data change.

**Point 4 (use case and `fit_reason` text): conceded.** This was already in my text fixes. `fit` stays direct.

**Point 5 (`travel_date`): conceded as text.** The sentence goes into the splits comment: test dates lie past the
training range, and the record's numbers use the month. Like the critic, I do not ask for option C.

**Point 6 (default-filled ages, ages start at 5): conceded as a note.** No class link (column auditor), so CLEAN-5
keeps the values as published. Column auditor option B (set those ages to missing) would be a task change for its own
item.

**Point 7 (text fixes, day-cluster note): conceded.** I add the split auditor's day-cluster sentence (SPLIT-29) to the
accepted fixes.

Net: both sides recommend shipping after text changes. The one difference is whether issue 4 goes back to the
curator. I say E stands with its assumption written down. If the mediator judges the actor test a call a second
curator could reasonably take the other way, it is at most a reopen with E as the recommendation.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

No new computation: every number below is from those
reports. Where two reports measured the same thing I give both.

**Position: ship after changes.** No label crosses the split, the temporal split is right (and safer than any grouped
split, see point 7), and the source's metric is used. But one of the two debated decisions (issue 4 E) rests on a
condition that was named as decisive and then assumed, the other (issue 3 D) rests on a rule clause the dataset fails
as committed, and the shipped notes understate the residual channel and overstate what the task tests.

**1. Issue 4 E is weakened: the deciding condition ("the party is known when the mode is chosen") was never tested, and the data point the other way for a large part of the gain (validity, USE prediction point; LEAK-42 Must)**

- **Problem.** The 12-01 answer said, in so many words: "If the party is held at the prediction point, E's columns are
  ordinary inputs; if not, they are the outcome's company and stay out (A)." The 12-09 CC then takes it "as known"
  with no source and no test. The definition's own note concedes "the source predicts one trip at a time and does not
  say, and company and mode can be one decision".
- **Evidence.**
  - The columns are a third of what the shipped task measures beyond the source's features: +0.033 (0.642 -> 0.609;
    DA 0.6455 -> 0.6129, 9/9), half the 0.069 that all 12 level-of-service columns add, the inputs the use case
    exists for (devil's advocate).
  - 40% of the party gain sits on **solo** trips (`party_travellers = 1`): the column tells the model that no household
    member left at the same minute for the same distance, i.e. that the traveller was not in the family car. Among
    parties, 56-59% of the gain is on `drive` trips (devil's advocate decomposition).
  - The key is enriched for shared-vehicle travel: 99.5% same-mode member pairs against 97.2% in Hillel et al. 2020
    with true origins and destinations (37.7% shared there, 32.4% here); household pairs 1-15 minutes apart are 74%
    drive-drive (devil's advocate). Exact start-time equality marks, in part, "left together in one vehicle", which
    is the mode decision itself.
  - Three unanchored reviewers question it independently: the blind reviewer ("rely on co-travellers' diary entries a
    planner would not have for a new trip ... document or drop"), the domain practitioner ("I hold [them] only if my
    model generates joint tours before mode choice; activity-based models do, trip-based ones do not"), and the first
    round's task gamer ("No for a per-trip simulator"). The source's model is per trip (Hillel 2018).
- **Effect.** If the planner's simulation does not hold the party, a third of the measured gain beyond the source is
  information the deployed model lacks, and the benchmark rewards reading the company the mode was chosen with.
- **Rule.** The prediction point (USE; the time-column actor test: an input iff the actor holds it when predicting);
  LEAK-42 (Must): a key rebuilt from features is decided by how certain the evidence is that it holds. Here the
  certainty that the key holds is high, the certainty that the actor holds what it encodes is not argued.
- **Remedy (mildest that works).** Reopen issue 4 as a weighing call with the untested condition and the 40%-on-solo
  fact in front of the curator. Options: (A) revert to the protocol line only (the source's per-trip task; the 0.023
  test-row channel returns to the protocol); (E) keep, with `fit_reason` and the party note naming the party as our
  assumption, not the source's, and the solo-trip share; (E') keep E and add household composition (persons, children,
  licence holders, ages: +0.0057 on A, DA), which a synthetic population certainly holds, so the "known" side is
  consistent. I lean A or E'; at the least E with the assumption stated.

**2. Issue 3 D stands on data but its rule fails on its own Cases row: test (1) of the new late-read clause is not met as committed (validity of the ground, LEAK-10 Must; principles "Exceptions and amendments")**

- **Evidence.** The committed clause reads "(1) every input of the query is a feature of the row or a constant of the
  service". The queries used each trip's origin and destination (Hillel 2018, 2.1.4), which the file does not hold
  ("spatial data is omitted from the publicly available version", Hillel 2020, fn. 5; the definition's `PARTY_KEY`
  comment: "the file has no origin or destination"). The definition paraphrases test (1) as "known before the trip",
  which the clause does not say. The clause ends: "one that cannot be checked puts the value back under the clauses
  above". The decision of 12-01/12-09 was "known at the prediction point", so the committed text is narrower than the
  decision (precedent checker, devil's advocate, independently).
- **Effect.** As written, a strict reader drops the 12 columns (0.069 worse on 9/9, reproduced by DA and claim auditor)
  and ends the use case; a loose reader keeps values from inputs nobody can see. The Must and its Cases row disagree.
- **Remedy.** Amend test (1): "every input of the query was known at the prediction point (a feature of the row, a
  field the source holds but does not release, named with the source's statement, or a constant of the service), and
  none was recorded after it"; make the definition's note cite that wording. Data unchanged. The decision (D) stands
  once the rule says what was decided; without the edit it falls under its own clause.

**3. The protocol line's numbers are wrong, and its label departs from the newest precedent (evaluation, LEAK-9 Should)**

- **Evidence.** The notes (co-traveller bullet, `splits_comment`, Review outcome) say the only channel left is 0.0008
  (smoothing within a party). That was measured for the party channel only. After E:
  - household context read from the test rows (oracle household): +0.0050 (−0.0006 to 0.0150, 8/9 windows);
    household + person-day: +0.0063 (−0.0021 to 0.0165, 7/9) against seed noise 0.0012 per window (devil's advocate);
  - the task gamer's rebuilt person/day chain (no oracle, persons recovered at 98% purity): +0.0018 over a tuned model.
  So the residual is 0.002 (rebuilt) to 0.006 (upper bound), 2 to 8 times the stated 0.0008, 0.015 in one window.
- **Label.** slf_avalanche_danger_level (2026-12-12, same curator, issue 2 B) called a channel read from the other
  test rows "out of the protocol, not a leak kept on purpose" and wrote it as a protocol line; this definition labels
  the same kind of channel `Potential leak, kept on purpose (LEAK-9)` (precedent checker).
- **Remedy.** Correct the numbers in both notes and the Review outcome ("party context 0.001; household and person-day
  context rebuilt from test rows 0.002, up to 0.006 with true households; smoothing 0.0008"); rewrite the bullet as a
  protocol line as on slf (or say why it follows spanish_motor instead). No data change.

**4. The use case promises price responses the data cannot show, and `fit = direct` describes the source's task, not ours (validity of the use-case text, USE-1/USE-8)**

- **Evidence.** `use_case`: "simulates future trips under changes to the network and prices". Every trip carries one
  later tariff and network; congestion charge 10.5 on all 8,272 charged trips; fuel cost has Spearman 0.976 with
  distance; doubling fuel cost moves a fitted model's drive share by +0.07 pp, wrong sign on 6 of 9 windows, while a
  25% time change moves it −2.2 pp on 9/9 (domain practitioner). With E the task beats the paper's tuned GBDT on the
  source's own split (0.632 vs 0.651; DA, claim auditor), so it is no longer the source's task, while `fit_reason`
  says "the source built the data for this simulation".
- **Remedy.** Reword `use_case` and `fit_reason`: the score covers later days under one network and tariff; a
  price/network scenario is untested (the LEAK-10 note already holds the fact); the party is our addition (point 1).
  `fit` stays direct for the per-day task (DP's option B). Text only.

**5. The raw `travel_date` feature costs 0.02-0.03 log loss on every window, and the record's headline numbers hide it (value, P4/P6; temporal split)**

- **Evidence.** LightGBM with the date as a day count 0.642, without it 0.612, worse on 9 of 9 windows (0.017-0.060;
  split auditor); task gamer 0.6365 vs 0.6133; domain practitioner 0.643 vs 0.612. Under a day-grouped random split
  the date is neutral (0.6182 vs 0.6179), so it carries nothing about later days; every test date lies past the
  training range. All of the record's model numbers (0.609, 0.642, 0.713) swap the date for the month, which the
  shipped definition does not do.
- **Remedy.** (B, split auditor's) a sentence in `splits_comment` that every test date lies outside the training range,
  with the cost, and that the record's numbers use the month; (C) ship month and weekday in place of the date is a
  task change for its own decision. Not a leak; I do not ask for C.

**6. Default-filled ages and fares for about 280 persons, which the new `party_youngest_age` inherits (quality, CLEAN proxy-missing)**

- **Evidence.** Persons with full rail fare but free buses: 462; of them 120 are aged exactly 35, 89 exactly 52, 72
  exactly 18, against 0-2 at the neighbouring ages; age 35 holds ~150 more persons than its neighbours. The source's
  step (c): "Assume default values if they are not available" (Hillel 2018, section 4). About 670 trips (0.8%); mode
  shares match the neighbours, so not class-linked (column auditor). Also ages start at 5 (diaries only over 5), so
  `party_under_16` never counts a child under 5 and a parent with a toddler is "alone" (devil's advocate).
- **Remedy.** A note naming both facts (mildest); or set `age` missing for that pattern and recompute the party
  columns (column auditor's B). Quality only: not a reason against shipping.

**7. Text fixes and one note that protects the split (quality)**

- Accepted warning `time_newest_period_short`: "March 2015's mode shares lie between those of 2013 and 2014" is refuted
  (drive 37.4 vs 36.0/34.1; walk and cycle outside too). The fieldwork-low half holds and carries the acceptance; fix
  the reason (claim auditor).
- "99.7% of such groups share one mode" -> 99.4% (69 of 11,436 parties mixed; the record's own 0.6% elsewhere).
- Congestion-charge breaks 1,028 -> 1,030 (15 Christmas-week trips), a lower bound; bus count 26,575 not reproduced
  (27,754 by the stated definition, all at 1.50); "about 2016-17" is an inference, the paper gives no query year.
- `fueltype` "is the household's vehicle": it is set per person and differs within 614 households (column auditor).
- `public transport` merges bus, rail, Underground and tram; not written (domain practitioner).
- Add to `splits_comment` (split auditor): a household-grouped random split scores ~0.06 better than any split holding
  out whole days (0.558 vs 0.618), a hidden day/area cluster (SPLIT-29), so no later reviewer should "simplify" to a
  household split; the blind reviewer's household-grouped 0.630 vs random 0.514 shows the same direction. A
  SPLIT-32 contemporaneous test on this dataset must group by day.

**Decisions on trial**

| Decision | My verdict | Why |
|---|---|---|
| Issue 4 E (party columns) | **weakened -> reopen** | deciding condition assumed, 40% of the gain on solo trips, key encodes shared-vehicle travel; residual misstated (points 1, 3) |
| Issue 3 D (journey-planner columns) | **stands on data; rule text must be amended** | 0.069 worse without them on 9/9; clause test (1) fails as committed (point 2) |
| Issue H B (nine two-month windows) | stands | floor 52.4%, 9 of 9 target, no lag trend; consistent with sberbank |
| Issue 2 A (licence note) | stands | EV-4: a licence decides no verdict; the blind reviewer's licence concern is this settled point |
| `fit = direct` | weakened (text) | point 4 |
| Accepted warning `time_newest_period_short` | stands, reason to fix | point 7 |
| Rows kept, ids dropped, metric `log_loss` per trip, congestion charge as published | stand | nothing contradicts them |

**Rebuttal (to the advocate's opening brief)**

The advocate concedes every text point of mine (points 3, 4, 7; point 2's clause wording; the `fit_reason` sentence
in point 1). What is left in dispute is whether issue 4 E stands or goes back to the curator.

| Advocate point | Reply | Why |
|---|---|---|
| 1. Issue 3 D stands; test (1) of the clause reworded | **concede** | Same remedy as my point 2. The decision stands once the clause says "known at the prediction point". |
| 2. Issue 4 E stands | **dispute (reopen, not fall)** | See below. |
| 3. Residual numbers corrected; protocol-line label as on slf | **concede** | Same as my point 3. I agree that adding household composition (E') needs its own item and is no condition for shipping. |
| 4. Issue H stands; the day cluster supports the temporal split | **concede** | I never disputed H. The day-cluster sentence goes into `splits_comment` (my point 7). |
| 5. `travel_date`: option B note | **concede** | I asked only for B. C (drop the date) stays out. |
| 6. Metric, licence, rows; default ages kept with a note (A) | **concede** | A note is enough for a quality problem with no class link (my point 6 offered it as the mildest option). |
| 7. Text fixes | **concede** | Identical lists. |

**Issue 4 E: why the advocate's arguments do not settle it.**

- *"The key is near-certain (LEAK-42)."* Agreed, and it is not the question. LEAK-42 asks whether the rebuilt key holds.
  The deciding condition the record itself named on 12-01 is whether the actor holds the party when predicting (the
  actor test). A certain key does not show that a per-trip simulation holds the party. The 12-09 CC took that condition
  as given ("taken as known") without a source.
- *"Follows kepler."* On kepler the sibling TCEs of one star are all in the vetting queue when a human vets one, so the
  actor holds the context. Here the source's actor is a per-trip simulator (Hillel 2018). The form of the two cases is
  the same, but what the actor holds is not, and the precedent matches on form only.
- *"Shared-vehicle enrichment is what a joint tour carries: the tour's mode is shared."* This supports my case. If the
  party's mode is chosen jointly with the party, the party columns carry part of the decision they are meant to predict.
  That is the "company and mode can be one decision" con the definition already names. A model with these columns is
  rewarded for knowing who rode in the car.
- *"The 40% on solo trips is the same fact from the other side."* It is the same fact, and so it carries the same
  assumption: a trip-based model does not know that a traveller goes alone. That is why the assumption covers 40% of
  the gain, not only the shared trips.
- *"E closes the channel in the data, which the leak rules rank above a protocol line."* That holds only if the columns
  are honest inputs. If the actor lacks the party, shipping it as features does not close a leak. It turns test-row
  context into declared features.
- *The domain practitioner's "acceptable".* This was conditional: "only if my model generates joint tours before mode
  choice; trip-based ones do not". The source's model is trip-based. The blind reviewer, without our notes, said
  "document or drop".

**Where I land.** E does not fall: no fact refutes it, and activity-based practice is a reasonable ground. But the
condition the decision rested on was named and then assumed, and the share of the gain riding on it (a third of what
the task measures beyond the source; 40% of that on solo trips) was not in front of the curator. A second curator could
reasonably choose A (the source's per-trip task with the protocol line) or keep E with the assumption written down.
That makes it a **reopen** under the second-round bar, with E as the implemented row. If it is not reopened, the
minimum is the `fit_reason` and party-note text that both of us now accept.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict: no claim is refuted on substance. Validity holds (no household, person or party crosses any window; metric
is the source's; model numbers reproduce). Three justification/wording slips, one of them in an accepted warning.**

**Table**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 3 | 81,086 trips, 31,954 people, 17,616 households, Apr 2012-Mar 2015 | task_summary.row | raw counts | holds | data rerun | PROV |
| 9 | 32 columns, only file | comments | raw shape | holds (81,086 x 32) | data rerun | PROV |
| 11, 56 | household_id in date order, Spearman 0.99999 | comments | Spearman per household | holds (0.9999994) | data rerun | LEAK-10 |
| 13 | survey_year and day_of_week follow from the date; start_time in hours | comments | recompute | holds (100% match both; 63.7% fractional hours) | data rerun | CLEAN |
| 14 | bus_scale 0 / 0.5 / 1 | comments | value counts | holds (27,762 / 1,905 / 51,419) | data rerun | CLEAN |
| 12, 48, 51 | 11,436 parties (8,906 / 1,768 / 762), 26,348 trips (32.5%), max 7, no person twice; mode differs in 0.6% | comments, review answers | rebuild key on raw | holds exactly (69 mixed-mode parties = 0.60%) | data rerun | LEAK-9 |
| 51 | +4 durations: 11,397 / 26,256 ("changes 39"); no distance: 12,701 / 29,251 | review answer | rebuild variants | near: 11,396 / 26,253 (40 change); no-distance exact | data rerun | - |
| 19 | "99.7% of such groups share one mode" | comments (LEAK-9 bullet) | parties with one mode | **refuted (slip)**: 99.4% of parties and of their trips; contradicts the record's own 0.6% (claim 48) | data rerun | writing |
| 12, 39, 53 | LightGBM 0.609 with party cols, 0.642 without, 9/9 better by 0.020-0.041 | comments, assessment | LGBM 300 trees lr 0.05, month of year | holds: 0.613 vs 0.646, 9/9, gain 0.021-0.043 | model rerun | TP |
| 42, 38 | without the 12 LoS columns 0.713, worse by 0.059-0.088 | assessment | same | holds: 0.714, worse by 0.056-0.086 (mean 0.069) | model rerun | LEAK-10 |
| 39 | logistic regression 0.650, class priors 1.140 | assessment | same windows | holds: 0.650, 1.140 | model rerun | TP |
| 19 | averaging predictions within a party gains 0.0008, 9/9 | comments | smooth test proba within party | holds: 0.0008 (0.0005-0.0011), 9/9 | model rerun | LEAK-9 |
| 55 | source split (yrs 1-2 -> 3) 0.661 with 23 features, prior 1.151; paper 0.651 | first panel | same | holds: 0.665 / 1.151; with the 27 shipped features 0.632; paper Table: holdout 0.651 | model rerun, paper | TP-11 |
| 26 | 12-month model within 0.0025 whether 0 or 4 quarters ahead | splits_comment | 12-month train ending 0..4 quarters before each quarter of Apr 2014-Mar 2015 | holds: 0.6817-0.6830 (spread 0.0013) | model rerun | SPLIT |
| 24, 37, 31 | nine 2-month windows, test 2,623-5,330, train 52.4%-96.8%, no gap | splits_comment | shipped splits | holds exactly; train max < test min on all 9 | data rerun | SPLIT-14 |
| 23 | survey-year windows: older on 33.9% | splits_comment | year sizes | holds (27,478 / 81,086 = 33.9%) | data rerun | SPLIT-14 |
| 28, 56 | every household on one date; none on both sides | splits_comment | dates per household; households/parties per side | holds: max 1 date; 0 households, 0 parties on both sides of any window | data and model rerun | SPLIT, LEAK-9 |
| 25, 30 | March is a fieldwork low: 860 / 1,030 / 892 | accepted warning | monthly counts | holds | data rerun | - |
| 30 | "March 2015's mode shares lie between those of 2013 and 2014" | accepted warning | shares by March | **refuted**: only public transport lies between (38.9 vs 38.5/40.0); walk 20.2 (21.6/21.2), cycle 3.5 (3.8/4.8), drive 37.4 (36.0/34.1) lie outside | data rerun | check-warning reason |
| 15 | congestion charge 10.5 on every charged trip incl. 2012-13 | comments | value counts | holds (all 8,272 = 10.5) | data rerun | LEAK-10 |
| 15 | full single bus fare 1.50 on all 26,575 such trips | comments | bus_scale 1, bus > 0, no rail, no interchange | substance holds (1.50 on all, every survey year); count is 27,754 by this definition, 26,575 not reproduced | data rerun | LEAK-10 |
| 15 | one later tariff for all three years | comments | cost_transit=1.5 by year; fuel cost per km by year | holds: 10,034 / 10,103 / 9,538 at 1.50; fuel/km 0.188 / 0.187 / 0.184 | data rerun | LEAK-10 |
| 15 | Google queried "two weeks after the request"; "the paper suggests about 2016-17" | comments | paper 2.1.4 | quote holds; the year is not in the paper (inference from submission Oct 2017 and Hillel 2016); untested | paper | EV-2 |
| 16, 59 | 1,028 of 8,272 charges break the rule (981 Sat, 34 weekday 22:00+, 13 Christmas week) | comments | disjoint counts | near: 981 / 34 / 15 = 1,030; also 0 on Sundays, 0 on bank holidays; PT 66.7% of wrong vs 74.0% of all (holds) | data rerun | CLEAN-5 |
| 16 | (implied) 22:00+ is the outside-hours set | comments | charge by start hour | open: charges run 06:00-18:59 then stop (0 at 19-21h) and reappear at 22-23h (34); 179 weekday starts before 07:00 and 483 at 18:00-18:59 are charged too, ambiguous (route may enter before 07:00 / start before 18:00 ends); count is a lower bound, not wrong | data rerun | CLEAN-5 |
| 17 | fueltype "average car" for every no-car household trip (61.7% PT), 1,537 car-owning | comments | crosstab | holds exactly | data rerun | - |
| 18 | 219 trips in 109 sets share every feature, 110 duplicate rows, one mode per set | comments | shipped table | holds exactly (also with party columns) | data rerun | PROV |
| 20 | 10 travellers aged 16 with licence | comments | count | holds (none under 16; min age 5) | data rerun | - |
| 29 | metric log_loss is the source's primary metric | definition | paper 2.2 | holds: "model fit is primarily assessed using log-likelihood loss", NLL eq. defined, chosen over accuracy | paper | MET-1, MET-3 |
| 29 | metric computable on every fold | definition | dummy via kit scorer; class counts | holds: every window has all 4 classes (cycle min 75); dummy 1.82-1.87 | data rerun | MET-2 |
| - | mode shares (17.6 / 3.0 / 35.3 / 44.2) as published | implied (faithful data) | raw | holds (17.6 / 2.97 / 35.3 / 44.2) | data rerun | PROV |
| - | LoS columns carry no class-dependent fill | implied | zero/NaN share per class | holds: no NaN; zero shares differ only where behaviour explains it (rail/CC zone) | data rerun | LEAK-10 |
| 21 | article CC BY 4.0; supplement licence unread | comments | paper footer | holds ("Published ... under the CC-BY license"); supplement untested (ICE) | paper | PROV |
| 44-46, 52, 54 | rule arguments (Must has no exceptions; clause tests; party known when the mode is chosen) | review answers | - | not data claims; LEAK-10 service clause exists in leak_checks.md (line 123); party-known-at-choice is a judgement no test settles | leak_checks.md | LEAK-10, LEAK-42 |
| 47, 49, 53 (exploit reading test rows: 0.024-0.028 without, 0.001 with) | review answers | - | untested (time); the smoothing number, the cheaper sibling, reproduces | - | LEAK-9 |

**Refuted and untested, ranked**

1. **Accepted warning `time_newest_period_short` (claim 30), second half of its reason refuted.** March 2015 shares do
   not lie between 2013 and 2014 for walk, cycle or drive (drive 37.4% vs 36.0 / 34.1). The first half (March is a
   fieldwork low, 860 / 1,030 / 892) holds and carries the acceptance on its own. Changes: nothing in the split.
   Remedy: reword to "March 2015's shares are within 1.5 points of March 2013's" (largest gap drive +1.4, walk -1.4) or
   drop the clause.
2. **Claim 19, "99.7% of such groups share one mode"**: 99.4% (69 of 11,436 parties mixed), which the record itself
   states as 0.6% elsewhere. Remedy: change 99.7 to 99.4.
3. **Congestion-charge note (16)**: 1,030 rather than 1,028 (15 Christmas-week trips, not 13); and the count is a
   lower bound: the cost model charges up to 18:59 and from 22:00, with nothing at 19-21h, so the 22:00+ charges look
   like a time-handling quirk of the cost model. Quality only (CLEAN-5); not tied to the class (holds). Remedy: fix
   the numbers; optionally say "at least".
4. **Bus count 26,575 (15)** not reproduced (27,754 single-boarding full-fare bus trips, all at 1.50); the point holds.
   Remedy: give the count with its definition or drop it.
5. **Query date "about 2016-17" (15)** is inference; the paper gives no year. Remedy: "the paper does not date the
   queries (submitted October 2017)". Untested.
6. Untested: the test-row exploit gains (claims 47, 49, 53), the supplement's licence (21).

Parties-plus-durations variant (11,396 vs 11,397; 40 vs 39 parties changed) is float noise, not listed as a finding.

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Verdict: no leak found; one cleaning question (default values in age and the fare columns), one text correction
(fueltype is not always household-level).** Everything else fine as built.

**Files**

The release is `lpmc.dat` plus the codebook PDF; `_load_raw` reads `lpmc.dat`; `curation_comments` names what the
release lacks (expansion factors, dropped trips). I could not re-open the EPFL data page (two guessed URLs 404), so
"the only data file of the release" is taken from the record, not re-checked.

**Column table**

Prediction point (first `curation_comments` bullet): a planner simulates a trip of a later day, given origin,
destination, date, start time, purpose and the traveller's profile; LOS read from a journey planner.

| column | meaning (codebook / paper) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| travel_mode (target) | chosen mode, 4 classes; drive incl. passenger, taxi, van, motorbike | outcome | decoded | fine | |
| purpose | 5 purposes from origin/destination purposes | yes (given) | categorical, decoded | fine | |
| fueltype | "fueltype of proposed vehicle for trip"; paper: lowest-cost fuel of the household's vehicles, average car if none | yes (household/person profile) | categorical, decoded; constant per person, but varies within 614 households (see P2) | fine; note text inaccurate | CLEAN (doc) |
| faretype | rail fare type of the person | yes (person profile; constant per person, 0 of 31,954 vary) | categorical, nominal (probe's `ordinal_like` is wrong: 16+/child/disabled/free have no order) | fine; see P1 for defaults | |
| bus_scale | share of bus fare paid (0, 0.5, 1) | yes (constant per person) | numeric, fine | fine; see P1 | |
| travel_date | date built from year/month/day | yes | datetime; survey_year and day_of_week dropped as derived | fine | |
| start_time | decimal hours | yes (given) | numeric; 95.8% on 5-minute marks (reported times) | fine | |
| age | years, 5 to 99 | yes | numeric; spikes at 35, 52, 18 that look like defaults (P1) | question | CLEAN proxy-missing |
| female | 0/1 | yes | categorical flag | fine | |
| driving_license | 0/1; 10 licence holders aged 16 | yes | categorical flag | fine | |
| car_ownership | 0 none, 1 fewer than adults, 2 at least one per adult | yes (household questionnaire, constant per household) | ordinal, order matches codebook (probe `open_end` flag: top level is open by meaning, fine) | fine | |
| distance | straight-line origin-destination, metres | yes (origin and destination given) | numeric | fine | |
| dur_walking, dur_cycling | planner durations, hours | read later (LEAK-10 service-output clause, kept on purpose) | numeric; 37 trips imply walking under 1 km/h | fine (kept leak documented) | LEAK-10 |
| dur_pt_access, dur_pt_rail, dur_pt_bus, dur_pt_int, pt_interchanges | PT route stages | read later, as above | numeric; zeros are real (no rail stage on 55,678 trips); 88 PT routes have no vehicle stage (walk-only route) | fine | LEAK-10 |
| dur_driving | planner driving time | read later | numeric; 3 trips (all walk) imply over 100 km/h (max 479 km/h, a 1-second route) | fine, as published | CLEAN-5 |
| cost_transit | cost model fare | read later (tariff of the cost model) | numeric; 0 for every `free` fare type; full-fare single bus 1.50 in every quarter | fine | LEAK-10 |
| cost_driving_fuel | VOC fuel cost | read later | numeric; 3 zeros | fine | |
| cost_driving_ccharge | 0 or 10.5 | read later | numeric; 1,028 rule breaks already noted | fine | |
| driving_traffic_percent | traffic variability on driving route | read later | numeric; 529 zeros on short routes (median 699 m, 3.3 min) = plausible true zero, not a missing code | fine | |
| party_travellers, party_youngest_age, party_under_16, party_licence_holders | built from the household/date/start/distance key | assumed known at mode choice (curator's call, written in the definition) | numeric counts / age | fine; `party_youngest_age` inherits P1's ages | LEAK-9 (protocol line) |

Dropped: `trip_id`, `household_id`, `person_n`, `trip_n` (ids), `survey_year`, `day_of_week`, `travel_year`,
`travel_month` (into `travel_date`). Fine.

Temporal check (step 4): no column has missing values. Means of all LOS columns per survey year move by under 5%
(distance 4,522 / 4,576 / 4,722 m; cost_transit 1.56 / 1.53 / 1.61); medians per quarter of `cost_transit`,
`dur_driving`, `driving_traffic_percent` and fuel cost per km are flat (seasonal only); fueltype and faretype shares
per survey year within 3 points. No column starts or stops being recorded.

**Problems, ranked**

**P1 (cleaning question): default values in age and the fare columns for about 280 people**

- Persons with a full rail fare but free buses (`faretype` full fare, `bus_scale` 0) number 462; 120 of them are aged
  exactly 35, 89 exactly 52 and 72 exactly 18, while ages 33, 34, 36, 37 hold 1, 2, 0, 0 such persons and 51 and 53
  hold 1 and 0.
- Age 35 has 768 persons against 569 to 685 at ages 30 to 40: the excess (about 150) matches the 120.
- The source's processing steps say "Predict/collate fare type, bus-scale and fuel-type. Assume default values if they
  are not available" (Hillel et al. 2018, section 4 step (c)); age is among the values "predicted/collated" in step (e).
  Reading: these 281 persons (about 670 trips, 0.8%) carry filled-in values, not observed ones. Which of age,
  faretype and bus_scale are filled cannot be told from the file.
- Their mode shares are close to their neighbours' (age-35 trips: drive 44%, PT 34%; ages 34/36: 38-43% and 36-42%),
  so no class-dependent filling; this is a cleaning, not a leak, question.
- Options: (A) keep as published and add a note naming the pattern (mildest); (B) set `age` to missing for persons
  with full fare + free bus at ages 18, 35, 52 (the party columns recomputed after), leaving the fare columns;
  (C) also set `faretype`/`bus_scale` to missing for them. Recommendation: A or B; B follows the proxy-missing rule
  of `cleaning_features.md` if the curator accepts the evidence that these ages are fills.

**P2 (text correction): `fueltype` is not always the household's vehicle**

- The definition's note says "`fueltype` is the household's vehicle", and the paper says the lowest-cost fuel among
  the household's vehicles. In the file it is constant per person but differs between members in 614 of 17,616
  households (5,218 trips, 6.4%).
- No sign that it follows the outcome: in those households, licensed persons with the household's minority fuel
  drove on some trip 77.3% of the time against 80.6% for the majority fuel; the 18 licensed persons
  with petrol LGV all drove, too few to read. Not a leak by the evidence here.
- Remedy: reword the note ("set per person; differs within 614 households, contrary to the paper's household rule").

**Not findings**

- Implausible LOS values (3 driving routes over 100 km/h, 37 walking routes under 1 km/h, 88 walk-only PT routes)
  are planner output, kept as published (CLEAN-5); 0.1% of rows.
- `driving_traffic_percent` zeros are short trips, a plausible true value.
- dtype probe flags (`faretype` ordinal_like, `car_ownership` open_end): both types are right as built.
- Party columns: built only from the trip's own household party, no label input; their timing is the curator's
  recorded call, not re-opened here.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

Model throughout: LightGBM, 300 trees, learning rate 0.05, untuned; `travel_date`
as days since 2012-04-01 where it is used.

**Verdict: right, with notes**

The temporal split on the travel date with nine two-month windows mirrors the use case. All 81,086 rows are used. No
household and no person is on both sides of any window (0 in all nine). The newest window is complete. The window
count reaches SPLIT-15's target. My numbers also show why a household-grouped random split would be wrong: it scores
0.06 log loss better than any split that holds out whole travel days, and a temporal split always holds out whole days.

**The tree walk (SPLIT-36)**

- Collection type: `Survey` (LTDS, a rolling household travel diary survey).
- SUR.meets: the planner simulates trips of later survey days, so the model meets the surveyed population at later
  dates. This leads to the order and windows step, with the time key `travel_date`.
- ORDER.order: yes. The travel date is recorded for every trip (2012-04-01 to 2015-03-31, 1,082 days).
- ORDER.windows: the source gives no refit cadence or horizon. Its one held-out survey year is a backtest design, not
  a cadence. A person therefore sets the length. With two-month windows (signed off by the curator on 2026-11-30, per
  the record's Comments) there are nine windows, so the answer is yes. ORDER.small: no (a large table).
- Leaf: **L-ORDER.windows**. This matches `split_leaf` and the `splits_comment`.
- Note for the curator: the leaf depends on that person-set length. If the use case's size were read as the source's
  survey year, the order holds only two windows: Apr 2014 to Mar 2015 trains on 67.5%, and Apr 2013 to Mar 2014
  trains on 33.9%. That path ends at the exception question and then at the forced step, because
  no exception gives three windows. The definition already states this reasoning. It is not a finding.

**Checks with numbers**

**Windows**

| test window | test trips | train share | drive / PT / walk / cycle |
|---|---|---|---|
| Feb-Mar 2015 | 2,623 | 96.8% | 43.5 / 35.3 / 18.2 / 2.9 |
| Dec 2014-Jan 2015 | 4,397 | 91.3% | 43.0 / 36.5 / 17.9 / 2.6 |
| Oct-Nov 2014 | 5,097 | 85.1% | 42.3 / 38.9 / 15.4 / 3.5 |
| Aug-Sep 2014 | 4,306 | 79.7% | 42.2 / 35.9 / 17.8 / 4.1 |
| Jun-Jul 2014 | 5,330 | 73.2% | 41.2 / 35.4 / 19.8 / 3.5 |
| Apr-May 2014 | 4,567 | 67.5% | 45.4 / 33.9 / 17.8 / 2.9 |
| Feb-Mar 2014 | 2,822 | 64.1% | 43.2 / 35.5 / 18.0 / 3.2 |
| Dec 2013-Jan 2014 | 4,303 | 58.8% | 47.3 / 35.1 / 15.8 / 1.7 |
| Oct-Nov 2013 | 5,121 | 52.4% | 45.0 / 34.9 / 17.8 / 2.2 |

- **Floor (SPLIT-14):** every window trains on at least half the trips. The next candidate (Aug-Sep 2013) would train
  on 46.4%, so the nine windows are every candidate the floor admits. Contiguous windows are therefore not a choice
  that needs a reason (SPLIT-15). They cover every two-month pair of the year, three of them twice. The smallest test
  window holds 2,623 trips, far above 33.
- **Count (SPLIT-15):** the target is the count for two thirds of 81,086 units, which is about 54k and gives 9. The
  definition reaches 9 of 9. Only the floor stops more windows.
- **Drift:** PSI is at most 0.044 in any window. No unseen categories appear.
- **Expanding train side (SPLIT-11):** yes. Each window has its own train side.

**Newest period complete** (monthly table)

| | Mar 2015 | Mar 2014 | Mar 2013 | Feb 2015 | Feb 2014 | Feb 2013 |
|---|---|---|---|---|---|---|
| trips a day | 28.8 | 33.2 | 27.7 | 61.8 | 64.0 | 76.6 |
| public transport share | 38.9% | 40.0% | 38.5% | | | |
| walk share | 20.2% | 21.2% | 21.6% | | | |

March is a fieldwork low in every year, with the same class mix. This is no scrape cut or drop of open outcomes. The
accepted `time_newest_period_short` holds.

**Gap and label delay:** the diary records the mode with the trip, and the date resolution is one day. No gap is
needed (gap rules, SPLIT-10).

**Time column:** `travel_date` is the trip's day, which is the day the planner simulates (USE-3 holds). No input is
issued ahead of it. The level-of-service columns are read later, from a 2016-17 journey planner, for every row alike.
That is the LEAK-10 question, already in the definition, and outside the split.

**Recurring entities (SPLIT-13, SPLIT-9):** in the raw file, 0 households and 0 persons span two dates, and none
crosses any of the nine windows. `household_id` follows date order (Spearman 0.9999993) and is dropped. Parties sit
inside one household on one day. No label of a test row's own entity can sit in train.

**Staleness** (12-month train, no date feature; test quarters from Apr 2014 on)

| test quarter | lag 0 | lag 1 | lag 2 | lag 3 | lag 4 quarters |
|---|---|---|---|---|---|
| Q2 2014 | 0.6565 | 0.6556 | 0.6562 | 0.6589 | 0.6700 |
| Q3 2014 | 0.7180 | 0.7095 | 0.7099 | 0.7133 | 0.7221 |
| Q4 2014 | 0.6374 | 0.6350 | 0.6292 | 0.6328 | 0.6288 |
| Q1 2015 | 0.5955 | 0.5986 | 0.6011 | 0.5965 | 0.6047 |

There is no trend with lag; the differences between lag 0 and lag 4 range from -0.009 to +0.014. This backs the
definition's statement that the window length sets the count, not the difficulty. My spread is wider than its
"within 0.0025", but the setup differs: no date feature, and per quarter rather than pooled.

**Alternative splits (my doubt: is temporal needed, and would something simpler do?)**

| split | log loss with date | log loss without date |
|---|---|---|
| shipped: nine two-month windows (mean) | 0.6417 | 0.6118 |
| grouped by household, random 3-fold | 0.5492 | 0.5583 |
| grouped by travel day, random 3-fold | 0.6182 | 0.6179 |
| grouped by ISO week | 0.6159 | 0.6165 |
| grouped by month | 0.6142 | 0.6148 |
| row-random 3-fold | 0.5456 | |
| source split: train Apr 2012-Mar 2014, test Apr 2014-Mar 2015 | 0.6941 | |

Grouped-by-household rows: 3 repeats in the first pass, 1 repeat in the second.

- **Finding (supports the split): the whole travel day is a hidden group.** Holding out households but keeping their
  days in train scores 0.558. Holding out whole days scores 0.618, and the temporal windows score 0.612 without the
  date. The roughly 0.06 lies between keeping a test trip's day in training and not keeping it; time drift does not
  explain it, since the day-, week- and month-grouped scores match the temporal one. A likely mechanism, not proven:
  the survey's fieldwork visits a few sample areas on a given day (median 17 households a day). The day's trips then
  share an area that the features do not name but the level-of-service values reveal. Public transport shares of two
  households on the same day correlate at 0.096, against 0.031 for random pairs. The temporal
  split keeps every day on one side, so it is right.
- **Consequence for SPLIT-32's stationary-relation test:** the contemporaneous model trains on the other households
  of the same window and so shares their days. It beats the forward model at equal size by a wide margin: 0.588 vs
  0.778, 0.583 vs 0.758 and 0.553 vs 0.726 on the newest three windows. Even against the forward model trained on the
  full history, which is 10 times larger, it wins on two of three windows. Read as written, the test would call the
  relation "not flat". That reading comes from the day cluster, not from drift: the day-grouped score equals the
  temporal one. Anyone who reads this test on this dataset should group the contemporaneous halves by day.

**Problems, ranked by principles.md**

1. **The raw `travel_date` feature costs 0.030 log loss on the shipped windows, worse on all nine** (P4, honest
   evaluation of what a participant meets; the feature, not the split). LightGBM with the date as a day count scores
   0.642. Without the date it scores 0.612. The per-window gains from dropping it are 0.044, 0.021, 0.021, 0.032,
   0.017, 0.060, 0.018, 0.028 and 0.029. Under a day-grouped random split the date is neutral (0.6182 vs 0.6179), so
   it carries nothing for later days. Every test date lies after every training date, and the date only adds an
   extrapolation error. The record's own numbers (0.609) use the month instead of the date, so they do not show this
   cost. Not a leak, and inherent to a temporal split with a date input. Options:
   - A: keep it as shipped. Participants encode the date, and the benchmark measures whether they cope.
   - B: keep the date and add a note in the splits comment that every test date lies outside the training range,
     with the numbers above.
   - C: ship the seasonal parts (month, weekday) instead of the full date, as the record's model already does.
   - Recommendation: B. The planner does know the date (USE-3), and C changes the task's features, which needs its
     own decision. The column auditor should weigh C.
2. **Note: the split leaf rests on a person-set window length** (SPLIT-12). Under the source's survey-year size, only
   two windows exist (above). The curator's sign-off of 2026-11-30 covers this. Nothing to change.
3. **Note: an IID or household-grouped alternative would be optimistic by about 0.06 log loss.** This is a hidden
   day/area cluster (SPLIT-29). It confirms the temporal split. Record it in the splits comment so that no later
   reviewer "simplifies" the split to grouped by household.

No problem with the floor, the count, the gap, a label in flight, recurring entities, the newest period, or the choice
of windows.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Role: a demand modeller at Transport for London who estimates the mode-choice step of a simulation (a synthetic
population's trips get a mode drawn from the model's probabilities) and applies it to a later year or a scenario.

**Verdict**

**Fit: direct** for "give calibrated mode probabilities for trips of later survey days", the source's own use case
and test (train on earlier years, test on a later one, Hillel 2.2). **Metric: yes** (`log_loss` is the source's
deliberate choice and the likelihood choice modellers estimate and compare on; MET-1, MET-5, MET-8). One finding about
the use-case text: it says the planner simulates trips "under changes to the network and prices", and the data
cannot answer the price part (finding 1). Ship.

**Experiment**

LightGBM (300 trees, lr 0.05), the nine shipped two-month windows, each
trained on every earlier day, the 27 shipped features with the date as its month. Base log loss **0.612** (0.560 to
0.680), in line with the record's 0.609.

**Response to the level of service** (base model, every test trip of the window, one input scaled, mean change of the
own mode's predicted share in percentage points):

| change | mean | range over 9 windows | right sign |
|---|---|---|---|
| driving time x1.25 → drive | -2.21 | -2.08 to -2.34 | 9/9 |
| PT in-vehicle/access/interchange times x1.25 → PT | -3.22 | -2.88 to -3.53 | 9/9 |
| walking time x1.25 → walk | -2.32 | (all negative) | 9/9 |
| PT fare x2 → PT | -0.25 | -0.67 to +0.08 | 8/9 |
| driving fuel cost x2 → drive | **+0.07** | -0.35 to +0.56 | **3/9** |

Fuel cost has Spearman 0.976 with straight-line distance and 0.977 with driving time (raw `lpmc.dat`): one later
cost model for every trip makes it a rescaled distance, and the congestion charge takes one value (10.5) on all
8,272 charged trips.

**Day context** (what a simulation's activity schedule holds; not shipped): adding the trip's position in the
person's day (`trip_n`), the person's trips that day, and the household's travellers that day:

| added | mean gain | range | better |
|---|---|---|---|
| all three | 0.0043 | -0.0043 to 0.0105 | 7/9 |
| person's trips that day | 0.0033 | -0.0030 to 0.0088 | 7/9 |
| `trip_n` alone | -0.0001 | -0.0036 to 0.0022 | 5/9 |

Side observation: encoding the date as an absolute day count raised the base log loss to 0.643 (first run); the
shipped `datetime` declaration leaves the encoding to the harness, so no dataset change.

**The five questions, as the planner**

1. **Inputs at the prediction point.** A simulation holds the person (age, sex, licence, fare type), the household
   (car ownership, vehicle fuel type), the trip (purpose, date, start time, origin and destination, hence the
   distance) and the network model's skims for every mode: all shipped columns. The journey-planner times and costs
   read years later are exactly how I would supply them (skims of the scenario network), so their late read mirrors
   my use rather than distorting it. The party columns (travellers, youngest age, under-16s, licence holders) I hold
   only if my model generates joint tours before mode choice (activity-based models do; trip-based ones do not);
   acceptable, and the record states the assumption. What I would always have and is missing: the activity chain
   (how many trips the person makes, the tour the trip sits in); measured above at +0.004, too small to argue for.
2. **Target.** The mode drawn in the simulation; I want probabilities (Hillel 2.2: "well-calibrated choice
   probabilities"). The four classes are the source's: `drive` merges car driver, car passenger, taxi, van and
   motorbike, and `public transport` merges bus, rail and Underground. For highway assignment I would want driver vs
   passenger, for crowding bus vs rail; the source fixed this and the file has no finer code, so it stays (USE-5:
   the source's definition is checked and documented).
3. **Row and test data.** One row is one trip's choice, as in a trip-level simulation (a tour-based model chooses per
   tour; finding 3). Test = later survey days with household and party on one side: what I face when I apply a model
   estimated on earlier surveys to a later year (USE-10: new households every survey).
4. **Would I use it, would I trust it.** I would use a model scoring ~0.61 log loss on later days. What I check
   before trusting it is its response to times and costs (values of time, elasticities). Here the time responses are
   plausible and stable, the fuel-cost response is nil or wrong-signed (finding 1). I would not run a fuel-price or
   congestion-charge scenario with any model trained on this file, and the benchmark score cannot tell me which model
   would be safe for one.
5. **Metric.** Yes: log loss scores the probability every trip's simulated mode is drawn from; it is the source's
   primary metric, chosen against accuracy for the accuracy paradox (Hillel 2.2.2), and the likelihood choice
   models are estimated on (MET-5, MET-8). The source's secondary expected simulation error is a threshold-free but
   improper score (MET-6 does not apply; no reason to switch). No survey weights (the expansion factors are not
   released) and a per-trip score suits a per-trip draw (MET-16). Not by group (MET-18: I choose between modes for
   every trip, not within a fixed group).

**Findings, ranked by how much they change the task**

1. **The use case promises price responses the data cannot show.** `use_case` says the planner simulates trips
   "under changes to the network and prices"; every trip carries one later tariff and network (the record's LEAK-10
   note says so: "no window tests a response to a price or network change"), fuel cost is a rescaled distance
   (Spearman 0.976), and a fitted LightGBM moves the drive share by +0.07 pp on average when fuel cost doubles
   (wrong sign on 6 of 9 windows) while time changes move it by -2.2 pp on 9 of 9. The task scored is "mode
   probabilities for trips of later days on today's network and prices", which is direct (USE-8); the price-scenario
   part is extrapolation no split here tests.
   Options: (A) keep the text; (B) reword `use_case` so the score covers later days under the same network and
   tariff, with the price/network-change scenario named as untested (fit stays direct; the LEAK-10 note already
   holds the fact); (C) fit approximate. **Recommend B**: a text change in the use case and `fit_reason`, no data or
   split change; C would misread USE-8, since the scored task is the source's own and real.
2. **Coarse target classes (driver and passenger in `drive`, bus and rail in `public transport`).** The source's
   choice, documented in the definition; no finer code in the file. Inherent: name in the notes (already there for
   `drive`; `public transport`'s merge is not written). Option: add "public transport includes bus, rail, Underground
   and tram (mixed-mode trips take the mode of the longest distance, Hillel 2.1.1)" to the decoding bullet; low
   stakes.
3. **Trip-level, not tour-level.** A practitioner's activity-based model chooses a tour mode and makes the trips of a
   tour consistent; the shipped rows are independent trips without the chain. Day context adds 0.004 log loss (7 of
   9 windows); no change needed, and the person's other trips' modes are labels, so they cannot be features.

Nothing else found: the inputs, the label timing, the split and the metric match the decision.

**Sources**

- Hillel, Elshafie, Jin (2018), Proc. ICE Smart Infrastructure and Construction 171(1):29-42, doi 10.1680/jsmic.17.00018
  (text of Hillel et al. 2018 as read in the first round, the source itself; 2.1.1 mode classes, 2.2 use case and
  split, 2.2.2 metrics).
- EPFL case study CS_LPMC.pdf (codebook, via the definition's notes).
- Practice: trip-based vs activity-based (joint-tour, tour-mode) demand models, from general knowledge of the field;
  not re-read for this report.
- Rules: USE-1, USE-5, USE-8, USE-10 (`use_case.md`); MET-1, MET-5, MET-6, MET-8, MET-16, MET-18 (`metrics.md`).

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include with small changes.** Real, well-known revealed-preference mode-choice task with clear signal; the temporal split keeps whole households on one side. What is left is documentation and a few feature choices, not leaks.

**Checked.** Clean-room table compared row by row with the public source (https://transp-or.epfl.ch/data/lpmc.dat, 81,086 rows) and the source's technical report; LightGBM.

- Data is what it claims: LTDS trip diaries April 2012 – March 2015, 17,616 households, 31,901 people (report says 31,954). All 81,086 rows match; target walk 14,268, cycle 2,405, public transport 28,605, drive 35,808. Every household travels on a single date, so date windows never split a household.
- Use case: planners predict mode choice from each mode's predicted times and costs ("to predict how people will react to changes to the transport network"). Times/costs from an online journey planner run for all four modes; cost model adds fares, fuel, congestion charge. Nothing describes the outcome.

| Setup | Log loss | Accuracy | AUC (OvR) |
|---|---|---|---|
| Class-share baseline | 1.11–1.17 | 0.41–0.46 | – |
| 9 quarterly windows 2013 Q1–2015 Q1 (expanding) | 0.58–0.75 | 0.74–0.79 | 0.86–0.90 |
| Train 2012/13–2013/14, test 2014/15 (author's talk) | 0.660 | 0.763 | 0.873 |
| Logistic regression, same split | 0.666 | 0.751 | 0.874 |
| Random 5-fold by row | 0.514 | 0.806 | 0.924 |
| 5-fold grouped by household | 0.630 | 0.770 | 0.878 |
| Distance only | 0.963 | 0.541 | – |
| Without `party_*` columns | 0.686 | 0.743 | 0.862 |

**Concerns, most serious first**
1. **Licence not stated** (download page, report only ask to cite Hillel et al. 2018; survey is TfL's). Confirm terms.
2. **Grouping holds by accident.** Random row split gains 0.12 log loss over household-grouped; temporal split safe only because each household is surveyed on one day. Say so; keep `household_id`; never allow a random-row split.
3. **`party_*` columns built, not in source.** Rebuilt exactly (household, start time, distance); no target use, but rely on co-travellers' diary entries a planner would not have for a new trip; ~15% of gain, 0.026 log loss. Document or drop for a planning use case.
4. **Dropped fields:** `day_of_week`, source `survey_year`; the task description unclear whether `travel_date` is an input. Add `day_of_week`, state `travel_date` is split key only.
5. **Smaller:** "drive" includes car passengers (children aged 9); 110 exact duplicate rows (joint trips); first window trains on 21,911 rows; survey weights not supplied; widely used in mode-choice ML papers; value ranges plausible (ages 5–99, distances 77 m – 41 km).

**Could not check:** original paper (UCL copy HTTP 500); licence; exact window definition (assumed calendar quarters, expanding); no training weight named.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

Verdict: no exploit beats an honest model by more than noise; the task cannot be gamed in any useful way.

Baselines (mean log loss over 9 windows, lower is better): untuned LightGBM with date as a number 0.6365; honest LightGBM without the date column, 400 trees, lr 0.03 (H) 0.6108. Noise column: untuned 0.6338-0.6359 (spread ~0.003), H 0.6105 (~0.0003).

| # | Exploit | Honest (untuned / H) | Exploited (untuned / H) | Gain vs H (per window range) | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Whole-day trip chain of the traveller rebuilt from (date, age, sex, licence, car ownership, fuel, fare, bus scale): trips that day, rank, max/sum distance, return-trip pair, household size | 0.6365 / 0.6108 | 0.6264 / 0.6091 | 0.0018 (-0.0045..+0.0086) | Partly: earlier trips yes, later trips no | none needed |
| 1b | Same, earlier trips only (honest) | 0.6365 / 0.6108 | 0.6329 / 0.6090 | 0.0019 | Yes | - |
| 2 | Row position (global, within day) | 0.6365 / 0.6108 | 0.6329 / 0.6229 | -0.012 (hurts) | No | none needed |
| 3 | Format features (last digits, seconds fractions, cents, string length) added | 0.6365 / 0.6108 | 0.6351 / 0.6116 | -0.0008 | - | none |
| 3b | Format features alone | prior ~1.0 | 1.055 | none (no signal) | - | - |
| 4 | Test-set smoothing of predictions across one traveller's trips (a=0.3/0.6/1.0) | 0.6108 | 0.636 / 0.710 / 0.851 | worse | No | - |
| 5 | Exact copies of test rows in training (no date) | - | 0 in every window | - | - | - |

Flaws that hurt an honest model: none in the training rows. Training on the last 365 days only is worse (0.6322 vs 0.6108). The date column, used as a number, costs the untuned model 0.023 (0.6365 to 0.6133 without it); that is a modelling choice (a tree puts all test rows in the latest-date leaf), not a task flaw.

Findings:
- Traveller groups: all trips of a person and a household fall on one survey day (0 persons span two dates in the source), so the date-window split keeps every household on one side. The cross-fold household leak known for this data (Hillel et al.: up to 96% of trip-wise validation trips have a matching training trip) does not occur here. The feature key recovers persons at 98% purity; one person's trips share a mode 92.5% of the time, but without test labels this gives only 0.002 over H, and the later-trip part adds nothing over earlier trips.
- Row order: the kit is sorted by date and shuffled within the day (next-row same-person rate 3%); position does not help.
- Train-vs-test classifier without the date: AUC 0.67-0.71. Probably fare and fuel prices that change over time (cost_transit, cost_driving_fuel); a deployed model has the current prices, so this is drift, not a leak.
- Source lookup: every kit row matches lpmc.dat on start time, age, sex, distance, traffic percent and date (recovers household/person/trip ids); works, not ranked. The preparation dropped the ids, split survey year/month/day into one date, and shuffled within the day; 7 rows differ in cost_transit from the source match (possibly ambiguous matches).

Not checked: whether the duration and cost columns (computed afterwards from a routing service for the recorded origin/destination and start time) differ from what a deployed router would give; I treat them as known at the prediction point.

Sources: https://transp-or.epfl.ch/data/lpmc.dat, https://discovery.ucl.ac.uk/10174117/ (Hillel et al., New perspectives on the performance of ML classifiers for mode choice prediction).

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

**Verdict**

Eight of the ten decisions follow their precedents. Two consistency questions, both small, and neither one changes
the verdict:

1. The committed text of the LEAK-10 service-output clause, test (1), is narrower than the curator's decision, and the
   dataset fails it as written: origin and destination are not features of the row.
2. The residual co-traveller channel is labelled `Potential leak, kept on purpose (LEAK-9)`. On
   slf_avalanche_danger_level, three days later, the same curator called a channel read from the other test rows "out
   of the protocol, not a leak kept on purpose".

**Decision by decision**

| # | Decision (date, curator) | Closest precedents | Result |
|---|---|---|---|
| 1 | Journey-planner level of service kept under the amended LEAK-10 clause (2026-12-09, Andrej, issue 3 D) | distribution_transformers (2026-10-21, Lennart): late look-ups with a possible gain dropped; perth_house_prices `NEAREST_SCH_RANK` kept because the effect is nil; rossmann (2026-11-10, Andrej) and zillow/melbourne (2026-10-21): late values blanked where they can be located; sberbank district statistics (2026-11-11, Andrej): kept with a note | **Consistent, done as an amendment.** LEAK-10 is a Must, so an amendment and not an exception is the right route (principles, "Exceptions and amendments"). The clause excludes look-ups about the unit itself, which sets it apart from distribution_transformers and tunisian `CTR_CESSAT`. **But see consistency question 1:** the clause's test (1) as committed does not fit this dataset. |
| 1b | Post-amendment sweep | Every LEAK-10 fix or exclude decision in the register (59 entries) | **No reopening needed.** None of them rests on a value that a service computed later from fixed inputs. They are look-ups about the unit, observations (aeolus weather), or post-outcome counts. |
| 1c | Tariff kept as one later read with a note, not repaired | rossmann (2026-11-10, Andrej): competitor shown only from its opening month; perth: stations blank before opening; zillow/melbourne: located late cells blanked | **Departs with a reason that can be stated, and I think a reasonable one.** The data shows a dated tariff change that could be located: `cost_driving_ccharge` is 10.5 on all 8,272 charged trips, and 6,102 of them (73.8%) predate 16 June 2014. Single full-fare bus trips cost 1.50 in all three years (9,455 / 9,383 / 8,916). A repair would only rescale a constant within each period. In rossmann and perth, the late read put a value on rows where none existed. Optional wording for the note: name the June 2014 date and the 6,102 trips. No reflection prompt: the clause names "a tariff table" as in scope. |
| 2 | Party columns built from (household, date, start time, distance); key dropped; protocol line kept (2026-12-09, Andrej, issue 4 E) | kepler_dr24_tce_vetting (2026-12-09, Andrej): sibling summaries computed in `_clean` over all rows of the star, labelled or not, with `context="none"`; spanish_motor (2026-11-09), loan_default_prediction_imperial_college (2026-11-10), rain_in_australia (2026-11-27), bank_marketing (2026-11-08): protocol lines | **Consistent with kepler**, decided the same day: the context the actor reads off the group's other rows is shipped as features, each computed within one group, and the group never crosses a split. LEAK-29 does not apply, because no statistic runs over all rows. slf_avalanche's station make-up (2026-12-12) was left out of the protocol instead. What sets that case apart: a data-collection artefact there, against company the traveller knows here. No temporal dataset declares `Grouping.context`, so a protocol line in the text is the house form. |
| 2b | Label of the residual channel (averaging within a party, 0.0008) | slf_avalanche_danger_level (2026-12-12, Andrej, issue 2 B): "the protocol line instead of the leak note"; rain_in_australia, kepler, bias_correction and 8 more: protocol line only; spanish_motor, loan_default and 8 more: `Potential leak, kept on purpose (LEAK-9 ...)` | **Departs from the newest precedent without a stated reason.** See consistency question 2. |
| 3 | Horizon: nine two-month windows, no gap, chosen to reach the count because the source names no refit cadence (2026-11-30, Andrej) | sberbank (2026-11-19, Andrej): nine one-month windows, "the seven months were a benchmark's test period, not a refit cadence"; pkdd_15 (2026-11-11, Lennart), fugaku (2026-11-23, Andrej), phreshphish (2026-11-26, Andrej): no cadence, so the length is assumed | **Consistent.** The source's yearly test is one held-out evaluation, as with sberbank's seven months, so SPLIT-15's "never shortened to reach the count" is not breached. Every window trains on 52.4% or more (SPLIT-14). One weak point: the supporting "a model a year stale scores within 0.0025" is a score over four test quarters, and SPLIT-15/SPLIT-21 want windows argued from statistics. The decision does not rest on it (the cadence argument carries it), so I raise no item. |
| 4 | `time_newest_period_short` accepted as a season (2026-11-30) | sberbank (2026-11-11, Lennart, cross-dataset item A) | **Consistent:** March is a fieldwork low in all three years. |
| 5 | Licence: ship with the CC BY 4.0 article plus EPFL's "for research" (2026-11-30, issue 2 A) | pump_it_up (2026-12-01, Andrej): licence kept as a note; slf_avalanche (2026-12-09); EV-4 (Must) | **Consistent.** The two EV-4 excludes in the register (the Tanzania pair) were duplicate decisions, not licence calls. |
| 6 | Metric `log_loss`, the source's NLL (2026-12-09) | source metric first (MET rules; sberbank CC 2026-10-21) | **Consistent.** |
| 7 | Split temporal on the travel date, leaf L-ORDER.windows, households never crossing a window | survey siblings on the same leaf: anes_voting_2026, nhanes_dxa_body_fat, nhamcs_ed_death_after_triage | **Consistent.** Every household sits on one day, so SPLIT-13 holds without a group split. |
| 8 | Ids dropped, `household_id` treated as a copy of the date (Spearman 0.99999) | LEAK-10 Cases: pointing ids that encode the observation date (sdss_17 `plate`) | **Consistent.** |
| 9 | 110 feature-identical duplicate rows of shared trips kept; 1,028 out-of-rule congestion charges kept (CLEAN-5) | LEAK-42 verdicts (distinct units, same side of every split) | **Consistent.** |

No drift and no third exception found. LEAK-10 has been amended four times, each time by an amendment, never by an
exception.

**Consistency question 1**

**Should the LEAK-10 service-output clause say "known at the prediction point" for its first test, since the dataset
it was written for queries origin and destination, which it does not ship?**

**Problem:**
- The committed clause, test (1), reads "every input of the query is a feature of the row or a constant of the
  service". The definition's note states it as "every input of the query is known before the trip: origin,
  destination, weekday and start time". The file has no origin or destination (the definition's own `PARTY_KEY`
  comment says so). So, as the rule is written, this dataset fails the test it is the Cases row for.
- The 2026-12-01 Assessment drafted the test as "every query input known at the prediction point", and the CC of
  2026-12-09 decided it in that form. The committed rule text is narrower than the decision.
- The clause also says "one that cannot be checked puts the value back under the clauses above". A strict reader
  would then drop the columns under clause 2, as on distribution_transformers.

| Option | What | Pro | Con |
|---|---|---|---|
| a | Reword test (1): "every input of the query was known at the prediction point (a feature of the row, a constant of the service, or a field the source holds but does not ship, such as a trip's origin and destination), and none was recorded after it" | Matches the 2026-12-09 decision and its Cases row; nothing in the dataset changes | A second edit to a Must in two weeks |
| b | Keep the wording; the note states that origin and destination are an unshipped input, as a recorded departure | No rule edit | A Must has no exceptions (principles), so this is not available as an exception |
| c | Keep the wording and apply it: the columns fall back under clause 2 | The rule as written | Costs 0.071 log loss on every window and removes the planner's inputs; reverses issue 3 D |

**Recommendation:** (a). It writes down what was decided.

Footnotes: LEAK-10 (service-output clause, Must); principles.md "Exceptions and amendments".

**Consistency question 2**

**Should the co-traveller bullet be a protocol line rather than a `Potential leak, kept on purpose (LEAK-9)` note, as
on slf_avalanche_danger_level?**

**Problem:**
- With the party columns, the only channel left is reading the other test rows (averaging within a party, 0.0008 log
  loss). The protocol line already forbids it.
- slf_avalanche_danger_level (2026-12-12, Andrej, issue 2 B, "Keep all rows; the protocol line instead of the leak
  note") decided that a signal counted from the other test rows "is out of the protocol, not a leak kept on purpose".
  This dataset carries the other label for the same kind of channel.
- The house practice is split. 10 definitions use the `Potential leak` label for LEAK-9, including the two this
  definition cites (spanish_motor, loan_default_prediction_imperial_college). 11 use the protocol line alone
  (rain_in_australia, kepler, bias_correction and others).

| Option | What | Pro | Con |
|---|---|---|---|
| a | Rewrite the bullet as a protocol line (the numbers stay) and drop the `Potential leak` label, as on slf | Follows the curator's newest call; the channel is outside the protocol | Differs from the two precedents the bullet cites |
| b | Keep it as it is; record that the label follows spanish_motor and loan_default | No edit | Leaves the same curator's two calls three days apart worded differently |
| c | A cross-dataset item to settle the label for all 21 definitions | One form everywhere | Larger scope than this dataset |

**Recommendation:** (a) for this dataset. Offer (c) only if the curator wants the 20 others aligned.

Footnotes: LEAK-9 (Should); leak_checks.md Cases LEAK-9 rows.

**Sources**

- Rules: `leak_checks.md` (LEAK-9, LEAK-10 and its Cases rows, LEAK-27 to LEAK-30), `splits.md` (SPLIT-12 to SPLIT-21), `principles.md`.
- Precedent records: kepler_dr24_tce_vetting, slf_avalanche_danger_level, sberbank_housing_market_forecasting, fugaku_hpc_job_failure, pkdd_15_taxi_trip_time_prediction_ii, perth_house_prices, rossmann_store_sales, pump_it_up_tanzania_water_points (CC lines) and their definitions.
- Clause commit: ec7f368b ("LEAK-10 service-output clause").
- Tariff counts: a value count on `lpmc.dat` (output in this report, table row 1c).

</details>
