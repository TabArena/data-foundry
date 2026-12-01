---
unique_name: lending_club_loan_data_not_fully_paid
name: LendingClub loan data (not.fully.paid)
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
- https://www.kaggle.com/datasets/saramah/loan-data
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source pages and a preview of the published files, NOT from a built dataset. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `No` (`Duplicate`, PROV-6 of `lending_club`): a 9,578-loan, 13-column cut of LendingClub's 2007-2010 loans with the same repayment target, no dates; `lending_club` holds these years' loans with more columns and the issue dates.
- Source: Kaggle saramah/loan-data (2024): "publicly available data from LendingClub.com ... We will use lending data from 2007-2010 and be trying to classify and predict whether or not the borrower paid back their loan in full"; credited to "Coursera's Loan Default Prediction Challenge". The identical file (`loan_data.csv`, same size and text) is itssuru/loan-data (2021), the long-used course file. As published: 9,578 x 14 (`credit.policy`, `purpose`, `int.rate`, `installment`, `log.annual.inc`, `dti`, `fico`, `days.with.cr.line`, `revol.bal`, `revol.util`, `inq.last.6mths`, `delinq.2yrs`, `pub.rec`, target `not.fully.paid`), 16.0% positive.
- Siblings and duplicates: `lending_club` (`Yes`, shipped: 36-month loans issued 2008-04 to 2015-12, paid vs charged off) covers 2008-2010 with the same target; this cut adds only the 2007-06 to 2008-03 loans, the 60-month loans of 2010 and the `credit.policy` = 0 loans, and all 12 features are LendingClub fields or transforms of them (rows added or dropped, PROV-6). `loan_data` (`No`, `Duplicate`) already names itssuru/loan-data as its fallback. External collections: Baesens et al. 2026 (arXiv 2605.18147), Table 2, PD7.

Found as a public dataset of Baesens et al. 2026, "Tabular Foundation Models for Credit Risk Prediction: A Dedicated Review and Empirical Comparison" (arXiv 2605.18147, Table 2, PD7 LendingClub (PD)): 9,578 rows, 13 variables, default rate 16.0%.
