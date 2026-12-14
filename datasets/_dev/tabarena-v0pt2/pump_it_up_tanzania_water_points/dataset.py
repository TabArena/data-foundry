"""Curated dataset definition for `pump_it_up_tanzania_water_points` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Grouping,
    Metric,
    NonFeature,
    Source,
    SplitPlan,
    TaskSummary,
    TimeBasis,
    drop_columns,
)

MIRROR_COMMIT = "70c2e78aeecc2bf34983f687aa1163022b6f0c3c"
"""The commit of DrivenData's own GitHub repository `drivendataorg/pump-it-up` we read; its `data/` folder last changed
in 0a30e02e (2017-01-15)."""

RAW_FOLDER = "drivendataorg_pump-it-up"

REGISTER_COMMIT = "64c18a1e4331f7fcd94faec1cce470ade464dfd2"
"""The commit of the World Bank's water dashboard repository `WorldBank-Transport/waterdash` (2015-12-11) that holds the
Ministry of Water's July 2015 register as the portal's datastore dump."""

REGISTER_FILE = "waterdash/ckan-waterpoints.json"

MATCH_CELL = 0.01
"""The position cell, in degrees (about 1.1 km), within which a test point and a register point of the same name are
one point."""

ZERO_MEANS_MISSING = ("gps_height", "construction_year", "population")
"""Columns whose 0 is the survey's blank: in Dodoma, Kagera, Mbeya and Tabora every row has 0 in all three (and in most
of Mwanza's and Shinyanga's), so 0 there is not recorded, not sea level, year 0 or nobody."""

NO_WATER_FINDING = ("amount_tsh",)
"""The total static head ("amount water available to waterpoint"), whose 0 records the visit's no-water finding: within
a district, points with 0 are non functional more often by a median of 30.7 percentage points (66 of 71 districts)."""

PERSON_NAME = r"^KWA\s+(.+)$"
"""A point named "Kwa <name>" ("at <name>'s"): the words after `KWA` are a householder's name."""

PLACEHOLDERS = {
    "funder": ("0", "-", "Unknown", "unknown", "Not Known", "Not known", "not known"),
    "installer": ("0", "-", "Unknown", "unknown", "Not Known", "Not known", "not known"),
}
"""Spellings of "not recorded" in the organisation names (`0` on the same 917 rows in both columns)."""

SAME_VISIT_READINGS = ("quantity", "quantity_group", "water_quality", "quality_group")
"""The water read at the visit that records the status: `dry` (7,166 points) is 97.0% non functional and `unknown`
quality (2,115 points, most likely no water to sample) 84.3%; `quantity_group` is an exact copy of `quantity` and
`quality_group` a grouping of `water_quality`."""

SAME_VISIT_OUTLET = ("waterpoint_type", "waterpoint_type_group")
"""The outlet type, whose `other` level records hardware found removed or broken at the visit (matched to the
Ministry's register: 34.2% stolen and 30.0% broken pumps where pump and outlet are both `other`)."""

CAMPAIGNS = (("2011-06-01", "2011 Feb-May"), ("2012-01-01", "2011 Jun-Dec"), ("2013-01-01", "2012"), (None, "2013"))
"""The mapping's four campaigns, by the visit date: each label covers the visits before its bound and on or after the
previous one. The 36 points dated 2002-2004 (typed dates) fall in the first campaign."""

FOLD_GROUPINGS = (
    (("2011 Feb-May",), ("2012",), ("2011 Jun-Dec", "2013")),
    (("2011 Jun-Dec",), ("2011 Feb-May",), ("2012", "2013")),
    (("2011 Feb-May", "2011 Jun-Dec"), ("2012",), ("2013",)),
)
"""The test campaigns of the three folds of each repeat: three different groupings of the four campaigns into three
folds, so that every campaign is tested alone at least once (7 distinct training sides over the 9 folds)."""

COPIED_COLUMNS = ("payment_type",)
"""`payment_type` is `payment` with its levels renamed one to one (never pay = never pay, pay per bucket = per
bucket, ...)."""


def _match_key(names: pd.Series, longitude: pd.Series, latitude: pd.Series) -> pd.Series:
    """The point's name upper-cased and stripped, and its 0.01-degree cell: one key per point of the mapping."""
    lon = (longitude.astype(float) / MATCH_CELL).round().astype(int).astype(str)
    lat = (latitude.astype(float) / MATCH_CELL).round().astype(int).astype(str)
    return names.astype(str).str.upper().str.strip() + "|" + lon + "|" + lat


def _read_register(path: Path) -> pd.DataFrame:
    """The Ministry's July 2015 register (the portal's datastore dump): one row per record, in the datastore's order."""
    with open(path, encoding="utf-8") as fh:
        payload = json.load(fh)
    fields = [f["id"] for f in payload["result"]["fields"]]
    register = pd.DataFrame(payload["result"]["records"], columns=fields)
    return register.sort_values("_id", kind="stable").reset_index(drop=True)


def _label_from_register(test: pd.DataFrame, register: pd.DataFrame, labelled: pd.DataFrame) -> pd.DataFrame:
    """The competition's unlabelled test points that match one register point one to one, with its status.

    A test point with coordinates matches when its key (:func:`_match_key`) occurs once among the test points, once in
    the register and never among the competition's labelled points (a labelled point with the same key could be the
    register record's point as well); it takes the register's `STATUS_GROUP`, lower-cased (the competition's spelling).
    """
    test = test[test["longitude"] > 1]  # longitude 0 is the blank GPS reading
    test_key = _match_key(test["wpt_name"], test["longitude"], test["latitude"])
    labelled = labelled[labelled["longitude"] > 1]
    labelled_key = _match_key(labelled["wpt_name"], labelled["longitude"], labelled["latitude"])
    register_key = _match_key(register["WATER_POINT_NAME"], register["LONGITUDE"], register["LATITUDE"])
    unique_register = register_key.map(register_key.value_counts()).eq(1)
    status = pd.Series(
        register.loc[unique_register, "STATUS_GROUP"].str.lower().to_numpy(), index=register_key[unique_register]
    )
    one_to_one = (
        test_key.map(test_key.value_counts()).eq(1) & test_key.isin(status.index) & ~test_key.isin(labelled_key)
    )
    return test[one_to_one].assign(status_group=test_key[one_to_one].map(status).to_numpy())


def _hide_person_names(names: pd.Series) -> pd.Series:
    """Upper-case and strip the point names, and replace the person part of "KWA <name>" by an id.

    The id is `KWA <i>`, where `i` is the name's position among the sorted distinct person parts: a stable id that keeps
    which points share a name.
    """
    names = names.astype("string").str.upper().str.strip()
    person = names.str.extract(PERSON_NAME, expand=False)
    ids = {name: f"KWA {i}" for i, name in enumerate(sorted(person.dropna().unique()))}
    return names.where(person.isna(), person.map(ids).astype("string"))


class PumpItUpTanzaniaWaterPoints(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Is a rural water point in Tanzania working, working but in need of repair, or not working, for a point "
            "whose status was not checked in the mapping campaigns the model learnt from?"
        ),
        use_case=(
            "A district or Ministry of Water engineer plans a repair round from the water-point register before field "
            "teams have checked the points, and sends crews first to the points likely broken or in need of repair "
            '(the competition\'s maintenance use: "which waterpoints will fail").'
        ),
        row=(
            "One water point as recorded by the national water-point mapping (GeoData Consultants for the Ministry of "
            "Water, region by region, 2011-2013; 36 rows dated 2002-2004): the competition's labelled set with exact "
            "copies dropped, and those of its unlabelled test points that match the Ministry's July 2015 register one "
            "to one, labelled from the register (13% of rows)."
        ),
        predicted=(
            "The point's status at the mapping visit: functional, functional needs repair, or non functional (the "
            "source's three classes; for the added test points, the status the register records)."
        ),
        known=(
            "The register's description of the point: where it is, its altitude, who funded and built it and when, "
            "the pump and source type, who manages it and how users pay, and the population served. Not what the "
            "visit itself read: the quantity and quality of water, the static head, the outlet type, or the date of "
            "the visit."
        ),
        split=(
            "Whole mapping campaigns (four, by the visit date: 2011 Feb-May, 2011 Jun-Dec, 2012, 2013) are held out, "
            "three folds over them in three different groupings, each campaign tested alone at least once, so the "
            "test points come from a campaign the model has not seen; a fold also trains on later campaigns."
        ),
        changes=(
            "We drop what the visit read (water quantity and quality, the static head, the outlet type, the visit "
            "date), hold out whole mapping campaigns instead of random points, set recorded zeros and placeholders to "
            "missing, drop exact copies and copied columns, hide householders' names in the point names behind a "
            "stable id, and add 8,673 of the competition's unlabelled test points labelled from the Ministry's July "
            "2015 register."
        ),
        fit="approximate",
        fit_reason=(
            "Features and status come from one visit, so the mapping's description of a point stands in for a "
            "register read before it; the pump type's 'other' level may in part record a pump found removed. A "
            "campaign not yet seen stands in for a later status, which one mapping cannot test. On 13% of rows the "
            "status is the register's (99.86% agreement on matched labelled points)."
        ),
    )

    # Dataset
    unique_name = "pump_it_up_tanzania_water_points"
    domain = "industry & manufacturing"  # infrastructure maintenance; no closer value in data_foundry.schema.Domain
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/",
            license=(
                "DrivenData competition rules: the data may be used solely for the purpose and duration of the "
                "competition and may not be redistributed; no open licence."
            ),
            year="2015",
            bibtex=r"""
                @misc{drivendata2015pumpitup,
                  author = {{DrivenData} and {Taarifa} and {Tanzania Ministry of Water}},
                  title = {Pump it Up: Data Mining the Water Table},
                  year = {2015},
                  howpublished = {\url{https://www.drivendata.org/competitions/7/pump-it-up-data-mining-the-water-table/}},
                  note = {DrivenData practice competition 7; data from the Taarifa waterpoints dashboard and the Tanzania Ministry of Water}
                }
            """,
        ),
        Source(
            role="copy",
            platform="GitHub",
            url=f"https://github.com/drivendataorg/pump-it-up/tree/{MIRROR_COMMIT}/data",
            license=None,  # the repository states no license; the competition rules above still apply
            year="2017",
            name="DrivenData's own GitHub repository of winning solutions, folder data/",
            files=(
                f"{RAW_FOLDER}/training_values.csv",
                f"{RAW_FOLDER}/training_labels.csv",
                f"{RAW_FOLDER}/test_values.csv",
            ),
        ),
        Source(
            role="part",
            platform="GitHub",
            name="the Ministry of Water's register of July 2015, the label of the added test points",
            url=(
                f"https://github.com/WorldBank-Transport/waterdash/blob/{REGISTER_COMMIT}/app/data/ckan-waterpoints.json"
            ),
            license=(
                "Tanzania Government Open Data Portal: none on the dataset page; the portal's Terms and Conditions "
                "grant royalty-free use, modification and redistribution with attribution of the source and the "
                "download date. The waterdash repository has no licence file of its own."
            ),
            year="2015",
            files=(REGISTER_FILE,),
        ),
    )
    data_tags = ("Spatial",)
    split_leaf = "L-FORCED.groups"
    time_basis = TimeBasis(
        "ForcedGroupedFromTemporal",
        """
        one national water-point mapping, carried out region by region in four campaigns from 2011 to 2013 (2011
        Feb-May, 2011 Jun-Dec, 2012, 2013), each over its own regions (93.7% of a district's points, weighted by
        points, fall in one campaign); the use case reads forward ("which waterpoints will fail"), and one mapping has
        no later status of the same points. Forward campaign windows would train on 31% to 59% of the points, under
        the half the windows need. The stationary-relation test is inconclusive: 2012's points score alike trained on
        the earlier campaigns only and on the later campaign only (log loss 0.828 and 0.829 at 27,907 points;
        regularised LightGBM, 5 seeds), and both lose about 0.03 to a mix of both (0.798), so the gap of 0.050 measured
        against as many points of all other campaigns is the mix's wider region coverage, not a change over time;
        2013's whole districts rerun at 0.023 (SD 0.020) worse from the earlier campaigns. No person gave a reason and
        the risk of a forced split was not declined, so whole campaigns are held out, and a fold also trains on later
        campaigns. Not tested: a later status of the same points, and a campaign after 2013.
        """,
        set_by="Andrej",
        on="2026-12-12",
        note="review issue 9 B (leaf L-FORCED.periods on a not-flat reading, issue 4 c, before); "
        "`RetrospectiveFillIn` on whole districts before that",
    )
    download_description = f"""
        DrivenData's competition files need a logged-in account and its rules forbid redistribution. We download the
        byte-identical copies in DrivenData's own GitHub repository of winning solutions (drivendataorg/pump-it-up,
        folder data/, commit {MIRROR_COMMIT}; the folder was last changed on 2017-01-15). Downloaded on 2026-11-29:

        mkdir -p local-data-warehouse/pump_it_up_tanzania_water_points/{RAW_FOLDER}
        cd local-data-warehouse/pump_it_up_tanzania_water_points/{RAW_FOLDER}
        for f in training_values.csv training_labels.csv test_values.csv; do curl --fail -sSL -o $f https://raw.githubusercontent.com/drivendataorg/pump-it-up/{MIRROR_COMMIT}/data/$f; done

        md5: training_values.csv 7f81583401fcd17fd588208179f22441, training_labels.csv 743edfcd5364347eae58377a8788d54d,
        test_values.csv 76b3f3b6ae95a0fc283c8f7afab09017.
        The same md5 sums hold for the Wayback Machine's captures (2020-12-31) of DrivenData's original public S3
        files, s3.amazonaws.com/drivendata/data/7/public/4910797b-ee55-40a7-8668-10efd5c1b960.csv (training set
        values) and .../0bf8bc6e-30d0-4c50-956a-603fc693d966.csv (training set labels), the public URLs that the
        competitors' code in the same repository (aratik/WaterPumpsGBM.R) reads; no capture of the competition's data
        page was found to show the link itself.

        The labels of the added test points come from the Ministry of Water's register "Water Points Location in Rural
        Water Supply - July 2015" (Tanzania Government Open Data Portal; the portal no longer serves the file). Its
        CKAN datastore dump (data.takwimu.org resource a94b3653-55f4-4455-9bed-42b92d5c4370, 86,945 records) is
        committed to the World Bank's water dashboard repository; we read it at the pinned commit
        ({REGISTER_COMMIT}, 2015-12-11; 42,976,132 bytes, md5 c7328e7b591dee539e57a61809de1048):

        mkdir -p local-data-warehouse/pump_it_up_tanzania_water_points/waterdash
        curl --fail -sSL -o local-data-warehouse/pump_it_up_tanzania_water_points/{REGISTER_FILE} https://raw.githubusercontent.com/WorldBank-Transport/waterdash/{REGISTER_COMMIT}/app/data/ckan-waterpoints.json
    """
    curation_comments = """
        We start with training_values.csv and training_labels.csv of the competition (the labelled training set), from DrivenData's own GitHub repository drivendataorg/pump-it-up, joined on id, and add the points of its unlabelled test_values.csv that the Ministry's July 2015 register labels (below).

        - Prediction point: a planner reads the register for points whose status has not been checked, before a repair round. The register's description of a point (location, altitude, funder, installer, construction year, pump and source type, management, payment, population, scheme, permit) stands for what is known then; in this data it was recorded at the same mapping visit as the status (USE-3), so the fit is approximate. A campaign held out stands in for a later status; the competition scored a random sample of the same mapping.
        - Provenance: DrivenData's rules give the data for competition use only ("solely for the purpose and duration of the Competition") and forbid participants to "transmit, duplicate, publish, redistribute or otherwise provide or make available the Data"; no licence is stated. The curator (Andrej, 2026-11-29) chose to build from a public re-upload; whether the benchmark may ship it is his open question. The copy read is DrivenData's own repository (commit 70c2e78a); both files are byte-identical (md5) to the Wayback Machine's 2020-12-31 captures of DrivenData's original public S3 files, two independent copies (download_description). As for any public dataset, the labels can be looked up: 86% of rows are in DrivenData's public labelled training file and can be found there by coordinates and name (log loss 0.777 to 0.125 with the label joined), the dropped visit columns rejoin for 98.7% of rows, and the added labels are the register's public status (second review round, 2026-12-12); this is no flaw of the task (PROV-15, EV-4). The shape of the labelled set matches the competition's: 59,400 rows, id plus 39 features, labels 54.3% functional, 7.3% functional needs repair, 38.4% non functional.
        - Added test points (the curator's call, 2026-12-01: "If log loss improves this is clearly the same data for the same task from the same source. The competition likely also took it from the source we are now using."): the competition's test_values.csv (14,850 points of the same mapping, all 39 features, no label; the competition scored them privately) is matched to the Ministry of Water's register of July 2015 (86,945 records, read from the portal's datastore dump at the pinned waterdash commit). A test point with coordinates (14,393) matches when its name, upper-cased and stripped, and its 0.01-degree cell occur once among the test points, once in the register and never among the competition's labelled points; 8,673 points match one to one and take the register's `STATUS_GROUP`, lower-cased: 54.3% functional, 7.0% functional needs repair, 38.7% non functional (the labelled set: 54.3%, 7.3%, 38.4%). The key is unique over the labelled and the test points together on the curator's call (Andrej, 2026-12-12, review issue 12 B): 105 more test points share name and cell with a labelled point (another competition id), and their register label agreed with that point's own label on only 82.9%, so some took their neighbour's register record; they are left out. On the labelled set the same match agrees with the competition's label on 99.86% of points (34,716). In the raw frame they follow the labelled rows; they get the same cleaning, and none is an exact copy of another row; 5 are dated 2004, the rest 2011-2013; they fall in 120 of the 125 districts. The register is retired as a dataset of its own (a duplicate release of this mapping, with about ten columns); here it supplies only these labels, under the portal's terms (use and redistribution with attribution). In the register, at least 879 shipped points (705 labelled and 174 added) are recorded as under construction (next bullet). Measured on the district folds used before 2026-12-09 (untuned LightGBM, 400 trees, 3 folds x 3 repeats, `wpt_name` left out, scored on the competition's labelled rows, with the 8,778 points of the match before the 105 left out): log loss 0.960 with the labelled rows alone, 0.943 with the added points (better on 9 of 9 folds; both above the class priors' 0.891, as an untuned 400-tree model overfits); accuracy 0.652 with and without (higher on 6 of 9 folds).
        - Kept: the points the Ministry's register records as under construction. Matched to the register where name and 0.01-degree cell are unique on both sides (43,389 of 68,012 points), 879 shipped points (705 labelled, 174 added) are `UNDER CONSTRUCTION` in its `HARDWARE_PROBLEM` field, a lower bound since about a third of the points have no such match; 92.5% are non functional against 37.9% of the other matched points, so their label mostly means not yet in service. They stay on the curator's call (Andrej, 2026-12-12, review issue 11 A): the competition, this dataset's source task, kept them with their labels (LEAK-22: follow the source's cohort), and a drop would make the cohort depend on which points a second release happens to match. `tanzania_rural_water_points_2015`, the register's own release (retired as a duplicate of this one), dropped 4,762 such points: it had no source task whose cohort to follow. Dropping the matched ones changed log loss on the other points by -0.0016 (SD 0.0015), noise.
        - Files left out: SubmissionFormat.csv (no data), and the 6,177 test points without a one-to-one match (457 without coordinates).
        - Dropped `quantity` and its exact copy `quantity_group` (LEAK-1, USE-3): the quantity of water read at the visit that records the status. `dry` (7,166 points, 10.5%) is 97.0% non functional: a point that gives no water is not operational, which is what the label says ("non functional - the waterpoint is not operational"). A planner choosing which points to visit does not know it.
        - Dropped `water_quality` and its grouping `quality_group` (LEAK-10): also read at the visit. Their `unknown` level (2,115 points, most likely no water to sample) is 84.3% non functional, against 18.0-64.7% for every level that was read (the high end the small `fluoride abandoned` level); on the same register, the Ministry's July 2015 release, unknown quality is 68-96% not functional within every source type.
        - Dropped `waterpoint_type` and its grouping `waterpoint_type_group` (LEAK-10, LEAK-38): their `other` level (7,325 points) is 81.9% non functional and records hardware found removed or broken at the visit. Matched to the Ministry's July 2015 register by name and position (38,301 labelled points with the same status), its `HARDWARE_PROBLEM` field reads: where pump and outlet are both `other` (3,111 points), 34.2% stolen pumps, 30.0% broken, 17.0% no problem and 88.0% non functional, against 0.9%, 8.9%, 64.6% and 33.5% where neither is; 3,043 of the 3,111 are `OTHER` in the register's own outlet field, which that release drops for the same reason.
        - Dropped `amount_tsh` (total static head, "amount water available to waterpoint"; LEAK-10, LEAK-38), on the curator's call (Andrej, 2026-12-12, review issue 10 B): its blank (0) records the visit's no-water finding. Within a district, points with 0 are non functional more often by a median of 30.7 percentage points (66 of 71 districts), and still by 24.6 points on points the visit did not read dry; 79.4% of the points read dry have 0, against 47.1% of those read enough. Where a region records it for most points, 0 is 48.2% non functional against 19.9% above 0. Dropping it changed log loss by -0.009 to +0.0005 on the campaign folds (three reruns), so it costs nothing.
        - Potential leak, kept on purpose: `extraction_type`, `extraction_type_group` and `extraction_type_class` share one `other` level (7,405 points, 80.8% non functional; 5,451 of them also `other` outlets). On the matched labelled points, extraction `other` with a named outlet (1,120 points) has 5.4% stolen pumps, 23.4% broken and 42.1% no problem (0.9%, 8.9% and 64.6% where neither is `other`): a graded difference, not a record of removed hardware. After the drops above, no group of at least 300 points of a depth-6 tree is above 85.6% non functional. The three columns carry 0.049 log loss (regularised LightGBM, the 9 district splits used before 2026-12-09, measured 2026-12-01: 0.845 against 0.895 without them; accuracy 0.658 against 0.611): 0.027 on the points with a named pump type, 0.234 on the `other` points, each about half of the total. Matched to the register (same status), 73.3% of the 1,776 points with a pump or engine stolen are `other`, against 4.2% of the 25,753 with no hardware problem; the stolen points are 2.6% of the test points and carry 15% of the gain (about 0.008, or 0.012 scaled to the unmatched points), while the points with no hardware problem still gain 0.047 (8 of 9 splits; `other` there 38.8% non functional against 9.9% for named pumps). Kept on the curator's call (Andrej, 2026-12-01, review issue 3 a): mostly the pump type a planner holds, with a bounded share that records the visit's finding. Revisit if a codebook says `other` is written at the visit.
        - `date_recorded` is the date of the mapping visit that records the status, which a planner does not hold for a visit not yet made: it stays in the frame as a non-feature (time-column actor test) and is no model input; as a feature it added 0.002 accuracy (labelled set).
        - Dropped `id` (a random competition key: correlation with the recording date 0.004), `recorded_by` (one value, GeoData Consultants Ltd) and `payment_type` (`payment` with its seven levels renamed one to one).
        - Missing values: `longitude` 0 with `latitude` -2e-08 (1,812 points in Mwanza and Shinyanga) is the blank GPS reading, set to missing. `gps_height`, `construction_year` and `population` are 0 for every point of Dodoma, Kagera, Mbeya and Tabora and for 88% and 97% of Mwanza's and Shinyanga's: the mapping did not record them there, so 0 is set to missing in all three (23,473, 23,728 and 24,413 points). A few true zeros may go with them: altitudes near sea level on the coast (under 1% of Dar es Salaam's and Pwani's points read 0) and points with no users (22% of Iringa's points read 0 people). `population` of exactly 1 (8,050 points, 53.5% non functional against 34.6% above 1 on the labelled set) is no count of people around a public point and is set to missing, as the Ministry's July 2015 release does. A blank `population` leans non functional (48.2% against 34.5% filled, inside the 15 regions that fill it for most points): a graded difference, and a design population is a register field a planner holds, so it stays (review issue 10 B). `funder` and `installer` read `0` on the same 917 points, and `-`, `Unknown` or `Not known` in other spellings on a few more: set to missing.
        - Kept as published: the coarser groupings `extraction_type_group`, `extraction_type_class`, `management_group`, `source_type` and `source_class` (each a function of a finer column that merges levels, no exact copy), `region_code` and `district_code` (codes that do not map one to one to region names: Shinyanga carries codes 11, 14 and 17), `num_private` (not documented, 98.7% zeros), and the free-text spellings of `funder` (2,033 values) and `installer` (2,294, e.g. `DWE`, `Government`, `Commu`).
        - Anomaly: 36 points are dated 2002 or 2004 although the mapping ran from 2011 to 2013, and 11 points were built after their recording year; most likely typed dates, kept as published.
        - Duplicates: we drop the 61 rows that repeat another row in every kept column and the label, the visit date aside (LEAK-19): 72 rows of the labelled set were exact copies on all 39 raw features, and more became copies once the visit's readings were dropped. Three pairs that differ only in the label stay (3 label-conflicting groups, 6 rows over all 29 inputs; `dataset_conflicting_duplicate_rows` counts 2), one of them already in the raw features, two created by the drops. 59,339 labelled points remain, and with the 8,673 added test points (none a copy) 68,012. A dropped copy could have been dated in another campaign than the row it repeats, so the drop also keeps a point from sitting on both sides of the split.
        - Householders' names (CLEAN-4), on the curator's call (Andrej, 2026-12-12, review issue 13 B; the names were kept as published on 2026-12-01, issue 2 A): 24,921 of the 68,012 point names (36.6%) read "Kwa <name>" ("at <name>'s"), 12,455 with two or more words after "Kwa", each beside coordinates. `wpt_name` is upper-cased and stripped, and the name after `KWA` is replaced by a stable id (`KWA 0` to `KWA 20143`, the position of the name among the sorted distinct names), so points that share a householder's name share the id and the place words stay. The register match runs on the published names, before the id is made. On the district folds used before 2026-12-09 the name scored log loss 0.807 as published, 0.810 with a stable id and 0.812 dropped (issue 2).
        - Dtypes: categorical for the administrative units, organisations, scheme names, pump, source, management and payment types and the two yes/no flags (`public_meeting`, `permit`, with missing); `wpt_name` (43,173 distinct names such as SHULENI "at the school", ZAHANATI "dispensary") as text, its placeholders `NONE` (3,603 points), `NOT KNOWN`, `UNKNOWN` and `NO NAME` kept as text, unlike those of `funder` and `installer`.
        - Metric: log loss over the three classes, in place of the competition's classification rate (accuracy), on the curator's call (Andrej, 2026-12-01, review issue 5 B; MET-4 for a practice competition, MET-8). The use case sends crews first to the points most likely broken, a ranking by probability, while accuracy ignores "functional needs repair": on the 9 district splits used before 2026-12-09 a regularised LightGBM predicts it for 43 of 204,351 test points (recall 0.002) although it ranks the class at ROC AUC 0.61. Log loss 0.845 against 0.890 for the class priors; accuracy 0.658 against 0.543 for the majority class. On the campaign folds (2026-12-09, the same model): log loss 0.846 against 0.889 for the class priors, accuracy 0.641 against 0.540, 'functional needs repair' predicted for 305 of 204,351 test points; on the three groupings shipped since 2026-12-12 (68,012 points): log loss 0.837 against 0.889, accuracy 0.647 against 0.535, the class predicted for 449 of 204,036 test points. Under the campaign shift log loss and ranking can disagree (second review round, 2026-12-12: a 10-column model scores log loss 0.833 against 0.847 for the full one, but ROC AUC 0.689 against 0.722); log loss stays.
    """

    # Task
    target = "status_group"
    problem_type = "multiclass_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "The competition scored the classification rate (accuracy; DrivenData's leaderboard, archived at "
            "https://web.archive.org/web/20191207212710/https://www.drivendata.org/competitions/7/"
            "pump-it-up-data-mining-the-water-table/leaderboard/), overruled on the curator's call of 2026-12-01 for "
            "an open-ended practice competition (MET-4, MET-8): the use case ranks points for repair crews by how "
            "likely they are broken, so the probabilities of all three classes are scored. On the 9 district "
            "splits used before 2026-12-09 (68,117 points, regularised LightGBM, 2026-12-01) accuracy is reached by almost never predicting "
            "'functional needs repair' (43 of 204,351 test predictions, recall 0.002), though the model ranks that "
            "class above chance (ROC AUC 0.61 against the rest): accuracy 0.658 against 0.543 for the majority class, "
            "log loss 0.845 against 0.890 for the class priors."
        ),
    )
    grouping = Grouping(
        on="campaign",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a campaign of the national mapping, by the visit date `date_recorded` (built in `_clean` as the group key only, no input): 2011 Feb-May (20,852 points, with the 36 dated 2002-2004), 2011 Jun-Dec (11,928), 2012 (7,374) and 2013 (27,858). The bounds are calendar cuts: "2012" and "2013" are one push from October 2012 to March 2013, cut at New Year (Shinyanga, Mara and Tabora straddle it). Each campaign mapped its own regions, a near-disjoint block, so a held-out campaign has no checked points of its own and none of its neighbours' status from the same visits (under random folds 81% of test points have a labelled point within 1 km), and `ward`, `lga` and `subvillage` are mostly unseen in a test fold. The competition's use reads forward ("A smart understanding of which waterpoints will fail can improve maintenance operations"); a campaign the model has not seen is the nearest the one mapping gives. The competition scored a random sample of points of the same mapping.
        """,
    )
    splits_comment = """
        Leaf L-FORCED.groups of the split tree (a survey; the use case reads forward; the visit date orders the
        points; forward windows fall under half the points; the stationary-relation test is inconclusive, no person
        gave a reason and the risk was not declined): whole mapping campaigns are held out, `ForcedGroupedFromTemporal`,
        on the curator's calls (Andrej, 2026-12-09, review issue 4 c, whole campaigns; 2026-12-12, issue 9 B, the leaf
        and the inconclusive reading; whole districts, `RetrospectiveFillIn`, before). The 3 folds x 3 repeats are
        three different groupings of the four campaigns, set by hand so that every campaign, 2013 included, is tested
        alone at least once (issue 8 B, 2026-12-12; a shuffled group 3-fold draw had repeated one partition, leaving 2
        groupings): the 9 folds have 7 distinct training sides.

        | repeat | test campaigns            | test points | train share |
        |--------|---------------------------|-------------|-------------|
        | 1      | 2011 Feb-May              | 20,852      | 69.3%       |
        | 1      | 2012                      | 7,374       | 89.2%       |
        | 1      | 2011 Jun-Dec, 2013        | 39,786      | 41.5%       |
        | 2      | 2011 Jun-Dec              | 11,928      | 82.5%       |
        | 2      | 2011 Feb-May              | 20,852      | 69.3%       |
        | 2      | 2012, 2013                | 35,232      | 48.2%       |
        | 3      | 2011 Feb-May, 2011 Jun-Dec| 32,780      | 51.8%       |
        | 3      | 2012                      | 7,374       | 89.2%       |
        | 3      | 2013                      | 27,858      | 59.0%       |

        Regularised LightGBM (500 trees) scores log loss 0.837 (0.766 to 0.952) against 0.889 for the class priors,
        better on 8 of 9 folds for this configuration; it loses only on the fold that holds out 2011 Jun-Dec and 2013
        together, training on 41.5% of the points (0.952 against the priors' 0.922); 2011 Jun-Dec alone scores 0.871
        against 0.910 and 2013 alone 0.888 against 0.920. Other configurations sat at the priors on 2011 Jun-Dec and
        2013 alone (0.917 / 0.921 against 0.911 / 0.920), while a count-encoded model beat the priors on every
        distinct test set. Forward windows (2011 Jun-Dec, 2012 and 2013 on the earlier campaigns) would train on 31%
        to 59% of the points and lose to the priors on 2011 Jun-Dec (0.977 against 0.911). Whole districts (125, the
        split before) scored 0.845 against 0.890 on the same model; random points 0.587, where 81% of test points have
        a labelled point within 1 km. Every point has one row, so no point sits on both sides. Recording differs by
        campaign: `gps_height`, `population` and `construction_year` are 78% to 96% missing in 2011 Jun-Dec and 2012
        against 7% to 61% in the others, which comes with holding out whole campaigns.
    """

    accepted_check_warnings = {
        "groups_test_groups_few": (
            "Decided (Andrej, 2026-12-09, review issue 4 c; 2026-12-12, issues 8 B and 9 B): the four mapping "
            "campaigns are the periods the visit date gives (2011 Feb-May, 2011 Jun-Dec, 2012, 2013), and whole "
            "campaigns are held out (leaf L-FORCED.groups); each fold tests one or two campaigns, 7,374 to 39,786 "
            "points, in three different groupings."
        ),
        "groups_largest_share_high": (
            "Decided (Andrej, 2026-12-09, review issue 4 c; 2026-12-12, issue 8 B): 2013 is the largest campaign, "
            "27,858 of 68,012 points (41.0%; it mapped ten regions); it is tested alone once (training on 59.0% of "
            "the points) and together with another campaign twice (41.5% and 48.2%)."
        ),
    }

    non_features = (
        NonFeature(
            "date_recorded",
            "other",
            "The date of the mapping visit that records the status; a planner holds no date of a visit not yet made.",
        ),
    )

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        # One repeat per grouping of FOLD_GROUPINGS, its folds in the order listed; a fold trains on every other point.
        campaign = df["campaign"].astype(str).reset_index(drop=True)
        labels = {label for _bound, label in CAMPAIGNS}
        assert set(campaign) == labels, set(campaign)
        splits = {}
        for repeat, grouping in enumerate(FOLD_GROUPINGS):
            assert sorted(c for fold in grouping for c in fold) == sorted(labels), grouping
            folds = {}
            for fold, tested in enumerate(grouping):
                in_test = campaign.isin(tested).to_numpy()
                folds[fold] = (np.flatnonzero(~in_test).tolist(), np.flatnonzero(in_test).tolist())
            splits[repeat] = folds
        return SplitPlan(splits=splits)

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        folder = raw_dir / RAW_FOLDER
        values = pd.read_csv(folder / "training_values.csv")
        labels = pd.read_csv(folder / "training_labels.csv")
        labelled = values.merge(labels, on="id", how="inner", validate="one_to_one")
        # The competition's unlabelled test points, labelled from the Ministry's register where they match one to one;
        # the competition's labelled rows come first.
        recovered = _label_from_register(
            pd.read_csv(folder / "test_values.csv"), _read_register(raw_dir / REGISTER_FILE), labelled
        )
        return pd.concat([labelled, recovered], ignore_index=True)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        # 1. Identifiers, a constant and a copied column.
        df = drop_columns(df, ["id", "recorded_by", *COPIED_COLUMNS])
        # 2. What the visit read: the water's quantity and quality, the outlet found (LEAK-1, LEAK-10), and the static
        # head, whose blank records the visit's no-water finding (LEAK-10, LEAK-38).
        df = drop_columns(df, [*SAME_VISIT_READINGS, *SAME_VISIT_OUTLET, *NO_WATER_FINDING])
        # 3. Blank GPS readings, the survey's zeros for not recorded, a population of 1 and the organisations' blanks.
        no_gps = (df["longitude"] == 0) & (df["latitude"].abs() < 1e-6)
        df.loc[no_gps, ["longitude", "latitude"]] = np.nan
        for column in ZERO_MEANS_MISSING:
            df[column] = df[column].where(df[column] != 0)
        df["population"] = df["population"].where(df["population"] != 1)
        for column, values in PLACEHOLDERS.items():
            df[column] = df[column].where(~df[column].isin(values))
        # 4. The yes/no flags as words, missing kept.
        for column in ("public_meeting", "permit"):
            df[column] = df[column].map({True: "Yes", False: "No"})
        # 5. Householders' names (CLEAN-4): the point's name upper-cased and stripped, and the name after `KWA` replaced
        # by a stable id, the same name the same id (the register match in `_load_raw` has already run).
        df["wpt_name"] = _hide_person_names(df["wpt_name"])
        # 6. Exact copies that agree on the label (the visit date, no feature, aside); a conflicting pair stays.
        df = df.drop_duplicates(subset=[c for c in df.columns if c != "date_recorded"], keep="first")
        # 7. The mapping campaign of the visit, the split's group key (no input).
        visit = pd.to_datetime(df["date_recorded"])
        df["campaign"] = CAMPAIGNS[-1][1]
        for bound, label in reversed(CAMPAIGNS[:-1]):
            df.loc[visit < bound, "campaign"] = label
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=[
                "funder",
                "installer",
                "basin",
                "subvillage",
                "region",
                "region_code",
                "district_code",
                "lga",
                "ward",
                "public_meeting",
                "scheme_management",
                "scheme_name",
                "permit",
                "extraction_type",
                "extraction_type_group",
                "extraction_type_class",
                "management",
                "management_group",
                "payment",
                "source",
                "source_type",
                "source_class",
                "campaign",
            ],
            string=["wpt_name"],
            datetime={"date_recorded": "%Y-%m-%d"},
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        quantity = pd.crosstab(raw["quantity"], raw["status_group"], margins=True, margins_name="all")
        quality = pd.crosstab(raw["water_quality"], raw["status_group"], margins=True, margins_name="all")
        outlet = pd.crosstab(raw["waterpoint_type"], raw["status_group"], margins=True, margins_name="all")
        zeros = (
            raw[[*ZERO_MEANS_MISSING, *NO_WATER_FINDING]]
            .eq(0)
            .groupby(raw["region"])
            .mean()
            .round(3)
            .assign(points=raw.groupby("region").size())
        )
        recorded = raw.groupby("region")["amount_tsh"].transform(lambda s: s.ne(0).mean() > 0.5)
        head = pd.crosstab(
            raw.loc[recorded, "amount_tsh"].eq(0).map({True: "0 (blank)", False: "above 0"}),
            raw.loc[recorded, "status_group"],
            normalize="index",
        ).round(3)
        head["points"] = raw.loc[recorded, "amount_tsh"].eq(0).map({True: "0 (blank)", False: "above 0"}).value_counts()
        return [
            Decision(
                "The quantity of water read at the visit is dropped",
                "A dry point gives no water, which is what non functional means; a planner does not know it before "
                "the visit. Points by quantity and status (raw rows).",
                quantity,
            ),
            Decision(
                "The water quality read at the visit is dropped",
                "Unknown quality (no sample, most likely no water) is 84.3% non functional, against 18.0-64.7% for "
                "every level that was read. Points by water quality and status (raw rows).",
                quality,
            ),
            Decision(
                "The outlet type is dropped",
                "Its `other` level records hardware found removed or broken at the visit: matched to the Ministry's "
                "July 2015 register, points whose pump and outlet are both `other` have 34.2% stolen and 30.0% broken "
                "pumps, against 0.9% and 8.9% where neither is. Points by outlet type and status (raw rows).",
                outlet,
            ),
            Decision(
                "Zeros of altitude, construction year and population are missing values",
                "Share of zeros by region (raw rows; static head, dropped, for comparison): whole regions have 0 in "
                "all of them, the survey's blank.",
                zeros,
            ),
            Decision(
                "The static head (`amount_tsh`) is dropped",
                "Where a region records it for most points, a 0 leans strongly non functional: the blank records "
                "the visit's no-water finding, which a planner lacks before the visit. Status shares by blank or not "
                "(raw rows of those regions).",
                head,
            ),
        ]
