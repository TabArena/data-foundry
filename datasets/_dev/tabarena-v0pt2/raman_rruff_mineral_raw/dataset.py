"""Curated dataset definition for `raman_rruff_mineral_raw` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

import zipfile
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
    TaskSummary,
    TimeBasis,
)

PREFIX = "raman_cm-1_"
GRID = np.arange(200.0, 1100.0 + 1e-9, 2.0)
MIN_SPECIMENS = 5
#: Specimen ids whose files name two different species, so the label cannot be read from the file name.
AMBIGUOUS = frozenset({"R050194", "R230009"})


class RamanRruffMineralRaw(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Which mineral species is a specimen, given one raw Raman spectrum of it?",
        use_case=(
            "A mineralogist or gemmologist has an unidentified specimen, measures its Raman spectrum, and searches "
            "the RRUFF reference library for the species. RRUFF is the library that search runs against (Lafuente, "
            "Downs, Yang and Stone 2015)."
        ),
        row=(
            "One Raman spectrum as RRUFF published it, before the project's own processing: 3,794 spectra of 608 "
            "specimens, 75 species, measured at up to four laser wavelengths and, for part of the collection, at "
            "several crystal orientations."
        ),
        predicted="The mineral species, one of 75.",
        known=(
            "The spectrum alone, as intensities on a 2 cm-1 grid from 200 to 1,100 cm-1. Nothing records the "
            "instrument, the laser or the operator."
        ),
        split=(
            "Whole specimens are held out, so the test data stands for a specimen the library has never measured. "
            "Other specimens of the same species are in training, which is what a library search relies on."
        ),
        changes=(
            "We keep the raw Raman spectra and leave out RRUFF's processed copies and its broad scans. We resample "
            "each spectrum onto one grid, because every file carries its own axis, and keep the species that have "
            "at least five specimens, counting a specimen as the physical sample RRUFF accessioned rather than as "
            "one of the names it was measured under."
        ),
        fit="direct",
        fit_reason=(
            "The spectrum is all the mineralogist has, a held-out specimen is their unknown, and the library they "
            "search is exactly this one. Species with few specimens are a small and uneven share of a test fold."
        ),
    )

    # Dataset
    unique_name = "raman_rruff_mineral_raw"
    domain = "chemistry & material science"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://rruff.info/",
            license=(
                "No licence stated. RRUFF's terms of use bar redistribution without the data owners' "
                "written permission; the archives are redistributed publicly by other benchmarks."
            ),
            year="2015",
            bibtex=r"""
                @incollection{lafuente2015power,
                  title={The power of databases: the RRUFF project},
                  author={Lafuente, Barbara and Downs, Robert T and Yang, Hexiong and Stone, Nathalie},
                  booktitle={Highlights in Mineralogical Crystallography},
                  pages={1--30},
                  year={2015},
                  publisher={De Gruyter},
                  doi={10.1515/9783110417104-003}
                }
            """,
        ),
    )
    data_tags = ()
    accepted_check_warnings = {
        "task_stratify_high_cardinality": (
            "The stratification column is the target itself, and the target has 75 species, so the check's "
            "threshold of 50 distinct values is passed by a task this wide (Andrej, 2026-12-04)."
        ),
    }
    split_leaf = "L-FAMILY.item"
    time_basis = TimeBasis(
        "Timeless",
        """
        the species is a fixed property of the specimen, settled by X-ray diffraction and chemistry before the
        spectrum is measured, and the row is that measurement. The accession number carries the year the specimen
        entered the collection, so an arrival order does exist, but it is lopsided: 375 of the 608 specimens entered
        in 2004-2006 and they hold 3,244 of the 3,794 rows, so a cut at 2007 leaves 550 rows (14%) to score and a
        cut at 2010 leaves 288 (8%). Nothing about a mineral's spectrum changes with the year its specimen was
        accessioned, so the specimen stays the split key. Not tested: a species the library does not hold, and an instrument or
        operator shared across specimens, which no column records.
        """,
    )
    download_description = """
        Browse https://rruff.info/zipped_data_files/raman/ and save the archives; the site answers automated
        requests with HTTP 403 behind a reCAPTCHA, so this step is manual.
        mkdir -p local-data-warehouse/raman_rruff_mineral_raw/raw && mv *.zip local-data-warehouse/raman_rruff_mineral_raw/raw/
    """
    curation_comments = """
        We start with the nine Raman archives of https://rruff.info/zipped_data_files/raman/ (38,630 spectrum files).

        - We keep the files whose name says `Raman` and whose `##FILETYPE` is `Raman RAW`: 14,195 of the 38,630. The
          rest are RRUFF's own processed copies of the same measurements, which would be near-duplicates of the rows
          we keep, and the broad scans of `LR-Raman.zip`, a different measurement over a wider range.
        - Every file carries its own wavenumber axis (the first point runs from -19.9 to 2,291.8 cm-1 across the
          collection). We resample each spectrum linearly onto one grid, 200 to 1,100 cm-1 in steps of 2 cm-1, and
          keep only the spectra that cover it end to end: 14,151 of 14,195. The window holds the lattice modes and
          the diagnostic stretches of carbonates, sulfates, phosphates and silicates, and 97% of the spectra reach
          across it at every laser (514: 96%, 532: 98%, 780: 99%, 785: 96%), so the cut is not laser-selective.
        - RRUFF rates each spectrum and ships the ratings as separate archives. We keep all of them: the kept rows
          are 3,463 excellent oriented, 1,792 excellent unoriented, 1,781 unrated oriented, 223 fair unoriented,
          123 unrated unoriented, 111 poor unoriented and 10 fair oriented. `ignore_unoriented.zip`, the project's
          own rejects, holds processed files only and so never reaches the raw filter.
        - We drop the specimens whose files name two species (`R050194`, `R230009`) and the files whose species is
          `unknown`, because the label cannot be read for them.
        - A specimen is the physical sample RRUFF accessioned, not the name a measurement carries. The project
          names a measurement by the accession number with an index attached, so `R050173`, `R050173-3`, `R050173-4`
          and `R050173-5` are one crystal measured unoriented and then at three orientations, and `R050016_a` to
          `R050016_d` are one specimen remeasured. We cut the name at the first `-` or `_` and treat what is left as
          the specimen. Before any threshold the 5,498 measurement names in the kept files resolve to 4,087
          specimens, and the 510 specimens measured under more than one name hold 49.4% of the spectra.
        - We keep the species with at least five specimens, which leaves 75 of 2,487 species, 608 specimens and
          3,794 spectra. A species needs several specimens for a split that holds whole specimens out. The threshold
          is a floor on specimens, not on spectra, so a species kept at five specimens can still be scored on very
          few rows in a test fold: the thinnest hold one, and 41 of the 75 hold fewer than five. Those classes are
          accepted with the threshold (Andrej, 2026-12-04): they are the source's own labels, and the declared log
          loss weighs rows, so each contributes its rows' loss. Measured on grouped folds, the classes holding fewer
          than five rows in a fold are 3.9% of its rows and carry 7.7% of its log loss. The score of one such class
          is not readable on its own.
        - The header holds `IDEAL CHEMISTRY`, `LOCALITY`, `SOURCE`, `OWNER`, `STATUS` and the cell parameters. None
          is a feature. `IDEAL CHEMISTRY` is the species written out (7.310 of the label's 7.379 bits), `LOCALITY`
          reaches 6.787 bits and the point count of the original file 3.974 bits: they identify the specimen, not
          its mineralogy.
        - The laser wavelength is not a feature either. Every species is measured at more than one wavelength, so
          the laser is not a stand-in for the label: it carries 0.115 of the label's 6.732 bits, and adding it to
          the spectrum lowered accuracy across specimens (0.704 against 0.726) rather than raising it. The spectrum
          alone is also the harder case a user faces when the acquisition settings are not recorded with the
          measurement.
        - RRUFF's terms of use bar redistribution: "Selling, distributing, publishing, circulating, or commercially
          exploiting the data in this database without the express written permission of the owners of the data is
          expressly prohibited" (http://minerals.gps.caltech.edu/RRUFF/, read 2026-12-02; rruff.info now redirects to
          rruff.net, which answers every request with HTTP 403). The project asks that users cite Lafuente et al.
          2015, which we do. The same archives are redistributed publicly as Parquet by RamanBench, whose mirror of
          this collection had 51,853 downloads on 2026-12-02.
        - The intensities stay as the instrument recorded them, counts with their fluorescence baseline, which is
          what `raw` means here; RRUFF's own baseline-corrected copies are the files we left out.
    """
    # Task
    target = "species"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "RRUFF publishes a library, not a task, and states no metric. The 75 classes are uneven, and a library "
            "search is read as a ranked list of candidates, so a probability score fits (MET-1, MET-5)."
        ),
    )
    grouping = Grouping(
        on="specimen",
        labels="per_group",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a RRUFF specimen, the physical sample the project accessioned under one number. RRUFF names
            a measurement by that number with an index attached, so `R050173`, `R050173-3`, `R050173-4` and
            `R050173-5` are one crystal measured unoriented and then at three orientations, and `R050016_a` to
            `R050016_d` are one specimen remeasured; we cut the name at the first `-` or `_` and group on what is
            left. The group's rows are every spectrum measured from that specimen: at up to four laser wavelengths
            and, for the oriented part of the collection, at several crystal orientations, so they are measurements
            of one piece of mineral and near copies of each other. The use case is identifying one unknown specimen
            from one spectrum, so each spectrum is one prediction made from that spectrum alone, and a whole
            specimen is held out at a time.
        """,
    )

    special_features = (
        Spectrum(
            name="rruff_raman",
            prefix=PREFIX,
            unit="cm-1",
            technique="raman",
            state="raw",
            description=(
                "The specimen's Raman spectrum as RRUFF published it before its own processing, resampled linearly "
                "onto a common grid of 200 to 1,100 cm-1 in steps of 2 cm-1 because each file carries its own axis. "
                "The intensities are the instrument's counts, with the fluorescence baseline the measurement has."
            ),
        ),
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        records, spectra = [], []
        for archive in sorted((raw_dir / "raw").glob("*.zip")):
            with zipfile.ZipFile(archive) as zf:
                for entry in zf.namelist():
                    if not entry.endswith(".txt"):
                        continue
                    parts = Path(entry).name[:-4].split("__")
                    if len(parts) != 8 or parts[2] != "Raman" or "RAW" not in parts[6]:
                        continue
                    row, values = self._read_spectrum(zf.read(entry).decode("utf8", "replace"))
                    if row is None:
                        continue
                    row |= {"species": parts[0], "rruff_id": parts[1], "laser": parts[3] or row["laser_header"]}
                    records.append(row)
                    spectra.append(values)
        frame = pd.DataFrame.from_records(records)
        grid = pd.DataFrame(np.vstack(spectra), columns=[f"{PREFIX}{w:g}" for w in GRID])
        return pd.concat([frame, grid], axis=1)

    @staticmethod
    def _read_spectrum(text: str) -> tuple[dict | None, np.ndarray | None]:
        """The file's wavenumbers and intensities on `GRID`, or `(None, None)` when it does not span it."""
        wavenumbers, intensities, laser = [], [], ""
        for line in text.splitlines():
            if line.startswith("##"):
                if line.startswith("##RAMAN WAVELENGTH="):
                    laser = line.partition("=")[2].strip()
                continue
            if "," not in line:
                continue
            left, _, right = line.partition(",")
            try:
                wavenumbers.append(float(left))
                intensities.append(float(right))
            except ValueError:
                continue
        if len(wavenumbers) < 2:
            return None, None
        axis = np.asarray(wavenumbers, dtype=float)
        if axis[0] > GRID[0] or axis[-1] < GRID[-1] or not np.all(np.diff(axis) > 0):
            return None, None
        return (
            {"n_points": len(axis), "laser_header": laser},
            np.interp(GRID, axis, np.asarray(intensities, dtype=float)),
        )

    def _clean(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df[df["rruff_id"].astype(str).str.match(r"^[A-Z]\d")].copy()
        df["specimen"] = df["rruff_id"].astype(str).str.split(r"[-_]", n=1, regex=True).str[0]
        df = df[(df["species"] != "unknown") & ~df["specimen"].isin(AMBIGUOUS)]
        labels = df.groupby("specimen", sort=False)["species"].nunique()
        df = df[df["specimen"].isin(labels[labels == 1].index)]
        specimens = df.drop_duplicates("specimen").groupby("species", sort=False).size()
        df = df[df["species"].isin(specimens[specimens >= MIN_SPECIMENS].index)]
        bands = [c for c in df.columns if c.startswith(PREFIX)]
        df = df.drop_duplicates(subset=["specimen", *bands])
        df = df.drop(columns=["n_points", "laser_header", "laser", "rruff_id"])
        df = df.sample(frac=1, random_state=42).sort_values("specimen", kind="stable").reset_index(drop=True)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["specimen"])
