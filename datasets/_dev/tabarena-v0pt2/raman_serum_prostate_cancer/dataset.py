"""Curated dataset definition for `raman_serum_prostate_cancer` (data-foundry v2). Evidence: README.md."""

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
    TaskSummary,
    TimeBasis,
)

PREFIX = "raman_cm-1_"
#: The paper's serum range: 724 points from 600 to 1,800 cm-1 (Bi et al. 2024, STAR Methods).
AXIS = np.linspace(600.0, 1800.0, 724)
#: The file-name prefix of each class, read from the release's counts against the paper's internal test cohort.
CLASSES = {"1": "prostate_cancer", "2": "benign_hyperplasia", "3": "control"}


class RamanSerumProstateCancer(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question="Does a man's serum SERS spectrum come from prostate cancer, benign hyperplasia or neither?",
        use_case=(
            "A urologist seeing a man with suspected prostate disease decides whether to send him for a biopsy. The "
            "study offers a serum test for that decision, which it reports against PSA (Bi et al. 2024)."
        ),
        row=(
            "One SERS spectrum of a serum sample, one of about 200 measured from it (12,201 spectra of 61 "
            "participants: 22 prostate cancer, 23 benign hyperplasia, 16 controls)."
        ),
        predicted="The diagnosis, one of three; the patients' was confirmed by transrectal prostate biopsy.",
        known="The spectrum, as intensities at 724 points from 600 to 1,800 cm-1.",
        split=(
            "Whole participants are held out, so the test data stands for a man whose serum the laboratory has "
            "never measured. The 200 spectra of one sample are measurements of one serum and stay together."
        ),
        changes=(
            "We use the participants whose spectra ship without baseline correction and drop the one that ships "
            "only corrected, and we drop the first of the 725 columns, which is not part of the spectrum."
        ),
        fit="approximate",
        fit_reason=(
            "Prostate cancer against benign hyperplasia is the decision the urologist faces, and those two groups "
            "came from the same department. The controls came from a check-up centre instead, so telling them from "
            "the patients also separates two recruitment routes, and the release is the study's test cohort only."
        ),
    )

    # Dataset
    unique_name = "raman_serum_prostate_cancer"
    domain = "medical & healthcare"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1016/j.xcrm.2024.101579",
            license=None,
            year="2024",
            bibtex=r"""
                @article{bi2024sersomes,
                  title={SERSomes for metabolic phenotyping and prostate cancer diagnosis},
                  author={Bi, Xinyuan and Wang, Jing and Xue, Bingsen and He, Chang and Liu, Fugang and Chen, Haiyang and others},
                  journal={Cell Reports Medicine},
                  volume={5},
                  number={6},
                  pages={101579},
                  year={2024},
                  doi={10.1016/j.xcrm.2024.101579}
                }
            """,
        ),
        Source(
            role="copy",
            platform="Other",
            url="https://doi.org/10.6084/m9.figshare.28107395.v1",
            license="CC BY 4.0",
            year="2024",
        ),
    )
    data_tags = ()
    split_leaf = "L-EXP.item"
    time_basis = TimeBasis(
        "Timeless",
        """
        the diagnosis is the participant's state when the serum was drawn, confirmed for the patients by transrectal
        prostate biopsy, and the row is a measurement of that one serum sample. The release carries no draw date,
        measurement date or run order: the file names hold a figshare id, the class prefix and the participant code
        only, and the acquisition settings in them are identical for every participant (638 nm, 10x objective, 5 s,
        full power), so no batch order can be recovered. The participant therefore stays the split key. Not tested:
        a recruitment wave or a measurement session shared across participants, which no column records, and which
        is the open question the controls' separate site raises.
        """,
    )
    download_description = """
        The figshare record "ComFilE for PCa" (https://doi.org/10.6084/m9.figshare.28107395.v1), 63 .pt files.
        mkdir -p local-data-warehouse/raman_serum_prostate_cancer/raw && mv *.pt local-data-warehouse/raman_serum_prostate_cancer/raw/
    """
    curation_comments = """
        We start with the 63 PyTorch tensor files of figshare 28107395, one per serum sample, named
        `<figshare id>_[<class>]<participant code>[_NoBase].pt`.

        - 61 of the 62 participants ship a `NoBase` file, the spectra before baseline correction; `1Ag125` ships
          both and we take its `NoBase` copy. `1Ag124` ships only the baseline-corrected file, so keeping it would
          put one differently prepared participant beside 61 others, and we drop it. That leaves 61 participants,
          22 prostate cancer, 23 benign hyperplasia and 16 controls, and 12,201 spectra (one sample has 201).
        - Each file is 725 columns wide and the paper's serum range is 724 points from 600 to 1,800 cm-1. The first
          column is not part of the spectrum: its spread is 572 against about 125 for its neighbours, and it
          correlates 0.004 with the second column where neighbouring channels run 0.77 to 0.99. We drop it and read
          the remaining 724 as that range, which is the axis the source states but does not ship.
        - The class is the prefix in the file name. Which prefix is which class is read from the release's counts,
          24/23/16 files, against the paper's internal test cohort, "another distinct 68 participants (24/23/21,
          PCa/BPH/control)": benign hyperplasia matches exactly, prostate cancer is one short because one
          participant ships twice, and the controls are five short. Participant codes made only of letters occur
          under `[3]` alone, which fits controls recorded at the check-up centre rather than the urology department.
        - The intensities stay as the instrument recorded them. The participant code is the group, not a feature.
    """
    # Task
    target = "diagnosis"
    problem_type = "multiclass_classification"
    metric = Metric.fallback(
        reason=(
            "The paper reports accuracy as its headline (80.8% on its internal test set) alongside ROC and AUC, "
            "with no threshold fixed and no single metric named for the task, so the fallback stands (MET-5, MET-6)."
        ),
    )
    grouping = Grouping(
        on="participant",
        labels="per_group",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a participant, whose serum sample was measured about 200 times as one SERSome; the paper
            states "All the samples were from distinct participants", so a participant is one serum and one person.
            The 200 spectra of a sample are repeat measurements of the same drop and near copies of each other. The
            use case is deciding about one man from his serum test, so each spectrum is one prediction made from
            that spectrum alone, and a whole participant is held out at a time.
        """,
    )

    special_features = (
        Spectrum(
            name="serum_sers",
            prefix=PREFIX,
            unit="cm-1",
            technique="raman",
            state="raw",
            description=(
                "The serum sample's surface-enhanced Raman spectrum as the release ships it, before baseline "
                "correction: 724 intensities from 600 to 1,800 cm-1, measured at 638 nm through a 10x objective "
                "over 5 s. The first of the release's 725 columns is dropped as not part of the spectrum."
            ),
        ),
    )

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        import torch

        by_code: dict[str, dict[str, Path]] = {}
        for path in sorted((raw_dir / "raw").glob("*.pt")):
            match = re.search(r"\[(\d)\](.+?)(_NoBase)?\.pt$", path.name)
            if match is None:
                continue
            by_code.setdefault(match.group(2), {})[match.group(1)] = path
            by_code[match.group(2)]["path" if match.group(3) else "corrected"] = path

        frames = []
        for code, found in sorted(by_code.items()):
            if "path" not in found:  # ships only baseline-corrected
                continue
            path = found["path"]
            values = torch.load(path, map_location="cpu", weights_only=True).numpy()
            frame = pd.DataFrame(values[:, 1:], columns=[f"{PREFIX}{w:.4f}" for w in AXIS])
            frame.insert(0, "participant", code)
            frame.insert(0, "diagnosis", CLASSES[re.search(r"\[(\d)\]", path.name).group(1)])
            frames.append(frame)
        return pd.concat(frames, ignore_index=True)

    def _clean(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.sample(frac=1, random_state=42).sort_values("participant", kind="stable").reset_index(drop=True)
        return df

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=["participant"])
