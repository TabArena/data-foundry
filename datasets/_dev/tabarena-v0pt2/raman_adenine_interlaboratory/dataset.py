"""Curated dataset definition for `raman_adenine_interlaboratory` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import pandas as pd

from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    Spectrum,
    Splits,
    TaskSummary,
    TimeBasis,
    drop_columns,
)
from data_foundry.definition.splits import grouped_splits

PREFIX = "raman_"

# The spectrum's columns are named by their wavenumber alone. They are picked positively: an exclusion list would
# swallow any column a caller adds, which is how the duplicate check below was once silently disabled.
WAVENUMBER = re.compile(r"\d+(?:\.\d+)?")

# Ten repeats of three folds over the 15 laboratories, five held out per fold: the dimensions the protocol sets for
# a training side of this size, kept when the grouping key moved to the solution so the folds did not change.
REPEATS = 10
FOLDS = 3

# The source's own columns. `method` is `substrate`@`laser` and copies the pair, so it is dropped. `sample` names
# the solution each laboratory prepared from the centrally shipped kit to a centrally fixed level, so with the
# substrate it is an exact lookup of the concentration: it stays, as half of the grouping key, and the container's
# feature list drops a group column, so no model reads it. `type` separates the blanks and the calibration
# standards, whose concentrations the bench prepared and knows, from the study's blind unknowns; it is no input
# either, but the split reads it (the curator's decision on review issue 6), so it leaves the frame last.
COPIED_OR_LEAKING = ("method",)

# What a bench knows the concentration of before it predicts: its own blanks and its own calibration standards.
KNOWN_TO_THE_BENCH = ("blank", "train")


class RamanAdenineInterlaboratory(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "How much adenine is in a solution, from its surface-enhanced Raman spectrum measured in a "
            "laboratory whose spectra the model has never seen?"
        ),
        use_case=(
            "A laboratory that wants to use surface-enhanced Raman spectroscopy quantitatively asks whether a "
            "calibration built elsewhere survives its own bench. The European interlaboratory study this data "
            "comes from was run to answer that: 'to define a methodology to assess the reproducibility and "
            "trueness of a quantitative SERS method and to compare different methods'. The decision is whether "
            "to trust a transferred calibration or to build one in house."
        ),
        row=(
            "One spectrum of one prepared adenine solution, measured in one laboratory on one piece of substrate "
            "or, for the colloidal substrates, from one colloid batch."
        ),
        predicted=(
            "The adenine concentration of the solution as a fraction of its substrate's calibration range, which "
            "is the scale the study compares methods on; 1.0 is the top standard of that substrate's series and "
            "a few unknowns sit just above it."
        ),
        known=(
            "The spectrum, the substrate and the laser. A laboratory knows both about its own bench, and on this "
            "scale neither bounds the answer: a predictor given the substrate alone scores R2 0.000 against the "
            "range-normalised target, where against the raw concentration it scored 0.355."
        ),
        known_at_scoring="",
        split=(
            "A prepared solution the model has not seen, measured on a bench it has calibrated on: whole "
            "laboratories are held out, and a held-out bench's own standards train while its unknowns are scored."
        ),
        changes=(
            "All four substrate cuts are read as one dataset, over the source's own table rather than the "
            "benchmark's per-substrate files, and the concentration is divided by its substrate's calibration "
            "range. Dropped: the solution's identity and the method string, which hand over or copy the answer; "
            "the batch and the replicate letter, which name the repeat; and the blank/calibration/test label, "
            "which the split reads instead."
        ),
        fit="approximate",
        fit_reason=(
            "Adenine in buffer is a model analyte, so nobody acts on the number itself; what is real is the "
            "transfer question the study was built to ask, and holding whole laboratories out puts it to the "
            "test. The task is the study's own situation: a new bench calibrates on the standards it was sent "
            "and is scored on the 1,175 blind unknowns, as the participants were."
        ),
    )

    # Dataset
    unique_name = "raman_adenine_interlaboratory"
    domain = "chemistry & material science"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.5281/zenodo.3572359",
            license="CC BY 4.0",
            year="2019",
            bibtex=r"""
                @article{fornasaro2020sers,
                  title={Surface Enhanced {Raman} Spectroscopy for Quantitative Analysis: Results of a Large-Scale
                         European Multi-Instrument Interlaboratory Study},
                  author={Fornasaro, Stefano and Alsamad, Fatima and Baia, Monica and others},
                  journal={Analytical Chemistry},
                  year={2020},
                  doi={10.1021/acs.analchem.9b05658}
                }
            """,
        ),
    )
    data_tags = ()
    split_leaf = "L-PLACE.groups"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the use case is a laboratory that did not take part in building the model, which is a group the data does
        not contain, so whole laboratories are held out with all their spectra, batches and replicates. The
        concentration of a prepared solution does not change with time and no row carries a date; the three
        substrate batches are a bench property, not a calendar. The split cannot test a substrate or a laser the
        study did not cover, nor an unseen batch: the three colloid lots were made centrally and shipped to every
        laboratory, so each lot sits on both sides of every fold.
        """,
    )
    download_description = """
        The study's own table is on Zenodo, "isSupplementTo" the paper, as one CSV of every spectrum with its
        laboratory, substrate, laser, solution, batch and replicate.

        mkdir -p local-data-warehouse/raman_adenine_interlaboratory/zenodo
        cd local-data-warehouse/raman_adenine_interlaboratory/zenodo
        curl -L -o ILSdata.csv "https://zenodo.org/api/records/3572359/files/ILSdata.csv/content"
    """
    curation_comments = """
        We start with `ILSdata.csv` from Zenodo 10.5281/zenodo.3572359: all 3,516 spectra of the European
        interlaboratory SERS study, 534 bands from 400 to 1,999 cm-1, with the laboratory, substrate, laser,
        solution, type, concentration, batch and replicate of each.

        - Prediction point: a laboratory has measured a prepared adenine solution on its own bench and does not
          know the concentration. Known are the spectrum and the laboratory's own settings. The answer is the
          concentration.
        - Which copy is the data (PROV-8). The benchmark publishes this study as four files, one per substrate
          (225, 630, 810 and 1,851 spectra, 3,516 together), and each carries only the concentration: the
          laboratory, the batch and the solution are gone. The task the study asks cannot be built from them. The
          source's own table carries all of it, so the definition reads Zenodo and the four files are not used.
        - The record's name is historical. It was screened as the smallest of the four substrate cuts, and the
          record itself says the other three are aliases of it; this definition is the one dataset over all four
          that the record proposes. The name no longer describes the data and a rename is an issue for the
          curator.
        - The split holds out whole laboratories (15 of them, SPLIT-1) and gives each held-out bench what the
          study gave it: its own blanks and its own calibration standards, labelled, in the training side, and a
          score on its blind unknowns alone (the curator's decision on review issue 6). That is the study's own
          situation, where each laboratory calibrated on the kit it was sent before predicting its unknowns, and
          it is also the question the study asked, since the training side still holds every other bench. The
          price is that a laboratory is deliberately split across the two sides, which the grouped check reports
          and the definition accepts, and that 1,175 of the 3,512 rows are scored.
        - Two columns are dropped because each would hand over the answer or copy another column. `sample` names
          the solution (C0 to C9, X1 to X5); each laboratory prepared its own from a centrally shipped kit to a
          centrally fixed level, so the concentration is a function of the substrate and the solution together, 0
          of 60 pairs ambiguous, and the solution alone explains 50.6% of the target's variance. `method` is the
          substrate and the laser joined with an `@`. A third, `type`, separates blanks and calibration standards
          from the blind unknowns; it is no input either, but the split reads it, so it leaves the frame last.
        - What stays as an input beside the spectrum: the substrate and the laser, the two facts a laboratory
          holds about its own bench. On the range-normalised target they carry no bound on the answer (below).
          Out go the replicate letter and the batch: on the colloidal rows, where `replica` is empty, `batch` is
          the replicate letter under another name, so both name the repeat rather than a property of the
          measurement (the curator's decision on review issue 7).
        - The spectrum ships as the study published it and is declared as one (`special_features`, CLEAN-26),
          state `raw`. Bands a laboratory's instrument did not cover are missing in the source's table, and they
          stay missing: 179 of the 3,512 shipped rows (5.1%) have a gap, all of them in two laboratories (P15 at
          16.70% of its bands, P07 at 3.74%), and 355 of the 534 bands are complete for every row. Cutting the axis
          to those 355 would make every row whole and is a modelling choice the rule leaves to the curator, so it
          is an issue rather than a step here.
        - Four spectra are each in the table twice. Every pair shares the laboratory, the substrate, the laser
          and the solution and differs only in the batch (P09, twice) or the replicate letter (P15, P18), so one
          measurement was filed under two labels rather than measured twice; the same spectrum cannot belong to
          two substrate batches. The copy is dropped and the first row kept (LEAK-19), which leaves 3,512. Both
          rows of every pair sit in one laboratory, so no split could have separated them.
        - 3,512 spectra over 15 laboratories, 43 distinct concentrations from 0 to 9 micromoles per litre, 234 of
          them blanks. The unit is in the study's supporting information, not in its main text. What ships is not
          that scale: the target is the concentration divided by its substrate's calibration range, the top
          standard of that substrate's own series (cAu 0.9, cAg 1.8, sAu 4.5, sAg 9.0 micromoles per litre), so
          it runs 0 to 1.011 and a plain root mean squared error on it is the study's own reported criterion (the
          curator's decision on review issue 5). Five unknowns per substrate were prepared off the standards'
          grid and one of them sits just above the top standard, which is where the 1.011 comes from.
        - The Zenodo record holds a second file, `Dataset.zip`, with the same 3,516 spectra on each instrument's
          own axis (median step 1.08 cm-1, out to 400-4,000 cm-1). The CSV is read instead because it is the
          study's own common grid over the region its protocol prescribes, faithful to 0.1-2% against an
          interpolation of the native axis (CLEAN-26 asks for the source's own common grid).
        - The study rejected four of its 39 calibration curves on a system-suitability check, "because of very low
          quality of the linear fit (r2 lower than 0.6, p value for the F test higher than 0.01)": cAg@532,
          cAg@785 and cAu@785 from P14 and sAu@785 from P06. Three of them are in this table, 225 rows. Their
          spectra stay: what the study rejected was the fitted calibration, not the measurements, and its own
          count of analysed spectra still holds all 3,516 (CLEAN-11). The two cuts it rejected as data, P10's
          cAg@532 and cAu@785 for traces of parafilm, are already absent from the table.
        - What is scored. Of the 3,512 rows, 2,103 are a laboratory's own calibration standards (C1 to C9) and
          234 are blanks, concentrations that bench prepared and therefore knows; 1,175 are the study's blind
          unknowns (X1 to X5), the only rows where the answer is unknown to the measuring laboratory. Those 1,175
          are what the task scores, and the other 2,337 train in every fold, their own laboratory's included. A
          test fold holds 320 to 450 scored rows and a training side 3,062 to 3,192.
        - Potential leak, kept on purpose (LEAK-9, an evaluation leak): a held-out laboratory's rows are its whole
          designed series, 15 solutions in three batches, so a method that reads the other test rows can rank a
          spectrum inside its own block instead of reading a concentration. Measured against the best honest model
          (LightGBM on a Savitzky-Golay first derivative with a standard normal variate, RMSE 1.849): recovering
          the blocks from the shipped frame alone and ranking inside them reaches 1.658, better on 29 of 30
          splits, which is 0.086 of R2 against the 0.171 of R2 that separates an honest model from a predictor
          that knows only which block a row is in; scaling each block's columns over the training and test rows
          together reaches 1.704; averaging a prediction over the repeats of one solution reaches 1.724. The split
          cannot stop any of these; the protocol line in `splits_comment` does.
        - The substrate and the laser are inputs again, which they were not between 2026-11-27 and the
          re-targeting. They were dropped because each substrate was given its own concentration series, cAu to
          0.90, cAg to 1.82, sAu to 4.50 and sAg to 9.00, four rescalings of one design, so the pair bounded the
          answer before a band was read (LEAK-10). Dividing the target by that very range removes the bound at
          its root: a predictor handed the substrate scores R2 0.000 against the normalised target, where it
          scored 0.355 against the raw concentration. What is left is what a laboratory really does hold about
          its own bench (the curator's decision on review issue 5).
        - What the task is worth, on the target and the scored population as they now stand (the decisions of
          2026-12-01). Untuned, on the 30 shipped splits, scored on the 1,175 blind unknowns: LightGBM R2 0.489
          (SD 0.121), a random forest 0.453, a linear model 0.292, the best single band 0.025, every family above
          the dummy on 100% of the splits and no probe flag. Holding a laboratory out costs 0.163 of R2 against a
          random split of the same rows (0.489 against 0.652), so the transfer is what the task measures. The
          representation ladder this technique registers, run with a ridge on the same splits: raw bands -0.379,
          a standard normal variate 0.369, that variate with a Savitzky-Golay first derivative 0.349. On this
          target the derivative adds nothing and no ridge rung reaches the untuned tree model, which is the
          opposite of what held on the pooled, un-normalised target. Per laboratory, scored against that
          laboratory's own mean rather than the global one, the ridge on raw bands reaches a median of 0.161 with
          10 of the 15 benches above zero, the best at 0.493 and the worst at -3.135.
        - One probe number to disregard on this definition. The group probe's "learnability across groups" line
          (ridge -1.571, random forest -1.503, LightGBM -1.491, 5-nearest-neighbour -1.560) is an artifact of the
          warm start, not a measurement of it: the probe fills an out-of-fold prediction vector with zeros and
          then scores every row of the frame, and here 2,337 of the 3,512 rows are never in a test side, so they
          enter that score as a prediction of 0 against true values up to 1.011. Scored on the rows the task
          actually scores, the same ridge reaches -0.341 per fold and -0.297 pooled out of fold. The split gap
          the same probe reports is unaffected, since it compares like with like: 0.652 on a random split against
          0.489 grouped.
        - Why the headline is lower than it was. On the raw concentration an honestly preprocessed model reached
          R2 0.601, and a predictor handed nothing but the substrate reached 0.355 of that, because the four
          substrates run to 0.9, 1.8, 4.5 and 9.0 micromoles per litre and the pooled variance is mostly between
          them. Dividing by the range removes that: the substrate alone is worth R2 -0.011 against the normalised
          target. What is left to explain is the concentration inside one working range, which is what the study
          compares methods on, so the smaller number is the harder and fairer one.
          Measured on the old target, per method inside the block: sAu@785 0.535, sAg@785 0.447, sAg@532 0.438,
          cAu@785 -0.346, cAg@785 -0.372, cAg@532 -1.653. The three colloidal methods, 853 of the 3,512 rows, are
          where this dataset is weak; the solid substrates carry it.
    """

    # Task
    target = "conc_in_range"
    problem_type = "regression"
    metric = Metric.source(
        "rmse",
        original="RMSEP",
        reference="https://doi.org/10.1021/acs.analchem.9b05658",
        inputs=None,
        definition=(
            "The study's own criterion: the root mean square error of prediction, which it names as the single "
            "acceptability criterion of a SERS method, with the standard error of prediction and the bias as the "
            "precision and trueness beside it (Comparison among Methods, Table 1). Table 3 reports all three "
            "normalised by each method's calibration range, so that methods covering different ranges compare; "
            "the non-normalised values are in the supporting information. What ships is that normalised scale: "
            "the target is the concentration as a fraction of its substrate's calibration range, so a plain root "
            "mean squared error on it is the study's own criterion (the curator's decision on review issue 5)."
        ),
    )
    accepted_check_warnings = {
        "splits_rows_never_tested": (
            "The 2,337 rows that are never scored are exactly the blanks and the calibration standards, whose "
            "concentration the bench that measured them prepared and knows. They train in every fold, as a "
            "laboratory's own standards do, and scoring a model on them would score it on labels the actor "
            "already holds. The scored population is the study's 1,175 blind unknowns."
        ),
        "dataset_spectrum": (
            "179 of the 3,512 rows have a band their laboratory's instrument did not reach, all of them in two "
            "laboratories, and they stay missing because the spectrum ships as the study published it. The gap "
            "carries nothing on its own: a model given only the missing-value pattern scores -0.007."
        ),
    }

    grouping = Grouping(
        on=["labcode", "sample"],
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one prepared solution at one laboratory: the 15 participants each prepared the same 15
            solutions from the centrally shipped kit, so there are 225, and a group holds that solution's 6 to 21
            measurements across the bench's substrates, lasers, batches and replicates. Holding whole solutions
            out is what keeps a repeat of the very same prepared liquid off both sides, which is the leak the
            study's design can produce; the laboratory alone is too coarse a key for that and says something the
            split does not deliver.

            The folds are drawn over the laboratories, five of the 15 per fold, and of a held-out laboratory's
            groups only its five blind unknowns are scored: its blanks and calibration standards are groups of
            their own and stay in the training side with their labels, as the study gave every participant a kit
            to calibrate on. So what a model meets is a solution it has never seen, measured on a bench it has
            calibrated on. Each spectrum is predicted on its own, as a laboratory reads one measurement at a
            time.
        """,
    )

    splits_comment = """
        Ten repeats of three folds over the 15 laboratories, five of them in every test fold. A held-out
        laboratory arrives as the study's participants did, with the kit of standards it was sent: its 234 blanks
        and its calibration standards are in the training side with their labels, and the score is its blind
        unknowns alone (the curator's decision on review issue 6). A test fold holds 320 to 450 scored rows, a
        training side 3,062 to 3,192 rows, and 1,175 of the 3,512 rows are ever scored.

        Why a laboratory is split across the sides, which the grouped check reports and the definition accepts:
        a bench that starts cold is not the situation this study put anyone in, and scoring a model on standards
        whose concentration the measuring bench prepared would score it on labels the actor already holds.
        Nothing a model sees about a scored row was measured on that row: the standards are separate solutions.

        Protocol (LEAK-9, an evaluation leak): each spectrum is predicted from the training rows and its own
        features only. No feature or model step may use other test rows of the held-out laboratory, their block
        structure, or statistics computed over them. A method that learns from the test block is called out and
        not benchmarked.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # Only read here (cached across edits of `_clean`).
        return pd.read_csv(raw_dir / "zenodo" / "ILSdata.csv", low_memory=False)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()

        # The solution's identity and the method string (curation notes).
        df = drop_columns(df, list(COPIED_OR_LEAKING))

        # The target is the concentration as a fraction of its substrate's calibration range, which is the scale
        # the study reports on (the curator's decision on review issue 5). The range is the top standard of that
        # substrate's own series, so an unknown prepared above it lands just over 1.
        ranges = df.loc[df["type"] == "train"].groupby("substrate")["conc"].max()
        if sorted(ranges.round(2)) != [0.9, 1.8, 4.5, 9.0]:
            raise ValueError(f"unexpected calibration ranges: {ranges.to_dict()}")
        df["conc_in_range"] = df["conc"] / df["substrate"].map(ranges)
        df = drop_columns(df, ["conc"])

        # The replicate letter names the repeat, not a property of the measurement. `batch` goes with it: on the
        # colloidal rows it is the replicate letter under another name (the curator's decision on issue 7).
        df = drop_columns(df, ["replica", "batch"])

        # Four spectra appear twice, each filed under two batch or replicate labels in one laboratory: one
        # measurement recorded twice, not two measurements (curation notes). The copy is dropped (LEAK-19).
        bands = [column for column in df.columns if WAVENUMBER.fullmatch(str(column))]
        if len(bands) != 534:
            raise ValueError(f"expected 534 wavenumber columns, found {len(bands)}")
        # A pair that disagreed on the concentration would be a decision, not a drop (LEAK-16), so it stops here.
        spectrum = pd.util.hash_pandas_object(df[bands], index=False)
        disagreeing = df.assign(_spectrum=spectrum).groupby("_spectrum")["conc_in_range"].nunique()
        if (disagreeing > 1).any():
            raise ValueError(f"{int((disagreeing > 1).sum())} repeated spectra disagree on the concentration")
        df = df.drop_duplicates(subset=bands, keep="first").reset_index(drop=True)

        # What the split needs from `type` is kept here, keyed by the spectrum itself, because the rows reach
        # `_make_splits` in another order (the build orders them by a hash over every column). The key is the
        # deduplicated band vector, which is unique by construction; `type` itself is no input and leaves.
        self._scored_by_spectrum = dict(
            zip(pd.util.hash_pandas_object(df[bands], index=False), ~df["type"].isin(KNOWN_TO_THE_BENCH), strict=True)
        )
        if len(self._scored_by_spectrum) != len(df):
            raise ValueError("two rows share a band vector after the deduplication")
        df = drop_columns(df, ["type"])

        # The bands are named by their wavenumber alone; the prefix lets the build read the axis from the names.
        df = df.rename(columns={column: f"{PREFIX}{column}" for column in bands})
        return df

    def _make_splits(self, df: pd.DataFrame) -> Splits:
        # A held-out laboratory arrives with its own blanks and its own calibration standards, as the study's
        # design gives it, and is scored only on its blind unknowns (the curator's decision on review issue 6).
        # The laboratory folds are the protocol's own; only which of a held-out laboratory's rows are scored
        # changes. Each row is found again by its band vector, since the build has reordered the frame.
        bands = [column for column in df.columns if str(column).startswith(PREFIX)]
        keys = pd.util.hash_pandas_object(df[bands], index=False)
        if not keys.isin(self._scored_by_spectrum).all():
            raise ValueError("a row reaching `_make_splits` has no spectrum from `_clean`")
        scored_row = keys.map(self._scored_by_spectrum).to_numpy(dtype=bool)
        # The folds are drawn over the laboratories, which is the study's transfer question; the grouping key is
        # finer (the solution at a laboratory) so that a repeat of one prepared liquid cannot straddle a fold.
        base = grouped_splits(df, n_repeats=REPEATS, n_folds=FOLDS, group_on="labcode", group_labels="per_sample")
        splits: Splits = {}
        for repeat, folds in base.items():
            splits[repeat] = {}
            for fold, (fold_train, fold_test) in folds.items():
                rest, held = np.asarray(fold_train, dtype=int), np.asarray(fold_test, dtype=int)
                scored = held[scored_row[held]]
                known = held[~scored_row[held]]
                splits[repeat][fold] = (np.sort(np.concatenate([rest, known])), scored)
        return splits

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # The spectrum is declared in `special_features` and stays out of the dtypes (CLEAN-26). The substrate
        # and the laser are bench labels, not numbers to interpolate, so they are categorical; the laboratory is
        # the grouping key and never an input.
        return FeatureTypes(categorical=["labcode", "sample", "substrate", "laser"], string=[], datetime={})

    special_features = (
        Spectrum(
            name="raman_spectrum",
            prefix=PREFIX,
            unit="cm-1",
            technique="raman",
            state="raw",
            description=(
                "The surface-enhanced Raman spectrum of the solution as the participating laboratory measured "
                "it, 534 bands from 400 to 1,999 cm-1, missing where that laboratory's instrument did not "
                "cover the band."
            ),
        ),
    )
