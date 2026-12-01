---
unique_name: myhom_loan_default
name: Myhom / Loan Default Prediction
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
- https://www.kaggle.com/datasets/gauravduttakiit/loan-default-prediction
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `No` (`Duplicate`, PROV-6 of `lt_vehicle_loan_default_prediction`): a rescaled, rebalanced 7,000-row resample of the L&T vehicle-loan default training file (Analytics Vidhya LTFS FinHack, 2019), retold as a housing-loan company.
- Source: Kaggle gauravduttakiit/loan-default-prediction (the link in Baesens et al. 2026; 404/403 on 2026-11-30; archived page of 2022-07-29: "MyHom is a finance company that lends housing loans ... predict the probability of an applicant defaulting"); a public notebook loads it from a folder named `loan-defaulter-analytics-vidhya/train_LZV4RXX.csv`; identical text and files at mvsaikumar/loan-default-prediction: train 7,000 rows (40.0% default), test 3,000 without labels.
- Match to L&T's `train_LTFS.csv` (233,154 rows), measured on both files: every `loan_amount` and `asset_cost` is divisible by 12; divided by 12, 5,088 of 7,000 rows match an L&T row on both amounts, 4,166 uniquely, and on those the label agrees on 98.6% and `proof_submitted` with L&T's ID-proof flag on 99.4%. The 1,912 unmatched rows have the same default rate (39.4% against 40.2%) and 94.5% of their amounts /12 occur in L&T train: perturbed L&T rows, or L&T test rows, whose labels were never published. `age` is 2022 minus the birth year on 60% of rows (0.4% for 2018), so it was computed at release. Default rate 40% against L&T's 21.7%: rebalanced.
- Siblings and duplicates: `lt_vehicle_loan_default_prediction` (`Yes`; the full L&T data, 233,154 loans with disbursal dates) holds the task. External collections: Baesens et al. 2026 (arXiv 2605.18147), Table 2, PD9.

Found as a public dataset of Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison" (arXiv 2605.18147, Table 2, PD9 Myhom): 7,000 rows, 8 variables, default rate 40.0%.
