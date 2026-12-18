---
unique_name: edm_electrical_discharge_machining
name: Electrical discharge machining operator control (Mulan edm, OpenML copy)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: Unknown'
- Tiny Data
original_source: Other
year: '1997'
collection_period: Unknown
domain: industry & manufacturing
source_links:
- https://www.openml.org/d/41552
- http://mulan.sourceforge.net/datasets-mtr.html
- https://doi.org/10.1007/s10994-016-5546-z
- https://www.openml.org/d/41477
- https://doi.org/10.1023/A:1007365207130
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-18):** `TBD -> 2nd Tier`, priority 1: Karalic and Bratko's electrical discharge machining data (1997), 154 rows of 16 process readings and the operator's two control moves (each -1, 0 or +1); a behavioural-cloning task from one machine, tiny and dated, with two targets where the format ships one and three-valued targets better read as classes.
- Source: A. Karalic and I. Bratko, "First Order Regression", Machine Learning 26:147-176 (1997), doi 10.1023/A:1007365207130 (Mulan's reference [2]); OpenML 41552 (start link; also 41477, same text): "a two-target regression problem. The task is to shorten the machining time by reproducing the behaviour of a human operator that controls the values of two variables. Each of the target variables takes 3 distinct numeric values ( -1,0,1 ) and there are 16 continuous input variables." As published there: 154 rows x 16 features + 2 targets (`DFlow`, `DGap`). The paper's EDM section was not read (full text not reachable), so how and when the rows were recorded is open.
- Use case: a machine controller, at each moment of an EDM run, chooses to lower, keep or raise the dielectric flow and the gap as a skilled operator would; fit direct for the control decision the source names, but it is process control (the `Wrong Domain / Source Modality` concern of SEL-12, a reading, not the source's words). Collection: process states and the operator's moves, probably consecutive states of machining runs (then `Time: Within Entity` and the order step), unknown from the pages read (`Samples: Unknown`); type Experimental Results (one machine's runs, a closed set).
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] a new process state of the kinds the data contains and [EXP.repeated] unknown; open: whether rows are consecutive states of a few runs (then runs are the group, [L-EXP.item], or the order step), which the paper would settle.
- Siblings and duplicates: no other record of EDM, Karalic or OpenML 41477/41552 (grep discharge.machin, karalic, 41477, 41552). Not in the ScoringBench multivariate set (no `dataset_mulan_edm` folder at 6293f47). Mulan siblings as in `concrete_slump_test`.
- Better data: none found (data scout, 2026-12-18): Zenodo, Mendeley and recent EDM papers (JMMP, Materials, Measurement 2025) are designed experiments of 27-100 runs predicting material removal rate or roughness, another task, mostly without data files.
- Papers and pages: Karalic and Bratko 1997 (abstract and reference list only); Spyromitros-Xioufis et al., Machine Learning 104 (2016), doi 10.1007/s10994-016-5546-z.
- Metric: none found from the source (the 1997 paper not read; Mulan scores aRRMSE across its sets, a habit, MET-5); the targets take three ordered values, so a classification metric per target (log loss) or the fallback `rmse`; inputs none.
- Risks for /add-dataset: 154 rows (`Tiny Data`, TP-5); `Outdated` (1997, one machine); two targets where the format ships one (precedent `concrete_slump_test`, `nantucket_sound_sea_duck_aerial_survey_counts`); the -1/0/1 targets make it an ordinal or multiclass task rather than regression (problem type left empty); rows possibly consecutive states of a few runs (LEAK-19, SPLIT-32); process control may be out of scope (SEL-12).
- Priority: gap 0 (a three-class reading would touch thin Multiclass Classification, but the source frames it as regression), use case 0 (named by the source, but control), source + (a journal paper), shape - (154 rows), risk - (tiny, multi-target, control).
