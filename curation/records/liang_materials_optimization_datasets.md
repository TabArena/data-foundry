---
unique_name: liang_materials_optimization_datasets
name: P3HT/CNT films (Liang et al. 2021 benchmark) / AgNP (silver nanoparticle synthesis) (Liang et al. 2021 benchmark) / AutoAM (autonomous additive manufacturing) (Liang et al. 2021 benchmark)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: No Time Dimension'
- 'Entities: Recur'
- Experimental Results
collections:
- https://arxiv.org/abs/2611.12491
original_source: Other
year: '2021'
domain: chemistry & material science
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/PV-Lab/Benchmarking/tree/main/datasets
- https://doi.org/10.1038/s41524-021-00656-9
- https://raw.githubusercontent.com/PV-Lab/Benchmarking/main/datasets/P3HT_dataset.csv
- https://raw.githubusercontent.com/PV-Lab/Benchmarking/main/datasets/AgNP_dataset.csv
- https://raw.githubusercontent.com/PV-Lab/Benchmarking/main/datasets/AutoAM_dataset.csv
- https://raw.githubusercontent.com/PV-Lab/Benchmarking/main/datasets/Perovskite_dataset.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: four small Bayesian-optimisation pools of measured materials experiments (P3HT/CNT conductivity, silver-nanoparticle spectral loss, AutoAM print score, perovskite instability), 94 to 178 distinct conditions with 3 to 5 numeric inputs each; real measurements, published to benchmark optimisation rather than prediction, and each would be its own dataset.
- Source: Liang, Gongora, Ren et al., "Benchmarking the performance of Bayesian optimization across multiple experimental materials science domains", npj Comput Mater 7:188 (2021), repository github.com/PV-Lab/Benchmarking (created 2020-10-07; README "VERSION 2.0 / Aug, 2021"; MIT in the GitHub metadata, BSD-2-Clause in the README, noted only, EV-4). The README credits the first publications: P3HT/CNT, Bash et al., Adv Funct Mater (2021), doi 10.1002/adfm.202102606; AgNP, Mekki-Berrada et al., npj Comput Mater 7 (2021), doi 10.1038/s41524-021-00520-w; perovskite, Sun et al., Matter 4(4):1305-1322 (2021); AutoAM, Deneault et al., MRS Bulletin (2021), doi 10.1557/s43577-021-00051-1. As published (the four CSVs read 2026-12-01): `P3HT_dataset.csv` 233 rows x 6 (five composition shares, `Conductivity (measured) (S/cm)`), 178 distinct compositions; `AgNP_dataset.csv` 3,295 rows x 6 (`QAgNO3(%)`, `Qpva(%)`, `Qtsc(%)`, `Qseed(%)`, `Qtot(uL/min)`, `loss`), 164 distinct conditions; `AutoAM_dataset.csv` 100 rows x 5 (prime delay, print speed, x and y offset correction, `Score`), 100 distinct; `Perovskite_dataset.csv` 139 rows x 4 (CsPbI, FAPbI, MAPbI shares, `Instability index`, 23,707 to 1,755,056), 94 distinct.
- Use case: a lab or an autonomous platform chooses the next composition or process setting to make from a surrogate model's prediction over untested conditions; fit approximate: the source scores how fast the optimiser reaches the best condition, not the prediction error; collection: designed or optimiser-chosen runs, `Samples: No Time Dimension` (the campaign order is not documented in the files), the target measured with the run, several rows per condition in three of the four sets (`Entities: Recur`); type Experimental Results.
- Split: leaf L-EXP.item (Grouped · `Timeless`, the condition) because EXP.meets is a new condition of the kinds the data holds and EXP.repeated is yes for P3HT, AgNP and perovskite (AutoAM has one row per condition: L-EXP.random); open: whether the use case is the campaign's next batch (EXP.meets "later samples", which needs the campaign order the files do not record).
- Siblings and duplicates: `crossed_barrel_toughness` (`TBD -> 2nd Tier`, priority 2: the repository's fifth set, the precedent here); the Olympus repository (github.com/the-matter-lab/olympus, formerly aspuru-guzik-group) carries `dataset_agnp`, `dataset_autoam`, `dataset_p3ht` and `dataset_perovskites`, copies of these four, while `olympus_experimental_datasets` covers ten other Olympus sets; no other record (grep PV-Lab, P3HT, AgNP, AutoAM, Mekki-Berrada, Deneault). External collections: Olympus; the BO benchmark of arXiv 2611.12491 (the Zotero item).
- Better data: none found (quick look: the Liang README and the Olympus repository; no larger release of these experiments).
- Papers and pages: Liang et al. 2021; the four first publications above; arXiv 2611.12491 (tabular foundation models as BO surrogates, top-5% recovery over 50 seeds).
- Metric: none found for a prediction: Liang et al. score the optimisation ("By defining acceleration and enhancement metrics for general materials optimization objectives", README abstract), arXiv 2611.12491 the top-5% recovery; so the fallback `rmse` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: four datasets in one record, each needs its own definition and a `Too Small` check at 94-178 conditions (TP-5, TP-8); replicate rows grouped or averaged by condition (SPLIT-24); the AgNP `loss` is a distance between a measured and a target absorbance spectrum, a derived objective to trace in Mekki-Berrada et al. (USE-5); the perovskite instability index spans two orders of magnitude (scale, MET-3); rows chosen by an optimiser cluster near the optimum (`Selection Bias`, approximate fit).
- Priority: gap 0 (chemistry & material science, regression and grouped not thin), use case 0 (the decision is the next experiment; prediction over the pool approximates it), source + (a paper and a repository naming each first publication), shape 0 (94-178 conditions, 3-5 numeric inputs), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 26: "Out-of-the-Box Tabular Foundation Models for Bayesian Optimization in Materials Discovery" (https://arxiv.org/abs/2611.12491).
- P3HT/CNT films (Liang et al. 2021 benchmark): electrical conductivity S/cm (maximize); regression; 178 candidates x 5 inputs; access: open; the paper's use: retrospective BO replay, top-5% metric, 50 seeds; related records: `crossed_barrel_toughness` (TBD -> 2nd Tier (crossed_barrel_toughness record says the repository's AgNP, P3HT, perovskite and AutoAM sets have no record)); remarks: Tiny (178 rows) experimental BO pool; inputs are process/composition variables only.
- AgNP (silver nanoparticle synthesis) (Liang et al. 2021 benchmark): spectral loss to target absorbance (minimize); regression; 164 candidates x 5 inputs; access: open; the paper's use: retrospective BO replay, top-5% metric, 50 seeds; related records: `crossed_barrel_toughness` (TBD -> 2nd Tier (crossed_barrel_toughness record says the repository's AgNP, P3HT, perovskite and AutoAM sets have no record)); remarks: Tiny (164 rows) experimental BO pool; inputs are process/composition variables only.
- AutoAM (autonomous additive manufacturing) (Liang et al. 2021 benchmark): print quality score (maximize); regression; 100 candidates x 4 inputs; access: open; the paper's use: retrospective BO replay, top-5% metric, 50 seeds; related records: `crossed_barrel_toughness` (TBD -> 2nd Tier (crossed_barrel_toughness record says the repository's AgNP, P3HT, perovskite and AutoAM sets have no record)); remarks: Tiny (100 rows) experimental BO pool; inputs are process/composition variables only.
- Perovskite stability (Liang benchmark) (Liang et al. 2021 benchmark): instability index (minimize); regression; 94 candidates x 3 inputs; access: open; the paper's use: retrospective BO replay, top-5% metric, 50 seeds; related records: `crossed_barrel_toughness` (TBD -> 2nd Tier (crossed_barrel_toughness record says the repository's AgNP, P3HT, perovskite and AutoAM sets have no record)); remarks: Tiny (94 rows) experimental BO pool; inputs are process/composition variables only.
