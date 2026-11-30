---
unique_name: fannie_mae_multifamily_loan_performance_lgd
name: 'Fannie Mae Multifamily Loan Performance Data: loss given default'
checked_by:
- AI (UNVERIFIED)
suggestion: TBD -> 2nd Tier
priority: 1
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Target: Revised Later'
- 'Entities: Recur'
- Panel Data
original_source: Company
year: '2019'
collection_period: 2000-2026
domain: finance
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://capitalmarkets.fanniemae.com/credit-risk-transfer/multifamily-credit-risk-transfer/multifamily-loan-performance-data
- https://datadynamics.fanniemae.com/data-dynamics/
needs_review:
- ai_unverified
type_adapter_id: curation-record-v1
---

## Comments

**⚠️ AI-FILLED — UNVERIFIED. The suggestion, metadata, and notes below were drafted by an AI assistant from the source's pages and papers (and, where the block says so, a preview of the files), NOT from building the data. A human must verify everything before relying on it.**

**Screening (AI, 2026-11-30):** `TBD -> 2nd Tier`, priority 1: a real lifetime net credit loss per Fannie Mae multifamily loan with a credit event, documented by the publisher, but the credit events are few (likely hundreds of 73,000 loans), the losses are revised in later releases, and the terms bar redistribution of the data; a multifamily loss task beside the single-family LGD of `freddie_mac_single_family_lgd`, not better data for it.
- Source: Fannie Mae, Multifamily Loan Performance Data (MFLPD), on its Data Dynamics platform (free registration). As published (dataset page, archived 2026-07-29; the live page answers 403): "Multifamily loans acquired on or after January 1, 2000, through March 31, 2026, representing over 89% of acquisitions in the period", "over 73,000 loans"; DUS, non-DUS from active lenders, bulk deliveries and credit facilities included; a Main File, "a CSV file that contains 62 data attributes", with "a record for each month" per loan ("Reporting Period Date"), and a Historical Annual DSCR file (3 attributes, joined by loan number); "loss data is only populated for loans that have a credit event and gains/losses". Credit events: REO (foreclosures, deeds-in-lieu) and non-REO (note sales, third-party sales, discounted payoffs, short sales); the Lifetime Net Credit Loss Amount is the balances charged off in a liquidation event plus foregone interest and costs, gains reported negative, updated in later releases; three loss-sharing types (pari passu: the lender bears 33.33%) (Credit Events and Loss Sharing quick reference guide, as quoted by search results; the PDF answers 403). Updated quarterly; first population through 2018-12-31, so first released in 2019 (a best guess from a 2019 Fannie Mae presentation). Terms: users must accept Terms and Conditions which "prohibits the user from distributing data to third parties or using it in support of external commercial purposes without the express written consent of Fannie Mae" (no criterion, EV-4; only a definition could ship, built from each user's download).
- Use case: a credit-risk-transfer investor (MCAS, CIRT) or the guarantor, when a multifamily loan defaults (or reaches its credit event), estimates the loss to reserve or price; the page says the data "is designed to give market participants information that can be used to further analyze our loan performance history" and names no task; fit approximate: the target is ours to build (net loss over UPB at the credit event), the prediction point (at 60+ days delinquency, before the resolution type is known, or at the credit event) is ours to choose, and whether the loss is before or after the DUS lender's share is to be read in the guide. Collection: loan-months 2000-2026 on a shared monthly calendar; the loss arrives after the credit event, after a varying delay, and is revised in later releases; type `Panel Data`.
- Split: leaf L-ORDER.windows (Temporal, windows on the time key) because the model meets defaults after the data (PAN.when: after it), of loans the panel holds (PAN.units: the same units), on a shared monthly calendar (PAN.calendar), with the credit-event date as time key (ORDER.order); open: whether the few credit events give three test windows of enough losses (ORDER.windows, SPLIT-14; likely bunched after 2008), else a person's exception (L-ORDER.exception) or the forced step; recent events whose loss is still revised need a gap (SPLIT-9, SPLIT-10).
- Siblings and duplicates: `freddie_mac_single_family_lgd` (Freddie Mac single-family LGD, millions of loans and far more losses; another publisher and collateral, PROV-4), `fannie_mae_single_family_loan_performance` (`TBD -> Yes`, DF: Suspended for its terms; the same publisher's single-family release, another task) and `freddie_mac_single_family_default` (default at origination); `lgd` (`No`, the textbook file); `mortgage` (`Yes`, a loan-period default panel). No multifamily record (`grep -il multifamily`). External collections: none found.
- Better data: none found for multifamily losses; the closest sibling source is Freddie Mac's Multifamily Loan Performance Database (https://mf.freddiemac.com/investors/data; loans funded from 1994, performance through 2024 Q4 per its data dictionary, REO sale dates and losses, internal-research licence), the other agency's equivalent: its own record if wanted, not checked for event counts.
- Papers and pages: the MFLPD page (archived 2026-07-29); Issler, Mathew and Wallace, LBNL working paper 2020-11-03 ("Multi-family Mortgage Default Risk Associated with Energy Inefficiency: Fannie Mae Securitized Loans"), Section 2: of 26,500 loans "only 165 loans entered into a defaulted state" (60+ days delinquent), and the "overall default rate in the data was closer to 1%"; a 2025 University of Florida study of the 2000-2024 data (nearly 69,000 loans, 4.9 million loan-months, peak default rate about 0.6%; a news piece, not a paper). None models the loss.
- Metric: none found (no competition; Fannie Mae publishes data, not a task), so the fallback `rmse` (MET-1, MET-8); inputs none.
- Risks for /add-dataset: the number of loans with a credit event and a final loss is not known before the download (a 1% default rate on 73,000 loans gives about 700 defaults, fewer credit events; TP-5, SPLIT-14); losses of recent events are revised in later releases (pin one release, gap the newest events); the target's denominator and the lender's share are to be read in the guide (USE-5); keep only fields known at the prediction point: origination fields, the monthly UPB, DSCR and delinquency up to that month (drop the credit-event type, liquidation and loss fields when predicting before the event; LEAK-10); the monthly file joins to the DSCR file by loan number; registration and no-redistribution terms (EV-4, a note).
- Priority: gap 0 (finance, regression and temporal not thin), use case 0 (the publisher names market participants and no decision), source + (Fannie Mae's glossary, file layout, credit-loss guide and FAQ), shape 0 (73,000 loans but likely hundreds of losses), risk - (few events, revised losses, a target of our construction).

Found as better data for `freddie_mac_single_family_lgd` by the data scout of the 2026-11-30 screening: multifamily loans acquired since 2000 with a lifetime net credit loss per loan with a credit event.
