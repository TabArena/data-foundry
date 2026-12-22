"""Curated dataset definition for `fpa_fod_wildfire_cause_1m` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    Temporal,
    TemporalSplits,
    drop_columns,
)

MAP_SERVICE = "https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_FireOccurrenceCurrentEdition_01/MapServer/0"
"""The USFS map-service layer `Fire_FPA_FOD_7th_Fires` that serves the 7th edition (2,661,383 records)."""

N_RECORDS = 2_661_383
"""Records of the 7th edition ("Point and Vector Object Count: 2661383" in the layer's FGDC metadata)."""

PREPARED = "fpa_fod_7th_fires.parquet"

INFORM_LAYER = (
    "https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/InFORM_FireOccurrence_Public/FeatureServer/0"
)
"""NIFC's public layer of the interagency fire-occurrence system InFORM: for each fire record it serves, the date the
final fire report was approved (`FinalFireReportApprovedDate`, certified reports only) and the date the record was
created in the national system (`CreatedOnDateTime`). Read as served on 2026-12-04 (wildfires of 2019-2025); both dates
change as records are approved or uploaded again, so the snapshot is kept in the warehouse."""
INFORM = "inform_fire_reports.parquet"

REPORT_DELAY = pd.DateOffset(months=3)
"""When the national record holds a fire InFORM does not serve (all fires before 2019, the older systems' records):
its discovery date plus the 3-month gap, so the gap alone decides for it."""

UNDETERMINED = "Missing data/not specified/undetermined"
"""The value the general cause takes when the record names none: the unlabelled pool, not a class. It holds two
kinds of record: 418,586 fires the release classifies `Human` with no general cause (in the years before the 2020
standard, a reporter's "Miscellaneous") and 270,796 with no cause information at all; none is classified
`Natural`."""

OTHER = "Other causes"
"""The standard's residual class ("any wildfire that does not fit into the identified general or specific cause"),
since 2021 a recording convention of a few states' reports (the decision table): left out with the undetermined."""

LARGE_FIRE_SOURCES = ["IA-ICS209", "IA-MTBS"]
"""Records drawn only from the ICS-209 situation reports or the MTBS perimeters, which exist for fires that grew large:
4,038 and 220 records, whose cause is named only for 629 and 23 lightning fires and 2 power-line fires."""

START = pd.Timestamp("2005-01-01")
"""The first discovery date kept: the history a benchmark's million-fire train sample reaches back to anyway
(2004-2005), without the 1990s records, which leave the hour and the land owner unrecorded far more often."""

OWNER_MISSING = "MISSING/NOT SPECIFIED"
"""The land owner's code for an owner not recorded (CLEAN-10)."""

TARGET_ENCODINGS = ["nwcg_cause_classification", "nwcg_cause_age_category"]
"""Other encodings of the target (LEAK-10): Human or Natural ("Natural" exactly where the target is), and "Minor" for
every fire of "Misuse of fire by a minor"."""

AFTER_DISCOVERY = [
    "cont_date",
    "cont_doy",
    "cont_time",
    "fire_size",
    "fire_size_class",
    "fire_name",
    "fire_code",
    "complex_name",
    "ics_209_plus_incident_join_id",
    "ics_209_plus_complex_join_id",
    "mtbs_id",
    "mtbs_fire_name",
]
"""Known only after discovery (LEAK-10): containment, the final perimeter and its size class, the incident's name and
cost code (given as the fire grows, sometimes after its cause), the complex it was managed under, and the ids and names
of the large-fire datasets (ICS-209 reports and MTBS perimeters exist only for fires that grew large)."""

IDENTIFIERS = ["objectid", "fod_id", "fpa_id", "local_fire_report_id", "local_incident_id", "globalid"]
"""Record ids (CLEAN-3): the database's, the source system's and the local report numbers."""

COPIES = ["fire_year", "discovery_doy", "nwcg_reporting_unit_name", "source_reporting_unit_name", "county", "fips_name"]
"""Other forms of kept columns (CLEAN-5): the year and day of year of the discovery date, the names of the two unit
codes, and the county name and number of the five-digit FIPS code."""


class FpaFodWildfireCause1m(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="What started this US wildfire, judged from what is known when it is discovered?",
        use_case=(
            "When a wildfire is reported, the reporting unit's prevention staff estimate its likely cause from the "
            "first report, for example to decide whether to send an investigator. The same model is applied later "
            "to the fires whose record names no cause, to plan prevention by unit and season (burn restrictions, "
            "arson patrols, power-line work); the split tests the discovery-time use."
        ),
        row=(
            "One US wildfire of 2005-2024 from the federal, state and local fire reports the Forest Service compiles "
            "(7th edition, 2.66 million fires of 1992-2024), with a named cause: 1,094,292 fires."
        ),
        predicted=(
            "The general cause the fire's record carries at the 7th edition's extraction: one of 11 of the 12 "
            "named general causes of the NWCG standard of August 2020, since we leave out its residual 'Other "
            "causes' (Natural, which is lightning and other natural ignitions; debris and open burning; arson; "
            "equipment and vehicle use, and so on)."
        ),
        known=(
            "The day and, for most fires, the hour of discovery; the point of origin, state and county; the owner "
            "of the land there; the agency and unit that filed the report; and the database the record was drawn "
            "from, which for every fire reported today is the one interagency system."
        ),
        split=(
            "Each of the calendar years 2022, 2023 and 2024 is a test window (44,931 to 49,610 fires); training is the "
            "fires from 2005 to 30 September of the year before whose cause the national record held before the window "
            "(922,491 to 1,014,087), as for a model refit once a year that learns only causes already reported, of "
            "which a benchmark fits on at most a million."
        ),
        changes=(
            "We leave out the undetermined fires (15.0% of 2021's fires, 28.8% of 2023's) and those coded 'Other "
            "causes', a recording habit of a few states since 2021 and 25-35% of the labelled test fires, so the score "
            "covers about half of each year's fires; we drop what is known only later (containment, final size, the "
            "fire's name, large-fire report ids)."
        ),
        fit="approximate",
        fit_reason=(
            "The inputs are known at discovery and the test years follow the training years, but the actor is ours, "
            "the undetermined fires that prevention planning attributes and an investigator's triage would also see "
            "are left out, the source holds no lightning or weather inputs, and the test years come from one "
            "interagency system (InFORM) while 88.6% to 97.3% of the training fires come from older systems."
        ),
    )

    # Dataset
    unique_name = "fpa_fod_wildfire_cause_1m"
    domain = "environmental science & climate"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://doi.org/10.2737/RDS-2013-0009.7",
            license="Public Domain",  # US Government data, "can be used without additional permissions or fees"
            year="2026",  # the edition we pin (PROV-9: a source that grows by editions); the first edition is of 2013
            bibtex="""
                @misc{short2026fpafod,
                  author = {Short, Karen C.},
                  title = {Spatial wildfire occurrence data for the United States, 1992-2024 [{FPA\\_FOD\\_20260615}]},
                  year = {2026},
                  edition = {7th},
                  publisher = {Forest Service Research Data Archive},
                  address = {Fort Collins, CO},
                  doi = {10.2737/RDS-2013-0009.7},
                  howpublished = {\\url{https://doi.org/10.2737/RDS-2013-0009.7}},
                }
            """,
        ),
    )
    data_tags = ("Spatial",)
    split_leaf = "L-ORDER.windows"
    download_description = """
        The 7th edition (Short 2026, https://doi.org/10.2737/RDS-2013-0009.7) ships as sqlite, gpkg, gdb and accdb files in the USFS Research Data Archive, which answered HTTP 403 to this machine on 2026-11-08 and 2026-11-09. We read the same table from the USFS map service that serves it (layer Fire_FPA_FOD_7th_Fires, 2,661,383 records), every attribute without the geometry, in 1,331 pages of 2,000 records by OBJECTID; `_prepare_raw_files` joins the pages into fpa_fod_7th_fires.parquet and checks the record count. The service serves the current edition, so the count check fails once it moves to an 8th.

        mkdir -p local-data-warehouse/fpa_fod_wildfire_cause/pages && cd local-data-warehouse/fpa_fod_wildfire_cause
        L=https://apps.fs.usda.gov/arcx/rest/services/EDW/EDW_FireOccurrenceCurrentEdition_01/MapServer/0
        curl -sS -o layer_metadata.xml "$L/metadata"
        for start in $(seq 1 2000 2661383); do
          curl -sS -G "$L/query" --data-urlencode "where=objectid>=$start AND objectid<$((start + 2000))" --data-urlencode "outFields=*" --data-urlencode "returnGeometry=false" --data-urlencode "orderByFields=objectid" --data-urlencode "f=json" | gzip > "pages/page_$(printf %08d $start).json.gz"
        done

        The split also reads when each fire's cause reached the national record, from NIFC's public InFORM layer (INFORM_LAYER), read on 2026-12-04: its wildfires of 2019-2025 in pages of 2,000 by OBJECTID (616,403 records, 309 pages) into inform/page_<offset>.json. The layer changes as reports are approved and uploaded, so the 2026-12-04 snapshot is the one the counts rest on. `_prepare_raw_files` keeps, per fire identifier, the earliest final-report approval and record creation in inform_fire_reports.parquet.

        mkdir -p inform && I=https://services3.arcgis.com/T4QMspbfLg3qTGWY/arcgis/rest/services/InFORM_FireOccurrence_Public/FeatureServer/0
        for offset in $(seq 0 2000 616000); do
          curl -sS -G "$I/query" --data-urlencode "where=IncidentTypeCategory='WF' AND CalendarYear>=2019 AND CalendarYear<=2025" --data-urlencode "outFields=OBJECTID,UniqueFireIdentifier,FinalFireReportApprovedDate,CreatedOnDateTime" --data-urlencode "returnGeometry=false" --data-urlencode "orderByFields=OBJECTID" --data-urlencode "resultOffset=$offset" --data-urlencode "resultRecordCount=2000" --data-urlencode "f=json" > "inform/page_$(printf %07d $offset).json"
        done
    """
    curation_comments = """
        We start with the 7th edition of the Fire Program Analysis fire-occurrence database (FPA FOD, Short 2026; 2,661,383 fires of 1992-2024), every attribute of the USFS map-service layer that serves it.

        - We keep the fires discovered from 2005 on and leave out the 784,802 named-cause fires of 1992-2004. A benchmark's million-fire train sample reaches back only to 2004-2005 anyway, and the older records leave the hour of discovery unrecorded far more often (30-60% in the 1990s against 4-16% since 2021); the land owner is unrecorded for 37-64% of the raw records of each year until 2021 and about 0% after, so no start year above the training floor separates the years that record it. The start rests on that collection break (SPLIT-20); the scores support it only: trained on all fires since 1992, LightGBM scored 0.012 and a linear model 0.017 worse in log loss than on the newest million (first round, one seed), and in the second round (3 seeds) the 1992 start's medians were +0.011 / +0.003 / +0.013 (one seed blew up to 1.5144) and a 2010 start +0.012 / -0.013 / +0.008 (2022 / 2023 / 2024). Every one of those differences is inside the seed-to-seed spread of that LightGBM configuration (300 rounds, learning rate 0.08, 63 leaves, 0.8 row and column sampling): on the whole shipped train sides over 5 seeds it is 0.031 (2022), 0.101 (2023, one seed at 1.5054) and 0.016 (2024), standard deviations 0.012, 0.042 and 0.006. The start rests on the collection break, not on these scores.
        - The prediction point is the discovery of the fire: the model knows what the first fire report holds (date and hour, the point of origin, state, county and land owner, and the agency, unit and system that report it). The target is the general cause the closed report records, in the NWCG cause standard of August 2020, to which Short mapped the older systems' codes.
        - The target is the cause the record carries at the 7th edition's extraction (FPA_FOD_20260615), not a value fixed once: the archive warns that "the data are dynamic and may change over time", every edition re-issues all years, and a cause filed as undetermined is re-coded when its investigation closes. In the modern system the value is settled by the extraction (109 of the interagency system's 321,611 wildfire records of 2022-2024 were modified after 2026-06-15), but whether the 7th edition re-coded earlier years against the 6th is not checked: the 6th edition's archive page answers 403 and its map service is not started.
        - Note: a fire enters the release only with a discovery date, a final fire size and a point at least as precise as a Public Land Survey System section, so every row is a closed report and its point is the origin as the closed report gives it; at the first call a dispatcher holds a reported location an origin examination can move.
        - We leave out the 689,382 fires whose general cause is "Missing data/not specified/undetermined" (25.9%): the pool the use case would score, not a class. It is two pools: 418,586 fires the release classifies `Human` with no general cause (24.1% of 2020's fires, 2.4% of 2021's) and 270,796 with no cause information at all (15.0% of 2020's fires, 18.6%, 24.6% and 23.8% of the test years); no fire in it is classified `Natural`.
        - We leave out the 91,803 fires coded "Other causes", the standard's residual ("any wildfire that does not fit into the identified general or specific cause", BLM glossary). Until 2020 it holds under 1% of each year's fires, because the older systems' residual code ("9-Miscellaneous" in the NASF list, about 20% of the database's fires of 1992-2017 by NWCG's standard summary) was mapped into the undetermined pool instead, where it is the 418,586 fires classified `Human` with no general cause (24.1% of 2020's fires against 2.4% of 2021's). From 2021, when the interagency systems (IRWIN, then InFORM) replace the federal and state ones and the code is filed as reported, it holds 18-28%, most of it in a few states (share of each state's fires in 2021-2024: Colorado 26-69%, Michigan 49-95%, Indiana 49-70%, Kansas 77-78% in 2021-2022 and 0-2% after): a recording convention of those states' reports on top of the standard's arrival, read off the state and the year (decision tables; LEAK-13). The two buckets together are 30.5% of 2018's fires, 24.7% of 2020's, 30.8% of 2021's and 30.5%, 23.7% and 23.0% of the test years, so leaving the class out is what keeps the training and test populations comparable across the break. LEAK-25 as amended on 2026-11-02 (noaa_storm_events_damage) keeps such a class only when it is not read off the recording context, and that fails here (next sentence). Kept as a class, it would be 25-35% of the labelled fires of each test window, against about 1% of the labelled fires of the training years before 2021 (at most 1.1% in 2015-2020). On the three test years, an untuned LightGBM on the state and the date alone ranks the class with ROC AUC 0.805, 0.767 and 0.799 (2022, 2023, 2024), matching or beating the same model on every input (0.807, 0.790, 0.668; one seed per year).
        - We drop the 654 named fires whose record comes only from the ICS-209 situation reports or the MTBS perimeters (source systems IA-ICS209, IA-MTBS): such a record exists because the fire grew large, and its cause is named for 652 lightning fires and 2 power-line fires out of 4,258 (LEAK-10, LEAK-13).
        - We drop two other encodings of the cause (LEAK-10): NWCG_CAUSE_CLASSIFICATION (Human or Natural, "Natural" exactly where the target is) and NWCG_CAUSE_AGE_CATEGORY ("Minor" for every fire of "Misuse of fire by a minor").
        - We drop what is known only after discovery (LEAK-10): the containment date, day and time, the final size and its class, the fire's name (it can spell the cause: 2,287 of the 2,512 names with "LIGHTNING" are Natural), the fire code for cost tracking, the complex, and the ICS-209 and MTBS ids and name, which exist only for fires that grew large.
        - We drop the record ids (FOD_ID, FPA_ID, OBJECTID, GLOBALID, the local report and incident numbers) and the copies of kept columns: the fire year and day of year (the date), the two unit names (their codes), and the county name and number (the five-digit FIPS code).
        - The discovery time, local "HHMM", becomes `discovery_hour`, the hour with the minutes as a fraction. It is missing for 31% of the records (21.5% of the kept fires), by reporting system and state (federal systems 0.3%, nonfederal 43%, interagency 22%: IRWIN 68%, InFORM 10%, where Texas reports 63% without a time, 5 of the 55 states and territories have no record without one and the median state is at 3.1%), and falls with the system change (30-60% in the 1990s, 35.3% in 2020, 4.4-14.8% since 2021). In the test years it differs by cause, from 2.8% (Natural) to 21.5% (Smoking) and 0% for firearms (human against natural ROC AUC 0.545, 0.592 within state). Its missingness is no shortcut to the cause: once the reporting unit is in the model, the weighted Cramer's V of the hour's missingness with the class is 0.090 (2022-2024 rows, the 59 largest units), and a model on format and missingness features alone scores 1.85973 against 1.83804 for the training class shares alone.
        - The land owner "MISSING/NOT SPECIFIED" is set missing (CLEAN-10): 1,077,672 records (294,260 of the kept fires), 60% of the nonfederal records and 1.4% of the federal ones, 16.7-43.2% of each year's kept fires in 2005-2020 (37-64% of all of each year's raw records in 1992-2020) and about 0% after (at most 0.3% for any cause in the test years, 0.26% in 2024); two "Private" become "PRIVATE".
        - Class-dependent recording (record marker `Class-dependent Recording`; LEAK-13): what is recorded differs by cause in three kept columns and in the class that was removed. The hour of discovery is missing at rates that run from 0.0% (firearms and explosives use) to 30.6% (power generation) within the 2022 window and 0.0% to 27.9% (fireworks) within the 2024 one, against the 2.8% to 21.5% the pooled note above quotes; the county code is missing only in training, at 13% (firearms) to 90% (misuse by a minor) of the federal records; and the land owner was unrecorded for 16.7-43.2% of each year's kept fires before 2021 and about 0% after. How much the recording alone gives away: once the reporting unit is in the model, the weighted Cramer's V with the class is 0.083 for the coordinates' decimals, 0.090 for the hour's missingness and 0.057 for the owner's missingness (2022-2024 rows, the 59 largest units), and a model on format and missingness features alone scores 1.85973 against the training class shares' 1.83804, while adding format features to the honest baseline is worth -0.0005. What was done: the residual class "Other causes", which a few states' reporting habit puts in the record, is removed; the hour, the county and the owner are kept as recorded, each with the note above.
        - The point is the fire's point of origin (NAD 83), "at least as precise as a Public Land Survey System section"; its precision follows the reporting system, not the cause within a system (the number format alone: macro ROC AUC 0.506). The county is the five-digit FIPS code from the report (missing for 60% of federal records). In federal records its missingness differs by cause, from 13% (firearms) to 90% (misuse by a minor), 79% for arson and debris burning against 48-52% for natural, power-line and recreation fires, most likely by agency and region; in the test years no kept fire lacks it (0 of 141,248), so the gap exists only in training (11-13% of each train side, 0% of each test window; review issue 9). Nothing is filled where the model is scored, since no test fire lacks a code; filling the training gap from the nearest fire with a code gains a mean -0.005 log loss (-0.017 to +0.000 over 3 windows and 2 seeds). Kept as published, no missing-value flag.
        - The reporting fields stay (system type, system, NWCG agency and unit, source unit): the report is filed by them, so they are known at discovery (USE-6). They carry each system's recording conventions (the older systems of Georgia, Mississippi and South Carolina code no firearms fire, and Georgia's codes no power-line or fireworks fire either; South Carolina's code 521 power-line and 138 fireworks fires, Mississippi's 16 fireworks fires), and the test years are one system (InFORM): untuned LightGBM scores better without them in all three test years (log loss 1.403 against 1.432 in 2024, 1.490 against 1.615 in 2023, 1.378 against 1.433 in 2022; one seed, 300k training fires; second round: -0.023 in 2022 and -0.019 in 2024 without them). The linear evidence depends on the specification: a logistic regression on the first encoding scored worse without them (2022: 1.4151 with all fields, 1.4491 without the two system fields, 1.4501 without all five; 200k training fires), while with the date and hour encoded and one-hot units (minimum frequency 20) it prefers dropping them in 2022 (1.3180 against 1.3313) and keeping them in 2024 (1.3295 against 1.3420; both measured before the train filter of 2026-12-12, on train sides the definition no longer builds, while the three LightGBM measurements were re-run on the shipped rows). So the curator's bar for dropping them (they hurt every model, or leak) is met in 2022, not in 2024; they are known at discovery and stay (USE-6; curator, 2026-12-03, review issue 3).
        - Note: `source_reporting_unit` is the source system's own unit code, not unique across systems: 205 codes occur in more than one state (313,185 kept fires, 29%), 337 carry more than one unit name and 18 map to more than one NWCG unit; the state and the NWCG unit tell them apart. Kept as published, except for the spelling: `source_reporting_unit`, `nwcg_reporting_unit_id` and `state` are stripped of stray spaces and upper-cased in cleaning, so that one unit is one level (CLEAN-1; Andrej, 2026-12-16, review issue 14). 22 levels collapse (12, 10 and 1), 4,718 rows (0.43%) sit in a non-canonical spelling and 189 of them in a test window; on the raw table from 2005 on no collapsed group carries more than one unit name, so the fix reunites a unit with itself and merges nothing that was separate. Left as published, 1,062 scored fires could not pool their own unit's history and 35 had no training row under their spelling at all.
        - Note: the Idaho National Guard's training range (unit USIDIDNG) reports 710 fires since 2020, all "Firearms and explosives use", 561 of the 1,355 of that class in the test years: a property of the place, known at discovery, kept.
        - Note: the class shares drift (power lines and equipment rise since 2019, arson falls). Smoking falls in 2021-2024 because the state systems coded it more (Colorado: 19.7% of the nonfederal fires against 2.2% of the interagency ones, 2019-2021) and stays flat at 2.1% within InFORM; equipment rises within InFORM too (12.8% to 16.2%), a real drift. The fires without a determined cause or with "Other causes" are 49.1%, 48.4% and 46.7% of the 2022, 2023 and 2024 records, no rise at the end that would mark causes still being investigated (LEAK-24). The undetermined share alone rises, 15.0% (2021), 22.2%, 28.8%, 28.7% (2024), as states such as Kansas stop coding "Other causes"; within 2024 it shows no fall-off at the end (by quarter 23.5%, 30.8%, 31.4%, 28.3%, Q4 below Q3), so no censoring signature. A second edition to compare against was not obtained.
        - Note: 2,030 surplus fires in 1,585 groups share every input and the cause with another fire: 93% of the groups (1,475) differ in final size, fire name or local report id, so they are separate fires at one survey-section point on one day (a lightning storm, fires along a railroad); of the 110 groups equal in all three, 95% have no name and no local id in any row, so only 5 groups (7 surplus fires) agree on a name or id present, and no test-year group (51) agrees in all three. Some points repeat as placeholders (the most repeated point holds 89 kept fires). Kept (LEAK-18): copies share their date, so they never fall on both sides of a split.
        - Protocol (LEAK-9): counts computed over the test rows help. A point count over all rows gains +0.002 (2022) and -0.007 (2024) log loss; the gain comes from counts of the other test-window fires of the same day (unit, 0.1- and 1-degree cell, state, nation), including fires discovered later that day or without an hour, of the next 7 days, and later fires at the same point: 0.0115 log loss per split over an honest model with past-only counts (third round, fixed protocol). A participant uses past-only counts, and same-day counts only of the fires discovered at an earlier hour that day, and may not read the other test rows. A participant also trains on the rows the fold's training side gives, not on every earlier row in the frame: the rows each fold withholds are worth -0.0367 log loss on the 3-split mean, and they are another fold's test rows.
        - Row budget: with the 3-month gap and each fire's known date the train sides hold 922,491 (2022), 960,911 (2023) and 1,014,087 (2024) fires; the newest is above TabArena v0.2's budget of 1M training rows, so the dataset ships only as this `_1m` version (Lennart, 2026-10-21). Each test window keeps all of its 44,931 to 49,610 fires (under 500k). The frame holds 1,094,292 of the 1,094,742 fires with a named cause since 2005: the known-cause filter leaves 450 fires of 2020-2021 in no window (38 of 2020 and 412 of 2021, whose cause reached the national record in 2024 (384), 2025 (38) or 2026 (28); Nebraska 248 and North Dakota 110, debris burning 230 and natural 91), and a row no split uses is not kept. The shares the train sides hold (84.3%, 87.8%, 92.6%) are the same on either count. A benchmark sub-samples the train sides, by default the newest million (all of 2022's and 2023's, all but the 14,087 oldest of 2024's). Until 2026-12-01 the definition drew a random 1M of all earlier fires since 1992 itself; the framework now leaves the train sample to the benchmark.
    """

    # Task
    target = "nwcg_general_cause"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "No source scores the cause with one metric. The FPA FOD papers (Short 2014, ESSD 6:1-27; Pourmohamad et "
            "al. 2024, ESSD 16:3045) define no prediction task; the Kaggle mirror of the 3rd edition "
            "(rtatman/188-million-us-wildfires) asks the question without a metric. Pourmohamad et al. 2025 (Earth's "
            "Future, doi:10.1029/2024EF005187, abstract and model record read) infer 12 causes in the western US and "
            "report several accuracies (overall above 70%, human against natural 93%, among human causes 55%), and a "
            "2026 BIO Web of Conferences paper reports cross-validated accuracy on four broad classes (abstract "
            "only): accuracies without a threshold or costs, several side by side (MET-5, MET-6). Fallback: "
            "multiclass log loss."
        )
    )

    splits_comment = """
        The yearly windows, the 3-month gap and the known-cause filter stand for the discovery-time use; the retrospective attribution of the fires whose record names no cause has no delay of its own and is scored by the same per-fire model. A calendar year is the test window, and each trains on the fires discovered before it, from 2005 on, as for a model refit once a year after the season. A year covers every season, so no window is one atypical fire season; the 2022 window's newest fire is dated 30 December, because the release holds no record dated 2022-12-31. A gap of 3 months and each fire's own known date (SPLIT-10; curator, 2026-12-04, review issue 10, b, and 2026-12-12, review issue 11, b): each window trains on the fires discovered by 30 September of the year before whose cause the national record held before the window began (`cause_known_date`, the split's filter, no input), as a refit on 1 January reads that record and learns only causes already reported. The cause is certified in the final fire report, approved after the fire is out (the National Park Service certifies it within ten days of the fire being declared out, RM-18); a fire whose investigation is open is filed as undetermined ("Under investigation", PMS 910) and so is left out until its cause is set. The release gives no approval or arrival date; NIFC's InFORM layer gives both for the fires it serves (2019 on). For the certified (mostly federal) reports the known date is the approval, a median 67 to 78 days after discovery (55-59% within 3 months, 79-82% within 6, 95-97.5% within 12, kept fires of 2020-2023). The state and local reports (72-77% of a year's fires) have no approval step, and 90-97% were never edited after they arrived, so their cause is the one they were filed with; but they arrive in yearly bulk uploads of the state systems a median 8 to 16 months after discovery (252 to 489 days for the fires of 2021-2023), so their known date is the creation of their InFORM record. A fire InFORM does not serve (all fires before 2019, the older systems' records) counts as known 3 months after discovery, so the gap alone decides for it. Against the gap alone the filter removes 25,097, 34,150 and 25,893 fires (2022, 2023, 2024 windows), 64%, 71% and 47% of the fires of the last nine months of each train side, more often debris burning and arson than those months' fires and less often lightning. The filter is a selection on who reports, not a uniform haircut: state and local reports take 93-96% of every window's removals against 75% of the eligible rows, Indiana loses 59.7% of its 2024-window training fires, Kansas 17.5% of its 2023 ones and Michigan 14.0%, and at equal training size the filter costs +0.020 (2024) and +0.029 (2022) log loss and nothing in 2023, a cost the state and local agencies carry alone. The three-month fallback decides for 5,108 of the 36,876 fires (13.8%) in the last nine months of the 2024 window's train side. The training sides hold 922,491, 960,911 and 1,014,087 fires, 84.3%, 87.8% and 92.6% of the kept fires, above SPLIT-14's floor. The 2022 window's 2021 fires came through IRWIN before InFORM, and the public copy of IRWIN (WFIGS) gives a few of them an earlier creation: counted with it, 746 more fires would train in 2022 (738 in 2023, 51 in 2024). The release's causes are those of its extraction (the 2020 fires 15 to 27 months after discovery), so the training fires keep causes set later. The reporting systems changed in 2020-2021 (curation notes): the test years are 99.9% interagency records (InFORM), the training sides 2.7% (2022), 6.5% (2023) and 11.4% (2024). The windows are the three newest years because only these years are reported in the interagency system a deployed model meets; older years (2019, 2014) would test reporting systems and cause conventions no agency uses now. Recent history scores better, within the noise: untuned LightGBM (300k sampled training fires, one seed) gives log loss 1.363 / 1.461 / 1.353 (2024 / 2023 / 2022) on the full history and 1.302 / 1.378 / 1.339 on the fires since 2016, differences of 0.014 to 0.083 against a 5-seed spread of this family of models of 0.016 to 0.101 on the whole train sides, and a regularized LightGBM gains 0.055 on average from the last 10 years only (measured before the train filter of 2026-12-12); the date is a feature and the recent years are on the train side, so a participant may weight them. The history starts in 2005, where the benchmark's million-fire sample reaches back to anyway: the start rests on the 1990s collection break (SPLIT-20), and the scores only support it: all fires since 1992 trained a worse LightGBM (+0.012 log loss, one seed; second round, 3 seeds: medians +0.011 / +0.003 / +0.013, inside the 5-seed spread of 0.016 to 0.101 measured for that configuration on the whole train sides) and linear model (+0.017), a 2010 start moved the second round's medians +0.012 / -0.013 / +0.008 (2022 / 2023 / 2024), and a history from 2020 only would leave the 2022 window 57,500 training fires of its 229,751 (25.0%), under the training floor.
    """
    temporal = Temporal(
        on="discovery_date",
        splits=TemporalSplits(window=1, unit="years", n_windows=3, gap=3, gap_unit="months"),
        label_known_on="cause_known_date",
    )

    accepted_check_warnings = {
        "time_newest_period_short": (
            "The newest 30 days are December 2024, the season's low: 48.6 kept fires a day against a median of 48.5 "
            "over the Decembers of 2005-2023 (19.2 to 127.3), not fires missing at the release end (Andrej, "
            "2026-12-12, review issue 11)."
        ),
    }

    prepared_raw_files = (PREPARED, INFORM)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        """Join the gzipped JSON pages of the map-service layer into one parquet file, every attribute as served.

        The InFORM pages become one row per fire identifier with its earliest approval and record creation.
        """
        import gzip
        import json

        frames = []
        for page in sorted((raw_dir / "pages").glob("page_*.json.gz")):
            body = json.loads(gzip.decompress(page.read_bytes()))
            frames.append(pd.DataFrame([f["attributes"] for f in body["features"]]))
        df = pd.concat(frames, ignore_index=True).sort_values("objectid", kind="stable").reset_index(drop=True)
        assert len(df) == N_RECORDS, len(df)
        assert df["objectid"].is_unique
        for col in ("discovery_date", "cont_date"):
            # Epoch milliseconds at 00:00 UTC of the date the record gives.
            df[col] = pd.to_datetime(df[col], unit="ms")
        df.to_parquet(raw_dir / PREPARED, index=False)

        fields = ["UniqueFireIdentifier", "FinalFireReportApprovedDate", "CreatedOnDateTime"]
        pages = sorted((raw_dir / "inform").glob("page_*.json"))
        assert pages, "no InFORM pages"
        inform = pd.concat(
            [pd.DataFrame([f["attributes"] for f in json.loads(p.read_text())["features"]])[fields] for p in pages],
            ignore_index=True,
        )
        inform = inform.dropna(subset=["UniqueFireIdentifier"])
        for col in fields[1:]:
            # Epoch milliseconds (UTC); a value outside 1970-2100 is no date.
            ms = pd.to_numeric(inform[col], errors="coerce").where(lambda x: x.between(0, 4.1e12))
            inform[col] = pd.to_datetime(ms, unit="ms")
        inform = (
            inform.assign(fire_id=inform["UniqueFireIdentifier"].str.upper())
            .groupby("fire_id")
            .agg(report_approved=(fields[1], "min"), record_created=(fields[2], "min"))
            .reset_index()
        )
        inform.to_parquet(raw_dir / INFORM, index=False)

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        """The fires, each with the InFORM dates of its identifier (the FPA id without its "IRW-" or "INF-" prefix)."""
        fires = pd.read_parquet(raw_dir / PREPARED)
        inform = pd.read_parquet(raw_dir / INFORM)
        prefix = fires["fpa_id"].str.slice(0, 4)
        fire_id = fires["fpa_id"].str.slice(4).str.upper().where(prefix.isin(["IRW-", "INF-"]))
        return fires.assign(fire_id=fire_id).merge(inform, on="fire_id", how="left", validate="many_to_one")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. Keep the fires with a determined cause; the undetermined ones are the pool the use case would score.
        df = df[~df[self.target].isin([UNDETERMINED, OTHER])]
        # 2. Records drawn only from the large-fire datasets have no discovery report, and carry a cause only when it
        #    was lightning (LEAK-10, LEAK-13).
        df = df[~df["source_system"].isin(LARGE_FIRE_SOURCES)]
        # 3. The history starts in 2005, as far back as a benchmark's million-fire train sample reaches anyway.
        df = df[df["discovery_date"] >= START]
        # 4. When the national record held the fire's cause (the split's train filter, no input): the approval of its
        #    final report where certified, else the creation of its InFORM record, else the discovery plus 3 months.
        known = df["report_approved"].fillna(df["record_created"]).fillna(df["discovery_date"] + REPORT_DELAY)
        df = df.assign(cause_known_date=known).drop(columns=["fire_id", "report_approved", "record_created"])
        # 5. Drop the other encodings of the cause, the values known only after discovery, the ids and the copies.
        df = drop_columns(df, TARGET_ENCODINGS + AFTER_DISCOVERY + IDENTIFIERS + COPIES)
        # 6. The discovery time, local "HHMM" (every value is four digits, hours 00-23, minutes 00-59), as the hour of
        #    the day with the minutes as a fraction: a position on the day's cycle, a number (CLEAN-14).
        hhmm = df["discovery_time"]
        assert hhmm.dropna().str.fullmatch(r"([01]\d|2[0-3])[0-5]\d").all()
        df["discovery_hour"] = pd.to_numeric(hhmm.str.slice(0, 2)) + pd.to_numeric(hhmm.str.slice(2, 4)) / 60
        df = df.drop(columns=["discovery_time"])
        # 7. The owner not recorded is missing (CLEAN-10); two rows spell PRIVATE in lower case.
        df["owner_descr"] = df["owner_descr"].replace({OWNER_MISSING: np.nan, "Private": "PRIVATE"})
        # 8. The two unit codes and the state are published with stray spaces and in mixed case, so one unit reaches
        #    a model as several levels. Stripped and upper-cased, as the owner is above: 22 levels collapse over
        #    0.43% of the rows, and no collapsed group carries more than one unit name (CLEAN-1).
        for column in ("source_reporting_unit", "nwcg_reporting_unit_id", "state"):
            df[column] = df[column].str.strip().str.upper()
        return df

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        cause, year = raw[self.target], raw["fire_year"]
        by_year = pd.DataFrame(
            {
                "fires": year.value_counts().sort_index(kind="stable"),
                "undetermined": (cause == UNDETERMINED).groupby(year).mean().round(3),
                "Other causes": (cause == OTHER).groupby(year).mean().round(3),
                "interagency system (IRWIN, InFORM)": (raw["source_system_type"] == "INTERAGCY").groupby(year).mean(),
            }
        ).loc[lambda t: t.index >= 2012]
        by_year["interagency system (IRWIN, InFORM)"] = by_year["interagency system (IRWIN, InFORM)"].round(3)
        recent = raw[year >= 2021]
        by_state = (
            pd.DataFrame(
                {
                    "fires 2021-2024": recent.groupby("state").size(),
                    "Other causes": (recent[self.target] == OTHER).groupby(recent["state"]).sum(),
                }
            )
            .assign(share=lambda t: (t["Other causes"] / t["fires 2021-2024"]).round(3))
            .sort_values("Other causes", ascending=False, kind="stable")
            .head(8)
        )
        return [
            Decision(
                "'Other causes' is left out with the undetermined fires",
                "From 2021, when the records come from the interagency systems, 'Other causes' jumps from under 1% of "
                "the fires to 18-28%, concentrated in a few states whose reports it absorbs (Colorado, Michigan, "
                "Indiana, Kansas): a recording convention, not a cause (LEAK-13, LEAK-25).",
                by_year,
            ),
            Decision(
                "The states behind 'Other causes' since 2021",
                "A handful of states account for most of the class in 2021-2024, at shares no earlier year shows.",
                by_state,
            ),
        ]

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=[
                "source_system_type",
                "source_system",
                "nwcg_reporting_agency",
                "nwcg_reporting_unit_id",
                "source_reporting_unit",
                "owner_descr",
                "state",
                "fips_code",
            ],
            datetime=["discovery_date"],
        )
