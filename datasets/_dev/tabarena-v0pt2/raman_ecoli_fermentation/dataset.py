"""Curated dataset definition for `raman_ecoli_fermentation` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import re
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

PREFIX = "raman_"

# A band column is named by its wavenumber alone.
WAVENUMBER = re.compile(r"\d+(?:\.\d+)?")

# A cultivation starts when the medium is fresh again. The lowest glucose a run starts at is 2.732 g/L and the
# largest rise inside a run is to 0.477, so any cut-off between them gives the same 24 blocks; 1.0 sits in the gap.
FRESH_MEDIUM = 1.0


def _cultivations(df: pd.DataFrame) -> pd.Series:
    """The cultivation of every row, read from the published order of each file (curation notes).

    The release ships its rows in acquisition order: the two spectra of a sample are adjacent, the samples are the
    hourly draws of one cultivation, and a cultivation opens at a fresh-medium glucose maximum and is drawn down to
    the analyser's floor. A sample is a run of consecutive rows sharing both reference values, and a new cultivation
    begins where a sample's glucose rises back to a fresh-medium level. The result is checked against the paper's
    own division before it is used.
    """
    key = df[["Glucose", "Acetate"]].astype(float)
    same = (key.shift() == key).all(axis=1) | (key.isna() & key.shift().isna()).all(axis=1)
    out = pd.Series(index=df.index, dtype=object)
    for group, rows in df.groupby("experiment_group", sort=False).groups.items():
        block = same.loc[rows].copy()
        block.iloc[0] = False
        sample = (~block).cumsum() - 1
        first = df.loc[rows].groupby(sample)["Glucose"].first().astype(float)
        previous = first.ffill().shift()
        fresh = (first >= FRESH_MEDIUM) & (first > previous + 1e-9)
        fresh.iloc[0] = True
        out.loc[rows] = [f"{group} {n:02d}" for n in (fresh.cumsum() - 1).reindex(sample).to_numpy()]
    counts = out.groupby(df["experiment_group"], sort=False).nunique()
    if list(counts) != [9, 7, 8]:
        raise ValueError(f"expected 9, 7 and 8 cultivations per file, found {list(counts)}")
    return out


# The paper divides the 24 cultivations into three random groups of eight (Lange et al. 2025, Sec. 2.6.4); the
# release ships 9, 7 and 8, with the test folder matching the paper's eight exactly. The folder is not the only key
# to the cultivation: the published row order is the acquisition order and recovers all 24 (curation notes).
EXPERIMENT_GROUPS = ("train", "val", "test")


class RamanEcoliFermentation(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="How much glucose is in a fed-batch E. coli culture, from an at-line Raman spectrum of its supernatant?",
        use_case=(
            "A high-throughput bioprocess facility reads each at-line sample's glucose instead of waiting for the "
            "enzymatic analyser, and writes the reading back to the database, where the feeding strategy uses it: "
            "'the predictions are written to the database to allow other models to use them for adjusting feeding "
            "strategies' (Lange et al. 2025, Sec. 2.3)."
        ),
        row="One Raman spectrum of the cell-free supernatant of one at-line sample, measured for ten seconds.",
        predicted=(
            "The sample's glucose concentration in g/L, as the Cedex Bio HT analyser measures it on the same "
            "sample. The analyser result arrives after the spectrum, which is why the spectrum is worth reading."
        ),
        known="The spectrum. Nothing else: no cultivation id, no time, no setup.",
        known_at_scoring="",
        split=(
            "A cultivation the model has not seen, run in the same facility on the same platform. For 21 of the "
            "24 it is another run of a setup the training side already holds (curation notes)."
        ),
        changes=(
            "Acetate, the second reference the analyser gives, is dropped: one target ships. The six samples the "
            "release leaves without a glucose value are dropped with it."
        ),
        fit="direct",
        fit_reason=(
            "The source's own question on the source's own samples: an at-line spectrum in, the analyser's "
            "glucose out, for the feeding decision the paper names. The gap is that most held-out runs have a "
            "near-twin in training, so the hold-out mostly tests another run of a known setup."
        ),
    )

    # Dataset
    unique_name = "raman_ecoli_fermentation"
    domain = "biology & life sciences"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1002/bit.70006",
            license="CC BY 4.0",
            year="2025",
            bibtex=r"""
                @article{lange2025raman,
                  title={A Setup for Automatic {Raman} Measurements in High-Throughput Experimentation},
                  author={Lange, Christoph and Seidel, Simon and Altmann, Jonas and Stors, Lucas and Kemmer, Annina
                          and Cai, Linda and Born, Stefan and Neubauer, Peter and Cruz Bournazou, Mariano Nicolas},
                  journal={Biotechnology and Bioengineering},
                  volume={122},
                  number={10},
                  pages={2751--2769},
                  year={2025},
                  doi={10.1002/bit.70006}
                }
            """,
        ),
        Source(
            role="copy",
            platform="HuggingFace",
            url="https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation",
            license="CC BY 4.0",
            year="2025",
            name="the fermentation spectra on the measuring instrument's own grid, which this definition reads",
        ),
    )
    data_tags = ()
    split_leaf = "L-EXP.item"
    time_basis = TimeBasis(
        "Timeless",
        """
        the glucose in a sample is a property of that sample, not of when it was drawn, and the task reads the
        current concentration from the current spectrum rather than forecasting one. No timestamp and no run id
        ship, but the published row order is the acquisition order: the two spectra of a sample are adjacent, the
        samples are the hourly draws of one cultivation, and the 24 cultivations appear as 24 blocks. That order
        runs inside each cultivation and is not a calendar, so the basis stays `Timeless`; the model meets a new
        cultivation, and whole cultivations are held out with all their samples and both replicate spectra of
        each. The split cannot test a later campaign, another facility or another instrument.
        """,
    )
    download_description = """
        The spectra are on Hugging Face from the authors, as three CSV files named after the source's three
        experiment groups.

        mkdir -p local-data-warehouse/raman_ecoli_fermentation/hf
        cd local-data-warehouse/raman_ecoli_fermentation/hf
        for f in train val test; do
          curl -L -o $f.csv \
            "https://huggingface.co/datasets/chlange/RamanSpectraEcoliFermentation/resolve/main/$f.csv"
        done
    """
    curation_comments = """
        We start with the three CSV files of the Hugging Face release: 379 at-line Raman spectra of cell-free
        supernatant from 24 E. coli fed-batch cultivations, 1,870 bands from 390.63 to 3,384.7 cm-1, with the
        Cedex Bio HT analyser's glucose and acetate. Every file is read.

        - Prediction point: an at-line sample has been drawn from a cultivation and measured on the Raman probe;
          the analyser has not reported yet. Only the spectrum is known. The answer is the glucose concentration
          in g/L.
        - Which copy is the data (PROV-8). The paper's repository (git.tu-berlin.de, `raman-kiwi-experiments`)
          holds the same validation and test samples as this release, by their reference values, but its training
          file has 2,400 rows against this release's 139, and its axis is 838 bands from 300.78 to 1,941.12 cm-1
          against 1,870 from 390.63 to 3,384.7. The difference of 2,261 rows is exactly the "2,261 extra spectra
          from eight spectrometers" the paper adds to its training set. Its axis is not coarser, which an earlier
          note claimed: 799 of its 838 positions sit exactly on the release's grid, so it is the same grid
          interpolated onto a narrower range. What sets the copies apart is the normalisation. The paper says it
          harmonised the eight spectrometers' spectra by interpolating them to one length and applying a standard
          normal variate (Sec. 2.6.4), and the repository file carries that: every row has mean 0 and standard
          deviation 1, where the release is raw integer counts. The repository file is therefore the paper's
          model-training matrix, not
          the fermentation measurement: it is harmonised across instruments and padded with a second dataset,
          which our records carry separately. This definition reads the Hugging Face release, the fermentation
          samples on the measuring instrument's own grid, and declares the repository as a copy.
        - The replicate pair. Two ten-second spectra were taken of each sample, and they share the sample's
          reference values: of the 373 rows with both references, 186 reference pairs occur exactly twice and one
          occurs once, so the reference pair identifies the sample (SPLIT-24). The replicates are not separated by
          the split, because the cultivation that holds them is coarser than the sample.
        - The group is the cultivation, recovered from the published row order (SPLIT-24; the curator's decision).
          The release ships its rows in acquisition order: the two spectra of a sample are adjacent in all 186
          pairs, the samples are the hourly draws of one cultivation, and each cultivation opens at a
          fresh-medium glucose maximum of 2.73 to 4.14 g/L and is drawn down to the analyser's floor. A new
          cultivation is therefore the first sample whose glucose rises back to a fresh-medium level, and the
          cut-off is not delicate: the lowest level a run starts at is 2.732 g/L and the largest rise inside a
          run reaches 0.477, so any threshold in that gap gives the same blocks. The result is checked against
          the source before it is used and the definition stops if it disagrees: nine, seven and eight
          cultivations in the three files, which is the division the paper states (Sec. 2.6.4, where it says
          three random groups of eight), and the test file's eight are the paper's own test cultivations.
        - What the recovery does not rest on. The segmentation is read from the reference values and the paper's
          counts, not from the spectra, and that is on purpose, since the cultivation is not visible in the
          spectrum: a clustering of the spectra reaches an adjusted Rand index of 0.039 against the 24 runs. An
          earlier note claimed a spectral seam at the boundaries (a step of 0.0053 against 0.0004 within a
          block); it does not hold. Measured on four scalings of the shipped bands, the mean step between
          consecutive rows at a boundary against within a block is 0.72x on raw counts, 0.85x normalised to a
          constant row sum, 0.65x scaled to a maximum of one and 2.09x after a standard normal variate, so the
          boundary is not a seam a spectrum shows. That is consistent with the clustering, and it is why the key
          rests on the trajectory and the paper's counts instead.
        - What the hold-out does not test. For 21 of the 24 cultivations the nearest run in another file tracks
          it hour by hour to a median of 0.044 g/L (minimum 0.008, maximum 0.284), below the error an honestly
          preprocessed model makes; 3 of the 24 have no such near-twin. So a held-out cultivation is in most
          cases another run of a setup the training side already holds, not a new process. No grouping that can
          be shipped removes this, because the link runs between replicate runs rather than within one. The
          source's own use case is a high-throughput platform reading its own at-line samples, so this is the
          application rather than a defect (SPLIT-1), but a score on this task should be read as such.
        - One target ships (CLEAN-18). Glucose is the quantity the feeding strategy acts on and is measured on
          373 of the 379 rows; acetate is dropped. Six rows have no glucose value, which is three samples with
          both of their spectra; they are dropped after the cultivation is built, so dropping them cannot move a
          block boundary.
        - The spectrum ships as the release publishes it and is declared as one (`special_features`, CLEAN-26),
          state `raw`: the card names no baseline correction, normalisation or derivative. The bands are renamed
          from the bare wavenumber to `raman_<cm-1>` so the build reads the axis from the names; no value changes.
        - The cultivation is the grouping key and never a model input. The released file leaves the inputs with
          it: it is bench provenance rather than a property of the sample, no new cultivation arrives with one,
          and the cultivation id names its file, so nothing is lost.
        - The signal across held-out cultivations is real, which is what the few-groups warning asks for.
          Holding a cultivation out costs 0.023 of R2 against a random split of the same rows (LightGBM 0.735,
          SD 0.030, against 0.758, SD 0.063), and across held-out cultivations ridge reaches 0.778, LightGBM
          0.741, a random forest 0.707 and a 5-nearest-neighbour 0.628 against a baseline of 0. A cultivation the
          model has not seen is therefore not a different problem. On the released files, the earlier key, the
          same comparison gave a gap of 0.042 and ridge 0.780.
        - What the task is worth on these splits (untuned, 30 of the 60): a selected linear model reaches MAE
          0.336 against the probe's mean-predictor dummy at 1.191, better on 100% of the splits, with no flag;
          LightGBM 0.451, a random forest 0.471 and the best single band 0.579. The bands the single-feature
          probe picks are in the C-H stretch region, 2877 to 2937 cm-1, on every split. No test row has an exact
          copy in its training side on any of the 60 splits.
        - Half the target is a floor, and it is censored, not zero-inflated. 192 of the 373 glucose values are
          exactly 0.0 (51.5%), spread evenly over the three released files (49.1%, 50.8%, 54.0%) and running
          0.22 to 0.71 per cultivation. The reason is the
          method's range, not the shape of the values: the steps above the floor are 0.0279, 0.0381, 0.0081,
          0.0360 and 0.0174 g/L, which is a tail and not a gap, so an earlier note argued this wrongly. The paper
          names the analyser's glucose kit (Cedex Bio HT, GLC3B, Sec. 2.6.1) and states no limit of
          quantification; the kit's own method sheet puts the lower limit at 0.020 g/L, and no value in the
          release falls between 0 and that. A glucose-limited fed-batch spends half its samples at the floor by
          design. The zeros are a real state of the culture, not missing data, so the rows stay; what the
          curator decides is whether the task keeps a target that is at its floor half the time (the review's
          issue on the target). Acetate, the other reference, is at 0 on 2 of the 373 rows and runs to 1.592 g/L.
        - 373 rows over 187 samples in 24 cultivations is a tiny table (TP-5); glucose runs from 0 to 4.14 g/L.
        - What the task is worth, measured on the shipped grouped folds with the representations the spectrum rule
          registers for this technique. Ridge RMSE: raw counts 0.597, a standard normal variate with a
          Savitzky-Golay first derivative 0.388, and the same restricted to the fingerprint region 390-1800 cm-1
          0.288. On the second of those a ridge reaches MAE 0.276, which is the paper's own 0.27 from a tuned
          network trained on 2,261 extra spectra from eight other instruments. A selected linear model on the raw
          bands reaches MAE 0.3202 against the median dummy's 1.0433, so the raw columns carry about 69% of the
          dummy's loss and the preprocessed ones close the rest of the gap to the source.
        - The scored unit is the spectrum, which is the source's own. The paper evaluates on "unseen spectra" and
          its test matrix holds 122 rows, one per spectrum (Sec. 2.6.4), and the deployed service sends every
          collected spectrum to the estimator and writes a prediction per spectrum (Sec. 2.3); how many spectra a
          sample gets is a setting, which the paper puts at two of ten seconds (Sec. 3.2). So the reported error
          here is comparable with the paper's. Two consequences worth knowing: averaging a sample's two
          predictions inside the test side gains 6.3% of the error, and about 58% of the best model's squared
          error is the difference between the two predictions of one sample (mean absolute difference 0.332 g/L
          against a best root mean squared error of 0.388). The twin of a row is also partly findable from the
          spectra alone, a nearest-neighbour match inside one file recovering 42 to 51% of twins against about 1%
          by chance, so this is an ensemble any entrant can build, not a leak.
        - Potential leak, kept on purpose: a participant who leaves the shipped table for the public release can
          match a held-out run to the training run whose measured trajectory is closest and read off that run's
          glucose at the same hour. Measured against an honestly preprocessed model, that reaches a mean absolute
          error of 0.0959 against 0.1442, a third better, without reading a single test label. It needs the
          cultivation and the hour, which the shipped table does not carry: its row order is shuffled, the runs
          are not recoverable from the spectra (a clustering reaches an adjusted Rand index of 0.039 against the
          24 runs) and neither is the starting medium (0.298 against a 0.375 majority). No grouping we can ship
          removes it.
        - Two detector artefacts ship as ordinary bands, because the spectrum ships as the source publishes it.
          `raman_1712.93` is a single-channel spike, 1.387 to 2.632 times its neighbours (mean 1.657) in all 373
          spectra, with 334 distinct values; `raman_3384.7`, the last position, runs 1.000 to 4.092 times its
          neighbour (mean 2.688) with 338 distinct values. Neither is constant, a copy or a fill, which are the
          cases the spectrum rule lets us drop, and both vary with the sample. Dropping them leaves the score
          unchanged.
    """

    accepted_check_warnings = {
        "groups_test_groups_few": (
            "Eight cultivations per test fold, where the check asks for twenty. Twenty-four is every cultivation "
            "the study ran, so no fold shape over this data clears the floor: three folds give eight test groups "
            "and eight folds give three. Three folds is the shape that keeps a test fold well above the row "
            "floor (116 to 134 rows against 33, where one cultivation alone holds 14 to 18) and keeps the glucose "
            "floor's share near its overall 51.5%, where it runs 0.22 to 0.71 per cultivation. The signal across "
            "held-out cultivations is real and was measured on this grouping: ridge reaches R2 0.778, LightGBM "
            "0.741, a random forest 0.707 and a 5-nearest-neighbour 0.628 against a baseline of 0, and holding a "
            "cultivation out costs 0.023 of R2 against a random split of the same rows."
        ),
        "task_target_value_dominant": (
            "The 192 zeros (51.5%) are the analyser's measuring range, not a placeholder. The paper names the "
            "glucose kit (Cedex Bio HT, GLC3B) and the kit's method sheet puts its lower limit at 0.020 g/L; no "
            "value in the release falls between 0 and that, and a glucose-limited fed-batch spends half its "
            "samples at the floor by design. The values above the floor are a tail, not a gap (0.0279, 0.0381, "
            "0.0081, 0.0360, 0.0174 g/L apart), so the floor is argued from the method, not from the shape. The "
            "rows stay because the floor is a real state of the culture and the quantity the feeding strategy "
            "acts on (curation notes)."
        ),
    }

    # Task
    target = "glucose_g_per_l"
    problem_type = "regression"
    metric = Metric.source(
        "mae",
        original="MAE",
        reference="https://doi.org/10.1002/bit.70006",
        inputs=None,
    )
    grouping = Grouping(
        on="cultivation",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is one cultivation, recovered from the published order of each released file: 24 of them,
            nine, seven and eight per file, of 7 to 10 hourly samples each. Holding one out tests a cultivation
            the model has not seen and keeps both replicate spectra of every one of its samples out with it; for
            21 of the 24 a run of the same setup stays in training, so what it mostly tests is another run rather
            than a new process. Each spectrum is predicted on its own, which is the source's own unit: the paper
            evaluates on unseen spectra and the deployed service writes one prediction per spectrum.
        """,
    )
    splits_comment = """
        Twenty repeats of three folds over the 24 cultivations, eight held out per fold, with every sample of a
        cultivation and both replicate spectra of every sample on one side. That is the count the repeat rule
        asks for at this size, and every repeat draws a different training side, which the released files could
        not do: three files, one held out per fold, gave three distinct training sides for all 60 folds.

        Why the cultivation and not the released file (the curator's decision, review issue 4). The release ships
        its rows in acquisition order and the 24 cultivations are consecutive blocks of it, nine, seven and eight
        per file, matching the division the paper states; the test file's eight are the paper's own eight test
        cultivations. A cultivation is the item this task repeats, so holding whole ones out is the split the data
        was collected for. What was given up with the files is the comparison with the paper's reported error,
        which is computed on its test cultivations held out together.

        What the hold-out does not test, under either key: for 21 of the 24 cultivations the nearest run in
        another file tracks it hour by hour to a median of 0.044 g/L, below the error an honestly preprocessed
        model makes, so a held-out cultivation is in most cases another run of a setup the training side already
        holds. The source's own use case is a high-throughput platform reading its own at-line samples, so this is
        the application rather than a defect, but a score here should be read as such.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        # Only read here (cached across edits of `_clean`). The file a sample comes from is kept as a column so
        # that `_clean` can cut each file's rows into its cultivations; it leaves the frame there.
        frames = []
        for group in EXPERIMENT_GROUPS:
            frame = pd.read_csv(raw_dir / "hf" / f"{group}.csv")
            # Build the column in one go: inserting into a 1,872-column frame fragments it.
            frames.append(pd.concat([pd.DataFrame({"experiment_group": [group] * len(frame)}), frame], axis=1))
        return pd.concat(frames, ignore_index=True)

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.copy()

        # The cultivation, recovered from the published row order before any row is dropped (curation notes,
        # the curator's decision on review issue 4). It is the grouping key and never a model input.
        df["cultivation"] = _cultivations(df)

        # The six samples the analyser left without a glucose value cannot be scored (curation notes).
        df = df[df["Glucose"].notna()].reset_index(drop=True)

        # The released file was the grouping key until the cultivation replaced it. It is bench provenance, not a
        # property of the sample, and no new cultivation arrives with one, so it leaves the inputs; the
        # cultivation id names its file, so nothing is lost.
        df = drop_columns(df, ["experiment_group"])

        # One target ships: glucose, the quantity the feeding strategy acts on (CLEAN-18).
        df = df.rename(columns={"Glucose": "glucose_g_per_l"})
        df = drop_columns(df, ["Acetate"])

        # The bands are named by their wavenumber alone; the prefix lets the build read the axis from the names.
        # Naming them positively keeps a column a caller adds from being renamed into the spectrum.
        bands = {column: f"{PREFIX}{column}" for column in df.columns if WAVENUMBER.fullmatch(str(column))}
        if len(bands) != 1870:
            raise ValueError(f"expected 1,870 wavenumber columns, found {len(bands)}")
        df = df.rename(columns=bands)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        # The spectrum is declared in `special_features` and stays out of the dtypes (CLEAN-26).
        return FeatureTypes(categorical=["cultivation"], string=[], datetime={})

    special_features = (
        Spectrum(
            name="raman_spectrum",
            prefix=PREFIX,
            unit="cm-1",
            technique="raman",
            state="raw",
            description=(
                "The at-line Raman spectrum of the sample's cell-free supernatant, ten seconds on the facility's "
                "probe, 1,870 bands from 390.63 to 3,384.7 cm-1, as the release publishes it."
            ),
        ),
    )
