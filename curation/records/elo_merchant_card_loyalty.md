---
unique_name: elo_merchant_card_loyalty
name: Elo Merchant Category Recommendation
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Database Snapshot
- 'Samples: Over Time'
- 'Time: Inferred'
- 'Target: Fixed Delay'
original_source: Kaggle
year: '2018'
collection_period: 2017-2018
domain: business & marketing
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/elo-merchant-category-recommendation
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: a large real card-level regression (201,917 cards) on 29M transactions of a Brazilian payment brand, with 4 tables and a genuine history to aggregate; the loyalty score's formula is not published and 1.1% of the targets sit at one outlier value.
- Source: Elo via Kaggle, "Elo Merchant Category Recommendation" (Featured, opened 2018-11-27, closed 2019-02-26, 4,110 teams; Kaggle API). As published (Kaggle file list; row counts from write-ups): `train.csv` (201,917 cards: `card_id`, `first_active_month`, `feature_1-3`, `target`), `test.csv` (123,623), `historical_transactions.csv` (2.85 GB, about 29M rows, up to 3 months per card), `new_merchant_transactions.csv` (190 MB, about 2M rows, 2 months, merchants the card had not used), `merchants.csv` (50 MB, about 335k merchants), a data dictionary. Joins: card 1:N historical and 1:N new-merchant transactions on `card_id` (histories to aggregate), transactions N:1 merchants on `merchant_id` (lookup). 4 tables; entity the card, 201,917 labelled rows; the merge is non-trivial.
- Use case: Elo's page: understanding loyalty to personalise merchant offers and promotions for cardholders ("Help understand customer loyalty"); the target is Elo's own loyalty score, computed after the history window by an undisclosed formula; fit approximate. Despite "Recommendation" in the name, the task is a per-card regression, not a ranking (SEL-8, SEL-9 do not apply from the source's words). Collection: each card is read at its own reference month (`month_lag` relative to it, with `purchase_date`, so the reference month can be rebuilt: `Samples: Over Time`, `Time: Inferred`), the score a fixed window later (`Target: Fixed Delay`); type `Database Snapshot` (cards released as one extract without their reference date).
- Split: leaf [L-ORDER.windows] (Temporal · windows on the rebuilt reference month) if new cards are scored one by one ([DB.meets]) and the rebuilt month checks out ([ORDER.order]); open: whether the reference months differ between cards at all (if all share one, the order is lost and the forced step decides), and whether `first_active_month` dates the cards well enough.
- Siblings and duplicates: none in `curation/records/` (grep elo, elo-merchant). External collections: none found.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: Kaggle competition (Overview, Data); write-ups (brendanhasz.github.io EDA, towardsdatascience case study; top-11 solution on GitHub).
- Metric: RMSE (Kaggle API `evaluationMetric`), a leaderboard metric (MET-4); inputs none.
- Risks for /add-dataset: the target formula is undisclosed (USE-3); about 2,207 cards (1.1%) at -33.22, a separate regime that dominates RMSE (`Two-Regime Zeros`-like check); `new_merchant_transactions` covers the two months after the history, possibly overlapping the score's window (LEAK checks, as-of); anonymised `feature_1-3` and merchant columns. Licence/access: Kaggle competition rules (competition use; redistribution not allowed); sign-in and accepted rules, then the Kaggle API fetches it (the team's account has entered).
- Priority: gap 0 (business, regression), use case 0 (approximate: a score, not a behaviour), source + (Elo, Kaggle data dictionary), shape + (201,917 cards, 4 tables, transaction histories), risk - (opaque target with an outlier mass).
