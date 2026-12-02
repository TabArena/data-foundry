---
unique_name: zeus_gpu_power_trace
name: 'Zeus GPU power trace: DNN training time per epoch and average GPU power vs batch size and power limit (4 GPUs)'
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
collections:
- ScoringBench (multivariate)
domain: technology & internet
problem_type: Regression
source_links:
- https://github.com/ml-energy/zeus/blob/v0.4.0/LICENSE
- https://github.com/ml-energy/zeus/tree/v0.4.0/trace
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_zeus_gpu_power_trace
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `No` (`AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16 (with SEL-8 and SEL-3)): a full measured grid of batch size x power limit for six (model, dataset) pairs on four GPUs, stored to drive a trace-driven simulator; the real ground is a designed exhaustive grid with no prediction use, and the source calls the values not stochastic.
- Evidence: Zeus v0.4.0 trace README (https://github.com/ml-energy/zeus/blob/v0.4.0/trace/README.md): "Zeus provides a trace-driven simulator"; the power trace profiles "many different (batch size, power limit) configurations"; "These results not stochastic, and hence only measured once". No device or workload features ship.
- Precedents: `sgemm_gpu_kernel_performance` and `autotuning_benchmark_hub_gpu_kernel_runtime` (`No`, AHDS): "not a real predictive task if we know and observe all combinations".
- The reject check of 2026-12-02 confirmed the evidence at the source; found through the ScoringBench multivariate set (note below).

Candidate from the `multitarget_datasets` collection (folder `dataset_zeus_gpu_power_trace`, family `tabular`, source `github:ml-energy/zeus@v0.4.0/trace/summary_power_*.csv`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 1609 rows, 6 features, 2 targets (time_per_epoch, average_power); licence: Apache-2.0 (repository LICENSE).
