"""Curated dataset definition for `raman_fuel_handheld` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from data_foundry.definition import (
    AbstractCuratedDataset,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    Spectrum,
    TaskSummary,
    TimeBasis,
    drop_columns,
)

HANDHELD_PREFIX = "handheld_"

# The eleven laboratory properties the release carries beside the research octane number. None is known when a
# spectrum is taken, so none is an input; the motor octane number is measured on 22 of the 179 samples and is no
# second target (CLEAN-18).
OTHER_PROPERTIES = (
    "Motor Octane Number",
    "Ethanol Content (%)",
    "Ethyl Tert-Butyl Ether (ETBE)",
    "Methyl Tert-Butyl Ether (MTBE)",
    "Density at 15°C",
    "Water Content",
    "Oxygenates Content",
    "Oxygen Content",
    "Olefins Content",
    "Aromatics Content",
    "Benzene Content",
)


class RamanFuelHandheld(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="What is a gasoline's research octane number, from its Raman spectrum?",
        use_case=(
            "An inspector or a laboratory rates a gasoline's octane from a handheld spectrometer instead of "
            "sending it to a CFR engine, which is the source's own question: \"the feasibility of fast and "
            'simple near-pump RON determination". The engine test takes hours on a dedicated single-cylinder '
            "rig; a spectrum takes seconds."
        ),
        row="One commercial gasoline sample, measured once on the handheld spectrometer.",
        predicted=(
            "Its research octane number, measured on a CFR engine by ASTM D2699. The engine number is the "
            "reference the spectrum stands in for, so it exists for the sample before the prediction is scored."
        ),
        known="The sample's Raman spectrum on the handheld instrument, 1,900 bands. Nothing else.",
        known_at_scoring="",
        split="A gasoline the instrument has not measured before.",
        changes=(
            "The eleven other laboratory properties are dropped: none is known when the spectrum is taken. The "
            "benchtop release of the same samples is a separate dataset. The one gasoline measured twice is "
            "held out with both of its rows."
        ),
        fit="direct",
        fit_reason=(
            "The source's own question, on the source's own samples and on the instrument it asks about: a "
            "handheld Raman spectrum in, the engine octane number out. The gap is the sample set, 130 refinery "
            "samples spanning RON 95 to 102.2 with the rest from filling stations, narrower than the fuels an "
            "inspector meets."
        ),
    )

    # Dataset
    unique_name = "raman_fuel_handheld"
    domain = "chemistry & material science"
    sources = (
        Source(
            role="publication",
            platform="HuggingFace",
            url="https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld",
            license="CC BY 4.0",
            year="2025",
            name="the handheld spectra",
            files=["handheld/*.parquet"],
            bibtex=r"""
                @article{voigt2019fuel,
                  title={Using fieldable spectrometers and chemometric methods to determine {RON} of gasoline from
                         petrol stations: A comparison of low-field {1H} {NMR} at 80 {MHz}, handheld {RAMAN} and
                         benchtop {NIR}},
                  author={Voigt, Melanie and Legner, Robin and Haefner, Simon and Friesen, Anatoli and Wirtz,
                          Alexander and Jaeger, Martin},
                  journal={Fuel},
                  volume={236},
                  pages={829--835},
                  year={2019},
                  doi={10.1016/j.fuel.2018.09.006}
                }
                @article{legner2019fuel,
                  title={Using Compact Proton Nuclear Magnetic Resonance at 80 {MHz} and Vibrational Spectroscopies
                         and Data Fusion for Research Octane Number and Gasoline Additive Determination},
                  author={Legner, Robin and Voigt, Melanie and Wirtz, Alexander and Friesen, Anatoli and Haefner,
                          Simon and Jaeger, Martin},
                  journal={Energy \& Fuels},
                  volume={34},
                  number={1},
                  pages={103--110},
                  year={2019},
                  doi={10.1021/acs.energyfuels.9b02944}
                }
            """,
        ),
    )
    data_tags = ()
    split_leaf = "L-EXP.item"
    time_basis = TimeBasis(
        "Timeless",
        """
        a closed set of commercial gasolines measured once by one laboratory: the octane number is a property of
        the fuel, not of when it was measured, and no row carries a date. The model meets a new gasoline of the
        kind the data holds, and one sample was measured twice, so whole samples are held out with both of their
        measurements. The split cannot test another spectrometer, another laboratory or a fuel outside the
        source's range.
        """,
    )
    download_description = """
        The release is on Hugging Face as three parquet files, by the authors of the two studies.

        mkdir -p local-data-warehouse/raman_fuel_handheld/handheld
        cd local-data-warehouse/raman_fuel_handheld
        for f in train val test; do
          curl -L -o handheld/$f.parquet \
            "https://huggingface.co/datasets/HTW-KI-Werkstatt/FuelRamanSpectraHandheld/resolve/main/$f.parquet"
        done
    """
    curation_comments = """
        We start with the three parquet files of the Hugging Face release: 179 commercial gasolines measured on a
        handheld instrument (1,901 bands, 400 to 2,300 cm-1, 785 nm), each with twelve laboratory properties.
        Every file is read.

        - Prediction point: a gasoline sample has been measured on the handheld spectrometer and its octane
          number is not known. Only its spectrum is known. The answer is one number, the research octane number
          the CFR engine would give.
        - One instrument, which is the one the use case names (the curator's decision on review issue 4). The
          same 179 samples were also measured on a benchtop FT-Raman spectrometer and released separately; that
          release is its own dataset, as the benchmark these releases come from keeps them, and not a second
          block of columns here. The earlier definition carried both, which described a laboratory holding two
          instruments rather than the fieldable device the source's own question is about ("the feasibility of
          fast and simple near-pump RON determination"). Measured, the benchtop was the stronger of the two
          wherever the spectra are preprocessed (PLS on a standard normal variate: 0.660 against 1.027; an honest
          stack: 0.529 against 0.906) and the weaker untuned on raw bands (a random forest 1.045 against 0.934),
          but which instrument the benchmark carries is a question about the actor and not about the score.
        - The release ships the samples in the authors' train, validation and test folders; those folders are not
          a split of ours, and the reason is in `splits_comment`: the design they come from differs from the leaf
          this task reaches, so the leaf decides, and measured, their test side is easier than a random one of
          the same size.
        - One sample was measured twice (SPLIT-24). Rows 42 and 96 of the concatenated frame agree on all twelve
          properties, including the research octane number 102.2, the motor octane number 89.2, the density 752.9
          and the benzene content 0.12. That is what identifies them: the only pair of 15,931 agreeing on every
          one of the twelve, the motor octane number among them, which is measured on just 22 of the 179 samples.
          The spectra do not settle it on their own, and on this instrument they argue against it: 32 distinct
          pairs are closer on the handheld axis than the known repeat, because the handheld's single-measurement
          noise is a third of its between-sample spread. On the benchtop axis the pair is the closest of all
          15,931 (0.125 against a median of 6.55), though only 1.26 times closer than the next pair. They stay
          as two rows, as the source published them, and `sample` holds them together so no split puts one in
          training and the other in test (LEAK-19 drops exact copies; these are not exact).
        - The eleven other properties are dropped. None of them is known when the spectrum is taken: each is a
          laboratory measurement of the same sample, so each would stand in for the engine test the task replaces.
          The motor octane number is measured on 22 of the 179 samples and the other ten on 164, too few to ship
          as a second target (CLEAN-18); the research octane number is measured on all 179.
        - The spectrum ships as the release publishes it and is declared as one (`special_features`, CLEAN-26),
          state `processed`, which the card does not say and the values do: 16.34% of its cells (55,589 of
          340,279) read exactly 100.0, every row's 10th percentile is exactly 100.0, 169 of the 179 rows have
          their minimum exactly 100.0 and only 45 cells of the block fall below it, which is a flat baseline with
          a clip, and every value times three lands on a 0.01 grid, so each row is a three-acquisition mean
          quantised to 0.05. The state is not cosmetic: it governs which published preprocessing candidates the
          benchmark runs, and an already-baselined spectrum must not enter the raw pool. The bands are renamed
          from the bare wavenumber to `handheld_<cm-1>` so the build reads the axis from the names; no value
          changes.
        - What the task is worth on this instrument, untuned, on the 60 shipped splits: a random forest reaches
          RMSE 0.911 against the mean predictor's 2.478, on 100% of the splits, LightGBM 1.015, a linear model
          1.464 and the best single band 1.437. The probe raises no flag. The families separate by 0.449 (paired
          standard error 0.039), where the earlier definition, which carried both instruments, had them 0.008
          apart with a `no_spread` flag; a review issue was written about that spread and it does not arise here.
        - A claim worth restoring. The first review said "most of the octane signal sits in a few bands around
          1,050 to 1,070 cm-1" and that a single band reaches r2 0.645, and the review panel refuted both. It
          refuted them on the benchtop axis, where the best band is 522.55 cm-1 at 0.612. On this instrument the
          original claim holds: the single-feature probe reaches r2 0.650, and the bands it picks are 868 to 883
          and 1,052 to 1,070 cm-1 on every one of the 30 probed splits.
        - No test row has an exact copy in its training side on any of the 60 splits. A nearest-neighbour lookup
          reaches R2 0.986 on the closest tenth of the test rows and 0.432 over all, which is the look-alike
          structure `splits_comment` describes rather than a copy.
        - The sample column is the grouping key and never a model input: the container's feature list drops the
          group column, so the documented way of fitting this task never sees it. The ids are numbered by first
          appearance (`sort=False`). Sorted, which is what the grouping does by default, they carried the target:
          the key is the twelve properties and its first column is the research octane number, so the id was that
          number's rank, with a Spearman correlation of 0.9995 and not one exception over the 179 rows. A method
          that read the column could interpolate the training labels against it and reach RMSE 0.178 against an
          honest 0.529, better on 60 of 60 splits. Numbered by first appearance the correlation is 0.0393 and
          about half the steps run the wrong way (86 of 178), which is what an id that means nothing looks like.
          The change moved every fold, since the build orders rows by a hash over every column (the curator's
          decision on review issue 3).
        - One handheld band is dropped: `702.0` is the one band where all 179 rows sit exactly on the block's
          100.0 baseline, where 701 and 703 to 705 do so for 176 to 178 rows. It is a constant band, which the
          spectrum rule lets us drop, and not a fill: a fill at an inner position would keep the column and set
          its values missing. Dropping it leaves the other 1,900 bands whole. It is the only constant band in
          either spectrum.
        - The group probe finds no structure to the grouping, which is expected and not a reason to drop it: 178
          of the 179 rows are a group of their own, so there is nothing for the probe to see. The one group of two
          is what the key exists for.
        - 179 samples is a tiny table (TP-9), and the octane numbers span 89.4 to 104.8 with a mean of 97.8.
        - A companion task on the same rows, named and not shipped: the ethanol content, measured on 164 of the
          179 samples. It is the property a field instrument is asked for after the octane number, and the benchmark
          this dataset comes from scores all twelve properties as twelve tasks. A later round can take it; here it
          is a laboratory measurement of the sample, so it is neither a second target nor an input (CLEAN-18).
    """

    # Task
    target = "research_octane_number"
    problem_type = "regression"
    metric = Metric.fallback(
        reason=(
            "Voigt et al. 2019 report two criteria for the same models and name neither as the one that decides: "
            '"The goodness of the method is expressed both in terms of computational residual mean squared errors '
            'and the common experimental reproducibility and repeatability limits", with "40-50% of the samples '
            'are predicted within 0.2 and 80-90% with 0.7 RON" (abstract). The share within the ASTM D2699 '
            "limits would be a metric of our own with a threshold the source does not fix as its criterion "
            "(MET-6, MET-7), and Legner et al. 2019 scores a data-fusion model, not this one. The Hugging Face "
            "cards name no metric; the benchmark the release was found through scores its regression tasks with "
            "the root mean squared error, which agrees but is not the source. So the regression fallback, which "
            "is also the paper's own computational "
            "criterion (MET-5)."
        )
    )
    grouping = Grouping(
        on="sample",
        labels="per_group",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one gasoline sample. 178 of the 179 rows are a group of their own; the two measurements
            of the sample at research octane number 102.2 (rows 42 and 96) form the one group of two, so a split
            cannot train on one of them and test the other. Each spectrum is predicted on its own, from itself and
            the training rows, as a laboratory rates one sample at a time.
        """,
    )

    splits_comment = """
        Twenty repeats of three folds over the 178 sample groups, the leaf's own shape for a repeated experiment:
        the one sample measured twice is held out with both of its rows, and every other group is one gasoline.

        Why not the releases' folders: the benchmark they come from prescribes a group-aware 80/20 train and test
        split over three seeds, and the three folders are one such draw (143 and 36, the 143 split again into 107
        and 36). That design differs from the leaf this task reaches, so the leaf decides. It is also the easier
        test side: trained on the folders' train and validation rows and scored on their test rows, a random
        forest reaches RMSE 0.421 and a ridge 0.623, against 0.845 and 1.011 over twenty random draws of the same
        size. The reason is structural - all 15 samples without the additive panel sit in train and validation,
        and they hold both octane extremes (89.4 and 104.8), so the folders' test side spans only 95.1 to 102.2,
        which a random draw would give with probability 0.029.

        Potential leak, kept on purpose (LEAK-42, verdict natural): commercial gasolines of one grade resemble
        each other, so a test row often has a close relative in training. Its three tests: the link is real but
        between distinct samples of one grade, which differ in water content (135 against 110 mg/kg), density and
        aromatics, all resolvable by the reference methods; the octane agreement that follows is what sharing a
        refinery grade predicts; and there is no order. The random split therefore stays, and the share is stated
        instead. Of the test rows, 6.2% lie within 1.5 times the true repeat pair's distance and score RMSE 0.372,
        9.1% at 1.5 to 2 times score 0.391, 15.3% at 2 to 3 times score 0.483, 32.3% at 3 to 5 times score 0.628
        and the 37.1% beyond 5 times score 1.385; a nearest-neighbour lookup reaches R2 0.986 on the closest tenth
        and 0.680 over all. Holding near-identical clusters out whole would cost little - a random forest 0.909 to
        0.930 at twice the repeat distance and 0.924 at three times - but a similarity threshold is not a group
        key, so it is a measurement and not a design.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # Only read here (cached across edits of `_clean`). The release's three files are concatenated in the
        # authors' order; the benchtop release of the same samples is a separate dataset (the curator's decision
        # on review issue 4).
        parts = [pd.read_parquet(raw_dir / "handheld" / f"{part}.parquet") for part in ("train", "val", "test")]
        handheld = pd.concat(parts, ignore_index=True)
        properties = [column for column in handheld.columns if any(character.isalpha() for character in column)]
        bands = [column for column in handheld.columns if column not in properties]
        return pd.concat(
            [handheld[properties], handheld[bands].add_prefix(HANDHELD_PREFIX)],
            axis=1,
        )

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()
        properties = ["Research Octane Number", *OTHER_PROPERTIES]

        # The repeated sample: rows that agree on every one of the twelve properties are one gasoline measured
        # twice, and share a group (SPLIT-24, curation notes). Everything else is its own group. `sort=False`
        # numbers the groups by first appearance; sorted, the key's first column is the target and the id became
        # the octane number's rank (the curator's decision on review issue 3).
        df["sample"] = df.groupby(properties, dropna=False, sort=False).ngroup()

        # The research octane number is the only property measured on all 179 samples; the other eleven are
        # laboratory measurements of the same sample and are no model inputs.
        df = df.rename(columns={"Research Octane Number": "research_octane_number"})
        df = drop_columns(df, list(OTHER_PROPERTIES))

        # One handheld band reads exactly 100.0 on all 179 samples while its neighbours average 100.1 to 101.4
        # and the axis as a whole runs from 33.7 to 35,322: a constant that carries nothing. The band is dropped
        # for every row and the recorded axis keeps the positions that remain (CLEAN-26).
        df = drop_columns(df, [f"{HANDHELD_PREFIX}702.0"])
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # The spectra are declared in `special_features` and stay out of the dtypes (CLEAN-26); the target and the
        # grouping key are numeric.
        return FeatureTypes(categorical=[], string=[], datetime={})

    special_features = (
        Spectrum(
            name="handheld_spectrum",
            prefix=HANDHELD_PREFIX,
            unit="cm-1",
            technique="raman",
            state="processed",
            description=(
                "The gasoline's Raman spectrum on the handheld instrument at 785 nm, 1,900 of the release's "
                "1,901 bands from 400 to 2,300 cm-1. The release publishes it baselined and clipped to a flat "
                "100.0 floor, as a mean of three acquisitions quantised to 0.05 (curation notes), which is why "
                "it is declared processed and not raw."
            ),
        ),
    )
