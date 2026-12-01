---
unique_name: macaque_cerebellar_cell_types
name: Lisberger macaque cerebellar units (HIPPIE benchmark)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
tags:
- AI-Filled (Verify)
- Tiny Data
- Experimental Results
- 'Samples: Unknown'
- 'Target: Unknown'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
collection_period: Unknown
domain: biology & life sciences
problem_type: Multiclass Classification
original_data_state: Other
source_links:
- https://github.com/JesusGF1/hippie_benchmarking_release
- https://github.com/braingeneers/HIPPIE
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/gonzalezferrer_hippie_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> 2nd Tier`, priority 2: 668 expert-labelled macaque cerebellar neurons (five cell types) described by three fixed-length vectors (a 90-sample mean waveform, a 200-bin inter-spike-interval histogram, a 201-bin autocorrelogram); a real multiclass neuroscience task and a thin problem type, but small, vector-valued and with a label the experts read off the same kind of signal.
- Source: HIPPIE release (Gonzalez-Ferrer et al., "HIPPIE: a generative model for electrophysiological analysis across species, technologies, and modalities", Nature Communications 2026, doi 10.1038/s41467-026-76939-w; code https://github.com/braingeneers/HIPPIE, BSD-3-Clause; processed data https://github.com/JesusGF1/hippie_benchmarking_release, read 2026-12-01). The recordings are the macaque floccular-complex units of the C4 database (`C4_database_lisberger.h5`, listed in the release's `datasets/README.md` as Beau et al., "Nature 2024"; the venue and year need checking), single tungsten electrodes and 16-channel probes at 40 kHz. As published (`datasets/lisberger_labeled_cell_type/`): 1,152 units, of which 668 expert-labelled (GoC 188, MFB 86, MLI 36, PkC_cs 147, PkC_ss 211) and 484 `unlabeled`; five row-aligned CSVs (`waveforms` 1152 x 90, `isi_dist` 1152 x 200, `acg` 1152 x 201, `labels`, `metadata` with only `neuron_id` and the label).
- Use case: an electrophysiologist assigns a recorded unit to a cell type after spike sorting, to interpret which circuit element fired; fit direct for the label read from the waveform and firing statistics, approximate as a benchmark (the paper's own aim is transfer across species and recording technology). Collection: the units come from sessions of a few animals over an unstated period, with no date or session id in the release (`Samples: Unknown`); the cell-type label is an expert call, not further described on the pages read (`Target: Unknown`); where time lives: none (the vectors are summaries of a unit's whole spike train); type `Experimental Results` (a closed set of recorded units).
- Split: leaf [L-EXP.random] (Random · `Timeless`) because [EXP.meets] is a new unit of the kinds contained, [EXP.repeated] has one row per unit; open: whether the use case is another animal, lab or recording technology (the place step: the release ships no session or animal id, only `neuron_id`), and 83 units with duplicated waveforms (the paper's PhysMAP comparison drops them: 585 units).
- Siblings and duplicates: no neuroscience unit record in `curation/records/` or the draft PR records (grep hippie, cerebellar, purkinje, neuron); the HIPPIE release carries ten more electrophysiology datasets (mouse A1 285 units, mouse S1 224, mouse cerebellar `hausser_cell_type` 113 labelled, `hull_cell_type` 103, `dandi_000473` 9,213 excitatory-or-inhibitory units, brain-region tasks with 61,781 and 62,993 units) that are not records. External collections: none known.
- Better data: a larger set for the same kind of task is in the same release (`dandi_000473_cell_type`, 9,213 mouse prefrontal units, excitatory against inhibitory, and the brain-region sets from Allen and IBL); a binary or region task, a different label, so a lead for the curator rather than a same-task hit; the C4 database (parent) holds the 1,152 units.
- Papers and pages: the HIPPIE paper, the release's `datasets/README.md`, the task README `gonzalezferrer_hippie_2026` of arXiv 2610.40700 (stratified 5-fold on the 668 labelled units, balanced accuracy; a deep model 0.678 against 0.2).
- Metric: balanced accuracy over the five classes (task README: "Primary metric: balanced accuracy"), from the HIPPIE paper's Figure 4E comparison with a KNN probe on the learned representations; deliberate for a small imbalanced multiclass set (MLI 36 against PkC_ss 211, MET-5); inputs: none.
- Risks for /add-dataset: `Tiny Data` (668 rows, MLI 36 per 5 folds is about 7 in a test fold, TP-5); 491 numeric columns from three vector blocks, a SEL-13 and SEL-12 question (vectorised signal summaries are tolerated where tabular models are competitive, to measure); the label is an expert call from electrophysiological features, possibly circular with the vectors (SEL-7, to read in the C4 paper); duplicated waveforms; `neuron_id` predicts the label (the task build drops it); no session or animal id to group on (SPLIT-35 if the use case is another animal).
- Priority: gap +, use case +, source -, shape - (668 rows, vectors), known risk - (label from the signal, tiny classes).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- Lisberger macaque cerebellar units (HIPPIE benchmark): Cell type (GoC, MFB, MLI, PkC_cs, PkC_ss) from three per-unit vectors (waveform, ISI distribution, autocorrelogram); multiclass; 668 units; access: open; the paper's use: gonzalezferrer_hippie_2026: stratified 5-fold CV; balanced accuracy; DL 0.678 vs 0.2. The paper reports ten further electrophysiology datasets with the same protocol; remarks: Fixed-length feature vectors, so closer to a table than most of this suite; small n (668); 83 duplicated waveforms noted.
