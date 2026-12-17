---
unique_name: amazon_reviews_user_churn
name: Amazon review data (RelBench rel-amazon user churn / LTV)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 2
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Other
year: '2019'
domain: business & marketing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://nijianmo.github.io/amazon/index.html
- https://relbench.stanford.edu/datasets/rel-amazon
- https://arxiv.org/abs/2407.20060
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> 2nd Tier`, priority 2: RelBench's user-churn task (no review in
the next 3 months) on the Amazon Books 5-core reviews; a published entity task with a real child history, but reviews
stand in for purchases, the 5-core filter selects active users, and the data was released for recommendation and
review research (SEL-8 doubt).
- Source: Ni, Li, McAuley, "Justifying recommendations using distantly-labeled reviews and fine-grained aspects",
  EMNLP 2019 (UCSD Amazon Review Data v2); task by RelBench (Robinson et al., NeurIPS 2024 D&B, arXiv 2407.20060,
  Table 1 read 2026-12-17). RelBench rel-amazon: 3 tables, 15,000,713 rows, 15 columns, reviews from 2008-01-01, val
  2015-10-01, test 2016-01-01 (RelBench provenance script: `meta_Books.json.gz` and `Books_5.json.gz`). Tables: customer
  (ids only) 1:N review (rating, verified, text, summary, time) N:1 product (title, brand, price, category, description).
  The task needs all three: 3 tables, but `customer` holds only the id, so the real join is review + product.
  Entity: user at a cutoff date; train/val/test rows 4,732,555 / 409,792 / 351,885 (RelBench Table 2). Merge
  non-trivial: the user's review history with product attributes to aggregate. Sibling tasks of the same release:
  user-ltv (regression), item-churn, item-ltv.
- Use case: a marketplace flags customers likely to go inactive for retention offers; fit approximate (RelBench's
  framing; a review is a proxy for a purchase, and only 5-core users enter). Collection: reviews dated; the label is
  the next 3 months after each cutoff (fixed delay); users recur across cutoffs. Type Dated Event Log.
- Split: leaf L-ORDER.windows via LOG.meets "cases after the data", time key the cutoff timestamps; the source's own
  split is temporal (val 2015-10, test 2016-01). Open: RelBench's 3-month windows give few test windows unless the
  cutoffs are moved; the use-case gap is 3 months.
- Siblings and duplicates: `amazon_commerce_reviews` and other `amazon_*` records are other tasks; 4DBInfer carries an
  Amazon Books variant (rating task). External collections: RelBench, 4DBInfer.
- Papers and pages: Ni et al. 2019; RelBench paper and site; RelBench v2 (2026). RelBench's LightGBM baseline uses the
  entity row only (AUROC 52.2 against 70.4 for its GNN), not a tabular baseline on aggregated history.
- Metric: ROC AUC (RelBench, Table 2: classification tasks by AUROC); a benchmark's metric, deliberate (MET-5); inputs
  the cutoff timestamp (ships with the task table).
- Risks for /add-dataset: SEL-8: the original release is a recommendation and review corpus, and the churn label is a
  re-framing (the precedent `hm_article_buyer_age` rejected a re-framing of another recsys release; here a peer-reviewed
  benchmark published the task with a time window, so a doubt, not a reject); review text dominates the raw columns;
  the 5-core filter (every user has 5+ reviews) is selection. Licence and access: no licence stated by UCSD ("for
  research purposes", citation asked); RelBench serves the processed database from Hugging Face (stanford-star) with
  its code under Apache-2.0; scriptable download.
- Priority: gap 0, use case 0 (written by RelBench, not by a marketplace), source + (paper and benchmark paper), shape
  + (millions of user-cutoff rows, dated), risk - (purchase proxy, heavy joins, SEL-8 doubt); total 2.
