"""Curated dataset definition for `alerce_ztf_light_curve_classes` (data-foundry v2). Evidence: README.md."""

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
)

LABELS_FILE = "labeled_set_lc_classifier_SanchezSaez_2020.csv"
FEATURES_FILE = "features_for_lc_classifier_20200609.csv"
PREPARED_FEATURES = "labelled_features.parquet"

# Columns of the features file that the source's deployed classifier does not use (its training notebook,
# `training_deployed_BRF_alerts_20200609.ipynb`, drops `rm_nd_cols` and then `Mean_1`, `Mean_2`): what is left are the
# paper's 152 features (Sanchez-Saez et al. 2021, Sec. 3). Among them the mean magnitude, which the paper leaves out so
# the model does not learn the magnitude distribution of each class's catalogues (not a column, but recoverable exactly
# as `Std / Meanvariance`, and tracked by `SPM_A`, as in the source's classifier), the minimum and first magnitudes,
# which the notebook drops with it (no reason given), and the absolute MJD of the last non-detection, the number of
# detections and the time span, which depend on when ZTF found the source and on the date of the data cut.
SOURCE_UNUSED_COLUMNS = (
    "n_det_1",
    "n_det_2",
    "n_pos_1",
    "n_pos_2",
    "n_neg_1",
    "n_neg_2",
    "first_mag_1",
    "first_mag_2",
    "MHPS_non_zero_1",
    "MHPS_non_zero_2",
    "MHPS_PN_flag_1",
    "MHPS_PN_flag_2",
    "mean_mag_1",
    "mean_mag_2",
    "min_mag_1",
    "min_mag_2",
    "W1",
    "W2",
    "W3",
    "W4",
    "iqr_1",
    "iqr_2",
    "delta_mjd_fid_1",
    "delta_mjd_fid_2",
    "last_mjd_before_fid_1",
    "last_mjd_before_fid_2",
    "g-r_ml",
    "MHAOV_Period_1",
    "MHAOV_Period_2",
    "Mean_1",
    "Mean_2",
)

# Non-detection features built from a limiting magnitude the feature code filled with -999: their values near -1000
# (and the medians pulled below -100 by one such value) are that placeholder, not a magnitude.
NON_DETECTION_COLUMNS = tuple(
    f"{name}_{band}"
    for name in (
        "dmag_first_det_fid",
        "dmag_non_det_fid",
        "last_diffmaglim_before_fid",
        "max_diffmaglim_before_fid",
        "median_diffmaglim_before_fid",
    )
    for band in (1, 2)
)

# Two ZTF object ids within this distance are one star seen in two overlapping fields or read-out channels.
SAME_OBJECT_ARCSEC = 1.5


def _same_sky_object(ra: pd.Series, dec: pd.Series) -> np.ndarray:
    """Component number of each row in the graph of pairs closer than SAME_OBJECT_ARCSEC on the sky."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial import cKDTree

    ra_r, dec_r = np.radians(ra.to_numpy()), np.radians(dec.to_numpy())
    xyz = np.c_[np.cos(dec_r) * np.cos(ra_r), np.cos(dec_r) * np.sin(ra_r), np.sin(dec_r)]
    chord = 2 * np.sin(np.radians(SAME_OBJECT_ARCSEC / 3600) / 2)
    pairs = cKDTree(xyz).query_pairs(chord, output_type="ndarray")
    n = len(xyz)
    graph = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(n, n))
    return connected_components(graph, directed=False)[1]


class AlerceZtfLightCurveClasses(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "Which of 15 classes of variable or transient source is a ZTF object, judging from its light-curve "
            "features?"
        ),
        use_case=(
            "The ALeRCE alert broker classifies every Zwicky Transient Facility source with at least six detections "
            "and updates the classes daily; astronomers select samples of variable stars, AGN and quasars from the "
            "class probabilities."
        ),
        row=(
            "One ZTF object of the broker's labelled set: a source whose class came from a cross-match with an "
            "external catalogue (123,496 objects, light curves up to 9 June 2020)."
        ),
        predicted=(
            "The catalogue class: four supernova types, quasar, AGN, blazar, young stellar object, cataclysmic "
            "variable or nova, long-period variable, eclipsing binary, delta Scuti, RR Lyrae, Cepheid or other "
            "periodic."
        ),
        known=(
            "The paper's 152 features: variability, period and supernova-model fits of the g and r light curves, "
            "non-detection statistics, ZTF and AllWISE colours, galactic coordinates, a star-galaxy score and the "
            "alerts' real-bogus score."
        ),
        split=(
            "Sources the catalogues did not label, among those the survey observed in the same period; the ZTF ids "
            "of one star (overlapping fields) stay on one side."
        ),
        changes=(
            "We group the ids of one star, 1.5 arcseconds apart, so a star is never on both sides, and set the "
            "feature code's -999 placeholders and the star-galaxy score's 0.5 'not in the catalogue' code to missing."
        ),
        fit="approximate",
        fit_reason=(
            "These are the broker's own labels, features and model, but the labelled sources have longer light "
            "curves than the ones it classifies (median 25 g detections against 13; with at most 13, log loss 0.33 "
            "against 0.17) and another class mix (other periodic 1% against 32%). Sky position is not the gap (the "
            "galactic plane scores better), and the supernovae are scored on full light curves."
        ),
    )

    # Dataset
    unique_name = "alerce_ztf_light_curve_classes"
    domain = "physics & astronomy"
    sources = (
        Source(
            role="publication",
            platform="Other",  # Zenodo, the data release of the paper
            url="https://doi.org/10.5281/zenodo.4279623",
            license="CC BY 4.0",
            year="2020",
            bibtex="""
                @article{sanchezsaez2021alert,
                  title={Alert Classification for the {ALeRCE} Broker System: The Light Curve Classifier},
                  author={S{\\'a}nchez-S{\\'a}ez, P. and Reyes, I. and Valenzuela, C. and F{\\"o}rster, F. and Eyheramendy, S. and Elorrieta, F. and Bauer, F. E. and Cabrera-Vives, G. and Est{\\'e}vez, P. A. and Catelan, M. and others},
                  journal={The Astronomical Journal},
                  volume={161},
                  number={3},
                  pages={141},
                  year={2021},
                  doi={10.3847/1538-3881/abd5c1}
                }
            """,
            files=(LABELS_FILE, FEATURES_FILE),
        ),
    )
    download_description = """
        We download the Zenodo record of the paper (one tar.gz of 1.12 GB, md5 f0c8c47fb530613718a3cf0c4678a3e4) and
        unpack it. The definition reads the labelled set and the features file; it writes the features of the
        labelled objects to `labelled_features.parquet` once (`_prepare_raw_files`).

        mkdir -p local-data-warehouse/alerce_ztf_light_curve_classes && cd local-data-warehouse/alerce_ztf_light_curve_classes && wget -O files_for_lc_classifier_SanchezSaez2020.tar.gz "https://zenodo.org/api/records/4279623/files/files_for_lc_classifier_SanchezSaez2020.tar.gz/content" && tar xzf files_for_lc_classifier_SanchezSaez2020.tar.gz
    """
    curation_comments = """
        We start with `labeled_set_lc_classifier_SanchezSaez_2020.csv` (123,496 objects, the labelled set of the
        paper's Sec. 2.2) joined on `oid` to `features_for_lc_classifier_20200609.csv` from the Zenodo record of
        Sanchez-Saez et al. (2021).

        - Prediction point: a ZTF source with at least six detections in g or r, its light curve up to 9 June 2020,
          not yet labelled by any catalogue; the broker assigns it a class. The features are computed from the
          light curve and the alerts at that date; the label comes from an external catalogue (CRTS, LINEAR,
          ASAS-SN, Gaia DR2, MILLIQUAS, ROMABZCAT, Oh et al. 2015, SIMBAD, TNS, a CV list) and is never read by
          the feature code.
        - Files: the features file holds 868,371 ZTF objects, the labelled ones among them (all 123,496 found, one
          row each). The third file, the classifier's probabilities for all 868,371 objects (the labelled ones
          included), is left out: it is the source model's output and carries no label.
        - Features: the 152 the source's classifier uses (its training notebook drops 29 columns of the features
          file and the two `Mean` magnitudes, `SOURCE_UNUSED_COLUMNS`). Left out with them are the mean, minimum
          and first magnitudes (the paper leaves out the mean magnitude so the model does not learn the magnitude
          distribution of each class's catalogues; the notebook drops the minimum and first with it; the mean
          magnitude is not a column, but recoverable exactly as `Std / Meanvariance`, and tracked by `SPM_A`, as in
          the source's classifier), and the
          absolute MJD of the last non-detection, the number of detections and the light curve's time span, which
          the source drops as they depend on when ZTF found the source and on the date of the data cut. The
          counts and depths of the non-detections after the first detection (`n_non_det_after_fid` and kin) stay
          as in the source; they carry part of the same timing (Spearman 0.53 with the dropped `delta_mjd_fid`;
          dropping them costs 0.003 in log loss). `ra` and `dec` are dropped
          (the galactic coordinates `gal_l`, `gal_b` stay, as in the source); `source` and `id_source` name the
          catalogue that gave the label and are dropped.
        - Missing values: the features file leaves a feature it could not compute empty (up to 39% of the objects
          per feature, 11 features never; one band is empty when the source has fewer than six detections there),
          and the source fills these with -999 only for its random forest; we keep them missing. The non-detection features use
          a limiting magnitude of -999 where none was recorded: 4 to 31 objects per column carry values near
          -1000 (or a median below -100 pulled down by one), set to missing (`NON_DETECTION_COLUMNS`); `sgscore1`
          is -999 for 3 objects, also set to missing. `sgscore1` is exactly 0.5 for 7,378 objects (6.0%, against
          0.12% in the band 0.49-0.51 around it): ZTF assigns 0.5 to a Pan-STARRS1 source that is not in the
          point-source catalogue (arXiv 2012.01544; bright variable stars often get it), not a
          50% star probability, so it is set to missing too; the missing flag keeps the information (long-period
          variables 38%, supernovae 22-31% apart from the superluminous ones (1 of 24), quasars and AGN under 2%).
        - Same star, two ids: ZTF gives a star a separate object id in each overlapping field or read-out channel.
          6,034 pairs of labelled ids lie within 1.5 arcseconds (11,686 objects, 9.5%; 6,042 pairs within 5
          arcseconds, so the radius does not matter), 99.95% with the same class (3 pairs differ: 2 eclipsing
          binary against RR Lyrae, 1 AGN against blazar), and their galactic coordinates agree to about 1e-4
          degrees (median 0.2 arcseconds). `sky_object` groups them (connected components of the pairs), so a
          star is never on both sides of a split; both light curves stay, since the broker classifies each id. The
          other id in training helps a little: LightGBM's out-of-fold log loss is 0.2099 under a random split of
          ids against 0.2116 grouped by star (hessian floor 1, 3 folds x 3 repeats), and the 7,870 ids whose twin
          is in training under the random split score 0.253 against 0.272; the grouping keeps that out. Each test
          id is predicted from the training rows and its own features; no model step reads a star's other test ids
          (no transductive learning). That read would gain 0.0062 log loss (0.0054-0.0072 over the 9 splits; 0.278
          to 0.212 on the 11,686 ids of multi-id stars); the unlabelled stream holds same-star pairs as often as the
          labelled set (9.0% of its ids against 9.5%), and 0.28% of its ids lie next to a labelled id.
        - Note: untuned LightGBM diverges on this task (log loss 3.0, accuracy 0.85 on one grouped fold): with 15
          classes, some tiny, its default minimum hessian per leaf (1e-3) lets leaves of nearly certain rows take
          extreme values. A floor of 1 (`min_sum_hessian_in_leaf=1`) gives 0.21 and accuracy 0.94, a learning rate
          of 0.03 with 500 trees 0.23. The probes run the default and read too low here; the experiments in these
          notes use the floor.
        - Sky position: the galactic coordinates alone give a log loss of 1.21 against 1.73 for the class shares
          (quasars lie away from the galactic plane, the stars' catalogues cover their own parts of the sky); without
          them LightGBM scores 0.220 against 0.209. They are kept, as in the source.
        - Class mix: the labelled set is the cross-matched catalogues' sources, not a draw of the 744,875 unlabelled
          sources of the same features file. It is not brighter (median r mean magnitude 16.6 against 16.2), but
          it lies away from the galactic plane (median |b| 30 against 7 degrees) and has longer light curves
          (median 25 g detections against 13); a classifier tells labelled from unlabelled sources apart at ROC
          AUC 0.95 on the 152 features (0.92 without the galactic coordinates). Its class shares (eclipsing
          binaries 31%, RR Lyrae 26%, quasars 21%, superluminous supernovae 24 objects) differ from the broker's
          predicted classes of the unlabelled sources (RR Lyrae 4%, quasars 3%, other periodic 32%, young stellar
          objects 11%). Light-curve length is the larger gap: on the labelled sources with at most 13 detections
          in each band (the stream's median), LightGBM scores log loss 0.33 against 0.17 on the rest, and delta
          Scuti recall falls to 0.08 against 0.73 (the period cannot be measured); the sources within 10 degrees of
          the galactic plane score better than the rest (0.147 against 0.222).
        - The features are a vectorised light curve; the field's own classifier is a balanced random forest on
          them, still in production in the 2025 expansion of the classifier (arXiv 2503.19698, about 220,000
          labelled sources), and the paper's gradient boosting reached a higher macro F1 at the bottom level (0.71
          on one split against 0.61 for the balanced random forest on one split; 0.59 is its 20-split mean). No
          published comparison of a light-curve (sequence) model on this labelled set was found (searched
          2026-11-29). The nearest, by the ALeRCE team (ATAT, Cabrera-Vives et al. 2024, A&A 689, A289), puts a
          transformer on light curves plus tabular features at macro F1 82.9 against 79.4 for ALeRCE's balanced
          hierarchical random forest on 429 features, on the simulated ELAsTiCC set, not ZTF. Measured here: the
          alert light curves (detections up to 9 June 2020, from the ALeRCE API) of a class-stratified sample of
          15,462 labelled objects (every id of a class up to 1,500), 3 folds grouped by star x 2 seeds: LightGBM on
          the 152 features scores log loss 0.509 and balanced accuracy 0.742, a bidirectional GRU on the light curve
          0.795 / 0.625, a dilated 1D-CNN 0.907 / 0.570, and either network with the 152 features added 0.618-0.629
          / 0.669-0.675; the sequence models do better only on the rarest supernova classes (SNIbc, SLSN). The
          networks are untuned and see detections only (no non-detections, no AllWISE colours). Tabular models are
          competitive here, and beat the sequence models tested (SEL-12).
        - Classes: the 15 of the paper's bottom level, as named there; the hierarchical top level (transient,
          stochastic, periodic) is another framing of the same labels and is not shipped.
        - AGN and quasars: the paper's Appendix C.1 finds 2,420 labelled sources whose AGN or quasar class disagrees
          with SIMBAD (17% of the AGN, 6% of the quasars), from the catalogues' different cuts between the two.
          Confusion within the pair is 21.9% of the log loss (regularised LightGBM, one repeat); merging the two in
          scoring lowers nine models' log loss by 0.04 to 0.06 and changes no model's rank. The 15 classes stay, as
          in the source.
        - Failed fits: the feature code's fits sometimes fail and leave extreme numbers: harmonic amplitudes up to
          2.2e13 mag (`Harmonics_mag_1_1` above 1e3 on 8.4% of the rows), `MHPS_ratio` up to 1e17, `GP_DRW_tau` up
          to 2.5e7 days. They are kept, as in the source's file and classifier; trees are unaffected, scaled or
          neural models need a clip.
    """

    # Task
    target = "classALeRCE"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "Sanchez-Saez et al. (2021) report macro-averaged precision, recall and F1 side by side at both levels "
            "(abstract: macro precision 0.57 and recall 0.76 at the bottom level) and tune the random forests' "
            "hyper-parameters by macro recall in a 5-fold cross-validation. That tuning criterion is not taken: "
            "astronomers build samples by thresholding the class probabilities per query, so the probabilities are "
            "the output used (MET-8); the superluminous supernovae have 4 to 12 rows per test fold, so their recall "
            "moves in steps of 0.08 to 0.25 (MET-6). A class-balanced log loss, the probability score nearest that "
            "criterion, ranks nine models differently from log loss (Kendall tau 0.44, one repeat) but does not "
            "resolve them: on the 9 shipped splits log loss ranks six models (three LightGBM variants, logistic "
            "regression with and without class weights, a balanced random forest) the same on every split, while "
            "the class-balanced score flips 9 of their 15 pairs between splits (split-to-split Kendall tau 0.58, "
            "lowest 0.20), driven by the superluminous supernovae (per-class loss 2 to 11), and it rewards a model "
            "trained on a uniform class prior (class-weighted logistic regression is 6th of 6 on log loss and 2nd on "
            "the balanced score) (MET-4). Log loss weights the catalogues' class mix; re-weighted to the broker's "
            "predicted mix of the unlabelled sources, a fact of the selection rather than class balance, LightGBM "
            "scores 1.125 against 0.209. It is not carried by the large classes: eclipsing binaries, RR Lyrae and "
            "quasars, 78% of the rows, carry 39% of it; other periodic, blazars and AGN, 6% of the rows, 38%. So "
            "log loss (MET-4, MET-5, MET-6, MET-8)."
        ),
    )

    accepted_check_warnings = {
        "task_group_labels_mismatch": "Each ZTF id was cross-matched with the catalogues on its own, so the labels are "
        "per id: 3 of the 5,780 groups of two or more ids carry two classes (2 eclipsing binary against RR Lyrae, 1 "
        "AGN against blazar), real disagreements between catalogue entries, not one label per star by construction.",
    }

    split_leaf = "L-FILL.unit"
    time_basis = TimeBasis(
        "RetrospectiveFillIn",
        """
        the paper trains on the catalogue-labelled sources and classifies the 868,371 ZTF sources of the same
        period with features computed at the same data cut (9 June 2020; Sec. 5.3, the Zenodo classifications), so
        the test objects stand for unlabelled sources of that period, which are not later than the labelled ones
        (first-alert year 2020 for 1.2% of the unlabelled against 4.7% of the labelled). The daily-stream (forward)
        reading is not taken: every feature is read at the 9 June 2020 cut, so no row holds a source as of its
        first classification; forward against contemporaneous by the id's year scores 0.293 against 0.276 (2019)
        and 0.175 against 0.171 (2020), a partial reading on two years that mostly shifts the class mix. Not
        tested: sources ZTF finds later, with shorter light curves, and the unlabelled stream's class mix.
        """,
    )
    grouping = Grouping(
        on="sky_object",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one star or galaxy on the sky: the ZTF object ids within 1.5 arcseconds of each other (connected components of such pairs), which ZTF issues separately in each overlapping field or read-out channel: 117,590 groups, 111,810 of one id and 5,780 of two to four ids (11,686 rows), 3 of them with two classes. The use case meets sources the catalogues did not label, so a test source's other light curve is never in training. One prediction reads one id, as the broker does: it scores each id from that id's own light curve, so a star's other test ids are no context. Sanchez-Saez et al. (2021, Sec. 4) split the ids at random (80/20, stratified), so our split is stricter.
        """,
    )
    splits_comment = """
        Almost every group is a single id, so the split is a random draw of sources; under a random split of ids
        9.5% of the objects would have their star's other id in training, with the same class in 99.95% of the pairs.
        The source's random split of ids scores about 0.002 lower, from the twins (log loss 0.2099 against 0.2116
        grouped; LightGBM, 3 folds x 3 repeats).

        - Protocol: each test id is predicted from the training rows and its own features; no model step reads a
          star's other test ids (`sky_object`, or `gal_l` and `gal_b`, which agree to about 1e-4 degrees within a
          star), as the broker scores each id alone (no transductive learning). Averaging the predicted
          probabilities of a star's test ids would lower the log loss by 0.0062 (0.0054 to 0.0072 over the 9
          splits; 0.278 to 0.212 on the 11,686 ids of stars with two or more ids; LightGBM, 3 folds x 3 repeats);
          star-level features carry none of it (0.0003). The unlabelled stream has same-star pairs as often as the
          labelled set (9.0% of its ids against 9.5%); a stream id whose star is in the labelled set is 0.28% of the
          stream, so the grouped split keeps seen stars out of test, as deployment does.
        - Young stellar objects cluster in star-forming regions: 656 of the 657 whose nearest labelled id of another
          star lies within 1 arcminute share its class. They help a test object under fill-in as they help an
          unlabelled one in the same region; a split by sky tile raises the YSO log loss from 0.52 to 0.91.
    """

    prepared_raw_files = (PREPARED_FEATURES,)

    def _prepare_raw_files(self, raw_dir: Path) -> None:
        import polars as pl

        oids = pl.read_csv(raw_dir / LABELS_FILE, columns=["oid"])["oid"]
        features = (
            pl.scan_csv(raw_dir / FEATURES_FILE, infer_schema_length=10000)
            .filter(pl.col("oid").is_in(oids.implode()))
            .collect()
            .sort("oid")
        )
        features.write_parquet(raw_dir / PREPARED_FEATURES)

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        labels = pd.read_csv(raw_dir / LABELS_FILE)
        features = pd.read_parquet(raw_dir / PREPARED_FEATURES)
        return labels.merge(features, on="oid", how="inner", validate="one_to_one")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.sort_values("oid", kind="stable").reset_index(drop=True)
        # 1. The ids of one star (overlapping fields) form one group, numbered in the order of its first id.
        component = _same_sky_object(df["ra"], df["dec"])
        first_oid = df.groupby(component)["oid"].transform("min")
        df["sky_object"] = pd.Series(pd.factorize(first_oid, sort=True)[0], index=df.index).map("star_{:06d}".format)
        # 2. The source's feature set: drop the columns its classifier does not use, the positions and the
        #    catalogue that gave the label.
        df = df.drop(columns=[*SOURCE_UNUSED_COLUMNS, "oid", "ra", "dec", "source", "id_source"])
        # 3. Placeholders: -999 limiting magnitudes in the non-detection features, -999 star-galaxy scores.
        for column in NON_DETECTION_COLUMNS:
            df.loc[df[column] < -100, column] = np.nan
        df.loc[df["sgscore1"] == -999, "sgscore1"] = np.nan
        # 4. sgscore1 == 0.5 is ZTF's code for a PS1 source missing from the point-source catalogue, not a probability.
        df.loc[df["sgscore1"] == 0.5, "sgscore1"] = np.nan
        return df.replace([np.inf, -np.inf], np.nan)

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # Every feature is a number; the group column is a name and no model input.
        return FeatureTypes(categorical=["sky_object"])
