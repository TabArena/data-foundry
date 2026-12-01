---
unique_name: cascade_gcamp8_spike_inference
name: CASCADE GCaMP8 ground truth
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Wrong Domain / Source Modality
- Time-series (Regression)
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Time: Within Entity'
- 'Entities: Recur'
collections:
- https://arxiv.org/abs/2610.40700
original_source: Github
year: '2026'
domain: biology & life sciences
problem_type: Regression
original_data_state: Other
source_links:
- https://github.com/HelmchenLabSoftware/Cascade
- https://github.com/cnellington/automatic-baselines/tree/main/src/autobl/datasets/rupprecht_spike_2026
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`Wrong Domain / Source Modality`, SEL-12; `Time-series (Regression)`): spike rates of 117 neurons inferred frame by frame from their calcium fluorescence traces (about 2.5 million frames); a signal deconvolution whose input is the trace itself, solved by CASCADE's deep networks on 64-frame windows and by model-based deconvolution (OASIS, MLSpike), not a table of attributes.
- Source: Rupprecht et al., "Spike inference from calcium imaging data acquired with GCaMP8 indicators", Nature Methods 2026 (doi 10.1038/s41592-026-03183-x); ground truth (simultaneous imaging and juxtacellular recording) in the CASCADE repository (github.com/HelmchenLabSoftware/Cascade, Ground_truth DS30-DS32: 36 GCaMP8f, 42 GCaMP8m and 39 GCaMP8s neurons); CASCADE itself: Rupprecht et al., Nature Neuroscience 2021.
- As built by automatic-baselines (rupprecht_spike_2026): leave-one-neuron-out, 117 folds; Pearson correlation per neuron, CASCADE 0.844.
- Siblings and duplicates: none in `curation/records/`.
- Better data: not searched (out of scope by modality).
- Papers and pages: Rupprecht et al. 2021 and 2026; arXiv 2610.40700.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 5: "Automatic Construction of Strong Simple Baselines" (https://arxiv.org/abs/2610.40700).
- CASCADE GCaMP8 ground truth: Spike rate per frame from calcium fluorescence traces; regression; 117 neurons; access: open; the paper's use: rupprecht_spike_2026: leave-one-neuron-out; Pearson; DL 0.844; remarks: Time series, not a table.
