"""Curated dataset definition for `tanzania_rural_water_points_2015` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from data_foundry.v2 import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
    drop_columns,
)

RAW_FILE = "ckan-waterpoints.json"

# The status the label is read from, in seven levels; STATUS_GROUP merges its four non-functional durations.
STATUS = "STATUS"

# Read at the mapping visit that records the status, and describe the failure or follow from it (decision tables).
VISIT_COLUMNS = ["HARDWARE_PROBLEM", "WATER_QUANTITY", "WATER_QUALITY"]

# The outlet type: recorded "OTHER" where the hand pump is broken or gone (decision table), so it follows the failure.
OUTLET = "WATERPOINT"

# Values of the population served that are no population: 0 (not recorded) and 1 (decision table).
POPULATION_PLACEHOLDERS = [0, 1]

# Pump and engine problems, for the outlet's decision table.
PUMP_PROBLEMS = ["PUMP BROKEN", "PUMP STOLEN", "ENGINE BROKEN", "ENGINE STOLEN"]

# Identifiers: the datastore's row number, and the Ministry's water-point code, which repeats across villages.
ID_COLUMNS = ["_id", "WATER_POINT_CODE"]

# A point recorded as under construction is not yet in service (LEAK-36: a cohort question, not a feature).
UNDER_CONSTRUCTION = "UNDER CONSTRUCTION"

# Point names that name no point (CLEAN-10); all of Kilolo district's points are "NONE".
NAME_PLACEHOLDERS = ["NONE", "UNKNOWN", "NO NAME", "0"]

# The source type: "UNKNOWN" is no source type (CLEAN-10), and one type is spelled two ways (CLEAN-12, Manyara only).
SOURCE_UNKNOWN = "UNKNOWN"
SOURCE_SPELLINGS = {"MACHINE-DRILLED BOREHOLE": "MACHINE DBH"}

RENAME = {
    "REGION": "region",
    "DISTRICT": "district",
    "WARD": "ward",
    "VILLAGE": "village",
    "SUB_VILLAGE": "sub_village",
    "WATER_POINT_NAME": "water_point_name_id",
    "LONGITUDE": "longitude",
    "LATITUDE": "latitude",
    "POPULATION SERVED": "population_served",
    "SOURCE_TYPE": "source_type",
    "STATUS_GROUP": "status_group",
}

STATUS_LABELS = {
    "FUNCTIONAL": "functional",
    "FUNCTIONAL NEEDS REPAIR": "functional needs repair",
    "NON FUNCTIONAL": "non functional",
}


def _name_ids(names: pd.Series) -> pd.Series:
    """A stable id per distinct cleaned point name (the same name, the same id; ids follow the sorted names)."""
    cleaned = names.str.upper().str.split().str.join(" ")
    cleaned = cleaned.mask(cleaned.isin(NAME_PLACEHOLDERS) | cleaned.eq(""))
    codes = pd.Series(pd.factorize(cleaned, sort=True)[0], index=names.index)
    return codes.map("name_{:05d}".format).mask(codes < 0)


def _status_table(raw: pd.DataFrame, column: str) -> pd.DataFrame:
    """Rows and class shares of the status by the values of ``column``."""
    t = pd.crosstab(raw[column], raw["STATUS_GROUP"])
    shares = t.div(t.sum(axis=1), axis=0).round(3)
    shares.columns = [f"share {c.lower()}" for c in shares.columns]
    return pd.concat([t.sum(axis=1).rename("rows"), shares], axis=1).sort_values("rows", ascending=False, kind="stable")


class TanzaniaRuralWaterPoints2015(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Is a rural water point in Tanzania functional, functional but in need of repair, or not functional?",
        use_case=(
            "A district water engineer or the Ministry of Water plans repair and verification visits to rural water "
            "points and ranks the points of its register by how likely they are broken or in need of repair."
        ),
        row="One rural water point (a standpipe, a hand pump, a spring) of the Ministry of Water's register of July 2015.",
        predicted=(
            "The point's functionality status as the register records it from the mapping visit: functional "
            "(56.9%), functional but in need of repair (6.8%) or not functional (36.3%)."
        ),
        known=(
            "Where the point is (region to sub-village, coordinates), an id of its name, its water source and the "
            "population it is recorded to serve; not what the visit saw (the broken part, the water's quantity and quality, the "
            "outlet as found)."
        ),
        known_at_scoring="",
        split="Random points of the same register.",
        changes=(
            "We drop what the mapping visit recorded about the failure (the hardware problem, the water quantity and "
            "quality, and the outlet type, recorded as other where the pump was gone) and points under construction, "
            "and replace the point's name, often a householder's, by a stable id."
        ),
        fit="approximate",
        fit_reason=(
            "One undated extract: a status read at a mapping visit (2011-2015) stands in for the status at the next "
            "visit. The score rests on neighbours' status from the same reading: 84.4% of test points have a labelled "
            "point within 1 km; skill over the class prior is 0.273 with the place columns, 0.035 without, 0.080 with "
            "wards held out and 0.023-0.026 with districts held out (tuned)."
        ),
    )

    # Dataset
    unique_name = "tanzania_rural_water_points_2015"
    domain = "industry & manufacturing"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url="https://web.archive.org/web/20180906230243/http://www.opendata.go.tz/dataset/water-points-in-rural-water-suppy",
            license=(
                "Not specified on the dataset page; the portal's Terms and Conditions grant royalty-free use, "
                "modification and redistribution with attribution of the source and download date "
                "(curation_comments)"
            ),
            year="2015",
            bibtex=r"""
                @misc{tanzania_mowi2015waterpoints,
                  author = {{Ministry of Water and Irrigation, Directorate of Rural Water Supply}},
                  title = {Water Points Location in Rural Water Supply -- July 2015},
                  year = {2015},
                  howpublished = {Tanzania Government Open Data Portal, \url{http://opendata.go.tz/dataset/water-points-in-rural-water-suppy}},
                  note = {Dataset created 18 August 2015; licence not specified on the dataset page; the portal's Terms and Conditions apply}
                }
            """,
        ),
        Source(
            role="copy",
            platform="GitHub",
            name="WorldBank-Transport/waterdash, app/data/ckan-waterpoints.json",
            url=(
                "https://github.com/WorldBank-Transport/waterdash/blob/64c18a1e4331f7fcd94faec1cce470ade464dfd2/"
                "app/data/ckan-waterpoints.json"
            ),
            license="None of its own (the repository has no licence file); it redistributes the portal's table",
            year="2015",
            files=(RAW_FILE,),
        ),
    )
    data_tags = ("Spatial",)
    split_leaf = "L-FORCED.random"
    time_basis = TimeBasis(
        "ForcedIIDFromTemporal",
        """
        the register is one extract (July 2015) without a date per row, sorted by region, and it compiles mapping
        readings of several years (42.7% of its rows match Pump it Up rows recorded in 2011-2013, with the same status
        on 97.2%). A model trained on it scores the points for their status at a later visit; no order or date links
        the rows to a dated release here, so the step forward stays untested. A dated release (the 2015-2016 file of
        the same page, or the per-point dates of the Ministry's system) would allow the stationary-relation test.
        """,
    )
    download_description = """
        The Tanzania Government Open Data Portal's dataset "Water Points Location in Rural Water Supply" (Ministry of
        Water and Irrigation, Directorate of Rural Water Supply; created 18 August 2015) offered the July 2015 file
        Tanzania-All-Waterpoints-July-2015.csv; the portal (opendata.go.tz, statistics.go.tz) no longer serves it and
        the Wayback Machine holds no copy of the file. The full table survives as the portal's CKAN datastore dump
        (data.takwimu.org, resource a94b3653-55f4-4455-9bed-42b92d5c4370, 86,945 records) committed to the World
        Bank's water dashboard repository. We download it at the pinned commit (42,976,132 bytes,
        md5 c7328e7b591dee539e57a61809de1048):

        mkdir -p local-data-warehouse/tanzania_rural_water_points_2015 && cd local-data-warehouse/tanzania_rural_water_points_2015 && wget -O ckan-waterpoints.json https://raw.githubusercontent.com/WorldBank-Transport/waterdash/64c18a1e4331f7fcd94faec1cce470ade464dfd2/app/data/ckan-waterpoints.json && cd ../../
    """
    curation_comments = """
        We start with ckan-waterpoints.json, the portal's datastore dump of the Ministry of Water's July 2015 register, from the waterdash repository at commit 64c18a1e (86,945 rows, 18 fields).

        - Prediction point: a point of the register before its next visit, with its location, name, water source and population served; the label is the status the mapping visit recorded (task_summary).
        - Licence (a note, and an item of the release checklist): the dataset page states none ("License not specified", Wayback 2018-09-06). The portal's Terms and Conditions (opendata.go.tz/pages/kanuni-na-masharti, Wayback 2017-02-03) read: "The Tanzania Government grants anybody a royalty-free to use the datasets for the following purposes: a. modification or adaptation of the datasets to suit your needs; b. applications developed but SHOULD state clearly in the applications or websites containing the datasets the source of the datasets and the date the datasets were downloaded from this portal; c. copying, distribution or transmission of the datasets; d. You must not use the data for purposes considered inappropriate and/or misleading to the general public." The 2020 version of the same page (Wayback 2020-04-29) grants "a royalty-free license to use the information ... for any lawful purposes ... whether commercially or non-commercially", with an attribution statement and a link, under the laws of Tanzania. The waterdash repository has no licence file of its own; it only redistributes the portal's table. The download date to cite is unknown (the dump was committed on 2015-12-11).
        - Files: the portal's dataset page also listed all-waterpoints-2015-2016.csv, a later reading of the same register; no copy of it was found (the file URL returns 404 and is not archived), so only the July 2015 table is read.
        - We drop `STATUS`: the label in seven levels (its four non-functional levels give how long the point has been broken).
        - We drop `HARDWARE_PROBLEM`: the visit's description of the failure. Points without a problem are 83.6% functional, points with a pump, engine, pipe or source problem 87-96% not functional (decision table; LEAK-10).
        - We drop `WATER_QUANTITY`: read at the same visit; a point recorded dry is 96.6% not functional and one of unknown quantity 76.1% (decision table; LEAK-10). With it the 5-fold log loss of LightGBM (outlet type among the features) falls from 0.572 to 0.487 (ROC AUC of not functional 0.864 to 0.914).
        - We drop `WATER_QUALITY`: read at the same visit, and its unknown level (no water could be drawn) is 84.5% not functional, 68-96% in 9 of 10 source types (rainwater harvesting 47%, 53 rows) against 23-62% where the quality was read (missingness that encodes the outcome, LEAK-10); log loss 0.572 without it, 0.560 with it, 0.560 with unknown as missing.
        - We drop `WATERPOINT`, the outlet type: it is recorded "OTHER" where the hand pump is broken or gone. 77.3% of points with a stolen pump and 22.6% with a broken pump are "OTHER", 3.2% of points without a problem; on shallow wells 3,620 of the 4,727 "OTHER" points have a broken or stolen pump or engine, against 3,785 of 16,401 hand pumps (decision table). A depth-6 tree on the register fields (leaves of 300 or more) finds three groups of 306-452 "OTHER" shallow wells that are 98.0-99.6% not functional (LEAK-38's near-certainty test, so LEAK-10 applies). Log loss 0.572 with it, 0.624 without.
        - We drop the 4,762 points under construction (from `HARDWARE_PROBLEM`; 95.9% not functional): not yet in service, so not in the task's cohort (LEAK-36, LEAK-22).
        - We drop `_id` (the datastore's row number, in region order) and `WATER_POINT_CODE`: an identifier that repeats (554 codes on 1,121 rows, 421 of them across villages).
        - We drop 74 rows that repeat another on every field but `_id`, and after the column drops a further 118 rows equal to another on every kept column and the label (the same name, coordinates and place, differing only in a dropped visit reading or the non-functional duration): one point recorded twice. No kept row has a copy with another label.
        - `population_served`: 0 (68,414 rows, "not recorded") and 1 (4,184 rows) are set to missing (973 more are blank). The 1 is no population of a communal point, and it is class-dependent: in the 28 districts where 10-90% of points carry it, those points are 70.5% functional and 0.9% in need of repair, against 53.2% and 9.8% (decision table). Log loss 0.5724 with both kept, 0.5755 with both missing (LightGBM, 5 folds, the outlet type still among the features).
        - `water_point_name` becomes `water_point_name_id`, a stable id per distinct name (upper case, spaces collapsed; the same name gets the same id, numbered in the sorted order of the names; CLEAN-4): 33,219 of the shipped points (40.5%) are named "KWA <name>" ("at <name>'s"), 16,030 of them with two or more words after KWA, mostly a householder's name, at coordinates given to up to 8 decimals. The name alone carries no measurable status: dropping it leaves the skill unchanged (0.035 without the place columns, with or without it). The placeholders "NONE" (every point of Kilolo district), "UNKNOWN", "NO NAME" and "0" (839 rows) are missing.
        - `source_type`: "MACHINE-DRILLED BOREHOLE" (38 rows, Manyara only) is "MACHINE DBH" spelled out and is mapped to it.
        - Potential leak, kept on purpose: `source_type` "UNKNOWN" (164 rows) is set to missing. Those points are 68.9% not functional against 36.3%, and 59.1% of them have an unknown water quantity against 1.7% of the rest, so the source was mostly unknown because the visit could see or draw nothing, the mechanism of the dropped water quality's unknown level. At 164 rows (0.2%) it stays as missing rather than costing the column; revisit if a later reading of the register lets the source type be filled in.
        - Empty sub-village names (468 rows) are missing.
        - Dtypes: region, district, source type and the name id categorical; ward (2,760 names), village (9,343) and sub-village (23,165) strings; the name id has 53,098 values.
        - Note: neighbouring points share a status (plausibly the standpipes of one scheme failing together): the nearest point's label agrees with a point's on 70.2% (chance 46.0%), and holding out whole wards cuts the hidden-group probe's skill from 0.610 to 0.433 (whole villages: 0.484). The split stays random, as the use case scores the register's own points and villages again later; a grouped variant would stand for villages or wards never mapped (splits_comment).
        - Anomaly: the names of wards and villages repeat across districts; they are kept as published (the district tells them apart).
    """

    splits_comment = """
        Random 3-fold splits of the register's points, 3 repeats (leaf L-FORCED.random): the use case re-scores the register's own points and villages, and no date or order in this extract allows a step forward, which stays untested. The score is mostly a lookup of neighbours' status from the same reading: 84.4% of test points have a labelled training point within 1 km (median 0.34 km), and untuned LightGBM's skill over the class prior is 0.273 with the place columns (region to sub-village, coordinates) and 0.035 without them. Alternatives weighed (log loss skill, LightGBM): whole villages held out 0.132, whole wards 0.080, whole districts 0.023-0.026 after tuning (untuned below the prior), each for a framing of areas never checked that the use case does not have.
    """

    # Task
    target = "status_group"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The Ministry's register is published as open data without a task; neither the portal, the waterdash "
            "repository nor its dashboard defines a metric, and no paper defines a task on this release. Pump it Up's "
            "classification rate belongs to its competition on another extract (DrivenData competition 7), not to "
            "this release."
        ),
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        with open(raw_dir / RAW_FILE, encoding="utf-8") as fh:
            payload = json.load(fh)
        fields = [f["id"] for f in payload["result"]["fields"]]
        raw = pd.DataFrame(payload["result"]["records"], columns=fields)
        return raw.sort_values("_id", kind="stable").reset_index(drop=True)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw
        # 1. Exact copies: rows equal on every field but the datastore's row number.
        df = df.drop_duplicates(subset=[c for c in df.columns if c != "_id"])
        # 2. The cohort: points in service (not under construction).
        df = df[df["HARDWARE_PROBLEM"] != UNDER_CONSTRUCTION]
        # 3. The label's finer levels, the visit's readings of the failure, and the identifiers.
        df = drop_columns(df, [STATUS, *VISIT_COLUMNS, OUTLET, *ID_COLUMNS])
        df = df.rename(columns=RENAME)
        # 4. Numbers: coordinates and the population served (0 and 1: no population recorded).
        df["longitude"] = pd.to_numeric(df["longitude"])
        df["latitude"] = pd.to_numeric(df["latitude"])
        population = pd.to_numeric(df["population_served"])
        df["population_served"] = population.mask(population.isin(POPULATION_PLACEHOLDERS))
        # 5. Empty sub-village names are missing; the point's name becomes a stable id (placeholders missing); the
        #    source type's unknown level is missing and its two spellings of a machine-drilled borehole are one.
        df["sub_village"] = df["sub_village"].replace("", np.nan)
        df["water_point_name_id"] = _name_ids(df["water_point_name_id"])
        df["source_type"] = df["source_type"].replace(SOURCE_SPELLINGS).replace(SOURCE_UNKNOWN, np.nan)
        df["status_group"] = df["status_group"].map(STATUS_LABELS)
        # 6. One point recorded twice: rows equal on every kept column and the label (they differed only in the
        #    dropped visit readings or the non-functional duration).
        return df.drop_duplicates()

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=["region", "district", "source_type", "water_point_name_id"],
            string=["ward", "village", "sub_village"],
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        problem = raw["HARDWARE_PROBLEM"]
        outlet = pd.crosstab(
            problem.rename("hardware problem"),
            raw[OUTLET].eq("OTHER").map({True: "outlet recorded OTHER", False: "another outlet"}),
        )
        outlet["share OTHER"] = (outlet["outlet recorded OTHER"] / outlet.sum(axis=1)).round(3)
        wells = raw[(raw["SOURCE_TYPE"] == "SHALLOW WELL") & (problem != UNDER_CONSTRUCTION)]
        wells_table = pd.crosstab(
            wells[OUTLET].rename("outlet (shallow wells)"),
            wells["HARDWARE_PROBLEM"]
            .isin(PUMP_PROBLEMS)
            .map({True: "pump or engine broken or stolen", False: "other"}),
        )
        cohort = raw[problem != UNDER_CONSTRUCTION]
        population = pd.to_numeric(cohort["POPULATION SERVED"])
        one = population.eq(1)
        district_share = one.groupby(cohort["DISTRICT"]).transform("mean")
        mixed = cohort[(district_share > 0.1) & (district_share < 0.9)]
        pop_table = pd.crosstab(
            one[mixed.index].map({True: "population 1", False: "any other value"}).rename("population served"),
            mixed["STATUS_GROUP"],
            normalize="index",
        ).round(3)
        return [
            Decision(
                "The visit's hardware problem describes the failure: dropped",
                "Status by `HARDWARE_PROBLEM` on every row of the register.",
                _status_table(raw, "HARDWARE_PROBLEM"),
            ),
            Decision(
                "The visit's water quantity: dropped",
                "Status by `WATER_QUANTITY`; a dry point is a point without water.",
                _status_table(raw, "WATER_QUANTITY"),
            ),
            Decision(
                "The visit's water quality: dropped",
                "Status by `WATER_QUALITY`; the quality is unknown where no water could be drawn.",
                _status_table(raw, "WATER_QUALITY"),
            ),
            Decision(
                "The outlet type is recorded OTHER where the pump is broken or gone: dropped",
                "Points by hardware problem and whether the outlet is recorded `OTHER`, every row of the register.",
                outlet,
            ),
            Decision(
                "Shallow wells: an OTHER outlet is mostly a broken or stolen pump",
                "Points on shallow wells (not under construction) by recorded outlet and pump or engine problem.",
                wells_table,
            ),
            Decision(
                "A population served of 1 is class-dependent: set to missing",
                "Status shares in the districts where 10-90% of points (not under construction) record a population "
                "of 1.",
                pop_table,
            ),
        ]
