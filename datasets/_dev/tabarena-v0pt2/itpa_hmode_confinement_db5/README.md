---
report_format: data-foundry-report-v2
unique_name: itpa_hmode_confinement_db5
container_format: 2
checksum: v2:6549f287d9f0694426cf0707c3268fa0b82aec512607ec02d3e65326fb4e74de
build: null
build_stale: false
raw_files:
  HDB5V2.3.xlsx: 2a7f5392d803c5b3bb814f784e5bca6fcce4820ea9f19992bd3f0390206831d0
data:
  n_rows: 6014
  n_features: 56
  dtypes:
    Float64: 1
    category: 13
    float64: 38
    int64: 6
  n_test_dataset_rows: null
task:
  target: log_tau_th
  problem_type: regression
  metric: rmse
  metric_origin: source
  scoring_columns: null
  split_regime: grouped_non_iid
  stratify_on: null
  time_on: null
  group_on: device
  group_labels: per_sample
  group_time_on: null
  grouping:
    prediction_unit: row
    aggregation: null
    context: none
    n_groups: 13
    test_groups_per_fold:
      min: 1
      max: 4
splits:
  n_repeats: 1
  n_folds: 8
  random_state: 4267
  time_horizon: null
  time_horizon_unit: null
  time_gap: null
  time_gap_unit: null
  reason: 'Every test holds tokamaks the model has not seen (the curator''s design,
    2026-12-09). JET (2,652 rows) and ASDEX Upgrade (2,133) train in every split and
    are never tested: every projection of a planned machine (ITER, SPARC) is fitted
    with both in its data. Each of the other machines is held out alone, largest first:
    ASDEX 431 rows, D3D 388, JT-60U 100, PDX 97, JFT-2M 70, PBX-M 59, C-Mod 45; COMPASS
    (16), TCV (11), TdeV (10) and TFTR (2) are pooled into one test group of 39 rows,
    so every test holds 33 rows or more. 1 repeat x 8 splits, each training on 92.8%
    to 99.4% of the rows; the 8 training sides all differ. 4,785 rows (79.6%) are
    never scored. The 3 x 3 device folds used until 2026-12-09 (JET and ASDEX Upgrade
    in different folds) tested 185 to 3,193 rows and trained on 46.9% with JET held
    out. Not tested: a machine as large as JET or ASDEX Upgrade held out, and extrapolation
    in size beyond the training machines except JT-60U (major radius 3.26 m against
    JET''s 2.91 m). The database release (DB2, DB3/4, DB5) was weighed as a temporal
    key and not taken: the use case is a new machine, not a later campaign on the
    same ones.'
  n_train:
    min: 5583
    max: 5975
  n_test:
    min: 39
    max: 431
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    groups_test_groups_few: 'Accepted (Andrej, 2026-12-09): each test holds one tokamak,
      or the four smallest pooled (39 rows); holding a whole machine out is the use
      case (a planned device has no rows), and 11 of the 13 are tested, 39 to 431
      rows each. The signal across devices is real (group probe on these splits, R^2
      per row across groups: random forest 0.67, LightGBM 0.66, linear 0.40; least
      squares on the eight scaling logs scores an RMSE of 0.38 against 1.10 for the
      training mean).'
    groups_largest_share_high: 'Accepted (Andrej, 2026-12-09): JET is one real machine,
      the largest of the database, not a catch-all value. It trains in every split
      and is never tested, as in every design projection.'
    splits_rows_never_tested: 'Accepted (Andrej, 2026-12-09): the 4,785 rows of JET
      and ASDEX Upgrade (79.6%) train in every split and are never tested, because
      every projection of a planned machine is fitted with both. Held out, JET was
      scored near the training mean by LightGBM: on the 3 x 3 folds used until 2026-12-09,
      1.03 to 1.12 RMSE of ln tau on JET''s folds against 1.18 to 1.28 for the training
      mean.'
    splits_dimensions_off_protocol: 'Accepted (Andrej, 2026-12-09): 1 x 8 instead
      of 3 x 3: one split per held-out tokamak (the four smallest pooled), so a repeat
      would copy them; the 8 training sides differ, each 92.8% to 99.4% of the rows.
      LightGBM''s seed sd per split is 0.003 to 0.024 RMSE of ln tau, its spread across
      the test groups 0.25 to 0.94.'
decisions: []
---

# itpa_hmode_confinement_db5

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_tau_th`, scored with `rmse` on grouped splits by `device`. 6,014 rows and 56 features. Source: Other (2021).

Not built yet. The current definition gives checksum `v2:6549f287d9f0694426cf0707c3268fa0b82aec512607ec02d3e65326fb4e74de`.

## In brief

**Question.** What thermal energy confinement time will an ELMy H-mode plasma reach in a tokamak whose discharges the model has never seen, given the machine's size, shape, field, current, density, fuel and heating?

**Use case.** A design team projects the confinement time of a planned tokamak or scenario (ITER, SPARC) from its engineering parameters, before it is built or run, as the ITPA scaling laws are used.

**One row.** One steady time slice of one ELMy H-mode discharge of one of 13 conventional tokamaks (1982 to 2017), from the standard set of the ITPA global H-mode confinement database DB5.2.3.

**Predicted.** The natural log of the thermal energy confinement time in seconds.

**Known at prediction time.** The machine's size and plasma shape, the toroidal field and plasma current, the line-averaged density, the fuel and beam gases, the heating powers and the planned loss power (heating minus fast-ion losses), wall, divertor and limiter materials and wall conditioning. Coefficients of scaling laws fitted on this database (IPB98(y,2), ITPA20) are outside information: they were fitted on the held-out devices too.

**What the test data stands for.** JET (44% of the rows) and ASDEX Upgrade (35%) train in every split and are never tested, as every design projection is fitted with both; each of the other 11 tokamaks is held out once with all its discharges, the four smallest (39 rows together) as one test group, so a test stands for a machine the model has never seen.

**Our changes to the source.** We keep only the engineering and operating parameters as features, drop every quantity measured in the discharge (stored energies, betas, temperatures, radiation, the ELM regime), replace the measured loss power by the planned one, log the target and use the magnitudes of current and field.

> **Use case fit: approximate (a stand-in with a known gap).** A held-out tokamak is the field's question, but a planned machine (ITER) lies outside the range of all 13 devices: only JT-60U's test is larger than every training machine, and the two large machines are never tested.

## Files in this folder

| file | what it is |
|---|---|
| [`dataset.py`](dataset.py) | The definition, and the only file edited by hand: metadata, reading and cleaning the raw files, feature types and splits. |
| [`README.md`](README.md) | This page, generated by `dataset check` and `dataset build`. |

- The curation record, with the triage decision, its sources and the review: [`curation/records/itpa_hmode_confinement_db5.md`](../../../../curation/records/itpa_hmode_confinement_db5.md)
- The original source: <https://doi.org/10.1088/1741-4326/abdb91>
- A copy (Princeton Data Commons (PPPL), HDB5V2.3.xlsx with the variable definitions): <https://doi.org/10.11578/1814950>
- The collection this folder belongs to: [`tabarena-v0pt2/README.md`](../README.md) and [`tabarena-v0pt2/CHANGELOG.md`](../CHANGELOG.md)

## Rebuild

`dataset.py` reads its raw files from `local-data-warehouse/itpa_hmode_confinement_db5/`. To get them:

```text
The three files of the PPPL release on Princeton Data Commons (DOI 10.11578/1814950, CC BY 4.0), served by its Globus HTTPS endpoint (file list: https://datacommons.princeton.edu/discovery/catalog/doi-10-11578-1814950/file-list).
mkdir -p local-data-warehouse/itpa_hmode_confinement_db5 && cd local-data-warehouse/itpa_hmode_confinement_db5
for f in HDB5V2.3.xlsx HDB5v2.3_variable_definitions.doc DB4v5_variables.pdf; do curl -sSLO "https://g-ef94ef.f0ad1.36fe.data.globus.org/10.11578/1814950/231/$f"; done
```

| file | source | bytes | rows | sha256 (start) |
|---|---|---|---|---|
| `HDB5V2.3.xlsx` | Princeton Data Commons (PPPL), HDB5V2.3.xlsx with the variable definitions | 13,410,976 |  | `2a7f5392d803c5b3` |

Then, from the repository root:

```bash
.venv/bin/python -m data_foundry.curation.cli dataset check datasets/_dev/tabarena-v0pt2/itpa_hmode_confinement_db5   # pipeline and checks, no UUID; rewrites this page
.venv/bin/python -m data_foundry.curation.cli dataset build datasets/_dev/tabarena-v0pt2/itpa_hmode_confinement_db5   # also saves the container and records its UUID
```

Only curators run `build`, when the dataset ships.

## Dataset and task

| field | value |
|---|---|
| source | Other: https://doi.org/10.1088/1741-4326/abdb91 |
| year | 2021 |
| domain | physics & astronomy |
| license | CC BY 4.0 |
| data_tags | Non-IID, Grouped, UnseenGroup |
| reference | verdoolaege2021updated |
| copy: Princeton Data Commons (PPPL), HDB5V2.3.xlsx with the variable definitions | Other (2021): https://doi.org/10.11578/1814950; license: CC BY 4.0 |
| rows x columns | 6,014 x 58 |
| task.target | log_tau_th |
| task.problem_type | regression |
| task.metric | rmse |
| task.split_regime | grouped_non_iid |
| task.group_on | device |
| task.group_labels | per_sample |

**Metric**

| field | value |
|---|---|
| name | `rmse` (standard; takes value; lower is better) |
| origin | source: the source's metric |
| original | RMSE of the log-linear scaling fit on the log of the thermal confinement time, in-sample, on subsets of Std5 |
| reference | https://indico.ukaea.uk/event/449/contributions/1660/attachments/578/978/EPS_proceedings_2026.pdf |
| definition | sqrt(mean((ln tau_true - ln tau_pred)^2)) on the shipped log target |

<details>
<summary>Feature types: 13 categorical, 0 string, 0 datetime</summary>

- categorical (13): `AUXHEAT`, `PELLET`, `CONFIG`, `WALMAT`, `DIVMAT`, `LIMMAT`, `EVAP`, `PREMAG`, `ECHMODE`, `ECHLOC`, `ICSCHEME`, `ICANTEN`, `device`
- string (0): none
- datetime (0): none

</details>

<details>
<summary>BibTeX</summary>

```bibtex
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
```

</details>

## Sample rows

The first 5 of 6,014 rows of the final frame (random rows: the frame is shuffled); 12 of 58 columns, the target first. Cells are cut at 40 characters.

| log_tau_th | IP | BT | IGRADB | IEML | NEL | FUELRATE | XGASZ | XGASA | MEFF | PGASA | PGASZ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -1.78797 | 1.523e+06 | 2.07161 | 1 | 0 | 8.431e+19 | nan | 0 | 0 | 2 | 2 | 1 |
| -2.05799 | 1.19273e+06 | 1.68391 | 1 | 0 | 3.7154e+19 | nan | 0 | 0 | 2 | 2 | 1 |
| -0.569263 | 3.98501e+06 | 3.20705 | 1 | 0 | 3.57109e+19 | 6.33239e+21 | 0 | 0 | 1.9927 | 2 | 1 |
| -2.58947 | 1.113e+06 | 5.219 | 1 | 0 | 4.078e+20 | nan | 0 | 0 | 2 | 2 | 1 |
| -1.9951 | 997000 | 2.09 | 1 | 0 | 2.377e+19 | nan | 0 | 0 | 2 | 2 | 1 |

## Curation notes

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
- Time basis: UnseenGroup: the use case is a tokamak the data does not contain, so the split holds out whole devices with all their discharges (11 of the 13 tested; JET and ASDEX Upgrade always train, as in every projection); each row is a steady time slice whose engineering parameters were set before the shot. Not tested: a later period on the same machines, and extrapolation in size beyond JET to ITER.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 8 folds, 8 splits.

Every test holds tokamaks the model has not seen (the curator's design, 2026-12-09). JET (2,652 rows) and ASDEX Upgrade (2,133) train in every split and are never tested: every projection of a planned machine (ITER, SPARC) is fitted with both in its data. Each of the other machines is held out alone, largest first: ASDEX 431 rows, D3D 388, JT-60U 100, PDX 97, JFT-2M 70, PBX-M 59, C-Mod 45; COMPASS (16), TCV (11), TdeV (10) and TFTR (2) are pooled into one test group of 39 rows, so every test holds 33 rows or more. 1 repeat x 8 splits, each training on 92.8% to 99.4% of the rows; the 8 training sides all differ. 4,785 rows (79.6%) are never scored. The 3 x 3 device folds used until 2026-12-09 (JET and ASDEX Upgrade in different folds) tested 185 to 3,193 rows and trained on 46.9% with JET held out. Not tested: a machine as large as JET or ASDEX Upgrade held out, and extrapolation in size beyond the training machines except JT-60U (major radius 3.26 m against JET's 2.91 m). The database release (DB2, DB3/4, DB5) was weighed as a temporal key and not taken: the use case is a new machine, not a later campaign on the same ones.

1 repeat(s) x 8 fold(s) with seed 4267; train 5,583 to 5,975 rows, test 39 to 431 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 5583 | 431 |
| 0 | 1 | 5626 | 388 |
| 0 | 2 | 5914 | 100 |
| 0 | 3 | 5917 | 97 |
| 0 | 4 | 5944 | 70 |
| 0 | 5 | 5955 | 59 |
| 0 | 6 | 5969 | 45 |
| 0 | 7 | 5975 | 39 |

## Group structure

One group is a tokamak (the database's `TOK`): 13 conventional devices from COMPASS-D (major radius 0.56 m) to JET (2.9 m) and JT-60U (3.3 m). The database exists to predict machines not yet built: the ITPA20 scaling fit on DB5.2.3 "for a representative ITER baseline scenario predicts tau_E = 3.07 +- 0.46 s", and Hall et al. 2026 give "updated tau_E projections for ITER and SPARC". A device held out with all its discharges is the closest test of that use the data offers; each row is one prediction from its own engineering parameters.

| field | value |
|---|---|
| group column | `device` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 13 |
| rows per group (min / median / max) | 2 / 70.0 / 2,652 |
| largest group | 44.1% of the rows |
| test groups per fold | 1 to 4 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 99.9% of the rows (chance: 33.0%) |
| label variance explained by the group | 0.75 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `groups_test_groups_few`: Accepted (Andrej, 2026-12-09): each test holds one tokamak, or the four smallest pooled (39 rows); holding a whole machine out is the use case (a planned device has no rows), and 11 of the 13 are tested, 39 to 431 rows each. The signal across devices is real (group probe on these splits, R^2 per row across groups: random forest 0.67, LightGBM 0.66, linear 0.40; least squares on the eight scaling logs scores an RMSE of 0.38 against 1.10 for the training mean).
- `groups_largest_share_high`: Accepted (Andrej, 2026-12-09): JET is one real machine, the largest of the database, not a catch-all value. It trains in every split and is never tested, as in every design projection.
- `splits_rows_never_tested`: Accepted (Andrej, 2026-12-09): the 4,785 rows of JET and ASDEX Upgrade (79.6%) train in every split and are never tested, because every projection of a planned machine is fitted with both. Held out, JET was scored near the training mean by LightGBM: on the 3 x 3 folds used until 2026-12-09, 1.03 to 1.12 RMSE of ln tau on JET's folds against 1.18 to 1.28 for the training mean.
- `splits_dimensions_off_protocol`: Accepted (Andrej, 2026-12-09): 1 x 8 instead of 3 x 3: one split per held-out tokamak (the four smallest pooled), so a repeat would copy them; the 8 training sides differ, each 92.8% to 99.4% of the rows. LightGBM's seed sd per split is 0.003 to 0.024 RMSE of ln tau, its spread across the test groups 0.25 to 0.94.

## Data checks

### Feature summary

<details>
<summary>Show the table (58 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| NEL | Float64 | 0 | 0 | 4915 | 1.051e+20, 8.019e+19, 3.41e+19, 1.037e+20, 3.361e+19, 3.91e+19, 1.068e+20, 3.56… |
| ECHLOC | category | 2100 | 34.92 | 5 | NONE, UNKNOWN, OUT, IN, LFS_UPPER |
| ECHMODE | category | 1723 | 28.65 | 4 | NONE, X, UNKNOWN, O |
| PREMAG | category | 1192 | 19.82 | 2 | NO, YES |
| EVAP | category | 11 | 0.18 | 13 | NONE, BOR, BE, TI, SILICON, BOROC, BOROX, BOROB, CARBH, CARB |
| AUXHEAT | category | 0 | 0 | 7 | NB, NBIC, NBEC, IC, NONE, NBECIC, EC |
| PELLET | category | 0 | 0 | 5 | NONE, GP_D, GAS-FUEL, GP_H, D |
| CONFIG | category | 0 | 0 | 9 | SN(L), SN, DN, SN(U), IW, BOT, MAR, LIM, TOP |
| WALMAT | category | 0 | 0 | 7 | IN/C, IN, W, C, SS, C-W, CSS |
| DIVMAT | category | 0 | 0 | 10 | C, W, TI2, SS, C-W, CC, MO, TI1, C/BE, NONE |
| LIMMAT | category | 0 | 0 | 6 | C, BE, W, NONE, C-W, MO |
| ICSCHEME | category | 0 | 0 | 6 | NONE, UNKNOWN, HMIN, H2NDHARM, HE3MIN-T, OFF |
| ICANTEN | category | 0 | 0 | 5 | NONE, DIPOLE, UNKNOWN, MONOPOLE, OFF |
| device | category | 0 | 0 | 13 | JET, AUG, ASDEX, D3D, JT60U, PDX, JFT2M, PBXM, CMOD, COMPASS |
| TORQ | float64 | 5047 | 83.92 | 967 | 3.0478, -14.3379, -23.8314, -20.0482, -10.5172, -6.2815, -16.8436, -21.346, -11… |
| XPLIM | float64 | 3703 | 61.57 | 1963 | 0.09, 0.106, 0.087, 0.06, 0.056, 0.0, 0.11, 0.111, 0.07, 0.149 |
| IEML | float64 | 2966 | 49.32 | 43 | 0.0, 2140.0, 4101.0, 5117.0, 5127.0, 4032.0, 5487.0, 5453.0, 4111.0, 3049.0 |
| FUELRATE | float64 | 1776 | 29.53 | 2610 | 0.0, 1.912e+22, 1.913e+22, 1.914e+22, 1.915e+22, 1.91e+22, 1.931e+22, 1.928e+22… |
| ECHFREQ | float64 | 1735 | 28.85 | 4 | 0.0, 140000000000.0, 110000000000.0, 60000000000.0 |
| INDENT | float64 | 866 | 14.4 | 60 | 0.0, 0.1898, 0.1465, 0.1463, 0.1507, 0.1846, 0.1109, 0.1767, 0.04, 0.1148 |
| IGRADB | float64 | 381 | 6.34 | 2 | 1.0, -1.0 |
| DELTAU | float64 | 365 | 6.07 | 4023 | 0.0, 0.18, 0.174, 0.177, 0.179, 0.1112, 0.176, 0.1151, 0.1171, 0.249 |
| DELTAL | float64 | 365 | 6.07 | 3621 | 0.0, 0.43, 0.3807, 0.494, 0.3835, 0.42, 0.3793, 0.3881, 0.3595, 0.352 |
| COCTR | float64 | 355 | 5.9 | 76 | 1.0, 0.38, 0.722, 0.4779, 0.4749, 0.5479, 0.5758, 0.4676, 0.416, 0.485 |
| SEPLIM | float64 | 140 | 2.33 | 4462 | 0.18, 0.039, 0.037, 0.043, 0.046, 0.044, 0.042, 0.04, 0.045, 0.064 |
| ENBI | float64 | 126 | 2.1 | 3197 | 42000.0, 0.0, 60030.0, 53000.0, 60160.0, 60070.0, 59990.0, 60020.0, 60010.0, 60… |
| PICRHC | float64 | 32 | 0.53 | 1250 | 0.0, 2179000.0, 2135000.0, 1188000.0, 3015000.0, 1528000.0, 2633000.0, 1592000.… |
| AREA | float64 | 16 | 0.27 | 3265 | 0.5027, 1.364, 1.351, 1.363, 1.233, 1.246, 1.347, 1.249, 1.344, 1.93 |
| ICFREQ | float64 | 2 | 0.03 | 66 | 0.0, 30000000.0, 42400000.0, 36500000.0, 80000000.0, 42300000.0, 37000000.0, 40… |
| DELTA | float64 | 1 | 0.02 | 3661 | 0.0, 0.2406, 0.246, 0.2495, 0.2423, 0.2533, 0.2524, 0.2389, 0.2277, 0.2527 |
| PECRHC | float64 | 1 | 0.02 | 378 | 0.0, 1140000.0, 600000.0, 1278000.0, 1988000.0, 1311000.0, 1198000.0, 1011000.0… |
| IP | float64 | 0 | 0 | 3249 | 1000000.0, 1001000.0, 1002000.0, 1800000.0, 999800.0, 1027000.0, 999100.0, 9990… |
| BT | float64 | 0 | 0 | 3026 | 1.993, 2.469, 2.001, 1.992, 2.191, 2.48, 2.204, 3.08, 2.465, 2.486 |
| XGASA | float64 | 0 | 0 | 14 | 0.0, 2.0, 1.0, 4.0, 20.18, 14.0, 39.95, 14.01, 3.0, 39.95 |
| MEFF | float64 | 0 | 0 | 1591 | 2.0, 1.5, 1.0, 1.987, 1.989, 1.988, 1.991, 1.99, 1.993, 1.992 |
| PGASA | float64 | 0 | 0 | 5 | 2.0, 1.0, 2.5, 3.0, 4.0 |
| RGEO | float64 | 0 | 0 | 1997 | 1.4, 1.649, 1.642, 1.654, 1.653, 1.641, 1.648, 1.645, 1.643, 1.647 |
| AMIN | float64 | 0 | 0 | 3450 | 0.4, 0.617, 0.619, 0.618, 0.613, 0.62, 0.609, 0.5142, 0.612, 0.616 |
| KAPPA | float64 | 0 | 0 | 2298 | 1.0, 1.769, 1.77, 1.767, 1.773, 1.78, 1.771, 1.791, 1.789, 1.799 |
| KAPPAA | float64 | 0 | 0 | 3966 | 1.0001, 1.599, 1.618, 1.588, 1.592, 1.595, 1.601, 1.625, 1.629, 1.587 |
| KAREA | float64 | 0 | 0 | 3556 | 1.565, 1.568, 1.578, 1.563, 1.562, 1.592, 1.574, 1.558, 1.573, 1.576 |
| VOL | float64 | 0 | 0 | 3560 | 13.79, 13.73, 13.8, 12.85, 12.98, 12.82, 13.69, 13.6, 12.83, 12.71 |
| SURFFORM | float64 | 0 | 0 | 5876 | 22.1079, 23.2133, 131.5475, 131.6239, 59.0326, 48.0915, 48.7846, 59.738, 26.454… |
| POHM | float64 | 0 | 0 | 4912 | 0.0, 204800.0, 152800.0, 186100.0, 227000.0, 195200.0, 191000.0, 116000.0, 1701… |
| PINJ | float64 | 0 | 0 | 3632 | 0.0, 3450000.0, 3600000.0, 3250000.0, 3500000.0, 2501000.0, 2420000.0, 2430000.… |
| PINJ2 | float64 | 0 | 0 | 2527 | 0.0, 2508000.0, 2509000.0, 2507000.0, 2516000.0, 2510000.0, 2512000.0, 2515000.… |
| PNBI | float64 | 0 | 0 | 4224 | 0.0, 4970000.0, 4891000.0, 4957000.0, 4974000.0, 4969000.0, 4982000.0, 4944000.… |
| PFLOSS | float64 | 0 | 0 | 4977 | 0.0, 274200.0, 147300.0, 530300.0, 366800.0, 333100.0, 295500.0, 190900.0, 5171… |
| PECRH | float64 | 0 | 0 | 379 | 0.0, 1140000.0, 1278000.0, 600000.0, 1198000.0, 1522000.0, 346200.0, 1009000.0,… |
| PICRH | float64 | 0 | 0 | 1274 | 0.0, 2469000.0, 1743000.0, 2632000.0, 2675000.0, 2243000.0, 1702000.0, 1547000.… |
| P_loss_planned | float64 | 0 | 0 | 5923 | 4817600.0, 4789100.0, 4813700.0, 4816700.0, 6765100.0, 2541100.0, 4796000.0, 85… |
| log_tau_th | float64 | 0 | 0 | 5102 | -2.2424, -2.1337, -2.2586, -2.2808, -2.2509, -2.1875, -2.1111, -2.1261, -2.0739… |
| XGASZ | int64 | 0 | 0 | 7 | 0, 1, 2, 10, 7, 18, 16 |
| PGASZ | int64 | 0 | 0 | 2 | 1, 2 |
| BGASA | int64 | 0 | 0 | 5 | 2, 1, 0, 3, 4 |
| BGASZ | int64 | 0 | 0 | 3 | 1, 0, 2 |
| BGASA2 | int64 | 0 | 0 | 5 | 2, 0, 1, 4, 3 |
| BGASZ2 | int64 | 0 | 0 | 3 | 1, 0, 2 |

</details>

### Target distribution

| index | y_missing_count | non_positive_pct | skew_y | skew_log | var_y | var_log | log_used | aic_exponential | aic_lognormal | dist_hint |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 99.87 | -0.058 | nan | 0.631 | 1.24 | log1p | nan | nan | insufficient_data |

### Numeric features

<details>
<summary>Show the table (45 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| IP | 6014 | 1.4091e+06 | 817309 | 159300 | 5.134e+06 |
| BT | 6014 | 2.20774 | 0.583745 | 0.8132 | 5.821 |
| IGRADB | 5633 | 0.986508 | 0.163727 | -1 | 1 |
| IEML | 3048 | 67.7708 | 549.152 | 0 | 5541 |
| NEL | 6014 | 5.964e+19 | 3.24813e+19 | 1.166e+19 | 4.26e+20 |
| FUELRATE | 4238 | 1.30995e+22 | 1.71979e+22 | 0 | 1.35093e+23 |
| XGASZ | 6014 | 0.632857 | 2.11814 | 0 | 18 |
| XGASA | 6014 | 1.22766 | 4.43868 | 0 | 39.95 |
| MEFF | 6014 | 1.91335 | 0.291332 | 1 | 3.89021 |
| PGASA | 6014 | 1.95178 | 0.29138 | 1 | 4 |
| PGASZ | 6014 | 1.00432 | 0.0656146 | 1 | 2 |
| BGASA | 6014 | 1.76538 | 0.581601 | 0 | 4 |
| BGASZ | 6014 | 0.945128 | 0.246678 | 0 | 2 |
| BGASA2 | 6014 | 1.17193 | 0.988729 | 0 | 4 |
| BGASZ2 | 6014 | 0.600599 | 0.498232 | 0 | 2 |
| RGEO | 6014 | 2.2132 | 0.667099 | 0.5496 | 3.4 |
| AMIN | 6014 | 0.685981 | 0.230953 | 0.1591 | 1.133 |
| KAPPA | 6014 | 1.66864 | 0.229523 | 0.9201 | 2.3 |
| KAPPAA | 6014 | 1.54635 | 0.195678 | 0.920049 | 2.505 |
| KAREA | 6014 | 1.5191 | 0.185692 | 0.9308 | 2.389 |
| DELTA | 6013 | 0.252267 | 0.122378 | 0 | 0.906 |
| DELTAU | 5649 | 0.177577 | 0.151574 | -0.07858 | 0.971 |
| DELTAL | 5649 | 0.316202 | 0.129712 | 0 | 0.985 |
| INDENT | 5148 | 0.00182034 | 0.0170059 | 0 | 0.2015 |
| AREA | 5998 | 2.60433 | 1.62061 | 0.1544 | 6.743 |
| VOL | 6014 | 41.7624 | 33.2425 | 0.4256 | 119.6 |
| SURFFORM | 6014 | 91.6424 | 53.8241 | 4.77592 | 184.197 |
| SEPLIM | 5874 | 0.0639287 | 0.0451548 | 0 | 0.2585 |
| XPLIM | 2311 | 0.0669297 | 0.0499279 | -0.1132 | 0.586 |
| POHM | 6014 | 363661 | 254502 | -777100 | 3.341e+06 |
| ENBI | 5888 | 77495.1 | 25034.7 | 0 | 153800 |
| PINJ | 6014 | 4.85634e+06 | 2.98126e+06 | 0 | 2.656e+07 |
| PINJ2 | 6014 | 2.928e+06 | 3.23204e+06 | 0 | 1.43414e+07 |
| COCTR | 5659 | 0.993784 | 0.0537628 | 0.38 | 1 |
| PNBI | 6014 | 7.60636e+06 | 4.86099e+06 | 0 | 2.77058e+07 |
| PFLOSS | 6014 | 417633 | 363303 | 0 | 4.8e+06 |
| ECHFREQ | 4279 | 1.27763e+10 | 4.0122e+10 | 0 | 1.4e+11 |
| PECRHC | 6013 | 87955.4 | 373896 | 0 | 3.518e+06 |
| PECRH | 6014 | 87892.1 | 373758 | 0 | 3.518e+06 |
| ICFREQ | 6012 | 6.07759e+06 | 1.47094e+07 | 0 | 8e+07 |
| PICRHC | 5982 | 644006 | 1.47001e+06 | 0 | 1.173e+07 |
| PICRH | 6014 | 605236 | 1.40065e+06 | 0 | 1.173e+07 |
| TORQ | 967 | -14.6698 | 9.10122 | -33.6394 | 6.67538 |
| P_loss_planned | 6014 | 8.24552e+06 | 5.35755e+06 | 151100 | 3.30364e+07 |
| log_tau_th | 6014 | -2.00039 | 0.794584 | -4.71465 | 0.278389 |

</details>

### Categorical features

<details>
<summary>Show the table (63 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| AUXHEAT | 1 | NB | 4579 | 76.14 |
| AUXHEAT | 2 | NBIC | 877 | 14.58 |
| AUXHEAT | 3 | NBEC | 354 | 5.89 |
| AUXHEAT | 4 | IC | 97 | 1.61 |
| AUXHEAT | 5 | NONE | 57 | 0.95 |
| CONFIG | 1 | SN(L) | 4575 | 76.07 |
| CONFIG | 2 | SN | 859 | 14.28 |
| CONFIG | 3 | DN | 469 | 7.8 |
| CONFIG | 4 | SN(U) | 97 | 1.61 |
| CONFIG | 5 | IW | 4 | 0.07 |
| DIVMAT | 1 | C | 3408 | 56.67 |
| DIVMAT | 2 | W | 1804 | 30 |
| DIVMAT | 3 | TI2 | 363 | 6.04 |
| DIVMAT | 4 | SS | 156 | 2.59 |
| DIVMAT | 5 | C-W | 144 | 2.39 |
| ECHLOC | 1 | NONE | 3883 | 64.57 |
| ECHLOC | 2 | &lt;NA> | 2100 | 34.92 |
| ECHLOC | 3 | UNKNOWN | 15 | 0.25 |
| ECHLOC | 4 | OUT | 10 | 0.17 |
| ECHLOC | 5 | IN | 4 | 0.07 |
| ECHMODE | 1 | NONE | 3883 | 64.57 |
| ECHMODE | 2 | &lt;NA> | 1723 | 28.65 |
| ECHMODE | 3 | X | 391 | 6.5 |
| ECHMODE | 4 | UNKNOWN | 15 | 0.25 |
| ECHMODE | 5 | O | 2 | 0.03 |
| EVAP | 1 | NONE | 2616 | 43.5 |
| EVAP | 2 | BOR | 1970 | 32.76 |
| EVAP | 3 | BE | 794 | 13.2 |
| EVAP | 4 | TI | 225 | 3.74 |
| EVAP | 5 | SILICON | 150 | 2.49 |
| ICANTEN | 1 | NONE | 4578 | 76.12 |
| ICANTEN | 2 | DIPOLE | 1350 | 22.45 |
| ICANTEN | 3 | UNKNOWN | 82 | 1.36 |
| ICANTEN | 4 | MONOPOLE | 3 | 0.05 |
| ICANTEN | 5 | OFF | 1 | 0.02 |
| ICSCHEME | 1 | NONE | 4205 | 69.92 |
| ICSCHEME | 2 | UNKNOWN | 916 | 15.23 |
| ICSCHEME | 3 | HMIN | 799 | 13.29 |
| ICSCHEME | 4 | H2NDHARM | 87 | 1.45 |
| ICSCHEME | 5 | HE3MIN-T | 6 | 0.1 |
| LIMMAT | 1 | C | 3707 | 61.64 |
| LIMMAT | 2 | BE | 927 | 15.41 |
| LIMMAT | 3 | W | 760 | 12.64 |
| LIMMAT | 4 | NONE | 431 | 7.17 |
| LIMMAT | 5 | C-W | 144 | 2.39 |
| PELLET | 1 | NONE | 4203 | 69.89 |
| PELLET | 2 | GP_D | 1010 | 16.79 |
| PELLET | 3 | GAS-FUEL | 782 | 13 |
| PELLET | 4 | GP_H | 18 | 0.3 |
| PELLET | 5 | D | 1 | 0.02 |
| PREMAG | 1 | NO | 2492 | 41.44 |
| PREMAG | 2 | YES | 2330 | 38.74 |
| PREMAG | 3 | &lt;NA> | 1192 | 19.82 |
| WALMAT | 1 | IN/C | 1580 | 26.27 |
| WALMAT | 2 | IN | 1476 | 24.54 |
| WALMAT | 3 | W | 904 | 15.03 |
| WALMAT | 4 | C | 731 | 12.15 |
| WALMAT | 5 | SS | 659 | 10.96 |
| device | 1 | JET | 2652 | 44.1 |
| device | 2 | AUG | 2133 | 35.47 |

(3 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
