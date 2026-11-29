"""Curated dataset definition for `pump_it_up_tanzania_water_points` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from data_foundry.v2 import (
    AbstractCuratedDataset,
    Decision,
    FeatureTypes,
    Grouping,
    Metric,
    NonFeature,
    Source,
    TaskSummary,
    TimeBasis,
    drop_columns,
)

MIRROR_COMMIT = "70c2e78aeecc2bf34983f687aa1163022b6f0c3c"
"""The commit of DrivenData's own GitHub repository `drivendataorg/pump-it-up` we read; its `data/` folder last changed
in 0a30e02e (2017-01-15)."""

RAW_FOLDER = "drivendataorg_pump-it-up"

ZERO_MEANS_MISSING = ("gps_height", "construction_year", "population", "amount_tsh")
"""Columns whose 0 is the survey's blank: in Dodoma, Kagera, Mbeya and Tabora every row has 0 in all four (and in most
of Mwanza's and Shinyanga's), so 0 there is not recorded, not sea level, year 0, nobody or no head."""

PLACEHOLDERS = {
    "funder": ("0", "-", "Unknown", "unknown", "Not Known", "Not known", "not known"),
    "installer": ("0", "-", "Unknown", "unknown", "Not Known", "Not known", "not known"),
}
"""Spellings of "not recorded" in the organisation names (`0` on the same 777 rows in both columns)."""

SAME_VISIT_READINGS = ("quantity", "quantity_group", "water_quality", "quality_group")
"""The water read at the visit that records the status: `dry` (6,246 points) is 96.9% non functional and `unknown`
quality (1,876 points, most likely no water to sample) 84.1%; `quantity_group` is an exact copy of `quantity` and
`quality_group` a grouping of `water_quality`."""

SAME_VISIT_OUTLET = ("waterpoint_type", "waterpoint_type_group")
"""The outlet type, whose `other` level records hardware found removed or broken at the visit (matched to the
Ministry's register: 34.2% stolen and 30.0% broken pumps where pump and outlet are both `other`)."""

COPIED_COLUMNS = ("payment_type",)
"""`payment_type` is `payment` with its levels renamed one to one (never pay = never pay, pay per bucket = per
bucket, ...)."""


class PumpItUpTanzaniaWaterPoints(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Is a rural water point in Tanzania working, working but in need of repair, or not working, for a point in "
            "a district whose status has not been checked?"
        ),
        use_case=(
            "A district or Ministry of Water engineer plans a repair round from the water-point register before field "
            "teams have checked a district's points, and sends crews first to the points likely broken or in need of "
            "repair (the competition's maintenance use)."
        ),
        row=(
            "One water point as recorded by the national water-point mapping (GeoData Consultants for the Ministry of "
            "Water, region by region, 2011-2013; 31 rows dated 2002-2004), from the competition's labelled set with "
            "exact copies dropped."
        ),
        predicted=(
            "The point's status at the mapping visit: functional, functional needs repair, or non functional (the "
            "source's three classes)."
        ),
        known=(
            "The register's description of the point: where it is, its altitude, who funded and built it and when, "
            "the pump and source type, who manages it and how users pay, and the population served. Not what the "
            "visit itself read: the quantity and quality of water, the outlet type, or the date of the visit."
        ),
        split=(
            "Whole local government areas (districts, 125) are held out, so the test points stand for a district "
            "whose status was not checked, mapped in the same campaign as its neighbours."
        ),
        changes=(
            "We drop what the visit read (the quantity and quality of water, the outlet type and the visit date: a dry "
            "point or a missing outlet is almost always non functional), hold out whole districts instead of random "
            "points, treat recorded zeros and placeholders as missing, and drop exact copies and copied columns."
        ),
        fit="approximate",
        fit_reason=(
            "Features and status come from one visit, so the mapping's description of a point stands in for a "
            "register read before it; the pump type's 'other' level may in part record a pump found removed. A "
            "district not yet checked is our framing; the competition scored random points. The status is the "
            "state then, not a later failure."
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
            files=(f"{RAW_FOLDER}/training_values.csv", f"{RAW_FOLDER}/training_labels.csv"),
        ),
    )
    data_tags = ("Spatial",)
    split_leaf = "L-FILL.whole"
    time_basis = TimeBasis(
        "RetrospectiveFillIn",
        """
        one national water-point mapping, carried out region by region from 2011 to 2013 (mostly one or two
        campaigns per region; Shinyanga and Mwanza span three years); the use case fills in the status of points in districts whose status was not checked in
        that period. A later status of the same points, and a region mapped in a later campaign, stay untested.
        """,
    )
    download_description = f"""
        DrivenData's competition files need a logged-in account and its rules forbid redistribution. We download the
        byte-identical copies in DrivenData's own GitHub repository of winning solutions (drivendataorg/pump-it-up,
        folder data/, commit {MIRROR_COMMIT}; the folder was last changed on 2017-01-15). Downloaded on 2026-11-29:

        mkdir -p local-data-warehouse/pump_it_up_tanzania_water_points/{RAW_FOLDER}
        cd local-data-warehouse/pump_it_up_tanzania_water_points/{RAW_FOLDER}
        for f in training_values.csv training_labels.csv; do curl --fail -sSL -o $f https://raw.githubusercontent.com/drivendataorg/pump-it-up/{MIRROR_COMMIT}/data/$f; done

        md5: training_values.csv 7f81583401fcd17fd588208179f22441, training_labels.csv 743edfcd5364347eae58377a8788d54d.
        The same md5 sums hold for the Wayback Machine's captures (2020-12-31) of DrivenData's original public S3
        files, s3.amazonaws.com/drivendata/data/7/public/4910797b-ee55-40a7-8668-10efd5c1b960.csv (training set
        values) and .../0bf8bc6e-30d0-4c50-956a-603fc693d966.csv (training set labels), the public URLs that the
        competitors' code in the same repository (aratik/WaterPumpsGBM.R) reads; no capture of the competition's data
        page was found to show the link itself.
    """
    curation_comments = """
        We start with training_values.csv and training_labels.csv of the competition (the labelled training set), from DrivenData's own GitHub repository drivendataorg/pump-it-up, joined on id.

        - Prediction point: a planner reads the register for a district whose points have not been checked, before a repair round. The register's description of a point (location, altitude, funder, installer, construction year, pump and source type, management, payment, population, scheme, permit) stands for what is known then; in this data it was recorded at the same mapping visit as the status (USE-3), so the fit is approximate. A district not yet checked is our framing; the competition scored a random sample of the same mapping.
        - Provenance: DrivenData's rules give the data for competition use only ("solely for the purpose and duration of the Competition") and forbid participants to "transmit, duplicate, publish, redistribute or otherwise provide or make available the Data"; no licence is stated. The curator (Andrej, 2026-11-29) chose to build from a public re-upload; whether the benchmark may ship it is his open question. The copy read is DrivenData's own repository (commit 70c2e78a); both files are byte-identical (md5) to the Wayback Machine's 2020-12-31 captures of DrivenData's original public S3 files, two independent copies (download_description). The shape matches the competition's: 59,400 rows, id plus 39 features, labels 54.3% functional, 7.3% functional needs repair, 38.4% non functional.
        - Files left out: test_values.csv (14,850 points) and SubmissionFormat.csv have no labels (the competition scored them privately).
        - Dropped `quantity` and its exact copy `quantity_group` (LEAK-1, USE-3): the quantity of water read at the visit that records the status. `dry` (6,246 points, 10.5%) is 96.9% non functional: a point that gives no water is not operational, which is what the label says ("non functional - the waterpoint is not operational"). A planner choosing which points to visit does not know it.
        - Dropped `water_quality` and its grouping `quality_group` (LEAK-10): also read at the visit. Their `unknown` level (1,876 points, most likely no water to sample) is 84.1% non functional, against 18-50% for every level that was read; on the same register, the Ministry's July 2015 release, unknown quality is 68-96% not functional within every source type.
        - Dropped `waterpoint_type` and its grouping `waterpoint_type_group` (LEAK-10, LEAK-38): their `other` level (6,377 points) is 82.2% non functional and records hardware found removed or broken at the visit. Matched to the Ministry's July 2015 register by name and position (38,301 points with the same status), its `HARDWARE_PROBLEM` field reads: where pump and outlet are both `other` (3,111 points), 34.2% stolen pumps, 30.0% broken, 17.0% no problem and 88.0% non functional, against 0.9%, 8.9%, 64.6% and 33.5% where neither is; 3,043 of the 3,111 are `OTHER` in the register's own outlet field, which that release drops for the same reason.
        - Potential leak, kept on purpose: `extraction_type`, `extraction_type_group` and `extraction_type_class` share one `other` level (6,427 points, 80.8% non functional; 4,736 of them also `other` outlets). On the matched points, extraction `other` with a named outlet (1,120 points) has 5.4% stolen pumps, 23.4% broken and 42.1% no problem (0.9%, 8.9% and 64.6% where neither is `other`): a graded difference, not a record of removed hardware. After the drops above, no group of at least 300 points of a depth-6 tree is above 85.8% non functional. The three columns carry 0.038 accuracy (untuned LightGBM, 9 district splits: 0.658 against 0.620 without them). Revisit if a codebook says `other` is written at the visit.
        - `date_recorded` is the date of the mapping visit that records the status, which a planner does not hold for a visit not yet made: it stays in the frame as a non-feature (time-column actor test) and is no model input; as a feature it adds 0.002 accuracy.
        - Dropped `id` (a random competition key: correlation with the recording date 0.004), `recorded_by` (one value, GeoData Consultants Ltd) and `payment_type` (`payment` with its seven levels renamed one to one).
        - Missing values: `longitude` 0 with `latitude` -2e-08 (1,812 points in Mwanza and Shinyanga) is the blank GPS reading, set to missing. `gps_height`, `construction_year` and `population` are 0 for every point of Dodoma, Kagera, Mbeya and Tabora and for 88% and 97% of Mwanza's and Shinyanga's: the mapping did not record them there, so 0 is set to missing in all three (20,438, 20,709 and 21,381 points). A few true zeros may go with them: altitudes near sea level on the coast (under 1% of Dar es Salaam's and Pwani's points read 0) and points with no users (22% of Iringa's points read 0 people). `amount_tsh` (total static head, "amount water available to waterpoint") is 0 for 70% of points, 100% in the same four regions and 98.6% and 99.7% in Mwanza and Shinyanga, so its 0 is set to missing too; where it is recorded, some zeros may mean no water found (0 is 50.1% non functional there, against 22.2% above 0). `population` of exactly 1 (7,025 points, 53.5% non functional against 34.5% above 1) is no count of people around a public point and is set to missing, as the Ministry's July 2015 release does. `funder` and `installer` read `0` on the same 777 points, and `-`, `Unknown` or `Not known` in other spellings on a few more: set to missing.
        - Kept as published: the coarser groupings `extraction_type_group`, `extraction_type_class`, `management_group`, `source_type` and `source_class` (each a function of a finer column that merges levels, no exact copy), `region_code` and `district_code` (codes that do not map one to one to region names: Shinyanga carries codes 11, 14 and 17), `num_private` (not documented, 98.7% zeros), and the free-text spellings of `funder` (1,896 values) and `installer` (2,145, e.g. `DWE`, `Government`, `Commu`).
        - Anomaly: 31 points are dated 2002 or 2004 although the mapping ran from 2011 to 2013, and 9 points were built after their recording year; most likely typed dates, kept as published.
        - Duplicates: we drop the 61 rows that repeat another row in every kept column and the label, the visit date aside (LEAK-19): 72 rows were exact copies on all 39 raw features, and more became copies once the visit's readings were dropped. Three pairs that differ only in the label stay (`dataset_conflicting_duplicate_rows`), one of them already in the raw features, two created by the drops. 59,339 points remain. The district is one of the columns, so copies would fall on one side of the grouped split anyway.
        - Dtypes: categorical for the administrative units, organisations, scheme names, pump, source, management and payment types and the two yes/no flags (`public_meeting`, `permit`, with missing); `wpt_name` (37,399 names such as Shuleni "at the school", Zahanati "dispensary") as text.
        - Metric: the competition's classification rate, the share of points whose predicted class is the true class (accuracy), as its leaderboard states (MET-4).
    """

    # Task
    target = "status_group"
    problem_type = "multiclass_classification"
    metric = Metric.source(
        "accuracy",
        original="Classification Rate",
        reference=(
            "https://web.archive.org/web/20191207212710/https://www.drivendata.org/competitions/7/"
            "pump-it-up-data-mining-the-water-table/leaderboard/"
        ),
    )
    grouping = Grouping(
        on="lga",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a local government area (LGA, a district council; 125 in the data), as the register records it in `lga`. The use case is a planner estimating the status of the points of a district whose status has not been checked (the competition: "A smart understanding of which waterpoints will fail can improve maintenance operations"); such a district has no checked points of its own, so whole districts are held out. The district framing is ours, not the competition's; under random folds 81% of test points have a labelled point within 1 km, and the score rests on that neighbour lookup. Districts of the same region, mapped in the same campaign, are on both sides. The competition scored a random sample of points of the same mapping, where every test point had checked neighbours in its own ward.
        """,
    )
    splits_comment = """
        Grouped 3-fold splits on the local government area (`lga`, leaf L-FILL.whole): all points of a district stay on one side, so a model estimates the status of a district not checked, from the rest of the same national mapping. The competition's own test set was a random sample of the same mapping (L-FILL.random); a split on the recording date would mostly hold out whole regions mapped later (each region was mapped in one or two campaigns), a test of a later campaign more than of time.
    """

    non_features = (
        NonFeature(
            "date_recorded",
            "other",
            "The date of the mapping visit that records the status; a planner holds no date of a visit not yet made.",
        ),
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        folder = raw_dir / RAW_FOLDER
        values = pd.read_csv(folder / "training_values.csv")
        labels = pd.read_csv(folder / "training_labels.csv")
        return values.merge(labels, on="id", how="inner", validate="one_to_one")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        # 1. Identifiers, a constant and a copied column.
        df = drop_columns(df, ["id", "recorded_by", *COPIED_COLUMNS])
        # 2. What the visit read: the water's quantity and quality, and the outlet found (LEAK-1, LEAK-10).
        df = drop_columns(df, [*SAME_VISIT_READINGS, *SAME_VISIT_OUTLET])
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
        # 5. Exact copies that agree on the label (the visit date, no feature, aside); a conflicting pair stays.
        df = df.drop_duplicates(subset=[c for c in df.columns if c != "date_recorded"], keep="first")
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
            ],
            string=["wpt_name"],
            datetime={"date_recorded": "%Y-%m-%d"},
        )

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        quantity = pd.crosstab(raw["quantity"], raw["status_group"], margins=True, margins_name="all")
        quality = pd.crosstab(raw["water_quality"], raw["status_group"], margins=True, margins_name="all")
        outlet = pd.crosstab(raw["waterpoint_type"], raw["status_group"], margins=True, margins_name="all")
        zeros = (
            raw[["gps_height", "construction_year", "population", "amount_tsh"]]
            .eq(0)
            .groupby(raw["region"])
            .mean()
            .round(3)
            .assign(points=raw.groupby("region").size())
        )
        return [
            Decision(
                "The quantity of water read at the visit is dropped",
                "A dry point gives no water, which is what non functional means; a planner does not know it before "
                "the visit. Points by quantity and status (raw file).",
                quantity,
            ),
            Decision(
                "The water quality read at the visit is dropped",
                "Unknown quality (no sample, most likely no water) is 84.1% non functional, against 18-50% for every "
                "level that was read. Points by water quality and status (raw file).",
                quality,
            ),
            Decision(
                "The outlet type is dropped",
                "Its `other` level records hardware found removed or broken at the visit: matched to the Ministry's "
                "July 2015 register, points whose pump and outlet are both `other` have 34.2% stolen and 30.0% broken "
                "pumps, against 0.9% and 8.9% where neither is. Points by outlet type and status (raw file).",
                outlet,
            ),
            Decision(
                "Zeros of altitude, construction year, population and static head are missing values",
                "Share of zeros by region (raw file): whole regions have 0 in all four, the survey's blank.",
                zeros,
            ),
        ]
