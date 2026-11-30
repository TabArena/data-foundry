---
unique_name: freddie_mac_single_family_lgd
name: 'Freddie Mac Single-Family Loan-Level Dataset: loss given default'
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
- Panel Data
original_source: Company
year: '2026'
collection_period: 1999-2026
domain: finance
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset
- https://www.freddiemac.com/fmac-resources/research/pdf/user_guide.pdf
- https://arxiv.org/abs/2605.18147
- https://github.com/andreasgoethals/TabPFNCredit
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and documents and a benchmark paper's public result tables, NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> Yes`, priority 3: Freddie Mac's loan-level release discloses, per disposed loan, the loss components and a calculated Actual Loss, so loss given default on real US mortgages can be built at the moment of default; the target, the prediction point and the sample are ours to define from the monthly performance file, as for the sibling `freddie_mac_single_family_default`.
- Source: Freddie Mac, Single-Family Loan-Level Dataset (https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset, read 2026-11-30): "approximately 56 million mortgages originated between January 1, 1999 and June 30, 2026", monthly performance through June 30, 2026; per origination quarter an origination file and a monthly performance file; sample files of "a simple random sample of 50,000 loans selected from each full vintage year" (General User Guide, release 48). Loss fields (user guide, glossary): Zero Balance Code (02 third party sale, 03 short sale or charge off, 09 REO disposition, 15 whole loan sales; 96 defect), Zero Balance Effective Date, Due Date of Last Paid Installment, Net Sales Proceeds, MI Recoveries, Non-MI Recoveries, Expenses (legal, maintenance and preservation, taxes and insurance, miscellaneous), Zero Balance Removal UPB, Delinquent Accrued Interest, and Actual Loss = (Zero Balance Removal UPB + Net Sale Proceeds) + Delinquent Accrued Interest + Expenses + MI Recoveries + Non-MI Recoveries (recoveries negative), "calculated for loans with Zero Balance Codes of 02, 03, 09, and 15", null for a defect settlement and "for loans disposed within the three months prior to the performance cutoff date"; "Modification Costs are not included". Access: free registration on Clarity Data Intelligence; use free "for non-commercial, academic/research and for limited use", commercial redistribution needs a licence (no criterion, EV-4; the terms note below has the details).
- Task as published elsewhere: Baesens et al. 2026 (arXiv 2605.18147, the LGD dataset table, and the public result tables of github.com/andreasgoethals/TabPFNCredit) use it as LGD1: 16,002 loans, 20 features (12 numeric, 8 categorical), LGD clipped to [0, 1], mean 0.459, median 0.445, 11.4% exactly 0 and 8.1% exactly 1; the recipe (sample files or full data, the denominator, the features at default) is not public ("The public repository excludes raw records, private preprocessing rules"); 16,002 is of the order of the credit events in the 50,000-per-vintage sample files (a guess).
- Use case: at default (90 or 180 days past due, or the first credit-event month), the loan's holder or a credit-risk-transfer investor estimates the share of the balance it will lose, for loss reserves, capital (LGD of the Basel IRB approach) and the pricing of risk-sharing deals; the page says the data will "help investors build more accurate credit performance models in support of ongoing risk sharing initiatives"; fit direct once the target is LGD = Actual Loss / Zero Balance Removal UPB (or the UPB at default) of the loans with a credit-event zero-balance code. Collection: originations 1999-2026, each loan's months dated (monthly reporting period); the target arrives at disposition, months to years after default (foreclosure timelines vary by state and period); type `Panel Data` (loan-months, SPLIT-34 rule 1; the task row is one loan at its default).
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the use case predicts the loss of loans that default after the data (PAN.when: after it), these include loans the panel already holds (PAN.units: the same and new units), all loans share the calendar month (PAN.calendar: shared), the default month is recorded (ORDER.order) and 1999-2026 holds many windows (ORDER.windows); open: the time key (default month, not disposition month, so that a window is not filled with quick resolutions) and the gap: defaults of the last years before the cutoff are partly unresolved, and keeping only the resolved ones leans the newest windows to quick, cheaper dispositions (SPLIT-9, SPLIT-10); the 2008-2012 crisis holds most credit events, so the windows may hold very different numbers of rows (SPLIT-14).
- Siblings and duplicates: `freddie_mac_single_family_default` (`TBD -> Yes`, priority 3; same release, default at origination: a distinct task, PROV-7); `fannie_mae_single_family_loan_performance` (`TBD -> Yes`, priority 1, DF: Suspended; the other agency's release, with a release of actual-loss data per its source links: another source of the same task, PROV-4 does not apply, the curator chooses); `lgd` (`No`, `Not Representative`; the textbook LGD file this record was created to replace, CC 2026-10-26); `mortgage` (`Yes`, a loan-quarter status panel, another task); `lending_club` (PD; Baesens et al.'s LGD2 is built from LendingClub recoveries, 5,627 loans). External collections: none found (OpenML, the TabPFNCredit repository, a credit-scoring dataset catalogue that lists the release with a D180 target only).
- Better data: none newer or larger for single-family LGD (data scout, 2026-11-30): `fannie_mae_single_family_loan_performance` is the other agency's file for the same task (already named above); `fannie_mae_multifamily_loan_performance_lgd` (screened `TBD -> 2nd Tier`) carries a ready lifetime net credit loss but for multifamily loans with few credit events, another population; `prosper_loan_data` and `bondora_p2p_loan_default` give LGD on unsecured P2P loans, another collateral. Not public, not proposed: Moody's URD, Global Credit Data, European DataWarehouse.
- Papers and pages: Freddie Mac's dataset page and General User Guide (read 2026-11-30); Baesens et al. 2026, Tabular Foundation Models for Credit Risk Prediction (arXiv 2605.18147), LGD1; the many LGD papers on this release (not read).
- Metric: none from the source (a data release, no task); Baesens et al. 2026 report twelve regression metrics and rank the LGD methods on R² (one ranked criterion among several reported); on one test set R² orders models as RMSE does, so the fallback `rmse` (MET-1, MET-5, MET-8); inputs none.
- Risks for /add-dataset: the target is our construction: the denominator (Zero Balance Removal UPB or the UPB at default), whether modification costs and delinquent interest count, clipping or keeping gains and losses above 100% (LGD1 clips to [0, 1]), and leaving out defect settlements (code 96, null Actual Loss) (USE-5); the prediction point is the default month: only origination fields and the state at default (current UPB, loan age, delinquency, modification flag, ELTV, only "for April 2017 and following periods") enter, nothing from the months between default and disposition (net sales proceeds, expenses, recoveries, zero-balance date: LEAK-10); loans that cured or prepaid after a default carry no loss (a selection by the outcome if the task is 'loss given disposition'; the definition says which, USE-5); unresolved recent defaults (SPLIT-9); the join of millions of monthly rows per vintage (subsample by vintage or use the sample files); ELTV comes from Freddie Mac's own AVM, whose "enhancements ... may also impact the estimated value" (a possible `Features: Revised Later`, to check); the terms: no derived products to third parties without a separate licence (the note below), so only a recipe can ship (EV-4).
- Priority: gap 0 (finance 18 accepted, regression and temporal not thin), use case + (the publisher names investors and credit-performance models; LGD at default is a standard regulatory model), source + (the agency's release with a user guide and a published Actual Loss formula), shape + (tens of thousands of disposed loans or more over 27 vintages, mixed types), risk - (a target and prediction point to define, a large monthly join, unresolved recent defaults).

Created on 2026-10-26 at Lennart's ask (lgd, REVIEW issue 10): "retire it, and create a record for the better LGD source please". A real source for the loss-given-default task the textbook lgd file could not stand for. Not screened yet.

CC (2026-10-26, Lennart): create a record for the better LGD source.

**Note (AI, 2026-10-26):** facts gathered for screening (records_research run of 2026-10-26):
- Data: about 56 million US single-family mortgages originated from 1999 to March 2026 (Standard and Non-Standard); release 47 (2026-07-29) holds 49.21M Standard loans; a monthly performance file per loan. Free registration on Freddie Mac's Clarity portal; a random sample of 50,000 loans per vintage.
- Loss fields per disposed loan: Zero Balance Code (02 third-party sale, 03 short sale or charge-off, 09 REO disposition, 15 whole-loan sale), its effective date and the due date of the last paid installment, Net Sales Proceeds, MI and non-MI recoveries, expenses (legal, maintenance and preservation, taxes and insurance, other), Zero Balance Removal UPB, delinquent accrued interest, Estimated LTV (from April 2017), and Actual Loss, empty for loans disposed in the 3 months before the cutoff.
- Task: LGD = Actual Loss / Zero Balance Removal UPB for the loans with codes 02, 03, 09 or 15 and no defect settlement, predicted at default (90 or 180 days past due) from the origination fields and the state at default (UPB, ELTV, loan age, modification, mortgage insurance); split by default date, leaving out recent defaults not yet resolved (the target would lean to quick resolutions).
- Terms (fre_terms_conditions_sflld.pdf): internal research use; no making the data or derived products available to third parties without a separate licence; published research may not let anyone recreate the data. Only a definition could ship, built by each user from their own download.
- Alternative: Fannie Mae's Single-Family Loan Performance Data (registration, internal use only), with more detailed loss components but no ready actual-loss field.

**Assessment (AI, 2026-10-31):** better data: the data-scouting run of 2026-10-30/31 found better data for the same task: `fannie_mae_single_family_loan_performance` (TBD -> Yes, priority 4). Each is screened in its own record; this record's verdict stays the curator's.
