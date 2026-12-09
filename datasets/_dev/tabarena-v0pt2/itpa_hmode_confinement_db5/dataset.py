"""Curated dataset definition for `itpa_hmode_confinement_db5` (data-foundry v2). Evidence: README.md."""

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
    SplitPlan,
    TaskSummary,
    TimeBasis,
)

# The splits (curator's decision, 2026-12-09): JET and ASDEX Upgrade train in every split and are never tested; each
# other machine is held out once with all its discharges, the four smallest (39 rows together) pooled into one test
# group so that every test holds 33 rows or more. 1 repeat x 8 splits.
ALWAYS_TRAINED_DEVICES = ("JET", "AUG")
POOLED_SMALL_DEVICES = ("COMPASS", "TCV", "TDEV", "TFTR")

# Spherical tokamaks: left out, as in the source's analyses ("Spherical tokamaks are excluded owing to their distinct
# transport physics", Hall et al. 2026).
SPHERICAL_TOKAMAKS = ("NSTX", "MAST", "START")

# The columns that ship as features: the engineering and operating parameters a design team sets for a planned
# device or scenario (codebook DB4v5_variables.pdf, numbers in brackets). Everything else is dropped (see the
# curation comments): stored energies, confinement times, enhancement factors, betas, temperatures, profile
# densities, radiated power, the fitted safety factor `Q95` and other quantities measured in the discharge, identifiers
# and selection flags.
NUMERIC_FEATURES = (
    # magnetics and plasma current (57-59, 61)
    "IP",
    "BT",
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
            "JET (44% of the rows) and ASDEX Upgrade (35%) train in every split and are never tested, as every "
            "design projection is fitted with both; each of the other 11 tokamaks is held out once with all its "
            "discharges, the four smallest (39 rows together) as one test group, so a test stands for a machine the "
            "model has never seen."
        ),
        changes=(
            "We keep only the engineering and operating parameters as features, drop every quantity measured in the "
            "discharge (stored energies, betas, temperatures, radiation, the ELM regime), replace the measured loss "
            "power by the planned one, log the target and use the magnitudes of current and field."
        ),
        fit="approximate",
        fit_reason=(
            "A held-out tokamak is the field's question, but a planned machine (ITER) lies outside the range of all "
            "13 devices: only JT-60U's test is larger than every training machine, and the two large machines are "
            "never tested."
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
        - Dropped as outcomes of the discharge a design does not know: temperatures (`TEV`, `TE0`, `TE0TSC`, `TIV`, `TI0`, `TICX0`), profile and edge densities (`NEV`, `NE0`, `NE0TSC`, `NESEP`, `NESOL`, `DNELDT`, `NELFORM`), radiated power `PRAD`, effective charge (`ZEFF`, `ZEFFNEO`), loop voltage `VSURF` and what is computed from it (`TAUCR`), alpha power `PALPHA`, D-alpha emission (`DALFMP`, `DALFDV`), ELM type and statistics (`ELMTYPE`, `ELMFREQ`, `ELMMAX`, `ELMDUR`, `ELMINT`), the internal transport barrier flags (`ITB`, `ITBTYPE`), `PHASE` and `HYBRID` (the ELM regime and the improved-H label as observed, like `ELMTYPE`; `PHASE` still selects the rows), rotation (`VTOR0` and the empty rotation columns), the transition times (`OLTIME`, `LHTIME`) and the derived inversion radius `RHOINV`. `Q95` goes with them: it comes from the equilibrium fit, which also gives the dropped beta; on ASDEX the codebook multiplies it by (1 + 0.5 `BEILI2`^2), and within a device log(`Q95` / the cylindrical q from `IP`, `BT`, `AMIN`, `RGEO`, `KAPPA`) correlates 0.49 with `BEILI2`. Neither IPB98(y,2) nor ITPA20 uses it, and the design's current, field and shape stay. Cost of the drop (LightGBM on the shipped features, 9 splits of the random device folds used before 2026-12-09, mean of 3 seeds, seed sd about 0.015): 0.546 and 0.549 without `Q95` in two runs, 0.539 with it.
        - Dropped as identifiers, provenance or selection flags: `TOK_ID` (the device is the group column), `DIVNAME` (a device's own name for its divertor era), `LCUPDATE`, `DATE`, `SHOT`, `TIME`, `TIME_ID`, `T1`, `T2`, `TPI` (ASDEX only), `ISEQ` (a device's scan label), the beam source codes `BSOURCE`, `BSOURCE2`, the TRANSP torques `TORQBM`, `TORQIN` and `SPIN` (mostly missing), and every standard-set flag (`STANDARD`, `SELDB*`, `IAEA92`, `DB2P5`, `DB2P8`, `DB3IS`, `DB3V5`, `IAE2000N`, `IAE2000X`, `HMWS2003`, `IAE2004S`, `IAE2004I`, `DB3DONLY`, `HMWS2005`, `OJK2006`, `STDDB4V5`, `AAREA`, `STD3`); the empty columns (`FBS`, `RHOQ2`, `WROT`, the main-species rotation, `PMAIN`, `PDIV`, `GP_MAIN`, `GP_DIV`) go with them.
        - Kept as the design's parameters: current, field and the drift direction; line-averaged density and fuelling; fuel and beam gases; size and shape; the heating powers, beam energy, co-injected fraction and torque; configuration, wall, divertor and limiter materials, wall conditioning (`EVAP`), pellets and gas puffing, the heating schemes.
        - Added: `P_loss_planned`, the planned loss power `POHM + PNBI + PICRH + PECRH - PFLOSS` (a missing part counts as 0; none is missing or non-positive in the shipped rows), the scaling laws' power without the dW/dt measured in the discharge. Gain of the realised `PLTH` (RMSE of ln tau, the 8 shipped splits): least squares on the eight scaling logs 0.339 with `PLTH`, 0.385 with the planned power, 0.379 with no power; LightGBM on the other shipped features with each 0.432, 0.425 and 0.403 (mean of 3 seeds, seed sd 0.013 to 0.017). The least-squares gain is largest on the old ASDEX (0.490 with `PLTH` against 0.596 held out), where it is the dW/dt (|dW/dt| / `PLTH` median 13% there, under 1% on JET and ASDEX Upgrade).
        - `PHASE` with the scaling logs (and `PLTH`) lowered the least-squares RMSE from 0.309 to 0.274 (LightGBM 0.549 with it, 0.550 without; all measured on the random device folds used before 2026-12-09); it is dropped as an outcome, the regime the rows are restricted to is the design's.
        - `IP` and `BT` ship as magnitudes: their signs are each device's orientation convention (the codebook: "CMOD: Normally negative IP values", "AUG: Normally negative BT values"), not physics; `IGRADB` keeps the drift direction relative to the X-point.
        - `FUELRATE` holds blanks for missing values in the release; they are read as missing. `NEL` is stored as integers in m^-3.
        - Sentinels for missing values are read as missing: `INDENT` = -9,999,999 and `XPLIM` = -9.999e-09 (the same 825 JET rows), `ENBI` = -9.999e-09 (35 ASDEX Upgrade rows), `FUELRATE` = -9.999e-09 (3 ASDEX Upgrade rows).
        - Note: a held-out device can ask for extrapolation in size, which tree models do not do. On the 8 shipped splits (RMSE of ln tau, lower is better, untuned): the training mean 1.10, LightGBM on all features 0.42, ordinary least squares on the logs of the eight IPB98(y,2) inputs (current, field, density, planned loss power, major radius, elongation, inverse aspect ratio, mass) 0.38; per test group LightGBM 0.25 (JT-60U, the one machine larger than JET) to 0.94 (the four smallest pooled), least squares 0.12 (C-Mod) to 0.76 (the four smallest pooled), least squares ahead on 4 of 8. On the 3 x 3 device folds used until 2026-12-09, with JET in the test fold (ASDEX Upgrade in training) LightGBM scored 1.03 to 1.12, the least-squares fit 0.24 to 0.31. Random rows instead of devices: LightGBM 0.12.
        - Note: the published IPB98(y,2) and ITPA20 formulas score 0.27 and 0.28 with the planned loss power on the 8 shipped splits, but they are no reference rule for this task: IPB98(y,2) was fitted on 1,325 of the shipped rows (11 of the 13 devices), ITPA20 on DB5.2.3 itself. The same least-squares fit on all rows, test devices included, scores 0.286 against 0.385 fitted per split, so the formulas win by having seen the test devices.
    """
    split_leaf = "L-PLACE.groups"
    time_basis = TimeBasis(
        "UnseenGroup",
        """
        the use case is a tokamak the data does not contain, so the split holds out whole devices with all their
        discharges (11 of the 13 tested; JET and ASDEX Upgrade always train, as in every projection); each row is a steady time slice whose engineering parameters were set before the shot.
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
        Every test holds tokamaks the model has not seen (the curator's design, 2026-12-09). JET (2,652 rows) and ASDEX Upgrade (2,133) train in every split and are never tested: every projection of a planned machine (ITER, SPARC) is fitted with both in its data. Each of the other machines is held out alone, largest first: ASDEX 431 rows, D3D 388, JT-60U 100, PDX 97, JFT-2M 70, PBX-M 59, C-Mod 45; COMPASS (16), TCV (11), TdeV (10) and TFTR (2) are pooled into one test group of 39 rows, so every test holds 33 rows or more. 1 repeat x 8 splits, each training on 92.8% to 99.4% of the rows; the 8 training sides all differ. 4,785 rows (79.6%) are never scored. The 3 x 3 device folds used until 2026-12-09 (JET and ASDEX Upgrade in different folds) tested 185 to 3,193 rows and trained on 46.9% with JET held out. Not tested: a machine as large as JET or ASDEX Upgrade held out, and extrapolation in size beyond the training machines except JT-60U (major radius 3.26 m against JET's 2.91 m). The database release (DB2, DB3/4, DB5) was weighed as a temporal key and not taken: the use case is a new machine, not a later campaign on the same ones.
    """
    accepted_check_warnings = {
        "groups_test_groups_few": (
            "Accepted (Andrej, 2026-12-09): each test holds one tokamak, or the four smallest pooled (39 rows); "
            "holding a whole machine out is the use case (a planned device has no rows), and 11 of the 13 are "
            "tested, 39 to 431 rows each. The signal across devices is real (group probe on these splits, R^2 per "
            "row across groups: random forest 0.67, LightGBM 0.66, linear 0.40; least squares on the eight scaling "
            "logs scores an RMSE of 0.38 against 1.10 for the training mean)."
        ),
        "groups_largest_share_high": (
            "Accepted (Andrej, 2026-12-09): JET is one real machine, the largest of the database, not a catch-all "
            "value. It trains in every split and is never tested, as in every design projection."
        ),
        "splits_rows_never_tested": (
            "Accepted (Andrej, 2026-12-09): the 4,785 rows of JET and ASDEX Upgrade (79.6%) train in every split "
            "and are never tested, because every projection of a planned machine is fitted with both. Held out, "
            "JET was scored near the training mean by LightGBM: on the 3 x 3 folds used until 2026-12-09, 1.03 "
            "to 1.12 RMSE of ln tau on JET's folds against 1.18 to 1.28 for the training mean."
        ),
        "splits_dimensions_off_protocol": (
            "Accepted (Andrej, 2026-12-09): 1 x 8 instead of 3 x 3: one split per held-out tokamak (the four "
            "smallest pooled), so a repeat would copy them; the 8 training sides differ, each 92.8% to 99.4% of "
            "the rows. LightGBM's seed sd per split is 0.003 to 0.024 RMSE of ln tau, its spread across the test "
            "groups 0.25 to 0.94."
        ),
    }

    def _make_splits(self, df: pd.DataFrame) -> SplitPlan:
        # One test group per split, largest first: each machine other than JET and ASDEX Upgrade alone, the four
        # smallest machines together; the rest of the rows (JET and ASDEX Upgrade always among them) train.
        devices = df["device"].astype(str)
        sizes = devices.value_counts().sort_index(kind="stable").sort_values(ascending=False, kind="stable")
        assert set(ALWAYS_TRAINED_DEVICES) | set(POOLED_SMALL_DEVICES) <= set(sizes.index)
        singles = [d for d in sizes.index if d not in (*ALWAYS_TRAINED_DEVICES, *POOLED_SMALL_DEVICES)]
        test_groups = [(device,) for device in singles] + [POOLED_SMALL_DEVICES]
        folds = {}
        for fold, group in enumerate(test_groups):
            in_test = devices.isin(group).to_numpy()
            folds[fold] = (np.flatnonzero(~in_test).tolist(), np.flatnonzero(in_test).tolist())
        assert not devices.iloc[[i for _tr, te in folds.values() for i in te]].isin(ALWAYS_TRAINED_DEVICES).any()
        return SplitPlan(splits={0: folds})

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
