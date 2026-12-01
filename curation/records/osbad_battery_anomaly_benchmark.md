---
unique_name: osbad_battery_anomaly_benchmark
name: 'OSBAD: Open-Source Benchmark of Anomaly Detection (battery cell failure classification)'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Time: Within Entity'
- 'Entities: Recur'
original_source: Github
year: '2025'
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/meichinpang/osbad
- https://osbad.readthedocs.io/en/latest/
- https://arxiv.org/abs/2511.01745
- https://pypi.org/project/osbad/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: per-cycle anomaly labels the authors set by hand on 46 Severson cells (about 845 cycles each) and 10 solid-state cells, released in a DuckDB file; a cycle-level classification once features are computed per cycle, but the source benchmarks unsupervised detectors and anomalies are rare.
- Source: Pang, Adhikari, Kasahara, Haba, Ohno, "An Open-Access Benchmark of Statistical and Machine-Learning Anomaly Detection Methods for Battery Applications", arXiv 2511.01745 (3 Nov 2025); code GitHub meichinpang/osbad (Apache-2.0), PyPI `osbad`, docs osbad.readthedocs.io. As published (Appendix A, Table A1): Severson (MIT/Stanford, LFP/graphite) 46 of 124 cells, about 845 cycles per cell, discharge data, 23 cells train and 23 test; Tohoku (NMC523, In/InLi, solid electrolyte) 10 cells, cells 1, 2, 5, 6 train and 7-10 test; "we manually labeled each cycle across all 46 cells as either an inlier (label 0) or an outlier (label 1)"; "the benchmarking datasets with labeled outliers are stored in a DuckDB database in the GitHub repository" (Data availability). The cells were first published by Severson et al., Nature Energy 2019; the labels are new.
- Use case: a battery test lab flags anomalous cycles (faults, safety events, measurement gaps) in cycling data before it is used for degradation analysis; the paper argues recall matters most "for battery safety"; fit approximate (labels mix physical faults and measurement gaps; no actor named); collection `Samples: No Time Dimension` (designed cycling), `Time: Within Entity` (cycle number), `Entities: Recur` (hundreds of cycles per cell); type `Experimental Results`.
- Split: leaf [L-EXP.item] because [EXP.meets] cycles of a new cell and [EXP.repeated] many cycles per cell, as the source's cell-wise train and test split; open: whether the Tohoku cells (another chemistry) are a second dataset or a transfer test ([L-EXP.kind]).
- Siblings and duplicates: `batterylife_battery_life_prediction` (holds the same MATR/Severson cells for cycle life, another target: PROV-7); no other battery record. External collections: none.
- Better data: none found (quick look for labelled battery-cycle anomaly sets; CH-BatteryGen is generated).
- Papers and pages: the OSBAD paper; Severson et al. 2019.
- Metric: none deliberate: accuracy, precision, recall, F1 and MCC side by side (Section 5.3), recall and MCC emphasised, no threshold fixed for a scored detector (MET-5, MET-6), so the fallback (`log_loss` or average precision for rare positives, MET-11).
- Risks for /add-dataset: the original task is unsupervised detection (SEL-3, SEL-8): framing it as supervised classification on the authors' labels is our reading; labels by the authors without a written definition (a few hundred positives at about 0.6%, by the paper's imbalance example); the features (log dQ, log dV, dV/dQ ratios per cycle) are computed against each cell's reference cycles, so they must be rebuilt per split without the test cell's labels; per-cycle curves are a time series (SEL-12 weighed).
- Priority: gap 0, use case 0 (no actor named), source + (paper, repository with the labels), shape + (about 39,000 labelled cycles of 46 cells, grouped), risk - (an unsupervised original task, authors' labels, features to rebuild).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- OSBAD: Open-Source Benchmark of Anomaly Detection (battery cell failure classification): note group: 'Failure classification - battery cell failure classification'; anomaly detection on battery cycling data (repo has a 'severson' folder, suggesting the Severson et al. 2019 cycling data); access: open (code Apache-2.0; underlying data licences not stated); the paper's use: listed in the curator's note (no paper use); remarks: A benchmark codebase; the battery data it uses were not identified on the landing page. Time series per cell; tabular only after feature extraction.
