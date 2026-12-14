"""Curated dataset definition for `slf_avalanche_danger_level` (data-foundry v2). Evidence: README.md."""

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

# The bulletin's dry-snow danger scale (EAWS), lowest first; the source merges 5-Very High into 4-High (Sec. 3.1.1).
DANGER_LEVELS = {1: "1 Low", 2: "2 Moderate", 3: "3 Considerable", 4: "4 High", 5: "4 High"}
ORDERED_LEVELS = ["1 Low", "2 Moderate", "3 Considerable", "4 High"]

# The three 0/1 columns of the snowpack block are yes/no flags of a persistent weak layer (CLEAN-14).
WEAK_LAYER_FLAGS = ["pwl_100", "pwl_100_15", "base_pwl"]

# The columns known before the day's weather: the station, its elevation and the bulletin's date.
KEY_COLUMNS = ["station_code", "elevation_station", "datum"]


class SlfAvalancheDangerLevel(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which dry-snow avalanche danger level (1 Low to 4 High) does the Swiss bulletin give at an automatic "
            "weather station's location, given yesterday's level there and the station's weather and simulated "
            "snowpack up to the bulletin's issue?"
        ),
        use_case=(
            "An avalanche forecaster at SLF, issuing the bulletin at 17:00, checks the danger level of each warning "
            "region against a model's probabilities of each level at each station, from yesterday's published level "
            "there, the weather measured over the past 24 hours and the snowpack simulated from it; the source ran "
            "such a nowcast, without yesterday's level, in real time in winter 2020/21."
        ),
        row="One station and one day of a winter, 1997/98 to 2019/20, at one of 130 IMIS stations in the Swiss Alps.",
        predicted="The dry-snow danger level the published bulletin gave for the station's region and elevation.",
        known=(
            "The station, its elevation and the date; the level the previous day's bulletin gave at the station; the "
            "weather measured at the station over the 24 hours that end at 18:00 on the day of issue and the snowpack "
            "the SNOWPACK model simulates from it at noon that day (new snow, drift, weak layers), all known at the "
            "17:00 issue but the last hour of the weather."
        ),
        split=(
            "Each of the nine newest winters is tested on a model trained on all earlier winters, so the test data "
            "stands for the next winter of the same station network."
        ),
        changes=(
            "Weather and snowpack come from the station's row of the day before, so they exist at the 17:00 issue, "
            "not the 24 hours after it as in the source's file; yesterday's published level is added as a feature; "
            "log loss replaces the source's macro-F1; rows the source dropped for missing values are kept; each "
            "winter is tested on its own; level 5 is merged into 4 as the source did."
        ),
        fit="approximate",
        fit_reason=(
            "The label is the forecasters' published level, the decision itself. The inputs are yesterday's level, "
            "the past 24 hours' measurements and the simulated snowpack, as the forecaster holds them at the issue; "
            "the forecaster also holds weather forecasts for the coming day, which the task does not give."
        ),
    )

    # Dataset
    unique_name = "slf_avalanche_danger_level"
    domain = "environmental science & climate"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.16904/envidat.330",
            license="WSL Data Policy",
            year="2022",
            bibtex=r"""
                @misc{perezguillen2022envidat,
                  author = {P{\'e}rez-Guill{\'e}n, Cristina and Techel, Frank and Hendrick, Martin and Volpi, Michele
                            and van Herwijnen, Alec and Olevski, Tasko and Obozinski, Guillaume and P{\'e}rez-Cruz,
                            Fernando and Schweizer, J{\"u}rg},
                  title = {Weather, snowpack and danger ratings data for automated avalanche danger level predictions},
                  year = {2022},
                  publisher = {EnviDat},
                  doi = {10.16904/envidat.330},
                  howpublished = {\url{https://doi.org/10.16904/envidat.330}},
                  note = {Data of Nat. Hazards Earth Syst. Sci. 22, 2031--2056, doi:10.5194/nhess-22-2031-2022}
                }
            """,
            files=("data_rf1_forecast.csv",),
        ),
    )
    data_tags = ("Spatial",)
    download_description = """
        # EnviDat record 10.16904/envidat.330 (API: https://www.envidat.ch/api/action/package_show?id=weather-snowpack-danger_ratings-data)
        mkdir -p local-data-warehouse/slf_avalanche_danger_level && cd local-data-warehouse/slf_avalanche_danger_level
        wget -O data_rf1_forecast.csv https://www.envidat.ch/dataset/54d7dc19-e70c-4998-bfb6-caffe41c83e6/resource/11c8a22e-3e76-4f1f-8880-17ebf6525e9a/download/data_rf1_forecast.csv
        wget -O data_rf2_tidy.csv https://www.envidat.ch/dataset/54d7dc19-e70c-4998-bfb6-caffe41c83e6/resource/7f6d8de7-194c-4ae6-9e0d-473a45342918/download/data_rf2_tidy.csv
    """
    curation_comments = """
        We start with `data_rf1_forecast.csv` (D_forecast, 292,837 station-days, winters 1997/98 to 2019/20) of the EnviDat record 10.16904/envidat.330, the data of Pérez-Guillén et al. (2022), NHESS 22:2031-2056.

        - Prediction point: 17:00 on `datum`, when the bulletin is issued (valid to 17:00 the next day; the label is that bulletin's level, with its 08:00 morning update where one exists, Sec. 2.2, 3.1.1). In the source's file a row pairs the bulletin of `datum` with the weather "resampled to non-overlapping 24 h averages ... from 18:00 LT of a given day to the following day at 18:00 LT" (Sec. 3.2.1) and the snow profile at 12:00 the next day, all after the issue. So every weather and snowpack column is taken from the same station's row of the day before: the window 18:00 D-1 to 18:00 D and the profile at 12:00 D, which the forecaster holds at 17:00 except the last hour of the weather window (17:00 to 18:00). The source's operational nowcast used the same input, "features based on averaged measurements from the previous 24 h" (Pérez-Guillén et al. 2025, NHESS 25:1331, Sect. 3); it framed the task as a nowcast (Sec. 1) and in operation also ran it as a 24 h forecast driven by COSMO-1 (Sec. 6.5), whose inputs are not published. 21,146 rows (7.2%; 4.4% to 10.1% of a test window) have no row of the station the day before (the bulletin's band lay above the station then, or the winter's first row, or a day without any row in the file): their 65 weather and snowpack columns and `previous_level` are missing. Measured on the nine windows (LightGBM tuned per window for macro-F1, `datum` as day of season), the inputs of the 24 hours after the issue scored 0.630 and these issue-time inputs 0.562; nearly all of the difference is the coming day's weather. `datum` is the day the bulletin was issued (`forecast_initial_date` is `datum` 17:00 on every row).
        - Files: `data_rf2_tidy.csv` (D_tidy, 29,296 rows of 2001/02 to 2019/20) is not read: a quality-controlled subset of the same station-days (28,625 of its rows match a D_forecast station-day, with identical weather and snowpack columns; D_forecast rounds `elevation_station` to 100 m (exact in D_tidy), `elevation_th` differs on 74% of matched rows, and D_tidy has 5 more columns), with labels checked against nowcasts, a second task on the same inputs.
        - Target: `dangerLevel`, the bulletin's dry-snow level at the station, an ordered scale shipped as its level names (CLEAN-14, CLEAN-25). Level 5-Very High (226 rows, 0.08%; 28 in winter 2018/19, none in 2019/20) is merged into 4-High, as the source did ("Since danger level 5-Very High is rarely forecast (<0.1 %), we merged it with danger level 4-High", Sec. 3.1.1). Class shares: 1 Low 21.1%, 2 Moderate 41.2%, 3 Considerable 35.7%, 4 High 2.1%.
        - Dropped, part of the label (LEAK-10): `elevation_th`, the elevation above which the bulletin's level applies, issued with the level itself (missing on 11.5% of rows, "normally the case at 1-Low", Sec. 3.3). The file already holds only stations at or above it (0 rows below), so which stations have a row on a day follows the level: stations at or below 1900 m have a row on 39% of a winter's bulletin days, those above 2500 m on 94%, and Low is 55.4% of the low stations' rows against 15.9% of the high ones'. Each test row is predicted from the training rows and its own features only; the date's station make-up (how many stations have a row, the lowest elevation among them) is counted from the other test rows of the date and is out of the protocol (it gains +0.053 macro-F1 when read, tuned LightGBM on the issue-time inputs, positive in 9 of 9 windows). A row's own columns carry only yesterday's part of it: a missing `previous_level`, with the 65 weather and snowpack columns, marks a station without a row the day before: the bulletin's band lay above it then, or it is the station's first row of the winter, or the file has no row for any station that day (no bulletin issued, 2,278 rows); each is public at 17:00. Masking that gap changed macro-F1 by -0.002; a feature for the days since the station's previous row, which separates these causes, changes log loss by +0.0001 ± 0.0007 (ahead in 3 of 9 windows), so the column stays as published. The scored rows are the station-days at or above the bulletin's band, so low stations are scored mostly on Low days, while a deployed model would also be asked on the days the band lies above them; the filtered station-days and their levels are not released, so that selection cannot be undone.
        - Dropped, bookkeeping: `Unnamed: 0` (the file's row number), `set` (the source's train/test flag: test = winters 2018/19 and 2019/20), `forecast_initial_date` and `forecast_end_date` (`datum` 17:00 and a day later on every row), `warnreg` (the version of the warning-region map, 15 to 21, one per period of winters: a calendar code, 21 only in 2019/20) and `sector_id` (the warning region within that map version, renumbered between versions: a station has up to 3 ids). The station, which places the row, stays as `station_code`.
        - Dropped, constant: `zS5` (one value). Dropped, a copy: `zS4`, equal to `zSs` on every row.
        - Rows: all 292,837 kept. The source dropped rows with missing values (234,730 are complete) and 4-High rows with less than 30 cm of 3-day new snow or of snow depth (969 rows here); the paper's count after filtering, 256,398, matches neither, so its filtering is not rebuilt. Missing values stay missing: the 7.2% of rows without the station's previous day (above), and among the others `TS0` to `TS2` up to 10% and the weak-layer block 3.5% (217,536 rows are complete). The weak-layer block (`pwl_*` flags and indices, `Pen_depth`, `min_ccl_pen`) is missing for 31 stations all of 2018/19 (28% of rows) and 13 in 2019/20 (11%), at most 2.5% before (3.7% for `Pen_depth`, 3.3% for `min_ccl_pen`); a missing indicator alone reaches ROC AUC 0.52 at most (leak probe, the previous-day gaps included).
        - Licence: EnviDat gives the WSL Data Policy (`wsl-data`, marked `isopen: false`); the policy page it links returned a 404, so whether the data may be redistributed in a benchmark is not confirmed.
        - The snowpack variables are simulated by SNOWPACK from the measured weather at each station (the field's standard input); the rows and the label are real.
        - Dtypes: `station_code` categorical (130 stations), `datum` a date, `previous_level` ordered like the target, the three weak-layer flags `pwl_100`, `pwl_100_15`, `base_pwl` categorical (0/1 only, CLEAN-14); every other column a number.
        - Sentinels kept as published: `Sclass2` = -1 ("no class") is averaged into the daily mean, giving values such as -0.5 or 0.5; `DW` = 0 on 6,814 rows, 6,092 of them with `VW` close to 1, looks like a fill for missing wind; the weak-layer indices hold the data set's maximum where there is no weak layer (the source's rule).
        - No duplicate station-days, no rows with identical features.
        - Yesterday's level, `previous_level`: the station's level in the bulletin of the day before, which the forecaster holds at the 17:00 issue and starts from; the last observation of the series, which the naive-forecast rule allows as a feature. It is the same as the day's level on 82.5% of the rows that have one, and missing on the 7.2% without a row of the station the day before. The source tried it (RF1*) and left it out: the model "too strongly favours persistency" and "failed to predict the situations of increasing or decreasing avalanche hazard" (Sec. 6.4). Naive-forecast test on the nine windows (LightGBM, 4 configurations per window picked by log loss on the last training winter, then refit; `datum` as day of season) against calibrated persistence (the share of each level given yesterday's level, fitted on the training side): on the 92% of test rows with a previous level, log loss 0.464 against 0.545 (-0.081 ± 0.007, ahead in 9 of 9 windows), and 0.520 against 0.594 on all test rows (9 of 9). The gain sits on the change days, the 11.8% to 23.9% of those rows a winter whose level differs from the day before: 1.779 against 2.228 (9 of 9); on the other days it ties calibrated persistence (0.180 against 0.182). Against the best forecast built from the station's own level series (level two days back, run length, station, elevation; 0.539 on the paired rows), the model is ahead by 0.079 ± 0.008 log loss in 9 of 9 windows, on change days and on stable days (by 0.019 ± 0.002 there, 9 of 9). Without `previous_level` the model loses (0.673, 0 of 9 windows ahead) but its most likely level is right on 46.9% of the change days, against 16.0% with it. The model without the level departs from yesterday's level on 29.6% of station-days with precision 0.31; ranked by its probability of change, the model with the level detects change days better (ROC AUC 0.740 against 0.699; persistence 0.591), and its expected level has the right direction on 91% of change days. Its value lies in the probability of change, not in its most likely level, which repeats yesterday's on about 95% of station-days. On macro-F1, the source's criterion, the model with the level only ties persistence (0.687 against 0.704 for the model picked by log loss, +0.003 ± 0.010 for one tuned for macro-F1).
        - For participants: an untuned LightGBM on the shipped features scores log loss 0.636 with `datum` as a raw date, 0.521 without it and 0.529 with day of season (nine windows; calibrated persistence 0.594 on all rows); it stays a feature because the date is known at the prediction point.
        - Stations of one warning region on one day share one label (each of the 206,875 region-days has a single level; 1.4 stations per region-day): a random split would put copies of one bulletin decision on both sides, so the split is by winter.
    """

    # Task
    target = "dangerLevel"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The source tuned and selected its random forests by cross-validation maximizing the macro-F1 score "
            "(Sec. 4.1) and reports it on the test winters (Sec. 5.1); that is the source's criterion and is not "
            "taken. Macro-F1 scores hard levels, and the source fixes no threshold or cost for turning the model's "
            "probabilities into a level; the forecaster sees the model's level and its expected danger value, computed "
            "from the class probabilities (Pérez-Guillén et al. 2025, NHESS 25:1331, Sect. 7.3), and sets the "
            "bulletin's level, so the probabilities are the model's output and log loss scores them. On these data "
            "macro-F1 also turns mostly on where a model puts the threshold of the rare 4-High class (2.1% of the "
            "rows, a quarter of the score), and 15.8% of the 4-High rows are low-snow rows the source filtered out. "
            "These grounds do not depend on the naive-forecast test, which is reported under both metrics. Log loss ignores the order of the levels; the "
            "ranked probability score ranks the model with yesterday's level, calibrated persistence and the model "
            "without the level the same way (0.0452 < 0.0515 < 0.0718, rows with a previous level)."
        )
    )

    # Splits
    splits_comment = """
        One winter per window (1 September to 31 August), each trained on every earlier winter. A model is refit
        between winters, when no bulletin is issued, and used for the next winter's daily levels; the source tested on
        its two newest winters (2018/19 and 2019/20) after training on 21, and tuned on blocks of consecutive winters
        (Sec. 3.4, 4.1). Nine windows is the target an IID split of 292,837 rows would get; the oldest window, 2011/12,
        trains on 52.3% of the rows, and one more (2010/11) would train on 47.6%. No gap: the label is published with
        the day it describes, and the summer between winters holds no rows. Each test row is predicted from the
        training rows and its own features only: the date's station make-up is counted from the other test rows of
        the date and is out of the protocol (+0.053 macro-F1 when read). A window is a 12-month season from 1
        September whose rows span 136 to 186 days (October/November to April/May); the check's
        `meta_time_horizon_mismatch` warning (first window 176 days) follows from this.
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="datum",
        splits=TemporalSplits(
            window=12,
            unit="months",
            cutoffs=(
                "2019-09-01",
                "2018-09-01",
                "2017-09-01",
                "2016-09-01",
                "2015-09-01",
                "2014-09-01",
                "2013-09-01",
                "2012-09-01",
                "2011-09-01",
            ),
        ),
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_csv(raw_dir / "data_rf1_forecast.csv", low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        # the bulletin's elevation band is part of the label (LEAK-10); the rest is bookkeeping or constant (notes)
        df = drop_columns(
            raw,
            [
                "Unnamed: 0",
                "set",
                "forecast_initial_date",
                "forecast_end_date",
                "warnreg",
                "sector_id",
                "elevation_th",
                "zS5",
                "zS4",
            ],
        )
        # the danger level as its names, 5-Very High merged into 4-High as the source did (Sec. 3.1.1)
        df[self.target] = df[self.target].astype("int64")
        df = decode(df, {self.target: DANGER_LEVELS})
        df["datum"] = pd.to_datetime(df["datum"], format="%Y-%m-%d")
        # issue-time inputs: every weather and snowpack column from the station's row of the day before (the window
        # 18:00 D-1 to 18:00 D, the profile at 12:00 D), all held at the 17:00 issue but its last hour; missing where
        # the station has no row that day (notes)
        inputs = [c for c in df.columns if c not in (*KEY_COLUMNS, self.target)]
        previous = df[["station_code", "datum", *inputs]].assign(datum=df["datum"] + pd.Timedelta(days=1))
        # yesterday's published level at the station, held by the forecaster at the issue; missing where the station
        # has no row the day before (the bulletin's band lay above it, the winter's first row, or no row for any station
        # that day)
        level = df[["station_code", "datum", self.target]].rename(columns={self.target: "previous_level"})
        level = level.assign(datum=level["datum"] + pd.Timedelta(days=1))
        keys = ["station_code", "datum"]
        out = df[[*KEY_COLUMNS, self.target]].merge(level, on=keys, how="left", validate="one_to_one")
        return out.merge(previous, on=keys, how="left", validate="one_to_one")

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(
            categorical=["station_code", *WEAK_LAYER_FLAGS],
            datetime={"datum": "%Y-%m-%d"},
            ordinal={self.target: ORDERED_LEVELS, "previous_level": ORDERED_LEVELS},
        )
