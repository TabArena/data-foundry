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
            "ownership, and the straight-line distance with each mode's journey-planner duration, interchanges, "
            "fares, fuel and congestion-charge cost."
        ),
        split=(
            "Later trips: nine two-month windows from October 2013 to March 2015, each tested on a model trained on "
            "every earlier survey day; a household's trips share one day, so it never sits on both sides."
        ),
        changes=(
            "We dropped the trip, household, person and trip-number ids and replaced the survey year and the date "
            "parts by one travel date."
        ),
        fit="direct",
        fit_reason=(
            "The source built the data for this simulation and tests on a later survey year itself. The times and "
            "costs come from a journey planner queried years after the trips, as a planner's model would read them."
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
          0.99999 with the date, so a copy of the time), `person_n` and `trip_n` (the person within the household and
          the trip within the person; the codebook calls both ids).
        - Time: `travel_year`, `travel_month` and `travel_date` (day of month) are combined into one date,
          `travel_date`, the split's time column and a feature (the planner knows the day it simulates). `survey_year`
          (April to March) and `day_of_week` follow from it and are dropped. `start_time` stays: hours from midnight
          (16:45 is 16.75).
        - Codes decoded by the codebook (CLEAN-12, CLEAN-25): the target `travel_mode` (walk, cycle, public transport,
          drive; drive includes car passenger, taxi, van and motorbike, Hillel et al. 2018, 2.1.1), `purpose`,
          `fueltype`, `faretype`, and `car_ownership` as an ordered scale. `female` and `driving_license` are 0/1 flags
          (categorical); `bus_scale` stays a number (the share of the full bus fare paid: 0, 0.5, 1).
        - Potential leak, kept on purpose (LEAK-10, read after the outcome): the level-of-service columns (`dur_*`,
          `pt_interchanges`, `cost_*`, `driving_traffic_percent`) are not observed: Google's directions API was
          queried for each trip's weekday and start time "two weeks after the request" (Hillel et al. 2018, 2.1.4),
          so they describe the network and timetables of the query date (the paper suggests about 2016-17), not of
          the trip's day, and the fares and costs come from a cost model run after June 2014: the congestion charge
          is 10.5 GBP, the Auto Pay rate from June 2014, on every charged trip, the 2012-13 trips included, and the
          full single bus fare is 1.50 on all 26,575 such trips. So one later tariff and network stand for all three
          years; the data does not show that they did not change. Kept because the values are a model output that
          does not depend on the chosen mode and are what a planner's model reads (as for sberbank's district read
          and house_sales). Effect: no window tests a response to a price or network change. Revisit if dated
          level-of-service data is found.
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
        - Potential leak, kept on purpose (LEAK-9, an evaluation leak): test rows reveal co-travellers. 32.5% of the
          trips share date, start time and distance with another trip (household members travelling together; 99.7%
          of such groups share one mode), and the date with the traveller's profile rebuilds persons and households.
          A method that groups the unlabelled test rows this way lowers log loss from 0.638 to 0.607 (0.024 to 0.035
          per split, noise ±0.0025; tuned LightGBM, measured on the six quarterly windows used before 2026-11-30); no
          label crosses the split. Each test trip is
          predicted from the training rows and its own features only; no feature or model step may use other test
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
        one side. Protocol (LEAK-9): each test trip is predicted from the training rows and its own features only; no
        feature or model step may use other test rows (they reveal co-travellers and households), and a method that
        reads them is called out and not benchmarked.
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
