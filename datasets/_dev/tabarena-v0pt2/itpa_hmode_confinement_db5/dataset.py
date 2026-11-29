"""Curated dataset definition for `itpa_hmode_confinement_db5` (data-foundry v2). Evidence: README.md."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from data_foundry.v2 import (
    AbstractCuratedDataset,
    FeatureTypes,
    Grouping,
    Metric,
    Source,
    TaskSummary,
    TimeBasis,
)

# Spherical tokamaks: left out, as in the source's analyses ("Spherical tokamaks are excluded owing to their distinct
# transport physics", Hall et al. 2026).
SPHERICAL_TOKAMAKS = ("NSTX", "MAST", "START")

# The columns that ship as features: the engineering and operating parameters a design team sets for a planned
# device or scenario (codebook DB4v5_variables.pdf, numbers in brackets). Everything else is dropped (see the
# curation comments): stored energies, confinement times, enhancement factors, betas, temperatures, profile
# densities, radiated power and other quantities measured in the discharge, identifiers and selection flags.
NUMERIC_FEATURES = (
    # magnetics and plasma current (57-59, 61, 63)
    "IP",
    "BT",
    "Q95",
    "IGRADB",
    "IEML",
    # density and fuelling (75, 33-35)
    "NEL",
    "FUELRATE",
    "XGASZ",
    "XGASA",
    # plasma composition (25-31)
    "MEFF",
    "PGASA",
    "PGASZ",
    "BGASA",
    "BGASZ",
    "BGASA2",
    "BGASZ2",
    # geometry (37, 39-50)
    "RGEO",
    "AMIN",
    "KAPPA",
    "KAPPAA",
    "KAREA",
    "DELTA",
    "DELTAU",
    "DELTAL",
    "INDENT",
    "AREA",
    "VOL",
    "SURFFORM",
    "SEPLIM",
    "XPLIM",
    # heating (84-102, 156)
    "POHM",
    "ENBI",
    "PINJ",
    "PINJ2",
    "COCTR",
    "PNBI",
    "PFLOSS",
    "ECHFREQ",
    "PECRHC",
    "PECRH",
    "ICFREQ",
    "PICRHC",
    "PICRH",
    "TORQ",
    # the planned loss power, built in `_clean`: POHM + PNBI + PICRH + PECRH - PFLOSS (the codebook's PLTH without
    # its dW/dt term, which is measured in the discharge)
    "P_loss_planned",
)
CATEGORICAL_FEATURES = (
    "AUXHEAT",
    "PELLET",
    "CONFIG",
    "WALMAT",
    "DIVMAT",
    "LIMMAT",
    "EVAP",
    "PREMAG",
    "ECHMODE",
    "ECHLOC",
    "ICSCHEME",
    "ICANTEN",
)


class ItpaHmodeConfinementDb5(AbstractCuratedDataset):
    task_summary = TaskSummary(
        question=(
            "What thermal energy confinement time will an ELMy H-mode plasma reach in a tokamak whose discharges "
            "the model has never seen, given the machine's size, shape, field, current, density, fuel and heating?"
        ),
        use_case=(
            "A design team projects the confinement time of a planned tokamak or scenario (ITER, SPARC) from its "
            "engineering parameters, before it is built or run, as the ITPA scaling laws are used."
        ),
        row=(
            "One steady time slice of one ELMy H-mode discharge of one of 13 conventional tokamaks (1982 to 2017), "
            "from the standard set of the ITPA global H-mode confinement database DB5.2.3."
        ),
        predicted="The natural log of the thermal energy confinement time in seconds.",
        known=(
            "The machine's size and plasma shape, the toroidal field and plasma current, the line-averaged density, "
            "the fuel and beam gases, the heating powers and the planned loss power (heating minus fast-ion losses), "
            "wall, divertor and limiter materials and wall conditioning. Coefficients of scaling laws fitted on this "
            "database (IPB98(y,2), ITPA20) are outside information: they were fitted on the held-out devices too."
        ),
        split=(
            "Whole tokamaks are held out with all their discharges, so the test data stands for a machine the model "
            "has never seen; JET alone is 44% of the rows."
        ),
        changes=(
            "We keep only the engineering and operating parameters as features, drop every quantity measured in the "
            "discharge (stored energies, betas, temperatures, radiation, the ELM regime), replace the measured loss "
            "power by the planned one, log the target and use the magnitudes of current and field."
        ),
        fit="approximate",
        fit_reason=(
            "A held-out tokamak is the field's question, but a planned machine (ITER) lies outside the range of all "
            "13 devices, and 13 uneven groups give few, noisy test folds."
        ),
    )

    # Dataset
    unique_name = "itpa_hmode_confinement_db5"
    domain = "physics & astronomy"
    sources = (
        Source(
            role="publication",
            platform="Other",
            url="https://doi.org/10.1088/1741-4326/abdb91",
            license="CC BY 4.0",  # the data release (DOI 10.11578/1814950) states CC BY 4.0
            year="2021",
            bibtex="""
                @article{verdoolaege2021updated,
                  title = {The updated {ITPA} global {H}-mode confinement database: description and analysis},
                  author = {Verdoolaege, G. and Kaye, S. M. and Angioni, C. and Kardaun, O. J. W. F. and Maslov, M. and Romanelli, M. and Ryter, F. and Thomsen, K. and others},
                  journal = {Nuclear Fusion},
                  volume = {61},
                  number = {7},
                  pages = {076006},
                  year = {2021},
                  doi = {10.1088/1741-4326/abdb91}
                }
            """,
        ),
        Source(
            role="copy",
            platform="Other",
            url="https://doi.org/10.11578/1814950",
            license="CC BY 4.0",
            year="2021",
            name="Princeton Data Commons (PPPL), HDB5V2.3.xlsx with the variable definitions",
            files=("HDB5V2.3.xlsx",),
        ),
    )
    download_description = """
        The three files of the PPPL release on Princeton Data Commons (DOI 10.11578/1814950, CC BY 4.0), served by its Globus HTTPS endpoint (file list: https://datacommons.princeton.edu/discovery/catalog/doi-10-11578-1814950/file-list).
        mkdir -p local-data-warehouse/itpa_hmode_confinement_db5 && cd local-data-warehouse/itpa_hmode_confinement_db5
        for f in HDB5V2.3.xlsx HDB5v2.3_variable_definitions.doc DB4v5_variables.pdf; do curl -sSLO "https://g-ef94ef.f0ad1.36fe.data.globus.org/10.11578/1814950/231/$f"; done
    """
    curation_comments = """
        We start with HDB5V2.3.xlsx (sheet DB5V2.3, 14,153 rows x 192 columns) of the PPPL release of the ITPA global H-mode confinement database DB5.2.3 (Verdoolaege et al. 2021).
        - Prediction point: the design of a planned tokamak or scenario, when its engineering parameters (size, shape, field, current, density, fuel, heating and planned loss power, wall materials) are fixed and nothing has been measured in it. The scaling laws IPB98(y,2) and ITPA20 regress the thermal confinement time on such parameters and are used to project ITER and SPARC (Hall et al. 2026, EPS proceedings: "important tools for quantifying, comparing and predicting confinement performance").
        - Files: HDB5V2.3.xlsx is read; HDB5v2.3_variable_definitions.doc (the short variable list of DB5v2.3) and DB4v5_variables.pdf (the full codebook, with each device's formula for every derived quantity) are documentation only.
        - Rows: the DB5 standard set (`SELDB5 = 1`, 7,568 rows), without the spherical tokamaks NSTX, MAST and START (281 rows; the source's analyses exclude them for their "distinct transport physics"), restricted to ELMy H-mode phases (`PHASE` other than `H`, the ELM-free H-mode; 1,259 rows dropped, which removes T-10 and TUMAN-3M), and without the 14 rows whose `TAUTH` is missing: 6,014 rows of 13 tokamaks. ITPA20 is the scaling "for ELMy H-mode plasmas", and Hall et al. restrict the standard sets to ELMy H-mode. Anomaly: Hall et al. count 5,919 entries in 15 devices for their Std5; no combination of the release's flags we tried gives that count (ELMy without Ohmic-only heating gives 5,957 in 12), so the source's exact selection is not reproduced.
        - Target: `log_tau_th`, the natural log of `TAUTH`, the estimated thermal energy confinement time in seconds (codebook 138: `TAUTH = WTH / PLTH`, the thermal stored energy over the thermal loss power; the ratio holds to 1% on 91% of the rows; the rest are a quarter of ASDEX Upgrade's rows and two of JT-60U's, where the release's `TAUTH` departs from it). Anomaly: the 523 ASDEX Upgrade rows lie in the campaigns of 1998-99 and 2017 (median ratio 1.08, 0.67 to 1.48); a log-linear fit on ASDEX Upgrade's consistent rows predicts them with a bias of +0.078 against the released value and -0.014 against WTH/PLTH, so the released value there follows a rule the codebook does not give. The released value ships. The scaling laws are fit on the log, and their residual error is quoted on it.
        - Dropped as the target's parts or quantities that carry the stored energy: every stored energy (`WDIA`, `WMHD`, `WKIN`, `WEKIN`, `WIKIN`, `WTOT`, `WTH`, the fast-ion energies `WFPER`, `WFPAR`, `WFFORM`, `WFANI`, `WFICRH`, `WFICRHP`, `WFICFORM`, `WFANIIC`, `ICFORM`), every confinement time (`TAUDIA`, `TAUMHD`, `TAUTH1`, `TAUTH2`, `TAUTOT`) and their corrections (`TAUC92`, `TAUC93`), every enhancement factor (`H89`, `HITER96L`, `H93`, `HITER92Y`, `HEPS97`, `HIPB98Y*`), every beta (`BEILI2`, `BEIMHD`, `BEPMHD`, `BETMHD`, `BEPDIA`, `BMHDMDIA`: the stored energy over the field energy), the stored-energy derivatives (`DWDIA`, `DWDIAPAR`, `DWMHD`, `DWHC`), the thermal loss power `PLTH` (the target's denominator, which carries the realised dW/dt: `PLTH` plus the codebook's dW/dt term equals the planned power to 0.4% on every device), the uncorrected loss power `PL` (`PLTH` + `PFLOSS` on 91% of rows), and the magnetic-axis radius `RMAG` (its Shafranov shift grows with beta).
        - Dropped as outcomes of the discharge a design does not know: temperatures (`TEV`, `TE0`, `TE0TSC`, `TIV`, `TI0`, `TICX0`), profile and edge densities (`NEV`, `NE0`, `NE0TSC`, `NESEP`, `NESOL`, `DNELDT`, `NELFORM`), radiated power `PRAD`, effective charge (`ZEFF`, `ZEFFNEO`), loop voltage `VSURF` and what is computed from it (`TAUCR`), alpha power `PALPHA`, D-alpha emission (`DALFMP`, `DALFDV`), ELM type and statistics (`ELMTYPE`, `ELMFREQ`, `ELMMAX`, `ELMDUR`, `ELMINT`), the internal transport barrier flags (`ITB`, `ITBTYPE`), `PHASE` and `HYBRID` (the ELM regime and the improved-H label as observed, like `ELMTYPE`; `PHASE` still selects the rows), rotation (`VTOR0` and the empty rotation columns), the transition times (`OLTIME`, `LHTIME`) and the derived inversion radius `RHOINV`.
        - Dropped as identifiers, provenance or selection flags: `TOK_ID` (the device is the group column), `DIVNAME` (a device's own name for its divertor era), `LCUPDATE`, `DATE`, `SHOT`, `TIME`, `TIME_ID`, `T1`, `T2`, `TPI` (ASDEX only), `ISEQ` (a device's scan label), the beam source codes `BSOURCE`, `BSOURCE2`, the TRANSP torques `TORQBM`, `TORQIN` and `SPIN` (mostly missing), and every standard-set flag (`STANDARD`, `SELDB*`, `IAEA92`, `DB2P5`, `DB2P8`, `DB3IS`, `DB3V5`, `IAE2000N`, `IAE2000X`, `HMWS2003`, `IAE2004S`, `IAE2004I`, `DB3DONLY`, `HMWS2005`, `OJK2006`, `STDDB4V5`, `AAREA`, `STD3`); the empty columns (`FBS`, `RHOQ2`, `WROT`, the main-species rotation, `PMAIN`, `PDIV`, `GP_MAIN`, `GP_DIV`) go with them.
        - Kept as the design's parameters: current, field, `Q95` (a design specification; neither IPB98(y,2) nor ITPA20 uses it) and the drift direction; line-averaged density and fuelling; fuel and beam gases; size and shape; the heating powers, beam energy, co-injected fraction and torque; configuration, wall, divertor and limiter materials, wall conditioning (`EVAP`), pellets and gas puffing, the heating schemes.
        - Added: `P_loss_planned`, the planned loss power `POHM + PNBI + PICRH + PECRH - PFLOSS` (a missing part counts as 0; none is missing or non-positive in the shipped rows), the scaling laws' power without the dW/dt measured in the discharge. Gain of the realised `PLTH` (RMSE of ln tau, 9 shipped splits): least squares on the eight scaling logs 0.309 with `PLTH`, 0.350 with the planned power, 0.414 with no power; LightGBM on the other shipped features with each 0.538, 0.539 and 0.526 (mean of 3 seeds, seed sd about 0.013). The gain is the old ASDEX's dW/dt (|dW/dt| / `PLTH` median 13% there, under 1% on JET and ASDEX Upgrade).
        - Potential leak, kept on purpose: `Q95` comes from the equilibrium fit; on ASDEX the codebook multiplies it by (1 + 0.5 `BEILI2`^2), and within a device log(`Q95` / the cylindrical q from `IP`, `BT`, `AMIN`, `RGEO`, `KAPPA`) correlates 0.49 with `BEILI2`, the dropped beta. Across devices it gives nothing (measured with `PLTH` and `PHASE` still in): least squares on the eight scaling logs 0.309 without it, 0.435 with it; LightGBM 0.549 with it, 0.547 without.
        - `PHASE` with the scaling logs (and `PLTH`) lowered the least-squares RMSE from 0.309 to 0.274 (LightGBM 0.549 with it, 0.550 without); it is dropped as an outcome, the regime the rows are restricted to is the design's.
        - `IP` and `BT` ship as magnitudes: their signs are each device's orientation convention (the codebook: "CMOD: Normally negative IP values", "AUG: Normally negative BT values"), not physics; `IGRADB` keeps the drift direction relative to the X-point.
        - `FUELRATE` holds blanks for missing values in the release; they are read as missing. `NEL` is stored as integers in m^-3.
        - Sentinels for missing values are read as missing: `INDENT` = -9,999,999 and `XPLIM` = -9.999e-09 (the same 825 JET rows), `ENBI` = -9.999e-09 (35 ASDEX Upgrade rows), `FUELRATE` = -9.999e-09 (3 ASDEX Upgrade rows).
        - Note: the held-out devices ask for extrapolation in size, which tree models do not do. On the 9 shipped splits (RMSE of ln tau, lower is better, untuned): the training mean 1.08, LightGBM on all features 0.54, ordinary least squares on the logs of the eight IPB98(y,2) inputs (current, field, density, planned loss power, major radius, elongation, inverse aspect ratio, mass) 0.35. With JET in the test fold (3 of 9 splits) LightGBM scores 0.61 to 1.14, the least-squares fit 0.23 to 0.26. Random rows instead of devices: LightGBM 0.11.
        - Note: the published IPB98(y,2) and ITPA20 formulas score 0.30 and 0.30 with the planned loss power (0.26 and 0.27 with the release's `PLTH`), but they are no reference rule for this task: IPB98(y,2) was fitted on 1,325 of the shipped rows (11 of the 13 devices), ITPA20 on DB5.2.3 itself. The same least-squares fit on all rows, test devices included, scores 0.220 against 0.326 fitted per split, so the formulas win by having seen the test devices.
    """
    split_leaf = "L-PLACE.groups"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the use case is a tokamak the data does not contain, so the split holds out whole devices (13) with all
        their discharges; each row is a steady time slice whose engineering parameters were set before the shot.
        Not tested: a later period on the same machines, and extrapolation in size beyond JET to ITER.
        """,
    )

    # Task
    target = "log_tau_th"
    problem_type = "regression"
    metric = Metric.source(
        "rmse",
        original="RMSE of the log-linear scaling fit on the log of the thermal confinement time, in-sample, on subsets of Std5",
        reference="https://indico.ukaea.uk/event/449/contributions/1660/attachments/578/978/EPS_proceedings_2026.pdf",
        definition="sqrt(mean((ln tau_true - ln tau_pred)^2)) on the shipped log target",
    )
    grouping = Grouping(
        on="device",
        labels="per_sample",
        prediction_unit="row",
        context="none",
        definition="""
            One group is a tokamak (the database's `TOK`): 13 conventional devices from COMPASS-D (major radius 0.56 m) to JET (2.9 m) and JT-60U (3.3 m). The database exists to predict machines not yet built: the ITPA20 scaling fit on DB5.2.3 "for a representative ITER baseline scenario predicts tau_E = 3.07 +- 0.46 s", and Hall et al. 2026 give "updated tau_E projections for ITER and SPARC". A device held out with all its discharges is the closest test of that use the data offers; each row is one prediction from its own engineering parameters.
        """,
    )

    # Splits
    splits_comment = """
        Grouped splits on the tokamak: all discharges of a device stay on one side, so every test fold holds machines the model has not seen. The 13 devices are very uneven (JET 2,652 rows, ASDEX Upgrade 2,133, then 431 and fewer down to TFTR's 2), so the three folds differ widely in size. The database release (DB2, DB3/4, DB5) was weighed as a temporal key and not taken: the use case is a new machine, not a later campaign on the same ones.
    """

    def _load_raw(self, raw_dir: Path) -> pd.DataFrame:
        return pd.read_excel(raw_dir / "HDB5V2.3.xlsx", sheet_name="DB5V2.3")

    def _clean(self, raw: pd.DataFrame) -> pd.DataFrame:
        df = raw.rename(columns={"TAUTOT]": "TAUTOT"})
        # rows: the DB5 standard set, conventional tokamaks, ELMy H-mode phases, a confinement time present
        keep = (df["SELDB5"] == 1) & ~df["TOK"].isin(SPHERICAL_TOKAMAKS) & (df["PHASE"] != "H") & df["TAUTH"].notna()
        df = df.loc[keep].copy()
        # the target: the log of the thermal energy confinement time in seconds
        df["log_tau_th"] = np.log(df["TAUTH"].astype(float))
        df["device"] = df["TOK"].astype(str)
        # numbers stored as text with blanks for missing values
        for col in ("FUELRATE", "NEL"):
            df[col] = pd.to_numeric(df[col].astype("string").str.strip().replace("", pd.NA), errors="coerce")
        # sentinels for missing values: -9,999,999 and -9.999e-09
        df["INDENT"] = df["INDENT"].astype(float).mask(df["INDENT"] == -9_999_999)
        for col in ("XPLIM", "ENBI", "FUELRATE"):
            values = df[col].astype(float)
            df[col] = values.mask(np.isclose(values, -9.999e-09, rtol=1e-3, atol=0.0))
        # the planned loss power: the heating powers minus the fast-ion losses, without the dW/dt term of PLTH
        heating = df[["POHM", "PNBI", "PICRH", "PECRH"]].astype(float).fillna(0.0).sum(axis=1)
        df["P_loss_planned"] = heating - df["PFLOSS"].astype(float).fillna(0.0)
        # signs of current and field are each device's orientation convention
        df["IP"] = df["IP"].abs()
        df["BT"] = df["BT"].abs()
        return df[[*NUMERIC_FEATURES, *CATEGORICAL_FEATURES, "device", "log_tau_th"]]

    def _feature_types(self, df: pd.DataFrame) -> FeatureTypes:
        return FeatureTypes(categorical=[*CATEGORICAL_FEATURES, "device"])
