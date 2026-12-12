"""Curated dataset definition for `swan_sf_solar_flare` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import io
import re
import tarfile
from concurrent.futures import ThreadPoolExecutor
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
    decode,
    drop_columns,
)

# The 24 SHARP magnetic-field parameters of an instance (Angryk et al. 2020, Table 1, "magnetic field parameters").
SHARP_PARAMETERS = (
    "TOTUSJH", "TOTBSQ", "TOTPOT", "TOTUSJZ", "ABSNJZH", "SAVNCPP", "USFLUX", "TOTFZ", "MEANPOT", "EPSZ", "MEANSHR",
    "SHRGT45", "MEANGAM", "MEANGBT", "MEANGBZ", "MEANGBH", "MEANJZH", "TOTFY", "MEANJZD", "MEANALP", "TOTFX", "EPSY",
    "EPSX", "R_VALUE",
)  # fmt: skip
# The flare-history columns: per time step, the number of B, C, M and X flares the GOES catalogue assigns to the
# region through its NOAA number (the `_LOC` twins assign by location and are left out).
FLARE_COUNT_COLUMNS = ("BFLARE", "CFLARE", "MFLARE", "XFLARE")
PARTITIONS = (1, 2, 3, 4, 5)
PREPARED_FILE = "swan_sf_instances.parquet"
# Instance files are named <label>_ar<HARP>_s<start>_e<end>.csv; the label is FQ (flare-quiet) or the largest GOES
# flare in the 24 h after the observation window, as <class><magnitude>@<flare id>:<verification>.
INSTANCE_NAME = re.compile(r"^(?P<label>[^_]+)_ar(?P<harp>\d+)_s(?P<start>[\dT:-]+)_e(?P<end>[\dT:-]+)\.csv$")
# The newest data used: instances whose observation window ends before 2016-03-01 (the `History:` note).
HISTORY_END = pd.Timestamp("2016-03-01")


def _summarise_instance(name: str, folder: str, partition: int, frame: pd.DataFrame) -> dict:
    """One row of an instance: the file-name metadata and the summary of its 60 time steps."""
    match = INSTANCE_NAME.match(name)
    assert match is not None, name
    row: dict = {
        "partition": partition,
        "folder": folder,
        "label": match["label"],
        "harp": int(match["harp"]),
        "obs_start": match["start"],
        "obs_end": match["end"],
        "n_steps": len(frame),
    }
    values = frame[list(SHARP_PARAMETERS)].astype("float64")
    last_valid = values.ffill().iloc[-1]
    median, std = values.median(), values.std()
    skew, kurt = values.skew(), values.kurt()
    for p in SHARP_PARAMETERS:
        row[f"{p}_last"] = last_valid[p]
        row[f"{p}_median"] = median[p]
        row[f"{p}_std"] = std[p]
        row[f"{p}_skew"] = skew[p]
        row[f"{p}_kurtosis"] = kurt[p]
    row["n_missing_steps"] = int(values.isna().all(axis=1).sum())
    for c in FLARE_COUNT_COLUMNS:
        row[f"{c[0]}_flares_12h"] = float(frame[c].fillna(0).sum())
    xr = frame["XR_MAX"].astype("float64")
    row["xr_max_12h"] = xr.where(xr >= 0).max()  # -99999: no GOES reading at that step
    row["HC_ANGLE_last"] = frame["HC_ANGLE"].astype("float64").ffill().iloc[-1]
    return row


def _read_partition(args: tuple[Path, int]) -> pd.DataFrame:
    """Stream one partition archive and summarise every instance file in it."""
    raw_dir, partition = args
    rows = []
    with tarfile.open(raw_dir / f"partition{partition}_instances.tar.gz", "r|gz") as archive:
        for member in archive:
            if not member.isfile() or not member.name.endswith(".csv"):
                continue
            folder, name = member.name.split("/")[-2:]
            frame = pd.read_csv(io.BytesIO(archive.extractfile(member).read()), sep="\t")
            rows.append(_summarise_instance(name, folder, partition, frame))
    return pd.DataFrame(rows)


class SwanSfSolarFlare(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Will a solar active region produce an M- or X-class flare in the next 24 hours, given the last 12 hours "
            "of its magnetic-field measurements?"
        ),
        use_case=(
            "A space-weather forecast centre issues, every hour, the chance that each active region on the visible "
            "Sun produces a major (M or X) flare in the next day, to warn satellite, aviation and power-grid "
            "operators (the source's stated research-to-operations aim)."
        ),
        row=(
            "One active region at one hour: a 12-hour observation window of its SDO/HMI vector-magnetogram "
            "parameters at a 12-minute cadence, summarised (Angryk et al. 2020, SWAN-SF; May 2010 to February 2016)."
        ),
        predicted=(
            "Whether the largest GOES X-ray flare the catalogue assigns to the region in the 24 hours right after "
            "the window is M1.0 or stronger (about 2% of the instances)."
        ),
        known=(
            "For each of 24 magnetic-field parameters, its last value and its median, spread, skewness and "
            "kurtosis over the 12 hours; the region's B, C, M and X flares in those 12 hours; the Sun's peak X-ray "
            "flux in them; the region's distance from the disk centre; the number of steps without a reading "
            "(`n_missing_steps`); and the date."
        ),
        split=(
            "Later quarters: ten test windows of three months, September 2013 to February 2016, each trained on every "
            "instance whose 24-hour outcome window closed before the test window starts."
        ),
        changes=(
            "Each 60-step multivariate series is summarised into one row by the statistics the source's authors use "
            "(Ahmadzadeh et al. 2021), plus the flare and X-ray history of the window; we split by time instead of "
            "the source's five partitions, and leave out the sparse release from March 2016 on."
        ),
        fit="approximate",
        fit_reason=(
            "The label is the flare the forecast is about and later quarters are scored on the past, but the "
            "parameters come from the definitive SHARP series, reprocessed after the region has crossed the disk "
            "(final identity and calibration); a forecaster has only the near-real-time series. Measured on one "
            "window, a model trained and tested on the near-real-time series scores no worse in log loss, while the "
            "single-parameter baseline scores worse on it."
        ),
    )

    # Dataset
    unique_name = "swan_sf_solar_flare"
    domain = "physics & astronomy"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1038/s41597-020-0548-x",
            license="CC0 1.0",
            year="2020",
            bibtex=r"""
                @article{Angryk2020SWANSF,
                  author  = {Angryk, Rafal A. and Martens, Petrus C. and Aydin, Berkay and Kempton, Dustin and
                             Mahajan, Sushant S. and Basodi, Sunitha and Ahmadzadeh, Azim and Cai, Xumin and
                             Filali Boubrahimi, Soukaina and Hamdi, Shah Muhammad and Schuh, Michael A. and
                             Georgoulis, Manolis K.},
                  title   = {Multivariate time series dataset for space weather data analytics},
                  journal = {Scientific Data},
                  volume  = {7},
                  pages   = {227},
                  year    = {2020},
                  doi     = {10.1038/s41597-020-0548-x}
                }
            """,
            files=("partition*_instances.tar.gz",),
        ),
    )
    download_description = """
        We start with the five instance archives of SWAN-SF on Harvard Dataverse (doi:10.7910/DVN/EBCFKM, version 1.2).

        mkdir -p local-data-warehouse/swan_sf_solar_flare && cd local-data-warehouse/swan_sf_solar_flare
        # partition1_instances.tar.gz ... partition5_instances.tar.gz (5.7 GB, CC0); the file names come from the server
        for id in 3642446 3642449 3642433 3642451 3642450; do
          curl -sSLOJ "https://dataverse.harvard.edu/api/access/datafile/$id"
        done
    """
    curation_comments = """
        We start with the 331,185 instance files of `partition1_instances.tar.gz` to `partition5_instances.tar.gz`
        (SWAN-SF, Harvard Dataverse doi:10.7910/DVN/EBCFKM, version 1.2).

        - Prediction point: the end of an instance's 12-hour observation window (60 steps of 12 minutes; the end of
          the last 12-minute step); the label is the largest flare peaking in the 24 hours from that moment (latency
          0), and consecutive instances of a region start one hour apart (Ahmadzadeh et al. 2021, ApJS 254:23,
          section 2, and the file names). On 84 of the 6,083 M or X instances (1.4%) the label flare had already
          started by then; they are scored as operational forecasts score a flare in progress at the issue time.
        - One row per instance, 309,907 after the history cut, 2.0% of them M or X. A fixed per-instance summary is
          the source's own practice: the SWAN-SF authors' benchmark paper (Ahmadzadeh et al. 2021) feeds its models the
          median, standard deviation, skewness, kurtosis and last value of the 24 magnetic-field parameters, and we
          take the same 120 columns (`<parameter>_<statistic>`; `_last` is the last reading that is not missing).
          The parameters are physical quantities integrated over the region (magnetic flux, electric current, current
          helicity, Lorentz force), not descriptors of the image's shape.
        - `n_missing_steps`: the number of the 60 steps with no reading of any parameter (gaps in the series); alone
          it scores ROC AUC 0.509. The share of rows with a missing step rises from 5% to 9% a quarter up to 2013 to
          12% to 16% from 2014, with peaks in March and September (the satellite's eclipse seasons): a change in the
          recording, not tied to the label.
        - Coverage: the release has no region farther than 70.7 degrees from the disk centre (`HC_ANGLE_last`), so
          limb regions are absent. A region with no strong-field pixel at the window's end has totals of 0 (0.6% of
          the rows), and its means are missing on 0.3% of the rows.
        - Flare history: the region's B, C, M and X flares within the window (`B_flares_12h` ... `X_flares_12h`, the
          GOES catalogue matched by NOAA number), the Sun's peak 1-8 Angstrom flux in the window (`xr_max_12h`; the
          release's -99999 for no reading is missing), and the region's angle from the disk centre at the window's
          end (`HC_ANGLE_last`). The paper counts them among its 51 flare-predictive parameters; all are known at the
          prediction point.
        - Potential leak, kept on purpose: the parameters are read from the definitive SHARP series (hmi.sharp_cea_720s;
          the paper: "we have used the definitive series ... The NRT series is useful for space weather forecasting in
          an operational context"), which is "processed after observing a HARP for its entire rotation". SHARP keywords
          use only the pixels inside the region's HARP and above the noise mask (Bobra et al. 2014), so the size of the
          box adds nothing; the later reads are the region's identity after its whole passage (regions that merge later
          can already be one HARP early on) and the final calibration. A forecaster reads the near-real-time series
          `hmi.sharp_cea_720s_nrt`, archived at JSOC from 2012-09-14: it covers every test window, not the training rows
          before it, and has no keywords for the six Lorentz-force parameters (TOTFX/Y/Z, EPSX/Y/Z). Its keywords before 2014 are a
          different product (20% to 40% zeros, `R_VALUE` missing), so the as-deployed series cannot cover the training
          years before 2014; from 2014 its values run about 20% higher than the definitive ones (median ratio 1.20,
          10th to 90th percentile 1.07 to 1.51), unevenly across regions. Measured on the six-month window from
          September 2014 (the windows used before 2026-12-09), on the 90% of test rows with at least 48 of 60
          near-real-time steps, the 18 other parameters rebuilt from each series, training on January to August 2014:
          trained and tested on near-real-time inputs, a tuned LightGBM (3 seeds) scores log loss 0.0716 against 0.0747
          on the definitive series (-4%), so a fitted model gains nothing from the definitive series; `TOTUSJH_last`
          fitted alone scores 0.0603 against 0.0512 (+18%), so the definitive series flatters the single-parameter
          baseline. A model trained on the definitive series and tested on near-real-time inputs loses through the
          level shift (+2.3% log loss for LightGBM, x3.8 for a logistic regression). Limits: one window, 8 months of
          training, the six Lorentz-force parameters still definitive.
        - Left out: the location and coordinate columns (LAT/LON bounds, CRVAL, CRLN/CRLT), the quality flags
          (QUALITY, XR_QUAL, IS_TMFI, SPEI), the location-matched flare twins (`*_LOC`) and the flare-label strings.
          `harp` (the region's number) and `partition` are identifiers; the date stays as `obs_end`.
        - Target (CLEAN-25): "Yes" when the label's GOES class is M or X (the folder `FL`, the source's binary schema
          "M- or X-class flares (>=M1.0) are considered flaring"), "No" for flare-quiet, B and C (folder `NF`). The
          threshold is M1.0 on the release's GOES classes, which carry the 0.7 scaling of the GOES-13/15 fluxes that
          NOAA removed in 2020 (the addenda's flux matches the class strings, median ratio 1.02; NOAA's unscaled
          GOES-15 flux is 1.41 times the addenda's), so it is about M1.4 on today's scale; we keep the source's
          schema.
        - History: we keep the instances whose observation window ends before 2016-03-01 and leave out the 21,278
          later ones (6.4%). From March 2016 the release thins out in ways the Sun does not explain: March 2016 holds
          73 instances a day against 108 to 162 in the months before, and 6.1 regions a day against 6.6 to 8.6; then no
          instance from 2016-04-13 to 2016-06-12, from 2016-06-13 to 2016-10-01, from 2016-10-01 to 2017-03-16 and from
          2017-08-01 to 2017-08-27, and 3 to 40 regions a quarter until August 2018 against 120 to 190 from late 2011 to
          2015 (45 to 73 a quarter in 2010 and early 2011, near the solar minimum: part of a drop in regions can be the
          Sun's, the holes of months cannot). The 30 months hold 151 flaring instances from three regions, too few to
          score a test window of the use case's cadence (the decision table).
        - Protocol (LEAK-9): later test rows carry a row's outcome. The label counts the region's flares that the
          region's rows 12 and 24 hours later hold in their flare counts; `harp` is not shipped, but the region can be
          rebuilt from the shipped columns (96.7% of rows link to the region's next hour on the magnetic totals and
          `HC_ANGLE_last`), so the later-rows probe's 0 flags (it finds no region key) do not mean there is no
          channel. Linking a region's later rows takes the log loss of a regularised LightGBM from 0.0595 to 0.0149
          on the ten windows, and reaches 78% of the positives (34% to 89% per window). Without linking, the flare
          counts and the flux (`xr_max_12h`, the same for every row at one time) of all regions' later rows leak at
          the whole-disk level: 0.0253. Each test row is predicted from the training
          rows and its own features only; no feature or model step may read other test rows, and a method that does is
          called out and not benchmarked.
        - Note: one parameter nearly sets the ranking. The total unsigned current helicity at the window's end
          (`TOTUSJH_last`), chosen on every training side as the best single column, scores ROC AUC 0.915 to 0.989
          used as it is on the ten windows; fitted by a logistic regression on its log, it scores log loss 0.027 to
          0.096 (dummy 0.060 to 0.190). Tuned on the training side's last six months (24 configurations, 3 seeds;
          measured 2026-12-09 on the ten windows), a logistic regression on all features lowers the log loss on eight
          windows by 7% to 18% and is within 0.0012 on 2014-09 and 2014-12 (mean -0.0050, SD 0.0035 over the
          windows); a tuned LightGBM is ahead on seven and behind on 2014-12, 2013-09 and 2014-09 (by 31%, 12% and
          11%). Untuned LightGBM is behind the helicity on nine windows (by up to 115%) and CatBoost on all ten (by
          28% to 129%): their probabilities do not follow the event rate's shift across the cycle. On near-real-time
          inputs (the leak note) the helicity fitted alone does worse (+18% log loss) and a tuned LightGBM does not
          (-4%): the definitive series flatters the helicity, not a fitted model. Most of the score
          ranks regions against each other (large, complex regions flare); among the instances of the regions that
          flare in a window, LightGBM ranked the hours better than the helicity on three of the five six-month windows
          used before 2026-12-09 and worse on two.
        - Note: the series' summaries keep what a sequence model reads. On the five six-month windows used before
          2026-12-09 and the 24 SHARP parameters alone (no flare history, no date), a 1D convolutional network on the 60
          steps (3 seeds, epochs chosen on the training side's last six months) scores log loss 0.039, 0.040, 0.051,
          0.056 and 0.101 (newest first) against 0.039, 0.041, 0.057, 0.060 and 0.089 for a regularised LightGBM on the
          120 statistics: ahead on four windows, by 0.0001 to 0.0064, behind on 2013-09 by 0.011, a mean difference
          under 0.0001. LightGBM on the 24 last values alone scores within 0.002 log loss and 0.005 ROC AUC of the 120
          statistics on every window, and the flare and X-ray history adds -0.001 to 0.004 ROC AUC (3 seeds per window).
        - Note: `C_flares_12h = 0` holds 92% of the rows at 0.5% M or X against 2.0% overall: a region without a recent
          C flare rarely produces a major one, an expected effect of a feature known at the prediction point. The
          number format of the values alone scores ROC AUC 0.949 because it follows their size (the totals of large
          regions), not a recording difference between the classes.
        - Note: the date `obs_end` is a model input, as the framework makes a time column of the prediction point.
          A forecaster would not give a flare model the calendar date: the solar cycle is not monotone and every test
          window lies past the training dates. On the ten windows a tuned LightGBM has a higher log loss with the
          date on five, by 0.0018 to 0.025 (2013-09), and a lower one on the other five by at most 0.004 (mean 0.0578
          against 0.0539); a LightGBM refit monthly from September 2013 to February 2016 has a 10% higher log loss
          with the date than without it. On the six-month windows used before 2026-12-09, LightGBM lost up to 0.012
          ROC AUC with the date and had a lower Brier skill score on all five, by up to 0.21 (2013-09).
        - Files not read: `SWAN.tar.gz` holds the per-region series the instances were cut from (the same data);
          `addenda.tar.gz` the flare catalogues and GOES flux used to label them (no new rows).
    """

    # Task
    target = "m_or_x_flare_24h"
    problem_type = "binary_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "The data paper (Angryk et al. 2020) names no score; the authors' benchmark paper (Ahmadzadeh et al. 2021) "
            "reports TSS and HSS2 of hard labels without a fixed threshold, and the field reports several, so the "
            "threshold metrics are rejected (MET-6). Operational flare forecasts are issued and verified as "
            "probabilities (Brier skill score and reliability; Barnes et al. 2016, Leka et al. 2019), and the M or X "
            "rate moves from 1.0% to 4.2% across the test windows with the solar cycle, so calibration is what the "
            "forecast's users act on. ROC AUC, the binary fallback, sits at 0.92 to 0.99 for every method, a single "
            "raw parameter included, and leaves calibration unscored; log loss of M or X against the rest scores the "
            "probabilities."
        ),
    )

    temporal = Temporal(
        on="obs_end",
        splits=TemporalSplits(
            window=3,
            unit="months",
            gap=24,
            gap_unit="hours",
            cutoffs=(
                "2015-12-01",
                "2015-09-01",
                "2015-06-01",
                "2015-03-01",
                "2014-12-01",
                "2014-09-01",
                "2014-06-01",
                "2014-03-01",
                "2013-12-01",
                "2013-09-01",
            ),
        ),
    )
    split_leaf = "L-ORDER.windows"
    splits_comment = """
        Leaf L-ORDER.windows: a panel of active regions on one calendar, and the forecast centre predicts the next
        hours of the regions on the disk now, both regions it has watched and new ones. Few regions straddle a
        quarterly cut (a region's instances span a median of about four days): 0.8% to 5.0% of a window's test rows,
        and none of the M or X rows in seven windows, come from a region with training rows, so the windows score
        mostly new regions. The gap of 24 hours: an
        instance's label is the largest flare in the 24 hours after its observation window, so the last day before a
        window still has open labels at its start. The source fixes no refit cadence; three months is the curator's
        choice (2026-12-09) after a refit check: a LightGBM refit at every month start from September 2013 to
        February 2016, without the date, scores the same pooled log loss for refits every 1, 3, 6 or 12 months (0.0565
        to 0.0568) and a model 12 months old scores as a fresh one, so the cadence is set by what the windows can
        score. The ten quarterly windows hold 2, 7, 6, 6, 9, 9, 9, 14, 13 and 11 flaring regions with 6, 19, 21, 18,
        27, 35, 18, 22, 43 and 40 M or X flares (newest first; each flare labels about 15 consecutive hourly rows):
        the newest window rests on 2 regions and 6 flares and six of the ten hold under 25 flares, so a window's score
        turns on a few regions and pooled scores over the ten windows, not per-window ones, separate the methods; the windows follow the decline of the solar cycle from its 2014 maximum (4.2% M or X
        rows in the oldest window, 1.0% in the newest). Windows are calendar cuts, not the source's five partitions,
        which assign whole regions to one partition but overlap in time at their edges and would leave the newest
        test period (partition 5, March 2015 to August 2018) mostly, by calendar span, to the thin release after
        February 2016 (28% of its rows, 3 of its 23 flaring regions). A region that crosses a cut has its earlier
        instances in training, as the forecaster has seen them; its later instances are tested. The windows train on
        95.8%, 92.3%, 87.6%, 82.2%, 75.7%, 70.5%, 65.6%, 60.0%, 54.9% and 50.3% of the rows: ten windows against the
        nine an IID split of 309,907 rows would get, and a window before September 2013 would train on under half of
        the rows. Protocol (LEAK-9): each test row is predicted from the training rows and its own features only; a
        method that reads other test rows (a region's later rows hold its outcome in their flare counts, and all
        regions' later rows in their whole-disk counts and `xr_max_12h`) is called out and not benchmarked.
    """

    prepared_raw_files = (PREPARED_FILE,)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        # threads, not processes: the definition module cannot be pickled into worker processes
        with ThreadPoolExecutor(max_workers=len(PARTITIONS)) as pool:
            parts = list(pool.map(_read_partition, [(raw_dir, p) for p in PARTITIONS]))
        out = pd.concat(parts, ignore_index=True)
        out = out.sort_values(["obs_end", "harp"], kind="stable").reset_index(drop=True)
        out.to_parquet(raw_dir / PREPARED_FILE, index=False)

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_parquet(raw_dir / PREPARED_FILE)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        df["obs_end"] = pd.to_datetime(df["obs_end"], format="%Y-%m-%dT%H:%M:%S")
        # History: the release from March 2016 on is sparse (see the note); keep the observation windows ending before.
        df = df[df["obs_end"] < HISTORY_END]
        # Target: the GOES class letter of the label (FQ = flare-quiet).
        flare_class = df["label"].str[0]
        assert (flare_class.isin(["M", "X"]) == (df["folder"] == "FL")).all()
        df[self.target] = flare_class.isin(["M", "X"]).astype(int)
        df = decode(df, {self.target: {0: "No", 1: "Yes"}})
        return drop_columns(df, ["label", "folder", "partition", "harp", "obs_start", "n_steps"])

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(datetime=["obs_end"])

    def _decisions(self, raw: pd.DataFrame, df: pd.DataFrame) -> list[Decision]:
        end = pd.to_datetime(raw["obs_end"], format="%Y-%m-%dT%H:%M:%S")
        positive = raw["label"].str[0].isin(["M", "X"])
        table = (
            pd.DataFrame({"half_year": end.dt.year.astype(str) + np.where(end.dt.month <= 6, " H1", " H2")})
            .assign(rows=1, positive=positive.astype(int), harp=raw["harp"], pos_harp=raw["harp"].where(positive))
            .groupby("half_year")
            .agg(rows=("rows", "sum"), positive_rows=("positive", "sum"), regions=("harp", "nunique"),
                 flaring_regions=("pos_harp", "nunique"))
        )  # fmt: skip
        return [
            Decision(
                "The history ends in February 2016",
                "From March 2016 on the release thins out and has holes of months; it holds three flaring regions "
                "in 30 months.",
                table,
            )
        ]
