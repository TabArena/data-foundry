---
unique_name: motor_unit_finger_force_decoding
name: Motor-unit spike trains and finger forces (HD-iEMG)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Within Entity'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
collection_period: Unknown
domain: medical & healthcare
problem_type: Regression
original_data_state: Other
source_links:
- https://doi.org/10.6084/m9.figshare.31378327
- https://github.com/FarahBaracat/snn-fingerforce-decoding
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/baracat_spiking_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from public knowledge of this competition/dataset, NOT from inspecting the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 1: 10 ms spike-count bins of 51 to 196 motor units against continuous finger force; a numeric table and decoding, not forecasting (SEL-10 does not apply), no comparison to linear or GBDT decoders cited.
- Split: leaf L-PLACE.groups (experimental results, order only within a recording; group by subject, direction, finger sequence, repetition); open: only two subjects.
- Source: Baracat et al., Nature Communications 2026 (doi 10.1038/s41467-026-74243-1; the code https://github.com/FarahBaracat/snn-fingerforce-decoding); deposit Figshare 10.6084/m9.figshare.31378327 (the page returned 403; facts from the task README of arXiv 2610.40700). As published: high-density intramuscular and surface EMG decomposed into motor-unit spike trains, finger force at 10,240 Hz; the benchmark's build bins the spikes to 10 ms and gives 100,000 steps per repetition (2 subjects x 2 directions x 5 finger sequences x 5 segments x 1,000 steps), train on repetition 1 and test on repetition 2; the raw HD-iEMG is on request only.
- Siblings and duplicates: none in `curation/records/` or the draft PR records (grep emg, motor unit, finger force); `electric_motor_temperature_prediction` is an unrelated sensor stream.
- Better data: none sought (a decoding task on streams).
- Metric: per-channel RMSE in percent of maximum voluntary contraction (task README; the paper's Methods 4.5 "explicitly designates RMSE as the primary metric"), with MAE and R2; not needed for the verdict.
- Fast reject refuted: a fast reject was proposed under `Time-series (Regression)`, `Wrong Domain / Source Modality`, SEL-12, a likely No and refuted by the reject check, because: The reject rested on the reading 'a signal-decoding task'; binned spike counts of 51 to 196 motor units against a continuous force are a numeric table, decoding not forecasting (SEL-10 does not apply), and no comparison against linear or GBDT decoders is cited (https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/baracat_spiking_2026).
- Risks for /add-dataset: whether the 10 ms binning is the benchmark's own build and the raw spike times are open (Figshare returned 403); within-recording dependence; lag features and the force channel; linear or GBDT baselines; `Too Small` (TP-5) if only a handful of independent repetitions per unit.
- Priority: gap 0, use case + (neuroprosthetic decoding), source 0, shape - (two subjects, streams), risk - (dependence, SEL-12).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Motor-unit spike trains and finger forces (HD-iEMG): Five-channel finger force from decomposed motor-unit spike trains in 10 ms bins; regression; 2 subjects, 100,000 steps per repetition; access: open (raw HD-iEMG on request only); the paper's use: baracat_spiking_2026: train on repetition 1, test on repetition 2; mean per-channel RMSE; DL 1.95 vs 5.59; remarks: Time series from 2 subjects, not a table.
