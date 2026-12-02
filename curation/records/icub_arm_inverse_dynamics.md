---
unique_name: icub_arm_inverse_dynamics
name: iCubDyn 2.0 (iCub arm inverse dynamics, F/T sensor)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Over Time'
- 'Time: Inferred'
collections:
- ScoringBench (multivariate)
original_source: Other
year: '2017'
collection_period: Unknown
problem_type: Regression
original_data_state: One Table
source_links:
- https://zenodo.org/records/344894
- https://doi.org/10.1109/ICRA.2016.7487177
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/multi_output_sim/dataset_icub_dyn_2
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 2: real measurements (an F/T sensor on the iCub arm) predicted from the joint state, a regression rather than a control policy, but the rows are two repeated circle trajectories of one arm. `sarcos`, the same task on another robot, was rejected with `Robotics (RL)`; that marker is for data whose target is a control action, which a measured wrench is not, so the precedent is open to question rather than followed here.
- Source: Camoriano, Traversaro, Rosasco, Metta and Nori, "Incremental Semiparametric Inverse Dynamics Learning", ICRA 2016 (https://doi.org/10.1109/ICRA.2016.7487177, https://arxiv.org/abs/1601.04549); data on Zenodo 344894 (2017-03-01, CC BY 4.0). As published: one .mat with Xtr, Ytr, Xte, Yte; 2 x 10,000 rows x 12 inputs (positions, velocities, accelerations of 3 shoulder joints and the elbow) and 6 targets (forces Fx, Fy, Fz in N, torques Tx, Ty, Tz in N m "measured by the six-axis F/T sensor in-built in the upper arm"). Zenodo: "collected at 10Hz at as the end-effector tracks circumferences with 10cm radius on the transverse (XY) and sagittal (XZ) planes ... approximately 17 minutes of continuous operation" per set.
- Use case: the robot's controller predicts the upper-arm wrench from the joint state (inverse dynamics, for compliant control or contact detection); fit direct (the prediction feeds a control loop, but the target is a measured quantity, not an action); collection Samples: Over Time, Time: Inferred (row order of a continuous 10 Hz recording, no timestamps), the target read at the same moment as the features; type Experimental Results.
- Split: leaf L-ORDER.windows (Experimental results -> later samples one after another -> Order and windows step), as the paper streams the test set; open: whether the stored row order is the recording order, and whether the use case is a new trajectory plane (the paper trains on XY and tests on XZ, which is the Place step with only two groups).
- Siblings and duplicates: no record carries Zenodo 344894, the DOI or iCub; `sarcos` (SARCOS arm inverse dynamics, `No`, `Wrong Domain / Source Modality` + `Robotics (RL)`, Lennart) is the same task on another robot; `puma32h` / `pumadyn32nh` / `kin8nm` (simulated arm dynamics, `No`). Not part of any other study in this collection. External collections: ScoringBench (multivariate).
- Better data: possible: KUKA KR300 robot identification benchmark (TU Kaiserslautern, 2022, real industrial robot, prepared for forward and inverse dynamics, raw data at 4 ms, https://doi.org/10.26204/DATA/5); size and licence not checked; and "A New Data Source for Inverse Dynamics Learning" (https://arxiv.org/abs/1710.02513), not checked.
- Papers and pages: the ICRA 2016 paper above; Zenodo readme.txt.
- Metric: the paper reports the average RMSE of the predicted force and torque components over a sliding window, across 10 sequential test parts of 1,000 samples of the XZ set (arXiv 1601.04549, experiments section); one reported figure of an online-learning study, not a leaderboard (MET-1, MET-5); inputs: the sample order.
- Risks for /add-dataset: velocities and accelerations come from an adaptive-window polynomial fit (Zenodo readme, Preprocessing), which may use later samples (a centred window), so check causality (LEAK rules on features read later); neighbouring 10 Hz rows of a periodic circle are near copies, so a random split is meaningless; the benchmark ships one target per dataset (as on `nantucket_sound_sea_duck_aerial_survey_counts`), so a single wrench component or a choice is needed; the `sarcos` precedent decides first.
- Priority: gap - (regression, no thin domain), use case + (direct for a controller), source + (paper and author deposit), shape - (two repeated trajectories of one arm), risk - (`sarcos` precedent).

Candidate from the `multitarget_datasets` collection (folder `dataset_icub_dyn_2`, family `multi_output_sim`, source `zenodo:344894`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 20000 rows, 12 features, 6 targets (Fx, Fy, Fz, Tx, Ty, Tz); licence: CC BY 4.0.
