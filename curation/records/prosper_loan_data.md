---
unique_name: prosper_loan_data
name: Prosper loan data
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Dated Event Log
original_source: Company
year: '2014'
collection_period: 2005-2014
domain: finance
problem_type: Binary Classification
original_data_state: One Table
source_links:
- https://www.prosper.com/Downloads/Services/Documentation/ProsperDataExport_Specification.pdf
- https://www.kaggle.com/datasets/henryokam/prosper-loan-data
- https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 2: Prosper Marketplace's own loan export (US P2P loans with the borrower's credit-bureau profile at listing), in a 2014 snapshot of 113,937 loans x 81 columns; default at listing is a clear lending task, but half the loans were still running at the snapshot and the copy is a course's redistribution.
- Source: Prosper Marketplace, Inc., its public Data Export (Prosper Data Export Specification v1.2.7, rev. 2011-09-16, 32 pp.: "These files are update nightly with latest snapshot from the Prosper Marketplace", XML of the Listing, Loan, Bid, Member and Group objects since 2006, the schema "Subject to the Prosper API Services Terms of Use Agreement" (terms not read)). As published here: Udacity's course file (https://s3.amazonaws.com/udacity-hosted-downloads/ud651/prosperLoanData.csv, 86 MB), 113,937 loans x 81 columns with a variable dictionary (as quoted on the Kaggle copies), listings Nov 2005 to Mar 2014 (data last updated 2014-03-11 per course write-ups); target `LoanStatus` ("Cancelled, Chargedoff, Completed, Current, Defaulted, FinalPaymentInProgress, PastDue" with a delinquency bucket). Preview of the first 5,269 rows (2026-11-30): Current 2,640, Completed 1,761, Chargedoff 520, Defaulted 244, Past Due 94, FinalPaymentInProgress 9, Cancelled 1; origination dates 2005-12-12 to 2014-03-12 in that slice. Today Prosper offers loan-level data only to account holders (help centre, a "Loan Level Monthly" file "upon request after signing a Data License Agreement"); the course copy's own licence is unstated (no criterion, EV-4).
- Use case: a lender on the marketplace, when a listing is posted, decides whether to fund it and at what rate, from the listing's credit profile, Prosper's rating and score (ProsperRating and ProsperScore "assigned at the time the listing was created"); fit approximate: the target is the status at one snapshot, so a resolved label (charged off or defaulted against completed) exists only for loans that ended before Mar 2014, and the loans still current are censored. Collection: loans listed 2005-2014 with their listing, credit-pull and origination dates; the outcome arrives after a varying delay (up to the 12-60 month term); borrowers recur (`MemberKey`, `TotalProsperLoans`); type `Dated Event Log`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the use case scores later listings (LOG.meets: cases after the data), ListingCreationDate and LoanOriginationDate are recorded (ORDER.order) and eight years of listings give three windows or more (ORDER.windows); open: the label horizon and the gap (loans whose term had not ended by the snapshot carry no final status, SPLIT-9, SPLIT-10), the break of 2008-2009 (no originations during Prosper's SEC registration; CreditGrade before, ProsperRating and the Prosper estimates only "for loans originated after July 2009"), and whether the newest windows keep enough resolved loans (SPLIT-14).
- Siblings and duplicates: no other Prosper record (`grep -il prosper`); `lending_club` (`Yes`, BeyondArena, US P2P 2007-2018) and `bondora_p2p_loan_default` (screened in the same batch) are other platforms of the same task, not duplicates (PROV-4); `p2p_loan` and `loan_data` (`No`, both lending_club copies); `lending_club_loan_data_not_fully_paid` (a Lending Club cut). External collections: none found; many Kaggle mirrors of the course file (`henryokam/prosper-loan-data`, `nurudeenabdulsalaam/prosper-loan-dataset`, `yousuf28/prosper-loan`, all 23.6 MB zipped, the same file).
- Better data: Prosper's own loan-level download for registered account holders, all loans since 2005 and updated each quarter (help.prosper.com article 210013083; the monthly file under a Data License Agreement; not public, terms not read): newer and larger, the same source (PROV-6). A third-party concatenation of Prosper and Lending Club loan summaries 2013-2018 (https://www.kaggle.com/datasets/skihikingkevin/online-p2p-lending, CC BY-SA 4.0, summary fields only so far) is no better: it lacks the credit profile.
- Papers and pages: the Prosper Data Export Specification (read, v1.2.7); Prosper data underlie much P2P research (e.g. Lin, Prabhala and Viswanathan, Management Science 2013, on friendships and borrowing; not read); Udacity's ud651 course (exploratory analysis, no prediction task).
- Metric: none found (the course file is for exploratory analysis; no competition; the spec defines no task), so the fallback `roc_auc` (MET-1, MET-8); inputs none.
- Loss given default (PROV-7): `LP_GrossPrincipalLoss`, `LP_NetPrincipalLoss` and `LP_NonPrincipalRecoverypayments` give a loss per charged-off loan, a distinct task predicted at charge-off; recoveries after charge-off run past the snapshot. A note, not a record yet.
- Risks for /add-dataset: drop every field after origination: the `LP_*` payment and loss fields, `LoanCurrentDaysDelinquent`, `LoanFirstDefaultedCycleNumber`, `LoanMonthsSinceOrigination`, `ClosedDate` (LEAK-10, USE-3); funding fields (`Investors`, `PercentFunded`, `Recommendations`, `InvestmentFromFriends*`) are known only when the listing closes, so they depend on the prediction point (USE-3); the target needs a horizon or only matured loans (current loans censored; SPLIT-9) and a decision on `Chargedoff` with `Defaulted` against `Completed` and the past-due buckets (USE-5); `ListingKey` is not unique (827 duplicates reported by course write-ups); ProsperScore, EstimatedLoss and the rating are Prosper's own estimates at listing, legitimate inputs (USE-6); the course copy's columns are a selection of Prosper's export, so check them against the spec (PROV-15).
- Priority: gap 0 (finance, binary and temporal not thin; a second US P2P platform beside lending_club), use case 0 (the lender's decision is ours to write; the source names no task), source + (Prosper's export spec and the variable dictionary), shape + (113,937 loans, 81 mixed columns, dated listings over eight years), risk - (censored half of the loans, post-origination fields, a third-party copy; better data at Prosper behind an account).

Found as better data for `lending_club_loan_data_not_fully_paid`, `thomas_credit_scoring`, `myhom_loan_default` (application default) and `freddie_mac_single_family_lgd` (principal loss fields) by the data scout of the 2026-11-30 screening: Prosper Marketplace loans 2005-2014, about 114k loans x 81 columns in the common copy.
