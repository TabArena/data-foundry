"""Curated dataset definition for `kepler_dr24_tce_vetting` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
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

TARGET = "disposition"

# The Autovetter's training labels (KSCI-19091, section 3), in words (CLEAN-25): planet candidate against false
# positive. The third class, non-transiting phenomenon (NTP), is dropped (curator's decision, 2026-12-12).
CLASS_LABELS = {
    "PC": "planet candidate",
    "AFP": "astrophysical false positive",
}

# The Autovetter's own outputs: random-forest vote fractions, their errors, posteriors and its predicted class, all
# fit on the labels (LEAK-10, LEAK-27).
AUTOVETTER_OUTPUTS = [
    "av_vf_pc",
    "av_vf_pc_err",
    "av_vf_afp",
    "av_vf_afp_err",
    "av_vf_ntp",
    "av_vf_ntp_err",
    "av_pp_pc",
    "av_pp_afp",
    "av_pp_ntp",
    "av_pred_class",
]

# Columns of later releases (DR25) that the DR24 table holds empty for every row.
EMPTY_IN_DR24 = [
    "tce_chisqgofdof",
    "tce_chisqgof",
    "tce_insol_err",
    "tce_insol",
    "tcet_period_err",
    "tcet_period",
    "tcet_time0bk_err",
    "tcet_time0bk",
    "tcet_time0_err",
    "tcet_time0",
    "tcet_duration_err",
    "tcet_duration",
    "tcet_ingress_err",
    "tcet_ingress",
    "tcet_depth_err",
    "tcet_depth",
    "tcet_full_conv",
    "tcet_model_chisq",
    "tcet_model_dof",
    "wst_robstat",
    "wst_depth",
    "wst_depth_err",
    "tce_mesmedian",
    "tce_albedo",
    "tce_albedo_err",
    "tce_ptemp",
    "tce_ptemp_err",
    "tce_albedo_stat",
    "tce_ptemp_stat",
    "tce_cap_stat",
    "tce_hap_stat",
    "tce_rb_tpdur",
    "tce_rb_tcount0",
    "tce_rb_tcount1",
    "tce_rb_tcount2",
    "tce_rb_tcount3",
    "tce_rb_tcount4",
    "tce_rogue_flag",
]

# One value for every row: the release name, the update date, the limb-darkening and transit models, and the
# eccentricity and longitude of periastron, which the fit holds at 0.
CONSTANT = [
    "tce_delivname",
    "rowupdate",
    "tce_limbdark_mod",
    "tce_trans_mod",
    "tce_eccen",
    "tce_eccen_err",
    "tce_longp",
    "tce_longp_err",
]

# The centroid statistics the pipeline did not compute: a value of 0 with an error of -1, by error column.
CENTROID_BLOCKS = {
    "tce_fwm_sra_err": ["tce_fwm_sra", "tce_fwm_sra_err"],
    "tce_fwm_sdec_err": ["tce_fwm_sdec", "tce_fwm_sdec_err"],
    "tce_fwm_srao_err": ["tce_fwm_srao", "tce_fwm_srao_err"],
    "tce_fwm_sdeco_err": ["tce_fwm_sdeco", "tce_fwm_sdeco_err"],
    "tce_fwm_prao_err": ["tce_fwm_prao", "tce_fwm_prao_err"],
    "tce_fwm_pdeco_err": ["tce_fwm_pdeco", "tce_fwm_pdeco_err"],
    "tce_dicco_mra_err": ["tce_dicco_mra", "tce_dicco_mra_err"],
    "tce_dicco_mdec_err": ["tce_dicco_mdec", "tce_dicco_mdec_err"],
    "tce_dicco_msky_err": ["tce_dicco_msky", "tce_dicco_msky_err"],
    "tce_dikco_mra_err": ["tce_dikco_mra", "tce_dikco_mra_err"],
    "tce_dikco_mdec_err": ["tce_dikco_mdec", "tce_dikco_mdec_err"],
    "tce_dikco_msky_err": ["tce_dikco_msky", "tce_dikco_msky_err"],
}

# The transit-model fit's goodness and the uncertainties of its parameters: -1 (goodness) and 0 (uncertainties)
# where the fit failed and reported nothing (tce_model_snr == -1).
FIT_GOODNESS = ["tce_model_snr", "tce_model_dof", "tce_model_chisq", "tce_rsnrmes"]
FIT_UNCERTAINTIES = [
    "tce_time0bk_err",
    "tce_impact_err",
    "tce_duration_err",
    "tce_ingress_err",
    "tce_depth_err",
    "tce_period_err",
    "tce_ror_err",
    "tce_dor_err",
    "tce_incl_err",
]

BOOTSTRAP = ["boot_fap", "boot_mesthresh", "boot_mesmean", "boot_messtd"]

# The weak-secondary test's statistics where the test was not computed (tce_mesmad -1 or tce_minmes 0): 0, and the
# ratio MES / tce_mesmad negative.
WEAK_SECONDARY = ["tce_minmes", "tce_maxmes", "tce_rminmes", "tce_rmesmad", "tce_mesmad"]

# Where the star's parameters came from; spectroscopy and asteroseismology came with follow-up of KOI hosts (LEAK-10).
PROVENANCE_CODES = ["tce_steff_prov", "tce_slogg_prov", "tce_smet_prov", "tce_sradius_prov"]

# The run's stellar catalogue and every column computed from it: the catalogue adopted spectroscopic, asteroseismic
# and transit-fit values for stars that the vetting had made KOIs, so these columns carry the vetting outcome
# (LEAK-10). Replaced by the pre-mission Kepler Input Catalog (KIC_COLUMNS).
STELLAR_BLOCK = [
    "tce_steff",
    "tce_steff_err",
    "tce_slogg",
    "tce_slogg_err",
    "tce_smet",
    "tce_smet_err",
    "tce_sradius",
    "tce_sradius_err",
    "tce_ldm_coeff1",
    "tce_ldm_coeff2",
    "tce_ldm_coeff3",
    "tce_ldm_coeff4",
    "tce_prad",
    "tce_prad_err",
    "tce_sma",
    "tce_sma_err",
    "tce_eqt",
    "tce_eqt_err",
]

# The Kepler Input Catalog (Brown et al. 2011, built before launch): Teff, log g, [Fe/H] and radius, by Kepler id.
KIC_FILE = "kic10_dr24_stars.csv"
KIC_COLUMNS = {
    "Kepler ID": "kepid",
    "Teff (deg K)": "kic_teff",
    "Log G (cm/s/s)": "kic_logg",
    "Metallicity (solar=0.0)": "kic_feh",
    "Radius (solar=1.0)": "kic_radius",
}
EARTH_RADII_PER_SOLAR_RADIUS = 109.1


# The label rules that fix a TCE's class from a shipped column (KSCI-19091 sections 6.1 and 6.3): a planet radius
# over 25 Earth radii cannot be a planet candidate, and the 459-day instrumental period is non-transiting (a class no
# longer shipped; the window held no other class).
RULE_RADIUS = 25.0
RULE_PERIOD_WINDOW = (455.0, 465.0)

# The ephemeris match to eclipsing-binary contaminators (KSCI-19091 section 6.3) labelled false positive the TCEs whose
# period and epoch matched a contaminating star's; such a signal shows as twins on several stars of the run. Twins:
# another TCE of the run on another star with the period within 0.01% and the epoch within 2 hours; families are the
# connected components. A labelled false positive in a family spanning two or more stars goes.
TWIN_PERIOD_TOLERANCE = 1e-4
TWIN_EPOCH_TOLERANCE_DAYS = 2 / 24

# The KOI tables of the NASA Exoplanet Archive (Q1-Q12, Q1-Q16, Q1-Q17 DR24 and the cumulative table): star, KOI
# name, period and epoch of every KOI. The source's planet candidates and false positives are TCERT's KOI dispositions
# of the cumulative table downloaded on 2015-02-13, after the Q1-Q12 and Q1-Q16 tables were closed (KSCI-19091
# section 6.1). A TCE matches a KOI of its star with the period within 0.1% and the epoch within 6 hours. A false
# positive stays only if a KOI it matches (in any table) has its name in one of the two closed tables: a KOI vetted
# by 2014-12-18, before the labels were built. The lowest KOI number a TCE matches orders the rows (the KOI number is
# issued in sequence when a TCE becomes a KOI). Used for this mask and the order, never a feature.
KOI_FILES = (
    "koi_q1_q12_koi.csv",
    "koi_q1_q16_koi.csv",
    "koi_q1_q17_dr24_koi.csv",
    "koi_cumulative.csv",
)
EARLY_KOI_FILES = KOI_FILES[:2]
KOI_PERIOD_TOLERANCE = 1e-3
KOI_EPOCH_TOLERANCE_DAYS = 0.25

# Three forward windows over the newest half of the KOI order, in rows (splits_comment).
WINDOW_ROWS = 754

# The star's other TCEs of the run, summarised for each TCE over all TCEs of the run, labelled or not.
SIBLING_COLUMNS = [
    "sibling_nearest_period_log_ratio",
    "sibling_nearest_period_ratio_offset",
    "sibling_nearest_mes_ratio",
    "siblings_within_1pct_period",
]


def _sibling_summaries(df: pd.DataFrame) -> pd.DataFrame:
    """For each TCE: the log period ratio of the star's TCE nearest in period, that ratio's distance to a whole
    number (as a share of the ratio), that TCE's MES over this one's, and how many of the star's TCEs lie within 1%
    in period. Missing (0 for the count) on a star with one TCE.
    """
    s = df[["kepid", "tce_period", "tce_max_mult_ev"]].rename_axis("row").reset_index()
    pairs = s.merge(s, on="kepid", suffixes=("", "_sib"))
    pairs = pairs[pairs["row"] != pairs["row_sib"]].copy()
    pairs["log_ratio"] = np.log(pairs["tce_period_sib"] / pairs["tce_period"])
    pairs["abs_log_ratio"] = pairs["log_ratio"].abs()
    nearest = pairs.sort_values(["row", "abs_log_ratio"], kind="stable").drop_duplicates("row").set_index("row")
    ratio = np.exp(nearest["abs_log_ratio"])
    out = pd.DataFrame(index=df.index)
    out["sibling_nearest_period_log_ratio"] = nearest["log_ratio"]
    out["sibling_nearest_period_ratio_offset"] = (ratio - ratio.round()).abs() / ratio
    out["sibling_nearest_mes_ratio"] = nearest["tce_max_mult_ev_sib"] / nearest["tce_max_mult_ev"]
    within = pairs[pairs["abs_log_ratio"] < np.log(1.01)].groupby("row").size()
    out["siblings_within_1pct_period"] = within.reindex(df.index).fillna(0).astype(int)
    return out


def _twin_family_stars(df: pd.DataFrame) -> pd.Series:
    """For each TCE, the number of stars in its ephemeris family: TCEs linked when they sit on different stars, their
    periods agree within 0.01% and their epochs within 2 hours (modulo the period); families are the connected
    components. 1 for a TCE without a twin on another star.
    """
    order = np.argsort(df["tce_period"].to_numpy(), kind="stable")
    period = df["tce_period"].to_numpy()[order]
    epoch = df["tce_time0bk"].to_numpy()[order]
    star = df["kepid"].to_numpy()[order]
    parent = np.arange(len(order))

    def root(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i in range(len(order)):
        j = i + 1
        while j < len(order) and period[j] <= period[i] * (1 + TWIN_PERIOD_TOLERANCE):
            if star[j] != star[i]:
                d = (epoch[j] - epoch[i]) % period[i]
                if min(d, period[i] - d) <= TWIN_EPOCH_TOLERANCE_DAYS:
                    a, b = root(i), root(j)
                    if a != b:
                        parent[a] = b
            j += 1
    family = pd.Series([root(i) for i in range(len(order))], index=df.index[order])
    n_stars = pd.Series(star, index=family.index).groupby(family).transform("nunique")
    return n_stars.reindex(df.index)


def _koi_matches(tce: pd.DataFrame, koi: pd.DataFrame) -> pd.DataFrame:
    """For each TCE: whether a KOI it matches (same star, period within 0.1%, epoch within 6 hours modulo the period,
    in any of the four tables) has its name in the Q1-Q12 or Q1-Q16 table (`koi_early_match`), and the lowest KOI
    number it matches (`koi_number`, missing where it matches none).
    """
    a = tce[["kepid", "tce_period", "tce_time0bk"]].rename_axis("row").reset_index()
    j = a.merge(koi, on="kepid")
    dp = (j["koi_period"] / j["tce_period"] - 1).abs()
    phase = ((j["koi_time0bk"] - j["tce_time0bk"]) / j["tce_period"] + 0.5) % 1 - 0.5
    j = j[(dp < KOI_PERIOD_TOLERANCE) & ((phase * j["tce_period"]).abs() < KOI_EPOCH_TOLERANCE_DAYS)]
    by_row = j.groupby("row")
    return pd.DataFrame(
        {
            "koi_early_match": by_row["early"].any().reindex(tce.index, fill_value=False).astype(bool),
            "koi_number": by_row["koi_number"].min().reindex(tce.index),
        },
        index=tce.index,
    )


class KeplerDr24TceVetting(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Is a periodic dip that Kepler's pipeline found in a star's light, and that the vetting team made a Kepler "
            "Object of Interest (KOI), a planet candidate or an astrophysical false positive such as an eclipsing "
            "binary?"
        ),
        use_case=(
            "The Kepler vetting team decides which KOIs are planet candidates from the pipeline's fit and diagnostic "
            "statistics, so that only candidates go on to follow-up and occurrence-rate studies, and a model trained "
            "on the KOIs vetted so far classifies the next ones (McCauliff et al. 2015; the DR24 Autovetter, "
            "Catanzarite 2015)."
        ),
        row=(
            "One threshold-crossing event of the Q1-Q17 DR24 run (data of 2009-2013) that matches a KOI: its transit "
            "fit, the star's pre-mission catalogue parameters, the light-curve, centroid and bootstrap statistics and "
            "summaries of the star's other events; 4,527 events on 3,599 stars."
        ),
        predicted=(
            "The Autovetter's training label, planet candidate or astrophysical false positive, set by the human "
            "vetting team on the KOIs of the Q1-Q12 and Q1-Q16 catalogues; the events whose label a rule set or may "
            "have set are left out."
        ),
        known=(
            "Everything the pipeline reports for the event when the run is delivered, the star's parameters from the "
            "pre-mission Kepler Input Catalog, and summaries of the star's other events of the run, which we compute "
            "over all its events, labelled or not."
        ),
        split=(
            "Forward windows on the KOI number, issued in sequence as events became KOIs: each window tests later "
            "KOIs on a model trained on the earlier ones, and a test star's other events leave training."
        ),
        changes=(
            "We dropped the Autovetter's outputs, the count of the star's vetted objects and the run's stellar "
            "parameters with the columns computed from them, added the star's pre-mission catalogue parameters and "
            "summaries of its other events, turned placeholders into missing values, dropped the non-transiting class "
            "and left out every label a rule set or may have set."
        ),
        fit="approximate",
        fit_reason=(
            "The features are what the vetters had, with the star's parameters from before the mission, but the "
            "labels come from the earlier, brighter Q1-Q12 and Q1-Q16 vetting: 79% of the shipped events are planet "
            "candidates, against 23% of all labelled events. The non-transiting class, the noise a run is mostly made "
            "of, is not shipped, and most of the Autovetter's eclipsing-binary and contamination statistics are not "
            "in the table."
        ),
    )

    # Dataset
    unique_name = "kepler_dr24_tce_vetting"
    domain = "physics & astronomy"
    sources = (
        Source(
            role="publication",
            platform="GOV Website",
            url=(
                "https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls"
                "&config=q1_q17_dr24_tce"
            ),
            license=(
                "No licence stated; the NASA Exoplanet Archive asks for its acknowledgement and a citation of "
                "Christiansen et al. 2025"
            ),
            year="2015",
            bibtex=r"""
                @techreport{catanzarite2015autovetter,
                  title = {Autovetter Planet Candidate Catalog for {Q1-Q17} Data Release 24},
                  author = {Catanzarite, Joseph H.},
                  institution = {NASA Ames Research Center},
                  number = {KSCI-19091-001},
                  year = {2015},
                  doi = {10.26133/NEA23},
                  url = {https://exoplanetarchive.ipac.caltech.edu/docs/KSCI-19091-001.pdf}
                }
            """,
            files=("q1_q17_dr24_tce.csv",),
        ),
        Source(
            role="part",
            platform="GOV Website",
            url="https://archive.stsci.edu/kepler/kic10/search.php",
            license="No licence stated; MAST asks for an acknowledgement",
            year="2011",
            name="Kepler Input Catalog (Brown et al. 2011) at MAST, the stars of the run",
            files=(KIC_FILE,),
        ),
        Source(
            role="part",
            platform="GOV Website",
            url="https://exoplanetarchive.ipac.caltech.edu/docs/API_kepcandidate_columns.html",
            license=(
                "No licence stated; the NASA Exoplanet Archive asks for its acknowledgement and a citation of "
                "Christiansen et al. 2025"
            ),
            year="2015",
            name=(
                "KOI tables (Q1-Q12, Q1-Q16, Q1-Q17 DR24, cumulative): star, name, period and epoch of every KOI (to "
                "find the false positives no KOI of the label download backs, and the KOI number that orders the rows)"
            ),
            files=KOI_FILES,
        ),
    )
    data_tags = ()
    accepted_check_warnings = {
        "splits_dimensions_off_protocol": (
            "3 windows against SPLIT-33's 9: the curator's decision of 2026-12-12 (the split by KOI order) fixed three "
            "forward windows over the newest half of the KOI order; the splits comment names the target and the count."
        ),
    }
    download_description = """
        The full table from the NASA Exoplanet Archive's TAP service (all 158 columns, 20,367 rows):

        mkdir -p local-data-warehouse/kepler_dr24_tce_vetting && curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/q1_q17_dr24_tce.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+q1_q17_dr24_tce&format=csv"

        The Kepler Input Catalog values of the run's 12,669 stars from MAST's KIC search (2026-12-09), by Kepler id
        in 32 requests of up to 400 ids each, concatenated under one header (the search writes a header and a row of
        type names; keep both once), saved as kic10_dr24_stars.csv:

        curl -sS "https://archive.stsci.edu/kepler/kic10/search.php?action=Search&kic_kepler_id=<ids, comma-separated>&outputformat=CSV&selectedColumnsCsv=kic_kepler_id,kic_teff,kic_logg,kic_feh,kic_radius,kic_kepmag&max_records=500"

        The star, KOI name, period and epoch of every KOI in the archive's four KOI tables (2026-12-12; Q1-Q12 5,855 rows,
        Q1-Q16 7,348, Q1-Q17 DR24 7,470, cumulative 9,564; the cumulative table is updated, the others are closed),
        one file each:

        for t in q1_q12_koi q1_q16_koi q1_q17_dr24_koi cumulative; do curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/koi_${t}.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid,kepoi_name,koi_period,koi_time0bk+from+${t}&format=csv"; done
    """
    curation_comments = """
        We start with the Q1-Q17 DR24 threshold-crossing-event (TCE) table of the NASA Exoplanet Archive
        (`q1_q17_dr24_tce`, 20,367 TCEs on 12,669 stars, 158 columns, last updated 2015-01-15), the one file of the
        release, read whole, with more files: the pre-mission Kepler Input Catalog values of its stars (MAST) and the
        archive's four KOI tables (star, name, period and epoch of every KOI), which find the false positives no KOI
        of the label download backs and give the KOI number that orders the rows. The column meanings are the
        archive's (API_tce_columns.html), except that `tce_fwm_stat` and `tce_bin_oedp_stat` are not percentages
        (0.0025 to 7.4e6 and 0 to 35,350) and `tce_rminmes` is abs(minMES)/MES; the labels and how they were built are
        the Autovetter document (Catanzarite 2015, KSCI-19091-001, sections 3 and 6).

        - Prediction point: the pipeline run is delivered (Data Validation has reported every TCE of the run with its
          fits and diagnostics), and the vetting team decides which KOIs are planet candidates. Every feature kept
          is a pipeline output of that run, a pre-mission catalogue value of the star, or computed from them.
        - Target: `av_training_set` renamed `disposition`, with the classes in words. The training set holds 15,737
          TCEs (planet candidate 3,600, astrophysical false positive 9,596, non-transiting phenomenon 2,541); the
          4,630 `UNK` TCEs, which it does not hold, are dropped: they are the events the use case classifies, and
          carry no label. Since 2026-12-12 the task is planet candidate against astrophysical false positive (the
          curator's decision on the split by KOI order): the non-transiting class and the rows without a KOI number
          go (below). After the rule-made rows below, 4,527 TCEs on 3,599 stars ship (planet candidate 3,591,
          astrophysical false positive 936; 98 to 234 false positives per test window). Figures dated "before the
          rule-made drop" were measured on the 15,737, figures dated "before the 2026-12-09 changes" on the 14,348 TCEs
          after the first drop, figures dated "before the twin drop" on the 12,488 TCEs shipped from 2026-12-09,
          figures dated "before the KOI drop" on the 10,097 TCEs left by the twin drop, and figures "among the 4,988
          shipped TCEs" on the three classes shipped before the KOI-order split (2026-12-12).
        - How the labels were made (KSCI-19091 section 6): planet candidates and false positives from the
          cumulative KOI table (downloaded 2015-02-13, the Q1-Q12 and Q1-Q16 human vetting by TCERT), matched by
          ephemeris; 135 candidates with radius over 25 Earth radii relabelled false positive; 1,437 TCEs matched to
          eclipsing-binary contaminators added as false positives; 265 TCEs with a spurious 459-day period and 210
          matched to RR Lyrae contaminators added as non-transiting; TCEs that failed the 9.3 pipeline's bootstrap at
          a false-alarm probability of 1e-11, 1,790 TCEs TCERT had called "not KOIs" in Q1-Q12, 171 TCEs with both MES
          ratios under 0.5, and KOIs flagged not-transit-like without a secondary or centroid flag added as
          non-transiting; 74 "bad TCEs" left out.
        - Dropped, the Autovetter's outputs (`av_vf_*`, `av_pp_*`, `av_pred_class`): a random forest fit on these
          labels (LEAK-10, LEAK-27); its predicted class agrees with the label for 97.3% of the rows (before the
          rule-made drop).
        - Dropped, `tce_nkoi` ("Number of Associated KOIs"): the archive describes it as the number of TCEs on the
          target, but it equals that count for only 29% of rows and is 0 for 10,686 TCEs, none of them a planet
          candidate. It counts the star's KOIs, the objects the vetting team had promoted, the outcome the label is
          read from (LEAK-10; ROC AUC 0.885 alone for planet candidate against the rest). In its place
          `tce_count_on_star` is the number of TCEs the run found on the star (the documented meaning, and the
          Autovetter's third most important attribute, `numberOfPlanets`), counted over all 20,367 TCEs of the run
          before the unlabelled ones are dropped; it is the largest `tce_plnt_num` of the star for every row.
        - Dropped, `tce_ioflag` ("on the list of interesting objects posted by the Kepler project for the Q1-17
          DR24 transit search"): set for 1,378 TCEs, none of them a planet candidate; the list and when it was posted
          are not documented, so we cannot place it before the vetting (LEAK-10).
        - Dropped, identifiers and constants: `kepid` is kept for the split only (a test star's other TCEs leave
          training; never a feature); the two links to the
          DV reports (`tce_datalink_dvr`, `tce_datalink_dvs`, paths that hold the star's id); the release name, the
          update date, the transit and limb-darkening model names and the eccentricity and periastron, which the fit
          holds at 0; 38 columns of the DR25 table that are empty for every DR24 row (trapezoid fit, weak-secondary
          test, albedo and temperature statistics, rolling-band counts, rogue flag).
        - Dropped, `tce_time0` and `tce_time0_err`: the transit epoch in BJD, `tce_time0bk` plus 2,454,833 days
          rounded to 50 distinct values, and its error, a copy of `tce_time0bk_err`.
        - Proxy missing values (CLEAN-10; counts among the 4,988 shipped TCEs, before the KOI-order split): where
          the transit fit failed
          (1,059 TCEs of the run, 36 shipped;
          `tce_model_snr` = -1), its SNR, degrees of freedom and chi-square are -1, the SNR-to-MES ratio `tce_rsnrmes`
          is negative (the -1 SNR over the MES), every parameter uncertainty is 0, the odd-even depth statistic
          `tce_bin_oedp_stat` is 0 and `tce_num_transits` is 0 for 5 of them (0 nowhere else); all become missing,
          the fitted values stay as reported. The 39 zeros of `tce_bin_oedp_stat` on successful fits stay. The
          centroid statistics the pipeline did not compute (61 to 85 TCEs per block) carry a value of 0 with an
          error of -1, and the flux-weighted centroid statistic -1; both become missing. The four bootstrap statistics
          are -1 for 15 TCEs: missing. Where the weak-secondary test was not computed (`tce_mesmad` = -1 or
          `tce_minmes` = 0, 95 labelled TCEs of the run, none of them shipped now), `tce_minmes`, `tce_maxmes`,
          `tce_rminmes`, `tce_rmesmad` (otherwise negative, MES over -1) and `tce_mesmad` become missing.
        - `tce_quarters` is read as text: a string of 17 zeroes and ones for the quarters whose data reached the
          search (CSV readers drop its leading zeroes as a number), shipped as a category (229 patterns in the
          run, 109 among the shipped TCEs; 68% hold all 17 quarters).
        - Dropped, the stellar-parameter provenance codes (`tce_steff_prov`, `tce_slogg_prov`, `tce_smet_prov`,
          `tce_sradius_prov`; KIC, photometry, spectroscopy, asteroseismology, solar default): a star gets a
          spectroscopic or asteroseismic value through follow-up, and follow-up went to the KOI hosts, the outcome the
          label is read from (spectroscopy: 82% planet candidates against 23% overall; LEAK-10). Dropping them costs
          0.002 log loss (before the rule-made drop).
        - Dropped, the run's stellar block (curator's decision, 2026-12-09): `tce_steff`, `tce_slogg`, `tce_smet`,
          `tce_sradius` and their errors, the limb-darkening coefficients `tce_ldm_coeff1` to `4` (from Teff, log g
          and [Fe/H]), and `tce_prad`, `tce_sma`, `tce_eqt` and their errors (the fit with the catalogue's radius,
          mass and Teff). The run's stellar catalogue adopted spectroscopic, asteroseismic and transit-fit values for
          stars the vetting had made KOIs, before the run but after and because of the vetting the labels come from
          (LEAK-10): 1,361 shipped TCEs sit on such a star (planet candidate 1,310, false positive 49,
          non-transiting 2), and the 18 columns tell them from the rest at ROC AUC 0.9998 (within each class 0.999
          to 1.000; untuned LightGBM, 3 star-grouped folds, on the 1,540 of the 12,488 TCEs before the twin drop).
          In their place the star's Teff, log g, [Fe/H] and radius from the Kepler Input Catalog (Brown et al.
          2011), built before launch for target selection (`kic_teff`, `kic_logg`, `kic_feh`, `kic_radius`; missing
          for the 217 shipped stars the KIC gives no parameters, 265 shipped TCEs), and `kic_planet_radius`, the
          fit's radius ratio `tce_ror` times the KIC radius in Earth radii. They are not the values the run used (the
          run refit every star: Teff differs by a median 220 K even where its provenance says KIC). In the same runs,
          the five KIC columns tell a follow-up star at ROC AUC
          0.721 (0.566 to 0.606 within a class, as the pre-mission Kepler magnitude alone, 0.61 to 0.65: follow-up
          went to bright stars); all shipped columns at 0.941 (within planet candidates 0.920), 0.920 without the KIC
          columns: the light-curve statistics follow the star's brightness and the vetting's choice of targets, not a
          value the follow-up
          changed. The rule-made drop below still reads the raw `tce_prad`.
        - Dropped, the TCEs whose class a label rule fixed from a shipped column (curator's decision, 2026-12-01),
          on the raw values: `tce_prad` over 25 Earth radii, 1,193 TCEs (1,027 false positives, 166 non-transiting;
          the radius cut leaves no planet candidate there and relabelled 135), and a period of 455 to 465 days, 215
          (all non-transiting, the 459-day instrumental systematic); 1,389 TCEs together, and 803 stars lose all their
          labelled TCEs. Untuned LightGBM on 3 star-grouped folds x 3 seeds scores the rest at 0.286 log loss against
          0.281 for the full model on the same rows. `tce_count_on_star` still counts them, as it counts the
          unlabelled TCEs: 367 shipped TCEs sit on a star with a dropped one (3% planet candidates against 26%), but
          a count of the dropped siblings adds nothing over the shipped columns (0.2861 to 0.2858, the same runs).
        - Dropped, the non-transiting labels that three label rules set from what the shipped columns show, and
          those that cannot be told apart from them (curator's decision, 2026-12-09: no sample whose label a
          deterministic rule set). Each rule added only the non-transiting label (KSCI-19091 sections 6.3 and 6.4), so
          the false positives and candidates in its region stay. Counted on the raw values among the 14,348 TCEs
          left after the first drop: both MES ratios under 0.5, 64 non-transiting (70 false positives stay); the
          ephemeris match to RR Lyrae (period 0.5668 days), the 266 non-transiting TCEs at 0.5660 to 0.5676 days (the
          source names 210 matched; the window's others cannot be told apart; 15 false positives stay); the bootstrap
          test at a false-alarm rate of 1e-11, which read the 9.3 pipeline's bootstrap, not the shipped `boot_fap`:
          the 9.3 values are known only through the DR25 table's TCE of the same star, period (within 0.1%) and epoch
          (within 6 hours), so a non-transiting TCE goes where the shipped `boot_fap` or its DR25 match is over 1e-11
          (1,028) or where it has no DR25 match (541, which cannot be told apart; where both are known the two
          bootstraps disagree on 101 of 616). Together 1,860 of the 2,179 non-transiting TCEs (1,319 in a rule's
          region, 541 without a DR25 match); 319 stayed, all with both bootstraps under 1e-11 and outside the MES and
          RR Lyrae regions; 1,350 stars lost all their labelled TCEs. Since 2026-12-12 the whole class goes (the
          split by KOI order, below), so the definition no longer reads the DR25 table and these masks are gone from
          `_clean`. The eclipsing-binary contaminator match (1,437 false
          positives in the source) is the fourth rule; its rows go with the twins across stars below. The other
          labels are the vetting team's: TCERT's planet candidates and false positives of the Q1-Q12 and Q1-Q16
          catalogues (each event looked at by two or more vetters; the Q1-Q16 centroid tests were run by an
          automatic rule system and audited by vetters where it could not decide), the events TCERT's vetters called
          "not KOIs" in Q1-Q12, and the KOIs TCERT flagged not transit-like.
        - Selection: the labelled TCEs are the brighter, earlier-vetted ones (median MES 21.2 for the 4,988 shipped
          TCEs against 9.6 for the 4,630 unlabelled; a classifier tells the labelled from the unlabelled apart at ROC
          AUC 0.898, grouped by star, before the rule-made drop), and the
          Autovetter calls 78% of the unlabelled non-transiting. The test windows stand for the labelled KOIs; 877 of
          the 4,630 unlabelled TCEs are KOIs (median KOI number 6,791, past the newest shipped one, 6,250).
        - The number format alone (decimals written) tells the classes apart at ROC AUC 0.957 (leak probe 17, on
          the 4,527 shipped rows; 0.963 on the 4,988 before the KOI-order split), but the archive writes four
          significant digits, so the decimals follow the value's magnitude: the format adds nothing over the values
          (log loss 0.2109 for the values alone against 0.2139 with the decimals added, three classes on the 4,988).
          No class-dependent recording.
        - No exact copies: no two TCEs share their inputs (raw table and curated frame), and no star repeats a
          planet number.
        - Dropped, the false positives with a twin on another star (curator's decision, 2026-12-12: no sample whose
          label a deterministic rule set). The source labelled false positive the TCEs whose period and epoch matched
          an eclipsing-binary contaminator, a bright star whose signal leaks onto its neighbours (1,437, KSCI-19091
          section 6.3), where TCERT had not; TCERT's own Q1-Q16 vetting also marked false positives by ephemeris
          match. Such a signal shows as twins: TCEs of the run on different stars with the period within 0.01% and
          the epoch within 2 hours. `_clean` links them over all 20,367 TCEs of the run, before any label filter,
          into families (connected components), and drops the labelled false positives in a family that spans two or
          more stars: 2,391 of the 12,488 TCEs shipped from 2026-12-09 (which of them the contaminator rule set and
          which TCERT set cannot be told apart), and 1,160 stars lose all their labelled TCEs. The twin test finds
          only contaminators that are themselves TCEs of the run, so contaminated false positives whose source star
          was not searched stay. 96 shipped TCEs still sit in a family across stars, all planet candidates (their
          twins are unlabelled or dropped), 14 of them with a shipped twin; 2, 1 and 0 of the 754 test TCEs of the
          three windows (newest first) have a twin in training. Before the drop,
          3,063 labelled TCEs had a labelled twin with 99.1% label agreement (before the rule-made drop). Untuned
          LightGBM, 3 star-grouped folds x 3 seeds: 0.1699 log loss before the drop, 0.1778 after (macro ROC AUC
          0.993 and 0.995).
        - Dropped, the false positives that no KOI backs (curator's decision, 2026-12-12: no sample whose label a
          deterministic rule set or may have set). The source's false positives are TCERT's dispositions of KOIs,
          matched to the TCEs by ephemeris (KSCI-19091 section 6.1), plus the contaminator match; TCERT decided
          secondaries by hand and gave them no KOI number (Rowe et al. 2015 section 3.1; Mullally et al. 2015 section
          5.1). Yet of the 6,178 false positives left by the twin drop, 5,109 match no KOI of the archive's Q1-Q12,
          Q1-Q16, Q1-Q17 DR24 or cumulative tables (same star, period within 0.1%, epoch within 6 hours; the four
          tables are a source file, used only for this mask), and 4,987 of those have another TCE of the star within
          1% in period; 4,290 sit on stars with no Q1-Q12 or Q1-Q16 KOI at all. They are short (median period 1.6
          days), shallow (58 ppm) and weak (MES 10.8): periodic variability that leaves several TCEs at one period.
          No document gives their label source; the Autovetter document says it included "a sufficient number of
          examples of TCEs with periods close to those of other TCEs on the same target" (section 6.2), so their label
          most likely came from that relation, which the sibling summaries encode. The 5,109 go; the 3,600 planet
          candidates (3,591 match a KOI) and the 319 non-transiting TCEs stay as they were, and 2,512 stars lose all
          their labelled TCEs. Untuned LightGBM, 3 star-grouped folds x 3 seeds: 0.1778 log loss before the drop,
          0.3133 after (macro ROC AUC 0.995 and 0.985); the false positives left are the harder, KOI-level ones.
        - Dropped, the false positives whose KOI did not exist when the labels were built (curator's decision,
          2026-12-12, the same reason). The labels come from the cumulative KOI table downloaded on 2015-02-13, after
          the Q1-Q12 and Q1-Q16 tables were closed (KSCI-19091 section 6.1), but the mask above read all four tables,
          and the cumulative table is still updated. Of the 1,069 false positives it kept, 145 match no Q1-Q12 or
          Q1-Q16 KOI by ephemeris; the archive's vetting dates (`koi_vet_date`) split them: 126 rest on KOIs first
          vetted on 2015-09-24 (the Q1-Q17 DR24 table: 121 KOIs numbered above 6,251 and 5 new planet numbers on older
          hosts), 7 on KOIs of 2018-08-16 (DR25, in the cumulative table only), and 12 on a KOI whose name is in an
          early table but whose ephemeris there missed the tolerance. A false positive now stays only if a KOI it
          matches, in any table, is named in the Q1-Q12 or Q1-Q16 table (vetted by 2014-12-18): 133 go, 936 stay. The
          145 looked like the 5,109 above: 87% have a TCE of the star within 1% in period (37% of the others), median
          period 2.47 against 4.15 days, median MES 19.8 against 29.6. The rows no longer depend on the date the
          cumulative table is downloaded.
        - Split by KOI order, two classes (curator's decision, 2026-12-12). The KOI number (`kepoi_name`, issued in
          sequence when an event became a KOI; it belongs to the host star, whose later KOIs add a planet suffix)
          rises table by table: KOIs new in Q1-Q12 are numbered 1 to 4,914, new in Q1-Q16 4,920 to 6,251, new in DR24
          6,312 to 7,551 (one stray, 2,459, new in DR24), so it orders the KOIs by first detection; the archive's
          dated tables are the independent check. `koi_number` is the lowest KOI number a TCE matches (same star,
          period within 0.1%, epoch within 6 hours, in any of the four tables). It keys 3,591 of the 3,600 planet
          candidates and every false positive, but only 21 of the 319 non-transiting TCEs: the other 298 are TCERT's
          Q1-Q12 "not KOIs", which only their label source dates. Along the order the false-positive share among
          planet candidates and false positives rose from 15% to 42% (sextiles, before the KOI-date drop), and a
          LightGBM trained on earlier KOIs scored 0.040 log loss worse on the newest period than one trained on rows
          of that period (SD 0.012, above the noise floor of 0.0065): the relation is not flat. So the task holds out
          later KOIs, and the non-transiting class, which the order cannot place, goes with the 9 planet candidates
          that match no KOI: 4,527 TCEs ship. The non-transiting labels were the only ones outside the KOI vetting,
          and the shipped rows were 94% KOIs before (4,681 of 4,988): the task is now the KOI vetting decision, planet
          candidate or false positive. `koi_number` orders and splits the rows and is no model input
          (`Temporal(..., time_of="label")`): it says when an event became a KOI, which the vetting decided. Leak
          probe 13 on the shipped rows: the false-positive rate of the newest of 40 equal-count periods (KOI 5,841 to
          6,250) is 0.584 against a band of the 32 before (z +5.5), a rise the history shows too (drift, not
          censoring).
        - Not the task of `kepler_koi_disposition` (PROV-7): that record's unit is a KOI of the archive's cumulative
          table (9,564 KOIs), with the KOI table's own columns (fits and stellar values of its latest delivery, mostly
          DR25), and its label is the archive's disposition, which for most KOIs is the fully automated DR25
          Robovetter's (Thompson et al. 2018) or a confirmation by follow-up. Here the unit is a TCE of the one DR24
          pipeline run with that run's Data Validation statistics, the star's pre-mission KIC values and summaries of
          its other TCEs, and the label is TCERT's human disposition of the Q1-Q12 and Q1-Q16 KOIs as the Autovetter's
          training set holds it, with every label a rule set or may have set dropped. The objects overlap: 4,512 of the
          4,527 shipped TCEs match a KOI of the cumulative table.
        - Row context and sibling summaries (curator's decision, 2026-12-09): a model was to read one TCE at a time
          and not count a test star's shipped TCEs against `tce_count_on_star` or `tce_plnt_num` to learn how many
          went unlabelled or were dropped (825 of the 4,988 TCEs shipped before the KOI-order split sat on a star with
          a TCE we did not ship: 23.8% planet candidates against 81.8% on the other stars). The protocol keeps this
          under the KOI-order windows: each test row is predicted from the training rows and its own features, and no
          model step reads other test rows (no transductive learning). What a vetter reads off the
          star's other TCEs is shipped instead, computed in `_clean` over all 20,367 TCEs of the run, labelled or not,
          before any row is dropped: `sibling_nearest_period_log_ratio` (the log period ratio of the star's TCE
          nearest in period), `sibling_nearest_period_ratio_offset` (that ratio's distance to a whole number, as a
          share of the ratio), `sibling_nearest_mes_ratio` (that TCE's MES over this one's) and
          `siblings_within_1pct_period` (the star's TCEs within 1% in period); the number of the star's other TCEs is
          `tce_count_on_star` minus one. Missing (0 for the count) on the 2,692 TCEs of single-TCE stars among the
          4,988. Two TCEs at one period are an eclipsing binary's primary and secondary or its residuals, which the
          vetters call false positives: 343 of the 350 shipped TCEs with a sibling within 1% are false positives, all
          backed by a Q1-Q12 or Q1-Q16 KOI, 37% of the 936 false positives (463 of 470 among the 4,988, 5,450 of 5,457
          before the KOI drop; the Autovetter's first attribute is the same comparison). Measured on the 4,988 three
          classes, 3 star-grouped folds x 3 seeds, log loss without / with the summaries: untuned LightGBM 0.3731
          / 0.3133, logistic regression 0.256 / 0.214, a depth-3 tree 0.352 / 0.317; before the KOI drop LightGBM
          0.2922 / 0.1778, before the twin drop 0.2552 / 0.1699 (the unlabelled-sibling count then added nothing over
          them, 0.1697, and dropping `tce_count_on_star` changed nothing, 0.1698). The untuned LightGBM (400 trees,
          learning rate 0.05) is a weak reference: on the shipped rows it scores 0.288, LightGBM with its defaults
          0.211 and the task probe's random forest 0.197, so the depth-3 tree (0.317) is clearly behind the fitted
          models.
        - Not a leak (curator's decision, 2026-12-12, review issue 12): a test star's other rows leave training, so
          a star's row count can only be read off other test rows, which the protocol does not allow. Read that way it
          would gain 0.0079 log loss keyed by the four KIC values and the count (one star for 99.9% of the rows),
          0.0166 keyed by `kepid`, which is not shipped (3 windows x 3 seeds); dropping `tce_count_on_star` and
          `tce_plnt_num` would not change that, so both stay.
    """

    # Task
    target = TARGET
    problem_type = "binary_classification"
    metric = Metric.from_context(
        "log_loss",
        reason=(
            "McCauliff et al. 2015 (ApJ 806, 6, section 5) and the DR24 Autovetter document (KSCI-19091 section 8, "
            "tables 2-4) report a confusion matrix and error rates on the maximum-posterior class, without one "
            "chosen or a cost of each confusion (MET-6, MET-7); Shallue and Vanderburg 2018 score the binary "
            "planet-or-not framing by ROC AUC, a ranking. The vetting decision acts on the probability that a KOI is "
            "a planet candidate (the Autovetter's posteriors, the reliability later catalogues state per candidate), "
            "so binary log loss (curator's decision, 2026-12-12, with the split by KOI order), as the three-class "
            "task was scored before it."
        ),
    )
    splits_comment = """
        Three forward windows on the KOI number (curator's decision, 2026-12-12), in place of the star-grouped folds shipped until then: the KOI number orders the TCEs by when they became KOIs (curation notes, "Split by KOI order"), the relation along it was measured not flat, and the use case's actor, the vetting team at the DR24 delivery, holds the labels of the earlier campaigns and classifies the later KOIs. The order key, `koi_number`, orders and splits the rows and is no model input. The windows hold 754 rows each and tile the newest half of the order, newest first: KOI 4,022 to 6,250, 2,761 to 4,021 and 2,039 to 2,760, training on 3,773, 3,019 and 2,265 rows (83.3%, 66.7% and 50.0% of the 4,527); they hold 234, 221 and 98 false positives (31%, 29% and 13%) against 520, 533 and 656 planet candidates. A test star's other TCEs leave its window's training side (`exclude_test_entities_on="kepid"`); since the KOI number belongs to the host star, a star's TCEs share it nearly always, and the filter removes no row at these cuts. No gap: every label of the training side was set by the Q1-Q12 and Q1-Q16 vetting before the labels were built, and the order dates the KOI, not the label. Target count: SPLIT-33 gives 9 splits for two thirds of the 4,527 rows; the curator's decision fixed three windows over the newest half, so 3 are reached (nine windows of about 250 rows would meet the training floor and the least test window). Untuned LightGBM (400 trees, learning rate 0.05) scores binary log loss 0.247 on the windows (0.359, 0.251 and 0.130, newest first) and 0.251 on 3 star-grouped folds x 3 seeds of the same rows; LightGBM with its defaults 0.169 (0.238, 0.175, 0.094) against 0.166, logistic regression 0.237 against 0.186, a depth-3 tree 0.225 against 0.198 (ROC AUC 0.918 against 0.974 for the defaults), the training prior 0.572 against 0.510. 2, 1 and 0 of the 754 test TCEs have a cross-star ephemeris twin in training.
    """
    split_leaf = "L-ORDER.windows"
    temporal = Temporal(
        on="koi_number",
        splits=TemporalSplits(window=WINDOW_ROWS, unit="rows", n_windows=3),
        time_of="label",
        exclude_test_entities_on="kepid",
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # tce_quarters is a bit string; read it as text so its leading zeroes survive.
        tce = pd.read_csv(raw_dir / "q1_q17_dr24_tce.csv", dtype={"tce_quarters": str}, low_memory=False)
        # The KIC search writes a row of type names under the header.
        kic = pd.read_csv(raw_dir / KIC_FILE, skiprows=[1]).rename(columns=KIC_COLUMNS)[list(KIC_COLUMNS.values())]
        kic = kic.drop_duplicates("kepid")
        koi = pd.concat(
            [pd.read_csv(raw_dir / f)[["kepid", "kepoi_name", "koi_period", "koi_time0bk"]] for f in KOI_FILES],
            ignore_index=True,
        )
        early_names = pd.concat([pd.read_csv(raw_dir / f)["kepoi_name"] for f in EARLY_KOI_FILES])
        koi["early"] = koi["kepoi_name"].isin(set(early_names))
        koi["koi_number"] = koi["kepoi_name"].str[1:6].astype(int)  # "K00852.01" is KOI 852, planet 1
        tce = tce.join(_koi_matches(tce, koi))
        return tce.merge(kic, on="kepid", how="left", validate="many_to_one").set_axis(tce.index)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()

        # The number of TCEs the run found on the star and summaries of its other TCEs, over every TCE of the run
        # (labelled or not), so that no feature depends on which TCEs carry a label.
        df["tce_count_on_star"] = df.groupby("kepid")["kepid"].transform("size")
        df = df.join(_sibling_summaries(df))
        # The ephemeris families across stars, over every TCE of the run (used only to drop rows below).
        family_stars = _twin_family_stars(df)

        # Keep the planet candidates and false positives; the UNK TCEs are what the use case classifies and have no
        # label, and the non-transiting class goes (the task is planet candidate against false positive).
        df = df[df["av_training_set"].isin(list(CLASS_LABELS))].copy()

        # Drop the TCEs whose class a label rule fixed on a shipped column: no planet candidate over 25 Earth radii
        # (the radius cut) and the spurious 459-day period, on the raw values.
        rule_made = (df["tce_prad"] > RULE_RADIUS) | df["tce_period"].between(*RULE_PERIOD_WINDOW)
        df = df[~rule_made].copy()

        # Drop the false positives with a twin on another star: the eclipsing-binary contaminator match set them or
        # may have set them, and which of them TCERT labelled instead cannot be told apart.
        cross_star_twin = family_stars.reindex(df.index) >= 2
        df = df[~((df["av_training_set"] == "AFP") & cross_star_twin)].copy()

        # Drop the false positives that no KOI of the label download backs: the source's false positives are TCERT's
        # dispositions of the KOIs vetted by 2014-12-18 (KSCI-19091 section 6.1), so one stays only if a KOI it
        # matches is named in the Q1-Q12 or Q1-Q16 table.
        df = df[~((df["av_training_set"] == "AFP") & ~df["koi_early_match"])].copy()

        # The KOI number orders the rows; the 9 planet candidates that match no KOI cannot be placed and go.
        df = df[df["koi_number"].notna()].copy()
        df["koi_number"] = df["koi_number"].astype(int)

        # The pre-mission KIC values in place of the run's stellar block, and the planet radius from the fit's
        # radius ratio and the KIC radius.
        df["kic_planet_radius"] = df["tce_ror"] * df["kic_radius"] * EARTH_RADII_PER_SOLAR_RADIUS
        df = df.rename(columns={"av_training_set": TARGET})
        df = decode(df, {TARGET: CLASS_LABELS})

        # Leaks, identifiers, constants, empty columns and copies.
        df = drop_columns(
            df,
            [
                *AUTOVETTER_OUTPUTS,
                "tce_nkoi",
                "tce_ioflag",
                "tce_datalink_dvr",
                "tce_datalink_dvs",
                *CONSTANT,
                *EMPTY_IN_DR24,
                "tce_time0",
                "tce_time0_err",
                *PROVENANCE_CODES,
                *STELLAR_BLOCK,
                "koi_early_match",
            ],
        )

        # Proxy missing values.
        failed_fit = df["tce_model_snr"] == -1
        df.loc[failed_fit, FIT_GOODNESS] = np.nan
        df.loc[failed_fit, FIT_UNCERTAINTIES] = np.nan
        df.loc[failed_fit, "tce_bin_oedp_stat"] = np.nan
        df.loc[failed_fit & (df["tce_num_transits"] == 0), "tce_num_transits"] = np.nan
        for err_col, cols in CENTROID_BLOCKS.items():
            df.loc[df[err_col] == -1, cols] = np.nan
        df.loc[df["tce_fwm_stat"] == -1, "tce_fwm_stat"] = np.nan
        df.loc[df["boot_fap"] == -1, BOOTSTRAP] = np.nan
        no_weak_secondary = (df["tce_mesmad"] == -1) | (df["tce_minmes"] == 0)
        df.loc[no_weak_secondary, WEAK_SECONDARY] = np.nan

        df["tce_quarters"] = df["tce_quarters"].str.zfill(17)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["tce_quarters"])
