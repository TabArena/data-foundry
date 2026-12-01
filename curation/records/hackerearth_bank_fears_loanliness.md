---
unique_name: hackerearth_bank_fears_loanliness
name: Bank Fears Loanliness (HackerEarth)
checked_by:
- AI (UNVERIFIED)
suggestion: 'No'
decision_markers:
- Duplicate
tags:
- AI-Filled (Verify)
domain: finance
problem_type: Binary Classification
source_links:
- https://www.hackerearth.com/problem/machine-learning/bank-fears-loanliness/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `No` (`Duplicate`, PROV-4 and PROV-6 of `lending_club`): LendingClub's 2007-2015 loan export re-hosted by HackerEarth under a fictional bank, with a label that is "fully paid" rather than default; the real task in these loans is `lending_club`'s.
- Source: HackerEarth machine-learning challenge "Bank Fears Loanliness" (about 2017): "In this challenge, you will help this bank by predicting the probability that a member will default"; the bank is fictional ("The Bank Indessa has not done well in last 3 quarters") and the page names no data source (page returned a server error on 2026-11-30; text read from a public notebook and the Kaggle mirror prateek146/loan-defaulter-classification). As published: train 532,428 x 45, test 354,951 x 44 (887,379 rows, the size of LendingClub's 2007-2015 loan file, recalled, not re-counted); columns are LendingClub's dictionary names (`member_id` 70,473-73,544,841, `funded_amnt_inv`, `sub_grade`, `initial_list_status`, `mths_since_last_major_derog`, `verification_status_joint`, `total_rev_hi_lim`, `recoveries`, `total_rec_int`) plus `batch_enrolled` and `last_week_pay`.
- The label is not default (measured on the train file): the positive rate 23.6% is higher in grade A (26.9%) than in grade E (18.7%); all 14,705 rows with `recoveries` > 0 (charged-off loans) are 0; the rate falls from 78% to 1.1% across `member_id` tenths, i.e. with loan age at the snapshot; 23.63% matches LendingClub's share of fully paid loans in that file (recalled counts). So 1 = fully paid and 0 mixes running and charged-off loans: whether a loan has finished by the snapshot, which no lending decision uses (SEL-7), so PROV-7 (a distinct task on a shared source) does not apply.
- Siblings and duplicates: `lending_club` (`Yes`, shipped: the 2007-2018 accepted-loans file, 36-month loans paid vs charged off, temporal split) holds these loans and the default task; `loan_data` (`No`, `Duplicate`, the 2007-2020 file); `lending_club_loan_data_not_fully_paid` (`No`, `Duplicate`, another cut). External collections: Baesens et al. 2026 (arXiv 2605.18147), Table 2, PD4.
- Also: post-outcome columns ship as features (`recoveries`, `total_rec_int`, `last_week_pay`; LEAK-10).

Found as a public dataset of Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison" (arXiv 2605.18147, Table 2, PD4 HackerEarth): 532,428 rows, 35 variables, default rate 23.6%.
