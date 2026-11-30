---
unique_name: bondora_p2p_loan_default
name: Bondora peer-to-peer loan dataset
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 3
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
original_source: Company
year: '2020'
collection_period: Mar 2009 - Jan 2020
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://ieee-dataport.org/open-access/bondora-peer-peer-lending-data
- https://doi.org/10.21227/33kz-0s65
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: real loans of a European P2P lender (Estonia, Finland, Spain, Slovakia) with 112 documented fields per loan, borrower data at application and the later repayment record; default at application is a clear lending task, and the platform's own field (probability of default "within one year horizon") names the target and horizon.
- Source: Bondora AS (now branded Go & Grow), the "Loan dataset" of its Public Reports, a CSV of every loan updated daily (Bondora blog, 2016-10-27); the fields are documented in Bondora's API model `PublicDatasetItem` (112 fields: listing and loan dates, age, gender, country, education, marital status, employment, income items, liabilities, debt-to-income, free cash, previous Bondora loans and repayments, country credit scores, Bondora's Rating and model outputs, and the loan's later status, default date, EAD1/EAD2, principal and interest recovery, write-offs, balances). The record's snapshot: Manu Siddhartha (Liverpool John Moores University), IEEE DataPort, doi 10.21227/33kz-0s65, posted 2020-11-06, CC BY 4.0, raw and preprocessed data plus a notebook, 33.8 MB zipped, loans 2009-03-01 to 2020-01-27 (download needs an IEEE account; rows not counted here). Bondora's own terms for the file not found (the Public Reports page "is being revamped", 2026-11-30); the CC BY 4.0 is the uploader's, not Bondora's (no criterion, EV-4).
- Use case: an investor or the platform, when a loan application is listed, prices or accepts its credit risk; the source's own field defines the target, `probability_of_default`: "a loan's probability of default within one year horizon", with `default_date` "The date when loan went into defaulted state and collection process was started"; fit direct for a 12-month default label from DefaultDate against LoanDate. Collection: loans issued 2009-2020, each with its listing and issue date; the default arrives after a varying delay or not within the snapshot; repeat borrowers (`new_credit_customer`, `no_of_previous_loans_before_loan`); Bondora's model outputs (`expected_loss` "calculated by the current Rating model") may be rewritten after issue; type `Dated Event Log`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the use case scores loans after the data (LOG.meets: cases after the data), LoanDate is recorded per loan (ORDER.order) and eleven years of issue months give three windows or more (ORDER.windows); open: the gap so that a test window's 12-month labels have matured and training labels are not those of later loans of the same borrower (SPLIT-9, SPLIT-10); the platform's country mix and rating model changed over the years.
- Siblings and duplicates: no other Bondora record (`grep -il` over the records for bondora, estonia, peer-to-peer, 33kz); `lending_club` (`Yes`, BeyondArena; US P2P loans 2007-2018) and `prosper_loan_data` (US P2P, screened in the same batch) are other platforms of the same task, not duplicates (PROV-4); `p2p_loan` and `loan_data` (`No`, both duplicates of lending_club); `home_credit_default_risk`, `credit_g` (other lenders). External collections: none found; Kaggle copies `sid321axn/bondora-peer-to-peer-lending-loan-data` (Feb 2009 - Jul 2021, the same uploader, 150 MB CSV) and `marcobeyer/bondora-p2p-loans` (LoanData.csv, 230 MB, uploaded 2025-09-12), both labelled CC0 by their uploaders.
- Better data: no other source found; two versions of the same source (PROV-6, the curator picks the one to pin): the live file on https://www.goandgrow.eu/public-statistics (loan_dataset_investor.xlsx, modified 2026-11-04; read from its header: 843,755 loans issued 2009 to Oct 2026 but only 30 columns: country, amount, rate, duration, combined income, customer risk rating at issue, `has_default_within_12_months` ("NULL if not measurable yet") and repayment-state fields; the borrower fields of the 112-field file are gone), and the 112-field `LoanData.csv` of 2025-09 on Kaggle (https://www.kaggle.com/datasets/marcobeyer/bondora-p2p-loans; a third-party copy, rows not counted).
- Papers and pages: the IEEE DataPort page (read); the 2016 Bondora blog post on the loan dataset; papers on the data: Lyócsa et al., Financial Innovation 2022 (default versus profit scoring on Bondora and Lending Club); Liu et al., Finance Research Letters 2024 (network features, 231,039 borrowers x 112 variables); a 2024 survival-analysis paper in Digital Finance (doi 10.1007/s42521-024-00114-3; over 350,000 loans, 112 features); none read beyond the abstracts.
- Metric: none set by the source (no competition; the platform publishes data and its own PD); the papers report AUC with other criteria (MET-5), so the fallback `roc_auc` (MET-8); inputs none (the issue date for the split ships).
- Loss given default (PROV-7): `ead1` ("outstanding principal at default") with `principal_recovery` and `interest_recovery` give a recovery rate per defaulted loan, predicted at the default date, a distinct task on the same source and worth its own record later; recoveries keep accruing for years after default, so recent defaults are not final (`Target: Revised Later`), and Bondora's own `loss_given_default` field is a model estimate, not the outcome.
- Risks for /add-dataset: keep only fields known at listing (drop status, default and payment dates, balances, payments, write-offs, recoveries, late categories, restructuring; LEAK-10, USE-3); Bondora's Rating, ProbabilityOfDefault, ExpectedLoss and LossGivenDefault are the lender's estimates and legitimate inputs only as they stood at issue (USE-6): `expected_loss` is "calculated by the current Rating model", so check whether they were recomputed after issue (`Rating_V0`/`V1`/`V2` per model version) (LEAK-10); loans still current at the snapshot without 12 months of history leave (SPLIT-9); repeat borrowers recur (SPLIT-13); gender, age and date of birth ship as in the credit siblings (`home_credit_default_risk` keeps `CODE_GENDER`; the insurance rule does not apply); the snapshot's preprocessing is the uploader's ("my intuition and assumption"), so build from the raw file.
- Priority: gap 0 (finance 18 accepted, binary and temporal not thin), use case + (the source's own PD field names the one-year default), source + (Bondora's field documentation, a DOI'd snapshot), shape + (hundreds of thousands of loans, 112 mixed fields, dated issues over eleven years), risk - (model fields that may be rewritten after issue, labels to cut at a horizon, unclear first-party terms).

Found as better data for `thomas_credit_scoring`, `myhom_loan_default`, `microfinance_loan_default` (application default) and `freddie_mac_single_family_lgd` (recoveries give a loss given default) by the data scout of the 2026-11-30 screening: Bondora's public loan dataset, European consumer P2P loans 2009-2020.
