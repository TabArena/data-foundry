---
unique_name: london_passenger_mode_choice
name: London Passenger Mode Choice (LPMC)
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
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

## Review

**Outcome:** added; ship. 81,086 London trips of 2012-2015 with the mode each traveller took, the times and costs of
all four modes and the party each trip belongs to, tested on nine two-month windows (Oct-Nov 2013 to Feb-Mar 2015,
decided 2026-11-30) and scored by log loss, the source's own metric. Validity: a direct fit to the planner's simulation
the source built it for; no label crosses the split and every household sits on one date; the late-read
journey-planner values stay under the late-read rule's new clause for values a service computes from inputs fixed
before the trip (issue 3, D); the party is built from household, date, start time and distance and described on
every trip (issue 4, E), which leaves 0.0008 log loss to the protocol line. Value: LightGBM 0.609 against 1.140 for
the class shares (logistic regression 0.650). Quality: about 1,000 wrong congestion charges noted, four wrong
sentences fixed. The data file's licence ships with its note (issue 2, A).

**Main points:** Nothing open. Settled: nine two-month windows (H, B), the licence note (2, A), the journey-planner
columns under the amended late-read rule (3, D), and the party columns on every trip (4, E). Signed off 2026-12-09:
the declared metric (log loss) and split (nine two-month windows); verdict ship.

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

**Review panel:** ship after changes (mediator). Claim audit: 42 claims, 35 hold, none refuted on substance, 3 wording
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
