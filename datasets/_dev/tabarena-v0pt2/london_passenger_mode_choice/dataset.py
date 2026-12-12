"""Curated dataset definition for `london_passenger_mode_choice` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    decode,
    drop_columns,
)

# The codebook of the case study (CS_LPMC.pdf, Table 1).
CODE_LABELS = {
    "travel_mode": {1: "walk", 2: "cycle", 3: "public transport", 4: "drive"},
    "purpose": {
        1: "home-based work",
        2: "home-based education",
        3: "home-based other",
        4: "employer's business",
        5: "non-home-based other",
    },
    "fueltype": {
        1: "petrol car",
        2: "diesel car",
        3: "hybrid car",
        4: "petrol LGV",
        5: "diesel LGV",
        6: "average car",
    },
    "faretype": {1: "full fare", 2: "16+", 3: "child", 4: "disabled", 5: "free"},
    "car_ownership": {0: "no cars", 1: "fewer cars than adults", 2: "one or more cars per adult"},
}
ORDINAL_LEVELS = {"car_ownership": ["no cars", "fewer cars than adults", "one or more cars per adult"]}

PARTY_KEY = ["household_id", "travel_date", "start_time", "distance"]
"""The trips of one shared trip (a party): one household, date, start time and straight-line distance. The file has
no origin or destination; adding four routed durations to the key changes 39 of 11,436 parties."""

PARTY_CHILD_AGE = 16
"""Members younger than this count as children in `party_under_16`."""


class LondonPassengerModeChoice(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which mode, walking, cycling, public transport or driving, does a London resident take for a trip, given "
            "who they are and the times and costs each mode would have had?"
        ),
        use_case=(
            "A transport planner at Transport for London simulates future trips under network and price changes with "
            "an activity-based model, whose joint-travel step fixes who travels together before each trip's mode is "
            "drawn from the model's probabilities, so the planner needs calibrated probabilities for later survey "
            "days. The score covers one network and tariff; a price or network response is not tested."
        ),
        row=(
            "One trip of one person on their household's single survey day of the London Travel Demand Survey, April "
            "2012 to March 2015 (81,086 trips of 31,954 people in 17,616 households)."
        ),
        predicted="The mode the traveller used for the trip, as reported in the travel diary (four classes).",
        known=(
            "The trip's date, start time and purpose, the traveller's age, sex, licence, fare type and household car "
            "ownership, the party travelling together (how many, the youngest age, children under 16, licence "
            "holders), and the straight-line distance with each mode's journey-planner duration, interchanges, "
            "fares, fuel and congestion-charge cost."
        ),
        split=(
            "Later trips: nine two-month windows from October 2013 to March 2015, each tested on a model trained on "
            "every earlier survey day; a household's trips share one day, so it never sits on both sides."
        ),
        changes=(
            "We dropped the trip, household, person and trip-number ids, replaced the survey year and the date "
            "parts by one travel date, and added four columns on the party each trip belongs to (household members "
            "on the same date, start time and distance)."
        ),
        fit="direct",
        fit_reason=(
            "The source built the data for the simulation's per-trip mode choice and tests on a later survey year. "
            "The times and costs come from a journey planner queried years later, as a planner's model reads them; "
            "no window tests a price scenario. The party columns are our addition, not the source's: the party is "
            "taken as known at mode choice, and 40% of their gain is on solo trips."
        ),
    )

    # Dataset
    unique_name = "london_passenger_mode_choice"
    domain = "social science"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1680/jsmic.17.00018",
            license="CC BY 4.0",
            year="2018",
            bibtex="""
                @article{hillel2018recreating,
                  title = {Recreating passenger mode choice-sets for transport simulation: A case study of London, UK},
                  author = {Hillel, Tim and Elshafie, Mohammed Z. E. B. and Jin, Ying},
                  journal = {Proceedings of the Institution of Civil Engineers - Smart Infrastructure and Construction},
                  volume = {171},
                  number = {1},
                  pages = {29--42},
                  year = {2018},
                  doi = {10.1680/jsmic.17.00018},
                }
            """,
        ),
        Source(
            role="copy",
            platform="Other",
            name="EPFL Transport and Mobility Laboratory, choice data (lpmc.dat)",
            url="https://transp-or.epfl.ch/data/lpmc.dat",
            license="research use (the page: 'choice data sets that can be used for research'; cite Hillel et al. 2018)",
            files=("lpmc.dat",),
        ),
    )
    data_tags = ()
    split_leaf = "L-ORDER.windows"
    download_description = """
        mkdir -p local-data-warehouse/london_passenger_mode_choice && cd local-data-warehouse/london_passenger_mode_choice
        wget https://transp-or.epfl.ch/data/lpmc.dat
        wget https://transp-or.epfl.ch/documents/technicalReports/CS_LPMC.pdf   # the codebook, not read by the code
    """
    curation_comments = """
        We start with lpmc.dat (tab-separated, 81,086 trips, 32 columns, file of 2019-10-24) from the choice-data page
        of EPFL's Transport and Mobility Laboratory, the processed London Travel Demand Survey (LTDS) data of Hillel et
        al. (2018); the codebook is the case study CS_LPMC.pdf. It is the only data file of the release.

        - Prediction point: a planner simulates a trip of a later day; the trip's origin, destination, date, start
          time and purpose and the traveller's profile are given, and each mode's level of service is read from a
          journey planner. The mode is what the diary reports for that trip.
        - Dropped identifiers: `trip_id` (the row number), `household_id` (issued in survey-date order, Spearman
          0.99999 with the date, so a copy of the time; read first for the party below), `person_n` and `trip_n` (the
          person within the household and the trip within the person; the codebook calls both ids).
        - Party (the curator's call, 2026-12-09, review issue 4 E: "Trip id built, party columns on every trip"):
          the trips of one household on the same date, start time and straight-line distance are one shared trip
          (the file has no origin or destination; adding four routed durations to the key changes 39 parties). The
          key is built in `_clean` and dropped (a group id is no feature); four columns describe the party on every
          trip, each computed within that party only: `party_travellers` (1 to 7), `party_youngest_age`,
          `party_under_16` and `party_licence_holders` (a lone traveller's own values). 11,436 parties of 2 to 7 trips
          (8,906 of 2, 1,768 of 3, 762 of 4 to 7) hold 26,348 trips (32.5%); none holds one person twice, and none
          crosses any of the nine windows. 99.4% of parties share one mode (99.5% of member pairs, against 97.2% of
          the shared trips in Hillel et al. 2020, which had the true origins and destinations); without origins and
          destinations the file cannot tell whether the key marks one vehicle or only tighter pairs. The party is our
          addition and assumption, not the source's: the source's simulation predicts one trip at a time and does
          not hold it. It is taken as known when the mode is chosen, as an activity-based model's joint-travel step
          fixes it before mode choice (the curator's call, 2026-12-12, review issue 5 E); company and mode can be one
          decision (a parent driving a child is `drive` for both). LightGBM (300 trees, learning rate 0.05, month for
          the date) on the nine windows: log loss 0.609 (0.554 to 0.677) with the columns, 0.642 without, better on 9
          of 9 windows by 0.020 to 0.041; 40% of the gain is on trips with no co-traveller (`party_travellers` 1).
        - Time: `travel_year`, `travel_month` and `travel_date` (day of month) are combined into one date,
          `travel_date`, the split's time column and a feature (the planner knows the day it simulates). `survey_year`
          (April to March) and `day_of_week` follow from it and are dropped. `start_time` stays: hours from midnight
          (16:45 is 16.75).
        - Codes decoded by the codebook (CLEAN-12, CLEAN-25): the target `travel_mode` (walk, cycle, public transport,
          drive; public transport merges bus, rail, Underground and tram, and drive includes car passenger, taxi, van
          and motorbike, Hillel et al. 2018, 2.1.1), `purpose`,
          `fueltype`, `faretype`, and `car_ownership` as an ordered scale. `female` and `driving_license` are 0/1 flags
          (categorical); `bus_scale` stays a number (the share of the full bus fare paid: 0, 0.5, 1).
        - Potential leak, kept on purpose (LEAK-10, read after the outcome; kept under its clause for values a service
          computes later from inputs fixed at the prediction point, the curator's call of 2026-12-09, review issue 3
          D): the level-of-service columns (`dur_*`,
          `pt_interchanges`, `cost_*`, `driving_traffic_percent`) are not observed: Google's directions API was
          queried for each trip's weekday and start time "two weeks after the request" (Hillel et al. 2018, 2.1.4),
          so they describe the network and timetables of the query date (the paper does not date the queries; it was
          submitted in October 2017), not of the trip's day, and the fares and costs come from a cost model run after
          June 2014: the congestion charge is 10.5 GBP, the Auto Pay rate from 16 June 2014, on every charged trip,
          the 6,102 charged trips before that date included, and the full single bus fare is 1.50 on all 27,754
          single full-fare bus trips. So one later tariff and network stand for all three years; the data does not
          show that they did not change. The clause's three tests: (1) every input of the query is known before the
          trip: origin, destination, weekday and start time (Hillel et al. 2018, 2.1.4), none recorded after it; (2)
          the service holds no record of the trip, the traveller or the household, so no row's own mode can reach the
          value; (3) the only path from outcomes to the later network and tariff is aggregate (routes and fares
          changed in response to demand over all travellers). Query date: not given (before October 2017); what
          changed since the trips: the congestion charge (June 2014), the fares and the network. Effect: no
          window tests a response to a price or network change; fuel cost is close to a rescaled distance, and
          doubling it raises the predicted drive share on 6 of 9 windows. Revisit if dated level-of-service data is
          found.
        - Note: the source says the congestion charge is ignored on weekends, bank holidays and outside its hours
          (Hillel et al. 2018, 2.1.3.2), yet at least 1,030 of the 8,272 charges break that rule (981 Saturday trips, 34
          weekday trips starting at 22:00 or later, 15 trips of Christmas week), 1.3% of the rows,
          in every survey year. Not tied to the class (public transport is 67% of the wrong charges and 74% of all
          charges); kept as published (CLEAN-5).
        - Note: `fueltype` is set per person, not per household as the paper describes it: it differs within 614
          households (never within a person). "Average car" stands for every trip of a household without a car
          (61.7% of those by public transport) and for 1,537 trips of car-owning households (fuel unknown), so it
          overlaps with `car_ownership`.
        - Duplicates: no two trips share every raw column, but 219 trips in 109 sets share every feature (110 exact
          duplicate rows once the ids are dropped). Each set is two or three people of one household with the same
          age, sex, licence and fares making the same trip on the same day (a shared trip), always by the same mode.
          Kept: they are distinct trips, and a household's trips are on one side of every split.
        - Protocol (LEAK-9, an evaluation leak): 32.5% of the trips share date, start time and distance with another
          trip (household members travelling together; 99.4% of the parties share one mode), and the unlabelled test
          rows reveal each test trip's party, household and person-day. No label crosses the split. Before the party
          columns, reading the party's size and ages from the test rows lowered log loss by 0.028 (0.023 to 0.037 per
          window). With them, the remaining channels are small (LightGBM on the nine windows): the party context
          0.001; the household and person-day context rebuilt from the test rows 0.002, up to 0.006 with the true
          households (0.015 in one window); smoothing the predictions within a party 0.0008. Each test trip is
          predicted from the training rows and its own features only; no feature or model step may use other test
          rows, and a method that reads them is called out and not benchmarked (as for
          spanish_motor_insurance_coverage_level_2022_2024 and loan_default_prediction_imperial_college).
        - Note: ages start at 5 (the diaries cover people over 5), so `party_under_16` never counts a child under 5.
        - Note: 281 persons (about 670 trips, 0.8%) with a full rail fare and free buses cluster at ages 18, 35 and
          52, likely the source's defaults for missing values (Hillel et al. 2018, section 4, step (c)). Kept as
          published: their mode shares match their neighbours' (no class link); `party_youngest_age` inherits them.
        - Note: 10 trips of travellers aged 16 carry a driving licence (a provisional licence is legal at 16); kept.
        - Licence: the article is CC BY 4.0 and names the full dataset as its supplementary material; the EPFL
          file's own terms are "can be used for research"; the supplement's licence is unread (ICE blocks automated
          access).
        - Not in the release: the LTDS expansion factors (the case study: "Expansion factors are provided for using
          the data for forecasting, though are not provided with the LPMC") and trips outside London or by other modes
          (under 0.5%, dropped by the source).
    """

    # Task
    target = "travel_mode"
    problem_type = "multiclass_classification"
    metric = Metric.source(
        "log_loss",
        original="negative log-likelihood loss (NLL, cross-entropy), the paper's primary metric",
        reference="https://doi.org/10.1680/jsmic.17.00018",
    )
    temporal = Temporal(
        on="travel_date",
        splits=TemporalSplits(window=2, unit="months", n_windows=9, min_train_fraction=0.5),
    )
    accepted_check_warnings = {
        "time_newest_period_short": (
            "Decided (Andrej, 2026-11-30): every March is a fieldwork low (860 / 1,030 / 892 trips in 2013 / 2014 / "
            "2015), so the short newest period is a season, not a cut."
        ),
    }
    splits_comment = """
        Leaf L-ORDER.windows of the split tree (a survey; the use case predicts trips of later survey days; the travel
        date is recorded for every trip). The source tests a model trained on the first two survey years (April 2012 to
        March 2014) on the third (April 2014 to March 2015), "to emulate the use case of predicting future trips"
        (Hillel et al. 2018, 2.2). Windows of a survey year give two at most, the older on 33.9% of the trips, short of
        SPLIT-14's three. The source names no refit cadence (a planner re-estimates every few years), so the length is
        assumed, and with no cadence known the count decides (as for sberbank_housing_market_forecasting): nine
        two-month windows, signed off by the curator on 2026-11-30, from Oct-Nov 2013 to Feb-Mar 2015, each training on
        every earlier day (52.4% to 96.8% of the trips) and testing 2,623 to 5,330 trips. Every two-month pair of the
        year is tested, Oct-Nov, Dec-Jan and Feb-Mar twice, every training side holds every season, and the windows
        cover the source's own test year. The newest window (Feb-Mar 2015) is the smallest: every March is a fieldwork
        low. The window length sets the count, not the difficulty: a model trained on 12 months scores within 0.0025 log
        loss whether it predicts 0 or 4 quarters ahead (LightGBM 0.6776 to 0.6801, test quarters April 2014 to March
        2015). No gap: the diary records the mode on the travel day. Each household is surveyed on one day (Hillel et
        al. 2018, 2.1.1; true of all 17,616 households in the file), so a household's and a person's trips are always on
        one side, and so is each party (the shared trips the four party columns describe). Every test date lies after
        the training range; the date given to a model as a day count costs 0.030 log loss (LightGBM 0.642 against
        0.612 with the month, worse on 9 of 9 windows), and the model figures of this definition use the month. A
        household-grouped random split is optimistic by about 0.06 (LightGBM 0.558 against 0.618), from a cluster of
        day and area (SPLIT-29); a contemporaneous test (SPLIT-32) must group by day. Protocol (LEAK-9): each test trip
        is predicted from the training rows and its own features only; no feature or model step may use other test
        rows (they reveal the party's trips, households and person-days: with the party columns, the party context
        gains 0.001 log loss, the household and person-day context rebuilt from them 0.002, up to 0.006 with the true
        households, 0.015 in one window, and smoothing predictions within a party 0.0008), and a method that reads
        them is called out and not benchmarked.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / "lpmc.dat", sep="\t")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # One travel date from the parts; the survey year (April to March) and the weekday follow from it.
        df["travel_date"] = pd.to_datetime(
            {"year": df["travel_year"], "month": df["travel_month"], "day": df["travel_date"]}
        )
        df = drop_columns(df, ["travel_year", "travel_month", "survey_year", "day_of_week"])
        # The party: trips of one household on the same date, start time and distance are one shared trip (the file
        # has no origin or destination). Four columns describe it on every trip, each from that trip's party only; the
        # key itself is no feature and goes with the household id.
        party_id = df.groupby(PARTY_KEY, sort=False).ngroup()
        df["party_travellers"] = party_id.map(party_id.value_counts())
        df["party_youngest_age"] = df["age"].groupby(party_id).transform("min")
        df["party_under_16"] = (df["age"] < PARTY_CHILD_AGE).groupby(party_id).transform("sum")
        df["party_licence_holders"] = df["driving_license"].groupby(party_id).transform("sum")
        # Identifiers: the row number, the household (issued in date order), the person and trip numbers.
        df = drop_columns(df, ["trip_id", "household_id", "person_n", "trip_n"])
        # Codes to the codebook's words (CS_LPMC.pdf, Table 1).
        df = decode(df, CODE_LABELS)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=["purpose", "fueltype", "faretype", "female", "driving_license"],
            ordinal=ORDINAL_LEVELS,
            datetime=["travel_date"],
        )
