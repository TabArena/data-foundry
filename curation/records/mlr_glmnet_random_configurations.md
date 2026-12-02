---
unique_name: mlr_glmnet_random_configurations
name: 'mlr glmnet random configurations: misclassification error and log-loss on OpenML tasks'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- Multi-target
- AI-Filled (Verify)
- Experimental Results
- 'Samples: No Time Dimension'
- 'Entities: Recur'
collections:
- ScoringBench (multivariate)
original_source: OpenML
year: '2020'
problem_type: Regression
original_data_state: One Table
source_links:
- https://www.openml.org/d/42455
- https://web.archive.org/web/20230425130853/https://www.automl.org/wp-content/uploads/2020/07/AutoML_2020_paper_63.pdf
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_openml_mlr_glmnet_rng
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: a surrogate-model table of computational runs (random glmnet configurations on 114 OpenML tasks, scored by cross-validated misclassification error and log loss); a declared target and a stated use (surrogates for hyperparameter optimisation), but the runs are seeded computations rather than draws from the world, the tasks enter only as an id, and 54% of the rows sit on point masses of identical results. Whether ML-run tables belong is the curator's call: `bo_arena_run_traces`, `sgemm_gpu_kernel_performance` and `autotuning_benchmark_hub_gpu_kernel_runtime` are `No` (AHDS, SEL-16, or no target), while the ASlib records `sat11_hand_algo_runtime` and `asp_potassco_classification` ship (algorithm selection with instance features).
- Source: M. Binder, F. Pfisterer, B. Bischl, "Collecting Empirical Data About Hyperparameters for Data Driven AutoML", 7th ICML Workshop on AutoML (2020); OpenML 42455 `mlr_glmnet_rng`, uploaded 2020-05-22 by the authors, CC BY-SA, "Experiment data obtained by running random configurations of glmnet through mlr on 114 different classification tasks from openml", default target `perf.mmce,perf.logloss`. As published: 104,820 rows (the paper's Table 1 prints OpenML id 42578, which does not resolve); columns task id and name, learner (constant), imputation method, `alpha`, `s`, the two scores, train and predict time. Part of a family of six uploads, OpenML 42454-42459 (knn, glmnet, svm, rpart, ranger, xgboost).
- Use case: the source's: "it is possible to fit high fidelity surrogate models" that predict a configuration's performance, so an AutoML system can choose configurations without running them; fit approximate: in use the surrogate meets a new dataset, which here has only an id and no meta-features. Collection: random configurations per task, no time, the task recurring over thousands of rows; type `Experimental Results`.
- Split: leaf [L-EXP.random] (Random · `Timeless`) for new configurations on known tasks, or [L-EXP.kind] (Grouped · `UnseenGroup`, the task) for a new dataset, which the id alone cannot inform; open: which of the two the curator wants, and whether meta-features of the OpenML tasks would be our construction (PROV-11).
- Siblings and duplicates: `mlr_knn_random_configurations` (OpenML 42454, the same collection, another learner): one task family; recommend at most one of the two (or the six) enter, PROV-6 read against PROV-7, the curator's call; no other record of OpenML 42454-42459 or of the earlier mlr random bot (Kühn et al. 2018). External collections: ScoringBench (multivariate); YAHPO Gym builds surrogates on these data.
- Better data: none searched beyond the family (no clear task to search for).
- Papers and pages: Binder et al. 2020 (Sec. 1, Table 1); Bischl et al., OpenML Benchmarking Suites (arXiv 1708.03731) for the tasks; Pfisterer et al., YAHPO Gym (2022).
- Metric: none for a surrogate found on the OpenML page or in the paper's abstract and introduction (the full paper was not read: the archived PDF could not be fetched); fallback `rmse` per target.
- Risks for /add-dataset: point masses (54.3% of rows share their exact task and scores with another row; heavily penalised configurations give constant results); `traintime` and `predicttime` are outcomes of the same run, not inputs; 100,000-row subsample of 104,820 in the collection; `dataset` duplicates `task_id`.
- Priority: gap 0, use case 0 (a benchmarking use, no new-dataset features), source + (paper and the authors' upload), shape + (104,820 runs, grouped by task), risk - (AHDS question, point masses); start 1 +1 +1 -1, and -1 for the open scope question, floored at 1.

Candidate from the `multitarget_datasets` collection (folder `dataset_openml_mlr_glmnet_rng`, family `tabular`, source `openml:42455`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 100000 rows, 4 features, 2 targets (perf.mmce, perf.logloss); licence: CC_BY-SA (OpenML 'licence' field).
