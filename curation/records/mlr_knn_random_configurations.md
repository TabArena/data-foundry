---
unique_name: mlr_knn_random_configurations
name: 'mlr kNN (hnsw) random configurations: misclassification error and log-loss on OpenML tasks'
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
- https://www.openml.org/d/42454
- https://web.archive.org/web/20230425130853/https://www.automl.org/wp-content/uploads/2020/07/AutoML_2020_paper_63.pdf
- https://arxiv.org/abs/1708.03731
- https://github.com/jonaslandsgesell/multitarget_datasets/tree/6293f47/data/tabular/dataset_openml_mlr_knn_rng
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-02):** `TBD -> 2nd Tier`, priority 1: the kNN (RcppHNSW) member of the same surrogate-model collection as `mlr_glmnet_random_configurations`: random configurations on 116 OpenML tasks scored by cross-validated misclassification error and log loss; the same scope question (ML-run tables: `bo_arena_run_traces`, `sgemm_gpu_kernel_performance`, `autotuning_benchmark_hub_gpu_kernel_runtime` `No`; ASlib's `sat11_hand_algo_runtime`, `asp_potassco_classification` ship), with fewer point masses than glmnet (15% of rows against 54%).
- Source: Binder, Pfisterer and Bischl, "Collecting Empirical Data About Hyperparameters for Data Driven AutoML", ICML AutoML Workshop 2020; OpenML 42454 `mlr_knn_rng`, uploaded 2020-05-22 by the authors, CC BY-SA, "Experiment data obtained by running random configurations of the hnsw kNN through mlr on 116 different classification tasks from openml", default target `perf.mmce,perf.logloss`. As published: 111,753 rows (the paper's Table 1 prints id 42582, which does not resolve); task id and name, learner, imputation, `k`, `distance`, `M`, `ef`, `ef_construction`, the two scores, train and predict time. Family: OpenML 42454-42459.
- Use case: surrogate models that predict a configuration's performance for AutoML (the source's); fit approximate, as for glmnet: a new dataset has only an id. Collection: random configurations per task, no time, tasks recur; type `Experimental Results`.
- Split: leaf [L-EXP.random] (Random · `Timeless`) for new configurations on known tasks, or [L-EXP.kind] (Grouped · `UnseenGroup`, the task) for new datasets; open: which one, and task meta-features (PROV-11).
- Siblings and duplicates: `mlr_glmnet_random_configurations` (OpenML 42455, same collection, another learner): one task family, at most one should enter (PROV-6 against PROV-7, the curator's call; this one has fewer point masses and more hyperparameters); no record of 42456-42459 or of Kühn et al.'s 2018 mlr random bot. External collections: ScoringBench (multivariate); YAHPO Gym.
- Better data: none searched beyond the family.
- Papers and pages: Binder et al. 2020; Bischl et al. (arXiv 1708.03731); Pfisterer et al., YAHPO Gym (2022).
- Metric: none found for a surrogate (OpenML page, paper abstract and introduction; the archived PDF could not be fetched); fallback `rmse` per target.
- Risks for /add-dataset: point masses (15.0% of rows share task and scores, 3,341 atoms); `traintime`, `predicttime` are outcomes; 100,000-row subsample in the collection.
- Priority: gap 0, use case 0, source +, shape +, risk - (AHDS question), -1 for the open scope question, floored at 1.

Candidate from the `multitarget_datasets` collection (folder `dataset_openml_mlr_knn_rng`, family `tabular`, source `openml:42454`), one of the 49 datasets the ScoringBench multivariate benchmark scores (its screen finds conditional dependence between the targets). As listed there: 100000 rows, 7 features, 2 targets (perf.mmce, perf.logloss); licence: CC_BY-SA (OpenML 'licence' field).
