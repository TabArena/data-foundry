---
unique_name: meltpoolnet_metal_am_melt_pool
name: MeltpoolNet (Akbari et al., Additive Manufacturing 2022)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.33195
original_source: Github
year: '2022'
domain: industry & manufacturing
problem_type: Regression
source_links:
- https://doi.org/10.1016/j.addma.2022.102817
- https://github.com/BaratiLab/MeltpoolNet
- https://github.com/BaratiLab/MeltpoolNet/tree/main/Data
- https://arxiv.org/abs/2201.11662
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 3: melt-pool depth, width and length (and the melt-pool mode) of metal additive-manufacturing tracks from laser or electron-beam power, speed, spot size, layer thickness and the alloy, compiled from about 80 papers; real measurements and a real process-planning decision, with ratio columns built from the targets to drop.
- Source: Akbari, Ogoke, Kao, Meidani, Yeh, Lee and Barati Farimani, "MeltpoolNet: Melt pool characteristic prediction in Metal Additive Manufacturing using machine learning", Additive Manufacturing 55:102817, 2022 (doi 10.1016/j.addma.2022.102817; arXiv 2201.11662, 2022-01-26); data on GitHub BaratiLab/MeltpoolNet, `Data/` (no licence shown). The paper (arXiv text): data "collected from more than 80 MAM articles"; "Primarily, data was extracted from the figures and tables of these papers" (digitised); no simulated rows mentioned, so the extraction note "some simulated rows" is not borne out. As published (preview of both CSVs, 2026-12-01): `meltpoolnet_regression.csv` 1,796 rows x 54 columns: process (`Process` PBF 1,688 / DED 108, `Sub-process` SLM, EBM, LENS, EBAM), `Power`, `Velocity`, `powder flowrate`, `layer thickness`, `beam D`, `Hatch spacing`, energy densities, absorptivity, thermophysical properties of the alloy (`density`, `Cp`, `k`, `melting T`), 19 composition columns (wt%), powder size D10/D50/D90 (mostly empty), targets `depth of meltpool`, `width of melt pool`, `length of melt pool`, and `paper ID` (76 values) with the paper link; 25 alloys (SS316L 639 rows, Ti-6Al-4V 458, IN718 147). `meltpoolnet_classification.csv` 1,249 rows x 50 columns with `meltpool shape` (desirable, keyhole, LOF, balling; also in 786 regression rows).
- Use case: a process engineer picks laser power, scan speed and spot size for an alloy and machine before a build, predicting the melt-pool depth (fusion with the layer below without keyholing); the paper: "MeltpoolNet will enable the optimization of processing parameters for a desired melt pool". Fit direct for the depth regression. Collection: designed parameter sweeps of each paper, digitised once (`Samples: No Time Dimension`); many rows per paper and per alloy (`Entities: Recur`). Type Experimental Results (a closed literature compilation, one deposit).
- Split: leaf L-PLACE.groups (Grouped · `UnseenGroup`, the source paper as the laboratory and machine) because [EXP.meets] is another laboratory or machine and [PLACE.several] yes (76 paper ids); open: whether the use case meets a new alloy instead ([EXP.kind-key], `Material`, 25 alloys, then L-EXP.kind), and which of the three geometry targets ships (depth has the most rows, about 1,400 by the paper's Table 1).
- Siblings and duplicates: no melt-pool record (grep: melt pool, additive manufactur, laser powder); `liang_materials_optimization_datasets` holds AutoAM (100 print-quality runs), another task. External collections: a gated Hugging Face copy, AI4Manufacturing/AM13_MeltpoolNet (re-upload, licence unspecified); MatRecall (arXiv 2611.33195) uses it.
- Better data: none found (quick look: web search for compiled melt-pool datasets; NIST beam-on-plate IN625, CMU Ti-6Al-4V width variability and Southampton 316L single tracks are each one alloy and smaller).
- Papers and pages: the MeltpoolNet paper (arXiv text read for the data and evaluation sections); MatRecall (arXiv 2611.33195), which samples at most 48 cases per task in an online stream and scores each task against a specialised model.
- Metric: the paper reports R2 and MAE for regression and accuracy and ROC AUC for classification over shuffled 5-fold cross-validation; one of several, so the fallback `rmse` (MET-1, MET-5); inputs none.
- Risks for /add-dataset: `d/l`, `d/w`, `l/w` are ratios of the targets, and `E (J/mm)`, `absorption coefficient` are formulas of the inputs: drop the first (LEAK-10), keep or rebuild the second as documented (PROV-11); the mode label may follow the paper's criteria on the dimensions (`comment` holds rules like "d<w/2 keyhole"), a SEL-5 question for the classification table; `#DIV/0!` strings, numeric columns stored as text, empty `Unnamed` columns (CLEAN); digitised values carry plot-reading error; rows of one paper share a machine and settings (group, SPLIT-24).
- Priority: gap 0 (industry and regression not thin), use case + (the paper names process-parameter optimisation, direct), source + (journal paper and GitHub data), shape + (1,796 rows, about 40 usable features, a group structure), risk - (target-derived columns and a possibly rule-derived mode label).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 52: "[2611.33195] Verified experience improves materials prediction with large language models" (https://arxiv.org/abs/2611.33195).
- MeltpoolNet (Akbari et al., Additive Manufacturing 2022): melt-pool depth, length, width (regression) and shape class (classification) from laser powder-bed process parameters and material; access: open (GitHub link from memory, not checked); the paper's use: paper samples at most 48 cases per task in a sequential online-adaptation stream (942 cases over 22 tasks); scored against a specialized model; MatRecall beat specialized models on 11 of 22 tasks (per-task numbers in Supp. Tables, not read); remarks: Literature-compiled experimental + some simulated rows (the original mixes sources); four targets from one table.
