---
unique_name: bo_arena_run_traces
name: BO-Arena run results
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- No Good Target / Scientific Discovery
- AHDS (Artifical/Handmade/Deterministic/Simulated)
tags:
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Time: Within Entity'
collections:
- https://arxiv.org/abs/2611.10198
original_source: Other
year: '2026'
collection_period: Not applicable (generated)
domain: Other
problem_type: Other
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://doi.org/10.7910/DVN/MNGMHT
- https://github.com/bo-arena/bo-arena
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `No` (`No Good Target / Scientific Discovery`, SEL-3; `AHDS (Artifical/Handmade/Deterministic/Simulated)`, SEL-16): the leaderboard results of a Bayesian-optimisation benchmark, one row per function evaluation (problem, agent, seed, iteration, objective value `y`), published so "new methods can be compared against these results without re-running any baselines"; no predictive target and no decision, and the values are outputs of seeded optimisers on benchmark functions and simulators.
- Source: Christie, Doumont et al. (University of Tübingen), "BO-Arena: An Evolving Benchmark for High-Dimensional Bayesian Optimisation" (arXiv 2611.10198, NeurIPS 2026 Evaluations & Datasets track per the repository README); data on the Harvard Dataverse, doi 10.7910/DVN/MNGMHT, "Results for the BO-Arena project.", deposited 2026-11-02: `results.tab` (about 43 MB), `problems.tab` (one row per problem: `input_dim`, `n_initial_points`, `n_total_evaluations`, `stochastic`), `README.md`. The evaluated points themselves are not stored, only `y` per iteration (docs/DATAVERSE.md).
- Decisive: docs/DATAVERSE.md, "`results.csv` - one row per function evaluation" with columns `problem`, `agent`, `seed`, `iteration`, `y` ("Observed black-box value"); README: "All runs are seeded, so results are reproducible." A table of benchmark scores is no prediction task (SEL-3); the objective values come from benchmark functions and simulators (Rover, MOPTA08, Lasso-DNA, SVM, MuJoCo Ant and Humanoid via bencher) run by seeded algorithms (SEL-16). Unlike the ASlib records, which were published for algorithm selection with instance features, this release has neither features of the problems beyond their dimension nor a selection task.
- Use case: none; the release serves the leaderboard (comparing optimisers), not a decision.
- Siblings and duplicates: `lassobench_dna` and `saasbo_svm_ct_slice` (screened today, the datasets inside two of the problems); no other record of BO-Arena. External collections: none.
- Better data: not searched (no task).

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 22: "BO-Arena: An Evolving Benchmark for High-Dimensional Bayesian Optimisation" (https://arxiv.org/abs/2611.10198).
- BO-Arena run results: Optimisation traces of HDBO algorithms on the six problems; access: open; the paper's use: Source of the leaderboard (Figure 3); remarks: Benchmark results, not a prediction dataset.
