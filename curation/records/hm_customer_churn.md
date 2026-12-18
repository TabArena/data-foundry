---
unique_name: hm_customer_churn
name: H&M Personalized Fashion (RelBench rel-hm user churn)
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
decision_markers:
- Anonymized
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Kaggle
year: '2022'
collection_period: Sep 2018 - Sep 2020
domain: business & marketing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/competitions/h-and-m-personalized-fashion-recommendations
- https://relbench.stanford.edu/datasets/rel-hm
- https://arxiv.org/abs/2407.20060
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, the downloaded files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 2: RelBench's customer-churn task (no purchase in
the next week) on H&M's two years of real transactions; customers, articles and transactions are a genuine
one-to-many database, but the release was a recommendation competition and the task is RelBench's re-framing (SEL-8
doubt, precedent `hm_article_buyer_age`).
- Source: H&M Group on Kaggle, "H&M Personalized Fashion Recommendations" (2022): `customers.csv` (about 1.37M:
  age, club status, fashion news frequency, hashed postal code), `articles.csv` (105,542, product type, colour,
  department, section, garment group, description), `transactions_train.csv` (about 31.8M lines, Sep 2018 to Sep
  2020: date, customer, article, price, sales channel). Task by RelBench (rel-hm, arXiv 2407.20060, Table 1 read
  2026-12-17): transactions from 2019-09-07, 3 tables, 16,664,809 rows, 37 columns; val 2020-09-07, test 2020-09-14.
  Tables the task needs: customer 1:N transactions N:1 article; 3 tables, all used (the article attributes of a
  customer's purchases). Entity: customer at a weekly cutoff; train/val/test 3,871,410 / 76,556 / 74,575 rows
  (RelBench Table 2). Merge non-trivial (purchase histories).
- Use case: the retailer flags customers likely to lapse for a retention offer; fit approximate (RelBench's framing; H&M
  asked for article recommendations, MAP@12). Collection: transactions dated by day; the label is the week after the
  cutoff (fixed delay); customers recur across weekly cutoffs. Type Dated Event Log.
- Split: leaf L-ORDER.windows via LOG.meets "cases after the data", time key the weekly cutoffs; the source's own
  split is temporal with one-week val and test windows. Open: the use-case window (one week is short for a retention
  decision; a longer window is ours, USE-8).
- Siblings and duplicates: `hm_article_buyer_age` (`No`, SEL-9/SEL-8: MulTaBench's article-level re-framing of the same
  competition); no record of the customer task. External collections: RelBench.
- Papers and pages: Kaggle competition (2,952 teams); RelBench paper and site. RelBench's LightGBM uses the entity row
  only (AUROC 55.2 against 69.9 for its GNN).
- Metric: ROC AUC (RelBench Table 2, deliberate for its classification tasks, MET-5); inputs the cutoff (ships).
- Risks for /add-dataset: SEL-8 (the original task is recommendation; RelBench published this entity task, so a doubt
  for the curator, not a reject); next-week churn sits close to an activity series (TP-10's naive-profile test: does a
  model beat "bought last week"?); customer ids and postal codes hashed (`Anonymized`); the row count needs a budget.
  Licence and access: Kaggle competition rules (registration and rule acceptance; non-commercial terms reported by a
  scout, not read); RelBench serves the processed database on Hugging Face; the item-sales task of the same release is
  forecasting (SEL-10) and out.
- Priority: gap 0, use case 0 (RelBench's, not H&M's), source + (H&M's competition page and RelBench's paper), shape +
  (millions of rows, mixed article attributes), risk - (SEL-8 doubt, near-series target, heavy joins); total 2.
