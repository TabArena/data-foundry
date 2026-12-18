---
unique_name: kkbox_churn_wsdm2018
name: WSDM - KKBox's Churn Prediction Challenge
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
decision_markers:
- Needs extensive data wrangling
tags:
- AI-Filled (Verify)
- Dated Event Log
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Fixed Delay'
- 'Entities: Recur'
original_source: Kaggle
year: '2017'
collection_period: 2015-2017
domain: business & marketing
problem_type: Binary Classification
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.kaggle.com/c/kkbox-churn-prediction-challenge
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-12-17):** `TBD -> Yes`, priority 3: the first publication of KKBox's subscriber churn data (WSDM Cup 2018), about 1M subscribers with members, payment transactions and daily listening logs (4 tables); the existing `customer_retention_in_the_media_industry_datathon` is a later re-use of the same files, so one of the two records is a duplicate (PROV-4).
- Source: KKBox (Taiwan music streaming) via Kaggle, "WSDM - KKBox's Churn Prediction Challenge" (Research, opened 2017-09-18, closed 2017-12-17, 574 teams; Kaggle API). As published (Kaggle file list; row counts from write-ups, unverified): `train.csv` (Feb 2017 expiries, about 993k) and `train_v2.csv` (Mar 2017 expiries, refreshed 2017-11-06, about 971k), `members_v3.csv` (about 6.8M members: city, age, gender, registration), `transactions.csv` + `transactions_v2.csv` (about 21.5M + 1.4M payments: plan, price, auto-renew, transaction and expiry dates, cancel flag), `user_logs.csv` + `user_logs_v2.csv` (about 392M + 18M daily listening rows, 7.1 GB + 0.7 GB compressed), the labeller `WSDMChurnLabeller.scala`. Joins: subscriber (`msno`) 1:1 members (lookup), 1:N transactions and 1:N user_logs (histories to aggregate, cut at the expiry). 4 tables; entity the subscriber at an expiry, about 971k rows (train_v2); the merge is non-trivial.
- Use case: KKBox's retention team predicts whether a subscriber renews within 30 days after the membership expires (the competition's label: no new valid subscription within 30 days of expiry; the labeller script is published), to act before the expiry; fit direct. Collection: subscribers labelled per expiry month (`Samples: Over Time`, `Time: Dated` through the transactions' expiry dates), the label 30 days later (`Target: Fixed Delay`), subscribers in both months (`Entities: Recur`); type `Dated Event Log`.
- Split: leaf [L-ORDER.windows] (Temporal · windows on the expiry month, gap 30 days) because later expiries ([LOG.meets]) and recorded expiry dates ([ORDER.order] yes); open: the files label only two months (Feb, Mar 2017), too few windows unless earlier months are labelled with KKBox's own published labeller over the 2015-2017 transactions ([ORDER.windows], else [ORDER.exception]).
- Siblings and duplicates (PROV-4 both ways): `customer_retention_in_the_media_industry_datathon` (`TBD -> Yes`, priority 3, screened 2026-10-22) is six Kaggle community datathons of 2024-2025 (Kaggle API: June 2024, Amsterdam, Riyadh, Melbourne, APAC, Brisbane editions, scored by ROC AUC) that ship `members.csv`, `transactions.csv` (115,394,513 bytes), `user_logs.csv` (1,431,465,728 bytes), `train_data.csv` (44,494,256 bytes) and `kaggle_test_data.csv`; that record already names KKBox as the likely first publication. The datathon's training file is the size of about 971k rows of `msno,is_churn` (train_v2's count), and its user-log and transaction files are the size of KKBox's v2 files uncompressed (not compared byte for byte). KKBox 2017 is the first publication, so this record is the source (PROV-8) and the datathon record the re-use: recommend `No` + `Duplicate` on the datathon record, or merging its notes here; the curator decides (PROV-5: confirm by a header and row-count preview of the datathon's files). External collections: none found.
- Better data: quick look only (data scouts covered it): none found.
- Papers and pages: Kaggle competition (Overview, Data); Gregory, "Predicting Customer Churn: Extreme Gradient Boosting with Temporal Data" (arXiv 1802.03396, 2018-02), the first-place solution (moved here from `source_links`: a paper that used the data, not its publication); WSDM Cup 2018.
- Metric: log loss (Kaggle API `evaluationMetric`), the leaderboard metric (MET-4); inputs none. (The datathons scored ROC AUC.)
- Risks for /add-dataset: transactions and logs after each expiry must be cut (LEAK, as-of); the first train file's label leak led KKBox to re-issue the labels (train_v2), and `members_v3` dropped the expiry date; `user_logs` is about 30 GB uncompressed (row budget, memory). Licence/access: Kaggle competition rules (competition use; redistribution not allowed); sign-in and accepted rules (the team's account has not entered this competition yet), then the Kaggle API fetches the 7z files.
- Priority: gap 0 (business, binary), use case + (retention before expiry, label script published), source + (KKBox, WSDM Cup), shape + (about 971k subscribers, 4 tables, dated histories), risk - (duplicate record to settle, size and as-of cut).
