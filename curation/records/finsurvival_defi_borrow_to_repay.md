---
unique_name: finsurvival_defi_borrow_to_repay
name: borrow_repay (FinSurvival)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 4
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
collections:
- https://arxiv.org/abs/2611.24837v1
original_source: Github
year: '2025'
collection_period: Nov 2020 - Sep 2024
domain: finance
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://github.com/Large-Transaction-Models/DMLR_DeFi_Survival_Benchmark
- https://arxiv.org/abs/2507.14160
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-01):** `TBD -> Yes`, priority 4: the Borrow → Repay task of FinSurvival: 267,010 borrow transactions on the Aave V2 lending protocol on Ethereum (30 Nov 2020 - 30 Sep 2024) with transaction, user-history and market-history features and the time to the user's repayment, released with a temporal train/test split and a binary version thresholded at the restricted mean survival time; large, dated and documented. The record's subject is the released task, not the unreleased variant Dening et al. derived from it.
- Source: Green, Nie, Qin, Seneviratne and Bennett, "FinSurvival: A Suite of Large Scale Survival Modeling Tasks from Finance", arXiv 2507.14160 (v1, 7 Jul 2025), published with its data in DMLR; repository https://github.com/Large-Transaction-Models/DMLR_DeFi_Survival_Benchmark (Apache-2.0): "This repository contains the data being published alongside the paper". As published: `Data/Survival_Data/<IndexEvent>/X_train/` and `X_test/` (features in parts of about 40 MB, R `.rds`) and `<IndexEvent>/<OutcomeEvent>/y_train.rds` and `y_test.rds`, joined by `id` (the repository's `dataLoader.R`, which also drops `exo*` columns); 16 index-outcome pairs over Borrow, Deposit, Repay, Withdraw and Account Liquidated, "over 7.5 million records" (abstract); Borrow → Repay 267,010 records, 16.62% censored (Table 4); 19 temporal, 45 user-history and 40 market-history features besides the base transaction fields (sec. 2.1, appendix B.4; the paper's counts of base fields disagree, 22 or 24); the raw transactions only as a sample ("we want to keep the raw transaction data private", Data/README.md).
- Use case: when a user borrows on a lending protocol, the protocol's risk team or a lender estimates whether the loan will be repaid within a horizon (credit and liquidity risk); the paper names uses such as "quantifying things like credit risks, repayment patterns" (Broader Impact) and survival-model researchers as users; fit approximate. Collection `Samples: Over Time`, `Time: Dated` (POSIX timestamps), `Target: Varying Delay` (the repayment, censored at the end of each split with a 30-day buffer), `Entities: Recur` (users borrow again; user-history features); type `Dated Event Log`.
- Split: LOG.meets "cases after the data" → Order and windows step on the borrow timestamp → ORDER.windows: almost four years and 267,010 borrows, three or more windows → L-ORDER.windows; the source's split (training before 1 July 2022, test after, each ending with a 30-day buffer in which new index events are ignored, sec. 2.2) gives a period and the gap (SPLIT-19); open: the window size, the horizon (the source's RMST threshold), and users who recur across windows (SPLIT-9).
- Siblings and duplicates: no other record (grep on aave, FinSurvival, DeFi); the 15 other FinSurvival tasks (Borrow → Account Liquidated, Deposit → Withdraw, ...) have no records and are distinct tasks of the same source (PROV-7), candidates of their own. External collections: Dening et al. (tier 2).
- Better data: none found (a quick look: no larger public DeFi repayment table turned up; the full transaction data is private).
- Papers and pages: arXiv 2507.14160; the repository; Dening et al., arXiv 2611.24837 (2026; the Zotero item 42): tier 2, their own loader, the first transaction per user, history features dropped, censoring about 40%, not released.
- Metric: AUC for the classification tasks (sec. 4.2, "Model Selection and Evaluation Metrics"), whose label thresholds the survival time at the restricted mean survival time; the C-index for the survival tasks (sec. 3.1), aggregated by mean Borda rank; a benchmark paper's one criterion per task, deliberate (MET-5); inputs none; so `roc_auc` on the source's binary target.
- Risks for /add-dataset: check that the user- and market-history features use only data before each borrow (LEAK-10) and on which rows the RMST threshold is computed (LEAK-27); users recur, so their later borrows sit beside a test row's (SPLIT-9, SPLIT-24); a liquidation or another account's repayment as censoring or event (to read in sec. 2); the files ship pre-split as R `.rds` parts.
- Priority: gap + (GitHub-first sources are thin, 5), use case 0 (the paper names a field, not an actor), source + (a DMLR paper with its data and loader), shape + (267,010 rows, about 128 features, dated), risk 0.

**Assessment (AI, 2026-12-01):** a candidate from the curator's Zotero collection "Data Sources - Domain Benchmarks" (exported 2026-12-01), not screened yet. Found through item 42: "What Survival Benchmarks Don't Tell You: Impact of Model Selection and Dataset Regimes" (https://arxiv.org/abs/2611.24837v1).
- borrow_repay (FinSurvival): survival (right-censored time-to-event); paper N=54147, P=70 after one-hot/filters, 40% censored; domain Financial; original: FinSurvival suite (Green et al. 2026): Aave DeFi on-chain transactions, time from borrow to repay; access: open; the paper's use: tier 2, own loader; 5-fold CV stratified on event, inner 80/20 train/val grid search; selection on Antolini Ctd, IBS or MAE-PO; scored Ctd, IBS, MAE-PO, X-CAL; 10 methods (CoxPH, CoxNet, RSF, GrBoost, XGBoost Cox/AFT, DeepSurv, DeepHit, CoxTime, SurvTRACE, CoxKAN); remarks: Paper re-derived its own variant: merged the suite's train/test splits, first transaction per user only, dropped history features; censoring went from ~14% to ~40%. That derived table is not released. The FinSurvival suite has other tasks (16 tasks, up to millions of rows) worth screening as a whole.
