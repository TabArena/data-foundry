---
unique_name: retailrocket_visitor_purchase
name: Retailrocket recommender system dataset (visitor purchase)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Out-of-scope Task (CTR/RecSys/Ranking)
tags:
- AI-Filled (Verify)
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/datasets/retailrocket/ecommerce-dataset
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `No` (`Out-of-scope Task (CTR/RecSys/Ranking)`, SEL-9, SEL-8): released for recommender research; the only other published task is item-level conversion.
- Source: Retailrocket recommender system dataset (Kaggle, 2016): events (view, addtocart, transaction), item_properties, category_tree. Its stated purpose, quoted from the Kaggle description by a dataset loader: "The purpose of publishing is to motivate researches in the field of recommendation systems with implicit feedback" (https://beta-recsys.readthedocs.io/en/stable/_modules/beta_rec/datasets/retailrocket.html).
- Use case: 4DBInfer's CVR task classifies "whether an item will be added to the shopping cart by a visitor" (https://arxiv.org/abs/2404.18209), a visitor-item conversion, CTR-like; a visitor-level "buys within N days" target would be ours.
- Siblings: `online_shoppers_purchasing_intention_dataset` already weighed Retailrocket as better data for visit-level purchase intent and judged it not better (no session id; 9,463 of 14,297 buying sessions lost at a cut).
- Reject check (2026-12-17): stands; the Kaggle page itself could not be read, the purpose quote is from the mirror above.
