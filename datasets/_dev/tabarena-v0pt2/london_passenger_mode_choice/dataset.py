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
            "A transport planner at Transport for London simulates future trips under changes to the network and "
            "prices: each trip's mode is drawn from the model's probabilities, so the planner needs calibrated "
            "probabilities for trips of later survey days (Hillel et al. 2018)."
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
            "The source built the data for this simulation and tests on a later survey year itself. The times and "
            "costs come from a journey planner queried years after the trips, as a planner's model would read them. "
            "The party is rebuilt from the household, date, start time and distance, and taken as known when the "
            "mode is chosen."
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
          crosses any of the nine windows. Taken as known when the mode is chosen: the traveller knows the company,
          and activity-based models fix joint tours before mode choice; the source predicts one trip at a time and
          does not say, and company and mode can be one decision (a parent driving a child is `drive` for both).
          LightGBM (300 trees, learning rate 0.05, month for the date) on the nine windows: log loss 0.609 (0.554 to
          0.677) with the columns, 0.642 without, better on 9 of 9 windows by 0.020 to 0.041.
        - Time: `travel_year`, `travel_month` and `travel_date` (day of month) are combined into one date,
          `travel_date`, the split's time column and a feature (the planner knows the day it simulates). `survey_year`
          (April to March) and `day_of_week` follow from it and are dropped. `start_time` stays: hours from midnight
          (16:45 is 16.75).
        - Codes decoded by the codebook (CLEAN-12, CLEAN-25): the target `travel_mode` (walk, cycle, public transport,
          drive; drive includes car passenger, taxi, van and motorbike, Hillel et al. 2018, 2.1.1), `purpose`,
          `fueltype`, `faretype`, and `car_ownership` as an ordered scale. `female` and `driving_license` are 0/1 flags
          (categorical); `bus_scale` stays a number (the share of the full bus fare paid: 0, 0.5, 1).
        - Potential leak, kept on purpose (LEAK-10, read after the outcome; kept under its clause for values a service
          computes later from inputs fixed at the prediction point, the curator's call of 2026-12-09, review issue 3
          D): the level-of-service columns (`dur_*`,
          `pt_interchanges`, `cost_*`, `driving_traffic_percent`) are not observed: Google's directions API was
          queried for each trip's weekday and start time "two weeks after the request" (Hillel et al. 2018, 2.1.4),
          so they describe the network and timetables of the query date (the paper suggests about 2016-17), not of
          the trip's day, and the fares and costs come from a cost model run after June 2014: the congestion charge
          is 10.5 GBP, the Auto Pay rate from June 2014, on every charged trip, the 2012-13 trips included, and the
          full single bus fare is 1.50 on all 26,575 such trips. So one later tariff and network stand for all three
          years; the data does not show that they did not change. The clause's three tests: (1) every input of the
          query is known before the trip: origin, destination, weekday and start time (Hillel et al. 2018, 2.1.4),
          none recorded after it; (2) the service holds no record of the trip, the traveller or the household, so no
          row's own mode can reach the value; (3) the only path from outcomes to the later network and tariff is
          aggregate (routes and fares changed in response to demand over all travellers). Query date: about 2016-17;
          what changed since the trips: the congestion charge (June 2014), the fares and the network. Effect: no
          window tests a response to a price or network change. Revisit if dated level-of-service data is found.
        - Note: the source says the congestion charge is ignored on weekends, bank holidays and outside its hours
          (Hillel et al. 2018, 2.1.3.2), yet 1,028 of the 8,272 charges break that rule (981 Saturday trips, 34
          weekday trips starting at 22:00 or later, 13 trips between 25 December and 1 January), 1.3% of the rows,
          in every survey year. Not tied to the class (public transport is 67% of the wrong charges and 74% of all
          charges); kept as published (CLEAN-5).
        - Note: `fueltype` is the household's vehicle: "average car" for every trip of a household without a car
          (61.7% of those by public transport) and for 1,537 trips of car-owning households (fuel unknown), so it
          overlaps with `car_ownership`.
        - Duplicates: no two trips share every raw column, but 219 trips in 109 sets share every feature (110 exact
          duplicate rows once the ids are dropped). Each set is two or three people of one household with the same
          age, sex, licence and fares making the same trip on the same day (a shared trip), always by the same mode.
          Kept: they are distinct trips, and a household's trips are on one side of every split.
        - Potential leak, kept on purpose (LEAK-9, an evaluation leak), mostly closed by the party columns: 32.5% of
          the trips share date, start time and distance with another trip (household members travelling together;
          99.7% of such groups share one mode). Before the party columns, a method that read the party's size and ages
          from the unlabelled test rows lowered log loss by 0.028 (0.023 to 0.037 per window; LightGBM on the nine
          windows). With them, the same reading gains 0.001 (-0.006 to 0.007), and averaging the predictions within a
          party gains 0.0008 (0.0005 to 0.0012, better on 9 of 9 windows); no label crosses the split. Each test trip
          is predicted from the training rows and its own features only; no feature or model step may use other test
          rows, and a method that reads them is called out and not benchmarked (as for
          spanish_motor_insurance_coverage_level_2022_2024 and loan_default_prediction_imperial_college).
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
            "2015), and March 2015's mode shares lie between those of 2013 and 2014, so the short newest period is a "
            "season, not a cut."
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
        one side, and so is each party (the shared trips the four party columns describe). Protocol (LEAK-9): each
        test trip is predicted from the training rows and its own features only; no feature or model step may use
        other test rows (they reveal the party's trips and households; with the party columns, averaging predictions
        within a party gains 0.0008 log loss), and a method that reads them is called out and not benchmarked.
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
