---
unique_name: batterylife_battery_life_prediction
name: 'BatteryLife (KDD 2025): 16+ integrated battery cycling datasets'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Time: Within Entity'
- 'Target: Varying Delay'
- 'Entities: Recur'
original_source: Github
year: '2025'
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/Ruifeng-Tan/BatteryLife
- https://huggingface.co/datasets/Hongwxx/BatteryLife_processed
- https://zenodo.org/records/19688272
- https://doi.org/10.1145/3711896.3737372
- https://arxiv.org/abs/2502.18807
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 990 cells of 16 cycling datasets with a measured cycle life, a real early-life prediction task, but the release is per-cycle time series (about 30 GB) and a table needs early-cycle features we would extract ourselves.
- Source: Tan, Hong, Tang, Lu, Ma, Zheng, Li, Huang, Zhang, "BatteryLife: A Comprehensive Dataset and Benchmark for Battery Life Prediction", KDD 2025 (doi 10.1145/3711896.3737372; arXiv 2502.18807, Feb 2025); code MIT on GitHub Ruifeng-Tan/BatteryLife, processed data on Hugging Face Hongwxx/BatteryLife_processed and Zenodo 19688272 (CC BY 4.0, published 2026-04-22: one zip per source, MATR 4.9 GB, ISU_ILCC 10 GB, Stanford_2 6.5 GB, and `Life labels.zip`). As published: 990 batteries (Li-ion 837, Zn-ion 95, Na-ion 31, CALB 27; Table 2), 13 earlier public sets (CALCE, MATR = Severson et al. 2019, HUST, RWTH, ISU_ILCC, XJTU, Tongji, Stanford, HNEI, SNL, MICH, MICH_EXP, UL_PUR) and 3 new ones (Zn-ion, Na-ion, CALB "Industrial test"), later SDU, Farasis, Stanford_2; each cycle is current, voltage and capacity resampled to 150 points per charge and per discharge (Sections 2.1, 4.1). Most of the data are first published elsewhere; this is the compilation that defines the task (PROV-4: the earlier sets, e.g. Severson 2019, are its parts, none has a record).
- Use case: a cell maker or battery lab decides early (after up to 100 cycles) which cells, chemistries or charging protocols to keep testing, instead of cycling each to end of life (Section 2.2: life is "the cycle number at which the SOH becomes no larger than 80%", 90% for CALB); fit approximate (the paper names no actor); collection `Samples: No Time Dimension` (designed cycling runs), `Time: Within Entity` (cycle order within a cell), `Target: Varying Delay` (end of life reached after the input window, at a different cycle per cell), `Entities: Recur` (many cycles per cell in the release; one labelled unit per cell); type `Experimental Results`.
- Split: leaf [L-EXP.kind] because [EXP.meets] a cell under an aging condition (protocol, temperature, chemistry) the data does not contain, which the paper tests as "unseen" aging conditions (Section 4.5), and [EXP.kind-key] the condition is in the metadata; open: whether the use case is new cells under known conditions ([L-EXP.random], the paper's random 6:2:2 split, Section 4.1) or another lab ([PLACE.several], 16 source datasets as groups, [L-PLACE.groups]).
- Siblings and duplicates: no battery-life record in curation/records/ (grep battery, Severson, cycle life, MATR); in this run `osbad_battery_anomaly_benchmark` (Severson cells, per-cycle anomaly labels, another task) and `ch_batterygen_ev_battery_faults` (generated, proposed `No`). External collections: BatteryML (Microsoft, 2023) packages several of the same sources.
- Better data: none found; BatteryLife is the largest public compilation for the task (2.5 times the previous largest, abstract), against BatteryML and the single sets it merges (Severson 2019, 124 cells; Attia 2020).
- Papers and pages: the KDD 2025 paper (18 methods benchmarked, CyclePatch proposed); Severson et al., Nature Energy 2019 (the MATR cells and the classic early-cycle feature model).
- Metric: MAPE on cycle life, Section 4.2: "MAPE is widely adopted as the main evaluation metric for BLP"; 15%-accuracy (share of predictions within 15% relative error) is the secondary, engineering metric; deliberate (MET-5); inputs none (MET-1, MET-6: the 15% threshold is fixed by the source but secondary).
- Risks for /add-dataset: the modality (SEL-12): the input is a time series per cell, and the paper's best methods are sequence models; a table needs features from the first cycles (Severson-style capacity-curve differences), a choice of ours that must be argued as the field's practice; the per-source formats, temperatures and EOL thresholds (CALB at 90%) differ; the window S (up to 100 cycles) and cells that never reach 80% (censoring) need a decision; heavy download (about 30 GB); source licences differ per dataset.
- Priority: gap 0 (regression and the materials domain not thin), use case 0 (no actor named), source + (KDD paper and documented repositories), shape + (990 cells, groups by source and condition), risk - (time-series input needing our own feature extraction).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 9: "" ().
- BatteryLife (KDD 2025): 16+ integrated battery cycling datasets: note group: 'Fidelity transfer - early lifetime prediction (bias-limited: early data -> full lifetime)'; cycle life from early cycles; regression; 990 batteries in the first release (Zn-ion, Na-ion, CALB, CALCE, MATR, HUST, RWTH, ISU_ILCC, XJTU, Tongji, Stanford, HNEI, SNL, MICH, MICH_EXP, UL_PUR; later SDU, Farasis, Stanford_2); access: open (MIT; source datasets keep their own licences); the paper's use: listed in the curator's note (no paper use); remarks: Cycling time series per cell; a table needs early-cycle features. Unit = battery (about 1k), grouped by source dataset. No battery record in the repo.
