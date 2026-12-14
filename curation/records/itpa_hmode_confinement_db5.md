---
unique_name: itpa_hmode_confinement_db5
name: ITPA Global H-mode Confinement Database (HDB5.2.3)
checked_by:
- AI (UNVERIFIED)
- Andrej
data_foundry_status:
- 'DF: Yes'
suggestion: 'Yes'
priority: 4
tags:
- AI-Filled (Verify)
- Non-IID (Grouped)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Dated'
- 'Entities: Recur'
original_source: Other
year: '2021'
domain: physics & astronomy
problem_type: Regression
original_data_state: One Table
source_links:
- https://doi.org/10.1088/1741-4326/abdb91
- https://doi.org/10.11578/1814950
- https://datacommons.princeton.edu/discovery/catalog/doi-10-11578-1814950
- https://indico.ukaea.uk/event/449/contributions/1660/attachments/578/978/EPS_proceedings_2026.pdf
v2_path: datasets/_dev/tabarena-v0pt2/itpa_hmode_confinement_db5/dataset.py
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-10-31):** `TBD -> Yes`, priority 4: the ITPA multi-machine H-mode confinement database (DB5.2.3, CC BY 4.0) of measured tokamak discharges, whose thermal energy confinement time the field regresses to project machines not yet built (ITER, SPARC); a split by device mirrors that use, but the target is the ratio of two measured quantities that may ship, and the table sits close to a scaling-law study (SEL-3 to weigh).
- Source: Verdoolaege, Kaye, Angioni, Kardaun, Maslov, Romanelli, Ryter, Thomsen, "The updated ITPA global H-mode confinement database: description and analysis", Nuclear Fusion 61:076006 (2021, https://doi.org/10.1088/1741-4326/abdb91); data on Princeton Data Commons (https://doi.org/10.11578/1814950, CC BY 4.0, one xlsx, one pdf and one doc file, 14 MB). As published: one row per steady-state time slice of an H-mode discharge; after spherical tokamaks are excluded, the standard ELMy H-mode set "Std5 contains 5919 entries across 15 devices", 3,386 of them new in DB5 (Std5new), next to the older releases DB2.8 (1998) and DB4.5 (2004) (Hall, Zhang, Zhang, Angioni, Verdoolaege, EPS 2026 proceedings, linked, read); target the thermal energy confinement time tau_E,th (s), regressed on plasma current, toroidal field, line-averaged density, thermal loss power, major radius, elongation and effective mass; DB5 adds wall and divertor material, heating and isotope (per the run's Assessment; the codebook not read).
- Use case: a design team projects the confinement time of a planned device or scenario from its engineering parameters: scaling laws are "important tools for quantifying, comparing and predicting confinement performance" (Hall et al.), and both papers project ITER (and SPARC); fit direct for predicting an unseen machine, though the projections extrapolate beyond the database; regime grouped by device (SPLIT-3), with the database release (DB2, DB4, DB5) as a temporal alternative.
- Siblings and duplicates: none (grep: tokamak, confinement, H-mode, ITPA). External collections: none found.
- Better data: no new search; found through the gap scout for physics and astronomy.
- Papers and pages: Verdoolaege et al. 2021 (abstract via Crossref: OLS and two robust regressions, an ITER prediction, error bars on the parameters); Hall et al. 2026 (EPS proceedings: OLS on Std2, Std4 and Std5 with R² of 0.96 or more); the IPB98(y,2) scaling (ITER Physics Basis 1999).
- Metric: none found as a ranked criterion (both papers fit log-linear laws and report coefficients, error bars and R²), so the fallback `rmse`, with the scale (the target modelled as log tau_E, scored in seconds or on the log) to settle under MET-3 (MET-1, MET-8). Inputs: none; the device ships as the group.
- Risks for /add-dataset: tau_E,th is the thermal stored energy over the thermal loss power; if both ship, the stored energy and every quantity derived from it (beta, H factors, dimensionless parameters) go, or the task is `Trivial` (SEL-5, TP-4); which subset ships (Std5 or all of DB5) and the filters behind the standard set; about 15 to 20 devices of very different sizes, so a grouped split has few, uneven groups (TP-5 per fold to check); SEL-3: a table built for a scaling law, kept here because the law is used to predict new machines (the curator's call); the codebook is in the doc file.
- Priority: gap + (physics & astronomy has no accepted dataset), use case + (the papers name the projection to new devices), source + (ITPA with a Nuclear Fusion paper, CC BY data), shape + (5,919 standard entries, numeric and categorical, device groups), risk - (a target computed from shipped columns; few devices for a grouped split).

**Assessment (AI, 2026-10-31):** a candidate from the data-scouting run of 2026-10-30/31, not screened yet. Found through the gap scout for physics and astronomy.
- as published: Tokamak H-mode discharge entries (one row per steady-state time slice): the standard ELMy H-mode set Std5 has 5,919 entries from 15 conventional tokamaks (Hall et al., EPS 2026 proceedings, Sec. ...; target: Thermal energy confinement time tau_E,th (s), the quantity the IPB98(y,2) and ITPA20 scaling laws regress; access: open.
- Why: Real measured multi-machine experiments under CC BY 4.0, with a paper-defined regression (the confinement scaling law, used for ITER and SPARC projections); predicting a machine not in the data is the use, so a grouped split by device mirrors it, and the database waves (Std5new = 3,386 entries added in DB5) give a ...
- Adds: The first measured physics-experiment regression; grouped (device) and temporal (database wave) structure; mixed types (device, divertor and wall material, heating method, isotope as categoricals next to numeric engineering parameters)

**Assessment (AI, 2026-11-27):** collection facts set from the data at /add-dataset: `Experimental Results` (measured discharges of 19 tokamaks, set up by each device's programme), `Samples: Over Time` and `Time: Dated` (`DATE` of each shot, 1982 to 2017), `Entities: Recur` (a device has up to 2,652 rows and a shot up to 15 time slices). Split leaf L-PLACE.groups: grouped by device (`UnseenGroup`).

**Assessment (AI, 2026-11-27):** correction to the collection-facts line above: "measured discharges of 19 tokamaks" counts the release (19 devices in the sheet); 13 ship (the DB5 standard set without the spherical tokamaks, ELMy H-mode phases only, `TAUTH` present).

**Assessment (AI, 2026-11-27):** review panel (full): ship after changes (made: `PLTH` replaced by the planned loss power `POHM + PNBI + PICRH + PECRH - PFLOSS`, `PHASE` and `HYBRID` dropped, four sentinel codes read as missing, notes on `Q95`, the published scaling laws and the ASDEX Upgrade targets, "in-sample" in the metric's original); disputed: LEAK-41 (`PLTH`, settled by the mediator's rebuild), USE-5 (the ASDEX Upgrade target), SPLIT-14/SPLIT-36 (JET and ASDEX Upgrade in one test fold); for the curator: issues 1-5. Priority 4: gap +, use case +, source +, shape +, risk - (a quarter of ASDEX Upgrade's targets follow an undocumented rule; two of nine splits train on a fifth of the rows).

**Assessment (AI, 2026-11-30):** answer to the curator's question on issue 1 (a temporal split by campaign): the shot date (`DATE`) is valid on every shipped row but 79 of JT-60U's 100, 1982 to 2017; only JET (1988-2016) and ASDEX Upgrade (1995-2017) run past 2006, D3D ends in 2004, JT-60U in 2006, the other nine tokamaks by 1998. Expanding windows by campaign year from 2002 (seven, training on 51.1% to 89.9%) never test an unseen tokamak: LightGBM (400 trees, seeds 0-2) 0.151 and least squares on the eight IPB98(y,2) logs 0.206 RMSE of ln tau, against 0.539 and 0.350 with whole tokamaks held out (the shipped 9 splits, reproduced) and 0.115 on random rows. The split tree gives `L-PLACE.groups` for the design use case; the choice is put to the curator as issue 6, and issue 1 stays open.

CC (2026-12-01, Andrej): issue 7, `Q95` dropped from the features (option B): "Option B: Drop Q95."

**Assessment (AI, 2026-12-01):** `Q95` dropped (issue 7, B): its `Potential leak, kept on purpose:` note moved to the dropped list of the definition. `dataset check`: 0 errors, 6,014 rows, 56 features (57 before), 9 splits (3 device folds x 3 repeats), the two group warnings as before (`groups_test_groups_few`, 4-5 of 13 tokamaks per test fold; `groups_largest_share_high`, JET 44%). RMSE of ln tau on the 9 shipped splits: LightGBM (400 trees, mean of seeds 0-2) 0.546 without `Q95` (0.549 in a second run) against 0.539 with it, within about one seed sd (0.012 to 0.016); with JET in test 0.60 to 1.12; random rows 0.116 against 0.115; least squares on the eight scaling logs 0.350 (no `Q95` in it). Task probe on all 9 splits: best family random forest 0.474 with `Q95`, LightGBM 0.480 without (skill +0.792 and +0.788, dummy 1.078); flags none before, `no_spread` after.

**Assessment (AI, 2026-12-01):** answer to the curator's question on issue 6 (temporal drift, and whether the device split rescues the task), measured on the 56 shipped features (RMSE of ln tau; LightGBM 400 trees, seeds 0-2; least squares on the eight IPB98(y,2) logs). Within a machine the scaling residual at fixed engineering parameters falls from 2011 on JET (-0.070 against +0.017 to +0.089 before) and from 2005 on ASDEX Upgrade (-0.054 and -0.063 against +0.019 and +0.057), about -0.06 per decade; forward training on a machine's earlier campaigns scores its later ones 0.115 to 0.224 (LightGBM) against 0.091 to 0.109 for training of the same size from any year (least squares 0.166 to 0.238 against 0.161 to 0.198). The device folds do not separate time: in 5 of the 9 shipped splits, 28% to 34% of the training rows are later than every test row. The six machines started from 1994 on, held out and trained on 1,008 rows of the older machines, score 0.325 (least squares) and 0.379 (LightGBM, seed sd 0.019) with rows before 1994 only, against 0.262 and 0.317 with rows of any year: training on later rows flatters by about 0.06, both models alike. On the current features: device split 0.350 / 0.546, campaign-year windows 0.206 / 0.151. Recommended: keep whole tokamaks and write the measured drift and leak into the time basis; issue 6 stays open.

CC (2026-12-09, Andrej): issue 1, the released `TAUTH` ships on every row, ASDEX Upgrade's 523 departing rows included (option A, as implemented): "After gaining more insights into te task it is clear that we should go with a greouped split. Also, we keep the released value because we trust the source."

CC (2026-12-09, Andrej): issue 2: the declared split (grouped on `device`, 3 folds x 3 repeats, JET and ASDEX Upgrade never in one test fold, each repeat holding JET out once) is checked: "Option B: JET and ASDEX Upgrade apart." Both group warnings (`groups_test_groups_few`, `groups_largest_share_high`) are accepted with this split.

CC (2026-12-09, Andrej): issue 3, the planned loss power `P_loss_planned` replaces `PLTH` (option A, as implemented).

CC (2026-12-09, Andrej): issue 4, the row selection is kept as built with its anomaly noted; no question to the database contacts (option A, as implemented).

CC (2026-12-09, Andrej): issue 5: the declared metric (`rmse` on ln tau, origin `source`, citing Hall et al.) is checked (option A, as implemented).

CC (2026-12-09, Andrej): issue 6, whole tokamaks held out, the time basis unchanged (option A0, as implemented): "Since the use case exlicitly asks for the grouped split we follow it and note that there is no real leak under the grouped split, it seems like you overindexed on the performance change, which is not even that high."

**Assessment (AI, 2026-12-09):** issue 2 B applied: a `_make_splits` override assigns JET and ASDEX Upgrade to two different folds per repeat and deals the other 11 devices, largest first, in rounds of three in a seeded random order; the 9 training sides all differ. `dataset check`: 0 errors, 6,014 rows, 56 features, 9 splits (3 x 3), the two group warnings accepted. Training shares 46.9% to 47.5% with JET in test, 55.6% to 56.2% with ASDEX Upgrade, 96.6% to 96.9% with neither (19% and 20% before on two splits); 3 to 5 devices and 185 to 3,193 rows per test fold. RMSE of ln tau on the new folds (before: the random device folds): training mean 1.092 (1.078), least squares on the eight IPB98(y,2) logs 0.296 (0.350), LightGBM 400 trees mean of seeds 0-2 0.608 (0.546, seed sd 0.013), published IPB98(y,2) / ITPA20 0.247 / 0.240 (0.299 / 0.304), least squares fitted on all rows 0.237 (0.220); with JET in test LightGBM 1.03 to 1.12 and least squares 0.24 to 0.31; random rows 0.116. Task probe on the 9 splits: LightGBM 0.549, linear 0.555, random forest 0.578, dummy 1.092, flags `no_spread` and `unstable`; group probe R^2 per row across groups: linear 0.46, LightGBM 0.28, random forest 0.20.

**Assessment (AI, 2026-12-09):** answer to the curator's discuss mark on the declared split (test sizes too different; which split is most realistic for the use case), opened as issue 8; the split stays as implemented (issue 2 B) until it is decided, and the CC line of issue 2 that calls it checked is reopened by this mark. Measured (RMSE of ln tau, mean over splits; LightGBM 400 trees, mean of seeds 0-2; least squares on the eight IPB98(y,2) logs; training mean): implemented 3 x 3 folds 185 to 3,193 test rows, training 46.9% to 96.9%, 9 training sides, 0.296 / 0.606 / 1.092; one machine out, all 13: 2 to 2,652 rows, 55.9% to 99.97%, 13 sides, 0.387 / 0.427 / 1.171; one machine out, the 9 machines with 33 rows or more tested: 45 to 2,652 rows, 55.9% to 99.3%, 9 sides, 0.304 / 0.433 / 0.998; folds of equal size are not reachable with whole machines: the most even is JET, ASDEX Upgrade, the other 11 (2,652, 2,133, 1,229 rows; the next partitions move only TFTR's 2 rows), 0.292 / 0.704; each machine on the machines smaller than it by major radius (training 30% or more, TFTR's 2 rows not tested): 5 splits, 39.6% to 98.3%, 0.362 / 0.509; the implemented folds with each test device weighted equally: 0.453 / 0.543. Recommended: one machine out with the 9 machines of 33 rows or more tested.

CC (2026-12-09, Andrej): the declared split (JET and ASDEX Upgrade always in training; leave one group out over the other 11 machines, the four smallest pooled; 8 splits) is checked, G (review issue 8): "Could the right split be to use always keep JET & ASDEX in train, while doing leave group out validation on the rest while grouping few row machines into one? Add this as an option and also go ahead with directly implementing it and writing a comment on the issue why we choose it". Every projection of a planned machine is fitted with JET and ASDEX Upgrade in its data, so they always train and the score comes from machines never seen (39 to 431 test rows, training 92.8% to 99.4%); it replaces the 3 x 3 folds of issue 2 B. The four warnings (`groups_test_groups_few`, `groups_largest_share_high`, `splits_rows_never_tested`, `splits_dimensions_off_protocol`) are accepted with this split.

**Assessment (AI, 2026-12-09):** issue 8 G applied: `_make_splits` holds out, largest first, ASDEX (431 rows), D3D (388), JT60U (100), PDX (97), JFT2M (70), PBXM (59), CMOD (45) and COMPASS, TCV, TDEV and TFTR pooled (39), with JET and AUG in every training side; 1 x 8 splits, 8 distinct training sides, training 92.8% to 99.4%, 4,785 rows (79.6%) never tested. `dataset check`: 0 errors, 0 warnings (4 accepted), 6,014 rows, 56 features, 8 splits. RMSE of ln tau, mean over the 8 splits (before: the 3 x 3 folds of issue 2 B): training mean 1.103 (1.092), least squares on the eight IPB98(y,2) logs 0.385 (0.296), LightGBM 400 trees mean of seeds 0-2 0.425 (0.608, seed sd per split 0.003 to 0.024), published IPB98(y,2) / ITPA20 0.268 / 0.284 (0.247 / 0.240), least squares fitted on all rows 0.286 (0.237); least squares ahead on 4 of 8. Per test group least squares 0.120 (CMOD) to 0.756 (the four smallest), LightGBM 0.247 (JT60U) to 0.943 (the four smallest). With the four smallest always in training instead (7 splits, for comparison): 0.973 / 0.332 / 0.351. `PLTH` against the planned power on the 8 splits: least squares 0.339 / 0.385 (none 0.379), LightGBM 0.432 / 0.425 (none 0.403). Task probe on the 8 splits: LightGBM 0.427, random forest 0.432, linear 0.580, dummy 1.103, flags `no_spread` and `unstable`; group probe R^2 per row across groups: random forest 0.67, LightGBM 0.66, linear 0.40.

CC (2026-12-12, Andrej): verdict ship; every review issue is resolved, the definition stays as built (ln of the released `TAUTH` scored by RMSE, 6,014 time slices of 13 tokamaks, 56 features, JET and ASDEX Upgrade in every training side and the other 11 tokamaks held out once, the four smallest pooled, 1 x 8 splits).

CC (2026-12-12, Andrej): issue 9, the auxiliary heating power only (option B): `P_aux_net` = `PNBI + PICRH + PECRH - PFLOSS` replaces the loss power with the measured Ohmic power in it, `POHM` is dropped, and the 23 COMPASS and TCV rows with no auxiliary heating go; the four machines with fewest rows pooled are now C-Mod, COMPASS, TdeV and TFTR: "Option B: Auxiliary heating power only."

CC (2026-12-12, Andrej): issue 10, a JET-out split added (option B): ASDEX Upgrade alone trains in every split and is never tested, JET is held out like the other machines (1 x 8 splits); the four accepted warnings are restated for this split: "Option B: Add a JET-out split."

**Assessment (AI, 2026-12-12):** issues 9 B and 10 B applied. 5,991 rows of 12 tokamaks (23 rows without auxiliary heating dropped, TCV gone), 55 features (`POHM` and `P_loss_planned` out, `P_aux_net` in), 1 x 8 splits: JET 2,652, ASDEX 431, D3D 388, JT-60U 100, PDX 97, JFT-2M 70, PBX-M 59 and the pooled C-Mod, COMPASS, TdeV, TFTR 61 test rows, training 55.7% (JET) and 92.8% to 99.0%, ASDEX Upgrade's 2,133 rows (35.6%) never tested. `dataset check`: 0 errors, 0 warnings, the 4 accepted warnings restated. RMSE of ln tau, mean of the 8 splits (LightGBM 400 trees, mean of seeds 0-2, seed sd 0.004 to 0.054 per split): training mean 1.079, least squares on the eight IPB98(y,2) logs with `P_aux_net` 0.373, LightGBM 0.461, published IPB98(y,2) / ITPA20 with `P_aux_net` 0.273 / 0.280, least squares fitted on all rows 0.277, LightGBM on 3 random-row folds 0.125; least squares ahead on 4 of 8, LightGBM below the training mean on 8 of 8; JET's split 1.334 / 0.199 / 1.079, the other 7 1.043 / 0.398 / 0.373. `PLTH` in place of `P_aux_net`: least squares 0.293, LightGBM 0.459 (no power 0.380 / 0.453). Issue 1's recompute of ASDEX Upgrade's 523 targets in training: least squares 0.378 against 0.373, LightGBM 0.453 against 0.461 (JET's split 0.948 against 1.079). Time: in 5 of 8 splits 67% to 97% of the training rows are later than every test row (JET's 3%); training only on rows up to the test machine's last date (7 splits, PDX skipped) gives least squares 0.26 against 0.36 and LightGBM 0.52 against 0.48. Task probe on all 8 splits: LightGBM 0.403, random forest 0.431, single feature 0.564, linear 0.595, dummy 1.079, flags `no_spread` and `unstable`; group probe R^2 per row across groups: linear 0.55, LightGBM 0.43, random forest 0.15 (IID LightGBM 0.98); leak probe: best single feature `AREA` (R^2 -0.14 across devices), no exact feature copies across the split; dtypes probe: 0 of 55 columns flagged.

CC (2026-12-12, Andrej): the declared metric (RMSE of ln tau, the source's: the scaling fit's RMSE on the log of the thermal confinement time) is checked.

## Review

**Outcome:** added. The PPPL release (CC BY 4.0, 2021) of the ITPA global H-mode confinement database DB5.2.3: 5,991
steady time slices of ELMy H-mode discharges with auxiliary heating from 12 conventional tokamaks (the DB5 standard set
without the spherical tokamaks), the natural log of the thermal energy confinement time as the target (the released
`TAUTH`), 55 engineering and operating parameters as features, the auxiliary heating power net of fast-ion losses as
the power (issue 9 B), scored by RMSE on ln tau, the scale the scaling laws are fitted and quoted on. ASDEX Upgrade
trains in every split and is never tested; each of the other 11 tokamaks is held out once, JET included (issue 10 B),
the four with fewest rows (C-Mod, COMPASS, TdeV, TFTR) pooled (1 x 8 splits, 61 to 2,652 test rows, training 55.7% on
JET's split and 92.8% to 99.0% on the others). Issues 1-10 are decided (2026-12-01, 2026-12-09 and 2026-12-12): it
ships with the released targets, `PLTH` out, the selection as built, the `source` metric label, the time basis as it
was, `Q95` dropped, the auxiliary heating power with `POHM` and the 23 rows without auxiliary heating dropped, and
the split of issue 8 G with JET's split added by issue 10 B.

```text
Verdict: ship after changes (made).
Validity: SEL-2 holds; USE-1 holds (fit approximate, as stated); USE-5: the released targets ship, ASDEX Upgrade's
  525 departing rows noted (issue 1, decided);
  LEAK-41 triggered by `PLTH` and by the measured `POHM` in the loss power, fixed (the auxiliary heating power only,
  issue 9 B); LEAK-10 triggered by `PHASE` and `HYBRID`, fixed (dropped, as `ELMTYPE`); LEAK-10 weak for `Q95`,
  dropped (issue 7);
  SPLIT-36 / SPLIT-4 hold (whole devices held out, issue 6); ASDEX Upgrade always in training, the other 11 devices
  held out once, JET included, the four with fewest rows pooled (issues 8 G and 10 B); 2,133 rows never tested,
  accepted (inside the tested size range).
Value: TP-4 does not apply: IPB98(y,2) and ITPA20 were fitted on these devices (oracle OLS 0.277 vs 0.373 per split);
  LightGBM beats the training mean on 8 of 8 splits; JET's split parts the families (least squares 0.20, LightGBM
  1.08); LightGBM R^2 0.98 on random-row folds against -0.40 on the 8 device splits (group probe).
Quality: CLEAN-14 sentinels fixed; MET-2 wording fixed; EV-6 JET-fold sentence fixed.
Weighed: real field task +, the size direction scored on JET +, 36% of rows never scored -, 8 splits -.
For the curator: nothing open.
```

The shipped definition (RMSE of ln tau on the 8 shipped splits, untuned, lower is better; one run on 2026-12-12 on the
splits of issue 10 B, LightGBM 400 trees the mean of seeds 0 to 2 with row and column subsampling, seed sd 0.004 to
0.054 per split; the formulas and the least-squares fit are deterministic; the random-row line is 3 random-row folds;
in brackets the 8 splits of issue 8 G with `P_loss_planned`, used from 2026-12-09 to 2026-12-12):

| Model | RMSE |
|---|---|
| training mean | 1.079 (1.103) |
| least squares on the 8 IPB98(y,2) logs (current, field, density, auxiliary heating power, major radius, elongation, inverse aspect ratio, mass) | 0.373 (0.385) |
| LightGBM, all features | 0.461 (0.425) |
| published IPB98(y,2) / ITPA20 formulas with the auxiliary heating power (outside information, see the notes) | 0.273 / 0.280 (0.268 / 0.284) |
| LightGBM, random rows instead of devices (3 random-row folds) | 0.125 (0.116) |

`dataset check` (2026-12-12, 55 features): 0 errors, 0 warnings, 4 warnings accepted (`groups_test_groups_few`,
`groups_largest_share_high`, `splits_rows_never_tested`, `splits_dimensions_off_protocol`). Probes (2026-12-12, the 8
splits): no exact feature copy across the split (0 of 3,858 test rows), best single feature `AREA` (R^2 -0.14 across
devices), 1-NN R^2 -2.25 on the closest tenth. Task probe: LightGBM 0.403, random forest 0.431, linear 0.595, dummy
1.079, flags `no_spread` and `unstable`. Group probe: R^2 per row across groups linear 0.55, LightGBM 0.43, random
forest 0.15.

**Main points:** All ten issues are decided. The released ASDEX Upgrade targets ship (1, A), `PLTH` stays out (3, A,
whose planned loss power issue 9 replaced), the selection is kept with its anomaly noted (4, A), the metric keeps its
`source` label (5, A), whole tokamaks stay held out with the time basis unchanged (6, A0), `Q95` is dropped (7, B), the
power is the auxiliary heating power with `POHM` and the 23 rows without auxiliary heating dropped (9, B), and ASDEX
Upgrade trains in every split while the other 11 tokamaks are held out once, JET included, the four with fewest rows
pooled (8, G with 10, B). Verdict ship (2026-12-12); nothing open.

**Record judgment:** valid. The record fields agree with the definition. The collection-facts line of 2026-11-27 said
"19 tokamaks"; that counts the release, and 13 ship: a correction line is added below it.

**Issues for Andrej:**

1. **Keep the released ASDEX Upgrade targets, or recompute them by the codebook's formula?**

   * **Problem:**
     - On 523 of ASDEX Upgrade's 2,133 rows (24.5%) and 2 of JT-60U's, the released `TAUTH` departs from the
       codebook's own definition WTH/PLTH, thermal stored energy over thermal loss power (median ratio 1.08, range 0.67 to 1.48); every other row agrees within 1%.
     - The departing rows cluster by campaign: 92% of 1998, all of 1999 and all of 2017; no documented denominator
       reproduces them, and all rows share one update date.
     - The definition ships the released value and says so in its notes[^i1-use5].
   * **Effect on the task:** about 9% of the rows; whenever ASDEX Upgrade is in test (3 of 9 splits), part of the
     score measures that undocumented rule. The median shift is about 0.08 in ln tau, against the least-squares
     baseline's 0.350 (outcome table).
   * **Experiments:** a log-linear fit on ASDEX Upgrade's consistent rows, predicting the departing rows (column
     auditor):

     | Target compared against | RMSE | Bias |
     |---|---|---|
     | released `TAUTH` | 0.267 | +0.078 |
     | ln(WTH/PLTH), the codebook's formula | 0.213 | -0.014 |

   * **Consistency:** a label whose construction is undocumented may ship with `fit="approximate"` and a note naming
     the gap; `fit` is already approximate. No earlier dataset recomputed a released target from its parts.
   * **Panel:** the advocate and the critic both end at A plus a question to the ITPA contacts (D); the column auditor
     recommends B, since the codebook defines the quantity. The released value is what ITPA20 was fitted on, and an
     undocumented device correction (fast ions, radiation) explains the clustering as well as a stale value does.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Released value (implemented) | ships `TAUTH` as published, with the note | the owners' value; what ITPA20 was fitted on | 525 rows follow an undocumented rule |
     | B | Codebook formula | target ln(WTH/PLTH) on every row; changes 525 rows | the documented quantity; agrees better with ASDEX Upgrade's own consistent rows | our recomputation of a published label; a correction the owners made would be undone |
     | C | Drop the 525 rows | removes the departing rows | every label follows one rule | loses 9% of the rows and two ASDEX Upgrade campaigns entirely |
     | D | A and ask | A now; one question to the ITPA database contacts on the 1998-99 and 2017 values; switch to B if they confirm a stale value | no change on a guess; settled by the source | open until they answer |

   * **Recommendation:** D: the shift is small, the evidence for B is indirect, and the owners can settle it; take B if
     they confirm the codebook value. **Decision:** A, B, C or D?

   **Notes for the AI:** on B, in `_clean` set `log_tau_th = log(WTH / PLTH)` on every row (read `WTH` and `PLTH`
   before they are dropped), rewrite the target bullet and the anomaly in `curation_comments`, and add a CC line. On
   C, drop rows where `abs(TAUTH / (WTH / PLTH) - 1) > 0.01` and update the row counts. On D, draft the question with
   issue 4's (the Std5 selection) for Andrej to send; nothing changes in the definition. Re-run `dataset check` and
   the task and group probes after B or C.

   [^i1-use5]: **USE-5** (Must): "Check how the source built its label before accepting it. [...] A label from a
     named publication whose construction is undocumented (the quantity, its scale or the rule that sets it) and cannot
     be checked may ship with `fit="approximate"` and a note naming the gap; decide the details case by case."

   **Andrej (2026-11-30, discuss):** If there are campaign differences like that, why don't we use a temporal split by
   campaign?

   **Answer (AI, 2026-11-30):**

   - Asked: why the split holds out whole tokamaks rather than splitting by campaign, given that the departing ASDEX
     Upgrade targets cluster in campaigns.
   - What the data has on time: every row has its shot date (`DATE`, dropped as a feature), 1982 to 2017. The 79
     JT-60U rows have no valid date. The release has no campaign column. A device's hardware era (`DIVNAME`: ASDEX
     Upgrade DIV-I to DIV-IId, JET MARK0 to ILW) and the database release flags (DB2, DB3, DB4) come closest.
   - Which tokamaks span how long: only JET (1988-2016, 19 years with rows) and ASDEX Upgrade (1995-2017, 20 years)
     run past 2006. D3D runs 1987-2004 and JT-60U 1994-2006. The other nine tokamaks hold 1 to 6 years each, and five
     of them a single year or two. Every tokamak but ASDEX Upgrade, JET, D3D and JT-60U ends by 1998.
   - A split by campaign year is possible: expanding windows on the shot date (2002, 2003, 2004-2010, 2011-2012,
     2013-2014, 2015, 2016-2017) train on 51.1% to 89.9% of the rows. But no test window holds a tokamak missing
     from its training side. Before 2002 too few rows lie earlier (46.0% before 2000). D3D is tested only up to 2004
     and the dated JT-60U rows up to 2006, so from 2011 on only ASDEX Upgrade and JET are tested. So the split tests a later campaign on ASDEX Upgrade and JET,
     machines it has trained on. The use case is a machine not yet built.
   - Measured with the review's models and seeds (LightGBM 400 trees, seeds 0-2; least squares on the eight
     IPB98(y,2) logs) in the table of issue 6: by campaign year, LightGBM scores 0.151 and least squares 0.206. Holding
     out whole tokamaks, they score 0.539 and 0.350. The year split comes close to the random-row score (0.115), and it
     reverses the ranking: LightGBM beats the scaling law by recalling the device.
   - It does not settle this issue. Under the year split the 1998-99 rows (404 of the 523) train the model and the
     2016-17 rows (100) are scored in the newest window. The undocumented rule stays in the label either way. LightGBM
     on the departing ASDEX Upgrade rows: 0.420 to 0.461 on the three device splits with ASDEX Upgrade in test, 0.203
     on the 100 of 2016-17 in the newest year window.
   - Tree walk[^i1-tree]: Experimental results, "what does the model meet in use?" A machine the data does not contain
     leads to the place step, and 13 tokamaks are enough to hold out, so the leaf is `L-PLACE.groups`, as shipped. A
     later campaign on a machine the data contains is the tree's other branch ("later samples"). It fits a device
     team projecting its own next campaign, not the design use case. The time basis already names it as untested.
   - The choice of split is a new decision: issue 6. This issue (the released targets against the codebook's formula)
     stays open, with its options as they were.

   [^i1-tree]: **SPLIT-36** (Should): walk the split decision tree from the record's collection type. Its rule for a
     use case that meets both: "A use case that meets both another place and a later time takes the place step; its
     time basis names the later time as untested."

   **Andrej (2026-12-09, ok):** After gaining more insights into te task it is clear that we should go with a greouped
   split. Also, we keep the released value because we trust the source.

   **Resolved (2026-12-09, Andrej):** A, as implemented. The released `TAUTH` ships on every row, the 523 departing
   ASDEX Upgrade rows and the 2 JT-60U rows included, with the anomaly in the notes; `fit` stays approximate. No
   question goes to the database contacts. The split stays grouped by tokamak (issue 6). Nothing changes in
   `dataset.py` for this issue.

2. **Keep JET and ASDEX Upgrade in different test folds?**

   * **Problem:**
     - JET (2,652 rows, 44%) and ASDEX Upgrade (2,133, 35%) hold 79% of the rows, and the random group folds put both
       in the test fold of 2 of the 9 splits.
     - Those two splits train on 1,159 and 1,217 rows (19% and 20%), and a third (JET alone in test) on 48%; no
       grouped dataset has shipped a training side below about 56%[^i2-split14].
     - Both bundle warnings (`groups_test_groups_few`, `groups_largest_share_high`) follow from the 13 real devices
       and are accepted with this decision.
   * **Effect on the task:** the two splits test extrapolation from small machines with no large device in training,
     harsher than a design projection, which always has JET and ASDEX Upgrade in its fit. Least squares stays ahead of
     LightGBM on both (table below).
   * **Experiments:** per shipped split, on the shipped definition (the outcome table's run):

     | Split | Test devices | Train rows (share) | Least squares | LightGBM |
     |---|---|---|---|---|
     | 0/2 | CMOD, D3D, JET, PBXM | 2,870 (48%) | 0.228 | 1.135 |
     | 1/2 | AUG, JET, PBXM, TCV | 1,159 (19%) | 0.251 | 0.626 |
     | 2/1 | AUG, JET, TDEV, TFTR | 1,217 (20%) | 0.264 | 0.609 |
     | the other 6 | 4-5 small devices, AUG among them in 0/0 | 3,788 to 5,724 (63% to 95%) | 0.240 to 0.580 | 0.284 to 0.537 |

   * **Consistency:** heart_disease, huesken_sirna_efficacy, airfoil_self_noise, sat11_hand_algo_runtime,
     online_shoppers and sendy accepted the same two warnings; their texts give the training share when the large
     group is in test (56% to 63%), which here is 19% to 48%. `Grouping` has no fold option; other definitions
     override `_make_splits`.
   * **Panel:** Everyone accepts A. The critic and the blind reviewer prefer B. The split auditor recommends A with
     a note and calls B the mild fix. The precedent checker takes B if the split code can express it, otherwise A. All
     rule out C, since devices of 2 to 16 rows would score as whole folds.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Random group folds (implemented until 2026-12-09) | 3 x 3 random device folds; `splits_comment` names the two splits on 19-20%; both warnings accepted | no custom code; the framework's assignment | two of nine scores come from training on a fifth of the rows, with no precedent |
     | B | JET and ASDEX Upgrade apart (implemented until 2026-12-09) | a `_make_splits` override that never puts both in one test fold; each repeat holds JET out once; both warnings accepted | every split trains on about 44% or more; each split resembles a projection with a large machine in the fit | custom split code; the assignment is constrained, not random |
     | C | Leave one device out | 13 folds, 1 repeat | each device tested once | folds of 2 to 16 rows dominate a per-split mean; JET alone sets a per-row one |

   * **Recommendation:** B: it removes the one departure from precedent at the cost of a small override, and the
     ranking is unchanged; A is acceptable with its note. **Decision:** A, B or C?

   **Notes for the AI:** on B, override `_make_splits` in `dataset.py`: per repeat, assign JET and AUG to two
   different folds (rotating which fold, seeded), then fill the folds with the other 11 devices at random toward
   equal row counts; keep 3 folds x 3 repeats; state the rule and the training shares in `splits_comment` and
   `task_summary.split`; accept both warnings with the reason (13 real devices, holding one out is the use case,
   rows per test fold, signal across groups: random forest 0.39, LightGBM 0.43 per row). On A, add the two splits
   and their training shares to `splits_comment` and accept both warnings with the same reason. Re-run
   `dataset check` and the group and task probes.

   [^i2-split14]: **SPLIT-14** (Must), written for temporal windows and applied here by its reason (critic, split
     auditor): "Every window trains on at least 50% of the data. A window under 50% is the curator's exception for
     that dataset, down to 30% and never below." **SPLIT-36** (Should): the split is decided by walking the decision
     tree from the record's collection type; here `L-PLACE.groups`, held-out devices.

   **Andrej (2026-12-09, change):** Option B: JET and ASDEX Upgrade apart.

   **Resolved (2026-12-09, Andrej):** B. `dataset.py` overrides `_make_splits`: per repeat (seed 4267 + repeat), JET
   and ASDEX Upgrade go to two different folds drawn at random, and the other 11 devices, largest first, are dealt in
   rounds of three, one to each fold in a random order per round; 3 folds x 3 repeats, each repeat holds JET out once,
   and the 9 training sides all differ. `splits_comment` and `task_summary.split` state the rule and the training
   shares; both group warnings are accepted in `accepted_check_warnings` (13 real devices, holding one out is the use
   case, 3 to 5 devices and 185 to 3,193 rows per test fold, the signal across groups; JET a real machine). Every model
   figure of the notes was measured again on the new folds (the `Q95` and `PHASE` figures are dated to the old folds).
   `dataset check`: 0 errors, 0 warnings (the 2 group warnings accepted), 6,014 rows, 56 features, 9 splits. The three
   JET splits train on 46.9% to 47.5% of the rows: under SPLIT-14's 50%, applied here by its reason, and above its
   30% floor, as option B stated ("about 44% or more"). Per split, RMSE of ln tau (LightGBM 400 trees, mean of seeds
   0-2, seed sd 0.013):

   | Split | Test devices | Train rows (share) | Least squares | LightGBM |
   |---|---|---|---|---|
   | 0/0 | CMOD, JT60U, PBXM | 5,810 (96.6%) | 0.272 | 0.345 |
   | 0/1 | COMPASS, D3D, JET, PDX, TDEV | 2,851 (47.4%) | 0.237 | 1.116 |
   | 0/2 | ASDEX, AUG, JFT2M, TCV, TFTR | 3,367 (56.0%) | 0.298 | 0.276 |
   | 1/0 | ASDEX, JET, PDX, TCV, TFTR | 2,821 (46.9%) | 0.309 | 1.034 |
   | 1/1 | COMPASS, JT60U, PBXM, TDEV | 5,829 (96.9%) | 0.360 | 0.467 |
   | 1/2 | AUG, CMOD, D3D, JFT2M | 3,378 (56.2%) | 0.265 | 0.420 |
   | 2/0 | AUG, CMOD, D3D, PDX, TDEV | 3,341 (55.6%) | 0.252 | 0.430 |
   | 2/1 | ASDEX, JET, PBXM, TCV, TFTR | 2,859 (47.5%) | 0.284 | 1.031 |
   | 2/2 | COMPASS, JFT2M, JT60U | 5,828 (96.9%) | 0.387 | 0.350 |
   | mean | | | 0.296 (0.350 before) | 0.608 (0.546 before) |

   Least squares stays ahead of LightGBM. With JET in test and ASDEX Upgrade in training, LightGBM scores 1.03 to
   1.12, near the training mean of those splits (1.18 to 1.28); the old random folds had one such split (0/2, 1.135).
   Issue 8 G replaced this split on 2026-12-09: JET and ASDEX Upgrade now train in every split and are never tested.

3. **Replace `PLTH` by the planned loss power, or simply drop it?**

   * **Problem:**
     - `PLTH`, the target's denominator, carries dW/dt, the rate of change of the stored energy measured in
       the discharge: `PLTH` plus the codebook's dW/dt
       term equals the heating sum minus `PFLOSS` to 0.4% on every device, so it cannot be a feature[^i3-leak41].
     - The definition now ships the planned loss power `P_loss_planned = POHM + PNBI + PICRH + PECRH - PFLOSS`, the
       scaling laws' power without the measured part; its parts also ship.
   * **Effect on the task:** trees are indifferent; a linear model needs the sum to recover the scaling law's power
     term.
   * **Experiments:** the shipped features with the power column swapped, RMSE of ln tau on the 9 shipped splits
     (the outcome table's run; LightGBM the mean of seeds 0 to 2, seed sd 0.012 to 0.014):

     | Power input | Least squares, 8 scaling logs | LightGBM, all features |
     |---|---|---|
     | `PLTH` (as built) | 0.309 | 0.538 |
     | planned loss power (implemented) | 0.350 | 0.539 |
     | no power column | 0.414 | 0.526 |

   * **Consistency:** noaa_afsc_bottom_trawl_survey_cpue, fremtpl2, frempl and msha dropped the realised denominator
     and kept the part known at the start as its own column (frempl's length to 31 December), as A does.
   * **Panel:** the advocate proposed the replacement and the critic accepted it; the critic's first remedy was a
     plain drop, since the parts already ship.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Planned loss power (implemented) | `PLTH` out, `P_loss_planned` in | keeps the scaling law's input; the remedy the rule names | a column we build |
     | B | Plain drop | `PLTH` out, nothing added | minimal features; no column of our own | a linear model must rebuild the sum from its parts |

   * **Recommendation:** A: it is the rule's own remedy and keeps the field's input. **Decision:** A or B?

   **Notes for the AI:** on B, remove `P_loss_planned` from `NUMERIC_FEATURES` and `_clean`, the "Added" bullet and
   the "planned loss power" wording in `task_summary.known`, `changes` and the baselines note (keep the gain numbers
   in the `PLTH` bullet); re-run `dataset check` and the task probe.

   [^i3-leak41]: **LEAK-41** (Must): "A column the task uses as a weight (the metric's row weight, the training
     weight, a rate target's denominator) whose value is set or cut after the prediction point is never a model input,
     whatever it scores"; a part known at the start ships as its own column.

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A, as implemented: `PLTH` stays out and `P_loss_planned` ships. Its gain figures
   in the notes are measured again on the folds of issue 2 B: least squares 0.275 with `PLTH`, 0.296 with the planned
   power, 0.361 with none; LightGBM 0.607, 0.608, 0.610.

4. **Ask the database contacts how the source's Std5 set was selected?**

   * **Problem:**
     - The source's paper (Hall and co-authors, 2026) counts 5,919 entries in 15 devices for their ELMy Std5; the
       definition's selection gives 6,014 rows in 13 devices, and no combination of the release's flags tried
       reproduces the source's count[^i4-prov13].
     - The source's 15 devices come back only if ELM-free rows are kept as well (they add T-10 and TUMAN-3M),
       although the source says it keeps ELMy rows only.
   * **Effect on the task:** the shipped rows differ from the source's set by about 100 rows and two small devices;
     the task and split do not change.
   * **Experiments:** claim auditor, row counts of other selections:

     | Selection | Rows | Devices |
     |---|---|---|
     | DB5 standard, no spherical, ELMy, `TAUTH` present (implemented) | 6,014 | 13 |
     | the same with ELM-free phases | 7,273 | 15 |
     | ELMy without the `TAUTH` filter | 6,028 | 13 |
     | ELMy with spherical tokamaks | 6,250 | 16 |
     | ELMy without Ohmic-only heating | 5,957 | 12 |

   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep, noted (implemented) | the selection as built; the anomaly in the notes | the source's selection as far as the flags allow | the source's exact set unknown |
     | B | Keep and ask | A, plus this question in issue 1's message to the contacts | one message settles both; no change on a guess | open until they answer |

   * **Recommendation:** B if issue 1 is decided D. Otherwise A, since a question sent for this alone is not worth
     it. **Decision:** A or B?

   **Notes for the AI:** on B, add the Std5 question (which flags give 5,919 entries in 15 devices) to the draft of
   issue 1's message; no definition change.

   [^i4-prov13]: **PROV-13** (Must), cited by the mediator as a weighing call here: "check whether the origin has
     the clean data before keeping the damage or retiring the dataset, and repair or rebuild from the origin when it
     has them." The shipped selection is not damaged, only unconfirmed against the source's count.

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A, as implemented: the selection ships as built (6,014 rows, 13 devices), the
   anomaly against the source's 5,919 entries stays in the notes, and no question goes to the database contacts.

5. **Label the metric's origin `source` or `fallback`?**

   * **Problem:**
     - The source's paper reports RMSE of its log-linear fits next to R², so the source gives more than one
       criterion[^i5-met5].
     - Both labels give the same score: `rmse` on ln tau.
   * **Effect on the task:** none on the score; only the label and the reason the page shows change.
   * **Consistency:** open_soil_spectral_library kept `source` for the source's fitting criterion (RMSE); gallstone
     and heart_disease took `fallback` where several metrics stood side by side.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | `source` (implemented) | `Metric.source("rmse", ...)` citing Hall et al. | RMSE on ln tau is the source's own fitting criterion and error | the source's RMSE is in-sample, not a held-out score (now said in `original`) |
     | B | `fallback` | `Metric.fallback("rmse", ...)` | no claim that the source ranks by it | the same score under a weaker label |

   * **Recommendation:** A, following open_soil_spectral_library. **Decision:** A or B?

   **Notes for the AI:** on B, change `Metric.source` to the fallback form with a reason ("the source reports RMSE and
   R² of in-sample fits") and re-run `dataset check`.

   [^i5-met5]: **MET-5** (Should): "A paper's metric is the source's metric only when it is one deliberate choice
     [...] A paper that reports several metrics side by side [...] without naming the one that decides has no unique
     original: declare the fallback." The R² of a least-squares fit is its RMSE rescaled by the target's spread
     (precedent checker), which is the case for A.

   **Andrej (2026-12-09, ok):** As implemented (A).

   **Resolved (2026-12-09, Andrej):** A, as implemented: `Metric.source("rmse", ...)` citing Hall et al., with
   "in-sample" in its original; the record carries the CC line "the declared metric (...) is checked".

6. **Hold out whole tokamaks, or split by campaign year?**

   * **Problem:**
     - Every row but 79 JT-60U rows carries its shot date (1982 to 2017), so a split by campaign year can be built.
     - Windows that train on half the rows or more start in 2002, when only ASDEX Upgrade, JET, D3D (to 2004) and
       JT-60U (to 2006) still have shots, all four also in training.
     - Such a split tests later campaigns of machines the model has seen, while the use case is a planned machine
       (ITER, SPARC) with no rows[^i6-tree].
   * **Effect on the task:** the shipped split scores extrapolation to an unseen tokamak. A split by campaign year
     would score interpolation on two known machines. The task gets about four times easier, and the ranking of the
     models reverses.
   * **Experiments:** RMSE of ln tau, lower is better, untuned. LightGBM (400 trees, seeds 0-2, seed sd 0.003 to
     0.012) and least squares on the eight IPB98(y,2) logs, as in the review's outcome table. The year windows leave
     out the 79 undated JT-60U rows.

     | Split | Test splits | Training share | Unseen tokamaks in test | Training mean | Least squares | LightGBM | LightGBM on the departing ASDEX Upgrade rows |
     |---|---|---|---|---|---|---|---|
     | whole tokamaks held out (implemented) | 9 (3 x 3 device folds) | 19.3% to 95.2% | all | 1.078 | 0.350 | 0.539 | 0.420 to 0.461 (all 523 in test in 3 splits) |
     | campaign year, expanding windows | 7 (2002, 2003, 2004-10, 2011-12, 2013-14, 2015, 2016-17) | 51.1% to 89.9% | none | 0.612 | 0.206 | 0.151 | 0.203 on the 100 of 2016-17 (404 of 1998-99 in training) |
     | random rows (builder's baseline, for scale) | 3 | 66.7% | none | | | 0.115 | |

   * **Consistency:** the definition already weighed the database release (DB2, DB3/4, DB5) as a time key and did not
     take it, for the same reason. Its time basis names "a later period on the same machines" as not tested.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Whole tokamaks held out (implemented) | `Grouping` on `device`, 3 x 3 folds; the fold assignment is issue 2 | the design use case: a machine with no rows; the leaf the tree gives; the scaling law beats LightGBM, as the field expects | uneven folds (issue 2); a later campaign stays untested |
     | B | Campaign year | `temporal` on the shot date, seven expanding windows from 2002; `DATE` kept as the time column; the 79 undated JT-60U rows dropped | uses the dates; every window trains on half the rows or more | tests only ASDEX Upgrade and JET (and D3D, JT-60U early) on their own later shots, which the design use case never meets; close to a random-row score; changes the use case to a device team's next campaign |

   * **Recommendation:** A. The use case is a machine not yet built, and a split by campaign year never tests an
     unseen tokamak. It would also leave the label question of issue 1 open: the departing rows train the model or
     are scored in the newest window. **Decision:** A or B?

   **Notes for the AI:** on B, add `DATE` as a datetime column in `_clean` (parse `YYYYMMDD`; drop the 79 rows
   without a valid date), replace `grouping` by `Temporal(on="shot_date", splits=TemporalSplits(window=..., cutoffs=(
   "2016-01-01", "2015-01-01", "2013-01-01", "2011-01-01", "2004-01-01", "2003-01-01", "2002-01-01")))` with windows
   that end at the next cutoff, set the time basis and `split_leaf` to the order-and-windows leaf with the departure
   from `L-PLACE.groups` in `splits_comment`, rewrite `task_summary` (use case, split, fit), drop issue 2's fold
   question, then re-run `dataset check` and the task and time probes.

   [^i6-tree]: **SPLIT-36** (Should): the split is decided by walking the tree from the record's collection type.
     For Experimental results, "another laboratory, site or instrument" leads to the place step, and several groups
     give `L-PLACE.groups`. A use case that meets both another place and a later time takes the place step, and its
     time basis names the later time as untested.

   **Andrej (2026-12-01, discuss):** Is there temporal drift? If yes, how high is the risk of misrepresenting tasks
   and does splitting by Groups really rescue the task?

   **Answer (AI, 2026-12-01):**
   * You ask whether confinement drifts over time, how far that can mislead the benchmark, and whether holding out
     whole tokamaks protects against it.
   * **Checked:** on the shipped 56 features, RMSE of ln tau, lower is better, untuned. LightGBM 400 trees, mean of
     seeds 0-2; least squares (OLS) on the eight IPB98(y,2) logs. The shot date is read from the release (79 JT-60U
     rows undated).
   * **Yes, there is drift within a machine.** At fixed engineering parameters, JET's confinement is lower from 2011
     (its ITER-like metal wall) and ASDEX Upgrade's from 2005 (its tungsten wall). The wall material ships as a
     feature (`WALMAT`), yet the drift remains. Residual of OLS with a device intercept, mean by era:

     | Device | 1995-99 | 2000-04 | 2005-10 | 2011-17 | Slope per decade |
     |---|---|---|---|---|---|
     | JET | +0.047 | +0.017 | no rows | -0.070 | -0.059 |
     | ASDEX Upgrade | +0.019 | +0.057 | -0.054 | -0.063 | -0.057 |

     A model trained on a machine's earlier campaigns predicts its later campaigns worse than a model trained on the
     same number of that machine's rows from any year. The other devices are always in training, and half of the
     late rows are scored:

     | Test | OLS forward | OLS any year | LightGBM forward | LightGBM any year |
     |---|---|---|---|---|
     | JET 2011-16 | 0.238 | 0.198 | 0.224 | 0.091 |
     | JET 2015-16 | 0.185 | 0.162 | 0.115 | 0.091 |
     | ASDEX Upgrade 2011-17 | 0.205 | 0.184 | 0.152 | 0.109 |
     | ASDEX Upgrade 2015-17 | 0.166 | 0.161 | 0.135 | 0.100 |

   * **The device groups do not separate time.** Each machine ran for years alongside the others. In 5 of the 9
     shipped splits, 28% to 34% of the training rows are later than every test row. These are the folds that test only
     older machines (ASDEX, PDX, D3D, JT-60U and the small ones). In the folds that test JET or ASDEX Upgrade, at most
     3% of the training rows are later than every test row.
   * **What training on later rows is worth (the risk):** the machines that started in 1994 or later (ASDEX Upgrade,
     Alcator C-Mod, COMPASS, JT-60U, TCV, TdeV: 2,315 rows) are held out. They are scored once trained only on the older
     machines' rows from before 1994, and once trained on the same number of those machines' rows drawn from any
     year:

     | Training of the held-out new machines | OLS | LightGBM (seed sd 0.019) |
     |---|---|---|
     | older machines, rows before 1994 only (1,008 rows) | 0.325 | 0.379 |
     | older machines, 1,008 rows of any year | 0.262 | 0.317 |
     | older machines, all their rows | 0.261 | 0.322 |

     Later rows of the training machines lower the error by about 0.06 for both models, about a fifth. Per machine,
     the past-only test is mostly too small to read: before 1988 only ASDEX, PDX and seven D3D rows exist, so D3D and
     JET trained on the past alone score 1.0 to 2.9. On ASDEX Upgrade alone, training on the past alone costs OLS
     +0.041 and LightGBM +0.021 (about one seed sd).
   * **Does the grouped split rescue the task?** Mostly:

     | Split | OLS | LightGBM | Best |
     |---|---|---|---|
     | whole tokamaks held out (implemented, 9 splits) | 0.350 | 0.546 | OLS |
     | new machines, past-only training (above) | 0.325 | 0.379 | OLS |
     | campaign year, 7 expanding windows (issue 6 B) | 0.206 | 0.151 | LightGBM |
     | random rows (3 folds) | | 0.116 | |

     The drift that a split by year measures sits within a machine and is small: 0.02 to 0.13 for LightGBM and 0.005
     to 0.04 for OLS. The device shift is far larger (0.15 against 0.55). Holding out machines keeps the task on the
     larger shift, and the scaling law stays best, as the field expects. It does not remove the time leak: training
     on later rows of other machines flatters the score by about 0.06 RMSE. Both models gain alike, so the order holds.
     A split that also trains only on the past gives one test set at most, the newest machines on rows before 1994. It
     cannot test JET or the older machines, so it gives one split, not nine.
   * **Options** (the split itself stays issue 6's choice; these options set what its time basis says):

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Whole tokamaks, with the measured time leak noted | issue 6 A; the time basis adds the drift (JET from 2011, ASDEX Upgrade from 2005, about -0.06 ln tau) and the leak (training on later rows lowers RMSE by about 0.06 for the post-1994 machines) | the use case's split; the scaling law stays best in every variant | the score is about a fifth better than for a machine designed only from earlier data |
     | A0 | Whole tokamaks as they are (implemented) | issue 6 A; the time basis unchanged | no change | the measured leak is not written down |
     | B | Campaign year | issue 6 B | tests the drift the data shows | never tests an unseen machine; LightGBM overtakes the scaling law |
     | C | Newest machines, past-only training | one split: the six machines from 1994 on, trained on the rows before 1994 | no future rows at all | one split, so the repeats and the per-fold size checks fail; JET never tested |

   * **Recommendation:** A. The split answers the use case, and the drift moves both models alike. The note tells a
     reader that the score is about a fifth better than a machine designed only from earlier data would get.
     **Decision:** A, A0, B or C (with issue 6's A or B)?

   **Notes for the AI:** on A, add to `time_basis` (and the split's note in `curation_comments`) the residual drift by
   era for JET and ASDEX Upgrade and the past-only comparison (0.325 / 0.379 against 0.262 / 0.317), and say that a
   machine designed from earlier data alone is untested; then re-run `dataset check`. On C, the split is a custom
   single fold, which the protocol's repeats refuse, so it would need an exception.

   **Andrej (2026-12-09, ok):** Reply (A0): Whole tokamaks as they are

   Since the use case exlicitly asks for the grouped split we follow it and note that there is no real leak under the
   grouped split, it seems like you overindexed on the performance change, which is not even that high.

   **Resolved (2026-12-09, Andrej):** A0: whole tokamaks stay held out (`Grouping` on `device`, leaf
   `L-PLACE.groups`), and the time basis stays as it is, with no drift note added. The fold assignment changed under
   issue 2 B.

7. **Keep `Q95`, from the equilibrium fit that also gives the dropped beta?**

   * **Problem:**
     - `Q95` comes from the equilibrium fit, and on ASDEX Upgrade the codebook multiplies it by (1 + 0.5 `BEILI2`^2),
       a function of the dropped beta.
     - Within a device, log(`Q95` / cylindrical q from `IP`, `BT`, `AMIN`, `RGEO`, `KAPPA`) correlates 0.49 with
       `BEILI2`.
     - The definition keeps it under a `Potential leak, kept on purpose:` note[^i7-10]; the panel applied it without
       asking you.
   * **Effect on the task:** no measured gain: least squares on the eight scaling logs 0.309 without it and 0.435 with
     it, LightGBM 0.547 without and 0.549 with (measured with `PLTH` and `PHASE` still in).
   * **Background:** neither IPB98(y,2) nor ITPA20 uses q95; operators set it through current and field, so it is a
     design quantity read through a fit.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep with the note (implemented) | `Q95` as released | a quantity operators plan with | carries a trace of the stored energy for no measured gain |
     | B | Drop `Q95` | one feature fewer | no measured cost; removes the beta trace | loses a familiar design quantity |
     | C | Replace by cylindrical q | compute q_cyl from `IP`, `BT`, `AMIN`, `RGEO`, `KAPPA` in `_clean` | the design quantity without the fit's beta term | our own construction; a function of shipped columns, so it adds little a model cannot build |

   * **Recommendation:** B: the note keeps a trace of the outcome for nothing measurable, and q_cyl adds nothing the
     shipped columns lack. **Decision:** A, B or C?

   **Notes for the AI:** on A, add a CC line. On B, remove `Q95` from `NUMERIC_FEATURES`, move the note to the
   dropped list, re-run `dataset check` and the probes on the current features. On C, add `q_cyl` with its formula in
   the notes and measure it against B.

   [^i7-10]: **LEAK-10** (Must): among the values that go, "a value fitted from the same measurement that gives the
     label"; the rule names no exception for it.

   **Andrej (2026-12-01, change):** Option B: Drop Q95.

   **Resolved (2026-12-01, Andrej):** B. `Q95` removed from `NUMERIC_FEATURES`; its `Potential leak, kept on purpose:`
   note moved into the dropped list of `curation_comments` (the fitted value, its beta factor on ASDEX, the 0.49
   correlation, the cost of the drop), the codebook numbers and the feature-list comment updated, and the stale
   LightGBM figures rewritten (all features 0.55, JET folds 0.60 to 1.12). `dataset check`: 0 errors, 6,014 rows, 56
   features, 9 splits, the two group warnings unchanged (4-5 of 13 tokamaks per test fold, JET 44% of rows; their
   acceptance still goes with issue 2).
   Measured on the current features (RMSE of ln tau, 9 shipped splits, lower is better):

   | Model | with `Q95` | without `Q95` |
   |---|---|---|
   | LightGBM, mean of 3 seeds (seed sd 0.012 / 0.016) | 0.539 | 0.546 (0.549 in a second run) |
   | LightGBM, 3 random-row folds | 0.115 | 0.116 |
   | task probe, best family | 0.474 (random forest) | 0.480 (LightGBM) |
   | task probe flags | none | `no_spread` |

   The drop costs LightGBM about 0.01, within one seed sd; the least-squares fit on the eight scaling logs (0.350) does
   not use `Q95`.

8. **Which split is most realistic for projecting a machine not yet built?**

   * **Problem:**
     - With whole tokamaks held out, a test fold's size is set by its machines (JET 2,652 rows, ASDEX Upgrade 2,133,
       the other 11 together 1,229, down to TFTR's 2), and the implemented folds (issue 2 B) test 185 to 3,193 rows.
     - The use case is a design team projecting a planned machine (ITER, SPARC) from all machines that already ran,
       larger than all or most of them, so the projection extrapolates in size (the time order was settled by issue
       6, A0).
     - No device split gives equal test sizes: the most even partition into three folds is JET, ASDEX Upgrade and the
       other 11 (2,652, 2,133 and 1,229 rows), and the next-best ones move only TFTR's 2 rows.
   * **Effect on the task:** under a per-split mean, a fold of JET counts as much as a fold of three small machines;
     within a fold, a per-row RMSE counts JET's or ASDEX Upgrade's rows far more than a small machine's. Which
     machines decide the score, and whether LightGBM or the scaling law ranks first, changes with the split (table).
   * **Experiments:** RMSE of ln tau, lower is better, untuned, mean over the splits of each candidate; LightGBM 400
     trees (mean of seeds 0-2), least squares on the eight IPB98(y,2) logs, the training mean. "Training sides" counts
     distinct training sets of devices.

     | Split | Splits (training sides) | Test rows per split | Training share | Training mean | Least squares | LightGBM | Least squares ahead |
     |---|---|---|---|---|---|---|---|
     | 3 x 3 folds, JET and ASDEX Upgrade apart (implemented) | 9 (9) | 185 to 3,193 | 46.9% to 96.9% | 1.092 | 0.296 | 0.606 | 7 of 9 |
     | one machine out, all 13 | 13 (13) | 2 to 2,652 | 55.9% to 99.97% | 1.171 | 0.387 | 0.427 | 7 of 13 |
     | one machine out, the 9 machines with 33 rows or more tested, the 4 smallest (39 rows) in training only | 9 (9) | 45 to 2,652 | 55.9% to 99.3% | 0.998 | 0.304 | 0.433 | 5 of 9 |
     | most even folds: JET, ASDEX Upgrade, the other 11 (3 x 3) | 9 (6; the repeats differ only by TFTR's 2 rows) | 1,227 to 2,654 | 55.9% to 79.6% | 1.092 | 0.292 | 0.704 | 9 of 9 |
     | each machine on the machines smaller than it (median major radius), 30% training or more, TFTR's 2 rows not tested | 5 (5): PBXM, ASDEX, D3D, JET, JT-60U | 59 to 2,652 | 39.6% to 98.3% | 0.687 | 0.362 | 0.509 | 3 of 5 |
     | the 1, 2 or 3 largest machines held out (JT-60U, JET, TFTR) | 3 (3) | 100 to 2,754 | 54.2% to 98.3% | 1.044 | 0.373 | 0.857 | 2 of 3 |
     | the implemented folds, each test machine weighted equally in its fold's RMSE | 9 (9) | 185 to 3,193 | 46.9% to 96.9% | 1.294 | 0.453 | 0.543 | |

     - JET, the largest size step in the data: trained on the 12 others (JT-60U among them) least squares 0.194,
       LightGBM 1.081; trained only on the machines smaller than it (up to 1.68 m, plus TFTR's 2 rows) 0.371 and
       1.155.
     - The small machines carry the one-machine-out scores of all 13: least squares scores 0.84 on TCV, 0.71 on
       COMPASS and 0.49 on TdeV (11, 16 and 10 rows), against 0.19 to 0.35 on JET, ASDEX Upgrade, D3D and JT-60U.
     - Ordered by size, the middle is a tie: ASDEX Upgrade 1.642 m, PBXM 1.645 m, ASDEX 1.673 m, D3D 1.677 m, so only
       JET (2.91 m) and JT-60U (3.26 m) are tested beyond the training machines' size; ASDEX Upgrade is not tested (its
       smaller machines hold 4% of the rows). Ordered by the first shot in the data instead, JET's split trains on 16% (its
       rows start in 1988, after ASDEX, PDX and D3D) and the tests are small machines of the 1990s.
     - A per-device metric weight is supported (`rmse` takes a `weight` input; a scoring column with a `unit`, as the
       unit-weight rule uses), but that rule is written for a unit whose further rows are repeats of one
       decision[^i8-met17]; here each row is another discharge.
   * **Consistency:** the 50% training floor is written for temporal windows and was applied to this split by its
     reason (issue 2)[^i8-split14]; one machine out stays above it, the size order falls under it on three splits (39.6%, 40.6%, 47.8%),
     which needs the curator's exception down to 30%. Splits are counted by distinct training sides; the most even
     folds have three in substance. One machine out and the size order stay in the leaf `L-PLACE.groups` (whole
     machines held out); the size order adds an order over the groups that the tree does not name.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | 3 x 3 folds, JET and ASDEX Upgrade apart (implemented until 2026-12-09) | issue 2 B as shipped | 9 training sides; JET always with ASDEX Upgrade in training | test folds of 185 to 3,193 rows; a fold mixes 3 to 5 machines, so a per-row RMSE counts JET's or ASDEX Upgrade's rows and hardly the small machines'; three splits train on 47% |
     | B | One machine out, all 13 | 13 splits, one machine each, 1 repeat | each split is one projection with every other machine in training, as a design team has; each machine counts once in the mean; training 55.9% or more | four splits score 2 to 16 rows, and those small machines move the mean most (TCV 0.84); one group per test fold and 1 x 13 splits: the two check warnings to accept |
     | C | One machine out, the 9 machines with 33 rows or more tested | as B; TFTR, TdeV, TCV and COMPASS (39 rows) stay in every training side and are never scored | as B, and every test holds 45 rows or more (the least test window of the temporal rule, applied by its reason); 9 splits, the protocol's count for this size | test sizes still 45 to 2,652 rows, the size of each machine; 39 rows never scored; custom `_make_splits`; same warnings as B |
     | D | Most even folds | JET, ASDEX Upgrade, the other 11 | the most even sizes reachable (1,227 to 2,654) | one partition in substance (the repeats move TFTR's 2 rows), so 3 splits, not 9; the 11 small machines are scored together, trained on the two large ones |
     | E | Size order | each machine on the machines smaller than it; 5 splits | the projection's direction: train smaller, test larger | the middle of the order is a tie (1.64 to 1.68 m); only JET and JT-60U are real size steps; three splits under 50% (curator's exception); 5 splits; an order over groups the tree does not name |
     | F | A with machines weighted equally | the implemented folds; each test machine weighs 1 in its fold's RMSE | each machine counts alike within a fold | the folds stay 185 to 3,193 rows; a 2-row machine weighs as much as JET; the unit-weight rule's condition (repeats of one decision) does not hold |
     | G | JET and ASDEX Upgrade always in training, one machine out over the rest (implemented) | 8 splits, 1 repeat: ASDEX, D3D, JT-60U, PDX, JFT-2M, PBX-M and C-Mod each alone, COMPASS, TCV, TdeV and TFTR pooled (39 rows); JET and ASDEX Upgrade train in every split | each split projects an unseen machine with both large machines in the fit, as every real projection is; tests of 39 to 431 rows; training 92.8% to 99.4%; 8 distinct training sides | 4,785 rows (79.6%) never scored; no machine of JET's or ASDEX Upgrade's size tested, only JT-60U beyond JET's major radius; 8 splits instead of 9; custom `_make_splits`; four check warnings to accept |

   * **Recommendation:** C. Each split is the use case's act: project one machine from all the others, which is what a
     design team holds. Each machine counts once in the mean, so the uneven sizes no longer mix inside a score; every
     split trains on 55.9% or more, so the 50% floor needs no exception, and it keeps 9 distinct training sides. The size
     extrapolation stays partial in every option: JET's split (0.194 least squares, 1.081 LightGBM) is the only large
     step, and the time basis already names the step beyond JET as untested. E follows the projection's direction
     more closely but rests on two real size steps and needs the 30% exception. **Decision:** A, B, C, D, E or F?

   **Notes for the AI:** on B or C, replace the `_make_splits` override by one split per tested machine (1 repeat x 9
   or 13 folds; on C the four machines under 33 rows only in training), rewrite `splits_comment`, `task_summary.split`,
   the two accepted warnings (one group per test fold; `splits_dimensions_off_protocol` with the reason) and every
   model figure, then re-run `dataset check` and the task and group probes. On D, three folds per repeat with JET and
   ASDEX Upgrade each alone. On E, order by median `RGEO`, test from PBXM up without TFTR, and state the curator's
   exception for the three splits under 50%. On F, add a `device_weight` scoring column (1 over the test machine's rows)
   as the metric's weight. On G, replace the override by one split per machine other than JET and ASDEX Upgrade, the
   four under 33 rows pooled (1 x 8), and accept `splits_rows_never_tested` and `splits_dimensions_off_protocol` with
   their reasons.

   [^i8-split14]: **SPLIT-14** (Must): "Every window trains on at least 50% of the data. A window under 50% is the
     curator's exception for that dataset, down to 30% and never below"; "Every test window holds at least 33 scored
     units"; "Splits are counted by their training sides". **SPLIT-33** (Should): repeated 3-fold cross-validation,
     3 repeats for a training side of 2,500 to 250,000 units, so 9 splits.

   [^i8-met17]: **MET-17** (Should): the score counts each unit once "if the actor decides once per unit and the unit's
     further rows are repeats the source's protocol made".

   **Andrej (2026-12-09, discuss):** I don't like this split at all, it can't be accepted that test sizes are so
   different. What would be the most realistic split for the use case?

   **Answer (AI, 2026-12-09):**

   * Asked: which split is most realistic for a design team projecting a planned, larger machine, given that the
     implemented folds test 185 to 3,193 rows.
   * Checked on the shipped 56 features: the six candidates of the table above, each with test rows per
     split, training share, distinct training sides and the three models.
   * Found: equal test sizes are out of reach with whole machines (JET alone is 44% of the rows); the most even folds
     (D) are one partition, so three splits. One machine out (C) makes every split one projection and counts each
     machine once: least squares 0.304, LightGBM 0.433, the scaling law ahead on 5 of 9. The size order (E) is the
     projection's direction but tests only JET and JT-60U beyond the training sizes. Recommendation C.
   * The CC line of 2026-12-09 that calls the declared split (issue 2 B) checked stays in the comments; this mark
     reopens it until issue 8 is decided.

   **Andrej (2026-12-09, change):** Could the right split be to use always keep JET & ASDEX in train, while doing leave group out validation on the rest while grouping few row machines into one? Add this as an option and also go ahead with directly implementing it and writing a comment on the issue why we choose it

   **Resolved (2026-12-09, Andrej):** G: JET and ASDEX Upgrade train in every split and are never tested; each of the
   other machines is held out once with all its discharges, the four smallest pooled into one test group. Why G:
   - Every real projection of a planned machine (ITER, SPARC; the IPB98(y,2) and ITPA20 fits) is made with JET and
     ASDEX Upgrade in its data, so they always train, and the score comes only from machines the model has never seen.
   - Each split trains on 92.8% to 99.4% of the rows: the 50% training floor, applied to this split by its reason
     (issue 2), holds without an exception.
   - The tests hold 39 to 431 rows, against 2 to 3,193 in options A to F (TFTR alone to the largest 3 x 3 fold).
     Pooling COMPASS, TCV, TdeV and TFTR (16, 11, 10 and 2 rows) makes a test of 39 rows, above the 33 scored units
     the same rule asks of a test window; alone, three of them would score 2 to 11 rows.
   - What it does not test: extrapolation in size beyond the training machines, except JT-60U (major radius 3.26 m
     against JET's 2.91 m); a held-out machine of JET's or ASDEX Upgrade's size; the 4,785 rows of JET and ASDEX
     Upgrade (79.6%) are never scored; 8 splits in one repeat, not the protocol's 3 x 3 (a repeat would copy them).
   - Precedent: danish_ed_triage_30day_mortality keeps its 2010 cohort in every training side and never tests it, with
     `splits_rows_never_tested` accepted, through a custom `_make_splits` as here.

   Changed: `dataset.py` replaces the issue 2 B override by G (deterministic, largest test group first, 1 repeat x 8
   splits, 8 distinct training sides); `splits_comment`, `task_summary.split`, `fit_reason`, the time basis and every
   model figure of the notes are rewritten on the 8 splits (the `Q95` and `PHASE` figures stay dated to the random
   device folds, the JET-fold figures to the 3 x 3 folds used until 2026-12-09); four warnings are accepted with their
   measured reasons (`groups_test_groups_few`, `groups_largest_share_high`, `splits_rows_never_tested`,
   `splits_dimensions_off_protocol`). `dataset check`: 0 errors, 0 warnings (4 accepted), 6,014 rows, 56 features, 8
   splits. RMSE of ln tau per split (LightGBM 400 trees, mean of seeds 0-2, seed sd 0.003 to 0.024; least squares on
   the eight IPB98(y,2) logs; the published formulas are outside information, fitted on these machines):

   | Test group | Test rows | Training share | Training mean | Least squares | LightGBM | IPB98(y,2) / ITPA20 |
   |---|---|---|---|---|---|---|
   | ASDEX | 431 | 92.8% | 1.102 | 0.596 | 0.387 | 0.524 / 0.589 |
   | D3D | 388 | 93.5% | 0.428 | 0.252 | 0.465 | 0.257 / 0.241 |
   | JT60U | 100 | 98.3% | 0.424 | 0.345 | 0.247 | 0.265 / 0.250 |
   | PDX | 97 | 98.4% | 1.219 | 0.381 | 0.291 | 0.335 / 0.385 |
   | JFT2M | 70 | 98.8% | 1.718 | 0.301 | 0.262 | 0.121 / 0.114 |
   | PBXM | 59 | 99.0% | 1.090 | 0.326 | 0.334 | 0.179 / 0.161 |
   | CMOD | 45 | 99.3% | 0.828 | 0.120 | 0.472 | 0.150 / 0.155 |
   | COMPASS, TCV, TDEV, TFTR | 39 | 99.4% | 2.016 | 0.756 | 0.943 | 0.314 / 0.373 |
   | mean, G (8 splits) | | | 1.103 | 0.385 | 0.425 | 0.268 / 0.284 |
   | mean, the four smallest always in training (7 splits, comparison only) | | | 0.973 | 0.332 | 0.351 | 0.262 / 0.271 |
   | mean, 3 x 3 folds of issue 2 B (before) | | | 1.092 | 0.296 | 0.608 | 0.247 / 0.240 |

   Least squares is ahead of LightGBM on 4 of the 8 splits. The pooled small machines are the hardest test (0.756 and
   0.943) and raise both means by 0.05 to 0.07; the old ASDEX's least-squares score (0.596) is its dW/dt (0.490 with
   the realised `PLTH`). Task probe on the 8 splits: LightGBM 0.427, random forest 0.432, linear 0.580, dummy 1.103,
   flags `no_spread` and `unstable`; group probe R^2 per row across groups: random forest 0.67, LightGBM 0.66, linear
   0.40.

9. **The "planned" loss power holds the measured Ohmic power: use the auxiliary heating power only, or keep the field's loss power without its parts?**

   * **Problem:**
     - `POHM`, a part of `P_loss_planned` and a feature of its own, is the loop voltage measured in the shot times the current (`POHM / IP` equals the dropped `VSURF`, median ratio 1.0001), so it carries the plasma temperature the shot reached, and one column built from it, log(`POHM` / `IP`^2), takes the least-squares scaling fit from 0.385 to 0.25-0.26 RMSE of ln tau, better on 8 of 8 splits and below the published IPB98(y,2) formula that saw the test machines (0.268).
     - The target is ln(`WTH` / `PLTH`) and `P_loss_planned` is `PLTH` plus the dW/dt term, so the column encodes the target's denominator, which may not stay with a note[^i9-leak41][^i9-leak6], and dropping only the `POHM` column changes nothing, since `P_loss_planned` minus the shipped heating parts gives it back to 5.5e-9.
     - The two remedies differ on the 23 rows with no auxiliary heating (COMPASS 12, TCV 11, all in the pooled test group, where the power is all Ohmic): the auxiliary power alone drops them and re-cuts the pooled group, while the field's loss power with its parts dropped keeps every row and leaves the measured Ohmic part inside the one power column.
   * **Reopens:** Issue 3, settled by Andrej on 2026-12-09 as option A (`PLTH` replaced by the planned loss power). The `PLTH` step stands (the dW/dt identity reproduces); its premise that the power is planned and holds nothing measured falls.
   * **Background:**
     - The Ohmic power is the current times the loop voltage, and at a fixed current and shape it falls with the electron temperature (Spitzer resistivity, about Zeff Te^-3/2), so it tells how hot the shot got, which is the stored energy the target divides; the definition drops `VSURF` and `TAUCR` for this reason, and `TEV` and `ZEFF` with them.
     - Every scaling law (IPB98(y,2), ITPA20) puts the measured Ohmic power into its loss power, and a design team projects it with a transport code of the very confinement being predicted; `PFLOSS`, the beam losses, is a code estimate on the measured discharge that a design can also compute (65-77% of the power on PDX and TFTR, 28% on ASDEX).
     - The Ohmic share of `P_loss_planned`, median per machine (claim auditor):

       | Machines | Ohmic share |
       |---|---|
       | COMPASS, TCV (23 rows with no auxiliary heating, all in the pooled test group) | 1.00 |
       | C-Mod | 0.28 |
       | JFT-2M, TdeV | 0.20 |
       | PDX | 0.14 |
       | JET, ASDEX Upgrade, D3D, JT-60U and the rest | 0.02 to 0.09 |

   * **Effect on the task:** a log-linear participant, the field's own model, reads the temperature each test shot reached from two shipped columns and beats the published scaling laws on machines it has not seen; a design team has no such number before the shot. Trees do not form the ratio, so a default LightGBM gains little from it, which is why a drop test did not see it.
   * **Experiments:** RMSE of ln tau, lower is better, untuned, mean over the splits; least squares on the eight IPB98(y,2) logs; LightGBM 400 trees, mean of seeds 0-2 (seed sd 0.012-0.017). B's rows score on its own 7 splits, so compare B with its own reference row.

     | Setup | Splits | Least squares | LightGBM | Source |
     |---|---|---|---|---|
     | Recorded: `POHM`, `PFLOSS`, `TORQ` dropped with `PHASE`, `HYBRID` (random device folds, first round) | 9 | | 0.549 -> 0.519 | first-round practitioner |
     | A as shipped (implemented) | 8 | 0.385 | 0.425 | recorded 2026-12-09; reproduced by the devil's advocate, split and claim auditors, mediator |
     | A plus one column log(`POHM` / `IP`^2) | 8 | 0.249 / 0.263 / 0.252 | 0.398 / 0.436 | devil's advocate / practitioner / task gamer |
     | A without the `POHM` column | 8 | | 0.423 / 0.444 | practitioner / column auditor |
     | B: auxiliary power, 23 rows out, C-Mod pooled with COMPASS, TdeV, TFTR (61 rows); training mean 1.043 | 7 | 0.398 | 0.370 | mediator |
     | B's rows and splits with `P_loss_planned` as the power (reference) | 7 | 0.359 | | mediator |
     | B, the pooled group alone | 1 | 0.368 | 0.781 | mediator |
     | B with a JET-out split added (issue 10) | 8 | 0.373 | 0.458 | mediator |
     | C: `P_loss_planned` kept, its parts dropped | 8 | 0.385 | 0.437 | devil's advocate, mediator |
     | C, attack: a resistivity proxy from `P_loss_planned` on all rows | 8 | 0.417 | | devil's advocate |
     | C, attack: the proxy with its own intercept and slope on the no-auxiliary-heating rows | 8 | 0.394 (pooled group 0.756 -> 0.845) | | mediator |
     | C plus the proxy as a tree feature | 8 | | 0.408 | mediator |
     | Published IPB98(y,2) (fitted on these machines) | 8 | 0.268 | | recorded, reproduced |

     - Under C the attack gains nothing because the rows where the remaining Ohmic part is whole all sit in one test group (the 34 training rows typed `AUXHEAT = NONE`, all ASDEX Upgrade, have some auxiliary power), so no training row calibrates it; the tree gain of C plus the proxy is feature engineering of design inputs, not the Ohmic part (an honest tree on the residual of the IPB98(y,2) formula scores 0.300, task gamer).
   * **Consistency:** the datasets decided earlier on a realised denominator (fremtpl2, bemtpl97, spanish_motor) removed it whatever it scored[^i9-leak41], and B follows them; C would be the first keep of a realised part of a denominator on the ground of a field's convention. Hall et al.'s own selection "without Ohmic-only" heating (5,957 rows, 12 machines, reproduced) leaves out the same kind of rows B drops. B selects the rows by a design-time fact (no auxiliary heating), not by the Ohmic share, which would select by the realised denominator[^i9-leak41].
   * **Panel:** the devil's advocate, the practitioner, the task gamer and the claim auditor found the channel independently; the column and claim auditors first proposed keeping it with a note and the practitioner dropping only the column, which the rule and the exact recovery rule out; the advocate and the critic both took C (every row stays, the field's loss power, the attack through it gains nothing) and conceded that no note can carry it; the mediator takes B, since C keeps a realised part of the denominator on a ground the rule does not name.
   * **Reflection:** evidence misread: the first round kept `POHM` because dropping it changed LightGBM little (0.549 to 0.519), a null gain that does not clear a leak[^i9-leak5], and trees do not form the ratio that carries it; and a question nobody asked: what else of the realised denominator ships besides dW/dt. The name "planned" made the rest look settled.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Planned loss power as shipped | `P_loss_planned` with `POHM` in it; `POHM`, `PNBI`, `PICRH`, `PECRH`, `PFLOSS`, `PINJ`, `PINJ2` as features; 6,014 rows, 8 splits | no change | the measured Ohmic power ships twice; least squares beats the published laws by reading it (0.249); the rules allow no note for it |
     | B | Auxiliary heating power only (implemented) | power = `PNBI` + `PICRH` + `PECRH` - `PFLOSS`; `POHM` dropped; the 23 rows with no auxiliary heating dropped; C-Mod pooled with COMPASS, TdeV, TFTR (61 rows); 5,991 rows, 7 splits | nothing measured in the shot left in the power; the rule's own remedy; the source's "without Ohmic-only" selection does the same | the scaling fit loses about 0.04 (0.398 against 0.359 on the same rows); 23 Ohmic H-mode rows and one split lost; departs from the field's loss power |
     | C | Field's loss power, its parts dropped | `P_loss_planned` kept; `POHM`, `PNBI`, `PICRH`, `PECRH`, `PFLOSS`, `PINJ`, `PINJ2` dropped as features; 6,014 rows, 8 splits | every row and split kept; the field's loss power; the attack through it gains nothing (0.394 against 0.385) | the measured Ohmic part stays inside the power, all of it on 23 rows; a keep on a ground the rule does not name, so a curator's exception; the split of the power by heating system is lost (beam energy, co-injected fraction, torque and the schemes still ship) |

   * **Recommendation:** B: it takes the measured part out instead of keeping it on a reason the rule does not name, and costs the scaling fit about 0.04; C is the alternative if you accept the field's loss-power convention as the named reason for an exception. Under either, the text stops calling the power planned. **Decision:** A, B or C?

   **Notes for the AI:** on B, in `_clean` build the auxiliary power `PNBI + PICRH + PECRH - PFLOSS` (missing parts as 0) as `P_aux_net` in place of `P_loss_planned`, drop the rows where it is 0 or less (assert they are exactly the 23 COMPASS and TCV rows with `AUXHEAT = NONE`), remove `POHM` from `NUMERIC_FEATURES`, set `POOLED_SMALL_DEVICES` to C-Mod, COMPASS, TdeV and TFTR (61 rows; TCV has no rows left), and rewrite the prediction point, the rows bullet (the 23 rows go by the design-time rule "no auxiliary heating", not by their Ohmic share), the "Added" bullet, `splits_comment`, `task_summary`, the four accepted warnings (1 x 7, training 92.5% to 98.6%) and every model figure; add one note line that `PFLOSS` is a code estimate on the measured discharge. On C, remove the seven columns from `NUMERIC_FEATURES` and name them in a dropped bullet ("parts of the loss power, which give back the measured Ohmic power"), describe `P_loss_planned` as "the heating powers as delivered, with the measured Ohmic power" in the prediction point and the "Added" bullet, and record the exception and its reason in the CC line. On every option, drop "planned" and "nothing measured" for the power, re-run `dataset check`, the task probe on all splits and the group probe, and restate every model figure; the record gets the CC line.

   **Andrej (2026-12-12, change):** Option B: Auxiliary heating power only.

   **Resolved (2026-12-12, Andrej):** B. `P_aux_net` = `PNBI + PICRH + PECRH - PFLOSS` replaces `P_loss_planned`
   (which replaced `PLTH` under issue 3; the `PLTH` drop stands), `POHM` is dropped as an outcome of the discharge, and
   the 23 rows with no auxiliary heating (COMPASS 12, TCV 11, all `AUXHEAT = NONE`, asserted in `_clean`) go by that
   design-time fact: 5,991 rows of 12 tokamaks, 55 features. The pooled test group is C-Mod, COMPASS, TdeV and TFTR (61
   rows). The power is no longer called planned; a note says `PFLOSS` is a code estimate on the measured discharge.
   With issue 10 B on the same rows (8 splits, RMSE of ln tau): least squares on the eight scaling logs 0.373 (0.293
   with `PLTH`, 0.380 with no power), LightGBM 0.461, training mean 1.079.

   [^i9-leak41]: **LEAK-41** (Must): "A column the task uses as a weight (the metric's row weight, the training weight,
     a rate target's denominator) whose value is set or cut after the prediction point is never a model input,
     whatever it scores, and neither is a column that encodes it"; "A part known at the start ships as its own
     column"; "No model is trained or scored on rows selected by the realized weight".
   [^i9-leak6]: **LEAK-6** (Must): "A column the task uses as a weight or as a rate's denominator never stays with a
     note (LEAK-41)." **LEAK-7** (Should): the smallest fix that keeps a valid signal beats dropping the column.
   [^i9-leak5]: **LEAK-5** (Must): never argue "not a leak" because models would predict the same: ask whether the
     stored values depend on what is predicted.

10. **Add a JET-out split, test every machine once, or keep JET and ASDEX Upgrade always in training?**

   * **Problem:**
     - Under the shipped split JET and ASDEX Upgrade (4,785 rows, 79.6%) are never tested, and JET held out, with ASDEX Upgrade and JT-60U still in training, is the one test where the scaling fit and trees part the way a projection to a larger machine would: least squares 0.19, LightGBM 1.08 to 1.18, the training mean 1.34.
     - The other grouped datasets that hold out whole places test every group (economic_well_being_prediction_challenge dropped a design because it "never tested 9 countries"; gusto_i_mi_mortality, heart_disease), and the reason given here, that every projection is fitted with both machines, holds of every group in every dataset[^i10-prec].
     - The accepted check warning for the never-tested rows gives LightGBM's near-mean score on JET as a reason not to test it, and the size of a score gap may not decide a split[^i10-split4].
   * **Reopens:** Issue 8, settled by Andrej on 2026-12-09 as option G (JET and ASDEX Upgrade in every training side, the other 11 machines held out once, the four with fewest rows pooled).
   * **Background:**
     - In major radius JET (2.9 m) is no step beyond the training machines when held out, since JT-60U (3.13-3.40 m) trains; under the shipped split JT-60U is the one test beyond the training range, and LightGBM scores 0.24-0.30 there, so the step it tests does not show the trees' failure.
     - ASDEX Upgrade held out lies inside the size range the other tests cover; under B it stays in training and its 523 released targets that depart from the codebook (issue 1) are never scored, under C they are, and issue 1 reopens.
     - Every tungsten or ITER-like-wall row is JET or ASDEX Upgrade, so the metal-wall change behind ITPA20 is never scored under A or B (the fit reason names this gap).
   * **Effect on the task:** under A the score ranks methods on machines inside the training size range, mostly small and older than 1998, where LightGBM (0.425) and the scaling fit (0.385) are close; a JET-out split puts the direction of the use case, a larger machine than most of the data, into the score.
   * **Experiments:** RMSE of ln tau, lower is better, untuned, mean over the splits; least squares on the eight IPB98(y,2) logs; LightGBM 400 trees, mean of seeds 0-2 (seed sd 0.012-0.017).

     | Split | Splits | Training share | Training mean | Least squares | LightGBM | Source |
     |---|---|---|---|---|---|---|
     | Recorded: JET's folds of the 3 x 3 folds used until 2026-12-09 | 3 | | 1.18 to 1.28 | 0.24 to 0.31 | 1.03 to 1.12 | record, issue 8 |
     | A, shipped (implemented) | 8 | 92.8% to 99.4% | 1.103 | 0.385 | 0.425 | recorded 2026-12-09; reproduced by four reports |
     | JET alone held out | 1 | 55.9% | 1.343 | 0.193 to 0.194 | 1.081 to 1.183 | split auditor, devil's advocate, mediator (blind reviewer 0.19 / 1.12) |
     | ASDEX Upgrade alone held out | 1 | 64.5% | 0.829 | 0.226 | 0.316 | split auditor (devil's advocate 0.224 / 0.364) |
     | B: A plus JET held out | 9 | 55.9% to 99.4% | 1.130 | 0.363 | 0.498 | mediator |
     | B with issue 9's C features | 9 | | | | 0.502 | mediator |
     | B with issue 9's B rows and power | 8 | 55.5% to 98.6% | 1.079 | 0.373 | 0.458 | mediator |

   * **Consistency:** A departs from economic_well_being_prediction_challenge, gusto_i_mi_mortality and heart_disease, which test every group, and would be the third acceptance of never-tested rows (home_credit_default_risk and danish_ed_triage_30day_mortality rest on time order, not on this ground); B narrows the departure to ASDEX Upgrade, with the fact written for it (its test lies inside the size range the others cover); C follows the precedents.
   * **Panel:** the advocate keeps A: it is the curator's reading of the use case, the gap is named in the fit reason, and JET-out trains on 56% without being a step in major radius; the critic, the precedent checker, the split auditor and the devil's advocate hold that JET-out is the use case's direction and the only fold that separates the model families, and that the precedents test every group (the precedent checker recommends C, the critic and the devil's advocate B); the mediator calls it a weighing that the precedents and the score argument in the acceptance tip toward B, since no fact refutes A.
   * **Reflection:** a weighing the evidence now tips: the JET-out numbers were on the page in issue 8, but the precedents of 2026-11-25 (economic_well_being_prediction_challenge, gusto_i_mi_mortality) and the bar on a score as a split's reason were not.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | JET and ASDEX Upgrade always in training | 8 splits, 1 repeat; 4,785 rows (79.6%) never scored | each test trains on 92.8% or more; every projection is fitted with both machines | the size step of the use case is not scored, so trees look close to the scaling fit; departs from the precedents without a fact that sets it apart; its acceptance rests on a score |
     | B | Add a JET-out split (implemented) | 9 splits: A's eight plus JET held out (ASDEX Upgrade and the other 11 train, 55.9%); 2,133 rows (35.5%) never scored | the use case's direction is scored; A's eight kept; ASDEX Upgrade still trains, so issue 1 is untouched | one split trains on 55.9%; ASDEX Upgrade still never tested, with its own written reason |
     | C | Test every machine once | 10 splits: B plus ASDEX Upgrade held out (64.5%); every row scored | every machine tested, as in the precedents | ASDEX Upgrade's 523 departing released targets are scored, so issue 1 reopens; two splits train on 56% to 65% |

   * **Recommendation:** B: it scores the use case's direction, keeps the eight tests of A, leaves ASDEX Upgrade in training with a written reason (its test lies inside the size range the others cover), and JET's split still trains on 55.9%. **Decision:** A, B or C?

   **Notes for the AI:** on B, set `ALWAYS_TRAINED_DEVICES` to ASDEX Upgrade only and add JET as a test group of its own in `_make_splits` (largest first, so JET's split comes first; 1 x 9), adjust the assert, and rewrite `splits_comment`, `task_summary.split`, the time basis (JET tested; only ASDEX Upgrade always trains), `fit_reason` (the size step tested on JET and JT-60U, the wall-material gap), the four accepted warnings (`splits_rows_never_tested`: ASDEX Upgrade's 2,133 rows, 35.5%, with the fact that its test lies inside the size range the others cover and no score as a reason; `groups_largest_share_high` now names a tested JET) and every model figure; re-run `dataset check`, the task probe on all 9 splits and the group probe. On C, as B plus ASDEX Upgrade's own test group (1 x 10, no machine always trained, the `splits_rows_never_tested` acceptance removed if the check no longer warns) and reopen issue 1 for the 523 departing targets. On A, rewrite the `splits_rows_never_tested` acceptance without LightGBM's JET score, add the least-squares JET score beside it, and write the fact that sets the case apart from economic_well_being_prediction_challenge. If issue 9 goes to B, the pooled group is C-Mod, COMPASS, TdeV and TFTR in every option.

   **Andrej (2026-12-12, change):** Option B: Add a JET-out split.

   **Resolved (2026-12-12, Andrej):** B, on issue 9 B's rows. `ALWAYS_TRAINED_DEVICES` is ASDEX Upgrade alone; JET is
   held out as its own split, first by size: 1 x 8 splits (JET, ASDEX, D3D, JT-60U, PDX, JFT-2M, PBX-M, and C-Mod,
   COMPASS, TdeV, TFTR pooled; 61 to 2,652 test rows), training 55.7% on JET's split and 92.8% to 99.0% on the others;
   2,133 ASDEX Upgrade rows (35.6%) never scored, accepted because its test (major radius 1.59 to 1.70 m) lies inside
   the range of the tested ASDEX, D3D and PBX-M (1.60 to 1.86 m). RMSE of ln tau, mean of the 8 splits: training mean
   1.079, least squares 0.373, LightGBM 0.461 (seeds 0-2); on JET's split 1.334, 0.199 and 1.079. Issue 1 stays
   settled (ASDEX Upgrade still never scored).

   [^i10-split4]: **SPLIT-4** (Must): "The split follows what the task does in reality, not the size of the gap";
     "holding out the values of any useful feature opens a gap, so the gap never decides". **SPLIT-1** (Must): the
     split is the one that most closely mirrors the real-world application.
   [^i10-prec]: Precedents: economic_well_being_prediction_challenge (Andrej, 2026-11-25): the split "replaces leave
     one country out over the 16 countries surveyed in 2014-2016 (2026-11-24), which never tested 9 countries";
     gusto_i_mi_mortality (Andrej, 2026-11-25): "each of the 16 regions is held out once"; heart_disease: one hospital
     out, every hospital tested. **SPLIT-36** (Should): the split follows the leaf of the decision tree, here
     `L-PLACE.groups` (whole machines held out).

**Review panel:** ship after changes (second-round mediator, 2026-12-12). Second round: the measured Ohmic power ships as a feature and inside the "planned" loss power (issue 9, reopens 3); the shipped split (issue 8, G) is reopened as a weighing (issue 10, reopens 8); issues 1, 2, 4, 5, 6 and 7 stand on reruns and recounts; the recorded figures reproduce on all 8 splits; the rest are text and cleaning fixes. First round: ship after changes (mediator). Claim audit: 30 claims, 24 hold, 3 partly refuted (fixed: the
JET-fold sentence, `PL` = `PLTH` + `PFLOSS` on 91% of rows, the metric's "in-sample"), 3 untested. Blind review: include
with changes; its main concerns the unbalanced device folds and the `INDENT` sentinel (fixed). Debate: agreed on the
task, the device split, dropping `PHASE` and `HYBRID`, the sentinels and the note on the published scaling laws; disputed: `PLTH`, settled by
the mediator's rebuild (its gain is the dW/dt; replaced by the planned loss power, issue 3), the ASDEX Upgrade target
(issue 1) and the fold assignment (issue 2).

<details><summary>Mediator</summary>

**Mediator: itpa_hmode_confinement_db5 (2026-11-27)**

**Judgment record**

```text
Verdict: ship after changes.
Validity: SEL-2 holds; USE-1 holds (fit approximate, as stated); USE-5 open on 525 ASDEX Upgrade targets (issue 1);
  LEAK-41 triggered by `PLTH`, fixed (replaced by the planned loss power; the dW/dt part gains OLS 0.043);
  LEAK-10 triggered by `PHASE` and `HYBRID`, fixed (dropped, as `ELMTYPE`); LEAK-10 weak for `Q95`, kept with a note;
  SPLIT-36 / SPLIT-4 hold (whole devices held out); the fold design is a weighing call (issue 2).
Value: TP-4 does not apply: IPB98(y,2) and ITPA20 were fitted on these devices (oracle OLS 0.220 vs 0.326 per fold);
  models beat the mean on 9 of 9 splits.
Quality: CLEAN-14 sentinels and spellings fixed; MET-2 wording fixed.
Weighed: real field task +, 13 uneven devices -, JET+AUG folds train on 19-20% -.
For the curator: issue 1 (AUG target, A or B), issue 2 (fold assignment), issues 3-5 minor.
```

**The disputed fact: what `PLTH` carries (decisive experiment)**

Question: is the 0.04 OLS gain of `PLTH` over the heating sum the dW/dt correction (critic) or device power
accounting (advocate)? I rebuilt the loss power without the dW/dt terms in two ways: `PLTH` plus each device's
codebook dW/dt term (codebook 135: ASDEX DWDIA/3 + 2 DWMHD/3; AUG, CMOD, D3D, PBXM, PDX, TCV DWMHD; the rest DWDIA),
and the codebook's heating terms minus `PFLOSS`. Raw rows matched one to one to the shipped rows; dW/dt present on
6,013 of 6,014 rows.

**`PLTH` + dW/dt equals the heating sum minus `PFLOSS`.** Device medians of the ratio are 1.000 on 12 devices and
0.996 on AUG. So the whole gap between `PLTH` and the planned power is the dW/dt term; no power accounting is left.
The gap is large on the old ASDEX (not ASDEX Upgrade): |dW/dt| / PLTH has median 13% and 90th percentile 57% there,
against 0.5% / 2.6% on AUG and 0.8% / 4.2% on JET.

RMSE of ln tau on the 9 shipped splits (LightGBM untuned, mean of 3 seeds; seed sd per split up to 0.04):

| Power input | OLS, 8 scaling logs | OLS, 3 old-ASDEX folds | OLS, other 6 | LightGBM, all features |
|---|---|---|---|---|
| `PLTH` (shipped) | **0.309** | 0.429 | 0.249 | 0.540 |
| `PLTH` + dW/dt (no dW/dt) | 0.352 | 0.532 | 0.261 | 0.533 |
| codebook heating − `PFLOSS` | 0.350 | 0.528 | 0.261 | n/a |
| heating sum − `PFLOSS` | 0.350 | 0.528 | 0.261 | n/a |
| no power (7 inputs) | 0.414 | 0.535 | 0.354 | 0.524 (no `PLTH`) |
| `PLTH` + dW/dt as its own column | n/a | n/a | n/a | 0.528 |

**Settled for the critic.** The OLS gain of `PLTH` (0.043; 0.10 on the old-ASDEX folds, 0.012 elsewhere) is the
stored-energy derivative, which moves with the target's numerator. The advocate's "power accounting" is refuted:
ASDEX's PLTH/heating of 0.88 is exactly its dW/dt. The power exponent within a device is unchanged (-0.695 vs -0.696,
column auditor), so the physics survives the fix; the gain is a cross-device effect of non-steady slices. Trees gain
nothing from `PLTH` (0.540 vs 0.524 without, inside seed noise). The steady-slice fact that would set this case apart
from noaa and fremtpl2 fails on ASDEX.

**Rule.** LEAK-41 (Must): a rate target's denominator cut after the prediction point is never an input, whatever it
scores; a part known at the start ships as its own column. Remedy ladder: fix the definition. Both sides accepted
the replacement by the planned loss power (advocate rebuttal 2, critic rebuttal), so it needs no decision.

**Changes to make now (no decision needed)**

All in `dataset.py` unless stated.

1. **LEAK-41.** Remove `PLTH` from `NUMERIC_FEATURES`. In `_clean`, add `P_loss_planned = POHM + PNBI + PICRH + PECRH
   - PFLOSS` (each NaN as 0; none is missing in the shipped rows, none ≤ 0) and add it to `NUMERIC_FEATURES`. Comments:
   move `PLTH` to the dropped list ("carries the realised dW/dt; PLTH + the codebook's dW/dt term equals the planned
   power to 0.4% on every device"), report the gain (OLS 0.309 with `PLTH`, 0.352 with the planned power, 0.414
   without power; LightGBM 0.540 / 0.533 / 0.524), and drop "the thermal loss power `PLTH` (the scaling laws' power…)"
   from the kept list. `task_summary.known`: "the thermal loss power" → "the planned loss power (heating minus fast-ion
   losses)". Update the baselines note: OLS on the 8 logs now 0.35.
2. **LEAK-10.** Remove `PHASE` and `HYBRID` from `CATEGORICAL_FEATURES`; move them to "Dropped as outcomes of the
   discharge" ("the ELM regime and improved-H label observed, as `ELMTYPE`"); drop "and the H-mode type" from
   `task_summary.known`. Gain: OLS 0.309 → 0.274 with `PHASE`; LightGBM 0.549 vs 0.550.
3. **CLEAN-14.** In `_clean`, set to NaN: `INDENT` = -9,999,999 (825 JET rows), `XPLIM` = -9.999e-09 (same 825 rows),
   `ENBI` = -9.999e-09 (35 AUG rows), `FUELRATE` = -9.999e-09 (3 AUG rows). Say so in the comments.
4. **LEAK-10, weak: `Q95`.** Keep, with a `Potential leak, kept on purpose:` note: from the equilibrium fit; on ASDEX
   multiplied by (1 + 0.5 BEILI2^2); log(Q95/q_cyl) correlates 0.49 with BEILI2 within a device; across devices OLS
   0.309 → 0.435 with it, LightGBM 0.549 vs 0.547. Correct the kept-list reason: neither IPB98(y,2) nor ITPA20 uses q95;
   it is a design specification.
5. **TP-4.** Add a note: IPB98(y,2) 0.264 and ITPA20 0.27 were fitted on these devices (IPB98 on 1,325 shipped rows of
   11 devices, ITPA20 on DB5.2.3); the same OLS fitted on all rows scores 0.220 vs 0.326 per fold, so they are not a
   TP-4 rule. Add to the task (`task_summary` or notes): coefficients fitted on this database are outside information.
6. **MET-2.** `Metric.original`: add "in-sample, on subsets of Std5".
7. **Writing (EV-6).** JET-fold sentence → "with JET in the test fold (3 of 9 splits) LightGBM scores 0.58 to 1.20, the
   least-squares fit 0.23 to 0.25". "`PL` (= `PLTH` + `PFLOSS`)" → "on 91% of rows". AUG target bullet: add the bias
   test (a fit on AUG's consistent rows: bias +0.078 against the released value, -0.014 against WTH/PLTH; campaigns
   1998-99 and 2017). Record `curation/records/itpa_hmode_confinement_db5.md`, Assessment: "19 tokamaks" → "19 in the
   release, 13 shipped".
8. Rebuild and re-run `dataset check` and the probes after 1-3 (the score table in the notes changes).

**Issues for the curator, ranked**

1. **ASDEX Upgrade target, 525 rows off the codebook (USE-5, Must; P3).** 523 AUG rows (24.5%) and 2 JT-60U rows break
   TAUTH = WTH/PLTH (median ratio 1.08, 0.67 to 1.48), clustered in 1998-99 and 2017. Best for B: the codebook defines
   the quantity, and a fit on AUG's clean rows agrees with WTH/PLTH (bias -0.014 vs +0.078). Best for A: the released
   value is what ITPA20 was fitted on, and an undocumented device correction fits the clustering too; the shift is
   ~0.08 in ln on 9% of rows. Both debaters ended at A + a question to the ITPA contacts (D); the column auditor
   recommends B. A task change: its own decision item. Settled by the contacts' answer.
2. **Fold assignment (SPLIT-36 / SPLIT-14's reason, Weigh; P4).** Splits 1/2 and 2/1 test JET and AUG together and
   train on 1,159 / 1,217 rows (19-20%); 0/2 trains on 48%. No grouped precedent below ~56%. A: accept both group
   warnings (they follow from 13 real devices) and name these splits in `splits_comment`. B: keep JET and AUG in
   different test folds (every split trains ≥ ~44%), which needs a `_make_splits` override (`Grouping` has no fold
   option; other definitions override `_make_splits`). Ranking is the same on those splits. Everyone accepts A; B is
   called better by critic, split auditor, blind reviewer.
3. **Form of the LEAK-41 fix (Weigh; P7).** Applied: replace `PLTH` with `P_loss_planned` (keeps the scaling law's
   input). Alternative: plain drop, since its parts already ship (CLEAN-2, minimal features). Trees are indifferent;
   linear models need the sum.
4. **Row selection (PROV-13, Weigh).** The source's Std5 count (5,919 rows, 15 devices) is not reproduced; 15 devices
   are reachable only with ELM-free rows. Ask with issue 1.
5. **Metric origin `source` vs fallback (MET-5, Weigh).** Hall reports RMSE and R²; both give `rmse` on ln tau, same
   score; only the label differs.

**Agreed facts**

- The task is real; holding out a tokamak is the field's question; 0 devices shared across train/test in 9 folds;
  IID R² 0.985 vs -0.27 grouped.
- Models beat the mean on 9/9 splits (mean 1.08, LightGBM 0.549, OLS 0.309, OLS + LightGBM residual 0.287).
- Trees fail the JET folds by poor extrapolation, not an unwinnable floor (bounded-model floor 0.155-0.206).
- No row exploit: no copies, order, format, test-statistic or neighbour leak (task gamer).
- RMSE on ln tau is the field's scale; MET-17 device weighting does not apply (distinct operating points).
- `PHASE`/`HYBRID` are observed in the discharge; sentinels and `HYBRID` spellings are defects.

**Task gamer's exploits**

| Exploit | Rule | Status |
|---|---|---|
| Published scaling law as prediction or offset (+0.065 over best honest) | TP-4 / outside information (LEAK-9 protocol line) | new to the definition; fixed by change 5 |
| Power-balance residual, i.e. dW/dt (+0.032 LightGBM, +0.002 OLS) | LEAK-41 | new; this experiment shows it is the dW/dt part of `PLTH`; fixed by change 1 |

**Consistency with precedent**

- `PLTH` dropped now follows noaa_afsc_bottom_trawl_survey_cpue, fremtpl2, frempl and msha (realised denominator
  out, the part known at the start kept, as frempl's length to 31 December). The fact offered to set it apart
  (steady slices) is refuted on ASDEX.
- `PHASE`/`HYBRID` dropped follows the definition's own `ELMTYPE` drop and LEAK-10; LEAK-38 does not apply (timing
  documented).
- TP-4 not applied: departs from audiology_diagnosis and ljubljana_breast_cancer, set apart by the fact that the
  published laws were fitted on these devices; written down by change 5.
- Group warnings: consistent with heart_disease, huesken, airfoil, sat11, online_shoppers, sendy; the 19-20% training
  share has no precedent (issue 2).
- `rmse` on a shipped log target: ames_housing.

</details>

<details><summary>Claim audit</summary>

**Claim audit: itpa_hmode_confinement_db5**

**Verdict:** 30 claims tested. 24 hold, 3 are partly refuted (writing fixes only), 3 are untested. Nothing refutes the
task, the target, the rows or the split. The metric holds: the source reports RMSE of its log fits, and the size of
its numbers points to natural log. Two problems come from the data and were not written down: `HYBRID` spells the
same state two ways depending on the device, and `PLTH` holds a dW/dt correction.

Tests: the raw xlsx (SHA-256 matches the manifest) and the definition's container, run on a compute node.

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 9 | xlsx sheet DB5V2.3 is 14,153 x 192 | curation_comments | read the raw file | holds | (14153, 192); 19 devices in the sheet | PROV-8 |
| 12 | SELDB5 = 1 gives 7,568 rows; minus 281 spherical; 1,259 `PHASE = H` dropped (removes T-10, TUMAN-3M); 14 missing TAUTH; leaves 6,014 rows of 13 devices | curation_comments | rebuild the filter | holds | 7,568 / 281 / 1,259 (no NaN PHASE) / [T10, TUMAN3M] / 14 / 6,014 rows of 13 devices | PROV-13 |
| 12b | "no combination of the release's flags gives 5,919" | curation_comments | 3 more combinations | holds (untested beyond those) | all phases without ST and with TAUTH: 7,273 rows / 15 devices (the only way to reach 15 devices is to keep ELM-free H); ELMy without the TAUTH filter: 6,028 / 13; ELMy with ST: 6,250 / 16 | PROV-13 |
| 13 | TAUTH = WTH/PLTH within 1% on 91% of rows; the rest are 24.5% of AUG and 2 JT-60U rows | curation_comments | ratio on the shipped rows | holds | 91.3%; off: AUG 523 (24.5%), JT60U 2 of 100 | USE-5 |
| 14 | `PL = PLTH + PFLOSS` | curation_comments | relative difference | **partly refuted** | equal within 1% on only 91.0% of rows. The drop of `PL` is still right (it is the loss power before correction) | writing.md |
| 18 | IP and BT signs are device orientation conventions | curation_comments | share of negative signs per device | holds | negative IP: CMOD 100%, TDEV 100%, JET 99%; negative BT: AUG 100%, CMOD 100%, JET 95%, TCV 9%. IGRADB: +1 5,595, -1 38, NaN 381 | CLEAN-14 |
| 19 | FUELRATE has blanks; NEL is text in the raw file | curation_comments | raw dtypes | holds | both are object dtype; 9,437 blank FUELRATE cells in the full sheet | CLEAN-14 |
| 20 | baselines on 9 splits: mean 1.08, LGBM 0.55, OLS on 8 logs 0.31, IPB98 0.26, ITPA20 0.27, IID LGBM 0.11 | curation_comments | reran OLS; checked whether `nan_to_num` in the builder's script changed any score | holds | OLS 0.309; 0 rows have a non-finite input, so `nan_to_num` changed nothing. The other numbers match `scaling_baselines.csv` | EV-1 |
| 20b | "With JET in the test fold LightGBM scores 1.20 and the least-squares fit 0.23" | curation_comments, builder report | count the folds that hold JET | **partly refuted** (picks one fold) | JET is in the test fold in 3 of 9 folds: LGBM 1.20 / 0.58 / 0.62 (mean 0.80), OLS 0.23 / 0.24 / 0.25. The note quotes only the worst fold | EV-6, writing.md |
| 23 | COMPASS-D 0.56 m, JET 2.9 m, JT-60U 3.3 m | grouping.definition | median RGEO per device | holds | 0.56 / 2.91 / 3.26 | — |
| 23b | quotes: ITPA20 "predicts tau_E = 3.07 +- 0.46 s"; "updated tau_E projections for ITER and SPARC"; spherical tokamaks excluded "owing to their distinct transport physics"; "important tools for quantifying, comparing and predicting…" | grouping, curation_comments | read Hall et al. 2026 | holds | all four are verbatim on pp. 1-2. The ITPA20 number is quoted from Hall et al., not from the NF 2021 paper | EV-4 |
| 24 | JET 2,652, AUG 2,133, then 431, down to TFTR 2; JET 44% | splits_comment, task_summary | value_counts | holds | JET 2,652 (44.1%), AUG 2,133, ASDEX 431, …, TFTR 2 | — |
| 6, 21 | whole devices held out | task_summary, time_basis | device overlap between train and test in each fold | holds | 0 shared devices in all 9 folds; 4-5 devices per test fold | SPLIT-36 |
| 3, 30 | 1982 to 2017; a shot has up to 15 slices | task_summary, record | DATE range and slices per shot (shipped rows) | holds | 19820622 to 20171026; at most 15 per shot (23 in the whole sheet) | — |
| 30b | "measured discharges of 19 tokamaks" | record Assessment 11-27 | devices in the sheet | holds for the release | 19 in the sheet, but 13 ship. The Assessment line does not say that | writing.md |
| 25 | metric `rmse` on ln tau, origin `source` (Hall eqs. 2-3, RMSE 0.14 / 0.15) | dataset.py metric | (a) read the source; (b) is it natural log or log10; (c) score a dummy on every fold with `scorer` | holds | (a) eqs. 2-3 give RMSE 0.14 and 0.15 for OLS log-linear fits, next to R² (MET-5: a second criterion is reported, so `source` versus fallback is the curator's call, as the builder's issue 3 says). (b) The paper does not name the base. sd(ln tau) is 0.79 and Hall's R² is 0.96 or more, which implies a residual of about 0.16 on ln; on log10 it would be about 0.07. So 0.14-0.15 fits ln, our scale (MET-3). (c) The scorer equals the manual RMSE on 9/9 folds (dummy 0.69 to 1.29). No scoring columns are needed | MET-1, MET-2, MET-3 |
| 25b | the source's RMSE is the score of a held-out machine | implied by `origin=source` | read eqs. 2-3 | **partly refuted** | Hall's RMSE is the in-sample residual of a fit on subsets of Std5, not an error on a held-out device. Same formula on the same scale, but it does not measure the same thing. `original` should say "in-sample" | MET-2 |
| 5, 17 | 59 features; the device is not a feature | dataset.py | `feature_columns` | holds | 59; `device` excluded | — |
| 17b | `PHASE` is the ELMy type: "large, small or high-frequency ELMs" | curation_comments | levels; the codebook | untested (meaning of the suffix) | levels HGELM 3,559, HSELM 1,495, HGELMH 906, HSELMH 54. The `…H` suffix is not explained in the .doc ("The phase of the discharge at TIME"), and the PDF could not be read here. HGELMH is almost all JET (866 of 906) | CLEAN-14 |
| 26, 27 | CC BY 4.0, DOI 10.11578/1814950, 2021 | sources | the saved landing page | holds | "Creative Commons Attribution 4.0 International" | EV-4 |
| 11 | codebook numbers (TAUTH 138, PLTH 136) | curation_comments, dataset.py | the .doc | untested | the .doc numbers them TAUTH 139 and PLTH 137. The comments cite the DB4v5 PDF, which could not be read here. Cosmetic | — |
| 10, 2, 4, 7, 8, 15, 16, 22, 29 | prediction point, use case, target, changes, fit, the drop lists, the leaf, the screening block | various | read against the code and the source | hold | every column named in the drop lists is absent from the 59 features. The fit `approximate` reason (ITER is 6.2 m against at most 3.3 m) is consistent | — |
| 28 | no accepted warnings | dataset.py | — | holds | the two group warnings are only proposed | — |

**Claims implied by the definition**

| Claim | Test | Result | Evidence | Rule |
|---|---|---|---|---|
| `HYBRID` is one feature with one meaning | crosstab of levels by device | **refuted (cleaning)** | "HYBRID" occurs only on D3D (101 rows); "YES" only on AUG, JET and JT60U (454). "NO" exists only on AUG and JET; every other device is "UNKNOWN". The levels mostly encode which device recorded the flag. Under device hold-out, "HYBRID" is an unseen level whenever D3D is in test | CLEAN-14 |
| `PLTH` is a planned design parameter | compare PLTH with input power minus PFLOSS; OLS with each | holds as the field's convention, with a caveat | PLTH differs from POHM+PNBI+PECRH+PICRH−PFLOSS by more than 5% on 13.8% of rows. That difference correlates −0.95 with DWDIA/PLTH, so PLTH carries the dW/dt correction the comments say is dropped. OLS on 8 logs: 0.309 with PLTH, 0.350 with the uncorrected input power. Part of the gap may be incomplete power columns. Every scaling law uses PLTH, and the builder's issue 4 raises it | LEAK-1, USE-3 |
| `Q95` adds nothing beyond the engineering parameters | OLS on 8 logs + log Q95 vs + log of the cylindrical q from IP, BT, a, R, kappa | open (not a leak finding) | + Q95: 0.290 mean (fold r0f1 0.466 → 0.223, fold r2f0 0.301 → 0.755); + engineering q: 0.311. log(Q95/q_cyl) median per device ranges from 0.11 to 0.58. Q95 carries information from the equilibrium fit that the engineering formula does not, and its effect is unstable across folds | LEAK-1 |
| no row copies across the split | leak probe | holds | 0 exact copies in 18,042 test rows; all slices of a shot are within one device | LEAK-16 |

**Builder checklist: items marked pass without evidence**

| Item | Finding |
|---|---|
| Notes match code (pass) | Not fully: claim 20b (one JET fold quoted out of three) and claim 14 (PL equality holds on 91%). The probe table also leaves out two flags from the time probe: `sorted_by_target`, and `period_values` on `XGASA`/`PGASA` (21 levels, p 2e-175). These are harmless under a device split, but they are not reported. |
| Spans set by outcome (pass, "none") | No test is given. The row filter itself selects on discharge outcomes: ELMy phase, and the SELDB5 standard-set criteria. This follows the source's own selection, so it is acceptable, but the verdict should say so rather than "none". |
| Dtypes and cleaning (pass) | Misses the `HYBRID` level spellings above. |
| Uniqueness (pass, "screening grep") | Confirmed: a search of the records for tokamak or confinement finds only this record. |
| Licence (pass) | Confirmed from the landing page. |
| Reproducibility (pass) | The xlsx SHA-256 matches the builder's and the manifest (2a7f…31d0). The curl line itself was not re-run. |
| All-row leakage (pass) | Confirmed by reading `_clean`: no derived or aggregated feature; only `abs` and the log of the target. |

**Refuted and untested, ranked**

1. **`HYBRID` level spellings** (CLEAN-14, Should). This is a feature-quality problem under device hold-out. Mildest
   fix: map "HYBRID" to "YES" in `_clean`. The curator can weigh whether "UNKNOWN" versus "NO" (device bookkeeping)
   should also be merged or the column dropped; this ties into the builder's issue 4, option B.
2. **Metric `original` reads as if it were a test error** (MET-2, Weigh). Hall's RMSE 0.14 and 0.15 are in-sample
   fit residuals on subsets. The scale is right (ln), so the score is unchanged. Fix: add "in-sample, on subsets of
   Std5" to `original`. This changes nothing in the builder's issue 3 choice between `source` and fallback.
3. **The JET-fold sentence** (writing.md, EV-6). Fix: "with JET in the test fold (3 of 9) LightGBM scores 0.58 to
   1.20, the least-squares fit 0.23 to 0.25".
4. **`PL = PLTH + PFLOSS`** (writing.md). Fix: "PL is PLTH + PFLOSS on 91% of rows".
5. **`PLTH` carries dW/dt** (LEAK-1, Weigh): already the builder's issue 4. Add the evidence above to it: a −0.95
   correlation with DWDIA/PLTH, 13.8% of rows off by more than 5%, and OLS RMSE 0.309 vs 0.350. No change is needed
   if PLTH stays as the field's input, but the comment "stored-energy derivatives dropped" should say that PLTH keeps
   the correction.
6. Untested: the meaning of the `…H` suffix in `PHASE`, the DB4v5 PDF numbering, and the exact Std5 selection
   (5,919 rows, 15 devices). The 15 devices can only come from keeping ELM-free phases, which suggests that Hall's
   "ELMy" Std5 count includes some H rows of T-10 or TUMAN-3M. This is worth asking in the builder's issue 2, option
   D.

</details>

<details><summary>Column audit</summary>

**Column audit: itpa_hmode_confinement_db5 (2026-11-27)**

Prediction point (curation comments): the design of a planned tokamak or scenario, engineering parameters fixed,
nothing measured. Target `log_tau_th` = ln(TAUTH), codebook 138: `TAUTH = WTH / PLTH`. Codebook read: DB4v5_variables.pdf
(text extracted) and the DB5v2.3 short list. Rows checked: the 6,014 shipped rows, rebuilt from the raw sheet.

**Verdict: no column is a copy of the target or a stored energy; two kept columns are outcomes of the discharge that
carry signal (`PHASE` across devices, `Q95` within a device), and a quarter of ASDEX Upgrade's targets break the
codebook's own definition.** Everything else is fine.

**Files**

Three files in the release (xlsx, .doc short list, codebook pdf); the xlsx is read, the other two are documentation, as
`curation_comments` says. No file left out.

**Problems, ranked**

**1. `PHASE` is the ELM regime observed in the discharge, and it carries signal across devices (LEAK-1, Should)**
- Codebook 12: "the phase of the discharge at TIME" (large/small ELMs, normal/high frequency). It encodes the observed
  ELM type: the PHASE x ELMTYPE table puts all type-II ELMs in HSELM/HSELMH, and nearly all type-I ELMs in HGELM/HGELMH.
  `ELMTYPE` was dropped as an outcome of the discharge; `PHASE` holds the same information and was kept.
- Within a device, H98(y,2) differs by PHASE (log, device-demeaned): HGELM +0.065, HSELM -0.002, HSELMH -0.082,
  HGELMH -0.124.
- On the 9 shipped device splits, adding PHASE dummies to the least-squares fit on the eight scaling logs lowers RMSE
  from 0.309 to 0.274; LightGBM does not use it (0.549 with it, 0.550 without).
- A design can aim for a regime (type-I ELMy for ITER), but large vs small ELMs and their frequency come out of the
  discharge.
- Options: A keep (as implemented); B drop `PHASE`, the same as `ELMTYPE` (the rows stay restricted to ELMy H-mode);
  C keep only large vs small ELMs and drop the high-frequency suffix. **Recommendation: B**, for consistency with the
  `ELMTYPE` drop. The use case gives no planned ELM size.

**2. ASDEX Upgrade target: 523 of 2,133 rows (24.5%) break `TAUTH = WTH/PLTH`, and the recomputed value fits better (USE-5, question)**
- TAUTH / (WTH/PLTH) on these rows: median 1.081 (range 0.67 to 1.48). The other devices match to 1% (JT-60U has 2
  exceptions).
- The rows bunch by year: 92% of 1998 rows, 100% of 1999 rows, 100% of 2017 rows, 20% of 2016, near 0 otherwise. All
  rows were last updated on the same date (LCUPDATE 2018-04-03/04), so the update date does not explain it. No
  documented denominator reproduces them (PL, PLTH-PRAD, PLTH+DWMHD, WMHD/PLTH: at most 7% within 1%).
- A log-linear fit on AUG's consistent rows predicts the off rows with RMSE 0.267 and bias +0.078 against the released
  TAUTH. Against ln(WTH/PLTH) it gives RMSE 0.213 and bias -0.014. So the released value looks like a correction or a
  stale value of AUG's 1998-99 and 2017 campaigns, not like the codebook's quantity.
- Options: A keep the released TAUTH (as implemented); B target = ln(WTH/PLTH) on every row (the codebook definition;
  this changes 525 rows); C drop the 525 rows; D ask the database contacts. **Recommendation: B, with D as a note.**
  This is a task change, so it needs its own decision item.

**3. `Q95` comes from the equilibrium fit and carries the plasma's beta within a device (LEAK-1, Weigh)**
- Codebook 63: "from an MHD equilibrium fit". On ASDEX the codebook formula multiplies by (1 + 0.5 BEILI2^2), and
  BEILI2 is beta_p + li/2, a stored-energy quantity that we drop.
- The part of Q95 that the engineering q (from IP, BT, AMIN, RGEO, KAPPA, all shipped) does not explain,
  log(Q95/q_cyl), correlates with BEILI2 at r = 0.49 within a device, and with H98 at r = 0.36. With device dummies it
  lowers the in-sample RMSE of the log-linear fit from 0.178 to 0.153.
- Across devices, the same term makes the least-squares fit worse (0.309 to 0.435, from one fold at 1.43), and
  LightGBM ignores it (0.549 to 0.547 without it). So the leak is real in kind but small in effect.
- The builder's note "PLTH and Q95 are the scaling laws' own inputs" holds for PLTH, not for Q95: neither IPB98(y,2)
  nor ITPA20 uses q95. They use IP and BT.
- Options: A keep (as implemented); B drop `Q95` (its design part is already in IP, BT, AMIN, RGEO, KAPPA).
  **Recommendation: B**: it removes a stored-energy channel at no cost to the grouped score.

**4. `HYBRID` is partly defined by achieved confinement (LEAK-1, Weigh)**
- Codebook 13 lists the values NO / YES / IH ("Improved H-mode (AUG)") / HYBRID (DIII-D) / UNKNOWN. In the shipped
  rows, only AUG (436 YES), D3D (101 HYBRID), JET (6 YES) and JT-60U (12 YES) are marked; 3,216 rows are UNKNOWN.
- Device-demeaned log H98: HYBRID +0.31, YES +0.22, NO -0.16. With device dummies, the in-sample RMSE drops from 0.178
  to 0.163. Across devices it hurts the least-squares fit (0.309 to 0.378) because each device codes it differently;
  LightGBM does not use it.
- A hybrid scenario can be planned, but "improved H-mode" is a classification made after the discharge.
- Options: A keep (as implemented); B drop. **Recommendation: B, weakly.** Its cross-device signal is nil, and its
  within-device signal is confinement that was already achieved.

**5. `PLTH` is the target's denominator: keep it, as the field does (LEAK-4 checked, fine)**
- ln tau = ln WTH - ln PLTH exactly on 91% of rows. PLTH = PL - PFLOSS, and PL = heating + POHM - dW/dt, so it holds the
  measured Ohmic power and the stored-energy derivative.
- The dW/dt part is small: |dW/dt|/PLTH has median 0.7%, 90th percentile 5.6%. With device dummies, log(PLTH / planned
  heating) has coefficient 0.05 and does not change RMSE (0.1778 both ways). The fitted power exponent is -0.695 with
  PLTH and -0.696 with planned heating (POHM+PNBI+PICRH+PECRH-PFLOSS, all shipped), so the denominator does not bend
  the exponent.
- On device splits, the least-squares fit scores 0.309 with PLTH and 0.350 with planned heating. The gap comes from
  device power accounting (ASDEX PLTH/heating median 0.88, PDX 0.94), not from dW/dt. LightGBM: 0.549 with PLTH, 0.539
  without.
- The leak probe ranks it nowhere near the top as a single feature (IP is first at R^2 0.26). Verdict: fine. PLTH is the
  scaling laws' own regressor, and a design fixes it.

**6. Minor**
- `POHM`: an outcome of the discharge (loop voltage x IP; JT-60U shots >= 33635, 88 of 100 rows, from the Te profile;
  D3D from a bremsstrahlung formula). It is 4-5% of PLTH on the large devices and about 100% on COMPASS and TCV
  (Ohmic + ECRH). 8 rows are negative (PBXM 6, TFTR 2), which the codebook allows (inductive correction). Dropping it
  changes nothing (LightGBM 0.551). Keep; PLTH contains it anyway.
- `NEL`: on 29 JET rows (NELFORM = 1) it is estimated from NEV and NE0, the profile densities that we drop. Too few to
  matter; keep.
- `ECHMODE`/`ECHLOC`/`ICSCHEME`/`ICANTEN` = `OFF` means "power 0 now but > 0 at some other time in the discharge":
  a look at the whole shot, but only 1 row each (ICSCHEME, ICANTEN). Fine.
- `MEFF`: from measured concentrations on JET and TFTR, from the gases elsewhere. It is planned in substance; keep.

**Column table**

Known at prediction = known at the design stage of a planned machine or scenario.

| column | meaning (codebook) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| IP | plasma current, A (abs) | yes, set | float; abs of device sign convention | fine | CLEAN-14 |
| BT | vacuum toroidal field at RGEO, T (abs) | yes, set | float; abs | fine | |
| Q95 | safety factor at 95% flux, from equilibrium fit | partly: carries beta within a device | float | question: drop (problem 3) | LEAK-1 |
| IGRADB | ion grad-B drift toward (+1) / away (-1) from X-point | yes | float +-1, NaN 381 | fine (binary code) | |
| IEML | ergodic coil current, A | yes | float; AUG 98% missing | fine | |
| NEL | line-averaged density, m^-3 | yes (target density) | text to number; 29 JET rows estimated from profiles | fine | |
| FUELRATE | extra gas fuel rate, e/s | yes | blanks to NaN; only AUG and JET | fine | |
| XGASZ, XGASA | extra gas Z, A | yes | numeric codes | fine | |
| MEFF | effective mass, amu | yes in substance | float | fine | |
| PGASA, PGASZ, BGASA, BGASZ, BGASA2, BGASZ2 | working and beam gas A, Z | yes | ints | fine | |
| RGEO, AMIN, KAPPA, KAPPAA, KAREA, DELTA, DELTAU, DELTAL, INDENT, AREA, VOL, SURFFORM | geometry from equilibrium fit | yes (planned shape) | float; DELTAU/L and AREA missing for whole devices | fine | |
| SEPLIM, XPLIM | separatrix / X-point to wall distance | yes | float; device-level missing | fine | |
| POHM | Ohmic power from loop voltage | no, an outcome; small share | float, 8 negative | fine (minor 6) | |
| ENBI, PINJ, PINJ2, COCTR, PNBI | beam energy and powers, co-fraction | yes | float | fine | |
| PFLOSS | beam shine/orbit loss, formula of IP, NEL, PINJ | yes (same formula at design) | float | fine | |
| ECHFREQ, PECRHC, PECRH, ICFREQ, PICRHC, PICRH | RF frequencies and powers | yes | float | fine | |
| TORQ | beam torque from formula | yes | float; only D3D and JET | fine | |
| PLTH | thermal loss power = heating + POHM - dW/dt - PFLOSS | yes in substance (the scaling power) | float | fine (problem 5) | LEAK-4 |
| AUXHEAT | auxiliary heating type | yes | category | fine | |
| PHASE | observed ELM regime at TIME | no | category | leak: drop (problem 1) | LEAK-1 |
| HYBRID | hybrid / improved H-mode flag | partly | category, 54% UNKNOWN | question: drop (problem 4) | LEAK-1 |
| PELLET | pellet / gas fuelling | yes | category | fine | |
| CONFIG | magnetic configuration | yes | category | fine | |
| WALMAT, DIVMAT, LIMMAT | wall, divertor, limiter materials | yes | category | fine | |
| EVAP | wall conditioning | yes | category, 11 NaN | fine | |
| PREMAG | pre-magnetisation at startup | yes | category; whole devices missing | fine | |
| ECHMODE, ECHLOC, ICSCHEME, ICANTEN | RF wave mode, launch, scheme, phasing | yes (`OFF` = whole-shot view, 1 row each) | category | fine | |
| device | tokamak (group column) | n/a | category | group only | |
| log_tau_th (target) | ln(TAUTH), TAUTH = WTH/PLTH | n/a | 525 rows off the definition | question (problem 2) | USE-5 |

Dtype probe: 0 of 59 columns flagged; my own pass agrees. No ordinal column, and no reversed code.

Evidence: my own runs (LightGBM untuned, 400 trees, the
9 shipped splits).

</details>

<details><summary>Split audit</summary>

**Split audit: itpa_hmode_confinement_db5 (2026-11-27)**

**Verdict: right with notes.** Grouping by tokamak is the right split and the right leaf. No fold is unwinnable for
trees; the JET folds are lost by models that cannot extrapolate. Two of the nine splits hold out JET and ASDEX Upgrade
together and train on a fifth of the rows. That is a fold-design weakness. It is not a wrong split.

**Tree walk (SPLIT-36)**

Experimental Results (measured discharges, each device's own programme) -> EXP.meets: the model meets *another
instrument* (a planned tokamak such as ITER or SPARC) -> Place step -> PLACE.several: yes, 13 devices ->
**L-PLACE.groups**, `UnseenGroup`. This matches `split_leaf` and the shipped grouped 3x3 split. EXP.kind ("a kind the
data does not contain") would also fit, since a device is a kind of machine. It reaches the same key and the same
time basis, so nothing changes. `Samples: Over Time` / `Time: Dated` (shot `DATE`, 1982-2017) do not change the leaf.
The use case is a new machine, not a later campaign on the same ones, and the splits comment weighs and rejects the
release-wave key for that reason. The time probe flags only that the raw file is ordered by device. The grouping
removes that order. Drift to note for the claim auditor: the record's Assessment line says "19 tokamaks", but the
shipped rows hold 13.

Group key (SPLIT-24): `TOK` is the source's own device id, a true group. The device is not a feature. Shots (up to 15
slices each) nest inside devices, so no shot crosses the split. One prediction is one row (SPLIT-23): each slice gets
its own projection from its own parameters, as a scaling law is applied.

**Findings, ranked**

**1. JET's confinement times lie above every other device's (P4, SPLIT-36 / USE-1). The use case asks for this, and it does not make a fold unwinnable**

| Shipped split | Test devices | Train rows (share) | Test rows above train max of y | Floor for any model bounded by train y | OLS on 8 log scaling inputs | LightGBM, all features | OLS + LightGBM on its residual |
|---|---|---|---|---|---|---|---|
| 0/0 | AUG,JFT2M,TCV,TDEV,TFTR | 3,788 (63%) | 0% | 0.000 | 0.232 | 0.391 | 0.183 |
| 0/1 | ASDEX,COMPASS,JT60U,PDX | 5,370 (89%) | 0% | 0.031 | 0.466 | 0.521 | 0.409 |
| 0/2 | CMOD,D3D,**JET**,PBXM | 2,870 (48%) | 32% (JET 37%) | 0.206 | 0.227 | 1.198 | 0.232 |
| 1/0 | ASDEX,COMPASS,JFT2M,JT60U,TDEV | 5,387 (90%) | 0% | 0.075 | 0.401 | 0.389 | 0.338 |
| 1/1 | CMOD,D3D,PDX,TFTR | 5,482 (91%) | 0% | 0.000 | 0.244 | 0.582 | 0.235 |
| 1/2 | **AUG,JET**,PBXM,TCV | 1,159 (19%) | 19% (JET 35%) | 0.155 | 0.241 | 0.578 | 0.262 |
| 2/0 | CMOD,COMPASS,JFT2M,JT60U,PBXM | 5,724 (95%) | 0% | 0.046 | 0.304 | 0.405 | 0.254 |
| 2/1 | **AUG,JET**,TDEV,TFTR | 1,217 (20%) | 19% (JET 35%) | 0.155 | 0.248 | 0.616 | 0.295 |
| 2/2 | ASDEX,D3D,PDX,TCV | 5,087 (85%) | 0% | 0.000 | 0.421 | 0.265 | 0.376 |
| mean | | | | | 0.309 | 0.549 | **0.287** |

RMSE of ln tau; untuned, our own run. The floor column is the RMSE a perfect model scores when its predictions are
clipped to the training target range, which is what any tree ensemble is.

- JET's largest ln tau (+0.28) is above every other device's largest (D3D -1.08, JT-60U -1.11). With JET in test, 35%
  of its rows lie above anything in training, and that holds in all three JET folds.
- A bounded model's floor on those folds is 0.155 to 0.206, below what OLS scores (0.227 to 0.248), so trees *can* win
  there. LightGBM's 0.58 to 1.20 comes from poor extrapolation in the features, not from the range bound. A tree
  ensemble on top of the log-linear base (OLS + LightGBM on its residual) scores 0.232 on the JET fold and is the best
  of the three on average (0.287). The task rewards a model with a monotone, physics-shaped extrapolation. That is
  how the field projects ITER, so I read it as the use case working, not a defect.
- What would settle this: nothing more. Size extrapolation is the use case (USE-1), and lower tree scores never choose
  a split (SPLIT-4).

**2. Two of nine splits train on ~20% of rows: JET and ASDEX Upgrade in test together (P4, SPLIT-33 spirit; weigh)**

JET (2,652 rows, 44%) and AUG (2,133, 35%) make up 79% of the data. In splits 1/2 and 2/1 both are in test. The model
then trains on 1,159 or 1,217 rows of the other 11 devices, with D3D (388) and ASDEX (431) as its largest. The design
projection never works like that: ITER is projected with JET and AUG in the fit. These two splits measure something
harsher than the use case: extrapolation from small machines with no large-database device in training. They do not
change the ranking (OLS 0.24 against LightGBM 0.58 to 0.62, in line with the other folds), but they carry 2 of the 9
scores. Split 0/2 trains on 48%. The `groups_largest_share_high` and `groups_test_groups_few` warnings come from the
same imbalance, and both follow from the chosen split (13 real devices, JET is one machine), so accept them with the
decision.

Options:
- **A (implemented):** ship the random 3x3 group folds and accept both warnings; note in the splits comment that two
  splits test JET and AUG together on 19-20% training.
- **B:** constrain the assignment so JET and AUG never share a test fold (JET's fold and AUG's fold each fill up with
  small devices). Every split then trains on at least ~44% of rows, and each repeat holds JET out exactly once. This
  needs a fixed or stratified group assignment. Check whether `Grouping` supports one; otherwise it is a code change.
- **C:** leave-one-device-out (13 folds, 1 repeat). Results below. It scores the tiny devices (TFTR 2 rows, TDEV 10,
  TCV 11, COMPASS 16) as whole folds, so a per-split mean is dominated by noise (OLS on TCV 0.81, COMPASS 0.69).
  Row-weighted, JET alone sets the score.

Recommendation: A, with the note. B is the mild fix if the curator wants every split to resemble "projection with
the big machines in training". Do not take C.

Leave-one-device-out (RMSE of ln tau):

| Held-out device | Rows | Above train max | OLS 8 logs | LightGBM | OLS + LightGBM residual |
|---|---|---|---|---|---|
| JET | 2,652 | 35% | 0.187 | 1.093 | 0.223 |
| AUG | 2,133 | 0% | 0.222 | 0.366 | 0.187 |
| ASDEX | 431 | 0% | 0.490 | 0.369 | 0.378 |
| D3D | 388 | 0% | 0.252 | 0.385 | 0.157 |
| JT60U | 100 | 0% | 0.315 | 0.216 | 0.203 |
| PDX | 97 | 0% | 0.320 | 0.338 | 0.254 |
| JFT2M | 70 | 0% | 0.255 | 0.296 | 0.217 |
| PBXM | 59 | 0% | 0.256 | 0.349 | 0.361 |
| CMOD | 45 | 0% | 0.107 | 0.697 | 0.273 |
| COMPASS | 16 | 0% | 0.690 | 0.666 | 0.507 |
| TCV | 11 | 0% | 0.808 | 0.304 | 0.756 |
| TDEV | 10 | 0% | 0.399 | 0.160 | 0.118 |
| TFTR | 2 | 0% | 0.286 | 0.589 | 0.230 |
| mean / row-weighted | | | 0.353 / 0.248 | 0.448 / 0.777 | 0.297 / 0.228 |

Even with every other device in training, JET is the one device out of range. It is the closest analogue in the data
to projecting a larger machine.

**3. Fold scores are noisy: few groups, very uneven (P6, weigh; no change)**

OLS ranges from 0.23 to 0.47 across splits, and the spread comes from which small devices land together
(ASDEX/COMPASS folds are worst). Thirteen devices are all the database has (SPLIT-27: three model families beat the
mean on 9 of 9 splits, and per-row learnability across groups is 0.41 to 0.45). The `fit_reason` already names this.
No remedy short of more devices, and the source's 15-device Std5 is not reproducible (builder issue 2).

**4. Not tested, correctly stated**

The time basis says ITER-scale extrapolation (R 6.2 m against the data's 3.3 m maximum) and a later campaign on the
same machines are not tested. A size-ordered split (train on smaller machines, test the largest) would mirror the
ITER step literally, but it gives one split. Leaving JET out in each repeat (option B) is the closest repeated
version.

**Checks with nothing found**

- Copies across the split: none exact. Shots nest inside devices.
- Hidden groups: the group probe gives IID R^2 0.985 against -0.27 grouped. The gap is the device effect the grouping
  removes, which is intended.
- Labels in flight / gap: not applicable (no temporal split; each slice's target is measured in its own shot).
- Training history: all other devices, as the use case's fit would use.

Scripts and outputs: the split auditor's own run (LightGBM and OLS on the shipped and leave-one-device-out splits).

</details>

<details><summary>Domain practitioner</summary>

**Domain practitioner: itpa_hmode_confinement_db5**

Playing a tokamak confinement physicist who projects the thermal energy confinement time of a planned device or scenario (ITER baseline, SPARC, an upgrade) from its engineering parameters, the way IPB98(y,2) and ITPA20 are used.

**Fit: approximate, which I agree with.** A held-out tokamak is the question I ask the scaling database. But every held-out device here lies inside or just at the edge of the training range. ITPA20 put ITER at R 6.2 m and Ip 15 MA, while the data stops at R 3.4 m and Ip 5.1 MA. The field's own extrapolation tests also order machines from small to large instead of drawing them at random. That ordering is the gap named in `fit_reason` (USE-8).

**Metric: partly.** RMSE on ln tau is the field's own scale: Hall et al. 2026 report it, and Butt, Verdoolaege, Kaye and Kolemen 2026 use "the log-space RMSE". MET-3 and MET-5 hold. The score is per time slice, though, and JET plus ASDEX Upgrade hold 80% of the rows. Weighting each device once (MET-17) is the alternative to weigh. See gap 3.

**Gaps between the dataset and my decision, ranked by how much they change the task**

All numbers are untuned and averaged over the 9 shipped splits, as RMSE of ln tau.

1. **A random device hold-out mixes interpolation with extrapolation (USE-8, fit approximate).** My question is "the next, larger machine". On average, though, a test fold holds small devices placed between training devices.
   - How the field tests extrapolation: Butt et al. 2026 (arXiv:2604.22728, with Verdoolaege and Kaye, ITPA database authors) use a machine hierarchy. For each held-out machine they "refit ... using data from the admissible source machines below it", ordered by time, by median tau or by a "reactorward" score. They also use a percentile split on tau.
   - What the shipped folds still show: 3 of the 9 folds put JET, the largest-bore device, in the test fold, so size extrapolation is partly tested. On those folds, OLS on the 8 log scaling inputs scores 0.24 and LightGBM on all features 0.80. On the other 6 folds the scores are 0.35 and 0.43.
   - What I would change: nothing in the split, because the grouped split is the right family (SPLIT-36) and 13 devices cannot support a train-small, test-large ladder with enough test units. I would state in the notes that ITER lies 1.8 times beyond the largest R and 2.9 times beyond the largest Ip, so no fold measures the projection itself.

2. **Some inputs are achieved values of the discharge, not settings a designer fixes.** None of them is a leak in the sense of the target (LEAK-4 passes). Each is a design assumption that the database records after the fact.
   - **`PLTH`, the thermal loss power.** It is the heating minus dW/dt minus fast-ion losses. It sits a median 6% and a 95th percentile 32% below the summed heating powers. The target is `WTH / PLTH`, so measurement error in `PLTH` enters the target with exponent -1. This is the known errors-in-variables issue behind the debate over the power-degradation exponent. It cannot be removed: every scaling law takes P_loss as its input, and a designer sets P_loss by plan (heating plus alpha power). Keep it.
   - **`PHASE`, the ELM type (large, small or high-frequency).** It is classified from the discharge. It carries real signal: adding its dummies to the 8-input OLS lowers RMSE from 0.309 to 0.274 over all folds, and from 0.239 to 0.206 with JET in test. As a designer, I fix "type-I ELMy baseline" as an assumption, so it works as a scenario label. Whether small ELMs are reached, however, is an outcome. It is defensible as a conditional ("tau if the plasma runs in this ELM regime") but should be named as a kept, discharge-recorded input in the notes.
   - **`POHM`, `PFLOSS`, `TORQ`.** Ohmic power comes from the loop voltage, and fast losses and torque from beam codes. A designer gets all three from predictive codes. Dropping them with `PHASE` and `HYBRID` changes LightGBM by only 0.03 (0.549 to 0.519, slightly better), so they matter little.
   - **`HYBRID`.** It is coded inconsistently across devices: DIII-D writes `HYBRID`, AUG, JET and JT-60U write `YES`, and 79% of rows are `UNKNOWN`. Under a device hold-out, the `HYBRID` level exists only in DIII-D. Mapping `HYBRID` to `YES` is a one-line cleaning fix (CLEAN). Expected effect: small.

3. **The unit I act on is a machine, but the score counts time slices (MET-1, MET-17).** I make one projection per device or scenario. A device's row count reflects how long and how much its database contributors submitted (JET 2,238 shots, TFTR 2), not how much it matters.
   - **Effect of weighting each device once:** per split, the model ranking under device-weighted RMSE agrees with the per-row ranking at Kendall tau 0.43 to 1.00 (mean 0.71) over 7 models.
     - The order at the top holds both ways: published ITPA20 0.27 per row and 0.30 per device, then OLS with ELM type, then the OLS plus LightGBM-residual hybrid, then OLS.
     - LightGBM's gap narrows: 0.549 against OLS 0.309 per row, 0.561 against 0.377 per device. Its worst error is on JET (bias -0.85 in ln tau, meaning it predicts 2.3 times too short), and per-row scoring weights that error heavily.
   - **Against device weighting:** 4 devices have 2 to 16 rows (TFTR, TDEV, TCV, COMPASS). Each would weigh as much as JET, and TCV and COMPASS are ohmic-dominated H-modes (median POHM/PLTH about 1.0) far from reactor conditions. That makes the score noisy.
   - **My pick:** per-row RMSE on ln tau as declared, with a note on the 80% JET plus AUG share and the device-weighted numbers above. A device weight is the alternative the curator may prefer under MET-17. It is not a clear win here because the small devices are the least reactor-relevant.

4. **Which rows ship: 6,014 ELMy rows instead of the source's Std5 of 5,919.** This does not change my use. The standard set exists to fit ELMy H-mode scalings, and ITPA20 is "for ELMy H-mode plasmas". The anomaly is already noted.

**Would I use this model, and what would make me trust it**

- I would trust a model that **extrapolates monotonically in size, current and power, with sensible exponents.** The 8-input log-linear OLS (0.31) and the published ITPA20 (0.27, in-sample: it was fit on earlier releases of these rows) are what I use today.
- A **log-linear base with a learned correction on all features** scores 0.287 per row. It beats OLS alone on most of the folds without JET (0.299 against 0.345) and is slightly worse with JET (0.263 against 0.239). That is exactly the headroom the field is exploring. The benchmark rewards that model class, which is a reason to ship it.
- **Plain tree ensembles fail on held-out large machines.** LightGBM's per-device bias reaches +1.11 on COMPASS and -0.85 on JET. A physicist would not use them, and the benchmark correctly ranks them low (TP-4 is met: models beat the mean, 1.08, on 9 of 9 folds).
- **What I miss as a practitioner:** a predictive uncertainty. ITPA20's ITER projection is quoted as 3.07 ± 0.46 s, and point RMSE does not score that interval. This is outside what the collection's metrics offer, so I note it only.

**What an expert would change**

- Recode `HYBRID` (`HYBRID` to `YES`). This is a cleaning fix and needs no decision.
- Name `PHASE` and `PLTH` in the notes as discharge-recorded inputs, kept on purpose as the scenario's assumed regime and loss power, with the measured gain (`PHASE`: -0.035 RMSE in OLS). Dropping `PHASE` is the cautious option; I lean to keeping it.
- Add one sentence to `fit_reason` or the time-basis text: the field tests extrapolation by machine hierarchy (Butt et al. 2026), and ITER lies 1.8 times beyond the largest R and 2.9 times beyond the largest Ip in the data.
- Metric: keep `rmse` on ln tau, origin source. Record the device-weighted check above as weighed and not taken (MET-17), or let the curator take it.

**Sources**

- The definition and builder report of this dataset, and the builder's baseline table.
- My own run on the 9 shipped splits (LightGBM and OLS, untuned).
- Verdoolaege et al., Nucl. Fusion 61 076006 (2021), and Hall et al., EPS 2026 proceedings, both as cited in the record.
- Butt, Verdoolaege, Kaye, Kolemen, "Revisiting confinement scalings and fusion performance with a perspective optimized for extrapolation", [arXiv:2604.22728](https://arxiv.org/abs/2604.22728) (2026): the machine-hierarchy and percentile hold-outs, scored by log-space RMSE. No device weighting scheme is stated there or in what I could read of the ITPA20 work.
- [Size-scaling contribution, APS DPP 2023](https://meetings-archive.aps.org/dpp/2023/jp11/86).

</details>

<details><summary>Blind review</summary>

**Blind review: ITPA global H-mode confinement database (DB5), target `log_tau_th`**

Worked only from the clean room (`data.parquet`, `task.md`) and the public web (Princeton Data Commons record).
I opened no other local file.

**Verdict**

**Include with changes.** This is a real, well-known scientific task: predicting the thermal energy confinement time
of a tokamak you have not seen yet, which is how the ITER scaling laws are used. The data look real and the signal is
strong. Two things need fixing: the device-grouped 3-fold split is badly unbalanced, and a sentinel value is left in
`INDENT`.

**What the task is**

- Each row is a steady-state ELMy H-mode time slice from one of 13 tokamaks. `PHASE` takes only HGELM, HSELM, HGELMH
  and HSELMH.
- The target is ln(tau_th) in seconds. Device means range from -4.3 (COMPASS, about 13 ms) to -1.29 (JET, about
  0.27 s). These values are physically plausible.
- The use case is a confinement scaling law for a new device. Fusion physicists fit these laws (IPB98(y,2), ITPA20)
  before a machine is designed or run. Holding out whole devices matches that use.
- Licence: CC BY 4.0, per the Data Commons record ("Creative Commons Attribution 4.0 International").

**Concerns, most serious first**

**1. The device-grouped 3-fold split is badly unbalanced, so the score depends on which fold the big devices land in**

**Evidence**

- Rows per device: JET 2,652 (44%), AUG 2,133 (35%), ASDEX 431, D3D 388, JT60U 100, PDX 97, JFT2M 70, PBXM 59,
  CMOD 45, COMPASS 16, TCV 11, TDEV 10, TFTR 2.
- I assigned devices at random to 3 folds, with 3 seeds. Test folds ranged from 174 to 5,183 rows.
- When JET and AUG are held out together, the model trains on about 830 rows from small or old machines and must
  extrapolate about 1.5 in ln(tau).
- LightGBM RMSE (200 trees, all features) for each fold:

| Seed | Held-out devices | Test rows | LightGBM RMSE |
|---|---|---|---|
| 0 | AUG, D3D, JET, TDEV | 5,183 | 0.64 |
| 1 | CMOD, COMPASS, D3D, JT60U | 549 | 0.88 |
| 2 | ASDEX, CMOD, JET, JT60U | 3,228 | 1.13 |
| any | small-device folds | — | about 0.38–0.41 |

- Mean RMSE over the 9 folds:

| Model | Mean RMSE |
|---|---|
| Predict the training mean | 1.11 |
| IPB98(y,2), fixed published coefficients, no fit | 0.36 |
| Log-linear fit on the 8 standard scaling variables | 0.45 |
| LightGBM on all columns | 0.60 |
| LightGBM on all columns plus the log scaling variables | 0.58 |

- R² inside a single held-out device is meaningless here. It is often below -3 because the variance within one
  device is small.
- A row-level random split gives R² = 0.98. Device grouping is therefore essential, and the task as defined uses it
  correctly.

**What I would change**

- Build the folds so the big machines are spread across them, for example:
  - JET in one fold, AUG in another, and the remaining devices balanced by row count; or
  - leave-one-device-out on the devices with at least about 50 rows.
- Consider dropping TFTR (2 rows), or merging the tiny devices (TFTR, TDEV, TCV, COMPASS) into one fold.
- Use RMSE or MAE on ln(tau) as the metric, not R².

**2. Sentinel value left in `INDENT`**

**Evidence**

- 825 rows have `INDENT = -9,999,999`, and all of them are JET. Real values run from 0 to 0.20.
- This drags the column mean to -1.38e6.
- Smaller sentinels:
  - `ENBI` (35 rows) and `FUELRATE` (3 rows) hold -9.999e-09.
  - `POHM` has 8 negative values. These may be real (current ramp or transformer effects).

**What I would change**

- Set `INDENT` values below -1 to NaN.
- Map the -9.999e-09 values to NaN or 0, following the DB5 documentation.

**3. Hardware and era columns act as device fingerprints**

**Evidence**

- `WALMAT`, `DIVMAT`, `LIMMAT`, `EVAP`, `ECHFREQ`, `ICFREQ`, `ICANTEN`, `PREMAG` and `CONFIG` almost identify the
  device. For example, `WALMAT = IN/C` occurs only on JET, and `C-W` and `W` occur only on AUG.
- Under a device holdout they cannot be used to look up a device's level, but trees can split on them spuriously.
- This is part of why LightGBM extrapolates worse than a 9-parameter power law.

**What I would change**

- Keep them, because ITPA itself studies wall-material effects. The README should say that most of these are device
  identity proxies.
- Optionally, offer the log-transformed engineering variables. LightGBM does not need them, but they help linear and
  neural models.

**4. Shared variable between the target and the features (not a leak, but worth stating)**

**Evidence**

- tau_th = W_th / P_loss, where P_loss is roughly POHM + absorbed auxiliary power - dW/dt.
- The heating-power columns (`POHM`, `PNBI`, `PICRH`, `PECRH`, `PINJ`, `PFLOSS`) are in the features. P_loss itself
  and W_th are not, which is correct.
- Using these columns is standard practice: the scaling laws use power as an engineering input, and the power is
  known before the shot.
- The IPB98 residual with P = POHM + PNBI + PICRH + PECRH has mean 0.04 and SD 0.29 (correlation 0.95).
- P enters the target with exponent -1, so part of the "signal" is the known 1/P dependence. Fusion literature
  criticises this, but it is the accepted framework.

**What I would change**

- Nothing in the data. Mention it in the README.

**5. Rows within a device are not independent**

- Many rows are time slices of the same discharge or session.
- The device grouping makes this harmless for the split. It does mean the effective sample size is closer to 13
  devices than to 6,014 rows, which feeds back into concern 1.

**6. Minor points**

- `IEML` is missing in 49% of rows.
- `XPLIM` is missing in 48% and has 914 negative values; these may be legitimate signed distances.
- `TORQ` is missing in 84%.
- `HYBRID` takes both `YES` and `HYBRID` as values (454 and 101 rows), which may be the same category coded twice.
- `PELLET` has a single row with `D` next to `GP_D`, which looks like an inconsistent code.
- There are no exact duplicate rows, and no duplicates on (device, IP, BT, NEL, PINJ).

**What I could not check**

- I could not see how the 6,014 rows were selected from DB5. I did not download the xlsx (Globus) or read the
  paper's subset definitions (STD5, ITER-like subset). So I cannot confirm the filter is the published ELMy subset,
  or that `log_tau_th` is the DB5 TAUTH column and not a recomputed value.
- I could not confirm the DB5 sentinel conventions for `INDENT`, `ENBI` and `FUELRATE`.
- I did not read the EPS 2026 proceedings link.
- IPB98(y,2) was fitted on the older DB3, which overlaps these devices. Its low RMSE is therefore somewhat optimistic
  as a "physics baseline".
- The tool's actual fold assignment is not given. My folds are random device-to-fold assignments, so the exact
  imbalance in the shipped splits may differ.

</details>

<details><summary>Task gamer</summary>

**Task gamer: itpa_hmode_confinement_db5**

Kit: the participant kit (6,014 rows, 13 devices, 9 device-held-out splits, RMSE on ln tau_th).

**Verdict:** the rows themselves resist gaming. There are no copies across devices, and no order, format, group-statistic or neighbour leak. The one real exploit is outside knowledge: published confinement scaling laws (IPB98(y,2), ITPA20, the Std5 fit) were fitted on these same devices, held-out ones included. Using them cuts RMSE from 0.306 (best honest model) to 0.24-0.25. The biggest score effect is not an exploit at all: an untuned tree model cannot extrapolate across machine size.

**Scores (mean RMSE over 9 splits; lower is better)**

| Model | Mean | Per split (r0f0..r2f2) |
|---|---|---|
| B0 untuned LightGBM on `features()` | 0.560 | 0.345 0.561 1.222 0.378 0.598 0.610 0.408 0.650 0.273 |
| B0 + random-noise column (3 seeds) | 0.558-0.564 | per-split spread up to 0.06 (r1f2 0.592-0.653) |
| H1 OLS log-linear, IPB98 variables, fit per fold | 0.326 | 0.228 0.493 0.221 0.386 0.234 0.242 0.390 0.248 0.494 |
| H2 LightGBM on the H1 residual (best honest) | 0.306 | 0.179 0.468 0.218 0.318 0.235 0.250 0.278 0.309 0.497 |
| O1 same OLS fitted on all rows, test devices included (oracle) | 0.220 | 0.209 0.257 0.170 0.259 0.208 0.185 0.281 0.181 0.231 |

**Exploits ranked by gain**

| # | Exploit | Script | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Published scaling law, used as the prediction (Std5 table fit 0.071·I^1.2…; IPB98(y,2); ITPA20), or as an offset with LightGBM on the residual | attack E1-E3, E1b | 0.306 (H2) / 0.560 (B0) | 0.241 (IPB98 + LGBM residual); 0.253 Std5; 0.261 IPB98; 0.270 ITPA20 | vs H2: +0.065 mean, per split -0.06 to +0.23 (r2f2 0.497->0.268, r0f1 0.468->0.290; r0f0 and r2f1 worse); vs B0: +0.32 | Partly. A real new machine would use such a law, but one fitted without that machine. Here every held-out device helped fit the coefficients (the oracle OLS on all rows reaches 0.220; the per-fold OLS reaches 0.326). | Cannot be fixed in the data. State in the task that coefficients fitted on this database (IPB98, ITPA20, DB5 fits) are outside information, or hold out a device that postdates IPB98/ITPA20 (none here). |
| 2 | Power-balance residual (PLTH - (POHM+PNBI-PFLOSS+PECRH+PICRH))/PLTH, essentially -dW/dt/P, taken from the stored-energy trace | attack E4, E4b | 0.560 (B0) / 0.326 (H1) | 0.529 / 0.325 | B0: +0.032 mean (per split +0.003 to +0.075; the noise spread on the mean is 0.006). OLS: +0.002, nothing. | Unclear. dW/dt is measured from the same energy signal that sets the label. A design-point prediction assumes dW/dt≈0. | Mild: nothing needed for honest models. If strictness is wanted, replace PLTH with the heating-power sum, but that costs honest OLS 0.045 (C1 below), mostly on ASDEX. |

Neither exploit uses the rows themselves: #1 is outside knowledge, and #2 is small and model-dependent.

**Flaws that hurt an honest model**

| What is wrong | Honest choice that avoids it | Baseline | Honest alternative | Fix to the task |
|---|---|---|---|---|
| Several splits train only on small or mid-size machines and test on JET/AUG (r1f2: 1,159 train rows, 4,855 test rows; r2f1: 1,217 / 4,797; r0f2 tests JET without it in training). Tree models cannot extrapolate tau above the training range: B0 scores 1.22 on r0f2. | Log-linear (power-law) OLS, or a tree on its residual | 0.560 | 0.306 (H2), 0.326 (H1) | Not a defect of the data. JET and AUG hold 80% of the rows, though, so these folds dominate. Report per-device RMSE, or weight devices equally, if the goal is new-machine generalisation. |
| Rows outside the standard ELMy set (PHASE HSELM/HGELMH/HSELMH, 2,455 rows) | Train on HGELM only | 0.306 (H2) | 0.318 (hybrid), 0.320 (OLS) | None: dropping them does not help. |

**Findings**

1. **Published scaling laws.** IPB98(y,2) was fitted on DB3, and ITPA20 and the Std5 fit (EPS 2026 proceedings, Table 1) on DB5. All of these contain the 13 devices of this kit. As a fixed formula, the Std5 fit alone scores 0.253, against 0.326 for the same power law fitted per fold. LightGBM on the IPB98 residual reaches 0.241. The oracle OLS fitted on all rows (0.220) shows the gain is what the coefficients learned from the held-out machines. Mildest fix: a task note forbidding published coefficients.
2. **dW/dt in PLTH.** PLTH matches POHM+PNBI-PFLOSS+PECRH+PICRH within about 1% for most devices, but not for ASDEX (median -13%, mean -22%). The leftover is a dW/dt-type correction. As an explicit feature it gains 0.03 for LightGBM and nothing for OLS. Replacing PLTH with the heating sum loses 0.045 for OLS (0.326 -> 0.371). PLTH is the standard scaling input, so I count it as signal. What would decide it: the DB5 definition of PLTH, and whether ASDEX's gap is dW/dt or a different absorbed-power accounting.

**Attacks that found nothing**

- Formats (decimals per numeric column + NA flags) alone: 0.941, worse than a constant. Added to the baseline: 0.557 vs 0.560, inside noise. Added to the hybrid: 0.309 vs 0.306.
- Exact feature-row duplicates: 0. Across devices: 0.
- Row order: lag-1 correlation of the OLS residual in file order is -0.003. Within-device correlation of the label with position is |r| ≤ 0.09. The row position as a feature (hybrid): 0.306 -> 0.306. Within-device position percentile: 0.309.
- Test-group statistics (device means of the physics variables over the test rows, which `context: none` forbids): OLS 0.452 and LGBM 0.595, both worse. Device row count: 0.569, worse.
- Label of the 5 nearest training rows in physics space: 0.673, worse.
- Sibling machines (PDX/PBX-M share a vessel; ASDEX/AUG share a site): the hybrid's PBXM error is large whether or not PDX is in training (0.70/0.88 with PDX, 0.30 also with PDX). No sibling advantage.
- ITPA20 with a per-fold intercept refit: 0.282, worse than the raw formula.
- No weight column and no time column. No columns look standardised or rank-transformed (raw SI units).

**Not checked**

- Lookup of rows in the published DB5 file. The Princeton DataCommons record exists; I did not download the data, and it would work trivially.
- The exact DB5 definitions of PLTH and PFLOSS.
- Tuned GBMs and other model families.
- The 2026 arXiv residual-learning paper (arXiv 2608.20684) and the leave-one-tokamak-out write-up from the search. Per the search summary, they report that flexible models lose when a whole machine is held out. This matches B0 against H1.

Sources: [EPS 2026 proceedings](https://indico.ukaea.uk/event/449/contributions/1660/attachments/578/978/EPS_proceedings_2026.pdf), [DB5 data record](https://datacommons.princeton.edu/discovery/catalog/doi-10-11578-1814950), [arXiv 2608.20684](https://arxiv.org/pdf/2608.20684)

</details>

<details><summary>Precedents</summary>

**Precedent check: itpa_hmode_confinement_db5 (2026-11-27)**

**Verdict:** mostly consistent. The split, the two group warnings, the metric and the feature transforms follow
precedent. Three decisions depart from it with no fact written down that sets this case apart: `PLTH` kept as a
feature (LEAK-41), two of nine splits that train on 19-20% of the rows (no grouped precedent below about 56%), and
`PHASE`/`HYBRID` kept (LEAK-10). A fourth, the published scaling law against the models (TP-4), is a check that was not
run in the form TP-4 asks for. There is a fact that sets this case apart, and it should be written down.

Sources: the decision register (6,814 decisions), the sibling definitions under the same leaf
and of the same collection type, the Cases tables of `task_probes.md`, `metrics.md`, `splits.md` and
`leak_checks.md`, and the column and split auditors' runs (the column auditor's fits,
the split auditor's report). I scored the published IPB98(y,2) formula on the shipped rows myself (pandas,
arithmetic only).

**Decision by decision**

| Decision | Closest precedents | Reading |
|---|---|---|
| Grouped by device, leaf `L-PLACE.groups`, `UnseenGroup` | heart_disease (3 hospitals, kept 2026-10-27), gossis_icu_hospital_mortality, early_learning_predictors (same leaf); airfoil_self_noise's chord question ("difficulty decides nothing", SPLIT-4, 2026-10-20) | consistent. Issue 1's options C (JET/JT-60U always in training) and D (random rows) would choose the split by how hard it is, which SPLIT-4 and the airfoil precedent rule out |
| Accept `groups_test_groups_few` | heart_disease (3 hospitals, Lennart), huesken_sirna_efficacy (30 genes, Myunghwan / Lennart 2026-11-04), airfoil_self_noise (33 setups), sat11_hand_algo_runtime (32 families, Andrej 2026-11-23), lung_cancer_epithelial_genexp (6 periods), online_shoppers (months, Andrej 2026-11-19), sendy (Andrej 2026-11-23) | consistent. Every accepted text names three things: the groups are all the source has and holding one out is the use case, how many units each fold scores, and the signal across groups shown by several model families (SPLIT-27). The builder's draft has all three (RF 0.41, LGBM 0.45 per row across devices; smallest test fold 290 rows) |
| Accept `groups_largest_share_high` | heart_disease ("Cleveland is a real hospital, one of three"), online_shoppers (November 44%, the same share as JET here), sendy (22.6%) | consistent. JET is one machine, not a catch-all value. The precedents also state the training share when the large group is in test (heart_disease 62%, online_shoppers 56.4%, sendy 59.5-63.2%). Here that share is 48% for JET alone and 19-20% for JET with AUG; see departure 2 |
| Target `ln TAUTH`, identity scale, `rmse` | ames_housing (`rmse` on the shipped `log_SalePrice`, origin source); the house default for a log target is `rmsle` with `target_transform="log"` (house_sales, perth_house_prices, houses, diamonds, video_transcoding_time_prediction) | departs from the default, and the data gives a reason: tau runs from 0.009 to 1.32 s (median 0.13), so log1p(tau) is close to tau itself (sd 0.115 against 0.795 for ln tau). `rmsle` would score near-absolute seconds, dominated by JET and JT-60U, not the field's log scale. Ames is the precedent for RMSE on a shipped log. Write the reason into the notes so MET-3's default is not read as forgotten |
| Origin `source`, not `fallback` (MET-5) | open_soil_spectral_library (the source's tuning criterion, RMSE on log1p, kept as source; Lennart 2026-11-04); forest_fires (ranked by MAD: kept); gallstone_disease and heart_disease (several metrics side by side: fallback) | consistent if Hall et al. fit by least squares on the log. The fitting criterion is then RMSE on ln tau, and R^2 is the same quantity rescaled per fold, as in open_soil. The fallback for regression would be `rmse` too, so the score is the same either way; only the label changes. The claim auditor should confirm the fit criterion in Hall et al. |
| No log-transformed input features (issue 1, option B) | CLEAN-2 (scaling is the pipeline's job); memory rule "minimal preprocessing" | consistent with A. Logs of positive inputs would also change nothing for tree models (a monotone transform), only for linear ones |
| Rows: DB5 standard set, ELMy, no spherical tokamaks (6,014; the source counts 5,919) | "source task before our own"; PROV-13 | consistent: the source's selection, as far as the release's flags allow. The anomaly is written down |
| Collection type `Experimental Results` | the `Expanding Science Catalogue` records (superconductivity, open_soil_spectral_library: a scientific database that grows by releases) | a judgement call: the ITPA database grew release by release (DB2 to DB5), which reads like a catalogue. The catalogue walk (CAT.next-items: "items from elsewhere (other sites or instruments)" leads to no, then the family-key step) also reaches a grouped split on the device, so no split changes. No item needed |

No drift found. The group-warning acceptances by Lennart (2026-10-27), Myunghwan (2026-10-26), and Andrej (2026-11-19,
2026-11-23) read the same. No third exception of one kind turned up.

**Departures for the curator**

**1. Keep `PLTH`, the denominator of the target, as a feature?**

* **Problem:**
  - The target is `TAUTH = WTH / PLTH` (codebook 138), and `PLTH` is the realised thermal loss power: heating minus
    dW/dt minus fast-ion losses. Its dW/dt term moves with the stored energy, which is the target's numerator.
  - LEAK-41 keeps a rate target's realised denominator out of the features, whatever it scores[^l41]. noaa_afsc_bottom_trawl_survey_cpue
    dropped the area swept (Lennart, 2026-11-06), the planned effort reaching the model through region and date.
    fremtpl2, frempl_french_motor_personal_line and msha_mine_injury_frequency kept the realised exposure out of the
    features (2026-11-06 to 2026-11-08).
  - The definition keeps `PLTH` because every scaling law regresses on it. That is the field's convention, not a fact
    about when `PLTH` exists. The heating powers (`PNBI`, `PICRH`, `PECRH`, `POHM`) already ship. They are the part
    known at the start, which is what LEAK-41 says to ship.
  - Measured (column auditor, 9 shipped splits, RMSE of ln tau): untuned LightGBM 0.549 with `PLTH`, 0.539 without,
    0.535 with the heating sum in its place. A least-squares fit on 8 log inputs scores 0.309 with `PLTH` and 0.414
    with the heating sum. Within a device, the fitted power exponent is -0.69 on `PLTH` and about 0 on the heating sum.
    The scaling law's power dependence sits in the realised denominator.
  - PLTH / summed heating: median 0.94; device medians range from 0.53 (TFTR) and 0.59 (PDX) to 1.00 (TDEV).

| Option | Pro | Con |
|---|---|---|
| a. Keep `PLTH`, with the distinguishing fact written down: in a steady slice dW/dt is small, and a design team sets P_loss (ITER's projection takes P_loss as given), so the realised value stands for a planned one | the field's own task; the published laws are defined on it | LEAK-41 is a Must and does not yield to convention; the -0.69 against 0 exponent says the realised part carries the dependence |
| b. Drop `PLTH`, keep the heating powers (the planned part) | follows noaa and the exposure precedents; trees lose nothing (0.549 to 0.539) | linear and physics-shaped models lose 0.10; the task no longer matches the published scaling laws |
| c. Replace `PLTH` with `PLTH` minus the dW/dt term, if the release has dW/dt (`DWDIA`/`DWMHD` are dropped as stored-energy derivatives) | keeps the loss-power concept without the outcome-driven part | still includes the fast-ion loss correction, which is computed after the shot; needs a check that the term can be rebuilt |

**Recommendation:** a only if the curator accepts the steady-slice fact as what sets this apart from noaa. Otherwise b.
Either way, the gain and the fact go in the notes.

**2. Two of nine splits train on 19-20% of the rows: accept, or keep JET and AUG apart?**

* **Problem:**
  - JET (44%) and AUG (35%) share a test fold in splits 1/2 and 2/1. Those splits train on 1,159 and 1,217 rows of
    the eleven small devices (split auditor).
  - No accepted grouped definition trains below about 56% when its largest group is in test: online_shoppers 56.4%,
    sendy 59.5%, heart_disease 62%. The nearest rule is temporal: SPLIT-14 sets a 50% floor, 30% only as the
    curator's exception and never below[^s14]. It does not bind grouped splits, but its reason does: "a much smaller
    train side is too unlike the real application". ITER is projected with JET and AUG in the fit.
  - The ranking does not change on those two splits (OLS 0.24 against LightGBM 0.58-0.62), but they carry 2 of the 9
    scores.

| Option | Pro | Con |
|---|---|---|
| a. Accept as is. What sets it apart: a grouped split with 13 fixed devices, and the floor is written for windows | no code change; the use case is still held out | a train side no precedent went near; the splits comment must name the two splits and their shares |
| b. Assign folds so JET and AUG never share a test fold (split auditor's B) | every split trains on at least about 44%; each repeat holds JET out once | a constrained group assignment, possibly a code change; not done on any v0.2 definition yet |

**Recommendation:** b if `Grouping` can express it; otherwise a, with the shares in the splits comment.

**3. Keep `PHASE` and `HYBRID`, classified from the discharge?**

* **Problem:**
  - The definition says both are "recorded from the discharge". LEAK-10 drops a field whose timing is known to be
    late[^l10]. LEAK-38's keep-with-a-note applies only when the timing is undocumented, in data the owner released
    for its own challenge[^l38]. Neither condition holds here.
  - Measured gain: none (LightGBM 0.549 with, 0.550 without).

| Option | Pro | Con |
|---|---|---|
| a. Keep. What sets it apart: the ELMy regime is the design's target (ITER's baseline is a type-I ELMy H-mode), so the planned regime is known at the prediction point | the actor plans the regime | the column holds the regime observed, not the one planned; no precedent keeps a known-late field |
| b. Drop both (the builder's cautious option) | follows LEAK-10; costs nothing measured | loses the ELM-type split the source fits within |

**Recommendation:** b. It follows LEAK-10 and costs nothing measured.

**4. The published scaling law against the models (TP-4)**

* **Problem:**
  - TP-4 step 1 compares a formula the field publishes with the best methods, paired per split. A formula that beats
    them is proof of `Trivial`[^tp4]. audiology_diagnosis (a textbook rule) and ljubljana_breast_cancer (a published
    prognostic index) were retired on it (Andrej, 2026-11-10).
  - IPB98(y,2) scores 0.264 mean RMSE and beats untuned LightGBM on 8 of 9 shipped splits (all but 2/2), and the
    least-squares refit on 7 of 9. On the 4,689 shipped rows outside its 1998 fitting set (`DB3V5` not 1) it scores
    0.228; on JET's 2,346 later rows, 0.206. Tuned methods were not run.
  - What sets it apart: TP-4 counts only "a rule not fitted on these data". IPB98(y,2) was fitted on 1,325 of the
    shipped rows (`DB3V5` = 1), which cover 11 of the 13 devices. ITPA20 was fitted on DB5.2.3 itself. Their
    coefficients have seen every test device. The same form refitted on each training side scores 0.309. That refit
    is a learned method, and with a tree on its residual it reaches 0.287 (split auditor).

| Option | Pro | Con |
|---|---|---|
| a. Not a TP-4 rule, because it was fitted on these devices. Write that fact and the numbers in the notes | true to TP-4's wording; the refit form is what a participant can learn | the 1998 formula still beats untuned trees on rows it never saw |
| b. Treat it as a TP-4 rule and run tuned methods on the 9 splits; a match makes the dataset a candidate to drop | the strictest reading of the amended TP-4 | scores a formula against the rows and devices it was fitted on |

**Recommendation:** a. The builder's checklist marks "Worth benchmarking" as passed with no TP-4 line. Add one, so
this case is not later read as an exception to audiology and ljubljana.

[^l41]: **LEAK-41** (Must): a column the task uses as a rate target's denominator, set or cut after the prediction
    point, is never a model input; a part known at the start ships as its own column; the definition reports the
    column's gain.
[^s14]: **SPLIT-14** (Must, temporal): every window trains on at least 50%; down to 30% as the curator's exception,
    never below.
[^l10]: **LEAK-10** (Must): a feature holds only what existed at the prediction point; a column recorded after the
    outcome is out.
[^l38]: **LEAK-38** (Should): fields of undocumented timing in data the owner released for its own challenge stay
    with a `Potential leak, kept on purpose:` note.
[^tp4]: **TP-4** (Must, amended 2026-11-12): a rule not fitted on these data (a formula the field publishes) that
    beats the methods is proof of `Trivial`; one that matches them makes the dataset a candidate to drop.

</details>

<details><summary>Advocate</summary>

**Advocate: itpa_hmode_confinement_db5 (opening brief, 2026-11-27)**

**Position: ship, after the cheap fixes in point 7.** The task, the target, the rows, the split and the metric hold up
under every evidence report. The real problems are a sentinel left in a column, one category spelled two ways, and
a choice on two regime columns. Each one is fixed by dropping or recoding a column (the remedy ladder: fix the
definition). None of them touches the task.

All numbers are RMSE of ln tau, untuned, on the 9 shipped splits, unless stated otherwise.

**1. A real task and the right split (P3 and P4: USE-1 Must, SPLIT-36 Should, SPLIT-4 Must)**

- **Claim:** holding out a whole tokamak is the question the field asks this database: project tau_E for a machine
  whose discharges nobody has seen, as IPB98(y,2) and ITPA20 are used for ITER and SPARC.
- **Evidence:**
  - Every agent that judged the task agrees. The blind reviewer ("a real, well-known scientific task ... holding out
    whole devices matches that use"; verdict: include) worked without our notes. So did the domain practitioner ("a
    held-out tokamak is the question I ask"), the split auditor ("the right split and the right leaf") and the
    precedent checker (consistent with heart_disease, gossis and early_learning on `L-PLACE.groups`).
  - 0 devices are shared between train and test in all 9 folds.
  - The group probe gives an IID R^2 of 0.985 against -0.27 grouped, so the device grouping is what makes the task
    honest.
- **Answers:** "trees fail on the JET folds" (LightGBM 1.20 on fold 0/2).
  - SPLIT-4 is a Must: the split follows the application, not how hard it is. The airfoil precedent rules out options
    C and D of builder issue 1 on the same ground.
  - The fold is winnable. A model bounded by the training target range has a floor of only 0.155 to 0.206 there,
    and OLS + LightGBM on its residual scores 0.232 (split auditor).
  - So the task rewards monotone, physics-shaped extrapolation. That is the use case working, not a defect.

**2. Worth benchmarking. The published laws are not a TP-4 rule (P6: TP-4 Must, SPLIT-27 Should)**

- **Claim:** the task separates model classes, and nothing learned on these rows makes it trivial.
- **Evidence:**
  - Model scores: training mean 1.08, LightGBM 0.549, OLS on the 8 log scaling inputs 0.309, OLS + LightGBM on its
    residual 0.287. Models beat the mean on 9 of 9 splits.
  - Per-row learnability across groups is 0.41 (RF) and 0.45 (LGBM).
  - The task gamer found no exploit in the rows. It tested copies, row order, value formats, test-group statistics,
    nearest neighbours and sibling machines, and none of them gained anything.
- **Answers:** "IPB98(y,2) (0.264) and ITPA20 (0.27) beat the learned models" (precedent checker, departure 4; task
  gamer, exploit 1).
  - TP-4 counts only a rule *not fitted on these data*. IPB98(y,2) was fitted on 1,325 of the shipped rows (`DB3V5`
    = 1), which cover 11 of the 13 devices. ITPA20 was fitted on DB5.2.3 itself.
  - The task gamer's oracle settles where the gain comes from. The same OLS fitted on all rows, test devices
    included, scores 0.220, against 0.326 when it is fitted per fold. The published coefficients score well because
    they have already seen the test machines.
  - This is the audiology/ljubljana test with the opposite answer. Those were rules from outside the data; these
    are fits of the data.
- **Fix:** take precedent checker option (a). Write a TP-4 line in the notes with these numbers, so this case is not
  later read as an exception. Add a sentence to the task that published coefficients fitted on this database are
  outside information.
- **Conceded:** tuned methods were not run. The task gamer's IPB98 + LightGBM-residual (0.241) shows how much
  headroom a physics prior gives. That is a fact for the notes, not a reason to retire.

**3. `PLTH` stays: the realised part carries nothing measurable (P4: LEAK-41 Must, read by its own test)**

- **Claim:** LEAK-41 removes a denominator "whose value is set or cut after the prediction point". `PLTH` is the
  loss power a design team sets (ITER's projection takes P_loss as given). In a steady slice the realised value
  equals the planned one to within a few percent.
- **Evidence (column auditor, the column auditor's fits):**
  - |dW/dt| / PLTH: median 0.7%, 90th percentile 5.6%.
  - Power exponent within a device: -0.695 on `PLTH` and -0.696 on the planned heating sum (POHM + PNBI + PICRH +
    PECRH - PFLOSS, all shipped). The precedent checker's "about 0 on the heating sum" is not in the column auditor's fits, which it
    cites as its source. The measurement says the power dependence sits in the planned power, not in the realised
    correction.
  - Across devices, OLS scores 0.309 with `PLTH` and 0.350 with the heating sum. That gap comes from each device's
    power accounting (ASDEX's PLTH/heating median is 0.88), not from dW/dt.
  - The task gamer's explicit dW/dt feature gains OLS 0.002 and LightGBM 0.03. LightGBM scores 0.549 with `PLTH`
    and 0.539 without it.
- **What sets it apart from fremtpl2 and noaa:** there, the exposure is a duration cut after the prediction point,
  and it scored as a weight-alone predictor. Here no row's planned and realised power differ by more than the
  dW/dt term, and that term carries no gain. LEAK-41's own procedure is to report the column's gain and decide. The
  gain is reported above, and it is nil for the leak part.
- **Fix:** write this gain into the notes, as LEAK-41 asks. Correct the comment "stored-energy derivatives dropped"
  to say that `PLTH` keeps the dW/dt correction (claim auditor, item 5).

**4. The target as released (P3 and P5: USE-5 Must; principles tension "a better version against our own fix")**

- **Claim:** `ln TAUTH` is the thermal confinement time the source recommends and the one ITPA20 was fitted on.
- **Evidence:**
  - The codebook ratio WTH/PLTH holds to 1% on 91.3% of the rows.
  - The exceptions are 523 ASDEX Upgrade rows (24.5% of that device), clustered in 1998-99 and 2017, plus 2 JT-60U
    rows.
- **Answers:** column auditor problem 2 (recompute `ln(WTH/PLTH)` on 525 rows).
  - The recomputed value fits a model trained on AUG's consistent rows better (bias -0.014 against +0.078).
  - But no documented formula reproduces the released value, and the release is the version the field fits on.
    Rewriting a quarter of one device's targets on an inference is our own fix where the source has its own
    version.
- **Recommendation:** keep A and ask the database contacts (D) as a note. B is a defensible alternative, and it is
  a task change, so it gets its own decision item. It moves 525 of 6,014 rows by a median of 8% in tau (about 0.08
  in ln). It does not decide whether to ship.

**5. Metric: RMSE on ln tau is the field's own score (P6: MET-3 Must, MET-5 Should, MET-17 Should)**

- **Evidence:**
  - Hall et al. 2026 report RMSE 0.14 and 0.15 for their log-linear fits. Against sd(ln tau) 0.79 and R^2 of 0.96
    or more, that size fits the natural log, our scale (claim auditor, MET-3).
  - Butt, Verdoolaege, Kaye and Kolemen 2026 score their extrapolation tests by "the log-space RMSE".
  - The scorer matches a hand-computed RMSE on 9 of 9 folds.
  - `rmsle` would score near-absolute seconds (log1p(tau) has sd 0.115), so the departure from the house default is
    justified, as on ames_housing (precedent checker).
  - Source or fallback (MET-5): the fallback for regression is `rmse` as well, so the score is identical either way.
- **MET-17 (device weighting) does not apply.** It weights a unit once when its extra rows are "repeats the source's
  protocol made". The slices here are distinct operating points (scans of current, power and density), and each is
  its own projection (SPLIT-23).
  - The practitioner measured the effect anyway: Kendall tau 0.43 to 1.00 between per-row and per-device rankings,
    and the top order is the same both ways.
  - Device weighting would give TFTR's 2 rows the weight of JET's 2,652.
- **Fix:** add "in-sample, on subsets of Std5" to `original` (claim auditor, MET-2). The score does not change.

**6. Accept both group warnings. The JET+AUG folds need a note, not a new split (P4: SPLIT-27, SPLIT-36)**

- **Evidence:**
  - `groups_test_groups_few`: 13 devices are all the source has. The precedents heart_disease, huesken, airfoil,
    sat11 and sendy accepted the same warning with the same three facts, and the builder's draft names them.
  - `groups_largest_share_high`: JET is one real machine at 44%. online_shoppers was accepted at the same share.
- **Answers:** "two splits train on 19-20% of the rows".
  - SPLIT-14's floor is written for temporal windows.
  - The ranking on those two splits matches the other seven (OLS 0.24 against LightGBM 0.58-0.62), so they do not
    distort the comparison.
  - Leave-one-device-out, the alternative, makes TFTR's 2 rows a fold (split auditor).
- **Fix:** name the two splits and their training shares in `splits_comment`.
  - The split auditor's option B (JET and AUG never in the same test fold) is a fine improvement if the API can
    express it. In a quick look I found no fold-assignment option on `Grouping`. That is unverified, and B is not
    needed to ship.

**7. Concede the real defects. Each is a one-line fix in `_clean` (P7: CLEAN-14 Should; P4: LEAK-10 Must)**

- **Sentinels (blind reviewer):** `INDENT` holds -9,999,999 on 825 JET rows. The README shows a minimum of -1e7
  and a mean of -1.38e6, against real values of 0 to 0.20.
  - `ENBI` (35 rows) and `FUELRATE` (3 rows) hold -9.999e-09.
  - Fix: set them to missing. This is a real bug the builder's checklist missed, and it is cheap and safe.
- **`HYBRID`:** "HYBRID" occurs only on D3D and "YES" only on AUG, JET and JT-60U (claim auditor). Map "HYBRID" to
  "YES". If the curator reads it as an outcome (improved H-mode is classified after the discharge), drop it
  instead: LightGBM loses nothing either way.
- **`PHASE`:**
  - The case for keeping it: it can stand as the scenario's assumed ELM regime. The practitioner leans to keep, and
    the rows are already selected on ELMy H-mode, as the source does.
  - The case against: it records the ELM type observed in the discharge, and `ELMTYPE` was dropped for that reason
    (column auditor).
  - Its gain: OLS 0.309 to 0.274, LightGBM nil.
  - LEAK-10 is a Must, and I cannot show the regime was planned rather than observed. So I do not oppose dropping
    it, which costs the trees nothing. If it stays, it needs a `Potential leak, kept on purpose:` note with that
    gain.
- **`Q95`:** keep it.
  - q95 is a design specification (ITER's baseline is specified at q95 about 3). This is domain knowledge, not a
    measurement.
  - Across devices it makes OLS worse (0.309 to 0.435) and leaves LightGBM unchanged (0.549 to 0.547). The
    within-device beta channel the column auditor found therefore gives a participant no advantage on the shipped
    splits.
  - A note covers it.

**Judgment record (draft):**

- Validity: USE-1 holds (fit approximate, correctly stated); SPLIT-36 and SPLIT-4 hold; LEAK-41 holds for `PLTH`
  (gain reported, leak part nil); LEAK-10 triggered for `PHASE` and `HYBRID` (fix: drop, or keep with a note at the
  curator's call).
- Value: TP-4 does not apply to the published laws, which were fitted on these devices; models beat the mean on 9 of
  9 splits.
- Quality: CLEAN-14 sentinels and `HYBRID` coding fixed.
- For the curator: the AUG target rows (A or B), and `PHASE` (keep with a note, or drop).

</details>

<details><summary>Critic</summary>

**Critic: itpa_hmode_confinement_db5 (opening brief, 2026-11-27)**

**Position: ship only after changes.** The task is real: projecting tau_E for a machine the model has not seen is the field's question, and the grouped split is the right family. But the definition keeps four inputs that the discharge itself produced, one of them under a Must that does not give way to "every scaling law uses it". A quarter of one device's targets break the codebook's own definition. Sentinel codes ship as numbers. And the one comparison TP-4 requires was never written down. All of these can be fixed in the definition. None of them calls for exclusion.

Ranked by principle (validity, then value, then quality) and by strength within each.

**1. The ASDEX Upgrade target is a different quantity on 24.5% of its rows (USE-5, Must; P3)**

- **Problem:** 523 of AUG's 2,133 rows (plus 2 JT-60U rows) break `TAUTH = WTH/PLTH`, the codebook definition the record cites. On those rows the median ratio is 1.081 and the range runs from 0.67 to 1.48. Every other device matches within 1% (column auditor, claim auditor 13).
- **Evidence that this is not noise:** the bad rows cluster by campaign: 92% of 1998, 100% of 1999 and 100% of 2017. A log-linear fit on AUG's consistent rows predicts the bad rows with RMSE 0.267 and bias +0.078 against the released TAUTH, but RMSE 0.213 and bias -0.014 against ln(WTH/PLTH). No documented denominator reproduces the released value (at most 7% of those rows within 1%).
- **Effect:** about 9% of all rows carry a label that follows another rule. Whenever AUG is in test (3 of 9 splits, 35% of the rows), part of the score measures that undocumented correction, not confinement.
- **Remedy (mildest):** recompute the target as ln(WTH/PLTH) on every row, which is the codebook definition and changes 525 rows, and note it. If the curator prefers the released value, ship it with `fit` reason and notes naming the gap, and ask the ITPA contacts. Either way this is a task change and needs its own decision item.

**2. `PLTH` is the target's realised denominator (LEAK-41, Must; P4)**

- **Problem:** the target is WTH/PLTH. `PLTH` is the loss power measured after the shot: heating minus dW/dt minus fast-ion losses. LEAK-41 keeps a rate target's realised denominator out of the features "whatever it scores". It also says "a part known at the start ships as its own column", and here those parts (`POHM`, `PNBI`, `PECRH`, `PICRH`, `PFLOSS`) already ship.
- **Evidence:**
  - The gap between PLTH and the summed heating correlates -0.95 with DWDIA/PLTH (claim auditor), so `PLTH` carries the stored-energy derivative the comments claim was dropped.
  - On the 9 shipped splits, OLS on the 8 logs scores 0.309 with `PLTH` and 0.350 with the heating sum. The loss is concentrated on the three ASDEX folds (0.466 → 0.580, 0.401 → 0.487, 0.421 → 0.515; column auditor, the column auditor's fits).
  - LightGBM scores 0.549 with `PLTH` and 0.539 without it.
  - The task gamer's power-balance residual gains LightGBM 0.032, five times the noise spread of 0.006.
- **Precedent:** noaa_afsc_bottom_trawl_survey_cpue, fremtpl2, frempl and msha all dropped the realised denominator. "The field's convention" is not a fact about when the value exists.
- **Correction to the record of evidence:** the precedent checker says the within-device power exponent is "about 0 on the heating sum" and that OLS with the heating sum scores 0.414. Its own cited source says otherwise: the column auditor's fits gives exponents of -0.696 on the heating sum and -0.695 on `PLTH`, and 0.350 for OLS. The physics survives without `PLTH`, which makes dropping it cheap.
- **Remedy:** drop `PLTH`; the planned parts stay. Report the gain in the notes, as LEAK-41 requires. If the curator keeps it, the distinguishing fact (a steady slice, dW/dt with a median of 0.7%) and the -0.95 correlation must be written down as a `Potential leak, kept on purpose:` note. The curation comment saying the stored-energy derivatives were dropped must also be corrected.

**3. `PHASE` and `HYBRID` are classified from the discharge (LEAK-10, Must; P4)**

- **Problem:** the definition drops `ELMTYPE` as "an outcome of the discharge a design does not know", yet keeps `PHASE`, which holds the same information. All type-II ELMs are in HSELM/HSELMH and nearly all type-I ELMs are in HGELM/HGELMH (column auditor). The definition itself says both columns are "recorded from the discharge". `HYBRID`'s "improved H-mode" is a label given after achieved confinement.
- **Evidence:**
  - `PHASE` dummies lower OLS from 0.309 to 0.274 over the 9 splits, and from 0.239 to 0.206 with JET in test (domain practitioner).
  - Within a device, log H98 shifts from +0.065 (HGELM) to -0.124 (HGELMH) by `PHASE`, and by +0.31 / +0.22 / -0.16 for HYBRID / YES / NO.
  - Dropping both costs LightGBM nothing (0.550 against 0.549).
- **Why the exceptions do not apply:** LEAK-38's keep-with-note covers only fields of undocumented timing, and here the timing is documented. The "designer plans type-I ELMy" argument covers at most large versus small ELMs, not the observed frequency suffix or the improved-H label. The rows are already restricted to ELMy H-mode, which is the planned regime.
- **Remedy:** drop `PHASE` and `HYBRID`, consistent with the `ELMTYPE` drop. The weaker alternative is to keep only large versus small ELMs, with a kept-on-purpose note giving the 0.035 gain.

**4. `Q95` carries beta through the equilibrium fit (LEAK-10, graded weak; P4)**

- **Problem:**
  - `Q95` is "from an MHD equilibrium fit". On ASDEX the codebook formula multiplies it by (1 + 0.5 BEILI2^2), and BEILI2 is a stored-energy quantity the definition drops.
  - The builder's justification ("the scaling laws' own inputs") is wrong for `Q95`: neither IPB98(y,2) nor ITPA20 uses it.
- **Evidence:**
  - Within a device, log(Q95/q_cyl) correlates 0.49 with BEILI2 and 0.36 with H98. It lowers the in-sample RMSE from 0.178 to 0.153.
  - Across devices it is unstable: one fold goes from 0.30 to 0.76, another from 0.47 to 0.22 (claim auditor). Without it LightGBM scores 0.547 against 0.549.
- **Remedy:** drop `Q95`. Its design part is already in `IP`, `BT`, `AMIN`, `RGEO` and `KAPPA`. This is a weaker point than 2 and 3, and I would accept a kept-on-purpose note if the curator weighs it so.

**5. Two of nine splits train on 19-20% of the rows (SPLIT-14's reason, Should by analogy; P4)**

- **Problem:** JET (44%) and AUG (35%) share the test fold in splits 1/2 and 2/1. Those splits train on 1,159 and 1,217 rows of small machines, and split 0/2 trains on 48%. The use case never looks like this: ITER is projected with JET and AUG in the fit.
- **Evidence:** no accepted grouped definition trains below about 56% with its largest group in test (online_shoppers 56.4%, sendy 59.5%, heart_disease 62%; precedent checker). SPLIT-14 binds windows, not groups, but its reason applies: "a much smaller train side is too unlike the real application". These two splits carry 2 of the 9 scores. The blind reviewer flagged the imbalance unprompted.
- **Remedy:** assign folds so that JET and AUG never share a test fold. Every split then trains on at least about 44%, and each repeat holds JET out once. If `Grouping` cannot express this, accept the warnings with both splits and their training shares named in `splits_comment`. Leave-one-device-out is not the answer (TFTR has 2 rows).

**6. The published law beats every learned method, and TP-4 was not run (TP-4, Must; P6)**

- **Problem:** the builder's checklist marks "worth benchmarking" as passed, with no TP-4 line.
- **Evidence:**
  - IPB98(y,2) as a fixed formula scores 0.264 and ITPA20 scores 0.27.
  - The best learned methods found by the panel score worse: OLS plus a LightGBM residual 0.287 (split auditor), the task gamer's best honest model 0.306, OLS 0.309, LightGBM 0.549.
  - On the 4,689 shipped rows outside IPB98's 1998 fitting set, IPB98 scores 0.228, and 0.206 on JET's later rows (precedent checker).
  - The task gamer counts it as the top exploit, with a gain of 0.065 over its best honest model.
- **Effect:** either the formula is a TP-4 rule, in which case it beats the methods and that is proof of `Trivial`, or it is outside information fitted on the test devices, in which case participants who use it win by memory, not modelling. Today neither reading is written down, so this case would later read as an unmarked exception to audiology_diagnosis and ljubljana_breast_cancer.
- **Remedy:** run TP-4 step 1 with tuned methods, paired per split against IPB98 and ITPA20, and record the result with the fact that sets this case apart (the coefficients were fit on 11 or 13 of these devices). Add a task note that coefficients fitted on this database are outside information. In the same pass, add "in-sample, on subsets of Std5" to the metric's `original` (MET-2, claim auditor 25b). Hall's 0.14-0.15 is a fit residual, not a held-out error.

**7. Sentinel codes ship as numbers, and `HYBRID` is coded by device (CLEAN-10, CLEAN-14, Should; P7)**

- **Problem:**
  - `INDENT` = -9,999,999 and `XPLIM` = -9.999e-09 ship on the same 825 JET rows. Real `INDENT` values run from 0 to 0.20, and the sentinel pulls the column mean to -1.4e6.
  - `ENBI` (35 AUG rows) and `FUELRATE` (3 AUG rows) hold -9.999e-09.
  - The builder, the dtype probe (0 flags) and the column auditor ("fine") all missed this. Only the blind reviewer caught it, and I re-counted it on the clean-room data.
  - `HYBRID` writes the same state as "HYBRID" on D3D (101 rows) and "YES" on AUG, JET and JT-60U, so under device hold-out the level is unseen whenever D3D is in test.
- **Effect:** a sentinel is a JET-era fingerprint that tree models can split on, and it corrupts any linear or neural model that does not clip it.
- **Remedy:** a cheap fix with no decision needed: map these codes to NaN in `_clean`, and map "HYBRID" to "YES" if `HYBRID` is not dropped under point 3. Also fix the two writing errors the claim auditor found: the JET-fold sentence quotes 1 of 3 folds (LightGBM 0.58 to 1.20, OLS 0.23 to 0.25), and `PL = PLTH + PFLOSS` holds on 91% of rows, not all.

</details>

<details><summary>Advocate rebuttal</summary>

**Advocate: itpa_hmode_confinement_db5 (rebuttal, 2026-11-27)**

The critic and I agree on more than we disagree:

- The task is real and the grouped split is the right family.
- Nothing calls for exclusion.
- Points 5 and 7 need the same fixes from both of us.

Two points remain open. Point 2 (`PLTH`) is a real dispute. Point 1 (the ASDEX Upgrade targets) is a weighing call.

| Critic's point | My answer | In short |
|---|---|---|
| 1. AUG target | dispute in part | a call for the curator, not a Must failure; ask the ITPA contacts first |
| 2. `PLTH` | dispute | the realised part carries no gain; if LEAK-41 is read strictly, rebuild the planned loss power instead of dropping it |
| 3. `PHASE`, `HYBRID` | concede | drop both |
| 4. `Q95` | dispute, weakly | keep it with a note; the critic accepts that too |
| 5. JET+AUG folds | concede | same remedy as mine |
| 6. TP-4 | concede the line, dispute the reading | the published laws are fits of these devices; record the TP-4 line |
| 7. Sentinels, `HYBRID` coding, writing | concede | includes the `XPLIM` sentinel I missed |

**1. AUG target: dispute in part (USE-5)**

- **What I concede:** the facts. 525 rows depart from the codebook formula and cluster by campaign. A fit on AUG's
  consistent rows agrees better with ln(WTH/PLTH): bias -0.014, against +0.078 for the released value. B is the
  codebook's own definition, so it is not a fix of our own invention as I said in my brief, and I withdraw that
  argument.
- **What I dispute:** that USE-5 forces B now.
  - The released `TAUTH` is what the database owners publish and what ITPA20 was fitted on.
  - A device-specific correction that is undocumented here (for example a fast-ion or radiation term in AUG's
    analysis chain) is as consistent with the clustering by campaign as a stale value is.
  - The size of the effect is bounded. The median shift is about 0.08 in ln tau, on 9% of the rows, against a best
    honest RMSE of about 0.29. It does not change what the task asks.
- **What follows:** a decision item for the curator, as both briefs say. I hold A, with the question to the ITPA
  contacts (D). I do not object to B if the curator prefers the codebook value.

**2. `PLTH`: dispute (LEAK-41)**

- **The critic's own correction supports keeping it.** the column auditor's fits gives a power exponent of -0.695 on `PLTH` and
  -0.696 on the planned heating sum. The dependence the scaling law needs is in the planned power, and the realised
  correction adds nothing to it.
- **Where the OLS gap comes from:** the gap is 0.309 against 0.350, and the critic locates it in the three ASDEX
  folds. That is ASDEX's power accounting: PLTH over the heating sum has a median of 0.88 there, from beam and
  absorption corrections. It is not dW/dt. |dW/dt|/PLTH has a median of 0.7% and a 90th percentile of 5.6%.
- **The task gamer's +0.032 for LightGBM:**
  - That residual mixes dW/dt with the same device accounting, so it does not isolate dW/dt.
  - LightGBM also scores better *without* `PLTH` (0.539 against 0.549). A column a model does better without gives
    it no leak advantage on this benchmark.
- **The precedents differ in kind.**
  - fremtpl2's exposure, used as a free feature, scored like the leak itself (0.24343).
  - noaa's area swept is a duration and effort that is cut by the outcome.
  - Here, nothing measured shows `PLTH`'s realised part predicting the target.
- **If the curator reads LEAK-41 strictly,** the mildest fix is not to drop `PLTH`. Rebuild the planned loss power
  instead: PLTH plus the dW/dt term (`DWMHD`, else `DWDIA`, the column the auditor used). That is LEAK-41's own
  remedy: "a part known at the start ships as its own column", as with frempl's length to 31 December. It keeps the
  field's input and removes exactly the part set after the shot. It needs one check: that the term exists on every
  row.
- **Either way,** the gain goes in the notes, and the comment "stored-energy derivatives dropped" is corrected. We
  agree on that.

**3. `PHASE` and `HYBRID`: concede (LEAK-10)**

The critic is right that the frequency suffix (HGELMH) and the improved-H label are observed, not planned. The rows
are already restricted to ELMy H-mode, which is the planned regime, and dropping both costs LightGBM nothing (0.550
against 0.549). Drop both, consistent with `ELMTYPE`. Keeping only large against small ELMs, with a note, can stay
as the curator's alternative. Dropping `HYBRID` also makes the recode moot.

**4. `Q95`: dispute, weakly (LEAK-10, graded weak)**

- On the shipped splits `Q95` gives a participant nothing. LightGBM scores 0.549 with it and 0.547 without it. OLS
  is unstable with it, and worse on average (0.309 to 0.435).
- A weak leak with no measurable effect on the score fits a `Potential leak, kept on purpose:` note.
- q95 is how a design is specified. ITER's baseline is set at q95 of about 3; that is domain knowledge, not a
  measurement.
- The critic accepts this option. It is a weighing call for the curator, and I would not contest a drop.

**5. JET and AUG in the same test fold: concede**

The remedy is the same as mine: separate them if `Grouping` can express it, otherwise name both splits and their
training shares in `splits_comment`.

**6. TP-4: concede the line, dispute the reading**

- **Conceded:** the TP-4 line is missing, and it must be written. A tuned run paired against IPB98 and ITPA20 is a
  fair check to record, along with the task note on outside coefficients and the MET-2 change to `original`.
- **Disputed:** "it beats the methods, so `Trivial`". TP-4 step 1 counts only a rule "not fitted on these data".
  IPB98 was fitted on 1,325 of the shipped rows (11 of 13 devices), and ITPA20 on DB5.2.3 itself.
  - IPB98's 0.228 on rows outside its fitting set still comes from devices whose other rows set its coefficients.
  - The task gamer's oracle shows what that is worth. The same OLS fitted on all rows scores 0.220, and 0.326 when
    fitted per fold, which is the whole gap between the formulas and the learned models.
  - So the formula wins by memory of the test machines, which is the critic's second reading, not proof of
    `Trivial`. The tuned run informs the notes; it cannot turn a fit of these data into a TP-4 rule.

**7. Sentinels, `HYBRID` coding and writing errors: concede in full**

- I add `XPLIM`'s -9.999e-09 on the same 825 JET rows, which my brief missed.
- Map all of these codes to NaN in `_clean`.
- Fix the JET-fold sentence (3 of 9 folds: LightGBM 0.58 to 1.20, OLS 0.23 to 0.25) and "PL = PLTH + PFLOSS on 91%
  of rows".

**What is left for the mediator**

- **`PLTH`:** keep it with the gain noted, or replace it with the planned loss power. Dropping it is the critic's
  remedy, and it breaks the field's input for no measured gain.
- **AUG target:** A or B, a weighing call.
- **`Q95`:** keep it with a note, or drop it, a weighing call.

Everything else is agreed.

</details>

<details><summary>Critic rebuttal</summary>

**Critic rebuttal: itpa_hmode_confinement_db5 (2026-11-27)**

The advocate and I now agree on most of this. One point stays in dispute (`PLTH`). The rest are conceded, or conceded with a condition.

**Advocate's points**

| # | Advocate's point | My answer |
|---|---|---|
| 1 | The task is real and the device split is right | **Concede.** I never disputed the task or the split family. |
| 2 | The published laws are not a TP-4 rule | **Concede, on the condition the advocate already accepts.** The oracle is decisive: OLS fitted on all rows scores 0.220, against 0.326 when fitted per fold. That shows the published coefficients win by having seen the test devices. This is exactly the fact that sets the case apart from audiology and ljubljana. The TP-4 line and the "outside information" task note must go into the definition. Without them, the case reads as an unmarked exception. |
| 3 | `PLTH` stays: the realised part carries nothing | **Dispute, narrowed.** See below. |
| 4 | Keep the released AUG target, with a note | **Concede to A plus D.** USE-5 lets a label whose construction is undocumented ship with `fit="approximate"` and a note naming the gap. `fit` is already approximate. The note must give the 525 rows, the campaigns (1998-99, 2017), the median ratio of 1.08, and the bias test (+0.078 against -0.014). B stays a decision item for the curator. |
| 5 | Metric: rmse on ln tau, and MET-17 does not apply | **Concede.** The slices are distinct operating points (scans), not repeats made by a protocol, so SPLIT-23 holds. Adding "in-sample" to `original` is agreed. |
| 6 | Accept both warnings; the JET+AUG folds need a note | **Concede to shipping with the note if `Grouping` cannot assign folds.** Option B (JET and AUG never in the same test fold) remains the better split. The 19-20% training shares have no grouped precedent, so the curator should be asked whether the API gap is worth closing. It does not block shipping. |
| 7a | Sentinels and `HYBRID` coding | **Agreed.** The advocate's list leaves out `XPLIM` = -9.999e-09, which sits on the same 825 JET rows as the `INDENT` sentinel (I counted it on the clean-room data). It is fixed the same way. |
| 7b | `PHASE`: the advocate does not oppose dropping it | **Agreed.** Drop it (LEAK-10). `HYBRID` follows it, as the advocate allows. |
| 7c | `Q95` is a design specification, so keep it | **Concede, with a note.** q95 is set in the design (ITER about 3). Across devices the measured beta part gives a participant nothing: OLS gets worse (0.309 to 0.435) and LightGBM is unchanged. The note should name the ASDEX formula's BEILI2 term, the within-device correlation of 0.49 with BEILI2, and the correction to the builder's note (neither IPB98 nor ITPA20 uses q95). |

**Still disputed: `PLTH` (LEAK-41, Must)**

- **What I concede:** within a device, the dW/dt part carries almost nothing. The power exponents are -0.695 and -0.696. The in-sample RMSE is 0.178 with `PLTH` against 0.182 with the heating sum. |dW/dt| / PLTH has a median of 0.7%.
- **What I dispute:**
  - **LEAK-41 is not a gain test.** It says "never a model input, whatever it scores". The gain report it asks for documents the decision; it does not make it.
  - **The cross-device gain is not explained.** On the shipped splits, OLS gains 0.041 from `PLTH` over the heating sum, almost all of it on the three ASDEX folds (0.580 → 0.466, 0.487 → 0.401, 0.515 → 0.421). The advocate calls this "power accounting". But the codebook defines ASDEX's PL as POHM + PNBI − DWDIA/3 − 2·DWMHD/3, so ASDEX's gap (heating sum about 12-13% above PLTH) is at least partly the stored-energy derivative. That is the part LEAK-41 is about.
  - **The task gamer's own measurement.** Its explicit dW/dt feature gains LightGBM 0.032, against a noise spread of 0.006. So the advocate's "nil for the leak part" holds for OLS, not for trees.
- **The decisive experiment (for the mediator):** on the ASDEX folds, rebuild PL without its DWDIA/DWMHD terms from the raw columns. Then score OLS with that value in place of `PLTH`.
  - If the 0.04 gain goes away, the gain is the stored-energy derivative. Then `PLTH` should be dropped, or replaced by that planned value, and the heating powers already ship.
  - If the gain stays, it is power accounting, and the advocate's keep-with-a-note is right.
- **Either way:** the comment saying "stored-energy derivatives dropped" must be corrected, and the gain goes into the notes. On that both sides already agree.

</details>

<details><summary>Second round 2026-12-12: Mediator</summary>

Models: OLS8 = least squares on the eight IPB98(y,2) logs; LightGBM 400 trees, lr 0.03, 15 leaves, mean of seeds 0-2
(seed sd 0.012-0.017 per the record). RMSE of ln tau, mean over splits, on the participant kit (6,014 rows, the 8 shipped
splits, plus a JET-out split).

**Recommendation (judgment record)**

**Ship after changes.** Use case, target, rows and the grouped split are sound. One built-in choice falls: the
"planned" loss power and the `POHM` feature carry the measured Ohmic power (the loop voltage times the current, an
outcome of the discharge); it must change before shipping, and the form of the change is the curator's (issue A).
Split G is reopened as a weighing (issue B). Everything else stands.

**Per decision**

| # | Decision | Ruling | One line |
|---|---|---|---|
| 8 | Split G (JET, AUG never tested) | **reopen** | weighing; see issue B |
| 1 | released AUG `TAUTH` | stands | AUG never scored under G (and under G+J); recomputing in training gains nothing (OLS8 0.392 vs 0.385, LGB 0.433 vs 0.425, DA); write that reason into the CC/notes |
| 6 | whole tokamaks, time basis unchanged | stands | training only on earlier rows does not lower the error (LS 0.282 vs 0.384, LGB 0.456 vs 0.439, split auditor); add the clause (text fix) |
| 2 | JET/AUG apart | stands | superseded by 8 |
| 7 | `Q95` dropped | stands | Q95 back on G: OLS8 0.370 (PBX-M 0.326 -> 0.844), LGB 0.416, at seed sd (DA) |
| 4 | row selection | stands | 7,568 -> 6,014 / 13 and Hall's 5,957 / 12 reproduce (claim auditor) |
| 3 | `PLTH` -> `P_loss_planned` | **falls in part** | the PLTH step stands (dW/dt identity reproduces); the premise "planned, nothing measured" is refuted by `POHM`; see issue A |
| 5 | metric origin `source` | stands, reason to write | label only, score unchanged; both sides agree on `source` with the OLS-criterion reason (text fix); `fallback` costs nothing if the curator prefers |

**Agreed facts (all sides)**

* Recorded figures reproduce on the 8 shipped splits: training mean 1.103, OLS8 0.385, LightGBM 0.425 (DA, split and
  claim auditors, mine). The prep probe ran 5 of 8 splits by default; reruns need `--splits 8`.
* `POHM / IP` = the dropped `VSURF` (median 1.0001, column auditor; 1.000 on 6 devices, claim auditor).
  `P_loss_planned - (PNBI + PICRH + PECRH - PFLOSS)` = `POHM` to 5.5e-9 (DA). One derived column log(POHM/IP^2)
  takes OLS8 0.385 -> 0.249 / 0.263 / 0.252 (DA, practitioner, task gamer), 8 of 8 splits better, below the
  published IPB98(y,2) (0.268) that saw the test devices. LightGBM's null drop gain was the only ground for keeping
  it (LEAK-5 forbids that reading).
* 23 rows have no auxiliary heating (COMPASS 12, TCV 11, all `AUXHEAT = NONE`, all in the pooled test group); there
  `P_loss_planned` is all `POHM`. Ohmic share elsewhere: C-Mod 0.28, JFT-2M / TdeV 0.20, 0.02-0.09 on the rest.
* JET held out (55.9% training): training mean 1.343, LS 0.193-0.194, LightGBM 1.08-1.18 (split auditor, DA, blind
  reviewer, mine 1.081). AUG held out (64.5%): 0.829 / 0.226 / 0.316. JET-out is not a major-radius step (JT-60U
  3.13-3.40 m trains); only JT-60U's test exceeds the training range in R.

**Disputed point 1: the `POHM` remedy (B3, B1, or a note)**

**A note is out.** LEAK-6 (Must): "A column the task uses as a weight or as a rate's denominator never stays with a
note (LEAK-41)"; LEAK-10's text repeats it; LEAK-41 (Must): such a column "is never a model input, whatever it
scores, and neither is a column that encodes it ... A part known at the start ships as its own column". The target is
ln(WTH/PLTH); `P_loss_planned` = PLTH + dW/dt, so it encodes the denominator, and its Ohmic part is set in the
discharge. The advocate and the critic both conceded this in their rebuttals; the column auditor's and claim
auditor's option A (keep, note) does not survive. Dropping only the `POHM` column (practitioner A) is cosmetic: exact
recovery from P_loss minus the parts.

**Decisive experiment, B3's residual channel.** The devil's advocate's "attack through P_loss" (0.417) adds
log(P a^2 kappa / (IP^2 R)), which is almost a linear combination of the logs OLS8 already holds (only KAPPA vs KAPPAA
differs), so it could not have shown a gain: it is no test. I attacked where the residual Ohmic part is whole, the
`AUXHEAT = NONE` rows, with a separate intercept and slope there:

| B3 features (POHM and the heating parts dropped, P_loss kept) | OLS8 | pooled group | LightGBM |
|---|---|---|---|
| honest | 0.385 | 0.756 | 0.437 |
| attack: NONE x resistivity proxy | 0.394 | 0.845 | - |
| resistivity proxy as an extra tree feature | - | - | 0.408 (6 of 8 better; JT-60U and the pool worse) |
| shipped as is (POHM proxy, for scale) | 0.322 (this proxy; 0.249 with the DA's) | 0.723 | 0.425 |

Under G the residual part cannot be calibrated: the Ohmic-only rows sit in one test group, with 34 `NONE` rows (all
with some auxiliary power) in training. The LightGBM gain from the proxy is feature engineering of design inputs
(trees do not form ratios; the task gamer's honest IPB98-residual model gets 0.300), not the Ohmic part. So: under G,
B3's residual measures no gain. That is the "whatever it scores" ground LEAK-41 sets aside, so B3 keeps a realised
denominator part on a ground the rule does not name (the field's loss-power convention): a curator's exception,
not a change without decision.

**B1, done correctly.** The devil's advocate dropped rows with Ohmic share > 0.5 (25 rows, 2 of JFT-2M): that
selects rows by the realised denominator, which LEAK-41 forbids ("No model is trained or scored on rows selected by the
realized weight"). The design-time rule is "no auxiliary heating" (`P_aux <= 0`): exactly the 23 COMPASS/TCV rows.
The pooled group then falls to 16 rows (COMPASS 4, TdeV 10, TFTR 2); re-pooling it with C-Mod (the next machine by
rows, 0.68 m, the size of COMPASS/TCV/TdeV) gives 61 rows, 7 splits, training 92.5%-98.6%:

| B1: power = PNBI + PICRH + PECRH - PFLOSS, 5,991 rows, 7 splits | training mean | OLS8 | LightGBM |
|---|---|---|---|
| per split mean | 1.043 | 0.398 (with P_loss as reference: 0.359) | 0.370 |
| pooled C-Mod+COMPASS+TdeV+TFTR (61 rows) | 1.289 | 0.368 | 0.781 |
| with JET-out added (8 splits) | 1.079 | 0.373 | 0.458 |

B1 costs the scaling fit about 0.04 (the Ohmic power is physics as well as denominator) and the 23 Ohmic H-mode rows
(Hall's own "without Ohmic-only" selection does the same); it satisfies LEAK-41 as written. Rule rank: LEAK-41 (Must)
over LEAK-7 (Should, smallest fix), so B1 is the rule's remedy and B3 the exception. **Recommendation B1** (the
strict row), B3 as the alternative the curator may take with a named reason (the field's P_loss includes the measured
Ohmic power; under G the residual part is unexploitable, NONE-attack 0.394 vs 0.385). Under either, the text stops
saying "planned" and "nothing measured" for the power; under B1 PFLOSS stays a code estimate (accepted by the
practitioner and DA as computable at design; one note line).

**Disputed point 2: split G**

Facts agree; the dispute is a weighing. Advocate: the curator's reading of the use case, the gap is named in
`fit_reason`, JET-out is no R step. Critic, precedent checker, split auditor, DA: the use case is size extrapolation,
JET-out is the one fold where model families separate the way the use case would (LS 0.19 vs LightGBM 1.08), every
other `L-PLACE.groups` definition tests every group (economic_well_being dropped a design because it "never tested 9
countries"; gusto_i, heart_disease), and the stated reason ("every projection is fitted with both") holds of every
group in every dataset. Two facts tip it toward reopen, not stands: the acceptance text of `splits_rows_never_tested`
gives LightGBM's JET score as a reason, which SPLIT-4 (Must) forbids, and no fact on the page sets this case apart
from economic_well_being. No fact refutes G either (training 92.8%-99.4% is real, and the curator's 12-09 words are
there), so it is not "falls".

Numbers (mine): G 8 splits OLS8 0.385 / LGB 0.425 / mean 1.103; G+J 9 splits 0.363 / 0.498 / 1.130 (B3 features:
LGB 0.502; B1 + JET: 0.373 / 0.458). **Recommendation G+J**: it adds the use case's direction, keeps G's eight, leaves
AUG in training (issue 1 untouched; AUG-out lies inside the size range the other tests cover, which is the fact to
write for AUG), and JET-out trains on 55.9%, above any floor. Options: G (implemented), G+J, G+J+AUG (1 x 10, the
precedents' reading; reopens issue 1 since the 523 rows would be scored).

**Issues proposed (bar met)**

* **A. "The 'planned' loss power holds the measured Ohmic power: strict auxiliary power (B1), or keep the field's
  loss power without its parts (B3)?"** Reopens issue 3's premise (2026-12-09). Options: as shipped (implemented;
  not allowed by LEAK-6/41), B3, B1 (23 rows out by the no-auxiliary-heating rule, pool re-cut with C-Mod, 7 splits).
  Recommendation B1. Numbers above. Reflection: evidence misread (a null tree drop gain read as no leak, LEAK-5),
  and a question nobody asked (what else of the realised denominator ships); the name "planned" made it look
  settled.
* **B. "Add a JET-out split to G (G+J), test every machine (1 x 10), or keep G?"** Reopens issue 8 (2026-12-09,
  Andrej). Recommendation G+J. Reflection: a weighing the evidence now tips; the JET-out numbers were on the page,
  but the precedents (economic_well_being 11-25) and SPLIT-4's bar on the acceptance's score argument were not.

Not issues: issue 5 label (both sides agree; text fix), cleaning of `UNKNOWN` levels (change without decision),
the pooled-group wording, the time-basis clause, the wall-material gap.

**Changes without a decision**

* CLEAN-10 (Should): read `UNKNOWN` as missing in `ICSCHEME` (916), `ICANTEN` (82), `ECHMODE`/`ECHLOC` (15); check
  `OFF` (1 row) against `NONE`. `XPLIM` 89 negative values: check the codebook's sign convention, mask if none.
* After issues A and B: re-run `dataset check`, the task probe with `--splits <all>` and the group probe; restate
  every model figure.

**Task gamer's exploits**

| # | Exploit | Rule | In the notes? | Ruling |
|---|---|---|---|---|
| 1 | measured `POHM` (feature and inside P_loss): OLS 0.384 -> 0.252 | LEAK-41, LEAK-10 | no (the notes call the power planned) | new: issue A |
| 2 | statistics of the held-out device's own test rows: 0.300 -> 0.262 | LEAK-5 (test-set statistics) / scoring protocol | no | not an issue: needs the `device` column, which participants do not get; a machine key rebuilt from RGEO+BT gains nothing (0.319) |

Known items: published IPB98(y,2)/ITPA20 saw the test devices (TP-4 note in the definition), measured 0.268 / 0.283,
as noted.

**Text fixes (no decision)**

1. "The four smallest (39 rows)" -> "the four machines with fewest rows (COMPASS, TCV, TdeV, TFTR; 39 rows)" (the comment above the split constants,
   the task summary's split and the split comment); TFTR is a 2.46 m machine.
2. "Least squares ahead on 4 of 8" -> "3 to 4 of 8" (setup-dependent); JT-60U LightGBM 0.25-0.30.
3. AUG departing rows: "mostly 1998-99 (404) and 2016-17 (100)", not "1998-99 and 2017".
4. dW/dt identity: "to 0.4% on every device, with each device's own dW/dt column" (one column for all: up to 6.1%, PDX).
5. Issue 1's CC reason: add "AUG is never scored under the shipped split; recomputing its 523 rows in training gains
   nothing (OLS8 0.392 vs 0.385, LightGBM 0.433 vs 0.425)".
6. Time basis: "held-out machines are mostly older than the training rows (67%-97% of training rows later than every
   test row in 6 of 8 splits); training only on rows up to each test machine's last date does not lower the error
   (LS 0.28 vs 0.38, LightGBM 0.46 vs 0.44)".
7. `fit_reason`: add the wall-material gap beside the size gap (every W / ITER-like-wall row is JET or AUG, never
   tested).
8. Metric: keep `source` and write the reason (the scalings are OLS fits on ln tau, whose criterion is squared error
   on the log; open_soil_spectral_library precedent), or `fallback` if the curator prefers.
9. `splits_rows_never_tested` acceptance: drop LightGBM's JET score as a reason (SPLIT-4), whatever issue B decides;
   add the JET-out LS score (0.19) beside LightGBM's.
10. Notes: `PFLOSS` is a code estimate on the measured discharge (65-77% of the power on PDX/TFTR, 28% on ASDEX);
    8 negative `POHM` values (PBX-M 6, TFTR 2) if `POHM` stays anywhere.
11. Prediction point and the `P_loss_planned` bullet: drop "planned" / "nothing measured" for the power (under B3:
    "the heating powers as delivered, with the measured Ohmic power"; under B1: "the auxiliary heating power").

**Consistency with precedent**

* Issue A: LEAK-41's cases (fremtpl2, bemtpl97, spanish_motor) remove realised denominators regardless of gain; B1
  follows them, B3 would be the first keep of a realised denominator part on a field-convention ground.
* Issue B: G departs from economic_well_being, gusto_i, heart_disease (every group tested); `splits_rows_never_tested`
  would be its third acceptance (home_credit, danish_ed rest on time order). G+J reduces the departure to AUG, with
  the fact named above.
* Issues 1, 3 (PLTH step), 6, 7: consistent (diabetes_3 / blood_tests; fremtpl2; economic_well_being's "older survey
  is as valid a test"; sdss_17 `redshift`).

</details>

<details><summary>Second round 2026-12-12: Devil's advocate</summary>

Computed on the participant kit's data and splits (the 8 shipped splits), joined one to one to the raw sheet (6,014
rows matched). LightGBM = 400 trees, lr 0.03, 15 leaves, row/col subsampling 0.8, mean of seeds 0-2 (the record's
settings); OLS8 = least squares on the logs of the eight IPB98(y,2) inputs with the planned loss power. RMSE of ln tau,
mean over the 8 splits unless stated.

**The prep question: 5 of 8 splits**

The prep task probe ran with its default `n_splits` ("up to 30 for small data, else 5"),
so it scored only the first five test groups (ASDEX, D3D, JT-60U, PDX, JFT-2M) and left out PBX-M, C-Mod and the
pooled four, the hardest group (LightGBM 0.943). On those five my training mean scores 0.978, exactly the probe's dummy.
The record's figures are from the 2026-12-09 task probe run, which ran 8 of 8 (`"splits_probed": 8`): dummy 1.103,
LightGBM 0.427. My rerun reproduces the record's own table to the third decimal: training mean 1.103, OLS8 0.385,
LightGBM 0.425, published IPB98(y,2) 0.268. **The recorded figures hold**; the prep probe is a partial run, not a
contradiction. (The prep leak probe also ran only 3 splits; nothing turned on it.)

**Part 1: overlooked problems**

**1. The realised Ohmic power `POHM` gives away the plasma temperature, and with it the stored energy (LEAK-41 / LEAK-10, Must)**

* **Problem.** The target is `TAUTH = WTH / PLTH`. `PLTH` was replaced by `P_loss_planned = POHM + PNBI + PICRH + PECRH -
  PFLOSS`, and `POHM` also ships as its own feature. `POHM` is not planned: it is the loop voltage times the current,
  measured in the discharge (codebook 85; JT-60U computes it from the Te profile). The loop voltage `VSURF` is dropped
  as an outcome, but `POHM = VSURF x IP` keeps it. By Spitzer, the plasma resistivity `POHM a^2 kappa / (IP^2 R)` goes as
  Zeff Te^-1.5, so a participant can read the realised temperature from shipped columns, and W_th = 3 n T V.
* **Evidence.**
  * Within a device, that resistivity proxy correlates -0.70 with log(`WTH`/(`NEL` `VOL`)) (the thermal temperature),
    -0.66 with log `TEV`, -0.43 with the OLS8 residual of ln tau, and only -0.10 with log `ZEFF` (5,940 rows with `POHM` > 0).
  * Added as one column to OLS8 on the 8 shipped splits: **0.385 -> 0.249**, better on 8 of 8 splits (ASDEX 0.596 -> 0.297,
    D3D 0.252 -> 0.192, JT-60U 0.345 -> 0.185), and below the published IPB98(y,2) formula (0.268) that saw the test devices.
    LightGBM with it: 0.425 -> 0.398.
  * `POHM` is recoverable exactly from shipped columns even if its own column went: `P_loss_planned - (PNBI + PICRH + PECRH - PFLOSS)`
    equals it to 5e-9.
* **Why it was missed.** The column auditor called `POHM` "an outcome of the discharge" but kept it because "dropping it
  changes nothing (LightGBM 0.551)", and the practitioner because "a designer gets [it] from predictive codes". Both
  are the arguments LEAK-5 and LEAK-41 forbid: the test was whether a default model uses the column, not whether it
  encodes the target; and the column is judged by its timing, not by whether a designed counterpart exists. The trees
  do not form the ratio `POHM / IP^2` on their own, so the drop test was blind to it. The LEAK-41 debate looked only at
  the dW/dt part of `PLTH`; the name "planned" then made the rest look settled. Reflection: **evidence misread** (a
  null drop gain read as "no leak", against LEAK-5), and a question nobody asked (what else of the realised
  denominator ships).
* **Options** (tested):

  | | Option | What it does | Measured | Pro | Con |
  |---|---|---|---|---|---|
  | A | Keep, note | as shipped, with a note | OLS8 + proxy 0.249 vs 0.385 | the field's P_loss includes Ohmic power | a Must rule broken; a participant beats the published laws by reading Te |
  | B3 | Drop `POHM`, `PNBI`, `PICRH`, `PECRH`, `PFLOSS`, `PINJ`, `PINJ2` as features; keep `P_loss_planned` | `POHM` no longer recoverable | attack via P_loss: 0.417 (no gain over 0.385); LightGBM 0.437 (+0.012); OLS8 unchanged 0.385 | smallest fix that closes the channel; all 13 devices and all rows stay | heating-mix detail lost (`ENBI`, `COCTR`, `TORQ`, schemes still ship); P_loss still holds a realised part on Ohmic-dominated rows, but the attack shows it does not pay |
  | B1 | Power = auxiliary heating only; drop `POHM`; drop rows with Ohmic share > 0.5 | 25 rows go (COMPASS 12, TCV 11, JFT-2M 2) | OLS8 0.401 vs 0.362 on the same rows; LightGBM 0.384 vs 0.394; attack 0.429 (no gain) | the power is truly planned | pooled test group falls to 16 rows (below the 33-unit floor); departs from every scaling law's P |
  | C | Drop only the `POHM` column | nothing closes: exact recovery from P_loss minus parts | as A | none | does not fix |

* **Recommendation:** B3, with a CC line and a notes bullet; re-run `dataset check` and the 8-split task probe
  (`--splits 8`). Rule: LEAK-41 ("a rate target's denominator whose value is set or cut after the prediction point is
  never a model input, whatever it scores, and neither is a column that encodes it"), LEAK-7 for the smallest fix.

**2. "The four smallest" pooled group contains TFTR, a large machine (writing, Should)**

* The pooled test group is the four machines with the fewest rows, not the smallest machines: TFTR has a major radius
  of 2.46 m and 1.0 MA (third largest after JT-60U and JET), against 0.56-0.87 m for COMPASS, TdeV and TCV. The task
  summary's "the four smallest (39 rows together)" and the split comment read as smallest machines.
* Effect: wording only (2 rows). Fix: "the four machines with fewest rows (COMPASS, TCV, TdeV, TFTR; 39 rows)".
  Reflection: question nobody asked.

**Looked at, sound**

* Group column as a feature: `device` is in `FeatureTypes(categorical=...)` but the kit has 56 features without it; `feature_columns` drops it. Sound.
* Released AUG target under the final split: AUG is never tested under G, so the 523 departing rows only ever train; recomputing them by WTH/PLTH in training scores OLS8 0.392 / LightGBM 0.433 against 0.385 / 0.425 (no gain). Sound (and see issue 1).
* Shot / time-slice dependence: whole devices held out, no shot straddles. Sound. The later-rows probe is skipped (not temporal), correctly.
* ELMy restriction and spherical-tokamak exclusion: both follow the source (ITPA20 "for ELMy H-mode", Hall et al.). Sound.
* Log target and RMSE on ln tau: the field's scale. Sound.
* `SELDB5` selects on discharge outcomes (stationarity, fast-ion fraction): the source's own selection, the same on both sides. Sound (claim auditor saw it too).
* Equal weight per split (39-row pool counts as much as ASDEX's 431): the probe convention; the per-row/device weighting was weighed by the first-round practitioner. Sound.
* `PFLOSS`, `TORQ`: from beam formulas of IP, NEL and beam power (codebook 93, 157), computable at design. Sound (but they go with option B3 of finding 1 only to stop the recovery of `POHM`).

**Part 2: the decisions**

| # | Decision (Andrej) | Case against | My test | Recorded vs mine | Verdict | Rule |
|---|---|---|---|---|---|---|
| 8 | Split G: JET+AUG always train, 11 others held out once, four pooled (12-09) | it removes the one test of size extrapolation, the use case's core; LightGBM looks competitive only because of it | E6: JET held out (AUG trains) and AUG held out | G: OLS8 0.385, LGB 0.425 (reproduced). JET out: OLS8 0.194, LGB 1.081, IPB98 0.205; AUG out: 0.224 / 0.364 | **weakened** | USE-1, SPLIT-36 |
| 1 | Released `TAUTH` ships, AUG's 523 rows included (12-09) | codebook formula B | recompute in training (AUG never tested under G) | 0.385/0.425 -> 0.392/0.433 | stands | USE-5 |
| 6 | Whole tokamaks, time basis unchanged, no drift note (12-09) | drift of -0.06/decade; training on later rows flatters | not re-run on G; read the 11-30/12-01 evidence | test devices' labels never in training; the design user has all history | stands | SPLIT-36, LEAK-9 |
| 2 | JET and AUG in different folds (12-09) | superseded by 8 G | none | moot | stands (superseded) | SPLIT-14 |
| 7 | `Q95` dropped (12-01) | Q95 is a design parameter (ITER q95 = 3) | Q95 added on the G splits | OLS8 0.385 -> 0.370 (PBX-M 0.326 -> 0.844), LGB 0.425 -> 0.416 | stands | LEAK-10 |
| 4 | Row selection as built, no question to contacts | Hall's 5,919 / 15 devices not reproduced | none new | - | stands | PROV |
| 3 | `PLTH` replaced by `P_loss_planned` (12-09) | the "planned" power still holds the realised Ohmic part, and `POHM` ships | finding 1 | OLS8 + resistivity proxy 0.249 vs 0.385 | **weakened** (the PLTH -> planned step stands; the claim that the power is planned falls) | LEAK-41 |
| 5 | Metric `rmse` on ln tau, origin `source` | none found | - | - | stands | MET-1 |
| - | Built-in: 56 features | `POHM` and its parts (finding 1) | as finding 1 | - | falls for `POHM` | LEAK-41 |
| - | Built-in: pooled four, 1 x 8, four accepted warnings | - | reproduced counts (39 rows, 92.8-99.4%, 4,785 never tested) | hold | stands | TP-5 |

**Issue 8 (weakened)**

* **Case.** The use case is a planned machine larger than any in the data (ITER). G never tests JET or AUG, so every test
  machine is smaller than the training's largest except JT-60U, which is close to JET in tau (its dummy is 0.424). On
  G the tree model and the scaling fit are near each other (0.425 vs 0.385, OLS ahead on 4 of 8); held out, JET shows
  the failure the use case would meet: LightGBM 1.081, OLS8 0.194, the training mean 1.343. The benchmark then ranks
  methods on interpolation among small, mostly pre-1998 machines.
* **For G (the curator's reason).** Every real projection is fitted with JET and AUG; the field never has to predict
  JET from smaller machines. The record's `fit_reason` already says size extrapolation is not tested.
* **Options.**

  | | Option | Pro | Con |
  |---|---|---|---|
  | G | as shipped (8 splits) | the curator's reasoning; training 92.8-99.4% | no size-extrapolation test; tree models flattered |
  | G+J | G plus a ninth split with JET held out (AUG trains, 56% training) | keeps G's eight; adds the use case's hardest test | one split trains on 56%; JET's 2,652 rows weigh 1/9 |
  | C | one machine out, the 9 machines with >= 33 rows (AI's earlier recommendation; 0.304 / 0.433) | tests JET and AUG too | the curator rejected it on test-size grounds |

* **Recommendation:** G+J, or G as is with the JET-out score (OLS8 0.194, LightGBM 1.081) written into the notes so a
  reader sees what G does not test. Reflection: a weighing call; the evidence (JET-out numbers from the 3 x 3 and
  candidate runs) was on the page, and G was taken for a sound reason, but the curator was not shown that G is the
  split under which the tree model looks closest to the scaling law.

**Issue 3 (weakened)**

See finding 1. Replacing `PLTH` was right (the dW/dt part); the remaining realised part (`POHM`, via the loop voltage)
was never tested beyond a drop test. Recommendation B3. Reflection: evidence misread (LEAK-5).

**Summary**

* Recorded figures hold (8 of 8 splits); the prep probe ran 5 of 8 by default.
* Confirmed overlooked: `POHM` carries the realised temperature (OLS8 0.385 -> 0.249 with one derived column); fix B3.
* Weakened: issue 8 (G hides the size-extrapolation failure, JET out LightGBM 1.081 vs OLS 0.194), issue 3.
* Stand: 1, 2, 4, 5, 6, 7.

</details>

<details><summary>Second round 2026-12-12: Advocate</summary>

Position: ship after two changes. Six of the eight decisions stand on the fresh evidence; one built-in choice
(`POHM` as a feature) falls and I concede it, with the mildest fix that closes the channel; one label (metric origin)
needs its reason written. The recorded figures reproduce: training mean 1.103, OLS 0.385, LightGBM 0.425 on the 8
shipped splits (devil's advocate 8 of 8; claim auditor; split auditor). The prep probe's 5-of-8 run is a partial
run, not a contradiction (devil's advocate, "The prep question").

**1. Issue 8 (split G) stands: it is the curator's reading of the use case, and the size gap is already named (SPLIT-1 Must, SPLIT-36 Should, USE-8 Must)**

* Claim: JET and ASDEX Upgrade always train, the other 11 machines are held out once. This is the field's question
  ("will a scaling fitted on the big machines carry to a machine it has not seen?"): every real projection of ITER
  or SPARC is fitted with both (CC 2026-12-09). Split auditor's tree walk lands on `L-PLACE.groups` with this split,
  "not a departure"; domain practitioner: "A held-out tokamak is how my field checks a scaling law".
* Evidence that G is a sound test, not a soft one: every test 39-431 rows, training 92.8%-99.4%, 8 distinct training
  sides; LS and LightGBM beat the mean on every split (SPLIT-28 does not fire, split auditor); per-group LS 0.12-0.76,
  LightGBM 0.23-0.94, so the splits separate model families. The 3 x 3 alternative tested 185-3,193 rows and trained
  on 46.9% with JET out, which the curator rejected on test-size grounds.
* The objection (devil's advocate, split auditor, precedent checker): G never tests JET, the largest test of size
  extrapolation; held out, LightGBM 1.08-1.18 vs LS 0.19. Answer:
  * The gap is not hidden. `fit="approximate"`, the `fit_reason` ("never tested") and the splits comment ("Not
    tested: a machine as large as JET or ASDEX Upgrade held out ... extrapolation in size beyond the training
    machines except JT-60U") name it, and the notes already carry the JET-out score ("LightGBM scored 1.03 to 1.12,
    the least-squares fit 0.24 to 0.31"), which is the devil's advocate's own fallback remedy. USE-8 is met.
  * In major radius JET (2.9 m) is not an extrapolation under JET-out: JT-60U (3.13-3.40 m) trains (claim auditor,
    claims 8/30/31). G keeps the one radius-extrapolation test the data has (JT-60U, the only fold whose test max
    exceeds the training max). JET-out tests a training side cut to 56%, and its rank order (trees fail) is the one
    the 8 splits already show on the pooled group and D3D.
  * SPLIT-4 ("the gap never decides") cuts both ways: the critics' case for adding JET rests on the size of
    LightGBM's failure there. The acceptance text should drop its own score argument (a wording fix), not the split.
  * Precedents (gusto_i, economic_well_being, heart_disease test every group): the distinguishing fact is that JET
    and AUG hold 79.6% of the rows and are the two machines on which every published scaling's size dependence
    rests; holding either out asks for a fit no projection makes. Option a of the precedent checker: write that fact
    into the acceptance. home_credit and danish_ed already accept `splits_rows_never_tested`.
* If the second curator weighs it otherwise, the mildest change is G + one JET-out split (1 x 9), keeping the eight.
  That is a weighing call (reopen at most), not a fall: no fact refutes the curator's reason.

**2. Issue 1 (released `TAUTH`) stands, and G made it stronger (USE-5 Must, PROV-13)**

* Every count reproduces (claim auditor, claims 14-15: 523 AUG rows, 24.5% of 2,133, plus 2 JT-60U; median ratio
  1.081). Under G AUG is never tested, so the 523 rows only ever train. Recomputing them by WTH/PLTH in training:
  OLS 0.385 -> 0.392, LightGBM 0.425 -> 0.433, no gain (devil's advocate). The released value is what
  ITPA20 was fitted on; precedent checker: consistent with diabetes_3 and blood_tests_drink_prediction
  (`approximate` + note), set apart from corporate_credit_rating. Only text: "mostly 1998-99 (404) and 2016-17
  (100)" instead of "1998-99 and 2017" (claim auditor).

**3. Issues 3 (`PLTH` out) and 7 (`Q95` out) stand on their own step (LEAK-41 Must, LEAK-10 Must)**

* `PLTH` + each device's dW/dt column = the planned power, device medians 0.0%-0.4% (claim auditor, claim 16);
  `PLTH` gains LS 0.385 -> 0.339 on the shipped splits; LEAK-41 names exactly this fix (precedent checker: fremtpl2 /
  bemtpl97, consistent). The devil's advocate weakens issue 3 only through `POHM` (point 6); the `PLTH` step stands.
* `Q95` added back on G: OLS 0.385 -> 0.370 but PBX-M 0.326 -> 0.844, LightGBM 0.425 -> 0.416, within seed sd
  0.012-0.017 (devil's advocate). It comes from the equilibrium fit that gives the dropped beta (LEAK-10 Mechanisms
  row "fitted from the same measurement", sdss_17 `redshift` precedent). Stands.

**4. Issue 6 (whole tokamaks, time basis unchanged) stands; one clause added (SPLIT-36, SPLIT-32, LEAK-9)**

* The split auditor measured what the critics feared: training only on rows up to each test machine's last date
  gives LS 0.282 vs 0.384 shipped and LightGBM 0.456 vs 0.439. Later rows do not flatter LS; the LightGBM
  difference 0.017 is at the seed sd. Under `UnseenGroup` the test machines' labels are never in training, and the
  design user holds all history (precedent: economic_well_being, "an older survey is as valid a test").
* Mildest remedy, no decision needed: the split auditor's clause in the time basis ("held-out machines are mostly
  older than the training rows; training only on rows up to each test machine's last date does not lower the
  error"), which also answers SPLIT-32's request to mention the drift.

**5. Issue 4 (row selection) and the unargued built-in choices stand; issue 5 needs its reason written (PROV-13, MET-5 Should)**

* Selection reproduces exactly: 7,568 -> 281 spherical -> 1,259 ELM-free -> 14 no target = 6,014 rows, 13 devices;
  Hall's "without Ohmic-only" 5,957 / 12 reproduced (claim auditor, claims 12-13). The ELMy restriction and spherical
  exclusion follow ITPA20 and Hall (devil's advocate, "Looked at, sound"). The log target and RMSE on ln tau are the
  field's scale (domain practitioner: "I would choose the same"). The group column is not a feature (devil's
  advocate, split auditor). Shots stay inside a device (blind reviewer, split auditor).
* Issue 5: the scored metric is right under any label. The origin `source` lacks a written reason (precedent
  checker; claim auditor could not open the PDF). I concede the label needs a reason, and take the precedent
  checker's option a: keep `source` with the reason that the scalings are OLS fits on ln tau, whose criterion is
  squared error on the log (open_soil_spectral_library precedent). If the curator reads MET-5 strictly ("names it as
  the criterion it ranks"), `fallback` costs nothing. Either way no score changes.

**6. Conceded: `POHM` encodes the realised temperature and falls as a feature; fix B3 keeps every row (LEAK-41 Must, LEAK-5 Must, LEAK-7 Should)**

* Three independent measurements agree: one derived column log(`POHM`/`IP`^2) takes OLS from 0.385 to 0.249
  (devil's advocate), 0.263 (domain practitioner), 0.252 (task gamer), better on 8 of 8 splits and below the
  published IPB98(y,2) that saw the test devices. `POHM / IP` = the dropped `VSURF` (median 1.0001, column auditor).
  The column auditor's keep rested on LightGBM's null gain, which LEAK-5 forbids and the record's own reason for
  dropping `VSURF` contradicts. I concede: the definition's "nothing measured" is false for `POHM`, and the earlier
  decision did not test it.
* Mildest fix that closes the channel (devil's advocate B3, measured): drop `POHM`, `PNBI`, `PICRH`, `PECRH`,
  `PFLOSS`, `PINJ`, `PINJ2` as features, keep `P_loss_planned`. `POHM` is then no longer recoverable (dropping only
  `POHM` is cosmetic: P_loss minus the parts gives it to 5e-9). Attack through P_loss alone: 0.417, no gain over
  0.385; LightGBM 0.425 -> 0.437; all 6,014 rows, 13 devices and the 8 splits stay. Heating-mix detail survives in
  `ENBI`, `COCTR`, `TORQ` and the scheme categoricals.
* Against the harder fix B1 (auxiliary power only, drop the 23-25 Ohmic-only rows): it breaks the pooled test group
  (16 rows, below the 33-unit floor the split rests on) and departs from every scaling law's loss power, which
  includes the Ohmic power (domain practitioner, claim auditor). The remaining realised part inside `P_loss_planned`
  (2-9% of the power on beam-heated machines, all of it on 23 TCV/COMPASS rows) is the field's design input; the
  measured attack through it gains nothing. This residual is the critic's best ground under LEAK-41 ("whatever it
  scores"); I would put it to the curator as B3 vs B1, recommending B3, and rename/describe the column as "the
  heating powers as delivered, with the Ohmic power" so the text no longer claims it is all planned.
* Then re-run `dataset check` and the task probe with `--splits 8`, and restate the baselines.

**7. Small fixes the panel found go in without a decision (CLEAN-10 Should, writing)**

* `UNKNOWN` levels of `ICSCHEME` (916), `ICANTEN` (82), `ECHMODE`/`ECHLOC` (15) read as missing; check `OFF` vs
  `NONE` (column auditor). `XPLIM`'s 89 negative values: check the codebook's sign convention, mask if none.
* Text: "the four machines with fewest rows (COMPASS, TCV, TdeV, TFTR; 39 rows)" (TFTR is large, devil's advocate);
  "LS ahead on 3 to 4 of 8" (claim auditor got 3 with default LightGBM); dW/dt identity "with each device's dW/dt
  column"; the wall-material gap beside the size gap in `fit_reason` (domain practitioner); `PFLOSS` is a code
  estimate, large on PDX/TFTR/ASDEX.
* None of these touches a decision; they answer the blind reviewer's and practitioner's documentation asks.

**Summary for the mediator**

| # | Decision | Advocate |
|---|---|---|
| 8 | split G | stands (weighing; G+J is the mildest alternative) |
| 1 | released TAUTH | stands |
| 6 | whole tokamaks, time basis | stands, one clause |
| 2 | JET/AUG apart | superseded by 8 |
| 7 | Q95 dropped | stands |
| 4 | row selection | stands |
| 3 | PLTH -> planned power | stands for PLTH; `POHM` falls (point 6, B3) |
| 5 | metric origin source | stands with its reason written (or fallback) |

**Rebuttal (to the critic)**

The two briefs agree on most points. Issues 2, 4, 6 and 7 and the `PLTH` step stand on both sides; the differences are below.

* **Critic 1 (`POHM`): conceded in full, remedy B3.** One caveat on the critic's remedy. The critic attaches a
  `Potential leak, kept on purpose:` note to the Ohmic share left inside `P_loss_planned`. LEAK-6 and LEAK-41 say a
  rate's denominator "never stays with a note". So the remaining part cannot ship on a note alone. It ships because
  the field's design loss power includes the projected Ohmic power, and the attack through it measured no gain
  (0.417 vs 0.385). That reasoning is a curator call between B3 and B1, not an accepted leak. The mediator should
  put it as a decision item: B3 recommended, B1 as the implemented-strict row.
* **Critic 2 (split G): disputed as a fall, conceded as a reopen.** The critic itself calls it a weighing call.
  * No fact refutes the curator's reason. JET-out is not a major-radius step: JT-60U (3.13-3.40 m) trains.
    JET-out cuts the training side to 56%.
  * The JET-out scores are already in the notes, so the critic's minimum (c) is mostly done. What is missing is the
    fact that sets this case apart from economic_well_being, and the score argument in the acceptance text has to
    go (SPLIT-4). I accept both as text.
  * Between (a) and (b), only (a) leaves issue 1 untouched. I keep G as my recommendation, with (a) as the
    alternative.
* **Critic 3 (issue 1): conceded.** Issue 1 is tied to point 2's outcome. Under G, the CC reason gets rewritten to
  "never scored; recomputing gains nothing (0.392 vs 0.385)". The decision stands.
* **Critic 4 (metric origin): agreed.** It is a label only. I prefer `source` with the OLS-criterion reason; `fallback`
  is equally fine.
* **Critics 5 and 6, and the text fixes: agreed.** The wall-material gap belongs in `fit_reason`. The time-basis
  clause, the pooled-group wording, the `UNKNOWN` and `XPLIM` cleaning and the `PFLOSS` line need no decision.
  Reruns use `--splits 8`.

</details>

<details><summary>Second round 2026-12-12: Critic</summary>

**Position: ship only after changes.** One Must problem (point 1) is confirmed by four agents working independently,
and the remedy the panel's two leading options give does not close it. One weighing call (point 2) should go back to
the curator with the precedents beside it. Points 3 to 6 are smaller.

Not contested: issue 4 (row selection), issue 6 (whole tokamaks, no year split), issue 7 (`Q95` dropped), issue 2
(replaced by G). The devil's advocate tested each one and they stand. On issue 6 the split auditor measured that
training only on earlier rows does not flatter the shipped scores (LS 0.28 vs 0.38). The `PLTH` -> planned-power
step of issue 3 also stands. Only its premise that the result is "planned" falls (point 1).

**1. `POHM` is the measured loop voltage times the current, and it ships as a feature and inside `P_loss_planned` (LEAK-41 Must, LEAK-10 Must, LEAK-5 Must)**

* **Problem.** The definition drops `VSURF` and `TAUCR` as "outcomes of the discharge", and its prediction point says
  "nothing has been measured" (the prediction point and the dropped-outcomes bullet). But `POHM / IP` reproduces `VSURF`: the median ratio is
  1.0001 on 3,511 rows (column auditor) and 1.000 on 6 devices (claim auditor, a1). By Spitzer
  resistivity, Ohmic power at a fixed current falls as Te^-1.5. It therefore carries the realised temperature, and
  with it the stored energy that is the target's numerator. `POHM` also sits in the target's denominator: `TAUTH =
  WTH/PLTH`, and `PLTH` contains `POHM`.
* **Effect.** A log-linear participant, the field's own model, beats the published laws that saw the test devices
  by reading Te. The measured gains, each from a separate agent:

  | Agent | Experiment | Baseline -> result | Splits better |
  |---|---|---|---|
  | Devil's advocate | resistivity proxy added | OLS8 0.385 -> 0.249 | 8 of 8 |
  | Domain practitioner | log(POHM/IP^2) added | 0.385 -> 0.263 | 8 of 8 |
  | Task gamer | log POHM added | 0.384 -> 0.252 | not stated |

  For comparison, the published IPB98(y,2) scores 0.268. This gain is larger than the one from the realised `PLTH`
  (0.339), which the definition removed as a leak. Within devices, the residual correlation runs from -0.29 to -0.86
  (column auditor) and is r = -0.63 overall (task gamer).
* **Why the first round missed it.** `POHM` was kept because "dropping it changes nothing" for LightGBM (first-round
  practitioner: 0.549 -> 0.519; column auditor now 0.451 vs 0.444). LEAK-5 forbids that argument: the trees do not form
  `POHM/IP^2`, so a drop test cannot see the channel. The devil's advocate rule also applies: a mechanism that is
  shown is not cleared by a null gap.
* **The panel's mild options do not close it.**

  | Option | Proposed by | Why it fails |
  |---|---|---|
  | Drop the `POHM` column only | domain practitioner A, column auditor B | `POHM` = `P_loss_planned - (PNBI + PICRH + PECRH - PFLOSS)` to 5.5e-9 (devil's advocate), so it is rebuilt exactly |
  | Keep `POHM`, add a note | column auditor A, claim auditor A | LEAK-41 says such a column is "never a model input, whatever it scores", and its timing is after the shot (LEAK-10) |

* **Remedy: devil's advocate option B3.** Keep `P_loss_planned` (the field's loss power). Drop `POHM`, `PNBI`,
  `PICRH`, `PECRH`, `PFLOSS`, `PINJ` and `PINJ2` as separate features, so `POHM` can no longer be recovered.

  | Measure after B3 | Before | After |
  |---|---|---|
  | Attack through P_loss | OLS8 0.385 | 0.417 (no gain) |
  | LightGBM | 0.425 | 0.437 |
  | OLS8 | 0.385 | 0.385 (unchanged) |

  All 13 devices and all 6,014 rows stay. Add a `Potential leak, kept on purpose:` note for the realised Ohmic share
  that stays inside `P_loss_planned`. That share is 100% on the 23 Ohmic-only COMPASS/TCV rows, 20-28% on C-Mod,
  JFT-2M and TdeV, and 2-9% elsewhere. Then correct the text: "planned" and "nothing measured" become "heating
  powers as delivered, with the measured Ohmic power".

  The strict alternative is B1: auxiliary power only, which drops 25 rows. It leaves the pooled test group at 16
  rows, below the 33-unit floor, so I do not ask for it.

**2. Split G never tests JET or ASDEX Upgrade, and they are 79.6% of the rows (SPLIT-36, SPLIT-1, SPLIT-4 Must; USE-8)**

* **Problem.** The use case is a machine larger than any in the data (ITER, SPARC). Under G, the only test outside
  the training range of major radius is JT-60U: 100 rows, 1 of 8 splits (split auditor table). JET held out is the
  database's real size-extrapolation test, and it separates the models sharply:

  | Agent | Training mean | LS | LightGBM | Training share |
  |---|---|---|---|---|
  | Split auditor | 1.343 | 0.193 | 1.183 | 55.9% |
  | Devil's advocate | not stated | OLS8 0.194 | 1.081 | not stated |
  | Blind reviewer | not stated | power law 0.19 | 1.12 | not stated |

  Under G the two are close: 0.425 vs 0.385, with OLS ahead on only 3-4 of 8. The shipped score therefore ranks
  methods on interpolation among small, mostly pre-1998 machines.
* **Departure from precedent (precedent checker).** The other grouped `L-PLACE.groups` datasets test every group:
  gusto_i_mi_mortality, heart_disease, and economic_well_being_prediction_challenge. The last one (2026-11-25)
  dropped a design *because* it "never tested 9 countries". The stated reason here, "every projection is fitted with
  both", is true of every group in every dataset. The acceptance text also cites LightGBM's near-mean JET score as a
  reason, but SPLIT-4 says the size of a gap never decides a split.
* **Remedy, in the order I prefer:**
  * (a) G plus a ninth split with JET held out (AUG trains; 55.9% training).
  * (b) 1 x 10, adding JET and AUG as separate test groups (precedent checker's b).
  * (c) Minimum: keep G and write the JET-out scores and the reason it differs from economic_well_being into the
    notes and the acceptance, and drop the score argument from the acceptance.
* This is a weighing call, so it goes to the curator rather than being a forced change.

**3. Issue 1 (released AUG `TAUTH`) stands only because of G (USE-5 Should; PROV-13)**

* Under G the 523 departing ASDEX Upgrade rows only ever train. Recomputing them by `WTH/PLTH` gains nothing: OLS8
  0.392 / LightGBM 0.433 against 0.385 / 0.425 (devil's advocate).
* The recorded reason, "we trust the source", is thinner than what USE-5 asks for ("check how the source built its
  label"). The 1.08 median ratio is undocumented.
* If point 2 (a) is taken, nothing changes, because AUG still trains. If (b) is taken, these rows are scored again,
  and issue 1 must reopen with the codebook option B (bias +0.078 vs -0.014 on the first-round fit).
* Remedy: tie issue 1 to point 2's outcome. Under G, write the real reason into the CC line: the rows are never
  scored, and recomputing them gains nothing.

**4. Metric origin `source` is not backed by the source (MET-5 Should)**

* Hall et al. give R^2 as "model quality" (Table 1) and an in-sample RMSE side by side, without naming either as
  the criterion (precedent checker, from the first round's PDF copy).
* The record's own screening line says "none found as a ranked criterion ... so the fallback". The claim auditor
  could not open the PDF.
* The precedents differ: gusto_i used `context` for side-by-side metrics; gallstone_disease and early_stage_diabetes
  used `fallback`. The definition's `original` gives no reason for `source`.
* Remedy, label only (the score does not change): either `fallback`, or `source` with the written reason that OLS on
  ln tau minimises squared error on the log, as open_soil_spectral_library kept its tuning criterion.

**5. Notes the use case needs but the definition lacks (SPLIT-32 Should, USE-8)**

* **Wall material.** Every tungsten / ITER-like-wall row is JET or AUG, and neither is ever tested. The metal-wall
  confinement change, the main reason ITPA20 departs from IPB98(y,2), is therefore never scored (domain
  practitioner). Add it to `fit_reason` next to the size gap.
* **Time.** Held-out machines are mostly older than the training rows: 67-97% of training rows are later than every
  test row in 6 of 8 splits. The within-machine drift is about -0.06 ln tau per decade. Training only on earlier rows
  does not lower the error: LS 0.28 vs 0.38, LightGBM 0.46 vs 0.44 (split auditor). One clause in the time basis,
  with these numbers.
* **Pooled group wording.** "The four smallest" (the split constants' comment and the task summary) means the four machines with the fewest rows. TFTR is a
  2.46 m machine (devil's advocate, split auditor). Say "the four machines with fewest rows".

**6. Cleaning left undone (CLEAN-10 Should)**

* `ICSCHEME` (916 rows), `ICANTEN` (82) and `ECHMODE`/`ECHLOC` (15 each) carry an `UNKNOWN` level next to real
  missing values. `OFF` (1 row) stands beside `NONE`. Read `UNKNOWN` as missing and check `OFF` (column auditor).
* `XPLIM` has 89 negative distances (min -0.113 m) after the sentinel was masked. Check the codebook for a sign
  convention; mask them if there is none.
* `PFLOSS` is a code estimate on the measured discharge. It is 65-77% of the power on PDX and TFTR and 28% on ASDEX,
  so "planned" overstates it. Add one line to the notes; no change needed. It leaves the features under point 1's B3
  in any case.

**Text fixes (no decision)**

* "OLS ahead on 4 of 8": the claim auditor gets 3 of 8 with default LightGBM, and JT-60U at 0.298, not 0.247. Write
  "3 to 4 of 8".
* AUG departing rows: "mostly 1998-99 (404) and 2016-17 (100)". 30 rows fall outside "1998-99 and 2017".
* dW/dt identity "to 0.4% on every device": true with each device's own dW/dt column; with one column for all, up to
  6.1% (PDX).
* The prep task probe ran 5 of 8 splits by default. The recorded 8-split figures reproduce (devil's advocate), so
  nothing changes, but the reruns after point 1 must use `--splits 8`.

**Rebuttal (to the advocate's opening brief)**

The two briefs agree on most things. Both stand by issues 2, 4, 6 and 7, by the `PLTH` step of issue 3, and by the
cleaning and text fixes. Both also agree that `POHM` falls with remedy B3. Only split G is disputed, and only on
how much it needs.

**Point by point**

* **Advocate 6 (`POHM`, B3): agreed. I concede the advocate's correction on the note.**
  * LEAK-41 says a column that encodes a rate's denominator never ships "whatever it scores". So the realised
    Ohmic part left inside `P_loss_planned` cannot ship as an accepted leak with a `Potential leak, kept on
    purpose:` note.
  * It should go to the curator as a decision item instead:
    * B3 (recommended): the field's design loss power includes the projected Ohmic power, and the attack through
      `P_loss_planned` measured no gain (0.417 vs 0.385).
    * B1 (the strict row): auxiliary power only, which leaves the pooled test group at 16 rows.
  * The text fix stays: the power is "as delivered, with the measured Ohmic power".
* **Advocate 1 (split G stands): disputed in part. I accept "reopen", not "stands".**
  * *"The JET-out score is already in the notes."* That is only half true. It appears only inside the acceptance
    of `splits_rows_never_tested`, and there it is used as a *reason* not to test JET
    (SPLIT-4 forbids that use). It is also only LightGBM's score on the old 3 x 3 folds. The scaling fit's 0.19
    on the same JET fold is absent, and that number is what shows the fold separates model families rather than
    being unlearnable.
  * *"JET-out is no major-radius step, because JT-60U trains."* This is correct in R, and I concede it. But under
    JET-out the training mean scores 1.343 and LightGBM 1.08-1.18, while LS scores 0.19. JET lies outside the
    training range in the quantities the trees split on, even if not in R. JT-60U under G does not show this
    failure: LightGBM scores 0.24-0.30 on it (split auditor, claim auditor). So G keeps the R-extrapolation fold
    but drops the only fold that shows the failure the use case would meet (SPLIT-1, USE-8).
  * *The distinguishing fact ("JET and AUG hold 79.6% of rows and carry the size dependence").* This is a reason to
    *test* them, not to exempt them. The domain practitioner says a held-out tokamak is how the field checks a
    scaling law. economic_well_being dropped a design that "never tested 9 countries" (precedent checker). The two
    `splits_rows_never_tested` acceptances the advocate cites rest on time order, not on this ground.
  * I keep my order of remedies: (a) G plus one JET-out split, then (c) text. Both sides now agree it is a weighing
    call for the curator, with G as the implemented row.
* **Advocate 2 (issue 1 stands): conceded under G, as the advocate also conceded my tie.** The CC reason should be
  rewritten as the advocate proposes: never scored; recomputing gains nothing (0.392 vs 0.385). If the curator
  chooses (a), AUG still trains and nothing changes. Only a 1 x 10 split would reopen it.
* **Advocate 3, 4, 5, 7: agreed.**
  * Issue 3's `PLTH` step and issue 7 stand.
  * Issue 6 stands, with the time-basis clause added.
  * Issue 5 is a label only: `source` with the OLS-criterion reason, or `fallback`.
  * The cleaning and text fixes need no decision.

</details>

<details><summary>Second round 2026-12-12: Claim audit</summary>

**Verdict**

The definition's factual claims hold almost everywhere: the row selection, the target identity, the AUG anomaly,
the split, the baselines and the "published formulas saw the test devices" argument all reproduce to the third
decimal. One claim is refuted in substance and worth a decision: the "planned loss power" is not planned. It
contains the measured Ohmic power `POHM` (= `VSURF` x `IP` to 1.000 median on most devices), while `VSURF` itself is
dropped as an outcome of the discharge. On the 23 Ohmic-only rows (TCV 11, COMPASS 12), all in the pooled test group,
`P_loss_planned` is the measured Ohmic power alone, which is the target's denominator (LEAK-41 territory). Elsewhere it
is 2% to 28% of the power (median per device). Smaller: "OLS ahead on 4 of 8" and the per-group LightGBM numbers
depend on the LightGBM setup (I get 3 of 8), and the metric's source text could not be checked (site timed out).

**Claims table**

| # | Claim | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|
| 12 | 7,568 SELDB5; minus 281 spherical; minus 1,259 ELM-free `H` (removes T-10, TUMAN-3M); minus 14 no `TAUTH` = 6,014 rows, 13 tokamaks | re-select from the raw sheet | holds | exactly 7,568 / 281 / 1,259 / 14 / 6,014 / 13; T10 and TUMAN3M removed (a1) | PROV |
| 13 | Hall's 5,919 / 15 not reproduced; ELMy without Ohmic-only 5,957 in 12 | three flag combinations | holds | 5,957 / 12 reproduced; all phases with `TAUTH` 7,273 / 15 (the device count matches Hall, the row count does not) | PROV |
| 14 | `TAUTH = WTH/PLTH` to 1% on 91%; the rest AUG (a quarter) and two JT-60U | ratio per row | holds | 91.27% within 1%; off 523 AUG (24.5% of 2,133) + 2 JT60U | USE-5 |
| 15 | The 523 AUG rows lie in the campaigns 1998-99 and 2017; ratio median 1.08, 0.67-1.48 | years and ratio of the off rows | holds, wording loose | median 1.081, 0.673-1.475; years 1998: 134, 1999: 270, 2017: 89, 2016: 11, 2003: 15, 1996/2004: 1 each, 2011: 2 (30 rows outside "1998-99 and 2017") | writing |
| 16 | `PLTH` + dW/dt term = planned power to 0.4% on every device; `PL` = `PLTH` + `PFLOSS` on 91% | ratio planned / (PLTH + DWDIA, DWMHD or DWHC) per device | holds as a median, with the device's own dW/dt column | best column per device: median |dev| 0.0% to 0.3% (ASDEX 0.3%, AUG 0.4%); one column for all (DWDIA) up to 6.1% (PDX); PL identity 0.91 | LEAK-41 |
| 21 | `P_loss_planned` never missing or non-positive; it is the "planned" power without what is measured | null/sign count; share and origin of `POHM` | first part holds; "planned" **refuted** | 0 missing, 0 non-positive; but `POHM / (VSURF x |IP|)` median 1.000 on ASDEX, AUG, JFT2M, JT60U, PBXM, TCV (0.93-1.06 on CMOD, COMPASS, D3D, PDX): `POHM` is the measured loop voltage times current. `VSURF` is dropped as "an outcome of the discharge" (claim 17). POHM share of the planned power, median per device: TCV 1.00, COMPASS 1.00, CMOD 0.28, JFT2M 0.20, TDEV 0.20, PDX 0.14, others 0.02-0.09; 23 rows Ohmic-only (`AUXHEAT = NONE`: TCV 11, COMPASS 12). `POHM` negative on 8 rows (PBXM 6, TFTR 2) | LEAK-41, LEAK-10 |
| 21b | (implied) the power carries no realised outcome | OLS on the 8 scaling logs with aux power only (no `POHM`), LightGBM without `POHM` and `P_loss_planned` (with aux-only power) | the Ohmic power is load-bearing for the scaling fit, small for LightGBM | OLS 0.384 -> 0.704 (pooled group 0.756 -> 3.06, C-Mod 0.120 -> 0.335, PBX-M 0.324 -> 0.478); LightGBM 0.437 -> 0.448 | LEAK-41 |
| 23 | `IP`, `BT` signs are orientation conventions | sign per device | holds | CMOD, TDEV `IP` all negative; AUG `BT` all negative; JET and D3D both signs | CLEAN |
| 25 | Sentinels read as missing; none left | search shipped numerics for -9.999e-09 and -9,999,999 after the cleaning | holds | none left (other large magnitudes are SI units: m^-3, W, Hz) | CLEAN |
| 26, 45 | Training mean 1.10, OLS 0.38, LightGBM 0.42; OLS 0.12 (C-Mod) to 0.76 (pooled); OLS ahead on 4 of 8; LightGBM 0.25 (JT-60U) to 0.94 | rerun on the 8 shipped splits | holds except the LightGBM details | mean 1.103, OLS 0.384 (C-Mod 0.120, pooled 0.756); LightGBM 0.437 (0.232 PBX-M to 0.906 pooled; JT-60U 0.298, not 0.247); OLS ahead on **3** of 8 (D3D, C-Mod, pooled) | TP-3 |
| 47 | LightGBM beats the training mean on 7 of 8, not D3D | same | holds | D3D 0.445 vs 0.428 | TP-1 |
| 26 | random rows LightGBM 0.12 | 5-fold random rows | holds (direction) | 0.095 (5 folds, seed 0) | SPLIT |
| 27 | Published IPB98(y,2) / ITPA20 0.27 / 0.28; OLS on all rows 0.286; IPB98(y,2) fitted on 1,325 shipped rows of 11 devices | formulas with `P_loss_planned`, `KAREA` as kappa_a; flag counts | holds | 0.268 / 0.283; all-rows OLS 0.286; flag `DB3V5` = 1,325 rows, 11 devices on the shipped rows | TP-4, TP-11 |
| 8, 30, 31 | only JT-60U's test larger than every training machine; JET 2.9, JT-60U 3.3 m; counts per device; training 92.8%-99.4% | RGEO per device and per split | holds | JT60U RGEO 3.13-3.40 vs JET max 3.01 (the only fold whose test max exceeds the training max); counts 2,652 / 2,133 / 431 / 388 / 100 / 97 / 70 / 59 / 45 / 16+11+10+2; training 0.928-0.994 | SPLIT-36 |
| 40, 48 | `DATE` valid on every shipped row but 79 of JT-60U's 100; 1982-2017 | date parse | holds | 79 JT60U dates are month-level (day 00); range 19820622-20171026 | time |
| 29 | Metric `rmse` on ln tau, origin `source`, "RMSE of the log-linear scaling fit ... in-sample" in Hall et al. 2026 | open the reference | **untested** | the indico PDF timed out twice (WebFetch, curl 80 s); a web search finds the abstract (size scaling, ITER/SPARC projections) but not the text. Note the record's own screening says "none found as a ranked criterion (both papers ... report coefficients, error bars and R²)", which the `source` origin contradicts unless the PDF does name RMSE | MET-1, MET-3 |
| 29 | (MET-2) computable on every fold | test rows per fold, scoring columns | holds | 39 to 431 test rows, no scoring inputs needed | MET-2 |
| 18, 22 | Q95 and PHASE numbers (random device folds before 12-09) | - | untested | measured on splits that no longer ship; both columns are dropped, so a refutation changes nothing | - |
| probes | no copies across splits | leak probe `exact_copies` | holds | 0 matched of 1,229 test rows | LEAK-9 |

**Refuted and untested, ranked**

1. **"Planned loss power" contains the measured Ohmic power (validity, LEAK-41 / LEAK-10, consistency with the
   `VSURF` drop).** `POHM` is `VSURF` x `IP` in the release; `VSURF` is dropped as an outcome, `POHM` ships as a
   feature and as part of `P_loss_planned`. Ohmic power falls with electron temperature (Spitzer resistivity), so it
   carries a discharge outcome, and on Ohmic-only rows it is the whole target denominator (`TAUTH = WTH / PLTH`,
   `PLTH` ~ `POHM` there). Size: 23 rows (TCV 11, COMPASS 12), all in the pooled test group of 39; 20-28% of the power
   on C-Mod, JFT-2M and TdeV; 2-9% on JET, AUG, D3D, JT-60U. The scaling-law field uses the measured `POHM` the same
   way, so this is the field's convention, not an invention of ours; but the definition calls it "planned" and says
   "nothing measured". Options, mildest first:
   * A: keep, and rewrite the text: `P_loss_planned` is "the heating powers as delivered, with the measured Ohmic
     power", and say where it is all of the power (23 Ohmic-only rows of TCV and COMPASS).
   * B: drop the 23 Ohmic-only rows (as Hall's 5,957 "without Ohmic-only" selection does); the pooled test group
     would fall to 16 rows (COMPASS EC 4, TdeV 10, TFTR 2), below the 33-row floor the split uses, so TCV/COMPASS
     would have to join training or the pool be re-cut.
   * C: replace `POHM` by a design-time estimate (not available in the release; costly).
   Recommendation: A, with the measured share in the note; B only if the curator reads the Ohmic-only rows as a
   leak rather than the field's convention. Also note the 8 negative `POHM` values (PBX-M 6, TFTR 2).
2. **Metric source (MET-1, untested).** Whether Hall et al. name RMSE on ln tau could not be checked (site down).
   The record's screening line says the papers report R² and coefficients, not RMSE. Remedy: open the PDF once
   more; if it gives no RMSE, the origin is `fallback` with that reason (the score does not change).
3. **"OLS ahead on 4 of 8" and the per-group LightGBM range (TP-3, minor).** With default LightGBM I get 3 of 8 and
   JT-60U 0.298 (claimed 0.247); the mean (0.437 vs 0.425) is within seed and setup noise. Remedy: state the count as
   "3 to 4 of 8" or drop it; the conclusion (a linear scaling fit competes with trees on unseen machines) stands.
4. **AUG anomaly wording (writing, minor).** 30 of the 523 departing rows are outside "1998-99 and 2017" (2016: 11,
   2003: 15, 1996/2004/2011: 4). Remedy: "mostly 1998-99 (404) and 2016-17 (100)".
5. **dW/dt identity "to 0.4% on every device" (minor).** Holds as a per-device median with the device's own dW/dt
   column (DWMHD or DWDIA); with a single column it is up to 6%. Remedy: "with each device's dW/dt column".

</details>

<details><summary>Second round 2026-12-12: Column audit</summary>

**Files**

The release (DOI 10.11578/1814950) has three files: `HDB5V2.3.xlsx` (read), the `.doc` variable list and
`DB4v5_variables.pdf` (documentation, reason given). Nothing left out. Fine.

**Prediction point (from the definition)**

A design team with a planned device or scenario: engineering parameters set, nothing measured in the plasma. The
definition drops every quantity measured in the discharge, explicitly including the loop voltage `VSURF` and what is
computed from it (`TAUCR`).

**Column table**

| column | meaning (release's list) | known at prediction? | dtype and cleaning | verdict | rule |
|---|---|---|---|---|---|
| IP | plasma current (A), magnitude | yes (set) | float, abs() of device sign convention | fine | |
| BT | toroidal field (T), magnitude | yes | float, abs() | fine | |
| IGRADB | ion grad-B drift towards X-point (+1/-1) | yes | float ±1, 6.3% missing (PBXM, TFTR all) | fine | |
| IEML | ergodic magnetic-limiter coil current | yes | float, 49% missing, 2,999 zeros | fine | |
| NEL | line-averaged electron density | yes in practice (density is a feedback-controlled programme value, the scaling laws' input) | Float64 (parsed from text) | fine | USE-6 |
| FUELRATE | extra gas fuelling rate | yes (actuator) | float, sentinel read as missing; present only on JET and AUG (all missing on 11 devices), 1,319 zeros | fine (device-specific) | |
| XGASZ, XGASA | charge, mass of the extra-fuelled gas | yes | numeric codes of species (0 = none) | fine | |
| MEFF | effective atomic mass | yes (isotope mix planned) | float | fine | |
| PGASA, PGASZ, BGASA, BGASZ, BGASA2, BGASZ2 | working and beam gas mass/charge | yes | numeric species numbers, 0 = no beam | fine | |
| RGEO, AMIN, KAPPA, KAPPAA, KAREA, DELTA, DELTAU, DELTAL, INDENT, AREA, VOL, SURFFORM | geometry and shape (equilibrium reconstruction, but programmed shape) | yes | float; INDENT sentinel fixed; DELTAU negatives (465) physical | fine | |
| SEPLIM | separatrix-wall gap | yes | float, 2.3% missing | fine | |
| XPLIM | X-point-wall gap | yes | float, 62% missing; **89 negative values** (min -0.113 m) | question: impossible or a convention? | CLEAN-10 |
| POHM | total Ohmic power | **no**: `POHM / IP` equals the dropped `VSURF` (median ratio 1.0001 on 3,511 rows with both) | float; 8 negative values (min -0.78 MW) | **leak (another encoding of a dropped outcome), see problem 1** | LEAK-10 |
| ENBI | power-weighted beam energy | yes | sentinel fixed | fine | |
| PINJ, PINJ2 | injected beam power per source | yes | float | fine | |
| COCTR | co-injected fraction | yes | float | fine | |
| PNBI | injected minus shine-through | mostly (shine-through modelled from density) | float | fine | |
| PFLOSS | beam power lost (charge exchange, orbits), from codes | modelled from profiles; within-device residual corr. small (-0.15 to +0.17, JT-60U +0.47) | float | fine, note | |
| ECHFREQ, PECRHC, PECRH | ECRH frequency, coupled, absorbed | yes; absorbed equals coupled on >90% of rows | float | fine (near copy, not exact) | CLEAN-5 |
| ICFREQ, PICRHC, PICRH | ICRH frequency, coupled, absorbed | absorbed is modelled (median ratio 1.0, 10% at 0.8) | float | fine | |
| TORQ | beam torque from formula | yes; JET only (84% missing) | float | fine | |
| P_loss_planned | POHM+PNBI+PICRH+PECRH-PFLOSS | partly: carries POHM | float | follows problem 1 | LEAK-10 |
| AUXHEAT | heating mix | yes | category | fine | |
| PELLET | pellet / fuelling mode | yes | category; levels NONE, GP_D, GAS-FUEL, GP_H, D | fine | |
| CONFIG | configuration | yes | category | fine | |
| WALMAT, DIVMAT, LIMMAT, EVAP | materials, wall conditioning | yes | category | fine | |
| PREMAG | pre-magnetisation | yes | category, 20% missing | fine | |
| ECHMODE, ECHLOC | ECRH mode, launch location | yes | category; **`UNKNOWN` level (15 rows)** beside real missing | cleaning | CLEAN-10 |
| ICSCHEME, ICANTEN | ICRH scheme, antenna phasing | yes | category; **`UNKNOWN` 916 and 82 rows**, `OFF` (1 row) beside `NONE` | cleaning | CLEAN-10 |
| device | tokamak | group column, not a feature | category | fine | LEAK-33 |

Dtype probe: 0 of 56 flagged; no count or code mistyped by my reading either. The `time` probe flags `XGASA`/`PGASA`
as period columns: a device/era property; not a problem for a device split.

**Problems, ranked**

**1. `POHM` ships the dropped loop voltage (LEAK-10, Must to decide; measured mechanism, no tree gain)**

* `POHM / IP` reproduces `VSURF` (median ratio 1.0001, log-corr of POHM with VSURF*IP 0.72 overall because of the
  inductive correction on some rows). The definition drops `VSURF` and `TAUCR` as outcomes of the
  discharge; any model can rebuild `VSURF` from two shipped columns. The loop voltage is the plasma resistivity, set by
  the electron temperature (Spitzer, ~Te^-3/2): a consequence of the confinement the task predicts.
* Within each device, after the least-squares scaling fit (eight IPB98 logs, planned power), the residual of ln tau
  correlates with log(POHM/IP) at -0.29 (ASDEX), -0.60 (AUG), -0.72 (C-Mod), -0.64 (D3D), -0.36 (JET), -0.29 (JFT-2M),
  -0.86 (JT-60U), -0.44 (PBX-M); +0.13 on PDX. The same with the dropped `VSURF`: -0.15 to -0.71. Part of the sign is
  mechanical (POHM sits in the denominator of tau), but log P is already in the fit.
* Gain on the shipped splits is nil for LightGBM (400 trees, lr 0.05, seeds 0-2): all 0.451, without `POHM` 0.444,
  without `POHM` and `P_loss_planned` 0.457, with `VSURF` added 0.443. Across machines the tree does
  not use it; a shown mechanism is still not cleared by a null gap.
* Weighing: every scaling law puts the measured Ohmic power into its loss power, and a design team does project it (a
  transport code's Te gives it). Its share of `P_loss_planned` is small on beam-heated machines (median 2% to 9%) but
  0.20 to 0.28 on C-Mod, JFT-2M, TdeV, and 1.0 on COMPASS and TCV (Ohmic-only rows), i.e. the pooled small test group.
* Options: (A) keep `POHM` and `P_loss_planned` as they are, with a `Potential leak, kept on purpose:` note naming that
  `POHM/IP` is the dropped `VSURF` and the within-device correlation; (B) drop the `POHM` column and keep it only inside
  `P_loss_planned` (the scaling convention; VSURF no longer recoverable directly, though P_loss minus the auxiliary
  powers still gives POHM, so B is cosmetic unless (C)); (C) drop `POHM` and build the loss power from the auxiliary
  powers only (Ohmic-only rows then have no power: would need dropping COMPASS/TCV Ohmic rows or a planned Ohmic
  estimate). Recommendation: A, because the field's design input includes the Ohmic power and the leak gives no measured
  gain across devices; the note must say it, since the definition's own reasoning for `VSURF` otherwise contradicts it.

**2. `UNKNOWN` codes left as levels (CLEAN-10, Should)**

`ICSCHEME` 916 rows, `ICANTEN` 82, `ECHMODE`/`ECHLOC` 15 each carry `UNKNOWN` next to real missing values (ECHMODE
28.6% NaN). Remedy: read `UNKNOWN` as missing; check whether `OFF` (1 row each in ICSCHEME/ICANTEN) means `NONE`.

**3. `XPLIM` negative values (question, CLEAN-10)**

89 rows with a negative X-point-to-wall distance (min -0.113 m), after the -9.999e-09 sentinel was masked. A distance
cannot be negative unless the codebook gives a sign convention (X-point behind the target). The PDF codebook could not
be rendered here; check its entry for XPLIM: if no convention, mask them.

**4. Minor notes (no action needed)**

* `POHM` has 8 negative values (inductive correction): physical for a transient, fine.
* `FUELRATE` and `TORQ` exist only for JET/AUG and JET: device-specific, missing elsewhere; acceptable since those two
  always train (the test devices see them all-missing, a model cannot transfer them).
* `PECRH` equals `PECRHC` on >90% of rows: near copy, keep.
* Observation, not a column problem: dropping `PFLOSS` lowers LightGBM's RMSE 0.451 to 0.406 (largest on JT-60U 0.274
  to 0.151), above the seed sd (~0.015); a cross-machine overfit on a code-computed loss, not a leak.

**Verdict**

No column is known only after the outcome except `POHM`, which re-encodes the dropped loop voltage; it is the field's
convention and scores no gain across machines: keep with a note (option A) or drop (B/C) is the curator's call. Two
cleaning fixes (UNKNOWN codes, XPLIM sign) are small. Everything else is fine.

</details>

<details><summary>Second round 2026-12-12: Split audit</summary>

**Verdict: right with notes**

Holding out whole tokamaks matches the use case: projecting a machine the data does not contain. The group id is the
source's `TOK`, a true id. `device` is not a model input (checked: it is absent from `feature_cols`). No leak runs
through the split. My notes cover what the test leaves out (upward extrapolation in size) and one line of the time
basis.

**Tree walk (SPLIT-36)**

Collection type `Experimental Results` leads to [EXP.meets]. A planned tokamak is another instrument or site, which
leads to the **Place step**. [PLACE.several] is yes (13 devices, several of them large enough to test), so the leaf is
**[L-PLACE.groups]**, `UnseenGroup`. Read as "a kind the data does not contain" ([EXP.kind-key], yes), the walk ends at
[L-EXP.kind] with the same split. The definition names `L-PLACE.groups`, and the shipped split and time basis match it.
This is not a departure.

Time: the samples are spread over time and dated (1982-2017; 5,935 of 6,014 rows have a valid `DATE`). The tree says
that a use case meeting both another place and a later time takes the place step, and its time basis names the later
time as untested. The time basis does that only in part (note 2 below).

**Split facts (the 8 shipped splits)**

| split | test | n test | train share | test years | train rows later than every test row | test R (m) | R outside train range | mean | LS | LGBM |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | ASDEX | 431 | 92.8% | 1982-1990 | 91.8% | 1.63-1.70 | 0% | 1.102 | 0.590 | 0.377 |
| 1 | D3D | 388 | 93.5% | 1988-2005 | 30.4% | 1.60-1.86 | 0% | 0.428 | 0.252 | 0.462 |
| 2 | JT60U | 100 | 98.3% | 1995-2006 | 27.5% | 3.13-3.40 | 100% | 0.424 | 0.345 | 0.237 |
| 3 | PDX | 97 | 98.4% | 1983 | 96.6% | 1.40 | 0% | 1.219 | 0.382 | 0.286 |
| 4 | JFT2M | 70 | 98.8% | 1988-1995 | 82.8% | 1.29-1.32 | 0% | 1.718 | 0.301 | 0.256 |
| 5 | PBXM | 59 | 99.0% | 1989-1990 | 87.1% | 1.62-1.66 | 0% | 1.090 | 0.324 | 0.338 |
| 6 | CMOD | 45 | 99.3% | 1996-1998 | 67.5% | 0.67-0.68 | 0% | 0.828 | 0.120 | 0.486 |
| 7 | COMPASS+TCV+TDEV+TFTR | 39 | 99.4% | 1990-1998 | 66.6% | 0.55-2.46 | 41% (COMPASS, below) | 2.016 | 0.756 | 0.914 |
| mean | | | | | | | | 1.103 | 0.384 | 0.420 |

This reproduces the record's numbers (training mean 1.103, LS 0.385, LightGBM 0.425).

**Findings, ranked**

**1. The test barely covers the use case's extrapolation in size (P4 honest evaluation / SPLIT-1; a weighing for the curator)**

- The use case is ITER or SPARC, a machine larger than every training machine (or with a higher field).
- Only JT-60U (100 rows, one of 8 splits) lies outside the training range of major radius. The other 7 tests are
  mid-size or small machines inside the range spanned by JET and AUG, which always train.
- JET is never tested, yet it is the strongest test of extrapolation the data offers. Held out (with AUG and the rest
  in training, 55.9% train share), it gives:
  - training mean 1.343;
  - LS 0.193;
  - LightGBM 1.183.
- AUG held out (64.5% train share): mean 0.829, LS 0.226, LightGBM 0.316.
- So the shipped score does not measure the property that separates models that extrapolate in size from models that
  do not. A tree model scores near the mean on JET. The shipped mean has LightGBM at 0.42 against LS at 0.38, a gap
  much smaller than the one JET shows.
- The definition's reason for always training on JET and AUG is that "every projection is fitted with both". That
  reason concerns the final fit, not what a test has to measure. `fit="approximate"` and the `fit_reason` already
  admit the gap.

Options:
- **A, as implemented:** keep the 8 splits. The gap stays named in the `fit_reason`.
- **B:** add JET held out as a 9th split, with a training share of 55.9%. This is above the 50% floor of a temporal
  split, but that floor does not apply to a grouped split.
- **C:** add both JET and AUG as test splits (10 splits).

I recommend A or B. B adds the one test of the use case's direction (larger and longer-running machines) at the cost of
one split dominated by a single machine. This is the curator's call, because the 2026-12-09 decision chose A on
purpose.

**2. The time basis does not say that the test machines mostly predate the training rows (SPLIT-32 / SPLIT-36 note; wording only)**

- In 6 of 8 splits, 67% to 97% of the training rows are later than every test row. Examples: ASDEX (1982-1990) and
  PDX (1983) are tested with JET and AUG rows up to 2017 in training.
- The time basis lists "a later period on the same machines" as untested. A planned machine is also later than all the
  data, so the basis should name that the reverse holds here.
- **Measured: no flattering.** I trained only on rows dated no later than the test machine's last row (7 splits; PDX
  has only 125 such rows and was skipped). The scores were:
  - LS: 0.282 against 0.384 shipped;
  - LightGBM: 0.456 against 0.439 shipped.
- Per split, time-respecting training helps LS on the old machines (ASDEX 0.280 vs 0.590, JFT2M 0.160 vs 0.301,
  PBXM 0.210 vs 0.324) and hurts it on C-Mod (0.299 vs 0.120).
- Same-size random controls show the effect comes from the era of the rows, not from the number of rows. Examples:
  ASDEX LS control 0.603, PBXM 0.539.
- The later rows therefore do not leak in the direction that flatters. If anything they make old machines harder to
  predict, which fits the record's drift of about -0.06 per decade in the scaling residual.
- Remedy: one clause in the time basis, e.g. "held-out machines are mostly older than the training rows; training
  only on rows up to each test machine's last date does not lower the error (LS 0.28 vs 0.38, LightGBM 0.46 vs 0.44)".
  No re-split.

**3. The pooled small-machine test mixes extremes (note)**

- Split 7 pools COMPASS (R 0.56 m, below every training machine), TCV, TdeV and TFTR (2 rows, R 2.46 m).
- It has the largest errors (LS 0.756, LightGBM 0.914) and weighs as much as ASDEX's 431 rows in the 8-split mean.
- This is acceptable as a "small machines" test. TFTR's 2 rows are a large machine inside that group, which the
  `splits_comment` could state.
- No change needed.

**Checked, nothing found**

- **Group id:** `TOK` is a true id. ASDEX and ASDEX Upgrade (AUG) are distinct machines, correctly separate.
- **Shots:** shots repeat up to 15 time slices but stay inside a device, so they cannot cross the split.
- **Time probe:** it flags `XGASA` / `PGASA` as period-valued columns (21 levels; fuel gas eras). Under a device split
  this is no leak; gas is a design parameter.
- **Split dimensions:** 1 × 8 instead of 3 × 3 (SPLIT-33) is accepted with a reason. Every test holds 39 or more
  rows, and the 8 training sides differ.
- **Temporal-only checks:** the time-column moment, the lead-time gap and the completeness of the newest period do not
  apply, since the split is not temporal.
- **SPLIT-28:** does not fire. LS and LightGBM beat the mean on every split. The closest case is D3D, where LightGBM
  scores 0.462 against a mean of 0.428: one split above the mean, not most.

</details>

<details><summary>Second round 2026-12-12: Domain practitioner</summary>

Actor: a confinement physicist on a design team (ITER / SPARC / a next-step device) who projects the thermal energy
confinement time of a planned machine or scenario from its engineering parameters, as the ITPA scaling laws are used.
**Fit: approximate (agree)**

A held-out tokamak is how my field checks a scaling law before trusting it for a new machine, but ITER and SPARC lie
outside the tested range (only JT-60U is larger than every training machine; JET and ASDEX Upgrade are never tested),
so the data is a stand-in with a known gap (USE-8). The use case, actor, moment and decision are real (USE-1), the
target is the quantity I act on (USE-5), the entity is new (USE-10, grouped split right).

**Gaps, ranked by how much they change the task**

1. **`POHM` is a measured outcome and ships (as a feature and inside `P_loss_planned`).** The source defines it as
   "Total Ohmic power", i.e. plasma current times the measured (inductively corrected) loop voltage. At fixed current
   and geometry it is the plasma resistance, eta ~ Zeff Te^-3/2: it tells me how hot (and how clean) the plasma got,
   which is the stored energy the target divides. The definition drops `VSURF` and `TAUCR` exactly for this reason
   ("loop voltage `VSURF` and what is computed from it"), and `ZEFF`, `TEV`, but keeps `POHM`. A designer does not know
   the ohmic power before the shot except from a transport model of the very confinement being predicted.
   Measured:
   * within-device partial correlation of log(POHM/IP^2) with ln tau, given the eight IPB98(y,2) logs and device fixed
     effects: -0.358 (n = 5,940; the physical sign: higher resistance, colder plasma, shorter tau);
   * least squares on the eight scaling logs, 8 shipped splits: 0.385 RMSE of ln tau; adding log(POHM/IP^2):
     **0.263, better on 8 of 8 splits** (ASDEX 0.596 -> 0.314, JT-60U 0.345 -> 0.193, JFT-2M 0.301 -> 0.117,
     four smallest 0.756 -> 0.652). That is a larger gain than the realised `PLTH` gave (0.339), which the definition
     treated as a leak and removed. Geometry is inside the span of the logs (ln a = ln eps + ln R), so the gain is the
     resistivity, not the machine size.
   * LightGBM (400 trees, seeds 0-2) does not find it: all features 0.437, without the `POHM` column 0.423, with
     log(POHM/IP^2) added 0.436. The channel is open to any log-linear participant (the field's
     natural model, and a task gamer's first move), not to untuned trees.
   Options:
   * A (recommended): drop the `POHM` column; keep it inside `P_loss_planned` as the field's loss-power convention
     (IPB98(y,2) uses the measured ohmic power; for every non-ohmic device it is a few percent of the power, median
     share 2-5% on JET, AUG, D3D, ASDEX, JT-60U). Re-measure the OLS and LightGBM baselines; note the residual channel
     (ohmic H-modes of COMPASS and TCV, where `P_loss_planned` is all ohmic, C-Mod 28%, JFT-2M/TdeV 20%) as a
     `Potential leak, kept on purpose:` note.
   * B: also take `POHM` out of the planned power (auxiliary power only). Breaks the ohmic H-mode rows of COMPASS and
     TCV (power 0) and departs from every published scaling; not recommended.
   * C: keep as is, with a `Potential leak, kept on purpose:` note giving the 0.385 -> 0.263 number. Inconsistent with
     the `VSURF`/`PLTH` drops.
2. **`PFLOSS` is a code calculation on the measured discharge, and on some machines it is most of the heating.**
   "Neutral beam power that is lost from the plasma through charge exchange and unconfined orbits": computed with the
   measured density and profiles. Median share of the planned power: PDX 0.65, TFTR 0.77, ASDEX 0.28, PBX-M 0.22,
   JT-60U 0.19, JET 0.02, AUG 0.07. A design team computes beam losses too (with predicted profiles), and it is the
   field's convention, so I accept it; but "planned" overstates it on PDX/TFTR/ASDEX. A one-line note in the comments
   would do; no change needed. (TFTR's 2 rows have negative `POHM`, the inductive correction; harmless.)
3. **The tested machines are small, carbon- or steel-walled; the projection is a large metal-wall machine.** All
   tungsten / ITER-like-wall rows are JET and AUG (WALMAT W, IN), which never test; C-Mod's molybdenum is the only
   high-Z test. The metal-wall confinement change (the main reason ITPA20 departs from IPB98(y,2)) is therefore never
   scored. `fit_reason` names the size gap; I would add the wall in the same sentence. No data change possible.
4. **A row is a time slice; my decision unit is a machine/scenario.** Scans contribute as many slices as they have.
   The score is averaged over splits, so each held-out machine (or the pooled four) weighs equally, which is how I
   would judge a scaling's portability. Acceptable as is.
5. **Line-averaged density is measured, not set.** A design fixes it as a Greenwald fraction and achieves it with
   fuelling; the realised value is close to the target in H-mode. Standard in every scaling; acceptable.

**Would I use the model?**

I would use the benchmark's ranking as evidence of which method carries confinement to a machine it has not seen, and
trust a model that is log-linear (or extrapolates in size) over one that is not: on these splits trees score near the
scaling fit only because the held-out machines sit inside the training size range. I would distrust any model that
reads a measured quantity of the discharge (gap 1). The departing ASDEX Upgrade targets do not touch scoring (AUG is
never tested).

**Metric: yes**

`rmse` on ln tau is the field's own error measure (the scaling fits' log RMSE, read as a relative error on tau), the
log is the scale every projection is quoted on (MET-3 satisfied without a transform), and it is a proper score for a
point prediction of the number I use (MET-1, MET-8). Unit: per row within a held-out machine, machines weighted equally
across splits, which matches how I compare scalings. I would choose the same; a per-machine mean log bias would be a
useful secondary readout (it is the H-factor error a designer feels) but needs no change (MET-6/7/9 do not apply:
regression, no threshold).

**Expert changes, in order**

1. Drop the `POHM` column (option A), re-run the baselines, add the residual-channel note.
2. Name the wall-material gap in `fit_reason` next to the size gap.
3. A sentence that `PFLOSS` is a code estimate on the measured discharge (large on PDX, TFTR, ASDEX).

</details>

<details><summary>Second round 2026-12-12: Blind review</summary>

**Verdict: include with changes.** Real task (thermal energy confinement time on a machine not yet operated, how
ITER-type designs are sized); holding out whole devices fits. As prepared, the score mostly measures extrapolation in
machine size, and two folds hold 79% of rows.

8-fold GroupKFold on `device`, pooled out-of-fold (folds: JET | AUG | ASDEX | D3D | JT60U | PDX+TDEV |
COMPASS+JFT2M+TCV+TFTR | CMOD+PBXM):

| Model | R2 | RMSE (log) |
|---|---|---|
| Constant | 0 | 0.795 |
| Published IPB98(y,2), no fitting | 0.893 | 0.260 |
| 8-variable power law (linear on logs), refit per fold | 0.881 | 0.274 |
| LightGBM, all 57 features | 0.016 | 0.788 |
| LightGBM, linear trees + log features | 0.276 | 0.676 |
| LightGBM, random KFold (contrast) | 0.984 | 0.100 |

1. **Score dominated by extrapolation and two machines.** JET 2,652 rows (44%), AUG 2,133 (35%); TFTR 2, TDEV 10,
   TCV 11. JET fold: LightGBM RMSE 1.12 (worse than constant), power law 0.19. Trees cannot extrapolate beyond the
   trained size/current range. Change: say so in the task text, report per-device error beside pooled, drop/merge
   devices with < ~20 rows.
2. **`P_loss_planned` is the target's denominator**: equals POHM + PNBI + PECRH + PICRH − PFLOSS on 100% of rows;
   target = log(thermal energy / loss power). Standard input in scaling laws, but "planned" misleads (POHM measured,
   PFLOSS code-computed). Dropping it: grouped LightGBM R2 0.016 → 0.012. Change: rename/document, or keep only
   design-time inputs (current, field, density, heating powers, geometry, ion mass).
3. **No discharge id**; several time slices per discharge in the source; no duplicate rows; device grouping keeps a
   discharge in one fold, so no leak.
4. Preparation: `NEL` nullable Float64 unlike others; mostly-missing TORQ 84% (D3D, JET only), XPLIM 62%, IEML 49%,
   FUELRATE 30%, ECHFREQ 29% (with WALMAT, DIVMAT, EVAP they identify the machine; little effect under device
   grouping); 8 rows negative POHM (lowest −0.78 MW).
5. **IPB98 baseline not independent** (fitted on an earlier version of this database); a per-fold power law still
   0.274: strong signal, hard for flexible models rather than trivial.

Not checked: paper (paywall), EPS 2026 proceedings (no response); selection subset, exact definitions, whether 6,014
rows match a published subset. Licence per the Princeton data page: CC BY 4.0.

</details>

<details><summary>Second round 2026-12-12: Task gamer</summary>

**Verdict: moderately gameable.** Measured ohmic power (`POHM`), in the features and inside `P_loss_planned`, is an
outcome signal: it cuts RMSE by 0.08 to 0.13. Format, order and copy attacks found nothing.

Honest models (mean RMSE over 8 folds): untuned LGBM on `features()` 0.436 (random column 0.433-0.441); LGBM on the
residual of the unfitted IPB98(y,2) formula ("H") 0.300 (random column 0.296-0.300). The gap is a better honest
model (trees do not extrapolate to unseen machine sizes), not a flaw.

| # | Exploit | Honest | Exploited | Gain (per split) | Deployed model has it? | Fix |
|---|---|---|---|---|---|---|
| 1 | Measured `POHM`, inside `P_loss_planned` and as its own column | log-linear on 8 scaling vars 0.384; H' (power = PNBI+PECRH+PICRH, no POHM/PFLOSS) 0.399 | log-linear + log POHM 0.252; H' + POHM 0.316; H with POHM in P_loss 0.300 | 0.13 (-0.04 to +0.31); 0.083 (-0.19 to +0.25) | No: POHM = V_loop·Ip, measured after the discharge | Drop POHM; rebuild planned power from auxiliary heating (+ an ohmic estimate from design variables if wanted) |
| 2 | Statistics of the held-out device's own test rows (IP, P_loss, NEL relative to device mean) | H 0.300 | 0.262 | 0.038 (-0.13 to +0.02) | No; needs the `device` column, which the task forbids; with a machine key rebuilt from RGEO+BT (85% pure) no gain (0.319) | Score rows alone / keep device out of participant data |

Mechanism of 1: `P_loss_planned` = POHM + PNBI + PECRH + PICRH − PFLOSS on 100% of rows (to 1e-3), so the "planned"
column holds two post-discharge quantities. Better confinement → hotter plasma → lower resistivity → lower POHM.
Residual log POHM vs residual log tau (design variables regressed out): r = −0.63 (6,014 rows). Log-linear
coefficient on log POHM −0.24; RMSE 0.384 → 0.252. PFLOSS alone adds nothing (0.399 → 0.399). If tau_th uses the
same P_L as denominator, POHM noise sits on both sides. Caveat: scaling-law practice uses full loss power incl.
ohmic; if the prediction point is "scaling-law regression" rather than design, accepted practice — a decision about
the prediction point, to be stated either way.

No flaw that hurts an honest model (plain LGBM fold 7 = COMPASS/TCV/TDEV/TFTR 0.90 is model choice).

Nothing found: format-only features 0.680 (baseline + format 0.459, worse); row position 0.444; lag-1 target
correlation 0.015; exact duplicates 0; nearest training row's label across devices 0.614; rows per device
0.299 vs 0.300; other measured columns (TORQ, COCTR, FUELRATE, IEML, MEFF): dropping them with POHM/PFLOSS/P_loss 0.440,
dropping only POHM/PFLOSS/P_loss 0.471 — no sign of leak.

Not checked: EPS 2026 proceedings (timeout); whether tau_th uses this P_L and subtracts dW/dt; meaning of IEML.

</details>

<details><summary>Second round 2026-12-12: Precedents</summary>

Register flags touching this dataset: `opposite_outcomes` on LEAK-10, PROV-13, SPLIT-14 and USE-5. All four are
the register's whole-rule pools (67/4, 11/1, 83/2, 28/4 keep/exclude); none pairs this dataset with a case of the
same facts decided the other way. Read behind each: no real pair (details below).

**Verdict per decision**

| Decision (date) | Rule(s) | Verdict | Closest precedents |
|---|---|---|---|
| JET and ASDEX Upgrade train in every split, never tested; 79.6% of rows never scored (issue 8 G, 2026-12-09) | SPLIT-1, SPLIT-4, SPLIT-36 | **departs; stated reason does not set it apart** | economic_well_being_prediction_challenge (Andrej, 2026-11-25), gusto_i_mi_mortality (Andrej, 2026-11-25), heart_disease |
| Metric origin `source` for RMSE on ln tau (issue 5, 2026-12-09) | MET-5 | **departs; reason not written down** | gusto_i_mi_mortality (Andrej, 2026-11-25: `context`), gallstone_disease, early_stage_diabetes (fallback), open_soil_spectral_library (tuning criterion kept) |
| 1 x 8 instead of 3 x 3 (issue 8 G) | SPLIT-33 | consistent | gusto_i 1 x 8, economic_well_being 1 x 9 (Andrej, 2026-11-25) |
| Four smallest machines pooled into one 39-row test group | SPLIT-14/SPLIT-17 floor by analogy | consistent | gusto_i, economic_well_being (2-3 groups per test fold) |
| `groups_largest_share_high` accepted (JET 44%) | check | consistent | heart_disease ("Cleveland is a real hospital ... not a catch-all value") |
| Whole tokamaks over campaign-year split, time basis unchanged (issue 6 A0) | SPLIT-3, SPLIT-4, SPLIT-32 | consistent | economic_well_being ("under a prediction point of today an older survey is as valid a test as a newer one", Andrej, 2026-11-25); SPLIT-32 `UnseenGroup`: "the time order inside the data is not weighed" |
| Released `TAUTH` ships, 523 AUG rows off WTH/PLTH (issue 1) | USE-5, PROV-13 | consistent (a fact worth recording) | diabetes_3, blood_tests_drink_prediction (approximate + note); set apart from corporate_credit_rating (retired) |
| `PLTH` replaced by `P_loss_planned` (issue 3) | LEAK-41, LEAK-7 | consistent | fremtpl2 / bemtpl97 (earned premium shipped annualised to the planned term) |
| `Q95` dropped (issue 7 B, 2026-12-01) | LEAK-10 | consistent | sdss_17 `redshift` (LEAK-10 Mechanisms row "Fitted from the same measurement that gives the label") |
| `PHASE`, `HYBRID` dropped as observed regime | LEAK-10 | consistent | LEAK-10 ("a column recorded after the outcome") |
| Row selection kept, Std5 count (5,919) not reproduced (issue 4) | PROV-13 | consistent | PROV-13 is about damaged releases; nothing damaged here, the gap is noted |
| Published IPB98(y,2)/ITPA20 not used as the reference rule | TP-4, TP-11 | consistent | TP-4 step 1 ("a rule not fitted on these data") |

**1. JET and ASDEX Upgrade never tested (departs, no distinguishing fact)**

Three grouped `L-PLACE.groups` definitions, all decided by the same curator or before, test every group at least
once:

* heart_disease: leave one hospital out, every hospital tested, the largest (Cleveland) included.
* gusto_i_mi_mortality (Andrej, 2026-11-25): "each of the 16 regions is held out once".
* economic_well_being_prediction_challenge (Andrej, 2026-11-25): the split "replaces leave one country out over
  the 16 countries surveyed in 2014-2016 (2026-11-24), which never tested 9 countries".

Here 2 of 13 machines, 4,785 of 6,014 rows (79.6%), are never scored. The stated reason ("every projection of a
planned machine is fitted with both in its data") is true of every group in every dataset: a deployed model trains
on all the data, so it does not set this case apart. The acceptance of `splits_rows_never_tested` also cites a score
("Held out, JET was scored near the training mean by LightGBM ... 1.03 to 1.12"), and SPLIT-4 says the size of a gap
never decides a split. The two other acceptances of `splits_rows_never_tested` rest on time order, not on a score:
home_credit_default_risk (Andrej, 2026-11-11: earlier applications of returning clients, 2.6% of rows) and
danish_ed_triage_30day_mortality (2026-12-01: the 2010 cohort as a department's older records).

The test dropped is the one nearest the use case. The time basis lists "extrapolation in size beyond JET to ITER" as
untested; held out with ASDEX Upgrade and JT-60U still in training, JET is an extrapolation in size (JET 2.9 m,
only JT-60U larger at 3.3 m) and the largest test of the database. On the 3 x 3 folds (record, 2026-12-09) the
least-squares scaling fit scored JET's folds at 0.24 to 0.31 RMSE of ln tau and LightGBM at 1.03 to 1.12: the
models can be told apart there, so the split is not unlearnable.

Draft issue (review file shape):

Test JET and ASDEX Upgrade once each, like every group of the other grouped datasets, or keep them always in training?

**Problem:**
* economic_well_being_prediction_challenge (2026-11-25) dropped a design because it "never tested 9 countries";
  gusto_i_mi_mortality and heart_disease test every group. Here 2 of 13 machines and 79.6% of the rows are never
  scored.
* The reason given, that every projection trains on both machines, holds for every group of every dataset (a
  deployed model trains on all the data), so it does not set this dataset apart.
* The acceptance text cites LightGBM's near-mean score on JET as a reason; the size of a score gap does not decide a
  split.
* JET held out (ASDEX Upgrade and JT-60U still training) is a test of extrapolation in size, the step the use case
  (ITER, SPARC) takes; the time basis lists it as untested.

| Option | Pro | Con |
|---|---|---|
| a. Keep G as an exception, with the fact that sets it apart written down: JET and ASDEX Upgrade are the two machines on which every published scaling's size dependence rests, and without either the test asks for a fit no projection makes; the score argument leaves the acceptance text | Keeps the decided split; the record says why it differs from economic/gusto | The fact has to be true and named in the papers; it still leaves the size extrapolation untested |
| b. Treat like economic_well_being and gusto_i: add JET and ASDEX Upgrade as two more test groups (1 x 10; JET's split trains on 55.9%, ASDEX Upgrade's on about 64.5%) | Every machine tested; the size step of the use case is scored; matches the precedents | Two splits train on a much smaller side; tree models score poorly on JET, which lowers their mean |
| c. Reopen economic_well_being to allow untested groups when they hold most rows | Brings the precedents to this case | No fact there calls for it |
| d. Amend: a group or block the deployed model always trains on may train in every split and never be tested, when holding it out asks for a model no deployment fits (home_credit, danish_ed, itpa are three such acceptances) | Makes the practice a rule | Broad; each acceptance so far rests on a different reason |

Recommendation: b. It tests the size step the use case is about and matches the three grouped precedents; the
two smaller training sides are a known cost of a large group, as JET's share is the data.

Footnotes: SPLIT-1, SPLIT-4, SPLIT-36; precedents economic_well_being_prediction_challenge, gusto_i_mi_mortality,
heart_disease.

**2. Metric origin `source` (departs, reason not written down)**

Hall et al. 2026 report R^2 as model quality in Table 1 ("model quality stays high (R^2 >= 0.96)") and an RMSE for
two class-wise scalings ("RMSE = 0.14", "RMSE = 0.15") side by side; no sentence names RMSE as the criterion. The
screening (2026-10-31) read it the same way ("none found as a ranked criterion ... so the fallback `rmse`").
gusto_i_mi_mortality (Andrej, 2026-11-25) declared `context` where the source scored several metrics side by side;
gallstone_disease and early_stage_diabetes declared the fallback. What could set it apart: the scalings are
ordinary least squares on ln tau, so squared error on the log is the criterion the fit minimises, as
open_soil_spectral_library kept the RMSE it tunes by. The definition's `original` does not say this. The scored
metric does not change under any option; only the label and its reason.

Draft issue:

Label the metric's origin `source` on the ground that OLS on ln tau minimises squared error, or `fallback` as for
gallstone_disease and gusto_i?

**Problem:**
* Hall et al. report R^2 (Table 1, "model quality") and an RMSE side by side; neither is named as the criterion.
* The screening called it fallback; gusto_i (2026-11-25) used `context` for side-by-side metrics.
* The definition's metric gives no reason for `source`.

| Option | Pro | Con |
|---|---|---|
| a. Keep `source`, and add the reason: the scalings are OLS fits on ln tau, whose criterion is squared error on the log (as open_soil_spectral_library's tuning criterion) | Follows a precedent; one line | The fit criterion is not a choice among metrics the paper argues |
| b. `fallback` rmse, listing R^2 and RMSE as reported (MET-5, gallstone_disease) | Matches MET-5's wording and the screening | Loses the link to the field's fitting practice |

Recommendation: a, with the reason written in the metric.

Footnotes: MET-5; precedents gusto_i_mi_mortality, gallstone_disease, open_soil_spectral_library.

**Notes on the consistent decisions**

* **Released `TAUTH` (USE-5).** Consistent with diabetes_3 and blood_tests_drink_prediction (an undocumented label
  ships with `fit="approximate"` and a note; the definition has both). The fact that sets it apart from
  corporate_credit_rating (17% of checkable labels wrong, retired) became stronger after issue 8 G: the 523
  departing rows are all ASDEX Upgrade, which is now never scored (two JT-60U rows are). The curation comment could
  say so; the CC line's reason ("we trust the source") alone is thinner than USE-5's "check how the source built its
  label". If option 1 b is taken, the 523 rows are scored again and this point reopens.
* **Time basis (SPLIT-32).** Consistent with economic_well_being's reading that an older held-out group is a valid
  test. SPLIT-32 asks the `UnseenGroup` line to say so "where the label still moves with time"; the record measured
  a within-machine drift of about -0.06 ln tau per decade (2026-12-01) and the time basis does not mention it. The
  rule's case (drug_induced_autoimmunity_prediction) is a label window, not a drift of the relation, so this is a
  reading, not a departure.
* **Planned loss power (LEAK-41).** LEAK-41 names this fix: a realised denominator replaced by its planned part
  ("an earned premium (ship it annualised to the planned term, or not at all)"; "A part known at the start ships as
  its own column"), and the definition reports the realised column's gain as LEAK-41 asks.
* **Third acceptance of "never-tested rows".** home_credit (2026-11-11), danish_ed (2026-12-01) and this dataset
  (2026-12-09) each accept `splits_rows_never_tested` for rows that train in every split. No rule covers it; the
  reasons differ (time order twice, anchor machines here). An amendment is option 1 d.
* **Drift.** Andrej's split decisions on grouped data (gusto_i, economic_well_being 2026-11-25; itpa 2026-12-09)
  agree on 1 x K and on pooling groups; they differ only on whether every group is tested (item 1).

</details>
