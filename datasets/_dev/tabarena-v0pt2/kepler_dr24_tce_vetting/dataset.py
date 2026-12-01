"""Curated dataset definition for `kepler_dr24_tce_vetting` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
    decode,
    drop_columns,
)

TARGET = "disposition"

# The Autovetter's training labels (KSCI-19091, section 3), in words (CLEAN-25).
CLASS_LABELS = {
    "PC": "planet candidate",
    "AFP": "astrophysical false positive",
    "NTP": "non-transiting phenomenon",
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
    "tce_prad_err",
    "tce_sma_err",
    "tce_impact_err",
    "tce_duration_err",
    "tce_ingress_err",
    "tce_depth_err",
    "tce_period_err",
    "tce_ror_err",
    "tce_dor_err",
    "tce_incl_err",
    "tce_eqt_err",
]

BOOTSTRAP = ["boot_fap", "boot_mesthresh", "boot_mesmean", "boot_messtd"]

# The weak-secondary test's statistics where the test was not computed (tce_mesmad -1 or tce_minmes 0): 0, and the
# ratio MES / tce_mesmad negative.
WEAK_SECONDARY = ["tce_minmes", "tce_maxmes", "tce_rminmes", "tce_rmesmad", "tce_mesmad"]

# The stellar parameters' errors, all four 0 where the pipeline had no catalogue values (mostly the solar default).
STELLAR_ERRORS = ["tce_steff_err", "tce_slogg_err", "tce_smet_err", "tce_sradius_err"]

# Where the star's parameters came from; spectroscopy and asteroseismology came with follow-up of KOI hosts (LEAK-10).
PROVENANCE_CODES = ["tce_steff_prov", "tce_slogg_prov", "tce_smet_prov", "tce_sradius_prov"]


# The label rules that fix a TCE's class from a shipped column (KSCI-19091 sections 6.1 and 6.3): a planet radius
# over 25 Earth radii cannot be a planet candidate, and the 459-day instrumental period is non-transiting.
RULE_RADIUS = 25.0
RULE_PERIOD_WINDOW = (455.0, 465.0)


class KeplerDr24TceVetting(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Is a periodic dip that Kepler's pipeline found in a star's light a planet candidate, an astrophysical "
            "false positive such as an eclipsing binary, or an instrumental or noise artefact?"
        ),
        use_case=(
            "The Kepler vetting team triages the threshold-crossing events of a pipeline run from the pipeline's "
            "fit and diagnostic statistics, so that only planet candidates go on to follow-up and occurrence-rate "
            "studies (McCauliff et al. 2015; the DR24 Autovetter, Catanzarite 2015)."
        ),
        row=(
            "One threshold-crossing event of the Q1-Q17 DR24 run (data of 2009-2013): its transit fit, the star's "
            "parameters and the light-curve, centroid and bootstrap statistics; 14,348 labelled events on 9,062 stars."
        ),
        predicted=(
            "The Autovetter's training label: planet candidate, astrophysical false positive or non-transiting "
            "phenomenon, set mostly by the human vetting team, partly by rules on the same statistics; the events whose "
            "class a rule fixed outright are left out."
        ),
        known=(
            "Everything the pipeline reports for the event and its star when the run is delivered, and the star's "
            "other events of the run: features over a star's events are allowed."
        ),
        split=(
            "Whole stars are held out with all their events, so the test data stands for events on stars whose "
            "signals were never vetted."
        ),
        changes=(
            "We dropped the Autovetter's outputs, the count of the star's vetted objects (KOIs), an undocumented "
            "project flag and the codes for where the star's parameters came from, turned the pipeline's "
            "placeholders for statistics it did not compute into missing values, added the number of events on the "
            "star, and left out the events whose class a label rule fixed (radius over 25 Earth radii, the 459-day "
            "period)."
        ),
        fit="approximate",
        fit_reason=(
            "The features are what the vetters had, but the labels come from earlier, brighter vetting campaigns "
            "and some are rules on the features themselves (bootstrap false-alarm rate, MES ratios, ephemeris matches "
            "to contaminating stars), and most of the Autovetter's eclipsing-binary and contamination "
            "statistics (its ranks 1, 2, 6-10 and 14) are not in the table."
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
    )
    data_tags = ()
    split_leaf = "L-FILL.unit"
    time_basis = TimeBasis(
        "RetrospectiveFillIn",
        """
        one pipeline run (Q1-Q17 DR24, Kepler data of May 2009 to May 2013, table of
        2015-01-15) whose 20,367 events the Autovetter classifies at once, 15,737 with training labels (14,348
        shipped) and 4,630 without; the table dates no event, and 72% of the unlabelled events sit on stars with no labelled event. Not
        tested: a later run or another mission (DR25, K2, TESS), and the drift from the bright, early-vetted labelled
        events to the faint unlabelled ones. The labels come from two vetting campaigns (Q1-Q12 and Q1-Q16) that the
        table cannot key, so the rows have no temporal order (at most one window under the temporal-split rules); DR25
        re-processes the same quarters.
        """,
    )
    download_description = """
        The full table from the NASA Exoplanet Archive's TAP service (all 158 columns, 20,367 rows):

        mkdir -p local-data-warehouse/kepler_dr24_tce_vetting && curl -sS -o local-data-warehouse/kepler_dr24_tce_vetting/q1_q17_dr24_tce.csv "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+q1_q17_dr24_tce&format=csv"
    """
    curation_comments = """
        We start with the Q1-Q17 DR24 threshold-crossing-event (TCE) table of the NASA Exoplanet Archive
        (`q1_q17_dr24_tce`, 20,367 TCEs on 12,669 stars, 158 columns, last updated 2015-01-15), the one file of the
        release, read whole. The column meanings are the archive's (API_tce_columns.html); the labels and how they
        were built are the Autovetter document (Catanzarite 2015, KSCI-19091-001, sections 3 and 6).

        - Prediction point: the pipeline run is delivered (Data Validation has reported every TCE of the run with its
          fits and diagnostics), and the vetting team decides which TCEs become planet candidates. Every feature kept
          is a pipeline output of that run.
        - Target: `av_training_set` renamed `disposition`, with the classes in words. The training set holds 15,737
          TCEs (planet candidate 3,600, astrophysical false positive 9,596, non-transiting phenomenon 2,541); the
          4,630 `UNK` TCEs, which it does not hold, are dropped: they are the events the use case classifies, and
          carry no label. After the rule-made rows below, 14,348 TCEs ship (planet candidate 3,600, astrophysical
          false positive 8,569, non-transiting phenomenon 2,179). Figures dated "before the rule-made drop" were
          measured on the 15,737.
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
        - Dropped, identifiers and constants: `kepid` is kept as the group (never a feature); the two links to the
          DV reports (`tce_datalink_dvr`, `tce_datalink_dvs`, paths that hold the star's id); the release name, the
          update date, the transit and limb-darkening model names and the eccentricity and periastron, which the fit
          holds at 0; 38 columns of the DR25 table that are empty for every DR24 row (trapezoid fit, weak-secondary
          test, albedo and temperature statistics, rolling-band counts, rogue flag).
        - Dropped, `tce_time0` and `tce_time0_err`: the transit epoch in BJD, `tce_time0bk` plus 2,454,833 days
          rounded to 50 distinct values, and its error, a copy of `tce_time0bk_err`.
        - Proxy missing values (CLEAN-10; counts among the 14,348 shipped TCEs): where the transit fit failed
          (1,059 TCEs of the run, 500 shipped;
          `tce_model_snr` = -1), its SNR, degrees of freedom and chi-square are -1, the SNR-to-MES ratio `tce_rsnrmes`
          is negative (the -1 SNR over the MES), every parameter uncertainty is 0, the odd-even depth statistic
          `tce_bin_oedp_stat` is 0 and `tce_num_transits` is 0 for 70 of them (0 nowhere else); all become missing,
          the fitted values stay as reported. The 588 zeros of `tce_bin_oedp_stat` on successful fits stay. The
          centroid statistics the pipeline did not compute (1,560 to 1,682 TCEs per block) carry a value of 0 with an
          error of -1, and the flux-weighted centroid statistic -1; both become missing. The four bootstrap statistics
          are -1 for 239 TCEs: missing. Where the weak-secondary test was not computed (`tce_mesmad` = -1 or
          `tce_minmes` = 0, 95 TCEs), `tce_minmes`, `tce_maxmes`, `tce_rminmes`, `tce_rmesmad` (otherwise
          negative, MES over -1) and `tce_mesmad` become missing. Where all four stellar errors are 0 (129 TCEs,
          115 of them the pipeline's solar default of 5780 K, log g 4.44, metallicity 0.0 and 1.0 solar radius),
          the four errors become missing; the values stay as the pipeline used them.
        - `tce_quarters` is read as text: a string of 17 zeroes and ones for the quarters whose data reached the
          search (CSV readers drop its leading zeroes as a number), shipped as a category (229 patterns in the
          run, 168 among the shipped TCEs; 71% hold all 17 quarters).
        - Dropped, the stellar-parameter provenance codes (`tce_steff_prov`, `tce_slogg_prov`, `tce_smet_prov`,
          `tce_sradius_prov`; KIC, photometry, spectroscopy, asteroseismology, solar default): a star gets a
          spectroscopic or asteroseismic value through follow-up, and follow-up went to the KOI hosts, the outcome the
          label is read from (spectroscopy: 82% planet candidates against 23% overall; LEAK-10). Dropping them costs
          0.002 log loss (before the rule-made drop).
        - Potential leak, kept on purpose: the stellar values and their errors still show that follow-up (the errors
          alone tell a spectroscopic star from the rest at ROC AUC 0.999). They are the star's parameters, which the
          vetters read and the Autovetter used (ranked 41st and 54th of its attributes); revisit if a release of the
          KIC values from before the vetting is found.
        - Dropped, the TCEs whose class a label rule fixed from a shipped column (curator's decision, 2026-12-01),
          on the raw values: `tce_prad` over 25 Earth radii, 1,193 TCEs (1,027 false positives, 166 non-transiting;
          the radius cut leaves no planet candidate there and relabelled 135), and a period of 455 to 465 days, 215
          (all non-transiting, the 459-day instrumental systematic); 1,389 TCEs together, and 803 stars lose all their
          labelled TCEs. Untuned LightGBM on 3 star-grouped folds x 3 seeds scores the rest at 0.286 log loss against
          0.281 for the full model on the same rows. `tce_count_on_star` still counts them, as it counts the
          unlabelled TCEs: 367 shipped TCEs sit on a star with a dropped one (3% planet candidates against 26%), but
          a count of the dropped siblings adds nothing over the shipped columns (0.2861 to 0.2858, the same runs).
        - Note: three label sources still act on what the shipped columns show, and stay. Counted on the raw values
          among the 14,348 shipped TCEs: both MES ratios under 0.5, 134 (64 non-transiting, 70 false positives; the
          rule added 171 TCEs as non-transiting where no other label stood); `boot_fap` over 1e-11, 1,620 (990
          non-transiting, 625 false positives, 5 candidates; the rule used the 9.3 pipeline's bootstrap, not this
          column); the ephemeris match to RR Lyrae (the star itself, period 0.5668 days), 281 TCEs at 0.5661 to 0.5676
          days on 278 stars (266 non-transiting, 15 false positives), and to eclipsing-binary contaminators, 1,437
          false positives in the source, the twins across stars below. None sets its region's class in full. By
          region, grouped out-of-fold LightGBM log loss: the MES region 0.814, the bootstrap region 0.490, the rest
          0.254. The other labels are the vetting team's: TCERT's planet candidates and false positives of the Q1-Q12
          and Q1-Q16 catalogues (each event looked at by two or more vetters; the Q1-Q16 centroid tests were run by an
          automatic rule system and audited by vetters where it could not decide), the events TCERT's vetters called
          "not KOIs" in Q1-Q12, and the KOIs TCERT flagged not transit-like.
        - Selection: the labelled TCEs are the brighter, earlier-vetted ones (median MES 12.2 for the shipped
          TCEs against 9.6 for the 4,630 unlabelled; a classifier tells the labelled from the unlabelled apart at ROC
          AUC 0.898, grouped by star, before the rule-made drop), and the
          Autovetter calls 78% of the unlabelled non-transiting. The test folds stand for the labelled population.
        - The number format alone (decimals written) tells the classes apart at ROC AUC 0.929 (leak probe 17,
          before the rule-made drop), but
          the archive writes four significant digits, so the decimals follow the value's magnitude: the values with
          the significant digits added score as the values alone (macro ROC AUC 0.973 both, LightGBM grouped
          3-fold). No class-dependent recording.
        - No exact copies: no two TCEs share their inputs (raw table and curated frame), and no star repeats a
          planet number.
        - Potential leak, kept on purpose (twins across stars): 3,063 labelled TCEs have a labelled twin on another
          star (period within 0.01%, epoch within 2 hours), a contaminating star's signal seen on its neighbours; twin
          labels agree for 99.1% of the pairs against 55.7% expected, and part of them are the ephemeris-match rule.
          16.2% of the test TCEs have a twin in training, about the share of the unlabelled TCEs the use case
          classifies (14.3%), and the vetters matched ephemerides across the run, so it stays (splits_comment;
          figures before the rule-made drop).
        - Potential leak, kept on purpose (unlabelled siblings): the labelled TCEs of a star, against
          `tce_count_on_star` or `tce_plnt_num`, show how many of its TCEs went unlabelled (planet candidates 25% on
          stars without such a sibling, 7% with one). It adds 0.022 log loss for an untuned model (0.228 to 0.206) and
          nothing once features over the star's other periods are used (before the rule-made drop). It comes from dropping the unlabelled TCEs
          while the star stays visible, so no column choice removes it (a recount over the labelled TCEs carries it
          in full).
        - Features over a star's TCEs are part of the task (`all_rows`): untuned LightGBM scores a log loss of about
          0.23, a model with features over the periods of the star's other TCEs about 0.10 (before the rule-made
          drop; after it, untuned LightGBM on 3 star-grouped folds x 3 seeds scores 0.286, macro ROC AUC 0.973).
    """

    # Task
    target = TARGET
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "McCauliff et al. 2015 (ApJ 806, 6, section 5) and the DR24 Autovetter document (KSCI-19091 section 8, "
            "tables 2-4) report a confusion matrix and the overall and per-class error rates of the random forest's "
            "out-of-bag predictions: several threshold metrics on the maximum-posterior class, without one chosen "
            "or a cost of each confusion (MET-6, MET-7). Shallue and Vanderburg 2018 score a binary planet-or-not "
            "framing of the same labels by ROC AUC, another task. So the fallback for three classes, log_loss on "
            "the class probabilities, which the Autovetter's posteriors also are (MET-8)."
        )
    )
    grouping = Grouping(
        on="kepid",
        labels="per_sample",
        prediction_unit="row",
        context="all_rows",
        definition="""
            One group is a target star (its Kepler Input Catalog id): 9,062 stars hold the 14,348 shipped TCEs, 5,185 with one and 3,877 with 2 to 8. TCEs of one star share the star's parameters, light curve and pixels, and an eclipsing binary leaves its primary, its secondary and their residuals as several TCEs at related periods, which the Autovetter labels alike (KSCI-19091 section 6.2). 72% of the 4,630 TCEs the Autovetter classified without a label sit on stars with no labelled TCE, so the use case meets new stars. Each TCE is one prediction; when it is made, the pipeline has reported every TCE of the star (`all_rows`), of which the table keeps the count and the detection order.
        """,
    )
    splits_comment = """
        The source scores the random forest out-of-bag on random TCEs (KSCI-19091 section 8.1), which leaves the other TCEs of an eclipsing binary in training; Shallue and Vanderburg 2018 split TCEs at random too. Twins across stars stay split as they fall: 3,063 labelled TCEs share their period (within 0.01%) and epoch (within 2 hours) with a labelled TCE on another star, the same contaminating signal, and 16.2% of the test TCEs have a twin in training, against 14.3% of the unlabelled TCEs the use case classifies; holding out whole families of twins gives a log loss of 0.340 against 0.260 (0.616 against 0.219 on the linked TCEs; untuned LightGBM, grouped 3-fold; all figures on the 15,737 labelled TCEs, before the TCEs whose class a rule fixed were dropped).
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # tce_quarters is a bit string; read it as text so its leading zeroes survive.
        return pd.read_csv(raw_dir / "q1_q17_dr24_tce.csv", dtype={"tce_quarters": str}, low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()

        # The number of TCEs the run found on the star, over every TCE of the run (labelled or not).
        df["tce_count_on_star"] = df.groupby("kepid")["kepid"].transform("size")

        # Keep the labelled TCEs; the UNK ones are what the use case classifies and have no label.
        df = df[df["av_training_set"].isin(list(CLASS_LABELS))].copy()

        # Drop the TCEs whose class a label rule fixed on a shipped column: no planet candidate over 25 Earth radii
        # (the radius cut) and the spurious 459-day period (all non-transiting), on the raw values.
        rule_made = (df["tce_prad"] > RULE_RADIUS) | df["tce_period"].between(*RULE_PERIOD_WINDOW)
        df = df[~rule_made].copy()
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
        no_stellar_errors = (df[STELLAR_ERRORS] == 0).all(axis=1)
        df.loc[no_stellar_errors, STELLAR_ERRORS] = np.nan

        df["tce_quarters"] = df["tce_quarters"].str.zfill(17)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["tce_quarters"])
