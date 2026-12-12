---
unique_name: p450_bm3_variant_activity
name: P450 BM3 mutant activity (RankReg / REAP)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Other
year: '2026'
collection_period: Unknown
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/zyan-y/REAP
- https://doi.org/10.1038/s41467-026-76264-2
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/xu_rank_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12): the input is a protein variant's amino-acid sequence, a modality where protein language models are the tool (the paper's RankReg is an ESM2 head), and the whole set is 1,388 observations; no table of features is published.
- Source: Xu et al., "Rank-guided learning accelerates automated enzyme engineering", Nature Communications 2026 (doi 10.1038/s41467-026-76264-2); data: the publisher's Supplementary Data File 3 (sequences) and Source Data for Figure 3, code github.com/zyan-y/REAP. As published: 1,388 triplicate-mean activity observations of 1,382 P450 BM3 variants (922 single-mutant, 466 multiple-mutant), target the measured fold change in activity.
- Why out: the README names the input "its protein sequence" and the model a frozen ESM2 representation with an MLP head. A mutation list could be coded as columns, but the set is a few hundred singles and 466 multiples of one enzyme, so there is no task a tabular benchmark could add (SEL-12; small, but no marker is claimed for it).
- Use case: an enzyme engineer picks which variants to build and assay next, using activity measured on single mutants to rank multiples; fit approximate (the paper's active-learning loop, here a one-off extrapolation test); collection: no time dimension, a designed variant library of one enzyme; type Experimental Results.
- Siblings and duplicates: no P450 BM3 or enzyme-activity record in curation/records/ (grep p450, bm3, enzyme); `cyp450_inhibition_aid1851` is a different task (small-molecule CYP inhibition). External collections: none found.
- Better data: not searched (the modality, not the size, is the issue).
- Papers and pages: Xu et al. 2026 (the paper that published the data); the benchmark task `xu_rank_2026` of the paper behind this run (https://arxiv.org/abs/2610.40700).
- Metric: Spearman correlation on multiple mutants trained on singles (Figure 3f), one of several panels; inputs the sequence only.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- P450 BM3 mutant activity (RankReg / REAP): Enzyme activity of variants from sequence; regression; 1,388 observations (922 single, 466 multiple mutants); access: open (publisher supplementary data); the paper's use: xu_rank_2026 (compute-comparison cohort only): train singles, test multiple mutants; Spearman; remarks: Not a table: the input is a biological sequence (or structure); a model needs a sequence encoder. Small.
