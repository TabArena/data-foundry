---
unique_name: instacart_market_basket_user
name: Instacart Market Basket Analysis (user-level tasks)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Out-of-scope Task (CTR/RecSys/Ranking)
tags:
- AI-Filled (Verify)
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/instacart-market-basket-analysis
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `No` (`Out-of-scope Task (CTR/RecSys/Ranking)`, SEL-9, SEL-8): the source's task is next-basket product recommendation.
- Source: Instacart Market Basket Analysis (Kaggle, 2017): orders, order_products (prior/train), products, aisles, departments; 206,209 users, 3.4M orders. The task, as the competition and its write-ups state it, is to predict which previously purchased products will be in a user's next order, scored by mean F1 over product sets.
- Use case: a user-level target (basket size, churn) would be our own construction; no publication defines one (not in RelBench or 4DBInfer), and the data has no calendar dates (only day of week, hour and days since the prior order), so no dated window can be built.
- Siblings: the line drawn by `hm_customer_churn` (kept: RelBench published the entity task) and `hm_article_buyer_age` (`No`: our own re-framing of a recommendation release).
- Reject check (2026-12-17): stands; the Kaggle page itself could not be read (no credentials), the task wording comes from write-ups.
