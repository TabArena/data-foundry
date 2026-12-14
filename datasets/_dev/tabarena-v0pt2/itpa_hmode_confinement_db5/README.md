---
report_format: data-foundry-report-v2
unique_name: itpa_hmode_confinement_db5
container_format: 2
checksum: v2:792e824d59520aaaf10baf0fc5307592ff2d26e402ac0fc45ac7ecb68fa57c97
build: null
build_stale: false
raw_files:
  HDB5V2.3.xlsx: 2a7f5392d803c5b3bb814f784e5bca6fcce4820ea9f19992bd3f0390206831d0
data:
  n_rows: 5991
  n_features: 55
  dtypes:
    Float64: 1
    category: 13
    float64: 37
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
    n_groups: 12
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
    2026-12-09, with JET''s split added 2026-12-12). ASDEX Upgrade (2,133 rows) trains
    in every split and is never tested: its test would lie inside the size range the
    other tests cover. Each of the other machines is held out alone, largest first:
    JET 2,652 rows, ASDEX 431, D3D 388, JT-60U 100, PDX 97, JFT-2M 70, PBX-M 59; C-Mod
    (45), TdeV (10), COMPASS (4) and TFTR (2) are pooled into one test group of 61
    rows, so every test holds 33 rows or more. 1 repeat x 8 splits, training on 55.7%
    (JET held out) and 92.8% to 99.0% of the rows in the others; the 8 training sides
    all differ. 2,133 rows (35.6%) are never scored. The 3 x 3 device folds used until
    2026-12-09 (JET and ASDEX Upgrade in different folds) tested 185 to 3,193 rows
    and trained on 46.9% with JET held out; from 2026-12-09 to 2026-12-12 JET trained
    in every split too. Not tested: ASDEX Upgrade held out, and extrapolation in size
    beyond the training machines except JT-60U (major radius 3.13 to 3.40 m against
    JET''s 2.74 to 3.01 m). The database release (DB2, DB3/4, DB5) was weighed as
    a temporal key and not taken: the use case is a new machine, not a later campaign
    on the same ones.'
  n_train:
    min: 3339
    max: 5932
  n_test:
    min: 59
    max: 2652
bundle_checks:
  ok: true
  errors: []
  warnings: []
  infos: []
  accepted:
    groups_test_groups_few: 'Accepted (Andrej, 2026-12-09; splits of 2026-12-12):
      each test holds one tokamak, or the four with fewest rows pooled (61 rows);
      holding a whole machine out is the use case (a planned device has no rows),
      and 11 of the 12 are tested, 61 to 2,652 rows each. The signal across devices
      is real (group probe on these splits, R^2 per row across groups: linear 0.55,
      LightGBM 0.43, random forest 0.15; least squares on the eight scaling logs scores
      an RMSE of 0.37 against 1.08 for the training mean).'
    groups_largest_share_high: 'Accepted (Andrej, 2026-12-09; splits of 2026-12-12):
      JET (44% of the rows) is one real machine, the largest of the database, not
      a catch-all value; it is held out once with all its discharges.'
    splits_rows_never_tested: 'Accepted (Andrej, 2026-12-12): the 2,133 rows of ASDEX
      Upgrade (35.6%) train in every split and are never tested: in major radius (1.59
      to 1.70 m) its test would lie inside the range the other tests cover (ASDEX,
      D3D and PBX-M, 1.60 to 1.86 m); its rows hold every tungsten-wall row of the
      data.'
    splits_dimensions_off_protocol: 'Accepted (Andrej, 2026-12-09; splits of 2026-12-12):
      1 x 8 instead of 3 x 3: one split per held-out tokamak (the four with fewest
      rows pooled), so a repeat would copy them; the 8 training sides differ, 55.7%
      (JET held out) and 92.8% to 99.0% of the rows. LightGBM''s seed sd per split
      is 0.004 to 0.054 RMSE of ln tau, its spread across the test groups 0.24 to
      1.08.'
decisions: []
---

# itpa_hmode_confinement_db5

> Generated from [`dataset.py`](dataset.py) by `dataset check` (or `build`). Do not edit this page: change `dataset.py` and re-run the check.

Regression of `log_tau_th`, scored with `rmse` on grouped splits by `device`. 5,991 rows and 55 features. Source: Other (2021).

Not built yet. The current definition gives checksum `v2:792e824d59520aaaf10baf0fc5307592ff2d26e402ac0fc45ac7ecb68fa57c97`.

## In brief

**Question.** What thermal energy confinement time will an ELMy H-mode plasma reach in a tokamak whose discharges the model has never seen, given the machine's size, shape, field, current, density, fuel and heating?

**Use case.** A design team projects the confinement time of a planned tokamak or scenario (ITER, SPARC) from its engineering parameters, before it is built or run, as the ITPA scaling laws are used.

**One row.** One steady time slice of one ELMy H-mode discharge of one of 12 conventional tokamaks (1982 to 2017), with auxiliary heating, from the standard set of the ITPA global H-mode confinement database DB5.2.3.

**Predicted.** The natural log of the thermal energy confinement time in seconds.

**Known at prediction time.** The machine's size and plasma shape, the toroidal field and plasma current, the line-averaged density, the fuel and beam gases, the auxiliary heating powers and their sum net of the fast-ion losses, wall, divertor and limiter materials and wall conditioning. Coefficients of scaling laws fitted on this database (IPB98(y,2), ITPA20) are outside information: they were fitted on the held-out devices too.

**What the test data stands for.** ASDEX Upgrade (36% of the rows) trains in every split and is never tested; each of the other 11 tokamaks is held out once with all its discharges, JET (44%) included, the four with fewest rows (C-Mod, COMPASS, TdeV, TFTR; 61 rows) as one test group, so a test stands for a machine the model has never seen.

**Our changes to the source.** We keep only the engineering and operating parameters as features, drop every quantity measured in the discharge (stored energies, betas, temperatures, radiation, the ELM regime), replace the measured loss power `PLTH` by the auxiliary heating power net of fast-ion losses (without the measured Ohmic power and dW/dt), drop the 23 rows without auxiliary heating, log the target and use the magnitudes of current and field.

> **Use case fit: approximate (a stand-in with a known gap).** A held-out tokamak is the field's question, but a planned machine (ITER) lies outside the range of all 12 devices: only JT-60U's test is larger than every training machine (JET's test is inside the range JT-60U spans), and every tungsten-wall row is ASDEX Upgrade's, never tested, so the wall-material change is not tested.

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
| rows x columns | 5,991 x 57 |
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

The first 5 of 5,991 rows of the final frame (random rows: the frame is shuffled); 12 of 57 columns, the target first. Cells are cut at 40 characters.

| log_tau_th | IP | BT | IGRADB | IEML | NEL | FUELRATE | XGASZ | XGASA | MEFF | PGASA | PGASZ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -1.9065 | 1.197e+06 | 1.993 | 1 | nan | 1.111e+20 | 0 | 0 | 0 | 2 | 2 | 1 |
| -1.65235 | 998500 | 2.562 | 1 | nan | 4.463e+19 | 0 | 0 | 0 | 2 | 2 | 1 |
| -0.838173 | 2.491e+06 | 2.463 | 1 | 0 | 6.442e+19 | 0 | 0 | 0 | 1.989 | 2 | 1 |
| -3.3234 | 797700 | 1.494 | 1 | nan | 9.306e+19 | 1.069e+22 | 0 | 0 | 2 | 2 | 1 |
| -1.31045 | 2.565e+06 | 2.754 | 1 | 0 | 4.809e+19 | 1.19e+22 | 2 | 4 | 1.991 | 2 | 1 |

## Curation notes

We start with HDB5V2.3.xlsx (sheet DB5V2.3, 14,153 rows x 192 columns) of the PPPL release of the ITPA global H-mode confinement database DB5.2.3 (Verdoolaege et al. 2021).
- Prediction point: the design of a planned tokamak or scenario, when its engineering parameters (size, shape, field, current, density, fuel, heating, wall materials) are fixed. The power that ships is the auxiliary heating power (beams, ion and electron cyclotron heating) net of the fast-ion losses; the Ohmic power is measured in the discharge and does not ship. The scaling laws IPB98(y,2) and ITPA20 regress the thermal confinement time on such parameters and are used to project ITER and SPARC (Hall et al. 2026, EPS proceedings: "important tools for quantifying, comparing and predicting confinement performance").
- Files: HDB5V2.3.xlsx is read; HDB5v2.3_variable_definitions.doc (the short variable list of DB5v2.3) and DB4v5_variables.pdf (the full codebook, with each device's formula for every derived quantity) are documentation only.
- Rows: the DB5 standard set (`SELDB5 = 1`, 7,568 rows), without the spherical tokamaks NSTX, MAST and START (281 rows; the source's analyses exclude them for their "distinct transport physics"), restricted to ELMy H-mode phases (`PHASE` other than `H`, the ELM-free H-mode; 1,259 rows dropped, which removes T-10 and TUMAN-3M), without the 14 rows whose `TAUTH` is missing, and without the 23 rows with no auxiliary heating (COMPASS 12, TCV 11, all `AUXHEAT = NONE`; dropped by the design-time fact that the shot has no auxiliary heating, not by their Ohmic share): 5,991 rows of 12 tokamaks. ITPA20 is the scaling "for ELMy H-mode plasmas", and Hall et al. restrict the standard sets to ELMy H-mode. Anomaly: Hall et al. count 5,919 entries in 15 devices for their Std5; no combination of the release's flags we tried gives that count (ELMy without Ohmic-only heating gives 5,957 in 12), so the source's exact selection is not reproduced.
- Target: `log_tau_th`, the natural log of `TAUTH`, the estimated thermal energy confinement time in seconds (codebook 138: `TAUTH = WTH / PLTH`, the thermal stored energy over the thermal loss power; the ratio holds to 1% on 91% of the rows; the rest are a quarter of ASDEX Upgrade's rows and two of JT-60U's, where the release's `TAUTH` departs from it). Anomaly: the 523 ASDEX Upgrade rows lie mostly in the campaigns of 1998-99 (404) and 2016-17 (100) (median ratio 1.08, 0.67 to 1.48); a log-linear fit on ASDEX Upgrade's consistent rows predicts them with a bias of +0.078 against the released value and -0.014 against WTH/PLTH, so the released value there follows a rule the codebook does not give. The released value ships. ASDEX Upgrade is never scored under the shipped split, and recomputing its 523 rows in training changes the mean little (RMSE of ln tau, the 8 shipped splits: least squares 0.378 against 0.373, LightGBM 0.453 against 0.461; on JET's split LightGBM 0.948 against 1.079, least squares 0.198 against 0.199). The scaling laws are fit on the log, and their residual error is quoted on it.
- Dropped as the target's parts or quantities that carry the stored energy: every stored energy (`WDIA`, `WMHD`, `WKIN`, `WEKIN`, `WIKIN`, `WTOT`, `WTH`, the fast-ion energies `WFPER`, `WFPAR`, `WFFORM`, `WFANI`, `WFICRH`, `WFICRHP`, `WFICFORM`, `WFANIIC`, `ICFORM`), every confinement time (`TAUDIA`, `TAUMHD`, `TAUTH1`, `TAUTH2`, `TAUTOT`) and their corrections (`TAUC92`, `TAUC93`), every enhancement factor (`H89`, `HITER96L`, `H93`, `HITER92Y`, `HEPS97`, `HIPB98Y*`), every beta (`BEILI2`, `BEIMHD`, `BEPMHD`, `BETMHD`, `BEPDIA`, `BMHDMDIA`: the stored energy over the field energy), the stored-energy derivatives (`DWDIA`, `DWDIAPAR`, `DWMHD`, `DWHC`), the thermal loss power `PLTH` (the target's denominator, which carries the realised dW/dt: `PLTH` plus the codebook's dW/dt term equals `POHM + PNBI + PICRH + PECRH - PFLOSS` to 0.4% on every device, with each device's own dW/dt column; one column for all devices departs by up to 6.1%, on PDX), the uncorrected loss power `PL` (`PLTH` + `PFLOSS` on 91% of rows), the Ohmic power `POHM` (the loop voltage measured in the shot times the current, `POHM / IP` equals the dropped `VSURF`; at a fixed current and shape it falls with the electron temperature the shot reached, so it carries the stored energy, and with it log(`POHM` / `IP`^2) took least squares on the eight scaling logs from 0.385 to about 0.25 on the splits used until 2026-12-12), and the magnetic-axis radius `RMAG` (its Shafranov shift grows with beta).
- Dropped as outcomes of the discharge a design does not know: temperatures (`TEV`, `TE0`, `TE0TSC`, `TIV`, `TI0`, `TICX0`), profile and edge densities (`NEV`, `NE0`, `NE0TSC`, `NESEP`, `NESOL`, `DNELDT`, `NELFORM`), radiated power `PRAD`, effective charge (`ZEFF`, `ZEFFNEO`), loop voltage `VSURF` and what is computed from it (`TAUCR`), alpha power `PALPHA`, D-alpha emission (`DALFMP`, `DALFDV`), ELM type and statistics (`ELMTYPE`, `ELMFREQ`, `ELMMAX`, `ELMDUR`, `ELMINT`), the internal transport barrier flags (`ITB`, `ITBTYPE`), `PHASE` and `HYBRID` (the ELM regime and the improved-H label as observed, like `ELMTYPE`; `PHASE` still selects the rows), rotation (`VTOR0` and the empty rotation columns), the transition times (`OLTIME`, `LHTIME`) and the derived inversion radius `RHOINV`. `Q95` goes with them: it comes from the equilibrium fit, which also gives the dropped beta; on ASDEX the codebook multiplies it by (1 + 0.5 `BEILI2`^2), and within a device log(`Q95` / the cylindrical q from `IP`, `BT`, `AMIN`, `RGEO`, `KAPPA`) correlates 0.49 with `BEILI2`. Neither IPB98(y,2) nor ITPA20 uses it, and the design's current, field and shape stay. Cost of the drop (LightGBM on the shipped features, 9 splits of the random device folds used before 2026-12-09, mean of 3 seeds, seed sd about 0.015): 0.546 and 0.549 without `Q95` in two runs, 0.539 with it.
- Dropped as identifiers, provenance or selection flags: `TOK_ID` (the device is the group column), `DIVNAME` (a device's own name for its divertor era), `LCUPDATE`, `DATE`, `SHOT`, `TIME`, `TIME_ID`, `T1`, `T2`, `TPI` (ASDEX only), `ISEQ` (a device's scan label), the beam source codes `BSOURCE`, `BSOURCE2`, the TRANSP torques `TORQBM`, `TORQIN` and `SPIN` (mostly missing), and every standard-set flag (`STANDARD`, `SELDB*`, `IAEA92`, `DB2P5`, `DB2P8`, `DB3IS`, `DB3V5`, `IAE2000N`, `IAE2000X`, `HMWS2003`, `IAE2004S`, `IAE2004I`, `DB3DONLY`, `HMWS2005`, `OJK2006`, `STDDB4V5`, `AAREA`, `STD3`); the empty columns (`FBS`, `RHOQ2`, `WROT`, the main-species rotation, `PMAIN`, `PDIV`, `GP_MAIN`, `GP_DIV`) go with them.
- Kept as the design's parameters: current, field and the drift direction; line-averaged density and fuelling; fuel and beam gases; size and shape; the heating powers, beam energy, co-injected fraction and torque; configuration, wall, divertor and limiter materials, wall conditioning (`EVAP`), pellets and gas puffing, the heating schemes.
- Added: `P_aux_net`, the auxiliary heating power `PNBI + PICRH + PECRH - PFLOSS` (a missing part counts as 0; rows where it is 0 or less are the 23 dropped above, 0.21 MW and more on every shipped row): the heating a design plans, without the measured Ohmic power and without the dW/dt measured in the discharge. It departs from the scaling laws' loss power, which adds the Ohmic power (median share of it 0.02 to 0.09 on most machines, 0.28 on C-Mod). Gain of the realised `PLTH` (RMSE of ln tau, the 8 shipped splits): least squares on the eight scaling logs 0.293 with `PLTH`, 0.373 with `P_aux_net`, 0.380 with no power; LightGBM on the other shipped features with each 0.459, 0.461 and 0.453 (mean of 3 seeds). The least-squares gain is largest on the old ASDEX (0.482 with `PLTH` against 0.652 held out), where `PLTH` carries the dW/dt (|dW/dt| / `PLTH` median 13% there, under 1% on JET and ASDEX Upgrade).
- `PHASE` with the scaling logs (and `PLTH`) lowered the least-squares RMSE from 0.309 to 0.274 (LightGBM 0.549 with it, 0.550 without; all measured on the random device folds used before 2026-12-09); it is dropped as an outcome, the regime the rows are restricted to is the design's.
- `IP` and `BT` ship as magnitudes: their signs are each device's orientation convention (the codebook: "CMOD: Normally negative IP values", "AUG: Normally negative BT values"), not physics; `IGRADB` keeps the drift direction relative to the X-point.
- `FUELRATE` holds blanks for missing values in the release; they are read as missing. `NEL` is stored as integers in m^-3.
- Sentinels for missing values are read as missing: `INDENT` = -9,999,999 and `XPLIM` = -9.999e-09 (the same 825 JET rows), `ENBI` = -9.999e-09 (35 ASDEX Upgrade rows), `FUELRATE` = -9.999e-09 (3 ASDEX Upgrade rows).
- Note: a held-out device can ask for extrapolation in size, which tree models do not do. On the 8 shipped splits (RMSE of ln tau, lower is better, untuned): the training mean 1.08, LightGBM on all features 0.46, ordinary least squares on the logs of the eight IPB98(y,2) inputs (current, field, density, auxiliary heating power, major radius, elongation, inverse aspect ratio, mass) 0.37; per test group LightGBM 0.24 (JFT-2M) to 1.08 (JET), least squares 0.20 (JET) to 0.65 (ASDEX), least squares ahead on 4 of 8. JET's split (training 55.7%) is where the two part: least squares 0.20, LightGBM 1.08, the training mean 1.33; without it, LightGBM 0.37 and least squares 0.40 on the other 7. Random rows instead of devices: LightGBM 0.13.
- Note: the published IPB98(y,2) and ITPA20 formulas score 0.27 and 0.28 with `P_aux_net` as the power on the 8 shipped splits, but they are no reference rule for this task: IPB98(y,2) was fitted on 1,302 of the shipped rows (10 of the 12 devices), ITPA20 on DB5.2.3 itself. The same least-squares fit on all rows, test devices included, scores 0.277 against 0.373 fitted per split, so the formulas win by having seen the test devices.
- Note: `PFLOSS`, the fast-ion losses, is a code estimate on the measured discharge (65-77% of the power on PDX and TFTR, 28% on ASDEX), the one part of `P_aux_net` that is not set by the design; a design team can compute it for its planned beams.
- Metric: RMSE of ln tau keeps the `source` label: the scaling laws are least-squares fits on ln tau, whose criterion is the squared error on the log (as for open_soil_spectral_library).
- Time basis: UnseenGroup: the use case is a tokamak the data does not contain, so the split holds out whole devices with all their discharges (11 of the 12 tested, JET included; ASDEX Upgrade always trains); each row is a steady time slice whose engineering parameters were set before the shot. The held-out machines other than JET are mostly older than the training rows (in 5 of 8 splits, 67% to 97% of the training rows are later than every test row; 3% on JET's); training only on rows up to each test machine's last date gives least squares 0.26 against 0.36 shipped and LightGBM 0.52 against 0.48 (RMSE of ln tau, 7 splits, PDX skipped), so the later rows do not flatter the scaling fit, and LightGBM loses with the smaller training sides. Not tested: a later period on the same machines, and extrapolation in size beyond JT-60U to ITER.

## Splits

Custom splits (`_make_splits`): 1 repeat(s) x 8 folds, 8 splits.

Every test holds tokamaks the model has not seen (the curator's design, 2026-12-09, with JET's split added 2026-12-12). ASDEX Upgrade (2,133 rows) trains in every split and is never tested: its test would lie inside the size range the other tests cover. Each of the other machines is held out alone, largest first: JET 2,652 rows, ASDEX 431, D3D 388, JT-60U 100, PDX 97, JFT-2M 70, PBX-M 59; C-Mod (45), TdeV (10), COMPASS (4) and TFTR (2) are pooled into one test group of 61 rows, so every test holds 33 rows or more. 1 repeat x 8 splits, training on 55.7% (JET held out) and 92.8% to 99.0% of the rows in the others; the 8 training sides all differ. 2,133 rows (35.6%) are never scored. The 3 x 3 device folds used until 2026-12-09 (JET and ASDEX Upgrade in different folds) tested 185 to 3,193 rows and trained on 46.9% with JET held out; from 2026-12-09 to 2026-12-12 JET trained in every split too. Not tested: ASDEX Upgrade held out, and extrapolation in size beyond the training machines except JT-60U (major radius 3.13 to 3.40 m against JET's 2.74 to 3.01 m). The database release (DB2, DB3/4, DB5) was weighed as a temporal key and not taken: the use case is a new machine, not a later campaign on the same ones.

1 repeat(s) x 8 fold(s) with seed 4267; train 3,339 to 5,932 rows, test 59 to 2,652 rows.

A score counts only from a model fitted on each split's training rows: every row ships with its label, so a model fitted once on all rows has seen the test rows it is scored on.

| repeat | fold | n_train | n_test |
|---|---|---|---|
| 0 | 0 | 3339 | 2652 |
| 0 | 1 | 5560 | 431 |
| 0 | 2 | 5603 | 388 |
| 0 | 3 | 5891 | 100 |
| 0 | 4 | 5894 | 97 |
| 0 | 5 | 5921 | 70 |
| 0 | 6 | 5932 | 59 |
| 0 | 7 | 5930 | 61 |

## Group structure

One group is a tokamak (the database's `TOK`): 12 conventional devices from COMPASS-D (major radius 0.56 m) to JET (2.9 m) and JT-60U (3.3 m). The database exists to predict machines not yet built: the ITPA20 scaling fit on DB5.2.3 "for a representative ITER baseline scenario predicts tau_E = 3.07 +- 0.46 s", and Hall et al. 2026 give "updated tau_E projections for ITER and SPARC". A device held out with all its discharges is the closest test of that use the data offers; each row is one prediction from its own engineering parameters.

| field | value |
|---|---|
| group column | `device` |
| labels | per_sample |
| order inside a group | none |
| prediction unit | row |
| known about a group when predicting | none |

| statistic | value |
|---|---|
| groups | 12 |
| rows per group (min / median / max) | 2 / 83.5 / 2,652 |
| largest group | 44.3% of the rows |
| test groups per fold | 1 to 4 |
| groups of two or more rows with a single label | 0.0% |
| nearest neighbour in the same group | 99.9% of the rows (chance: 33.3%) |
| label variance explained by the group | 0.74 (shuffled groups: 0.00) |

The nearest neighbour is computed on the standardised numeric features of a sample of up to 20,000 rows; chance is the share expected if the groups were unrelated to the features. The model-based diagnostics run with `data-foundry probe group`.

## Bundle checks

0 error(s), 0 warning(s), 0 info (29 checks run, plus the dataset's own checks).


Accepted on purpose:

- `groups_test_groups_few`: Accepted (Andrej, 2026-12-09; splits of 2026-12-12): each test holds one tokamak, or the four with fewest rows pooled (61 rows); holding a whole machine out is the use case (a planned device has no rows), and 11 of the 12 are tested, 61 to 2,652 rows each. The signal across devices is real (group probe on these splits, R^2 per row across groups: linear 0.55, LightGBM 0.43, random forest 0.15; least squares on the eight scaling logs scores an RMSE of 0.37 against 1.08 for the training mean).
- `groups_largest_share_high`: Accepted (Andrej, 2026-12-09; splits of 2026-12-12): JET (44% of the rows) is one real machine, the largest of the database, not a catch-all value; it is held out once with all its discharges.
- `splits_rows_never_tested`: Accepted (Andrej, 2026-12-12): the 2,133 rows of ASDEX Upgrade (35.6%) train in every split and are never tested: in major radius (1.59 to 1.70 m) its test would lie inside the range the other tests cover (ASDEX, D3D and PBX-M, 1.60 to 1.86 m); its rows hold every tungsten-wall row of the data.
- `splits_dimensions_off_protocol`: Accepted (Andrej, 2026-12-09; splits of 2026-12-12): 1 x 8 instead of 3 x 3: one split per held-out tokamak (the four with fewest rows pooled), so a repeat would copy them; the 8 training sides differ, 55.7% (JET held out) and 92.8% to 99.0% of the rows. LightGBM's seed sd per split is 0.004 to 0.054 RMSE of ln tau, its spread across the test groups 0.24 to 1.08.

## Data checks

### Feature summary

<details>
<summary>Show the table (57 rows)</summary>

| index | dtype | n_missing | pct_missing | n_unique | examples |
|---|---|---|---|---|---|
| NEL | Float64 | 0 | 0 | 4898 | 3.91e+19, 8.019e+19, 3.361e+19, 1.051e+20, 3.41e+19, 1.037e+20, 1.003e+20, 8.66… |
| ECHLOC | category | 2100 | 35.05 | 5 | NONE, UNKNOWN, OUT, IN, LFS_UPPER |
| ECHMODE | category | 1723 | 28.76 | 4 | NONE, X, UNKNOWN, O |
| PREMAG | category | 1192 | 19.9 | 2 | NO, YES |
| EVAP | category | 11 | 0.18 | 13 | NONE, BOR, BE, TI, SILICON, BOROC, BOROX, BOROB, CARBH, CARB |
| AUXHEAT | category | 0 | 0 | 7 | NB, NBIC, NBEC, IC, NBECIC, NONE, EC |
| PELLET | category | 0 | 0 | 5 | NONE, GP_D, GAS-FUEL, GP_H, D |
| CONFIG | category | 0 | 0 | 9 | SN(L), SN, DN, SN(U), IW, BOT, MAR, LIM, TOP |
| WALMAT | category | 0 | 0 | 7 | IN/C, IN, W, C, SS, C-W, CSS |
| DIVMAT | category | 0 | 0 | 10 | C, W, TI2, SS, C-W, CC, MO, TI1, C/BE, NONE |
| LIMMAT | category | 0 | 0 | 6 | C, BE, W, NONE, C-W, MO |
| ICSCHEME | category | 0 | 0 | 6 | NONE, UNKNOWN, HMIN, H2NDHARM, HE3MIN-T, OFF |
| ICANTEN | category | 0 | 0 | 5 | NONE, DIPOLE, UNKNOWN, MONOPOLE, OFF |
| device | category | 0 | 0 | 12 | JET, AUG, ASDEX, D3D, JT60U, PDX, JFT2M, PBXM, CMOD, TDEV |
| TORQ | float64 | 5024 | 83.86 | 967 | -30.6666, -17.0728, -19.7482, -7.9624, -29.9435, 5.4586, -8.1872, -9.1239, -19.… |
| XPLIM | float64 | 3691 | 61.61 | 1953 | 0.09, 0.087, 0.106, 0.06, 0.056, 0.0, 0.07, 0.111, 0.11, 0.063 |
| IEML | float64 | 2966 | 49.51 | 43 | 0.0, 2140.0, 4101.0, 4032.0, 5127.0, 5487.0, 5117.0, 5507.0, 3015.0, 5164.0 |
| FUELRATE | float64 | 1753 | 29.26 | 2610 | 0.0, 1.912e+22, 1.913e+22, 1.914e+22, 1.915e+22, 1.91e+22, 1.931e+22, 1.916e+22… |
| ECHFREQ | float64 | 1735 | 28.96 | 4 | 0.0, 140000000000.0, 110000000000.0, 60000000000.0 |
| INDENT | float64 | 866 | 14.46 | 60 | 0.0, 0.1898, 0.1148, 0.1733, 0.173, 0.163, 0.1491, 0.1934, 0.1241, 0.1444 |
| IGRADB | float64 | 381 | 6.36 | 2 | 1.0, -1.0 |
| DELTAU | float64 | 353 | 5.89 | 4014 | 0.0, 0.18, 0.174, 0.177, 0.179, 0.1112, 0.1171, 0.176, 0.1151, 0.233 |
| DELTAL | float64 | 353 | 5.89 | 3611 | 0.0, 0.43, 0.3807, 0.494, 0.42, 0.3835, 0.3793, 0.348, 0.2763, 0.2567 |
| COCTR | float64 | 332 | 5.54 | 76 | 1.0, 0.722, 0.38, 0.6156, 0.5719, 0.487, 0.5972, 0.5438, 0.5758, 0.5112 |
| SEPLIM | float64 | 128 | 2.14 | 4452 | 0.18, 0.039, 0.037, 0.043, 0.042, 0.046, 0.044, 0.04, 0.045, 0.064 |
| ENBI | float64 | 126 | 2.1 | 3197 | 42000.0, 0.0, 60030.0, 53000.0, 60160.0, 60070.0, 59990.0, 60020.0, 60050.0, 60… |
| PICRHC | float64 | 32 | 0.53 | 1250 | 0.0, 2135000.0, 2179000.0, 1188000.0, 2322000.0, 2370000.0, 2318000.0, 2035000.… |
| AREA | float64 | 4 | 0.07 | 3256 | 0.5027, 1.364, 1.351, 1.363, 1.233, 1.246, 1.347, 1.249, 1.344, 1.342 |
| ICFREQ | float64 | 2 | 0.03 | 66 | 0.0, 30000000.0, 42400000.0, 36500000.0, 80000000.0, 42300000.0, 37000000.0, 40… |
| PECRHC | float64 | 1 | 0.02 | 378 | 0.0, 600000.0, 1140000.0, 1278000.0, 1102000.0, 1292000.0, 1051000.0, 1236000.0… |
| IP | float64 | 0 | 0 | 3236 | 1000000.0, 1001000.0, 1002000.0, 1800000.0, 999800.0, 1027000.0, 999000.0, 9991… |
| BT | float64 | 0 | 0 | 3016 | 1.993, 2.469, 2.001, 1.992, 2.191, 2.204, 3.08, 2.465, 2.48, 2.198 |
| XGASA | float64 | 0 | 0 | 14 | 0.0, 2.0, 1.0, 4.0, 20.18, 14.0, 39.95, 14.01, 3.0, 39.95 |
| MEFF | float64 | 0 | 0 | 1591 | 2.0, 1.5, 1.0, 1.987, 1.989, 1.988, 1.991, 1.99, 1.993, 1.992 |
| PGASA | float64 | 0 | 0 | 5 | 2.0, 1.0, 2.5, 3.0, 4.0 |
| RGEO | float64 | 0 | 0 | 1975 | 1.4, 1.649, 1.642, 1.654, 1.653, 1.641, 1.648, 1.645, 1.65, 1.636 |
| AMIN | float64 | 0 | 0 | 3429 | 0.4, 0.617, 0.619, 0.618, 0.613, 0.62, 0.5142, 0.612, 0.609, 0.4956 |
| KAPPA | float64 | 0 | 0 | 2290 | 1.0, 1.769, 1.767, 1.77, 1.773, 1.771, 1.78, 1.791, 1.799, 1.789 |
| KAPPAA | float64 | 0 | 0 | 3943 | 1.0001, 1.599, 1.618, 1.588, 1.595, 1.592, 1.601, 1.625, 1.629, 1.587 |
| KAREA | float64 | 0 | 0 | 3556 | 1.565, 1.568, 1.562, 1.563, 1.578, 1.592, 1.574, 1.573, 1.558, 1.576 |
| DELTA | float64 | 0 | 0 | 3654 | 0.0, 0.2406, 0.246, 0.2495, 0.2423, 0.2533, 0.2389, 0.2524, 0.2277, 0.2527 |
| VOL | float64 | 0 | 0 | 3537 | 13.79, 13.73, 13.8, 12.82, 12.85, 12.98, 12.83, 13.69, 13.6, 12.71 |
| SURFFORM | float64 | 0 | 0 | 5853 | 22.1079, 23.2133, 131.6239, 59.0326, 131.5475, 177.7053, 58.621, 61.8904, 131.9… |
| PINJ | float64 | 0 | 0 | 3632 | 0.0, 3450000.0, 3600000.0, 3250000.0, 3500000.0, 2420000.0, 2501000.0, 2430000.… |
| PINJ2 | float64 | 0 | 0 | 2527 | 0.0, 2508000.0, 2509000.0, 2507000.0, 2516000.0, 2510000.0, 2515000.0, 2512000.… |
| PNBI | float64 | 0 | 0 | 4224 | 0.0, 4970000.0, 4891000.0, 4957000.0, 4974000.0, 4944000.0, 4976000.0, 4982000.… |
| PFLOSS | float64 | 0 | 0 | 4977 | 0.0, 274200.0, 147300.0, 517100.0, 530300.0, 333100.0, 331400.0, 295500.0, 2595… |
| PECRH | float64 | 0 | 0 | 379 | 0.0, 1140000.0, 600000.0, 1278000.0, 1198000.0, 1537000.0, 346200.0, 1500000.0,… |
| PICRH | float64 | 0 | 0 | 1274 | 0.0, 2469000.0, 1743000.0, 1396000.0, 1702000.0, 1470000.0, 2900000.0, 1742000.… |
| P_aux_net | float64 | 0 | 0 | 5856 | 4594000.0, 9360000.0, 6791100.0, 8380000.0, 6360000.0, 1982100.0, 2761700.0, 80… |
| log_tau_th | float64 | 0 | 0 | 5082 | -2.2424, -2.1337, -2.2586, -2.1875, -2.1111, -2.1261, -2.0739, -2.2808, -2.2509… |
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
| 0 | 0 | 99.87 | -0.025 | nan | 0.619 | 1.24 | log1p | nan | nan | insufficient_data |

### Numeric features

<details>
<summary>Show the table (44 rows)</summary>

| index | count | mean | std | min | max |
|---|---|---|---|---|---|
| IP | 5991 | 1.41358e+06 | 815652 | 159500 | 5.134e+06 |
| BT | 5991 | 2.21143 | 0.581752 | 0.8132 | 5.821 |
| IGRADB | 5610 | 0.986809 | 0.161902 | -1 | 1 |
| IEML | 3025 | 68.2861 | 551.204 | 0 | 5541 |
| NEL | 5991 | 5.96248e+19 | 3.25244e+19 | 1.166e+19 | 4.26e+20 |
| FUELRATE | 4238 | 1.30995e+22 | 1.71979e+22 | 0 | 1.35093e+23 |
| XGASZ | 5991 | 0.635286 | 2.12184 | 0 | 18 |
| XGASA | 5991 | 1.23237 | 4.44654 | 0 | 39.95 |
| MEFF | 5991 | 1.91301 | 0.291841 | 1 | 3.89021 |
| PGASA | 5991 | 1.95159 | 0.291923 | 1 | 4 |
| PGASZ | 5991 | 1.00434 | 0.0657399 | 1 | 2 |
| BGASA | 5991 | 1.77216 | 0.572316 | 0 | 4 |
| BGASZ | 5991 | 0.948756 | 0.240085 | 0 | 2 |
| BGASA2 | 5991 | 1.17643 | 0.98795 | 0 | 4 |
| BGASZ2 | 5991 | 0.602904 | 0.497793 | 0 | 2 |
| RGEO | 5991 | 2.21898 | 0.661733 | 0.5496 | 3.4 |
| AMIN | 5991 | 0.687874 | 0.229355 | 0.1721 | 1.133 |
| KAPPA | 5991 | 1.66892 | 0.229909 | 0.9201 | 2.3 |
| KAPPAA | 5991 | 1.54651 | 0.196018 | 0.920049 | 2.505 |
| KAREA | 5991 | 1.51921 | 0.186019 | 0.9308 | 2.389 |
| DELTA | 5991 | 0.251969 | 0.122334 | 0 | 0.906 |
| DELTAU | 5638 | 0.177199 | 0.151402 | -0.07858 | 0.971 |
| DELTAL | 5638 | 0.316398 | 0.129677 | 0 | 0.985 |
| INDENT | 5125 | 0.00182851 | 0.0170436 | 0 | 0.2015 |
| AREA | 5987 | 2.60869 | 1.61891 | 0.1544 | 6.743 |
| VOL | 5991 | 41.9195 | 33.2092 | 0.4951 | 119.6 |
| SURFFORM | 5991 | 91.9659 | 53.6728 | 5.25415 | 184.197 |
| SEPLIM | 5863 | 0.064005 | 0.0451606 | 0 | 0.2585 |
| XPLIM | 2300 | 0.0668931 | 0.0500305 | -0.1132 | 0.586 |
| ENBI | 5865 | 77799 | 24607.9 | 0 | 153800 |
| PINJ | 5991 | 4.87498e+06 | 2.97172e+06 | 0 | 2.656e+07 |
| PINJ2 | 5991 | 2.93924e+06 | 3.23313e+06 | 0 | 1.43414e+07 |
| COCTR | 5659 | 0.993784 | 0.0537628 | 0.38 | 1 |
| PNBI | 5991 | 7.63557e+06 | 4.84737e+06 | 0 | 2.77058e+07 |
| PFLOSS | 5991 | 419236 | 363075 | 0 | 4.8e+06 |
| ECHFREQ | 4256 | 1.28454e+10 | 4.02193e+10 | 0 | 1.4e+11 |
| PECRHC | 5990 | 88293.1 | 374574 | 0 | 3.518e+06 |
| PECRH | 5991 | 88229.6 | 374435 | 0 | 3.518e+06 |
| ICFREQ | 5989 | 6.10093e+06 | 1.47328e+07 | 0 | 8e+07 |
| PICRHC | 5959 | 646492 | 1.4723e+06 | 0 | 1.173e+07 |
| PICRH | 5991 | 607560 | 1.40284e+06 | 0 | 1.173e+07 |
| TORQ | 967 | -14.6698 | 9.10122 | -33.6394 | 6.67538 |
| P_aux_net | 5991 | 7.91212e+06 | 5.24327e+06 | 207200 | 3.25428e+07 |
| log_tau_th | 5991 | -1.99303 | 0.786772 | -4.71465 | 0.278389 |

</details>

### Categorical features

<details>
<summary>Show the table (63 rows)</summary>

| column | rank | value | count | pct |
|---|---|---|---|---|
| AUXHEAT | 1 | NB | 4579 | 76.43 |
| AUXHEAT | 2 | NBIC | 877 | 14.64 |
| AUXHEAT | 3 | NBEC | 354 | 5.91 |
| AUXHEAT | 4 | IC | 97 | 1.62 |
| AUXHEAT | 5 | NBECIC | 35 | 0.58 |
| CONFIG | 1 | SN(L) | 4573 | 76.33 |
| CONFIG | 2 | SN | 847 | 14.14 |
| CONFIG | 3 | DN | 469 | 7.83 |
| CONFIG | 4 | SN(U) | 88 | 1.47 |
| CONFIG | 5 | IW | 4 | 0.07 |
| DIVMAT | 1 | C | 3385 | 56.5 |
| DIVMAT | 2 | W | 1804 | 30.11 |
| DIVMAT | 3 | TI2 | 363 | 6.06 |
| DIVMAT | 4 | SS | 156 | 2.6 |
| DIVMAT | 5 | C-W | 144 | 2.4 |
| ECHLOC | 1 | NONE | 3860 | 64.43 |
| ECHLOC | 2 | &lt;NA> | 2100 | 35.05 |
| ECHLOC | 3 | UNKNOWN | 15 | 0.25 |
| ECHLOC | 4 | OUT | 10 | 0.17 |
| ECHLOC | 5 | IN | 4 | 0.07 |
| ECHMODE | 1 | NONE | 3860 | 64.43 |
| ECHMODE | 2 | &lt;NA> | 1723 | 28.76 |
| ECHMODE | 3 | X | 391 | 6.53 |
| ECHMODE | 4 | UNKNOWN | 15 | 0.25 |
| ECHMODE | 5 | O | 2 | 0.03 |
| EVAP | 1 | NONE | 2616 | 43.67 |
| EVAP | 2 | BOR | 1970 | 32.88 |
| EVAP | 3 | BE | 794 | 13.25 |
| EVAP | 4 | TI | 225 | 3.76 |
| EVAP | 5 | SILICON | 150 | 2.5 |
| ICANTEN | 1 | NONE | 4555 | 76.03 |
| ICANTEN | 2 | DIPOLE | 1350 | 22.53 |
| ICANTEN | 3 | UNKNOWN | 82 | 1.37 |
| ICANTEN | 4 | MONOPOLE | 3 | 0.05 |
| ICANTEN | 5 | OFF | 1 | 0.02 |
| ICSCHEME | 1 | NONE | 4182 | 69.8 |
| ICSCHEME | 2 | UNKNOWN | 916 | 15.29 |
| ICSCHEME | 3 | HMIN | 799 | 13.34 |
| ICSCHEME | 4 | H2NDHARM | 87 | 1.45 |
| ICSCHEME | 5 | HE3MIN-T | 6 | 0.1 |
| LIMMAT | 1 | C | 3684 | 61.49 |
| LIMMAT | 2 | BE | 927 | 15.47 |
| LIMMAT | 3 | W | 760 | 12.69 |
| LIMMAT | 4 | NONE | 431 | 7.19 |
| LIMMAT | 5 | C-W | 144 | 2.4 |
| PELLET | 1 | NONE | 4180 | 69.77 |
| PELLET | 2 | GP_D | 1010 | 16.86 |
| PELLET | 3 | GAS-FUEL | 782 | 13.05 |
| PELLET | 4 | GP_H | 18 | 0.3 |
| PELLET | 5 | D | 1 | 0.02 |
| PREMAG | 1 | NO | 2481 | 41.41 |
| PREMAG | 2 | YES | 2318 | 38.69 |
| PREMAG | 3 | &lt;NA> | 1192 | 19.9 |
| WALMAT | 1 | IN/C | 1580 | 26.37 |
| WALMAT | 2 | IN | 1464 | 24.44 |
| WALMAT | 3 | W | 904 | 15.09 |
| WALMAT | 4 | C | 731 | 12.2 |
| WALMAT | 5 | SS | 659 | 11 |
| device | 1 | JET | 2652 | 44.27 |
| device | 2 | AUG | 2133 | 35.6 |

(3 more rows not shown)

</details>

## Build

Not built yet. `dataset build` saves the container to the warehouse and records its UUID, checksum and provenance here.
