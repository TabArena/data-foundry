---
unique_name: freddie_mac_single_family_lgd
name: 'Freddie Mac Single-Family Loan-Level Dataset: loss severity given a credit event'
checked_by:
- AI (UNVERIFIED)
- Andrej
suggestion: TBD -> Yes
priority: 2
tags:
- AI-Filled (Verify)
- 'Samples: Over Time'
- 'Time: Dated'
- 'Target: Varying Delay'
- 'Entities: Recur'
- Panel Data
- 'Target: Revised Later'
- Non-IID (Temporal)
original_source: Company
year: '2026'
collection_period: 1999-2026
domain: finance
required_split:
- Temporal (NON-IID)
problem_type: Regression
original_data_state: Database (or multiple to-be-joined tables)
source_links:
- https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset
- https://www.freddiemac.com/fmac-resources/research/pdf/user_guide.pdf
- https://arxiv.org/abs/2605.18147
- https://github.com/andreasgoethals/TabPFNCredit
v2_path: datasets/_dev/tabarena-v0pt2/freddie_mac_single_family_lgd/dataset.py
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

**Assessment (AI, 2026-12-16):** review panel (full): ship after changes; disputed: USE-8 and USE-9 with selection.md's "no marker when" clause (the rename to loss severity given a credit event, direct and without `Selection Bias`, issue 2), SPLIT-10 (a gap on top of the per-row loss-disclosure filter, settled by the rule as Andrej rewrote it on 2026-12-04), USE-5 and MET-15 (the denominator and its floor, settled by the mediator's experiment: the balance at default with a $1,000 floor on it, issue 7), MET-1 and MET-10 (the dollar weight, issue 8); for the curator: issues 2-10 and H. Priority 2: gap 0, use case 0, source +, shape +, risk - (gap: finance, regression and the temporal regime are not thin among the 144 accepted definitions; use case: the holder's reserve, capital and risk-transfer pricing are named, but the fit is approximate until issue 2 renames the task; source: Freddie Mac's General User Guide documents every field and the Actual Loss formula, which rebuilds to the cent; shape: 19,141 loans, 41 mixed inputs, nine yearly windows; risk: the population and the denominator are open (issues 2 and 7), and `fannie_mae_single_family_loan_performance` is better data for the same task, screened as its own record).

CC (2026-12-17, Andrej): apply the review's recommendations (issues 2-8, 10, 11 and the windows) and add the HPI-updated LTV.
- Issue 2 A: loss severity given a credit event, fit direct, no `Selection Bias`; issue 3 C: winsorised to [-1, 2]; issue 4 B: the 600 REO-acquisition rows dropped (587,200 rows); issues 5 A and 6 A: the missing-in-test warning accepted; 7 A, 8 A, 11 A: no change; 10 B: the ELTV note; H: yearly windows 2014-2022 signed off.
- `mtm_ltv_at_default` added from FHFA's ZIP and state indexes (a new `part` source); its revision is issue 12.

CC (2026-12-17, Andrej): verdict ship; every review issue resolved.

CC (2026-12-17, Andrej): drop the HPI LTV column (issue 12 C): on the three windows it cost 0.003 RMSE.

CC (2026-12-17, Andrej): use 3 windows spread over 2014, 2018 and 2022 (the target for 587,200 rows is 3 splits, not the sample files' 9; Horizon, F).

CC (2026-12-17, Andrej): the declared horizon (one-year windows 2014, 2018 and 2022 on the default month, each training on the losses disclosed before the window starts, no further gap, history from 1999; Horizon, F) is checked.

CC (2026-12-16, Andrej): the task uses the full Standard Dataset of release 48 (review issue 9, B), not the sample files: the newest windows need more than the sample's 97-220 losses. The definition moves to the quarterly files once they are downloaded.

**Assessment (AI, 2026-12-17):** rebuilt on the full Standard Dataset of release 48 (issue 9 B, implemented): 587,800 loans instead of 19,141, the same 41 inputs and nine yearly windows, now 3,213-29,876 test rows each; `dataset check` 0 errors and the one warning of issues 5 and 6; the open issues' numbers are measured again on the full data. Priority 2 unchanged: shape + (the windows are now large), risk - (the population and the target's tail stay open: 1,205 rows outside [-2, 2] carry 70% of the squared error in the 2022 window, issue 3).

**Assessment (AI, 2026-12-17):** Andrej's decisions applied (issues 2-8, 10, 11, H) and the HPI-updated LTV added: 587,200 rows, 42 inputs, LightGBM RMSE 0.333 against 0.413 (R² 0.25) on the winsorised target; `dataset check` 0 errors. Priority 2 unchanged; the one open item is the FHFA revision of issue 12. Later the same day, on Andrej's changes, three test windows (2014, 2018, 2022) instead of nine and the HPI-updated LTV dropped (issue 12 C): 41 inputs, RMSE 0.346 against 0.406 (R² 0.18); nothing open but the verdict.

**Note (AI, 2026-12-17):** how published loss-severity work on this release defines the task, read in full: An & Cordell 2017, "Regime Shift and the Post-Crisis World of Mortgage Loss Severities" (Federal Reserve Bank of Philadelphia WP 17-08, https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2017/wp17-08.pdf); An & Cordell 2019/2020, "Mortgage Loss Severities: What Keeps Them So High?" (WP 19-19 and 20-37, https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2020/wp20-37.pdf); Tang 2026, "Essays on LGD Models for Residential Mortgage Loan" (PhD thesis, Massey University, https://mro.massey.ac.nz/server/api/core/bitstreams/a4c7b025-815e-4e0a-9d98-7c41ce6c27b4/content). Not readable: the Urban Institute brief "Loss Severity on Residential Mortgages: Evidence from Freddie Mac's Newest Data" (the site refuses automated access). Starosta 2021 (EJOR 292(3), "Loss given default decomposition using mixture distributions of in-default events") uses two datasets of a European bank, not this release.
- Population: liquidated loans with repurchases excluded (An & Cordell: 339,217 Freddie Mac loans; 898,220 Freddie Mac and Fannie Mae loans, with a Heckman correction for which defaults reach liquidation); Tang: uncured defaults including note and reperforming sales (essay 1), every resolution with cures at LGD 0 (essay 2).
- Numerator: each rebuilds the loss from the components, none uses the Actual Loss field; An & Cordell 2017 add their own carrying cost, An & Cordell 2020 leave out MI recoveries and carrying costs, Tang leaves out the accrued interest ("Following Goodman & Zhu (2015), we do not consider interest accrued during delinquency").
- Denominator: "the UPB at liquidation" (An & Cordell, all versions); Tang: EAD = max(balance at default, balance before the collateral sale), modifications added.
- Tail: An & Cordell drop "those with extremely high loss severity" (range -13% to 122% in 2017); Tang caps the target for training only and scores the raw values ("capped and floored ... for modelling but preserved for out of sample calculations").
- Evaluation: An & Cordell explain severity in sample, with liquidation-time inputs, and test once out of time (liquidations to 2011, tested 2012-2015); Tang predicts with RMSE and R² on a random 30% hold-out and on yearly out-of-time windows by default date (2007-2017), out-of-time R² 0.25-0.43, but essay 1 also uses inputs from the liquidation. Every study uses a mark-to-market LTV from a house-price index.

## Review

**Outcome:** added. 587,200 mortgages of Freddie Mac's release-48 Standard Dataset (every fixed-rate loan it acquired from 1999) that went 90 days past due in 1999-2022 and were disposed of in a credit event; the task is loss severity given a credit event (issue 2 A), 41 inputs at the default month; target Actual Loss over the balance removed at disposition, winsorised to [-1, 2] (issues 3 C, 7 A, 11 A); the default years 2014, 2018 and 2022 as test windows with 29,821, 10,891 and 3,237 test rows (H, Andrej's change); unweighted rmse (issue 8 A). Every review issue is decided and applied (2026-12-17); an FHFA house-price-indexed LTV was added and dropped again (issue 12 C); `dataset check` 0 errors, 0 warnings. Validity: no leak found by five agents; ELTV's possible AVM revision is a kept potential leak (issue 10); the release-end cut at 2022 leaves 12.5% of that year open in the sample files. Value: LightGBM RMSE 0.346 against 0.406 for the training mean over the three windows (R² 0.18; three seeds, seed SD 0.0005). Quality: the year is 2026 (the pinned release), Actual Loss rebuilds from its components to the cent on all 19,681 disclosed losses of the sample files. Andrej's verdict (2026-12-17): ship. Not built as a container.

**Main points:** none open: every issue is decided and applied, and Andrej's verdict is ship (2026-12-17).

**Record judgment:** valid, a real US mortgage loss task built from the agency's loan-level release and its documented Actual Loss. Filled where the record was empty: `required_split` `Temporal (NON-IID)` and the tag `Non-IID (Temporal)`, the definition's regime; added the collection tag `Target: Revised Later` (the user guide: trailing expenses and recoveries "will be updated in subsequent data refreshes", and 40,004 credit events lose their loss to a defect found later). `year` (2026, the pinned release), `original_source` (`Company`, the schema's `Other`), `problem_type`, `domain` and `collection_period` agree with the definition. The record's name says "loss severity given a credit event" since issue 2 A (2026-12-17); no `Selection Bias`, by selection.md's clause for a label that exists only for the selected rows.

**Horizon:**

* **Verdict:** keep yearly windows on the default month, 2014 to 2022, each trained on the defaults whose loss was disclosed before the window starts, with no further gap (medium confidence: the annual cadence is assumed, the source names none).
* **Length:** one calendar year of default months per window, the cadence of an annual LGD model refit or review. The source is silent; the outside basis is the Capital Requirements Regulation, Art. 179(1)(c) (internal estimates reviewed at least annually)[^h12]. On the full data, quarterly windows (reserve updates) hold 668-2,159 rows in 2020-2022 and half-years 1,422-5,503 in 2018-2022, so the size no longer rules them out (under the 33-row minimum[^h14] only in the sample files); the annual cadence stays the reason for one year.
* **Gap:** per row, no further gap. A default trains a window only if its loss was disclosed before the window starts: the zero-balance month plus three months (the FAQ's "populated after a 90-day lag", confirmed in release 48: losses filled up to zero-balance month March 2026, null from April to July 2026). Default to disclosure takes a median of 15-25 months, p90 up to 53. Training only on the rows whose outcome is known by the window's start meets the rule without a further gap, as the rule reads after Andrej's rewrite of 2026-12-04[^h10]. The side effect is stated in the splits comment: the defaults of the year or two before a window train only when they were disposed fast and cheaply. The critic's measurement, repeated on the full data: defaults of the months before each window that the filter admits against all of them as read in 2026 (mean LGD):

  | Window | Last 12 months: kept / mean all → kept | Last 24 months: kept / mean all → kept | Last 24 months as share of the train side |
  |---|---|---|---|
  | 2014 | 10.3% / 0.464 → 0.289 | 35.1% / 0.465 → 0.363 | 9.6% |
  | 2016 | 6.5% / 0.449 → 0.340 | 30.4% / 0.459 → 0.396 | 3.4% |
  | 2019 | 5.1% / 0.371 → 0.254 | 27.3% / 0.382 → 0.316 | 1.2% |
  | 2021 | 1.2% / 0.272 → 0.197 | 18.2% / 0.295 → 0.297 | 0.5% |
  | 2022 | 12.9% / 0.289 → 0.030 | 14.3% / 0.277 → 0.135 | 0.3% |

  These are the losses a holder refitting at the window's start has; a gap would remove them, so the model would train on less than the holder knows.
* **Time frame:** the source runs 1999-2026 (originations; performance to June 2026). Ours: default months to December 2022, the newest year mostly resolved at the cutoff (in the sample files 12.5% of its defaults still open; 2023 22%, 2024 54%); a 2023 window would test a year whose complete counterparts lose 10-18% of their rows and move their mean by up to ±0.02 when cut the same way[^h24]. The oldest window is 2014, the oldest whose train side keeps at least half of the rows (61.1%; 2013 would be 49.2%)[^h15]. The windows cover the end of the crisis wave, the calm years 2016-2019 and the COVID forbearance years 2020-2022; every train side holds the crisis years, which a downturn LGD is calibrated on[^h20].
* **Panel:** the blind reviewer and the task gamer, who did not see the loss-disclosure date, asked for a gap of 24-36 months; the split auditor, the advocate and the mediator keep A.
* **Options:**

  | | Option | What it does | Test windows | Pro | Con |
  |---|---|---|---|---|---|
  | A | Yearly 2014-2022 (implemented until 2026-12-17) | one calendar year of default months per window, the per-row disclosure filter, no further gap | 9; 29,876, 22,622, 17,509, 13,707, 10,911, 9,458, 6,892, 3,213, 3,238 rows (2014 to 2022); trains on 61.1-96.8% | the target of 9 splits; every window above the floor; the newest year mostly resolved | the annual cadence is assumed |
  | B | Yearly 2015-2023 | `LAST_DEFAULT_MONTH` December 2023 | 9; as A from 2015, and 4,060 rows in 2023; trains on 70.3-97.4% | one more recent year | the newest window 22% open in the sample files; a mean shift up to ±0.02 |
  | C | Two-year windows 2013-2022 | five windows of two default years | 5; 68,639, 40,131, 24,618, 16,350, 6,451 rows (oldest first); trains on 49.2-95.8% | larger windows | under the target of 9; the oldest window under half (an exception) |
  | D | Half-year windows 2018-2022 | ten half-years, 2018H1 to 2022H2 | 10; 1,422-5,503 rows each; trains on 89.1-97.8% | a finer cadence | drops 2014-2017 |
  | F | Yearly 2014, 2018 and 2022 (implemented) | three calendar years spread over the history, the per-row disclosure filter, no further gap | 3; 29,821, 10,891 and 3,237 rows; trains on 61.1%, 89.1%, 96.8% | the count SPLIT-33 gives an IID split of 587,200 rows (one repeat of 3 folds); the end of the crisis, the calm years and the COVID years each tested | the default years in between are tested in no window |
  | E | A with a three-month snapshot gap | train only on losses known at the train side's end (`label_known_by="train_end"`) | 9; as A; trains on 58.6-96.6% | the position of a user of the public files | the holder needs none; the 2014 window falls to 58.6% |

* **Recommendation:** A: the newest mostly resolved year, one window per year at the annual cadence, the target count, and every window above the floor; B buys one recent year at a larger truncation tilt, C has fewer windows and the oldest under half, D loses 2014-2017 (on the full data every half-year holds over 1,400 rows), E fits another actor. **Decision:** sign off A, or change to B, C, D or E?

**Andrej (2026-12-16, discuss):** measure the training starts from 2005 and 2008.

**Answer (AI, 2026-12-16):** the training start does not change the model's score: starting the history in 2005 or 2008 instead of 1999 moves the mean RMSE by less than the seed noise; only a constant (mean-only) model gets worse.

- Setup: the same nine test windows and test rows; each start keeps only the training rows whose default month is at or after it, after the loss-disclosure filter; LightGBM with row subsampling, 300 trees, 5 seeds; the training share is counted over all rows of the frame, as the floor check counts it.

| Training history | Mean RMSE (seed SD) | Δ RMSE vs 1999 (range over windows) | Windows better | Mean R² | Mean dummy RMSE | Training share, 2014 window |
|---|---|---|---|---|---|---|
| From 1999 (implemented) | 0.3594 (0.0014) | | | 0.230 | 0.4381 | 61.7% |
| From 2005 | 0.3597 (0.0005) | +0.0003 (-0.003 to +0.003) | 4 of 9 | 0.229 | 0.4427 | 56.8% |
| From 2008 | 0.3602 (0.0008) | +0.0008 (-0.007 to +0.007) | 3 of 9 | 0.226 | 0.4454 | 51.8% |

- The seed SD of a paired difference is about 0.002, and the per-window seed SD reaches 0.007 in the 2021 and 2022 windows (97-109 test rows); every difference above lies within it.
- What each start removes:

| Default years | Rows | Mean LGD |
|---|---|---|
| 1999-2004 (removed from 2005) | 939 | 0.225 |
| 2005-2007 (also removed from 2008) | 970 | 0.381 |
| 2008-2013 (kept by every start) | 13,546 | 0.536 |
| 2014-2022 (the test years) | 3,686 | 0.408 |

- The dummy's RMSE rises in all nine windows under both later starts (+0.005 and +0.007), because dropping the low-loss early defaults raises the training mean (0.47-0.50 to 0.49-0.52) further above the test years (0.24-0.48); the model's errors do not show it.
- Every window stays above half its rows for training under all three starts; from 2008 the 2014 window sits 1.8 points above the floor.
- So the scores give no reason to cut the history, and they may not decide it on their own[^hs1]; the window options above and their recommendation are unchanged.

[^hs1]: **SPLIT-21**: the history is not chosen on window scores; **SPLIT-20** (Should): a refit trains on the history it would have, with breaks checked; **SPLIT-14** (Must): each window trains on at least half of the data.

**Answer (AI, 2026-12-17):** the same measurement on the full data gives the same answer: the training start moves the mean RMSE by at most 0.0005, about one seed SD of a paired difference.

| Training history | Mean RMSE (seed SD) | Δ RMSE vs 1999 (range over windows) | Windows better | Mean R² | Mean dummy RMSE | Training share, 2014 window |
|---|---|---|---|---|---|---|
| From 1999 (implemented) | 0.4281 (0.0003) | | | 0.225 | 0.5005 | 61.1% |
| From 2005 | 0.4277 (0.0003) | -0.0005 (-0.004 to +0.002) | 6 of 9 | 0.226 | 0.5035 | 56.7% |
| From 2008 | 0.4286 (0.0003) | +0.0004 (-0.003 to +0.005) | 5 of 9 | 0.223 | 0.5064 | 50.4% |

- The seed SD of a paired difference is 0.0005; the per-window seed SD is at most 0.003, in the 2021 and 2022 windows.
- The dummy's RMSE rises under both later starts again (+0.003 and +0.006); from 2008 the 2014 window sits 0.4 points above the floor.
- The scores give no reason to cut the history; the recommendation A is unchanged.

**Andrej (2026-12-17, change):** use 3 windows spread over 2014, 2018 and 2022 (asked why the target is 9 splits with 587k rows: 9 was the target of the sample files; at 587,200 rows SPLIT-33 gives an IID split one repeat of 3 folds, so SPLIT-15's target is 3).

**Resolved (2026-12-17, Andrej):** F: `TemporalSplits(window=1, unit="years", cutoffs=(2014, 2018, 2022))`, each trained on the losses disclosed before the window starts, no further gap; 29,821, 10,891 and 3,237 test rows; trains on 61.1%, 89.1%, 96.8%. Over these windows LightGBM scores RMSE 0.349 against 0.406 for the training mean (R² 0.16).

**Notes for the AI:** A is `Temporal(on="default_month", splits=TemporalSplits(window=1, unit="years", n_windows=9), label_known_on="loss_known_month")` with `LAST_DEFAULT_MONTH = 2022-12-01`. On A, as sf_permit_time: save the ids of the 14 defaults of 2022 still open at the June 2026 cutoff in the notes and re-read their losses in the next release. B: `LAST_DEFAULT_MONTH = 2023-12-01`. C: `window=2, n_windows=5` and the SPLIT-14 exception for 2013-2014 recorded as a CC line. D: `window=6, unit="months", n_windows=10`. E: add `label_known_by="train_end"` with a three-month gap. On any change rewrite `splits_comment` and `task_summary.split`, and re-run `dataset check`, `dataset windows` and the task probe.

[^h12]: **SPLIT-12** (Should): the horizon is a human judgment from the source (how far ahead the actor predicts, the refit cadence); the curator signs off the horizon and the test windows of every new temporal dataset.
[^h14]: **SPLIT-14** (Must): at least 3 windows, each training on at least half of the data (an exception down to 30% is the curator's); every test window holds at least 33 rows.
[^h10]: **SPLIT-10** (Should on main; Must as rewritten by Andrej on 2026-12-04, "train as deployed", a draft rule not yet merged): train on the rows whose outcome is known by the window's start; "Training only on the rows whose outcome is known by the window's start ... meets the rule without a further gap."
[^h24]: **LEAK-24** (Must): a target right-censored in the newest periods is cut where follow-up is complete. **SPLIT-9** (Must): a training row whose label was not known at the prediction point and tells a test row's outcome is not in train.
[^h15]: **SPLIT-15** (Must for the newest window, Should for the others): the newest window is always tested; walking back needs a reason (here the half floor).
[^h20]: **SPLIT-20** (Should): the history a refit would train on, with breaks checked; **SPLIT-21**: the history is not chosen on window scores.

**Issues for Andrej:**

1. **Download the Freddie Mac sample files?**

   * **Problem:**
     - The Single-Family Loan-Level Dataset is downloaded only after a free registration and sign-in to Clarity, so the definition was written from the user guide and the file layout without any file in hand.
     - Every count, distribution and probe the other issues need comes from the data, so nothing below can be measured before the download.
   * **Background:**
     - Register at https://capitalmarkets.freddiemac.com/clarity and accept the terms of the Single-Family Loan-Level Dataset; the Data Download page (https://claritydownload.fmapps.freddiemac.com/CRT/#/sflld) lists the Standard Dataset's sample files, one zip per origination year, `sample_1999.zip` to `sample_2026.zip`.
     - Unzipped into the warehouse folder `freddie_mac_single_family_lgd/`, each gives `sample_orig_YYYY.txt` (origination) and `sample_perf_YYYY.txt` (monthly performance), pipe-delimited, without a header; a sample is 50,000 loans drawn at random per full origination year.
     - Note the release number, its performance cutoff date and each zip's sha256 for the definition's download description; the sibling `freddie_mac_single_family_default` reads the same files.
   * **Effect on the task:** none until the files are in; the download decides only whether the task can be built and checked.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Sample files (implemented until 2026-12-17) | the definition reads `sample_orig_*.txt` and `sample_perf_*.txt`, 50,000 loans per year | small download; one pass per year; the size Baesens et al.'s 16,002-loan LGD set suggests | a few thousand credit events outside the crisis years |
     | B | Full Standard dataset (implemented, issue 9) | quarterly `historical_data_YYYYQn` files, about 49 million loans | every credit event of 27 years; enough rows for every test window | tens of GB; a long monthly join; the definition's file pattern changes |
     | C | Park the dataset | the record waits, no build | no download work now | the LGD task stays without real data |

     Effort: B changes the file pattern and `_prepare_raw_files` to the quarterly files.
   * **Recommendation:** A: the sample files are enough to build and check the task; B stays open if the windows turn out too thin. **Decision:** A, B or C?

   **Notes for the AI:** once the files are in, fill the download description (release, cutoff, file count, sha256), run the dataset check and resolve the `TODO(verify)` markers in order; then the probes, the review panel and a horizon block.

   **Resolved (2026-12-16, Andrej):** A: the sample files of release 48 were downloaded (28 zips, `sample_1999.zip` to `sample_2026.zip`, 1,375,000 loans, performance cutoff June 2026); the release, the file sizes and each zip's sha256 are in the definition's download description, and the full Standard Dataset stays open as issue 9.

2. **Population: rename the task to loss severity given a credit event, or keep loss given default with an approximate fit?**

   * **Problem:**
     - Freddie Mac computes Actual Loss only for loans disposed of in a credit event, so the 587,800 rows are 27% of the 2,187,233 loans that reached 90 days past due.
     - A holder estimating loss given default for reserves or capital meets every default, cures included, and cannot know at default which loans will be liquidated, so as written the rows are chosen by an outcome after the prediction point and the definition now ships `fit="approximate"`[^i2use8].
     - The same rows are a direct fit for loss severity given a credit event, the severity leg of expected loss = P(liquidation) × severity that rating agencies, credit-risk-transfer pricing and the agencies' loss reports model[^i2use9].
   * **Background:** what became of the loans that ever reached 90 days past due (the full data; the prepared files do not split the loans still open into cured and still delinquent, the sample files did: 12,659 and 2,344 of 65,865):

     | Outcome | Loans |
     |---|---|
     | Credit event with a disclosed loss | 600,188 |
     | Credit event later found defective (loss null) | 39,802 |
     | Credit event, loss not yet disclosed | 1,722 |
     | Defect (code 96) | 56,672 |
     | Prepaid | 796,278 |
     | Sold reperforming (code 16, no loss disclosed) | 177,887 |
     | No zero balance at the cutoff (cured and active, or still delinquent) | 514,684 |
     | All | 2,187,233 |

   * **Consistency:** selection.md marks no `Selection Bias` when "the selection is how the label comes to exist, so every dataset of the task has it"[^i2sel]; under A a severity exists only for a liquidated loan, the same shape. Under B the use case predicts for every default, so the marker applies, as for eryhemato_squamous_disease (approximate, marker).
   * **Panel:** the advocate, the critic and the domain practitioner agree on A; all three wanted `Selection Bias` either way, which the mediator reads against selection.md's clause above.
   * **Literature:** An & Cordell model the same population under the name "loss severity" (liquidated loans, repurchases excluded) and correct for the selection into liquidation; Tang's essay 2 is option C, with a separate cure model (Comments, note of 2026-12-17).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Rename to loss severity given a credit event, fit direct (implemented) | question, use case, row and predicted say severity; rows unchanged; no marker | the quantity rating agencies, CRT pricing and the agencies' loss reports model; Freddie Mac's loss field exists only for these loans | a use case renamed to fit the data, the factor the rule weighs against |
     | B | Keep loss given default, fit approximate (implemented until 2026-12-17) | text as now; the record gets `Selection Bias` | no reframing | a known gap shipped |
     | C | Every 90-day default, cures and prepayments at 0 | adds about 1.5 million loans at LGD 0 | the reserve and capital quantity | 0 is false for the 177,887 reperforming sales (losses not disclosed) and for modification costs; 2020 becomes a cure classifier; a two-regime target; a cure definition needed |
     | D | Rename as A, with `Selection Bias` | as A; the record gets the marker | the panel's position; selection.md "the marker stays either way" | the label exists only for the selected rows, the granted-loans clause |

   * **Recommendation:** A, without `Selection Bias` under the clause for a label that exists only for the selected rows; B with the marker if A is rejected; not C. **Decision:** A, B, C or D?

   **Notes for the AI:** on A or D, rewrite `task_summary` (question, use_case, row, predicted, fit_reason) as loss severity given a credit event, set `fit="direct"`, and the record's `name` to "loss severity given a credit event"; on B, add `Selection Bias` to the record's markers (on D too); on C, build the target from `default_outcomes.parquet` with cures, prepayments and reperforming sales at 0, add the Basel cure rule (a new spell within three months of a cure is the same default) and check the `Two-Regime Zeros` tag. Re-run `dataset check` and the task probe on any change.

   **Resolved (2026-12-17, Andrej):** A, as recommended: the task is loss severity given a credit event, `fit="direct"`, no `Selection Bias` (the label exists only for liquidated loans); the question, use case, predicted and fit reason say so, the record's name with them, and the population bullet of the notes names the published studies' same population.

   [^i2use8]: **USE-8** (Must): write how closely the data mirrors the use case; direct when the rows, features, label timing and split mirror it, approximate for a stand-in with a known gap. **LEAK-22** (Must): dropping rows by an event after the prediction point selects the cohort on the future.
   [^i2use9]: **USE-9** (Should; narrows USE-8): before settling on approximate, ask whether the data mirrors another well-defined use case practitioners have; if it does, that is the use case and the fit is direct; weighed against a use case rephrased only to excuse a gap. **USE-5** (Must): predict what the actor would act on.
   [^i2sel]: selection.md, "Selection bias": the marker stays whether the fit is direct or approximate (Lennart, 2026-10-27); "No marker when: the selection is how the label comes to exist, so every dataset of the task has it (only granted loans have a repayment outcome, Andrej 2026-10-15)".

3. **Target scale: keep the loss ratio raw, or clip it?**

   * **Problem:**
     - In the 2022 window, 48 of the 3,238 test rows (1.5%) lie outside [-2, 2] and give 70% of the training mean's squared error; over the nine windows such rows give a third of it (10% in 2014, 34-43% in 2018-2021), so the newest windows' RMSE ranks models mostly on a few dozen loans.
     - The target is kept as published, from -23.13 to 34.42: 4.0% of the rows are below 0 (sales above the balance), 8.0% above 1 (carry and disposition costs above the balance) and 1,205 outside [-2, 2]; the extreme rows are small balances (removal balance median $12,990 for |LGD| > 3).
     - The rows outside [0, 1] give 63% of the training mean's squared error on average; Baesens et al. 2026 clip to [0, 1] (their LGD1).
   * **Experiments:** mean over the nine shipped windows, untuned LightGBM, one seed, RMSE (lower is better) on each target; skill = 1 − LightGBM RMSE / training-mean RMSE:

     | Target | Training-mean RMSE | LightGBM RMSE | R² | Skill | Squared error of the training mean from rows outside [-2, 2] |
     |---|---|---|---|---|---|
     | Raw, removal balance (implemented) | 0.501 | 0.429 | 0.224 | 14% | 33% (70% in 2022) |
     | Winsorised to [-1, 2] | 0.413 | 0.333 | 0.254 | 19% | 0 |
     | Clipped to [0, 1] | 0.339 | 0.261 | 0.246 | 23% | 0 |

   * **Effect on the task:** the balance at default as denominator (issue 7) leaves the tail as it is (-23.13 to 30.29, 1,156 rows outside [-2, 2]); clipping hides the losses above the balance, which a reserve most underestimates, and the gains on sale; keeping them lets a few rows weigh heavily in each window's score. Freddie Mac applies no cap, so no published cap is undone either way[^i3leak26].
   * **Literature:** An & Cordell drop the extreme rows; Tang caps the target for training only and scores the raw values, a choice a model can make on any of the options here; Baesens et al. 2026 clip to [0, 1] (Comments, note of 2026-12-17).
   * **Panel:** the domain practitioner, the advocate and the critic keep the raw values (reserves need the mean; the tails are real); the blind reviewer asks for a clip or a robust metric; the task gamer's training on [-1, 2] gained 0.003 on the sample files.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Raw (implemented until 2026-12-17) | the ratio as computed | the loss as published; the mean a reserve needs | 1.5% of the rows set 70% of the newest window's error |
     | B | Clip to [0, 1] | bounded at 0 and 1 | the bounds most LGD models use | hides real gains and losses above the balance |
     | C | Winsorise at [-1, 2] (implemented) | values below -1 set to -1, above 2 to 2 (1,324 rows changed: 149 below -1, 1,175 above 2) | keeps gains and losses above the balance up to a doubling; no row sets a window's score | the bounds are our choice |

   * **Recommendation:** C (changed from A on the full data): with the full data the tail decides the newest windows (48 loans give 70% of the 2022 error), while [-1, 2] changes 0.2% of the rows and keeps every gain and every loss up to twice the balance; A if the published ratio should stay untouched; on B, the paper's R² on a [0, 1] target becomes the consistent metric. **Decision:** A, B or C?

   **Notes for the AI:** on B, clip in `_clean` and switch to `Metric.source("r2")` with Baesens et al. 2026 as the source; on C, clip at the chosen bounds and state them in the notes; re-run `dataset check` and the task probe.

   **Resolved (2026-12-17, Andrej):** C, as recommended: `LGD_BOUNDS = (-1, 2)`; on the 587,200 rows after issue 4, 148 rows are set to -1 and 1,175 to 2; mean 0.479, median 0.449; the metric stays `rmse` on the winsorised target.

   [^i3leak26]: **LEAK-26** (Must): a target capped at a maximum in the source is dropped at the cap or the cap is documented (not engaged: the source applies none). **MET-1** (Must): the metric scores the decision of the use case. **MET-3** (Must): the score is on the scale the task means.

4. **Default month: drop the 600 rows whose default month is the REO acquisition?**

   * **Problem:**
     - The default month is the start of the loan's last spell of 90 or more days past due before its disposition: 144,015 of the 638,629 credit events with a spell (22.6%) had more than one, a median 23 months apart, and for a liquidated loan the last spell is the default that led to the loss, a choice made knowing the disposition followed (a holder at an earlier, later-cured spell scored a loan that is no row here).
     - 600 rows have no 90-day month before the property became REO, so their default month is the REO month and their delinquency status, the code RA, is stored as 999 in a months-past-due column whose other values run 3-99 (in the sample files 14 of 22 had no other 90-day month, 8 an earlier spell that cured).
     - The 7,353 credit events without any 90-day spell (7,347 of them short sales or charge-offs) are already dropped for the same reason: no default month the holder would see[^i4use7].
   * **Experiments:** dropping the 600 rows moves the mean LightGBM RMSE over the nine windows from 0.4285 to 0.4278 (removal balance) and from 0.4261 to 0.4256 (balance at default), so the change is about the rows' meaning, not the score.
   * **Panel:** the column auditor, the blind reviewer, the advocate and the critic agree on B.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Last spell; REO-acquisition rows kept; no-spell events dropped (implemented until 2026-12-17) | 587,800 rows | no row lost | 999 inside a 3-99 scale; a default month the holder never saw |
     | B | As A, drop the 600 REO-acquisition rows (implemented) | 587,200 rows | the same rule as the 7,353 dropped events; no out-of-scale code | 600 rows fewer |
     | E | Keep the no-spell events | adds about 7,350 rows dated at their last record before disposition | no quick sales lost | a date the holder would not mark as a default |

   * **Recommendation:** B: the 600 rows have no 90-day state the holder saw before REO, the reason the 7,353 are dropped. **Decision:** A, B or E?

   **Notes for the AI:** on B, drop the rows whose delinquency status at default is RA in `_clean` (after `default_state`), state the count in the notes, and remove `REO_ACQUISITION` from the numeric column; re-run `dataset check` and `dataset windows`.

   **Resolved (2026-12-17, Andrej):** B, as recommended: the rows with delinquency status RA in the default month are dropped in `_clean`; 587,200 rows; the delinquency status at default now runs 3-99.

   [^i4use7]: **USE-7** (Must): a row that lacks the input the prediction acts on is no task row: drop it rather than keep it as missing. **CLEAN-11** and **CLEAN-12** (Should): no value outside the column's scale; codes become their meaning.

5. **Disaster and assistance-plan flags: keep them missing before 2014 (accepting the warning that follows), drop them, or read the gap as "no" as before?**

   * **Problem:**
     - The user guide fills the disaster-delinquency and borrower-assistance-plan flags only for January 2014 and later periods, and the definition read their empty values before then as "no" and "none" on 470,374 rows (80%), all on train sides, while every test window holds recorded rows only[^i5leak25].
     - They are now missing before January 2014, a date rule that does not read the label, so `dataset check` warns `splits_feature_missing_in_test`: in the 2016 window they are 97% missing in train and 0% in test.
     - A warning that follows from the change is accepted together with it, and only with Andrej's decision[^i5def].
   * **Consistency:** as MI cancellation before 2015 in this definition and the date-limited fields of prosper_loan_data.
   * **Background:** the other date-limited fields are settled in the definition: MI cancellation is missing before 2015, VantageScore 4.0 (reported only for 2026 originations) is dropped, and ELTV is issue 6.
   * **Effect on the task:** the windows from 2017 on train on a few years of recorded flags; the 2014-2016 windows meet the flags in test after training mostly on missing values.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Missing before 2014, the warning accepted with this decision (implemented) | the flags as recorded; the warning accepted with this reason | no "not recorded" read as "no"; the flags kept for the years they exist | the early windows learn them from few rows |
     | B | Drop the two flags | both columns leave | no warning | loses the COVID forbearance and disaster signal of 2020-2022 |
     | C | Revert to "no" and "none" before 2014 | the earlier fill | no warning | "not recorded" mixed with "no" on 80% of the rows |

   * **Recommendation:** A: the change follows the rule's own clause, and the warning is its direct consequence. **Decision:** A, B or C?

   **Notes for the AI:** on A, accept `splits_feature_missing_in_test` for `disaster_delinquency_at_default` and `borrower_assistance_plan_at_default` in the definition with the reason "not recorded before January 2014 (user guide); missing there; Andrej, <date>, review issue 5"; ELTV's acceptance follows issue 6. On B, drop both in `_clean`; on C, remove `NOT_RECORDED_BEFORE`.

   **Resolved (2026-12-17, Andrej):** A, as recommended: the flags stay missing before January 2014 (470,097 rows after issue 4), and `splits_feature_missing_in_test` is accepted in the definition with this reason.

   [^i5leak25]: **LEAK-25** (Must): "no event" mixed with "not recorded" is a censoring bias, unless the recording process is recovered, which includes unrecorded rows located by a rule that does not read the label.
   [^i5def]: definitions.md: a definition accepts `splits_feature_missing_in_test` only with the curator's decision.

6. **ELTV: keep it (accepting the missing-in-test warning that follows), or drop it?**

   * **Problem:**
     - Freddie Mac's estimated current LTV is not available before April 2017 and filled on 79% of the rows defaulting since, so it is missing on 94% of the rows: the 2014-2017 windows train on no value, and the newest train side is 96% missing against 36% in its test window.
   * **Effect on the task:** ELTV is the main severity input known at default from 2017; the windows before 2018 meet it in test only.
   * **Consistency:** lending_club dropped fields no window could learn; fremtpl2 kept a factor later windows learn[^i6prec]; here the 2018-2022 train sides hold ELTV values, the fremtpl2 fact.
   * **Panel:** the advocate, the critic and the precedent checker agree on A; the domain practitioner names a house-price-indexed LTV as the input he would add, an outside join the definition does not make.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep ELTV, the warning accepted with this decision (implemented) | ELTV stays; the warning is accepted on the fremtpl2 fact | the main severity input known at default; later windows learn it | four windows test a column their model never saw |
     | B | Drop ELTV | the column leaves | no column a refit cannot learn | loses the strongest input of the 2017-2022 defaults |

   * **Recommendation:** A. **Decision:** A or B?

   **Notes for the AI:** on A, accept `splits_feature_missing_in_test` for `eltv_at_default` with the reason "filled only from April 2017; later windows learn it from earlier rows (as fremtpl2); Andrej, <date>, review issue 6". On B drop the column.

   **Resolved (2026-12-17, Andrej):** A, as recommended: ELTV stays and the warning is accepted together with issue 5's. The house-price-indexed LTV the domain practitioner asked for is now added as its own column, `mtm_ltv_at_default`, filled on every default year (issue 12).

   [^i6prec]: lending_club, review issue 3, B (Andrej, 2026-11-11): fields first reported in December 2015 dropped, "no window can learn from them"; fremtpl2 (Andrej, 2026-11-20): "a pricing model meets a factor once it starts being recorded, and block 6's window learns it from block 5".

7. **Denominator: divide the loss by the balance at default instead of the balance removed at disposition?**

   * **Problem:**
     - The target divides Actual Loss by the balance removed at disposition, which is recorded with the outcome; it differs from the balance in the default month by more than 1% on 4.1% of the rows and by more than 0.1 in the target on 758[^i7use5].
     - On the sample files the extremes came from this denominator (-6.46 became -0.87 on the balance at default); on the full data they do not: the range is -23.13 to 34.42 on the removal balance and -23.13 to 30.29 on the balance at default (mean 0.481 against 0.480), with 1,205 and 1,156 rows outside [-2, 2]; the tail is issue 3.
     - Either denominator needs a floor: without one, the target on the balance at default reaches 1,313,589, so today's $1,000 floor on the removal balance (237 rows of 2022 or earlier dropped) would become a $1,000 floor on the balance at default, an input known at the prediction point (182 rows dropped; the two floors differ on 55 rows).
   * **Experiments:** mean over the nine shipped windows, untuned LightGBM, one seed, RMSE (lower is better):

     | Target | Rows | Training-mean RMSE | LightGBM RMSE | LightGBM R² | Share of the training mean's squared error from rows outside [0, 1] |
     |---|---|---|---|---|---|
     | Removal balance, floor on the removal balance (implemented) | 587,800 | 0.501 | 0.429 | 0.224 | 0.63 |
     | Balance at default, floor on the balance at default | 587,855 | 0.497 | 0.426 | 0.224 | 0.63 |
     | As above, without the REO-acquisition rows | about 587,250 | 0.498 | 0.426 | 0.225 | 0.63 |

   * **Literature:** An & Cordell divide by "the UPB at liquidation", option A; Tang divides by the balance at default (or the larger balance before the collateral sale), close to option B (Comments, note of 2026-12-17).
   * **Panel:** the domain practitioner proposed the balance at default (loss per dollar of exposure at default); the critic grounded it in the rule on the quantity the actor acts on, and the advocate conceded; both wanted the floor dropped, which the experiment refutes.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Removal balance, $1,000 floor on it (implemented) | `actual_loss / zero_balance_removal_upb` | Freddie Mac's own ratio | a denominator and a row filter on a field recorded at disposition |
     | B | Balance at default, $1,000 floor on it | `actual_loss / current_upb_at_default`; 587,855 rows | the exposure at default the holder knows; no filter on an outcome field | differs from the publisher's ratio on 4.1% of the rows; the tail stays |
     | C | Balance at default, no floor | as B, no floor | no filter at all | the target reaches 1,313,589 |

   * **Recommendation:** A or B, without a preference (changed from B on 2026-12-17): A is the denominator of the most-cited work on this release and Freddie Mac's own ratio, B the exposure the holder knows at default without a filter on an outcome field; on the full data the choice changes the score little (0.429 to 0.426) and leaves the tail to issue 3; not C. **Decision:** A, B or C?

   **Notes for the AI:** on B, set `lgd = actual_loss / current_upb_at_default`, replace `MIN_REMOVAL_UPB` by a $1,000 floor on `current_upb_at_default` (rename the constant, fix its docstring and the "Rows" bullet), keep `zero_balance_removal_upb` out of the features, update `task_summary.predicted` and `changes`, and re-run `dataset check`, `dataset windows` and the task probe.

   **Resolved (2026-12-17, Andrej):** A, as recommended in the reply to Andrej's question of 2026-12-17 (A as the published studies' denominator and Freddie Mac's own ratio): the balance removed at disposition with its $1,000 floor stays; no change.

   [^i7use5]: **USE-5** (Must): predict what the actor would act on; check how the label was built before accepting it. **MET-15** (Must): a realized denominator is part of the label.

8. **Metric: unweighted rmse, or rmse weighted by the balance at default?**

   * **Problem:**
     - `rmse` scores every loan alike, the default-weighted average a Basel LGD uses, while reserves and credit-risk-transfer pricing sum dollars, and the dollar-weighted severity is far below the per-loan mean (table below)[^i8met1].
     - With the balance at default as denominator (issue 7 B) the weight is a feature known at the prediction point; with the removal balance kept, the rule asks for the weight only if the decision sums dollars over loans, and a reserve or a deal price does, while a per-loan estimate does not[^i8met15].
   * **Experiments:** mean LGD per loan and weighted by the balance at default:

     | Defaults | Mean LGD per loan | Dollar-weighted mean LGD |
     |---|---|---|
     | All nine windows | 0.405 | 0.326 |
     | 2022 window | 0.286 | 0.193 |

     Mean over the nine windows, untuned LightGBM, one seed, target on the balance at default, against the training mean (weighted the same way); skill = 1 − LightGBM RMSE / training-mean RMSE:

     | Metric | Training-mean RMSE | LightGBM RMSE | Skill |
     |---|---|---|---|
     | Unweighted (implemented) | 0.497 | 0.426 | 14% |
     | Weighted by the balance at default | 0.352 | 0.273 | 22% |

     With the weight, the rows outside [-2, 2] give 7% of the training mean's squared error instead of 32%, since the extremes are small balances.

   * **Panel:** the domain practitioner and the critic first asked for the weight; the critic withdrew it as a condition once the denominator is the balance at default; the advocate prefers unweighted, since a dollar weight lets the few largest balances set the score in the 97- and 109-row windows of the sample files (3,213 and 3,238 rows on the full data).
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Unweighted rmse (implemented) | each loan counts once | the default-weighted Basel average; as the sibling `lgd` | ranks models by small-balance loans that are a small share of the dollars |
     | B | rmse weighted by the balance at default | the balance at default as the metric's weight | the dollar loss of reserves and pricing; the small-balance tail weighs little | ranks models on the large balances |

     Effort: B declares `current_upb_at_default` as a weight scoring column read by the metric.
   * **Recommendation:** A if issue 7 is B; if issue 7 stays A, A still holds for a per-loan estimate, B for a dollar reserve. **Decision:** A or B?

   **Notes for the AI:** on B, declare `current_upb_at_default` as a scoring column with `weight` input to the metric (it stays a feature), state the reason in the metric, and re-run `dataset check`; with issue 7 A kept, B also needs `fit=True`.

   **Resolved (2026-12-17, Andrej):** A, as recommended: unweighted `rmse`, each liquidated loan counted once; the metric reason says so.

   [^i8met1]: **MET-1** (Must): the declared metric scores the real task, at the unit the actor acts on. **MET-10** (Weigh): factors on a borderline metric call.
   [^i8met15]: **MET-15** (Must): when a rate target's denominator is realized and the decision is a sum over it, the denominator is the metric's row weight; a decision per loan is scored unweighted.

9. **Sample files, or the full Standard Dataset?**

   * **Problem:**
     - The sample files give 97 and 109 test rows in the 2022 and 2021 windows, where two rows make 31-40% of the squared error, so model ranks on those windows are mostly noise[^i9tp9].
     - The full Standard Dataset (quarterly `historical_data_YYYYQn` files) holds about 40 times the credit events, at tens of GB and a quarterly-file join.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Sample files (implemented until 2026-12-17) | 50,000 loans per origination year; 19,141 rows | built and checked now; a small download | 97-220 rows in the 2020-2022 windows |
     | B | Full Standard Dataset (implemented) | every loan; 587,800 rows | stable newest windows | tens of GB; a new download and a quarterly join |

     Effort: B changes the file pattern and `_prepare_raw_files` to the quarterly files and needs Andrej's download.
   * **Recommendation:** A now; B as a later rebuild if stable newest windows are wanted. **Decision:** A or B?

   **Notes for the AI:** on B, add the quarterly files to `Source.files`, read them in `_prepare_raw_files` per quarter with polars, keep the filters, and re-run `dataset check`, `dataset windows` and the probes; the windows (H) then need a new sign-off.

   [^i9tp9]: **TP-9** (Must): few rows in a window are part of the task, not a reason for another split. **SPLIT-14** (Must): every test window holds at least 33 rows.

   **Andrej (2026-12-16, change):** It is clear to me that we have to use the full data. Record it.

   **Resolved (2026-12-16, Andrej):** B: the task moves to the full Standard Dataset of release 48, the quarterly files `historical_data_YYYYQn.zip` from 1999Q1 to 2026Q2, once they are downloaded; the sample files stay the source until then, so row A keeps its tag until the definition reads the quarterly files. Reason: the newest windows hold 97-220 losses in the sample (two rows carry 31-40% of the squared error in the smallest), and the full release holds about 40 times more loans. The year analysis, the windows and the open issues' numbers are measured again on the full data before they are decided.

   **Note (AI, 2026-12-17):** implemented: the definition reads the 28 yearly zips `historical_data_1999.zip` to `historical_data_2026.zip` (110 quarters, 43.65 GB, sha256 in the download description) and prepares them one quarter at a time; 587,800 rows, 3,213-29,876 per test window; the issues above are measured on it.

10. **ELTV's possible AVM revision: a Potential leak, kept on purpose note, a Features: Revised Later tag, or drop the column?**

   * **Problem:**
     - ELTV is Freddie Mac's AVM estimate in each month and changes on 68% of consecutive months in the sample files (the value at default and the last value before disposition correlate at 0.79), so it is not one later lookup.
     - The user guide says "Enhancements to our Automated Valuation Model (AVM) may also impact the estimated value of a property over time", so a past month may hold a later estimate that carries later house prices into the default month[^i10split32].
     - One release cannot test it; an older release with the same loan-months would.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Plain sentence as now (implemented until 2026-12-17) | "a possible `Features: Revised Later`" in the notes | no claim beyond the source | the risk is not flagged as kept on purpose |
     | B | `Potential leak, kept on purpose:` note (implemented) | the note below in `curation_comments` | the mechanism, why it stays and how to settle it stated | none found |
     | C | B plus the tag `Features: Revised Later` | the record states it as a fact | the risk on the record | the revision is possible, not shown |
     | D | Drop ELTV | the column leaves | no possible revision | loses the strongest 2017-2022 input; overlaps issue 6 B |

   * **Recommendation:** B. **Decision:** A, B, C or D?

   **Notes for the AI:** on B or C, add to `curation_comments`: "Potential leak, kept on purpose: ELTV comes from Freddie Mac's AVM, whose enhancements 'may also impact the estimated value of a property over time'; past months may be later estimates; one release cannot test it; compare the same loan-months in an older release to settle it." On C also add the tag to the record; on D drop the column.

   **Resolved (2026-12-17, Andrej):** B, as recommended: the `Potential leak, kept on purpose:` note is in `curation_comments`; no tag.

   [^i10split32]: **SPLIT-32** (Should): `Features: Revised Later` marks rows rewritten after their date and asks for an as-of check whatever the split. **LEAK-10** (Must): attributes looked up after the outcome are out unless the data shows they did not change.

11. **Numerator: keep Freddie Mac's Actual Loss as published, or leave out the delinquent accrued interest?**

   * **Problem:**
     - Actual Loss includes the interest that accrued while the loan was delinquent, on average 0.10 of the removal balance and 24% of all losses, which Goodman & Zhu (2015) and Tang leave out ("we do not consider interest accrued during delinquency").
     - An & Cordell (2020) also leave out the MI recoveries (the loss to the agency before credit enhancement), and none of the studies read uses the Actual Loss field itself[^i11use5].
   * **Experiments:** the target on the 587,800 rows, each variant over the removal balance:

     | Loss | Mean | Median | Below 0 | Above 1 | Outside [-2, 2] |
     |---|---|---|---|---|---|
     | Actual Loss as published (implemented) | 0.481 | 0.449 | 4.0% | 8.0% | 1,205 |
     | Without the delinquent accrued interest | 0.378 | 0.352 | 14.1% | 4.3% | 775 |
     | Without the MI recoveries | 0.545 | 0.521 | 2.2% | 10.0% | 1,319 |
     | Without both | 0.441 | 0.425 | 9.6% | 5.2% | 812 |

   * **Effect on the task:** the accrued interest grows with the time from default to disposition, so leaving it out removes the part of the loss that the foreclosure timeline drives; MI recoveries are nonzero on 24% of the rows and offset 14% of all losses.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Actual Loss as published (implemented) | Freddie Mac's documented field | the holder's whole net loss, interest it never received included; no recomputation | differs from the studies' targets |
     | B | Without the delinquent accrued interest | `actual_loss - delinquent_accrued_interest` | comparable with Goodman & Zhu and Tang; a smaller tail | leaves out a loss the holder bears; 14% of the rows become gains |
     | C | Without the MI recoveries | `actual_loss - mi_recoveries` | the loss before credit enhancement, as An & Cordell 2020 | the holder after insurance is the use case's actor |

   * **Recommendation:** A: the use case is the holder's net loss, and the interest it does not receive and the insurance it does receive are both part of it. **Decision:** A, B or C?

   **Notes for the AI:** on B or C, compute the loss in `_clean` from the named field (both are in `OUTCOME_FIELDS`, so neither becomes a feature), state the formula in `task_summary.predicted` and the notes, and re-run `dataset check` and the task probe.

   **Resolved (2026-12-17, Andrej):** A, as recommended: Actual Loss as published; the notes name the accrued interest and MI recoveries it includes.

   [^i11use5]: **USE-5** (Must): predict what the actor would act on; check how the label was built before accepting it.

12. **HPI-updated LTV: keep today's FHFA release (FHFA revises past quarters), rebuild it from archived releases, or drop it?**

   * **Background:** `mtm_ltv_at_default`, added on Andrej's ask of 2026-12-17, is the current balance in the default month over the property's value at origination moved by FHFA's quarterly all-transactions index of the loan's three-digit ZIP area (its state where FHFA gives none), from the origination quarter to the newest quarter released when the default month began (about two months after the quarter's end); every published severity model on this release uses such an LTV. It is missing on 1,370 rows (0.2%), median 81.7, above 100 on 22.3%, and correlates at 0.83 with ELTV where both exist (34,434 rows).
   * **Problem:**
     - FHFA revises the earlier quarters of its index with every release, and the definition reads today's (2026Q3) release, so a past default month gets a later estimate of the house-price change than the holder had[^i12leak10].
     - FHFA keeps no older releases; the Internet Archive holds 19 releases of the state file (2014Q1-2021Q4) and none of the ZIP file, so only the state index can size the revision, and an as-of rebuild would depend on archived copies.
   * **Experiments:** the revision, on the 56,544 test rows whose released quarter has an archived first release (state index): the ratio moves by a median 1.5% (99th percentile 3.2%) and the LTV by a median 1.0 point (90th percentile 1.8, 99th 2.9), today's release about 1 point higher on average (1.2-1.5 points for 2014-2019 defaults, 0.1-0.5 for 2020-2021), against a spread of the feature of about 26 points. The feature's value, mean over the nine windows, LightGBM, three seeds:

     | Inputs | LightGBM RMSE (seed SD) | R² | Windows better |
     |---|---|---|---|
     | With `mtm_ltv_at_default` (implemented) | 0.3325 (0.0002) | 0.255 | 6 of 9 |
     | Without it | 0.3332 (0.0001) | 0.253 | |

     The gain is small (0.0007, about three seed SDs) because the model already holds the original LTV, the ZIP area, the state and both dates; it is largest in 2016-2017 (0.006-0.007) and negative in 2014 and 2022 (+0.006 each). On the three windows shipped since 2026-12-17 (2014, 2018, 2022, the same training sides) the input costs RMSE: 0.3491 (seed SD 0.0008) with it against 0.3460 (0.0005) without, R² 0.159 against 0.176, worse in every seed; 2018 gains 0.003, 2014 and 2022 lose 0.006 each.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Today's release, `Potential leak, kept on purpose:` note (implemented until 2026-12-17) | the note in `curation_comments` | one pinned file; the revision is measured and small | a later estimate than the holder had, about 1 LTV point |
     | B | Rebuild from archived releases | per default quarter, the first release that holds its released quarter (state index; ZIP index not archived) | the values the holder had | state index only; depends on Internet Archive copies; gaps before 2014 and in 2019-2020 |
     | C | Drop the column (implemented) | the outside join leaves | no revised input, one source fewer; scores 0.003 RMSE better on the three shipped windows | loses the input every published severity model uses |

   * **Recommendation:** A: the revision moves the feature by about a point against a spread of 26, the source is pinned by sha256, and the note says how it was sized; the input is what the holder has at default and what every published severity model uses, and an input is not chosen on the test windows' scores (the loss on the shipped windows is C's strongest argument). **Decision:** A, B or C?

   **Notes for the AI:** on B, add the archived state releases as files of the FHFA source with their Internet Archive timestamps, pick per row the first release whose newest quarter is the released quarter, and fall back to today's release before 2014; on C drop `mtm_ltv_at_default`, `HPI_FILES` and the FHFA source. Re-run `dataset check` and the task probe on any change.

   **Andrej (2026-12-17, change):** drop the HPI LTV column.

   **Resolved (2026-12-17, Andrej):** C: `mtm_ltv_at_default`, the FHFA source and its two files are out of the definition, and the "Left out" note says what was tried and why it left; 41 inputs; LightGBM RMSE 0.346 against 0.406 for the training mean over the three windows (R² 0.18).

   [^i12leak10]: **LEAK-10** (Must): attributes looked up after the outcome are out unless the data shows they did not change. **SPLIT-32** (Should): `Features: Revised Later` marks rows rewritten after their date.

**Review panel:** ship after changes (mediator). Claim audit: 38 claims, 31 hold, 4 refuted (the HARP sentence, the null-loss months, the `MIN_REMOVAL_UPB` range, the metric reason; all corrected), 3 untested (ELTV revision, the size of later loss updates, an investor's release lag: each needs a second release). Column audit: no value from after the default month in 41 features; the disaster and assistance flags read "no" for "not recorded" before 2014 (fixed); REO acquisition coded 999 (issue 4). Split audit: right, with notes; yearly windows 2014-2022 with the per-row disclosure filter (H). Domain practitioner: fit direct only as loss severity given a credit event; divide by the balance at default; weight by it. Blind review: include with changes; main concerns a gap for the label delay (answered by the disclosure filter it did not see) and the heavy tail. Task gamer: no exploit above 0.011 RMSE, at the noise floor; heavy tails and small newest windows. Precedent check: four departures without a stated fact (fit and marker, the gap, the 2014 flags, the source year), the last two fixed. Debate: agreed on the rename, the denominator, the flag fix, dropping the 22 REO-acquisition rows and ELTV kept; disputed: a gap on top of the filter (settled by the rewritten SPLIT-10), dropping the floor (refuted by the mediator's experiment), `Selection Bias` under the rename (issue 2) and the metric weight (issue 8).

<details><summary>Claim audit</summary>

**Claim audit: freddie_mac_single_family_lgd (2026-12-16)**

Issue numbers in this report are the builder's draft numbers: draft 1 (population) = review issue 2, 2 (target scale and denominator) = 3 and 7, 3 (windows) = H, 4 (default month) = 4, 5 (date-limited features) = 5, 6 (ELTV) = 6, 7 (sample or full data) = 9.

Scope: `dataset.py` (task summary, curation comments, constants' docstrings, splits comment, metric), the builder report's facts, and the claims the definition implies. Each claim was tested against the data: the definition's frame, splits and metric; the prepared loans and origination files; every 90-day spell, rebuilt from the monthly files without the builder's code; and the label filter and truncation. **38 claims tested: 31 hold, 4 refuted (all minor wording or counts), 3 untested.** None of the refuted claims changes a decision. Two results bear on open issues: how the metric behaves on the unclipped target, and the paper's metric wording.

**Claims**

| # | Claim | Source | Test | Result | Evidence | Rule |
|---|---|---|---|---|---|---|
| 1 | 19,141 rows, 41 features; no outcome field and no `loss_known_month` among the features | builder report; README | `from_definition` feature list | holds | 41 features; none of `actual_loss`, `zero_balance_*`, `loss_known_month` among them (the split drops `loss_known_month`) | LEAK-10 |
| 2 | Drop chain: 21,213 credit events, 1,472 defect settlements, 232 code-03 events without a spell, 60 null losses, 12 removal balances under $1,000, 296 after 2022-12, 19,141 left | comments ("Rows") | recount on `credit_event_loans.parquet` | holds | all seven counts match; all 232 no-spell events are code 03 | USE-5 |
| 3 | Actual Loss = removal UPB + net sale proceeds + delinquent interest + expenses + MI and non-MI recoveries, rebuilt to the cent on all 19,681 disclosed losses | comments ("Target") | rebuild from the components | holds | 19,681 of 19,681 within 1 cent (max difference 1e-10); total expenses also equal the four expense components on all 19,681 | PROV |
| 4 | LGD mean 0.488, median 0.462; 3.7% below 0, 0.5% exactly 0, 7.9% above 1; range -6.46 to 3.72 | comments | on the frame | holds | 0.488 / 0.462 / 3.68% / 0.50% / 7.94% / -6.461 to 3.717; p1 -0.075, p99 1.462 | LEAK-26 |
| 5 | The removal UPB differs from the UPB in the default month by more than 1% on 3.8% of rows | comments | on the shipped rows | holds | 3.77%; the UPB at default is never 0 | - |
| 6 | Of the 60 null losses, 59 were disposed from April to June 2026, within the three months before the cutoff | comments ("Rows") | null losses by zero-balance month | **refuted (count)** | 56 in Apr-Jun 2026, **3 in July 2026** (a zero-balance date after the June cutoff), 1 in March 2026. The drop itself is right. | EV-7 |
| 7 | Loss disclosed 3 months after the zero-balance month (`LOSS_DISCLOSURE_LAG_MONTHS`) | constant; FAQ quote | losses filled, by zero-balance month | holds | Oct 2025 to Feb 2026: all filled; Mar 2026: 12 filled, 1 null; Apr-Jul 2026: 0 filled. The FAQ quote ("populated after a 90-day lag") and the user guide quote are verbatim. | SPLIT-10 |
| 8 | 12 removal balances under $1,000, "LGD from 5.8 to 657,341" | `MIN_REMOVAL_UPB` docstring; comments | LGD of the 12 | **refuted (range)** | the range is **-0.33 to 657,341**: one of the 12 is a gain on a tiny balance, not a loss blown up by expenses. The reason for the rule still holds for most of the 12. | EV-7 |
| 9 | Delinquency status in the default month: 18,825 at 03, 294 at 4 or more, 22 at REO acquisition | comments | value counts | holds | 03: 18,825; RA: 22; 04-99: 294 | - |
| 10 | 4,655 credit events had more than one 90-day spell | comments | independent spell rebuild (`c_spells`) | holds | 4,655 of 20,965 credit events, the 1,456 later found defective included (the comment's 21,213 includes the 232 events without a spell) | - |
| 11 | 65,865 sample loans reached 90+ days: 19,509 credit event with loss + 1,456 credit event later defective, 1,868 defect, 22,317 prepaid, 5,712 reperforming sale, 12,659 cured and active, 2,344 open | comments ("Population") | independent rebuild from the monthly files | holds | 65,865; credit 20,965 (= 19,509 + 1,456); defect 1,868; prepaid 22,317; reperforming sale 5,712; active 12,659; open 2,344 | USE-5 |
| 12 | `fit_reason`: credit events are "a third of the loans that reached 90 days" | task summary | the ratio | holds | 19,141 / 65,865 = 29% shipped; 20,965 / 65,865 = 32% credit events | USE-5 |
| 13 | Open at cutoff, by year the last spell began: 2022 12.5% (14 vs 98), 2023 22%, 2024 54%, 2025 96% | `LAST_DEFAULT_MONTH` docstring | open / (open + credit event), independent rebuild | holds (small differences) | 2022: 14 vs 100, 12.3%; 2023: 21.5%; 2024: 49.4% (152 vs 156); 2025: 92.4%. The definition counts only credit events with a disclosed loss, which explains the gap. | SPLIT-9, LEAK-24 |
| 14 | 2020: 222 credit events out of 11,867 loans whose last spell began in 2020 | splits comment | independent rebuild | holds | 226 credit events (222 with a disclosed loss) of 11,867 loans; 4,756 cured, 6,284 prepaid | - |
| 15 | Test windows 2014-2022 hold 920, 697, 560, 422, 361, 300, 220, 109, 97 rows; train sides 11,816 to 18,551 (62-97%) | builder report; README | `plan.splits` | holds | exact; train shares 0.617 to 0.969 | SPLIT-15 |
| 16 | Each train side holds only losses disclosed before its window starts | splits comment | train rows with `loss_known_month` at or after the window start | holds | 0 in every split; the filter removes 493 (2022) to 3,639 (2014) earlier-default rows; the latest train default month runs 5-8 months before each window | SPLIT-9, SPLIT-10 |
| 17 | 2013 and 2012 windows would keep 74% and 64% of rows before them, but only about 50% and 36% with the label known | splits comment | on the clean frame | holds | 2013: 0.742 / 0.496; 2012: 0.640 / 0.352 | SPLIT-15 |
| 18 | 13 defaults of 2013 or earlier, disclosed only after 2022-01, train no window | splits comment | count | holds | 13 | - |
| 19 | The newest windows have mean LGD 0.24 to 0.28, against 0.49 on their train sides | splits comment | per split | holds | test 0.240 / 0.284 / 0.271 (2020-2022); train 0.494-0.497 | - |
| 20 | 2022 is the newest year "mostly resolved", so the newest windows are not tilted towards quick dispositions | `LAST_DEFAULT_MONTH`; comments | Truncation test: for each default year, mean LGD of all losses against those disposed within 39 months (the most a 2022 default could take before the last disclosed month); LGD against months to disposition | holds, with a small residual tilt | LGD rises with time to disposition (r = 0.33; 0.30 within 6 months, 0.66 at 36-48 months, 0.88 beyond 72 months). In 2014-2017, keeping only 39-month dispositions moves the mean by -0.01 to +0.004 (94-95% dispose within 39 months). 2020 is the outlier: only 70% within 39 months, mean 0.179 against 0.240 (forbearance delayed dispositions). Expected tilt in the 2022 window: about -0.01 against a test mean of 0.27; the 2020 window is fully observed. | SPLIT-9, LEAK-24 |
| 21 | Maturity date = first payment date + term - 1 month on every loan; amortization FRM and interest-only N on every loan | comments ("Features at origination") | all 1,375,000 origination rows | holds | 1,375,000 of 1,375,000; FRM and N everywhere | CLEAN |
| 22 | VantageScore 4.0 reported only for loans originated in 2026 | comments | filled values by vintage | holds | 23 loans, all from vintage 2026 | CLEAN |
| 23 | "none of the 1,871 HARP loans among the credit events and defects has its pre-HARP loan in the sample" | comments | match `pre_harp_loan_id` against every sample loan id | **refuted** | **40 of the 1,871** have their pre-HARP loan in the sample (2,005 of the 83,473 pre-HARP ids across the whole sample). **None** of those pre-HARP loans is itself a credit event or defect, so no property shows up as two rows and the decision to drop the id still holds. Only the sentence is wrong. | PROV, SPLIT (copies) |
| 24 | ELTV is 999 up to March 2017 and filled from April 2017 on 79% of the rows defaulting from then; missing on 94% of rows | comments; guide quote | on the shipped rows | holds | 0 filled before 2017-04; 79.3% of 1,389 rows from 2017-04; 94.25% missing overall; guide note verbatim | LEAK-25 |
| 25 | Disaster and assistance-plan flags filled only from January 2014 | comments; guide quote | first non-empty default month | holds | assistance plan from 2014-02, disaster from 2014-05 (shipped rows); guide note verbatim | LEAK-25 |
| 26 | MI cancellation is 7 on every record before 2015 | comments | first non-7 default month | holds | first non-7 at 2016-01 on shipped rows (guide: "disclosed starting in 2015") | - |
| 27 | "The AVM is revised" quote (possible Revised Later) | comments | user guide text | quote holds; revision itself **untested** | quote verbatim (user guide, ELTV). Only one release is available, so it cannot be compared with an earlier one. | SPLIT-32, LEAK-10 |
| 28 | Freddie Mac updates a disposed loan's loss when trailing expenses or recoveries arrive | comments ("Note") | FAQ text | quote holds; size **untested** | FAQ 13: "trailing expenses and/or recoveries ... updated in the final monthly performance record with subsequent refreshes"; FAQ 57: reclassifications between expenses and recoveries have "zero net effect on total loss". Needs two releases to measure. | - |
| 29 | Sample = simple random sample of 50,000 loans per full vintage (25,000 for 2026); 1,375,000 loans | comments; guide | origination files | holds | 1,375,000 unique loan ids; guide and FAQ text verbatim | PROV |
| 30 | One row per loan; no copy across the split | implied | loan ids; feature duplicates | holds | the prepared table has one row per loan (25,362 = 21,213 + 4,149); 2 rows share all 41 features (1 pair, the check's "conflicting duplicate") | LEAK (copies) |
| 31 | Every feature is known in the default month | implied | review of the 41 features against the codebook | holds | origination fields plus the loan's own record in the default month; the outcome fields are dropped. The choice of *which* spell (the last) uses hindsight, but that is the population question (issue 4), not a feature leak. | LEAK-10 |
| 32 | Licence: Freddie Mac terms, version effective Nov 2025 (updated 2025-11-03): internal and noncommercial research use, no redistribution of the data or Derived Products | `Source.license`; comments | `terms.txt` | holds | lines 3, 37-41, 55-57 of the terms say this | SEL / house rule |
| 33 | Baesens et al. 2026, LGD1 = 16,002 loans, 20 features, LGD clipped to [0, 1] | comments | arXiv 2605.18147 (HTML) | holds | 16,002 observations; 20 variables; target clipped to [0, 1]; predictions also clipped to [0, 1] before scoring | - |
| 34 | Metric reason: Baesens et al. "report twelve regression metrics and rank on R², one ranked criterion among several (MET-5)" | `Metric.fallback` reason; record | arXiv 2605.18147 (HTML) | **refuted (wording)** | The paper names R² "the primary LGD metric, because it is scale-normalized", and its main LGD ranking (Fig. 3) is average R². This reads as one deliberate choice (MET-5), not one among several. Two things keep `rmse` defensible. Within one fold, R² and RMSE rank models the same way. And the paper scores on a target and predictions clipped to [0, 1], a different scale from our raw target (MET-3). The reason text should say both. | MET-5, MET-3, MET-11 |
| 35 | RMSE can be computed on every fold (MET-2) | implied | declared scorer on a train-mean dummy, every split | holds | scored on all 9 (dummy RMSE 0.340 to 0.543); 97 to 920 rows per test fold | MET-2 |
| 36 | RMSE on the raw target scores the task, not the outliers | implied by issue 2 (target scale), option A | Share of the dummy's squared error from rows outside [0, 1], and from the top 1% of rows, per split | **holds weakly (a concern, not a refutation)** | The 11-18% of test rows outside [0, 1] carry **46-61%** of the dummy's squared error in every window; the top 1% of rows carry 9-24%. Clipped to [0, 1], the dummy RMSE falls from 0.34-0.54 to 0.30-0.38. Under RMSE on the raw ratio, half of the score is set by gains and above-balance losses (`zillow_prize` is the precedent for outliers dominating the score). | MET-1, MET-3, LEAK-26 |
| 37 | `fit = "direct"` | task summary | compared with `fit_reason` and the population counts | **tension** (open issue) | `fit_reason` itself says the rows are chosen by an outcome the holder cannot know at default (29% of 90-day loans kept; 2020: 226 of 11,867). The code comment marks this as option C of the review. It is not a new finding, but the shipped value and its own reason disagree. | USE-5 |
| 38 | `label_known_on` = zero-balance month + 3 is when the holder knows the loss | splits comment | compared with the release timing | holds for Freddie Mac; **untested** for an outside investor | For Freddie Mac, the first actor named, the loss is known internally at disposition, so +3 months is conservative. A credit-risk-transfer investor sees the loss only when the next quarterly release comes out, some months after its cutoff; the release dates of the history are not at hand. The effect is a few months of extra train rows per yearly window. | SPLIT-10 |

Record drift (not a claim test): the record's `year` is `2026`, the definition's `2013`. The record's review already lists it.

**Refuted and untested, ranked**

1. **Metric reason (claim 34), MET-5 / MET-3 / MET-11, Should.** The paper's R² is its stated primary LGD metric, not "one among several". *Changes:* the metric reason, and possibly the origin. *Mildest remedy:* reword the fallback reason: the paper ranks on R² (primary, scale-normalized) of a [0, 1]-clipped target and clipped predictions; our target is unclipped (MET-3), and per fold R² ranks models as RMSE does, so `rmse` stays. If the curator clips the target (issue 2, option B), `Metric.source("r2")` from the paper becomes the consistent choice.
2. **RMSE dominated by out-of-range rows (claim 36), MET-1 / LEAK-26, a weighing input for issue 2.** In every window, about half of the dummy's squared error comes from the 11-18% of rows below 0 or above 1. *Changes:* nothing by itself; it is evidence for the target-scale issue. *Mildest remedy:* add these numbers to issue 2 so the curator weighs A (raw) against B and C (clip or winsorise) with the score's sensitivity in view.
3. **`fit = "direct"` against its own `fit_reason` (claim 37), USE-5.** This is already issue 1 (population). Rows chosen by an outcome the holder cannot know cannot be `direct` as shipped. *Mildest remedy:* none until the curator decides; the issue should say that `direct` stands only under option B (every default, cures at 0).
4. **HARP sentence (claim 23).** 40 of the 1,871 pre-HARP loans are in the sample, not 0, but none is a credit event or defect, so no copy crosses rows. *Remedy:* fix the sentence ("40 have their pre-HARP loan in the sample, none of them a credit event or defect").
5. **Null-loss count (claim 6).** 56 null losses fall in Apr-Jun 2026, 3 in July 2026 (zero-balance dates after the June cutoff) and 1 in March 2026. *Remedy:* fix the sentence.
6. **`MIN_REMOVAL_UPB` range (claim 8).** The 12 dropped rows run from LGD -0.33 to 657,341, not from 5.8. *Remedy:* fix the docstring and comment.
7. **Untested:** whether ELTV is revised between releases (claim 27), how much trailing loss updates move recent losses (claim 28), and an investor's release lag (claim 38). Each needs a second release, or the release dates, to test. They are already open as issue 6 or written as notes.

**Not a claim, noticed in passing**

* `_prepare_raw_files` writes `credit_event_loans.parquet` from `pd.concat(loans)` without `ignore_index`, so the index repeats across vintages (row labels 0.. per vintage). `_clean` does not align on the index, so the frame is right. Anything that traces rows by index label (the raw lineage of `--raw` probes) may map rows wrongly. *Remedy:* `pd.concat(loans, ignore_index=True)` (CLEAN, quality only).

No leak found. Tested: outcome fields among the features, the label filter on every train side, copies across the split, pre-HARP pairs, and the residual truncation of the newest windows (about -0.01 on the 2022 window's mean).

</details>

<details><summary>Column audit</summary>

**Column audit: freddie_mac_single_family_lgd (2026-12-16)**

Issue numbers in this report are the builder's draft numbers: draft 1 (population) = review issue 2, 2 (target scale and denominator) = 3 and 7, 3 (windows) = H, 4 (default month) = 4, 5 (date-limited features) = 5, 6 (ELTV) = 6, 7 (sample or full data) = 9.

Prediction point: the default month, the start of the loan's last spell of 90+ days past due before its disposition. The frame is 19,141 rows, 41 features, the target `lgd` and the time column `default_month`. `loss_known_month` is dropped as a split-only column (`Temporal.split_columns`), and the clean room's 42 columns confirm it. The timing tests read the 1,461,032 monthly records of the 19,141 shipped loans, rebuilt with the definition's filters.

**Files**

The definition reads all 28 sample zips (56 txt files, 1999-2026), and the builder's `raw_listing.txt` lists them. `curation_comments` gives a reason for each file left out: the full Standard Dataset (named as the larger version, for the curator), the Non-Standard Dataset (other products, another layout, last refreshed in release 30) and the CRT dashboards. No file is missing without a reason.

**Timing tests on the monthly histories (no leak found)**

| Test | Result | Reading |
|---|---|---|
| Loan age, remaining months and current rate at default against the origination formula, for loans not modified by the default month (16,650 rows, 7 of them modified only after it) | age mismatch 0%, remaining 0.01%, rate 0.04%; the 7 later-modified loans 0% on all three | A later modification does not rewrite the earlier months |
| Cumulative modification cost against the running sum of current-period costs, every month of every shipped loan | 0 mismatches in 1,461,032 records; at default it is non-zero only for loans modified or deferred by then (0 exceptions) | No cost from after the default month; the user guide's "until the last performance record" for deferrals does not appear in these rows |
| Servicer name over time | Countrywide 1999-2008, Ocwen 2013-2015, "Mr. Cooper" only from 2017-09, NewRez from 2021; the servicer at default differs from the last servicer for 19% of loans (3,790 loans transferred after default) | The name is as of each month, not overwritten with the final servicer |
| ELTV | Never filled before 2017-04. Month-to-month changes on 68% of consecutive pairs; in the 5 months around default, 965 of 998 loans show 2 or more values. Correlation 0.79 between ELTV at default and the last ELTV before disposition | A monthly AVM series, not one later lookup (not `Features: Read Later`); whether past months were re-estimated by a later AVM cannot be tested with one release |
| MI cancellation N->Y switches | 5 before default, 3 after; at default 179 N, 5 Y | As of the month |
| Delinquency at default | 18,825 at 03; 294 at 04+ (previous month 00 for 163, 02 for 121, 01 for 31); 22 RA; only 1 default month follows a reporting gap | A jump from current to 4+ is kept in the earlier months as reported (they still show current), so the history is not restated; the jump is the month the holder learned it |
| Modification in the default month | 104 rows flag "modified this month" with status 03-13 | A re-default in the modification month; known then |

**Column table**

| Column | Meaning (user guide) | Known at default? | Dtype and cleaning | Verdict | Rule |
|---|---|---|---|---|---|
| credit_score | FICO at origination; 9999 to missing | yes | float, 0.15% missing | fine | CLEAN-10 |
| first_payment_date | first payment month (re-set for seller-owned modified loans) | yes | datetime | fine | USE-6 |
| first_time_homebuyer | Y/N, 9 to missing | yes | category, words | fine | CLEAN-12 |
| msa | MSA or Metropolitan Division code as of funding; null = non-metro or unknown | yes | category, 420 levels, 23% missing; the dtype probe's numeric_levels flag is answered: an area code without words stays a category | fine | CLEAN-12 table |
| mi_pct | MI coverage % at purchase; 999 to missing | yes | float | fine | CLEAN-10 |
| n_units | 1-4; 99 to missing | yes | float | fine | |
| occupancy_status | P/I/S in words | yes | category | fine | CLEAN-12 |
| original_cltv | combined LTV; ranges change 2018Q2 and for HARP | yes | int, no missing | fine | |
| original_dti | DTI; 999 (> 65% and every HARP loan) to missing | yes | float; missing 2-3% before 2011 and 18-34% in 2013-2020 defaults (HARP) | fine; the missingness marks HARP, which `harp_indicator` also gives | |
| original_upb | note amount, rounded to $1,000 | yes | int | fine | |
| original_ltv | LTV; > 105% only for HARP | yes | int | fine | |
| original_interest_rate | note rate | yes | float | fine | |
| channel | R/B/C/T in words, 9 to missing | yes | category | fine | CLEAN-12 |
| prepayment_penalty | Y/N | yes | category | fine | |
| property_state | state | yes | category, 53 | fine | |
| property_type | CP/CO/PU/SF/MH in words, 99 to missing | yes | category | fine | |
| postal_code | first 3 ZIP digits; 000 to missing | yes | category, 825 levels (probe flag answered as for msa) | fine | CLEAN-12 table |
| loan_purpose | P/C/N/R in words | yes | category | fine | |
| original_loan_term | months | yes | int | fine | |
| n_borrowers | 1, 2 = "more than one" up to 2018Q1, then exact counts | yes | float; 1 row at 3 (2021) | minor coding break (1 row) | CLEAN-12, CLEAN-21 |
| seller_name | seller at acquisition, or OTHER below 1% of a quarter's UPB | yes | category, 77 levels; names of their era | fine | |
| super_conforming | Y/N | yes | category, 13 yes | fine | |
| special_eligibility_program | H/F/R, only for loans funded from March 2015; null = n/a | yes | category, 99.7% missing (54 filled) | fine, nearly empty | |
| harp_indicator | relief refinance Y/N | yes | category | fine | |
| property_valuation_method | 1-4 in words; 7 (before 2017 originations) to missing | yes | category, 28 filled | fine, nearly empty | |
| current_upb_at_default | balance at the end of the default month | yes | float | fine (the removal UPB, the target's denominator, differs by > 1% on 3.8%) | |
| delinquency_status_at_default | months past due from DDLPI; RA = REO acquisition | yes | **int, RA coded 999** next to 3-99 (22 rows, mean LGD 0.35) | cleaning problem / question | CLEAN-11, CLEAN-12, USE-7 |
| loan_age_at_default | payments since first payment, re-set by a modification | yes (test above) | int | fine | |
| remaining_months_at_default | months to (modified) maturity | yes (test above) | int | fine | |
| modification_flag_at_default | Y this month / P before / null not modified | yes | category, words | fine | |
| current_interest_rate_at_default | rate in effect, after any modification | yes (test above) | float | fine | |
| non_interest_bearing_upb_at_default | deferred UPB | yes | float | fine | |
| cumulative_modification_cost_at_default | running sum of modification costs | yes (test above) | float | fine | |
| step_rate_indicator_at_default | step modification Y/N, null = not modified | yes | category | fine | |
| payment_deferral_at_default | C/P, null = none | yes | category; filled from 2017 | fine (null = none is true before the programme existed) | |
| eltv_at_default | balance over Freddie Mac's AVM value; 999 to missing | yes, a monthly series | float; 94% missing, from 2017-04 only (`splits_feature_missing_in_test`: 96% missing on the newest train side, 40% in test) | question for the curator (issue 6 of the draft: break + possible `Features: Revised Later`) | SPLIT-32, LEAK-10 |
| disaster_delinquency_at_default | servicer-reported disaster hardship; recorded only from 2014-01 | yes | category; **empty before 2014 filled "no"** | leak-free but mixes "no" with "not recorded" | LEAK-25, CLEAN-10 |
| borrower_assistance_plan_at_default | F/R/T plan; recorded only from 2014-01 | yes | category; **empty before 2014 filled "none"** | same as above | LEAK-25, CLEAN-10 |
| mi_cancellation_at_default | MI cancelled Y/N; 7 = no MI, or before 2015 | yes | category; 7 to missing (13,238 rows without MI, 5,716 MI loans before 2015) | fine; `mi_pct` = 0 tells no-MI apart | |
| servicer_name_at_default | servicer in the default month, or OTHER | yes (test above) | category, 70 | fine | |
| default_month | prediction month | yes | datetime, time column and feature | fine | USE-6 |
| lgd (target) | Actual Loss / removal UPB | target | float, raw | the builder already raises the scale (draft issue 2) | |
| loss_known_month | zero-balance month + 3 | after the outcome | split-only, dropped from the frame | fine | SPLIT-9 |

Outcome fields (zero-balance code and date, defect date, recoveries, proceeds, expenses, actual loss, removal UPB, delinquent accrued interest, cramdown costs) and monthly fields after the default month are all dropped. The constants, the identifiers, the maturity date copy and VantageScore 4.0 are dropped for stated reasons (CLEAN-3, CLEAN-5).

**Problems, ranked**

1. **The disaster-delinquency and borrower-assistance-plan flags are "no"/"none" on 15,455 rows (81%) that default before January 2014, when neither field was recorded** (user guide: "Only populated for January 2014 and following periods"; 0% filled at default for 1999-2013, 0.2-3.8% for 2014-2019, 11-33% for 2020-2022). Every train side holds these rows, and every test window (2014-2022) holds only recorded rows, so the same value means "not recorded" in training and "no plan" in test. The recording follows the period, not the label, so it is recoverable (LEAK-25: located by a rule that does not read the label). Mildest remedy (CLEAN-10): set both flags to missing when `default_month` < 2014-01, and leave them as they are from then on. `FLAG_FILLS` already says this is held for the curator, so this report adds the measured shares.
2. **`delinquency_status_at_default` codes REO acquisition as 999 in a numeric months-past-due column (22 rows).** The other values run 3-99 (the source caps at 99). The default month of these 22 loans is the month the property became REO: no 90-day month came before it, so the holder first sees the default after the foreclosure. Options: (A) drop the 22 rows, consistent with dropping the 232 code-03 events without a 90-day spell (USE-7); (B) keep them, set the status to missing and keep REO visible through a flag; (C) keep as is (the 999 is out of the scale's range: CLEAN-11, CLEAN-12). Recommendation: A, for consistency with the existing drop rule.
3. **ELTV**: from April 2017 only (94% missing). The data rules out "one value read later for every month", because the ELTV moves from month to month. It does not rule out "re-estimated by a later AVM", and one release cannot test that. This is the builder's draft issue 6 with the new evidence; no new issue.
4. **`n_borrowers` changes coding at 2018Q2** ("2" = more than one before, exact counts after). One shipped row has 3. Mildest remedy: an ordered "1" / "2 or more" (CLEAN-12, the cut end its own level). It affects one row, so it could also stay as a note.

Nothing else: no column holds a value written after the default month (tests above), the categorical dtypes of `msa` and `postal_code` are right, and the sentinel codes match the user guide.

</details>

<details><summary>Split audit</summary>

**split-auditor: freddie_mac_single_family_lgd (2026-12-16)**

The rows were rebuilt from the prepared credit-event table with the definition's filters (19,141 rows, the same window sizes as the builder's). Splits measured with the framework's rule: train = default month before W and `loss_known_month` < W.

**Verdict: right, with notes**

The temporal split on the default month, yearly windows 2014-2022 and the per-row label filter (zero-balance month + 3) are right for the use case. They follow the tree, SPLIT-10 (train as deployed, the gap = the label's own delay, per row) and SPLIT-14/15 (9 windows = the target, the smallest train side at 61.7%, the smallest test window 97 rows). Nothing in the data asks for another split. Four notes are open. Two are data facts that cannot be fixed with one release (losses revised later; losses removed by defects found later). One is mild right truncation in the newest window. One is the curator's sign-off on the horizon (annual refit, assumed).

**Tree walk (SPLIT-36)**

Panel Data → PAN.when: predict after the panel (the loss of loans that default after the data) → PAN.units: the loans of a test window are loans the panel already holds (their performing months are recorded), plus new originations → same and new → PAN.calendar: shared reporting month → Order and windows → ORDER.order: yes (the default month is recorded, `Time: Dated`) → ORDER.windows: yes (9 yearly windows, each ≥ 33 rows) → ORDER.small: no (an IID split's training side would hold 12,760 units, far above 2,500) → **L-ORDER.windows**. This matches `split_leaf` and the shipped `temporal`.

**Checks**

| Check | Finding | Holds? |
|---|---|---|
| Time column = prediction moment (USE-3) | `default_month` is the reporting month in which the last 90+ spell starts (delinquency 03 in 18,825 of 19,141 rows). The holder knows it in that month. No input is dated after it. Choosing the *last* spell is hindsight, but that is a population question (record issues 2 and 4), not a time leak: each loan has one row, and its earlier spells are no training rows. | yes |
| Label-known rule exact | In this release Actual Loss is present for every non-defect credit event with a zero-balance month up to 2026-03 (12/13 in 2026-03; the one missing is "null: other") and null for 2026-04 to 2026-07 (0/59). So a loss is disclosed in the release whose cutoff is ZB + 3. With month-start dates and the strict `<`, a refit on 2022-01-01 trains on ZB ≤ 2021-09, which is what a December-2021 cutoff shows. Exact for the holder. | yes |
| Losses revised later | User guide, "Actual Loss": "If a loan has trailing expenses or recoveries after the initial disclosure, the final property disposition record will be updated in subsequent data refreshes". A refit in the past saw first-disclosure values, and the release holds the updated ones. This cannot be measured with one release. | note |
| Losses removed later by defects | 1,472 credit events have a defect settlement and a null loss, so they are dropped. In 56% of them the defect was found more than 3 months after disposition (median 5 months, p90 27, max 98), i.e. after the loss had been disclosed. Most were found in 2010-2015 (204, 137, 131, 365, 176 a year), and since 2017 1-5 a year. So the 2014-2016 train sides lack a few hundred crisis losses the holder then had. The newest test windows may hold loans that a later defect will remove (≤2% at the recent rates). | note |
| Right truncation at the release end | Defaults open at the cutoff, by last-spell year: 2020 11 open vs 220 shipped, 2021 6 vs 109, 2022 14 vs 97 (12.5%), 2023 39 vs 139 (22%). Restricting the complete years 2014-2018 to the time to disposition that a 2022 default has left (ZB ≤ 2026-03) keeps 94-97% of their rows and moves their mean LGD by -0.009 to 0.000 (table below). For 2023 it keeps 82-91% and moves the mean by -0.020 to +0.010. In 2019-2022 the slow dispositions cost more (≤12 months: mean 0.21; 36-48 months: 0.41), so the 2022 window's missing tail would lift its mean by about 0.02 (an estimate: 14 open at ~0.4 against 97 at 0.27). The newest kept windows are slightly lighter, not dominated by fast dispositions. The rows per quarter (2022: 20-28 vs 2021: 23-31) and the mean (0.27 vs 0.28) show no cut. | yes, mild |
| Repeat units | 19,141 rows, 19,141 unique `loan_id`: one row per loan, because a credit event ends the loan. The ">1 spell" loans are 22.6% of the rows (n_spells 2: 2,543; 3: 967; ≥4: 812), all inside one row. 44-47% of the 2019-2022 test rows had an earlier spell (35-37% in 2014-2016): recent re-defaults after the COVID forbearance, a population fact. The builder found 0 HARP old/new loan pairs in the sample. No property or borrower id exists, so there is no own-entity link across the split (SPLIT-9's measured link: none possible, none found). Seller, servicer and MSA are codes shared by many loans (SPLIT-9's shared-code case). | yes |
| Training history | Every train side is crisis-heavy (train mean LGD 0.47-0.50) and the tests are lower (0.24-0.48). Predicting the train mean gives an RMSE of 0.543 in 2022 against a test SD of 0.498, and 0.446 against 0.366 in 2020: part of each window's error is a level shift. This is the deployment the holder faces, because the label delay keeps recent outcomes out (2022's train side holds only 52 defaults of 2020-2021, and 2021's only 107 of 2019-2020). The level drop is real and code-specific: the third-party-sale LGD fell from 0.42 (2014) to 0.06-0.15 (2020-2022), while REO stayed at 0.47-0.63. Full history follows SPLIT-20 and IRB practice, where an LGD estimate covers a downturn and at least 5 years of data for retail exposures (CRR Art. 181). Cutting the history would be a modelling choice made on window scores (SPLIT-21). Keep it. | yes |
| COVID 2020-2022 | 74% of 2020's 90+ loan-months are in forbearance. 2020 defaults reach disposition slowly (median 25.5 months vs 20 in 2019), and half of the 2020 window is whole-loan sales (code 15: 110 of 220, mean LGD 0.16). These windows are an event a deployed model meets (SPLIT-15), not a reason to drop them. Two other breaks are recorded: ELTV from 2017-04 (96% missing on the newest train side; a column issue) and the disaster/assistance flags from 2014. | yes |
| Windows vs candidates (SPLIT-15) | The candidates come from `dataset windows`. The newest is chosen. Every window is a different year, which SPLIT-15 prefers, and every year from 2014 to 2022 is taken. The target is 9 (2/3 of 19,141 = 12,760 units → 3×3 CV), and 9 are reached. 2013 would make a 10th at about 50% (49.6% with the label filter), below the floor and not needed. No model score was used. | yes |
| Floor and minimum (SPLIT-14) | Train shares with the label filter: 96.9, 95.9, 94.4, 92.0, 89.5, 85.5, 79.4, 71.2, 61.7%. Test rows: 97, 109, 220, 300, 361, 422, 560, 697, 920 (all ≥ 33). The label filter removes 493-3,639 earlier rows per window. Early windows lose slow crisis REOs (excluded mean 0.62 against 0.47 kept), and late windows lose recent fast-falling losses (0.32). This is what train as deployed means. | yes |
| Hidden time in features | `default_month` and `first_payment_date` are features (known to the holder). `loss_known_month` is a split column and is dropped from the frame (`split_columns`). | yes |

Truncation check: complete years cut to the time left to a default of year Y (mean LGD, all rows vs kept rows)

| as if | 2014 kept / mean all → kept | 2016 | 2018 |
|---|---|---|---|
| 2020 | 99.7% / 0.479 → 0.478 | 99.1% / 0.422 → 0.417 | 97.0% / 0.361 → 0.363 |
| 2021 | 98.7% / 0.479 → 0.478 | 98.2% / 0.422 → 0.419 | 94.5% / 0.361 → 0.355 |
| 2022 | 95.9% / 0.479 → 0.474 | 97.5% / 0.422 → 0.419 | 94.2% / 0.361 → 0.352 |
| 2023 | 90.8% / 0.479 → 0.470 | 90.2% / 0.422 → 0.402 | 82.3% / 0.361 → 0.371 |

**Problems, ranked**

1. **The horizon and the refit cadence are assumed (SPLIT-12, sign-off).** The source gives no cadence. An annual refit has an outside basis: IRB estimates "shall be reviewed at least annually" (CRR Art. 179(1)(c)). CECL/loss-reserve updates are quarterly, but a quarterly window holds 20-31 rows in 2021-2022, under the 33-row minimum. Remedy: the curator signs off on the Horizon block below; no change to the definition.
2. **Losses are revised after first disclosure (user guide, quoted above), and defects found later remove losses that were already disclosed (56% of 1,472 defects found more than 3 months after disposition).** The train sides of past windows hold today's values and miss rows the holder had then. This cannot be measured or rebuilt from one release, and the effect is small after 2016 (defects at 0-2% of credit events per year). Remedy: one sentence in the splits comment or notes naming both. If an older release is ever at hand, compare the Actual Loss values of the same loans to size the revisions.
3. **The newest window leans slightly to fast dispositions (12.5% of 2022 defaults are still open).** Measured: about -0.01 to -0.02 on the window's mean LGD. LAST_DEFAULT_MONTH = 2022-12 is the right cut: 2023 is 22% open with a measured drift of up to ±0.02 and 10-18% of the rows missing. Remedy: none beyond the existing note. Option B below stays the curator's call.
4. **A public-release user sees the data later than the holder.** Release 47 (2026-07-29) carried data to about March 2026 per the record, a publication lag of about 4 months on top of the 3-month loss lag. The use case names the holder (Freddie Mac, and CRT investors with their own monthly deal disclosures), for whom ZB + 3 is exact. Remedy: none recommended. Option E below gives a 3-month snapshot gap (`label_known_by="train_end"`) if the curator reads the actor as a user of the public files.

**Horizon (for the record's review)**

- **Verdict:** right. Yearly windows on the default month, 2014-2022, train as deployed through the per-row loss-disclosure time.
- **Length:** 1 year = an annual LGD model refit/review. This is assumed: the source is silent, and the outside basis is CRR Art. 179(1)(c), annual review of IRB estimates. Quarterly windows fall under 33 rows from 2021 on.
- **Gap / label delay:** per row. A default trains a window only if its loss was disclosed (zero-balance month + 3, from the source's FAQ and user guide, and the release confirms it to the month) before the window starts. The delay runs from default to disclosure: median 15-25 months, p90 up to 53. No further gap (SPLIT-10: training only on rows whose outcome is known meets the rule). A planning/snapshot gap is option E.
- **Time frame:** 2014-2022. 2022 is the newest year whose defaults are mostly resolved at the June 2026 cutoff (12.5% open; 2023 22%, 2024 54%). 2014 is the oldest year whose train side keeps ≥ 50% (61.7%); 2013 would be about 50%. The frame covers the end of the crisis wave, the calm years 2016-2019 and the COVID forbearance years 2020-2022.
- **Options:**

| | Option | Windows | Test rows per window | Train shares | Note |
|---|---|---|---|---|---|
| A | Yearly 2014-2022 (implemented) | 9 | 97, 109, 220, 300, 361, 422, 560, 697, 920 | 96.9-61.7% | target 9 reached; newest 12.5% open |
| B | Yearly 2015-2023 (LAST_DEFAULT_MONTH 2023-12) | 9 | 138, 97, 109, 220, 300, 361, 422, 560, 697 | 97.4-70.7% | newest window 22% open; complete years cut the same way lose 10-18% of rows, mean shift up to ±0.02 |
| C | Two-year 2013-2022 | 5 | 206, 520, 783, 1,257, 2,180 | 95.9-49.6% | under the target 9; the oldest is under 50% (curator exception) |
| D | Half-year, newest 10 (2018H1-2022H2) | 10 | 53, 44, 55, 54, 77, 143, 150, 150, 191, 170 | 97.8-89.5% | the 2021-2022 windows hold 44-55 rows (LGD SD ≈ 0.5, so the noise on each window's RMSE is large); covers only 2018-2022 and drops the 2014-2017 years |
| E | A + 3-month snapshot gap (`label_known_by="train_end"`) | 9 | as A | 96.7-59.2% | for a user of the public files; the holder needs none |

- **Recommendation:** A. It keeps the newest mostly-resolved year, one window per year at the annual cadence, the target count, and every window above the floor. B buys one recent year at a larger truncation bias. C and D trade windows for noise or lose years. E only fits a different actor.

**What I did not do**

No model fit: the choice was not in doubt, and SPLIT-21 forbids deciding the history or the windows from window scores. Nothing in the repository was edited.

</details>

<details><summary>Domain practitioner</summary>

**domain-practitioner: freddie_mac_single_family_lgd (2026-12-16)**

Issue numbers in this report are the builder's draft numbers: draft 1 (population) = review issue 2, 2 (target scale and denominator) = 3 and 7, 3 (windows) = H, 4 (default month) = 4, 5 (date-limited features) = 5, 6 (ELTV) = 6, 7 (sample or full data) = 9.

Role: a credit-risk modeller at a mortgage holder or guarantor (loss reserves, Basel IRB LGD with a downturn add-on, CRT deal pricing), and second a CRT investor. Read: `dataset.py`, the builder report and tables, the probe summary, `use_case.md`, `metrics.md`. Own check on the builder's rows, restricted to the 19,141 shipped rows.

**Verdict**

**Fit: approximate as written, direct if the task is renamed to loss severity given a credit event (USE-9).** The rows, inputs and target are what a US mortgage loss model's severity leg uses: the expected loss is P(liquidation) x severity. The current text calls the target "LGD at the default month", but a Basel LGD or reserve LGD covers every default, cures included, and this target does not.

**Metric: partly.** Squared error is right: reserves and pricing need the mean, and MAE would fit the median (2022: median 0.10, mean 0.27). The problem is weighting. Per loan it is unweighted, but my decisions are in dollars, and dollar-weighted severity is much lower than the per-loan average in the test years: 0.15 against 0.27 in 2022, 0.22 against 0.31 in 2019. I would use rmse weighted by the UPB at default.

**Answers to the five questions**

1. **Inputs at default.** The origination file, the default-month state, servicer, modification/deferral flags and ELTV from 2017 are all things I hold in the default month. None of them comes from after default.
   - **Missing input I always have:** a mark-to-market LTV, i.e. the origination value indexed by a house price index (FHFA HPI by MSA or state) to the default month. It is the main severity driver. Freddie's own ELTV covers it only from 2017-04 (94% of rows missing).
   - **Effect of the gap:** without it, the model can follow the market only through `default_month` and `property_state`. That fails exactly when house prices turn, which is the downturn I most need it for.
   - **ELTV revisions (draft issue 6):** a later AVM vintage is a small concern next to this.
2. **Target.** In US mortgage practice this is loss severity on liquidated loans: net of MI, including accrued interest and carry/disposition expenses. I act on it as a number.
   - **Raw vs clipped:** keep the values raw. Values above 1 are real: small balances where carry costs exceed the principal shortfall.
     - They are 7.9% of rows but 37.7% of the squared deviation, so clipping at 1 would remove the part of the loss a reserve most underestimates.
     - Negative values (3.7%) are real gains in rising markets. Practice floors the estimate at 0, not the realised value.
     - Expenses alone exceed the net loss in the 2022 defaults (ratio 1.20 in my run), so recent severity is mostly carry cost.
   - **Denominator:** use the UPB at default (EAD, known at the prediction point), not the removal UPB. The -6.46 minimum is a denominator artefact: removal UPB 19,655 against 146,100 at default, which gives -0.87 on EAD. The 3.72 maximum becomes 1.63.
     - On UPB at default the range is -1.51 to 3.60 and no clipping is needed. MIN_REMOVAL_UPB can probably go; recheck the 12 dropped rows.
     - The US advanced-approaches definitions in 12 CFR 217.101 state LGD as economic loss per dollar of EAD (wording from memory; my search did not return the definition text).
3. **One row per decision.**
   - **Default month:** one row per liquidated default is my unit. The last spell is the right default month for severity (median 23 months between spells, so these are separate defaults).
   - **Split:** annual refits tested on next year's defaults match an annual model review.
   - **Crisis-heavy history:** right for me. The downturn LGD has to be calibrated on 2008-2012, so the crisis belongs in training.
   - **What the test windows hold:** 2014-2022 are benign or forbearance years, and 97-220 rows in 2020-2022. So the benchmark scores benign-period severity under rising prices, never a downturn. That is fine as long as it is said.
4. **Would I use it?** As the severity leg, yes, once it has a mark-to-market LTV. I would distrust:
   - the 2020-2022 windows (n about 100 with per-loan SD about 0.5, so an SE of about 0.05 on a window mean);
   - the gap in house-price information before 2017.

   The full Standard Dataset (about 40 times the credit events) is what any practitioner would use, and it would fix the small-window noise (draft issue 7).
5. **Metric.** rmse unweighted matches a count-weighted (Basel "default-weighted") average. For reserves, CRT pricing and the dollar-per-EAD convention, I would weight by UPB at default (MET-15).
   - **Why this weight is cheap:** it is a feature, known at the prediction point, so MET-15 calls for no sample weight.
   - **Why not the other metrics:**
     - R² ranks models like RMSE within a fold.
     - MAE scores the median, the wrong statistic for expected loss (MET-1).
     - A threshold metric does not apply (MET-6).
   - **What else I check:** calibration by segment and by year (predicted vs realised mean). Weighted RMSE captures part of that.

**Gaps, ranked by how much they change the task**

| # | Gap | Effect | What I would change |
|---|---|---|---|
| 1 | Population: credit events only, written up as LGD at default (USE-5, USE-8) | Basel/reserve LGD needs cures. Setting cures, prepaids and reperforming sales to 0 is not their true loss (modification costs, undisclosed reperforming-sale losses), and it would turn 2020 (222 credit events among 11,867 loans that defaulted that year) into a cure classifier | Keep credit events. Rename question/predicted/use_case to loss severity given a credit event (the frequency x severity decomposition of rating agencies, CRT pricing and GSE loss reporting); fit direct under USE-9. Do not zero-fill cures (option B of issue 1 rejected) |
| 2 | No house-price-indexed current LTV before 2017-04 (USE-6) | The main severity driver. Without it the 0.48 to 0.24-0.28 fall in mean LGD across the test windows is learnable only as a time trend | Option: add MTM LTV = UPB at default / (original_upb / original_ltv x HPI(default month) / HPI(first payment month)), using FHFA HPI by MSA (state where MSA is missing). Public data, known at default. Otherwise name the gap in `fit_reason` |
| 3 | Denominator is the removal UPB, not the UPB at default | Artefacts (-6.46, 3.72) and the MIN_REMOVAL_UPB cut | Use `actual_loss / current_upb_at_default`, raw, not clipped |
| 4 | Metric unweighted per loan | Ranks models by small-balance loans that are a small share of dollars | rmse weighted by UPB at default (MET-15); the reason names Baesens' R² as reported, not chosen (MET-5) |
| 5 | Sample instead of the full Standard Dataset | Test windows of 97-300 rows in 2018-2022 | Full quarterly files, if the build cost is acceptable |
| 6 | Test windows are all benign or forbearance years | Downturn behaviour is never tested | Nothing to change; say so in `splits_comment` |
| 7 | Date-limited flags (disaster and assistance from 2014, MI cancellation from 2015) | Minor; years before 2014 are training-only | Keep, empty = no (as implemented) |

**Notes**

- `fit="direct"` in `dataset.py` contradicts its own `fit_reason`, which names the population gap. Whichever way issue 1 goes, the two should agree.
- Actual Loss is net of MI recoveries (13-17% of loss in the crisis years in my run). This is the holder's net loss. A CRT investor's loss is net of MI too, so it fits both actors.

**Sources**

- Freddie Mac SFLLD General User Guide, release 48 (Actual Loss formula, zero-balance codes, ELTV and flag dates), as quoted in `dataset.py`.
- 12 CFR 217.101, definitions of ELGD/LGD/EAD (https://www.law.cornell.edu/cfr/text/12/217.101). My search found the page but not the definition text, so the wording is from memory and not checked.
- Basel II IRB paragraph 468 (downturn LGD, default-weighted long-run average), from memory.
- The builder's tables and my own statistics on the shipped rows.

</details>

<details><summary>Blind review</summary>

**Blind review: freddie_mac_single_family_lgd**

**Verdict: include with changes.** This is a real, standard mortgage LGD task with clear, non-trivial signal and enough rows. Two things need fixing before it can be scored honestly. First, the temporal split ignores how long losses take to be realized. Second, a heavy target tail, including at least one impossible value, dominates any squared-error metric.

I worked only from the clean-room table and task description and the public web: the Freddie Mac user guide, the arXiv 2605.18147 abstract and HTML, and the TabPFNCredit README. I opened no other file.

**What the task is**

- **Who and when.** A mortgage holder or guarantor (Freddie Mac, a bank, a credit-risk-transfer investor) scores a loan at the moment it becomes 90+ days delinquent. Almost every row has `delinquency_status_at_default` = 3, so default means the first 90-day delinquency.
- **What is predicted.** The share of the balance that will be lost once the property is disposed of.
- **What it decides.** Loss reserves (CECL/IFRS 9), Basel A-IRB downturn LGD, loss-mitigation choices, and pricing of credit-risk-transfer deals. This is a real and common use.
- **How the target is built.** The user guide defines Actual Loss as (removal UPB + net sale proceeds) + delinquent accrued interest + expenses + MI recoveries + non-MI recoveries. It covers zero-balance codes 02, 03, 09 and 15 only. `lgd` is consistent with Actual Loss divided by a UPB, roughly `current_upb_at_default`. The ranges look right: median 0.46, about 4% gains, about 8% above 1.
- **Where the rows come from.** The year profile fits Freddie's 50k-per-vintage random sample: 19,141 resolved defaults, peaking in 2009 to 2011.
- **This is not the paper's table.** The paper's Freddie LGD set has 16,002 rows and 20 variables, uses 5-fold random CV, and clips LGD to [0,1]. This table is a different, larger rebuild with an unclipped target and a temporal split.

**Concerns, most serious first**

**1. Temporal split on `default_month` ignores label delay and resolution selection**

**Evidence**
- LGD is only known at property disposition. Typically that is 1 to 3 years after the 90-day default, longer in judicial states.
- A model trained at time T only has labels for defaults resolved by T. The current split gives it every default before T, including ones whose losses were realized after the test window began. That overstates what a deployed model would know.
- The tail of the panel only contains defaults that were already resolved at the data cutoff. Those are the fast, mostly non-judicial resolutions.
- LGD by default year falls steadily: 0.58 (2009), 0.47 (2015), 0.36 (2018), 0.24 (2020), 0.27 to 0.28 (2021 to 2022, about 100 rows each).
- Part of that fall is real (house price gains, MI). Part is the selection above: COVID-era defaults mostly cured, and the ones resolved quickly are not representative.
- The last window (2018-05 to 2022-12) holds 4.5 years of defaults, which is evidence of this thinning.

**Changes**
- Put a gap between train and test of at least the typical workout time, e.g. 24 months on `default_month`. Better: split on disposition date if it can be added (zero-balance effective date), training only on defaults already disposed before the test window starts.
- Stop the test windows a few years before the data cutoff (e.g. defaults up to about 2019 or 2020), so late, selected cohorts are not scored.

**2. Heavy target tail and at least one implausible value**

**Evidence**
- `lgd` runs from -6.46 to 3.72.
- The -6.46 row is a $146k UPB, 84% LTV loan in Mississippi from 2005. It implies a gain of about $944k, which cannot happen. It is almost certainly a source error in a loss component.
- Values above 1 cluster in tiny balances. The 132 loans with UPB at default under $20k have median LGD 1.06, because fixed foreclosure costs are divided by a small denominator. That is real, but extreme.
- The top 1% of rows carry 16% of the target variance overall and 27% in the last window. RMSE and R² in late windows are therefore driven by a few rows.

**Changes**
- Drop or correct rows that are clearly impossible (e.g. LGD < -1).
- Document the definition (numerator, denominator, MI treatment).
- Then make a deliberate choice: either keep the raw target and score with a robust metric (MAE), or cap it to a documented range (e.g. [-0.5, 1.5] or the conventional [0, 1]). Benchmarks in the literature clip to [0, 1], so comparability favours clipping.
- I would not leave an unbounded RMSE on this target.

**3. A few "at default" fields are really disposition-time information**

**Evidence**
- 22 rows have `delinquency_status_at_default` = 999. The source caps the status at 99 and uses "RA" for REO acquisition, so 999 is almost certainly recoded RA. For these loans, the first record treated as the default month is already the REO acquisition, so the snapshot is not at the 90-day point.
- Statuses of 4 to 99 (about 290 rows) mean the loan was first observed well past 90 days, e.g. through missing reports or a deferred start. The snapshot timing differs for these rows.
- The impact is small, but these are values a 90-day-default model would not have.

**Changes**
- Drop the RA rows, or map RA to NaN with a flag.
- Consider limiting the task to loans first observed at status 3, or document the exception.

**4. Leak check: no copies, no obvious leak**

**Evidence**
- 0 duplicate rows. Only 1 duplicate feature row, and only 1 duplicate on static origination attributes.
- One loan gives one row, so there is no entity overlap.
- No column is computed from disposition: no net sale proceeds, no zero-balance date, no expenses.
- `current_upb_at_default`, modification fields, `cumulative_modification_cost` and ELTV are all known at the 90-day point.
- `first_payment_date` is never after `default_month`, and loan age matches the month difference for 87% of rows (the exceptions are modified loans, as the guide describes).

No change needed here.

**5. Preparation details**

- **`eltv_at_default` is missing by design.** The source only populates it from April 2017. In the data it is 0% filled before 2017 and 58 to 83% after, so 94% overall is NaN. Its missingness encodes the period. It is fine to keep as NaN, but describe it so nobody reads its absence as information about the loan.
- **`msa` is NaN for 23% of rows.** For this field, NaN means a non-metro area, not unknown. It is a legitimate category; consider encoding it as "non-MSA".
- **`postal_code` is a 3-digit ZIP prefix with 825 levels and is the top LightGBM gain feature.** It is reasonable, since local foreclosure law and house prices drive LGD, but it is high-cardinality. Keep it as categorical.
- **LTV/CLTV go up to 528.** 96 rows are above 150; these are HARP relief refinances, which are valid. A plausibility cap is unnecessary, but document it.
- **`original_dti` is missing for 1,909 rows.** Older vintages had DTI > 65 or missing DTI. This is fine.
- **Types and encodings are sensible.** Categoricals are categorical, dates are datetime, codes are mapped to labels.
- **`default_month` and `first_payment_date` as datetime features.** With a temporal split, absolute time carries the period drift, as concern 1 notes. Keeping them is defensible, since a deployed model knows the date. Removing them changes R² by only about 0.03 to 0.08.

**6. Signal and size are fine**

Here are my own temporal baselines: expanding windows over the last 45% of rows by time, LightGBM with default-ish settings, and the training mean as the baseline.

| test window | n train | n test | RMSE mean | RMSE LGBM | R² LGBM | R² LGBM without dates |
|---|---|---|---|---|---|---|
| 2011-05..2011-09 | 10,454 | 899 | 0.324 | 0.238 | 0.46 | 0.42 |
| 2012-07..2013-02 | 13,272 | 1,058 | 0.352 | 0.258 | 0.44 | 0.41 |
| 2014-11..2016-04 | 16,242 | 975 | 0.365 | 0.285 | 0.39 | 0.34 |
| 2016-04..2018-05 | 17,217 | 947 | 0.405 | 0.333 | 0.27 | 0.21 |
| 2018-05..2022-12 | 18,164 | 977 | 0.478 | 0.396 | 0.17 | 0.14 |

- Random 5-fold CV R² is 0.44 (0.46 on the [0,1]-clipped target). That is in line with typical mortgage LGD results.
- The task is not trivial, and no single feature solves it.
- Each test window has about 900 to 1,000 rows, which is enough to score.
- The falling R² in late windows is the combination of concerns 1 and 2.

**7. Training weight**

`task.md` names no weight column, so nothing to assess.

**What I could not check**

- **The exact LGD formula used in this preparation:** which denominator (current UPB vs removal UPB), whether delinquent accrued interest and MI recoveries are included, and whether zero-balance code 15 (whole-loan sales) is included. I inferred them from the value ranges only.
- **The data cutoff and disposition dates**, so I could not measure each default's resolution lag or how many late defaults were excluded as unresolved.
- **The exact 9 test windows.** task.md gives only the count, so I used my own windows.
- **Whether the -6.46 row is a source error or a preparation error.** I did not download the raw Freddie files.
- **Paper Appendix F** (dataset details) was not in the parts of the paper HTML I could read.
- **Licence terms.** Freddie Mac's SFLLD needs registration and terms acceptance. I did not review whether redistributing a derived table is allowed.

</details>

<details><summary>Task gamer</summary>

**Task gamer: freddie_mac_single_family_lgd**

**Verdict:** I found no exploit worth more than about 0.01 RMSE. The two leak-shaped gains (training labels that arrive after the test start, and a row count per month taken over all rows) are 0.002 to 0.011 and mixed across splits. The real problems are elsewhere: a few extreme LGD values decide the metric, the newest test windows are small, and the newest years carry a selection by disposition that I cannot measure.

Honest baseline: untuned LightGBM on `features()`, mean RMSE 0.3657 over 9 windows (per split 0.299 to 0.458). For reference, predicting the training mean gives 0.4381. Noise floor: adding a random column moves the mean by 0.0005 to 0.0018, and changing the seed with bagging moves it by up to 0.0025.

**Exploits, ranked by gain**

| # | Exploit | | Honest score | Exploited score | Gain (per split, range) | A deployed model has it? | Fix |
|---|---|---|---|---|---|---|---|
| 1 | Training on rows whose loss was known only after the test start. The gap between train and test is 5 to 12 months, and dispositions take 1 to 3 years | | 0.3770 (drop the last 36 months before test) / 0.3679 (drop the last 24) | 0.3657 (shipped) | +0.011 (−0.012 to +0.034) / +0.002 (−0.019 to +0.020) | No | Drop training rows whose disposition date falls after the test window starts. The builder has that date; the kit does not. |
| 2 | Rows per default month counted over train and test (a transductive proxy for the release-end selection) | | 0.3657 | 0.3636 | +0.002 (−0.003 to +0.012, almost all from r0f0) | No | None needed: the gain is at the noise floor. |

**Flaws that hurt an honest model**

| # | Flaw | | Shipped / naive | Honest choice | Effect |
|---|---|---|---|---|---|
| A | Old and crisis-era training rows (LGD level 0.49 to 0.58 in 2008 to 2012) against test years at 0.24 to 0.48 | | 0.3657 (all rows) | 0.3559 (last 5 years only) | Recency helps by 0.010. Dropping only 2008 to 2012 is mixed (0.3688). |
| B | Heavy tails decide the RMSE: LGD runs from −6.46 to 3.72. The top 2% of test rows give 18–40% of the squared error. | | 0.3657 | 0.3626 (train on the target clipped to [−1, 2]) | Without test rows where abs(lgd) > 1.5 (3 to 9 per window), RMSE falls by 0.01 to 0.12 per split. |
| C | Small newest windows: 97 and 109 test rows in r0f0 and r1f0 | — | — | — | Two rows make 31–40% of the squared error there, so ranks on these windows are mostly noise. |

**Mechanisms**

1. **Labels that arrive late (exploit 1).** Each training set ends 5 to 12 months before its test window. A loss is known only once the loan is disposed of, which usually takes 1 to 3 years after default. A holder predicting at the test start would not yet know the loss for rows that defaulted in the last one to three years. Removing the last 36 months of training rows raises the mean RMSE by 0.011, but r7f0 and r8f0 improve, so part of that change is just fewer rows. Removing the last 12 months *improves* the score (0.3639). Mildest fix: cut training rows by disposition date rather than default month, or set the gap to the typical time to disposition.
2. **Month row count (exploit 2).** The count falls from about 25 rows a month in 2019 to about 8 in 2021 and 2022, because only loans disposed of by the data cut are in the file (and the COVID foreclosure moratorium also played a part). As a feature it gives +0.002, which is inside the noise floor.
3. **Selection by release end (not measurable here).** Test windows for 2020 to 2022 only hold loans that were already disposed of: mean LGD 0.24 to 0.31, against 0.49 for the training sets. The kit has no disposition date, so I cannot separate this selection from house-price growth. I could not exploit it: a recalibration to the level of the last 24 months of training gives 0.3661, and even an oracle level shift that uses the test labels gives only 0.3604.
4. **Flaw A.** The level and its drivers changed after 2012. Training only on the last 5 years beats training on all rows in 7 of 9 splits.
5. **Flaws B and C.** In the extreme rows the loss is divided by a small unpaid balance (for example LGD 3.72 on a $3,069 balance) or is a large gain (−6.46). No feature predicts them well. Mildest fix: clip or winsorise the target, for example to [−1, 2], or score with MAE or a trimmed RMSE. Also merge or drop windows with fewer than about 200 rows.

**Attacks that found nothing**

- Row order: rows are sorted by default month. Within a month, position is unrelated to the target (Spearman −0.001).
- Copies: only one pair of rows shares 14 origination fields, and both are in the same month with different LGD. Adding the target of the nearest training row gives 0.3653 (noise). The median distance to the nearest neighbour is 0.77 to 1.02 standardised units, so there are no near-copies.
- Each feature alone: the best is the original interest rate at 0.417 (ELTV 0.419). None comes close to the full model at 0.366.
- Formats:
  - The number of decimals in `lgd` is flat over the years.
  - Balances rounded to $1,000 (270 rows) have LGD 0.461 against 0.489.
  - Balance equal to the original balance (156 rows): 0.469.
  - Missing values: ELTV present only from 2017 (LGD 0.304, an era effect); MI cancellation present in 184 rows (0.178); DTI missing in 1,909 rows (0.40). These are all legitimate signal or era effects, not leaks.
- Delinquency status at default above 3 (316 rows) or 999 (22 rows, probably REO acquisition): the snapshot was not taken at the start of the spell. Flags for these rows add 0.0000.
- Loan age that does not match the dates (2,490 rows): every one is a modified loan, because modification resets the age. As a feature it gives +0.0013 (noise, and legitimate).
- Balance ratios (current over original, amount paid down): +0.003. This is legitimate signal, not a lookup of the loss.
- Train-versus-test classifier: AUC 0.94 even without dates (newer vintages, servicers and fields). Importance weighting makes things worse (0.4233).
- Dropping the date features: worse (0.3709 and 0.3748), so the dates are useful and legitimate.
- Huber loss: 0.3648 (noise).
- Looking rows up in the public Freddie Mac loan-level files is possible (the loan-level origination and performance data are public). Not ranked.

**Not checked**

- Disposition dates and disposition types (short sale, REO, note sale). The kit has neither, so I could not measure the release-end selection or cut training rows by when their labels were known.
- How the "last 90+ day spell" is chosen. It is fixed with hindsight, so a holder at an earlier spell of the same loan would not know that spell is the last. Rows of modified loans (13%) may carry this, but I could not test it without the earlier spells.
- How the LGD itself is built: which costs, MI recoveries and accrued interest it includes, and why some values are below −1. The benchmark repository does not include the build code.

Sources: [Freddie Mac SF loan-level dataset](https://www.freddiemac.com/research/datasets/sf-loanlevel-dataset), [user guide](https://www.freddiemac.com/fmac-resources/research/pdf/user_guide.pdf), [Philadelphia Fed WP 19-19 (selection into liquidation)](https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2019/wp19-19.pdf), [TabPFNCredit repository](https://github.com/andreasgoethals/TabPFNCredit).

</details>

<details><summary>Precedent check</summary>

**freddie_mac_single_family_lgd: precedent check (2026-12-16)**

Issue numbers in this report are the builder's draft numbers: draft 1 (population) = review issue 2, 2 (target scale and denominator) = 3 and 7, 3 (windows) = H, 4 (default month) = 4, 5 (date-limited features) = 5, 6 (ELTV) = 6, 7 (sample or full data) = 9.

Scope: the builder's implemented choices and draft issues 1-7 (builder_report.md), the definition and the record, against
siblings (lgd, mortgage, freddie_mac_single_family_default, fannie_mae_single_family_loan_performance,
fannie_mae_multifamily_loan_performance_lgd, lending_club, bondora_p2p_loan_default, prosper_loan_data) and the closest
precedents in the other definitions and the knowledge files. Read-only; nothing edited.

**Summary**

| # | Decision (as implemented) | Verdict | Closest precedents |
|---|---|---|---|
| 1 | Population: credit events only, `fit="direct"`, no `Selection Bias` marker | **departs without a reason** (USE-8, a Must, and the selection-bias pattern) | selection.md "Selection bias" (Lennart, 2026-10-27); eryhemato_squamous_disease; lt_vehicle_loan_default_prediction (marker) |
| 2 | Split: `label_known_on` filter, **no gap**, for a variable delay of 12-25 months (median) | **departs without a reason** | sf_permit_time (filter + six-month gap, Andrej 2026-11-10); fugaku_hpc_job_failure_1m (filter + one-day gap, Andrej 2026-11-24); SPLIT-10 |
| 3 | Disaster/assistance flags empty before 2014 filled as "no"/"none" | **departs without a reason** (LEAK-25, a Must) | prosper_loan_data ("missing before, as recorded"); LEAK-25 amendment 2026-10-21 (located by a rule that does not read the label) |
| 4 | ELTV kept although empty on the train side of 4 of 9 windows (`splits_feature_missing_in_test`) | departs from the same curator's closest case, a distinguishing fact exists but is not written down | lending_club (dropped, Andrej 2026-11-11) against fremtpl2 (kept, Andrej 2026-11-20), college_scorecard, home_credit_default_stability_1m (kept, Lennart 2026-11-11) |
| 5 | Target raw ratio, not clipped; MIN_REMOVAL_UPB drops 12 rows | consistent | minimal preprocessing; pricing_game_2017_french_mtpl / frempl clip only where the source task did; LEAK-26 not engaged (no cap in the source) |
| 6 | LAST_DEFAULT_MONTH 2022-12 (12.5% of 2022 defaults still open) | consistent, one tag missing | sf_permit_time (2023 kept at 10.2% open, Lennart 2026-10-01; re-read plan, Andrej 2026-11-10); `Target: Revised Later` as chicago_traffic_crashes |
| 7 | Windows 2014-2022, one year each, annual refit assumed | consistent (sign-off pending, SPLIT-12) | lending_club / mortgage windows (curators, 2026-11-11); SPLIT-15 reason for walking back given (the floor) |
| 8 | Metric `rmse` fallback | consistent | lgd (rmse fallback, 2026-10-21); MET-1/5/8 |
| 9 | Licence: one note, only the definition ships | consistent | evidence.md licence rule (Lennart, 2026-09-23 / 2026-10-21): mortgage, lgd, lucas_topsoil |
| 10 | Source `year="2013"` in the definition, record `2026` | **definition departs** (PROV-9, a Must); the record is right | PROV-9 "a source that grows over time takes the year of the snapshot we pin"; bondora_p2p_loan_default pins its export year 2024 |
| 11 | Default month = start of the last 90-day spell (issue 4) | follows issue 1; no separate precedent | LEAK-22 (framingham_heart_study_fhs, Lennart 2026-10-22) if issue 1 moves to all defaults |
| 12 | Sample files, not the full Standard dataset (issue 7) | consistent | publisher's own random sample; no precedent against |

Drift: none found for one curator on the rules involved. The register's `amendment_due` flag on SPLIT-10 (exceptions
on 11 datasets) is already answered by Andrej's "train as deployed" rewrite of SPLIT-10 as a Must (2026-12-04), which
lives on PR #185 and is **not yet on this branch**; once it lands, decision 2 becomes a Must question, not a Should.

**Per decision**

**1. Population and fit (issue 1)**

- Facts: rows are only the defaults that ended in a credit event with a disclosed loss (19,509 of 65,865 loans that
  reached 90 days; 12,659 cured, 22,317 prepaid, 5,712 sold reperforming). `fit_reason` itself says the holder
  "cannot know at default" which loans those are, yet `fit="direct"` (code comment: "approximate is option C").
- Rule: USE-8 (Must) and selection.md, "Selection bias" (Lennart, 2026-10-27): the marker stays whenever the rows are
  not drawn from the population the use case predicts for; the fit is direct only when the real setting has the same
  bias, approximate when it does not. The holder at default meets every default, cures included, so the setting does
  not share the selection.
- Precedents: eryhemato_squamous_disease (kept, approximate, marker); lt_vehicle_loan_default_prediction (marker on a
  credit record). Distinct from the "granted loans only" pattern (a selection before the prediction point, accepted as
  a valid task): here the selection is after it (LEAK-22: framingham_heart_study_fhs, Lennart 2026-10-22, "dropping it
  selects the cohort on the future").
- Verdict: whatever issue 1 decides, option A (implemented) needs `fit="approximate"` and `Selection Bias` on the
  record; only option B (every default, cures at 0) makes `direct` consistent. Issue 1's option A as drafted and the
  definition disagree with the rule.

**2. Gap for the variable label delay**

- Facts: `label_known_on="loss_known_month"` keeps a training row only when its loss was disclosed before the window;
  no gap. The median default-to-disposition time is 12-25 months (p90 53). The splits comment says the filter means "no
  slow, costly disposition still open then trains the model", but the effect is the reverse of a cure: the defaults of
  the last one to two years before each window enter train only when they resolved fast, so the newest training rows
  are the quick dispositions (the builder's own release-end numbers show the lean: 2024 median 15 months, 2025 6, against
  17-25).
- Rule: SPLIT-10 (Should on this branch): "train on the rows whose outcome is known by the window's start, with a gap
  of about the label's delay ... Why: without the gap the newest training rows are the fast ones". The 11-05 wording
  sets a gap "where a measurement shows ... a selection by the outcome at the release end": the builder measured one.
- Precedents: every other variable-delay definition with `label_known_on` also has a gap: sf_permit_time (six months,
  Andrej 2026-11-10, issue 1 C), fugaku_hpc_job_failure_1m (one day, Andrej 2026-11-24). Fixed-horizon credit sets
  (prosper_loan_data, bondora_p2p_loan_default gap=12) are not comparable: their fixed horizon removes the selection.
- Verdict: departs without a stated fact. Not raised as an issue by the builder; issue 3 (H windows) should carry it.

**3. Flags recorded only from 2014 filled as "no" (issue 5)**

- Facts: `FLAG_FILLS` turns empty disaster-delinquency and borrower-assistance flags into "no"/"none" in every year;
  the user guide says they are populated only from January 2014, so before then "empty" is "not recorded".
- Rule: LEAK-25 (Must): "no event" mixed with "not recorded" is out unless the recording process is recovered; here it
  is recoverable by a date rule that does not read the label (the 2026-10-21 amendment's sense).
- Precedent: prosper_loan_data (same batch) keeps date-limited fields "missing before, as recorded". The MI-cancellation
  code 7 before 2015 is already set missing in this definition, so the two flags are treated unlike a third field of the
  same file.
- Verdict: departs without a reason; the builder's issue 5 option B is the consistent one.

**4. ELTV and `splits_feature_missing_in_test` (issue 5/6)**

- Facts: ELTV filled only from April 2017; the 2014-2017 windows train on zero ELTV values, the 2018-2022 windows on a
  few percent (96% missing on the newest train side), test 60% filled.
- Precedents by the same curator, opposite outcomes: lending_club issue 3 (Andrej, 2026-11-11, B: 14 fields first
  reported December 2015 dropped, "no window can learn from them"); fremtpl2 (Andrej, 2026-11-20: BonusMalus kept,
  "a pricing model meets a factor once it starts being recorded, and block 6's window learns it from block 5"). Lennart
  kept the start-of-recording columns of college_scorecard, home_credit_default_stability_1m, anes_voting_2026,
  onlinenewspopularity, wisconsin (all 2026-11-11).
- Distinguishing fact (not yet written): later windows do learn ELTV from earlier rows (fremtpl2-like), unlike
  lending_club where no training side held a value; but four windows here are lending_club-like. The warning may be
  accepted only with the curator's decision (definitions.md), and none is recorded yet, which is correct.

**5. Target scale (issue 2)**

- Raw ratio as published follows minimal preprocessing; LEAK-26 concerns a cap the source applied, and Freddie Mac
  applies none. pricing_game_2017_french_mtpl and frempl clip negative claim totals to 0 because the source task did
  (AIcrowd); Baesens et al. are a later user of this release, not its source task, so their [0, 1] clip is an option,
  not a precedent that binds. Consistent either way; the builder correctly leaves it open.
- MIN_REMOVAL_UPB drops 12 rows on a field known only at disposition (a selection on part of the outcome, tiny);
  option D of issue 2 (UPB at default as denominator) would remove the need. Worth one line in issue 2, not a departure.

**6. Release-end cut and target revisions**

- Cut at 2022 with 12.5% still open is close to sf_permit_time's 2023 at 10.2% (kept). sf_permit_time added a saved list
  of open ids and a re-read date (Andrej, 2026-11-10); the same plan fits here (the next Freddie Mac release).
- The notes say Freddie Mac updates a disposed loan's loss in later releases: that is `Target: Revised Later`
  (splits.md tag list: "assigned, then updated"), which the record does not carry (it has `Target: Varying Delay`
  only; chicago_traffic_crashes and ieee_fraud_detection carry both). A tag fact to add, not a curator choice.

**7-9, 11-12. Consistent**

- Windows: annual windows walking back from 2022 with the floor named as the reason for not reaching earlier years
  (SPLIT-15 asks for that reason; given). Refit cadence assumed: SPLIT-12 sign-off is issue 3.
- Metric: lgd's rmse fallback (2026-10-21) and the same Baesens ranking argument.
- Licence: one note plus the Source field, never a verdict reason (evidence.md; mortgage, lgd, lucas_topsoil).

**10. Source year**

- PROV-9 (Must): "A source that grows over time (a public register, a scraped site, a monthly archive) takes the year of
  the snapshot we pin." Freddie Mac's file is refreshed quarterly (release 48 pinned, 2026). bondora_p2p_loan_default
  pins `year="2024"` "the year of the export we pin (PROV-9: a source that grows over time)". The record's `2026` is
  right; the definition's `2013` (and its BibTeX) departs. Side note, outside this dataset's scope:
  fannie_mae_single_family_loan_performance's record has `2013` on the same reasoning.

**Reflection prompts (one per departure without a reason)**

**P1. Population: keep `fit="direct"` without `Selection Bias` while the rows are chosen by what happens after default?**

* **Problem:**
  - The rows are only the 19,509 of 65,865 defaults that ended in a credit event; `fit_reason` says the holder cannot
    know at default which loans those are, yet the fit is `direct` and the record has no `Selection Bias`.
  - USE-8 and the selection-bias pattern set the fit by whether the real setting shares the selection; the holder at
    default meets every default, cures included.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Exception: LGD is by convention "loss given a workout" | keep direct, record the fact that the use case (workout LGD for resolved defaults) is defined on resolved loans | matches Freddie Mac's Actual Loss and Baesens et al.'s LGD1 | the stated use case (reserve and capital at default) includes cures; the use case text would have to change |
  | b | Treat as the precedents (as issue 1 A or C) | `fit="approximate"`, `Selection Bias` on the record, `fit_reason` names the selection | consistent with eryhemato_squamous_disease and the 2026-10-27 rule | none beyond the label |
  | c | Every default, cures at 0 (issue 1 B) | removes the selection; `direct` then holds | the LGD the holder acts on | a two-regime target; a cure definition (issue 4) |

* **Recommendation:** b unless c is chosen in issue 1; a only with the use case rewritten to workout LGD.

Rules: **USE-8** (Must); selection.md "Selection bias" (Lennart, 2026-10-27); **LEAK-22** (Must; framingham_heart_study_fhs, Lennart 2026-10-22); **USE-5** (Must).

**P2. Split: no gap for a delay of one to two years, unlike sf_permit_time and fugaku?**

* **Problem:**
  - The train side keeps only losses disclosed before the window, with no gap; with a median of 12-25 months to
    disposition, the defaults of the year or two before each window enter train only when they resolved fast.
  - sf_permit_time (Andrej, 2026-11-10) and fugaku_hpc_job_failure_1m (Andrej, 2026-11-24) use the same filter and add
    a gap; the builder measured the release-end lean SPLIT-10 names as the trigger.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Exception: the default month is a feature and the windows are a year long, so the lean is confined to the last months of train | keep no gap, record the measured size (mean LGD of the train rows defaulting in the 12-24 months before each window against the same months read at the cutoff) | no floor cost | needs the measurement; under PR #185's Must wording no exception for a measured selection |
  | b | Treat as the precedents: a gap of about the delay (12 or 24 months) | `TemporalSplits(..., gap=...)` with the filter kept | consistent with sf_permit_time and fugaku; train as deployed | train shares fall; the 2014-2015 windows may go under 50% (then later or fewer windows, else the floor exception) |
  | c | Reopen sf_permit_time / fugaku to match | drop their gaps | one practice | reverses two decisions of the same curator |

* **Recommendation:** b, with the train shares per gap length in issue 3 (H windows); a only if the measured lean is
  negligible and #185 is not merged.

Rules: **SPLIT-10** (Should here; Must as rewritten on PR #185, Andrej 2026-12-04); **SPLIT-9** (Must); **SPLIT-14** (Must).

**P3. Flags not recorded before 2014 filled as "no"?**

* **Problem:**
  - The disaster-delinquency and borrower-assistance flags are populated only from January 2014, but empty values of
    every year become "no"/"none", mixing "not recorded" with "no".
  - prosper_loan_data in the same batch keeps its date-limited fields missing before their start, and this definition
    already sets MI cancellation missing before 2015.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Exception: every test window starts in 2014 or later, so test rows never carry the mixed value | keep the fill, note it | no change | train rows of 2008-2013 still read "no" for "unknown"; LEAK-25 is a Must, so this is an amendment, not an exception |
  | b | Treat as prosper_loan_data (issue 5 B) | apply `FLAG_FILLS` only from 2014-01 on; missing before | consistent; the date rule does not read the label | none found |

* **Recommendation:** b.

Rules: **LEAK-25** (Must; amended 2026-10-21, Lennart); **CLEAN** minimal preprocessing.

**P4. Keep ELTV though four windows train without a single value, when lending_club dropped such fields?**

* **Problem:**
  - ELTV starts in April 2017: the 2014-2017 windows train on no ELTV value, the 2018-2022 windows on a few percent,
    and test rows are 60% filled.
  - Andrej dropped lending_club's 14 fields "no window can learn from" (2026-11-11) and kept fremtpl2's BonusMalus
    because a later window learns it (2026-11-20); ELTV sits between the two.
* **Options:**

  | | Option | What it does | Pro | Con |
  |---|---|---|---|---|
  | a | Exception as fremtpl2: later windows learn it, and it is the main LGD input known at default | keep, accept `splits_feature_missing_in_test` with the CC line naming the fact | the deployed model met ELTV once recorded | four windows test a column their model never saw |
  | b | Treat as lending_club | drop ELTV | no column a refit could not learn | loses the strongest input of 2017+ defaults |
  | c | Keep ELTV, test only windows whose train side holds it | windows from 2018 on | consistent with both | fewer windows (SPLIT-15 count), or overlapping ones |

* **Recommendation:** a, written as the fremtpl2 fact, together with issue 6 (Revised Later).

Rules: **SPLIT-32** (Should); definitions.md `splits_feature_missing_in_test` (accept only with the curator's decision); **LEAK-10** (Must).

**P5. Source year 2013 in the definition, against PROV-9 and bondora?**

A metadata fix, not a choice: set the definition's `year` (and BibTeX year) to 2026, the pinned release 48, as the
record has and as bondora_p2p_loan_default does; keep "first released March 2013" in the BibTeX note. If the curator
prefers 2013 (the first release), that is an amendment of PROV-9's growing-source clause, not an exception.
[PROV-9 (Must)]

**Tag facts to add (no choice involved)**

- `Target: Revised Later` (Freddie Mac updates disposed losses in later releases; the notes say so).
- `Selection Bias` unless issue 1 moves to all defaults (P1).

</details>

<details><summary>Advocate</summary>

**Advocate, opening brief: freddie_mac_single_family_lgd (2026-12-16)**

Issue numbers in this report are the builder's draft numbers: draft 1 (population) = review issue 2, 2 (target scale and denominator) = 3 and 7, 3 (windows) = H, 4 (default month) = 4, 5 (date-limited features) = 5, 6 (ELTV) = 6, 7 (sample or full data) = 9.

Position: ship, after small fixes that keep the task, the rows and the split as defined. Six points argue for the
shipped choices. The last point lists the real problems the evidence agents found, each with its mildest fix. My own
check ran on the 19,141 rows rebuilt with the definition's filters.

**1. The split already trains as deployed. A further gap would remove rows the holder has (SPLIT-10, SPLIT-9, SPLIT-14)**

- **Claim.** The per-row filter `label_known_on="loss_known_month"` (zero-balance month + 3) is the gap SPLIT-10 asks
  for. The blind reviewer's and the task gamer's "no gap / late labels" concerns were written without seeing it.
- **Evidence.**
  - Split auditor: 0 train rows have a loss disclosed at or after the window start, in all 9 splits.
  - Split auditor: the release confirms the lag to the month (losses filled up to ZB 2026-03, null for 2026-04 to 07).
    Claim auditor claims 7 and 16 hold.
  - The gamer's exploit 1 ("drop rows whose loss came after the test start") is what the filter already does. The gamer
    could not apply it because the kit has no disposition date. Its blanket proxy (drop the last 24 or 36 months) gains
    +0.002 / +0.011 RMSE, and the sign changes across splits (−0.019 to +0.034).
- **Rule.** SPLIT-10 on this branch (Should) and as rewritten on PR #185 (Must): "Training only on the rows whose
  outcome is known by the window's start ... meets the rule without a further gap."
- **Against the precedent checker's P2.** sf_permit_time and fugaku do not settle this. The rule text wins over a
  precedent (principles, Conflicts). The fast-disposition lean is real:
  - my check: the defaults of the 24 months before each window that train have mean LGD 0.10-0.42, against 0.25-0.47
    for the same months read at the cutoff;
  - but those are exactly the losses the holder knows at the refit. A further gap removes them (52-1,147 rows per
    window), so the model trains on less than the holder has. That is not "as deployed".
  - `default_month` is a feature, so the model can place these rows in time.
- **Release end.** It is cut cleanly. 2022 is 12.5% open. The measured tilt on that window's mean is about −0.01 to
  −0.02 (claim auditor 20, split auditor). That is close to sf_permit_time's kept 10.2% (precedent checker,
  consistent).
- **The gap would be cheap.** A 24-month gap keeps the floor: the 2014 train side falls from 11,816 to 10,669 rows,
  56% of all rows. So the floor is not my argument; the rule text is. Per #185 the gap is raised as a sign-off issue
  anyway, with option E (`label_known_by="train_end"`) for a public-file user.

**2. No leak in 41 features (LEAK-10, P4)**

- Every feature is origination data or the loan's own record in the default month. No outcome field ships, and
  `loss_known_month` is split-only (claim auditor 1, 31).
- The column auditor's timing tests:
  - cumulative modification cost: 0 mismatches over 1,461,032 monthly records;
  - age, remaining months and rate: not rewritten by later modifications;
  - servicer: as of each month (3,790 loans were transferred after default and keep the old name);
  - ELTV: a monthly series (it changes on 68% of consecutive pairs), not one later lookup.
- Probes: no single feature has positive R² and there are 0% copies. There is one row per loan (19,141 unique ids), so
  no entity crosses the split.
- The gamer's best exploit is +0.011, inside the mixed-sign range. Nearest-neighbour target lookup and row order give
  nothing.

**3. A real use case with a direct fit, once it is named as severity (USE-9 narrows USE-8; USE-5)**

- **Concede.** As written ("LGD" for reserves and Basel, cures included), `fit="direct"` contradicts its own
  `fit_reason` (claim auditor 37, domain practitioner, precedent checker P1). It cannot ship that way.
- **Mildest fix.** Rename question, use_case and predicted to *loss severity given a credit event*, keep `direct`, and
  add `Selection Bias`, with `fit_reason` naming the selection.
- **Why this is not a rephrasing to excuse a gap** (the weighed factor against USE-9):
  - The frequency × severity decomposition is how rating agencies, CRT pricing and GSE loss reporting model mortgage
    loss (domain practitioner).
  - Freddie Mac's own Actual Loss exists only for credit events.
  - Baesens et al.'s LGD1 uses the same population (claim auditor 33).
  - A severity leg is applied to loans that liquidate, so its setting has the same selection. Under USE-8 the fit is
    then direct and the marker stays (Lennart, 2026-10-27).
- **Against issue 1 B** (all defaults, cures at 0): the practitioner rejects it.
  - Reperforming sales have no disclosed loss, so 0 is false for them.
  - It turns 2020 into a cure classifier: 222 credit events among 11,867 loans that defaulted that year.
  - It would change what the target means (USE-5).

**4. The raw target and rmse are defensible. Fix the reason text (MET-1, MET-5, MET-11; LEAK-26 not engaged; minimal preprocessing)**

- **Raw target.** Freddie Mac applies no cap, so LEAK-26 does not apply. Clipping would be our own preprocessing
  (precedent checker 5: consistent).
- **The tails are real** (practitioner): values above 1 are carry costs on small balances, and values below 0 are real
  gains. Clipping at 1 removes 37.7% of the squared deviation, which is the part a reserve most underestimates.
- **Squared error fits the decision.** Reserves need the mean, and MAE would fit the median: in 2022 the median is
  0.10 against a mean of 0.27 (MET-1).
- **Precedent.** `lgd` (rmse fallback, 2026-10-21).
- **Concede.** The fallback reason misstates the paper (claim auditor 34): R² is its primary metric. The mildest fix
  is to reword it: the paper's R² is on a [0, 1]-clipped target and clipped predictions (MET-3), and within a fold R²
  ranks models as RMSE does.
- **Concede.** The 11-18% of rows outside [0, 1] carry 46-61% of the dummy's error (claim auditor 36). The mildest fix
  that keeps the raw target is the practitioner's denominator, the UPB at default:
  - it is EAD, known at the prediction point;
  - the range becomes −1.51 to 3.60 (−6.46 becomes −0.87);
  - `MIN_REMOVAL_UPB`, a cut on a field known only at disposition, is no longer needed.
  - This is a re-target for the curator (issue 2 D), not a reason to hold the dataset.

**5. Worth benchmarking: clear signal, every fold scorable (TP-1 to TP-3, SPLIT-14, SPLIT-15, MET-2)**

- **Signal.** LightGBM skill is +0.362 (R² 0.22). The best single feature gives +0.04. The gamer's honest model scores
  RMSE 0.366 against 0.438 for the mean. The blind reviewer gets R² 0.17-0.46 on its own windows: "the task is not
  trivial".
- **Windows.** All 9 reach the target. Test rows run 97-920 (all at least 33), and the train sides hold 62-97% of the
  rows. The tree walk ends at `L-ORDER.windows`, matching the shipped leaf, and the split auditor's verdict is "right".
- **Concede.** The 97- and 109-row windows are noisy. Two rows make 31-40% of their error (task gamer).
  - Merging them (2-year windows, option C) loses the target count.
  - Half-years (option D) drop 2014-2017.
  - SPLIT-14's minimum is met, so the windows stay.
  - The full Standard Dataset (issue 7) is the real cure, for later.

**6. Faithful data and provenance (P5; PROV-9, evidence licence rule)**

- **Faithful data.** Actual Loss rebuilds to the cent on 19,681 of 19,681 rows. 31 of 38 claims hold. The 4 refuted
  claims are wording or counts (HARP sentence, null-loss months, `MIN_REMOVAL_UPB` range, metric reason) and change no
  decision.
- **Licence.** It is one note, and only the definition ships (precedents: mortgage, lgd).
- **Fix now.** Set `year` to 2026 (release 48) in the definition and its BibTeX, as the record has. PROV-9 is a Must,
  and bondora is the precedent.

**7. The real problems: fix them in the definition, none excludes the dataset (remedy ladder; LEAK-25, USE-7, SPLIT-32, CLEAN-12)**

| Problem | Fix | Rule |
|---|---|---|
| Disaster and assistance flags filled "no"/"none" before 2014, when they were not recorded (81% of rows, all train-side) | Set them missing when the default month is before 2014-01. The rule does not read the label, and it matches this definition's own MI-cancellation handling and prosper_loan_data | LEAK-25 Must; column auditor 1, precedent checker P3 |
| REO acquisition coded 999 in a months-past-due column (22 rows) | Drop the 22 rows, the same rule that drops the 232 code-03 events without a 90-day spell | USE-7, CLEAN-11/12; column auditor 2 |
| ELTV only from 2017-04 (`splits_feature_missing_in_test`) | Keep it and accept the warning on the fremtpl2 fact: the later windows learn it from earlier rows, and it is the main severity input known at default. Curator's decision | SPLIT-32; precedent checker P4 a |
| Losses updated in later releases | Add the `Target: Revised Later` tag (a fact, no choice) | precedent checker 6 |
| Wording | Fix the HARP sentence, the null-loss months and the `MIN_REMOVAL_UPB` range. Optionally add `ignore_index=True` in `_prepare_raw_files` | claim auditor |

These are independent quality and validity items, each fixed in the definition (principles, "How to decide" 4 and 5).
None of them touches the task, the rows' meaning or the split. A Must (LEAK-25) is met by the fix, not by an
exception.

**Advocate, rebuttal: freddie_mac_single_family_lgd (2026-12-16)**

Of the critic's seven points, five are conceded in full. Point 5 is conceded in part: the wording, and the weight as an
option. Two parts are disputed:

- point 4, a further gap on top of the label filter;
- point 5, the UPB weight as a Must.

No new fact came up apart from the critic's tail table. It matches my own measurement and changes nothing
below.

**Point 1, population and fit: concede. We agree.**

- **What we agree on:**
  - Rename the question, `predicted` and the use case to *loss severity given a credit event*, and keep `direct`
    (USE-9).
  - Add `Selection Bias`, and name the selection in `fit_reason`. USE-8 and selection.md keep the marker either way
    (Lennart, 2026-10-27).
  - If the curator rejects the rename, `fit="approximate"`.
  - Do not zero-fill cures.
- **Last spell.** The critic's remark is right and follows from the rename. Conditional on liquidation, the last spell
  is the default that led to the loss (median 23 months between spells, domain practitioner).

**Point 2, the denominator known only at disposition: concede.**

- I called this a re-target for the curator. The critic grounds it in a rule, and the rule holds: USE-5 asks for the
  quantity the actor acts on.
- The LGD convention is loss per dollar of EAD, and EAD is the balance at the prediction point. The removal balance is
  recorded with the outcome, which MET-15's reasoning calls "part of the label".
- The fix keeps the raw, unclipped target and removes the artefacts:
  - −6.46 becomes −0.87;
  - the range becomes −1.51 to 3.60;
  - `MIN_REMOVAL_UPB` goes, and with it a cut on a disposition-time field.
- **What follows:** `lgd = actual_loss / current_upb_at_default`, then re-run the dataset check and the task probe.
  The 12 dropped rows come back, and their LGD on EAD is read before they ship. The clip and winsorise options of
  issue 2 then lose their main reason.

**Point 3, flags not recorded before 2014: concede.**

- This was my point 7 as well. LEAK-25 is a Must, and the fix is one date rule that does not read the label.

**Point 4, a further gap on top of the label filter: dispute.**

- **The facts are agreed.** The critic's table matches my measurement. The recent defaults the filter admits are the
  fast and cheap ones:
  - last 24 months, mine: 0.10-0.42 kept, against 0.25-0.47 for the same months read at the cutoff;
  - last 24 months, the critic's: 9.7% of the 2014 train side and 0.3-3.3% of the later ones.
- **The rule settles it.** SPLIT-10, as rewritten by Andrej on 2026-12-04 (PR #185, Must), says: "Training only on
  the rows whose outcome is known by the window's start (a delivery, a recorded sale) meets the rule without a further
  gap."
  - That rewrite replaced the 2026-11-05 "a measurement shows a selection ... a gap is set" wording that the critic
    leans on.
  - The newer curator decision wins (principles, "Who decides").
  - Under either wording, the filter is the exact form of "train as deployed".
- **Why the lean is not a defect of the split.** The rows in that slice are losses the holder knows at the refit.
  - A real holder refitting in January 2022 has exactly those 52 fast 2020-2021 dispositions and none of the slow ones.
  - A gap removes rows the holder has, so the test measures a model trained on less than deployment gives.
  - SPLIT-10's "Why" describes the bias a model meets when deployed. The benchmark should score that, not hide it.
- **Why the precedents do not bind.**
  - sf_permit_time and fugaku are applications, and the rule text wins over a precedent (principles, Conflicts).
  - fugaku's one-day gap is on submission time, a planning lag.
  - sf_permit_time's case row says its gap was set "since a 1-month gap still censored the slow permits", which is a
    censoring fix, not a filter-plus-gap rule.
- **What I concede.**
  - The critic's option 3: write the measured lean in the splits comment, as a fact and not as an exception, since no
    rule is departed from.
  - #185 asks that every review raise its gap. So the gap goes to the curator as a sign-off issue, with the critic's
    12- and 24-month options and their costs. A 24-month gap keeps the 2014 train side at 56% of all rows, so the floor
    is no obstacle.
- **Recommendation.** No further gap.
- **What would settle it for the mediator.** Two things:
  - whether #185's SPLIT-10 text applies to this branch's review (the precedent checker says it is not yet merged
    here);
  - whether the curator reads the actor as the holder (the filter is exact) or as a user of the public files (option E,
    the 3-month snapshot).

**Point 5, unweighted rmse: concede the wording and the weight as an option, dispute that MET-15 forces it.**

- **Concede.**
  - Reword the fallback reason (claim 34). R² is the paper's primary metric, on a clipped target (MET-3).
  - The small-window noise is a value note, not a reason to exclude.
- **Dispute: MET-15's Must does not trigger after point 2.**
  - MET-15 is a Must for a *realized* denominator. Once the denominator is the UPB at default, it is a feature known at
    the prediction point.
  - MET-15 itself says such a weight "needs no sample weight", and that a decision "per loan or per contract" is scored
    unweighted.
  - The use cases split:
    - reserves and CRT pricing sum dollars (weighted);
    - the Basel IRB LGD is the default-weighted average (practitioner: unweighted rmse "matches a count-weighted
      (Basel 'default-weighted') average").
  - Both are named in the use case, so the weight is a weighing call under MET-1 and MET-10, not a Must.
- **What follows.** The curator chooses between two options, each with its basis:
  - unweighted (Basel, per default);
  - weighted by `current_upb_at_default` as a scoring column (reserves, pricing).
- **Mild preference: unweighted.** The task is per default, and a dollar weight would let the few largest balances set
  the score in the 97- and 109-row windows, which compounds the noise the critic raises.

**Point 6, ELTV and the 999 REO status: concede.**

- **ELTV.** It goes to the curator. My recommendation is to accept the warning on the fremtpl2 fact. The possible
  `Features: Revised Later` is untested with one release, so it is noted as "possible".
- **REO status.** Drop the 22 rows, by the same rule as the 232 events dropped for having no 90-day spell.

**Point 7, metadata and text: concede.**

- Set `year` to 2026 (PROV-9).
- Add `Target: Revised Later`.
- Fix the HARP and null-loss sentences.
- Use `ignore_index=True` in `_prepare_raw_files`.

**Net**

- **Agreed: ship after changes.** The changes are:
  - the severity rename and `Selection Bias`;
  - the EAD denominator, with `MIN_REMOVAL_UPB` removed;
  - the flags missing before 2014;
  - the 22 REO-status rows dropped;
  - the year, the tag and the text fixes.
- **For the curator:**
  - the gap (I argue for none, with the lean written down);
  - the metric weight (a weighing call);
  - ELTV.

</details>

<details><summary>Critic</summary>

**Critic, opening brief: freddie_mac_single_family_lgd (2026-12-16)**

Issue numbers in this report are the builder's draft numbers: draft 1 (population) = review issue 2, 2 (target scale and denominator) = 3 and 7, 3 (windows) = H, 4 (default month) = 4, 5 (date-limited features) = 5, 6 (ELTV) = 6, 7 (sample or full data) = 9.

Position: ship only after changes. The task is real: US mortgage loss severity, 19,141 rows, LightGBM skill +0.36, no leak found by five agents. I ask for no exclusion. The points below are ordered validity first, then value, then quality. One new measurement covers the tail of the train side under the label filter.

**1. The fit is `direct`, but the rows are chosen by an outcome that comes after the prediction point (USE-8, Must; selection.md "Selection bias")**

- **Problem:** the rows are the 19,509 of 65,865 loans reaching 90+ days that ended in a credit event with a disclosed loss. The other 46,000 cured, prepaid, were sold reperforming or are still open, and none of them is a row. In 2020 the shipped rows are 222 of 11,867 defaults. `fit_reason` says the holder "cannot know at default" which loans these are. Even so, `fit="direct"` (the code comment calls approximate "option C"), and the record has no `Selection Bias` marker.
- **Effect:** the use case as written is "LGD at the default month" for reserves and Basel capital. That setting meets every default, so it does not share the selection. The "last spell" default month is also chosen with hindsight, which is only valid if the task is conditional on liquidation.
- **Evidence:** claim audit claims 11, 12 and 37. Precedent checker P1 cites eryhemato_squamous_disease and lt_vehicle_loan_default_prediction. The domain practitioner notes that Basel and reserve LGD include cures.
- **Remedy:** the mildest consistent fix is a USE-9 rename. The question, `predicted` and the use case become loss severity given a credit event. This is the severity leg of EL = P(liquidation) × severity, as used by rating agencies, CRT pricing and GSE loss reports, and it keeps `direct`. Whichever way issue 1 goes, `Selection Bias` goes on the record and `fit_reason` names the selection, because selection.md keeps the marker in both cases. Without the rename, set `fit="approximate"`. Do not zero-fill cures: the practitioner and P1 both show that option B makes a different, two-regime target.

**2. The target divides by a denominator that is known only at disposition (USE-5, Must; MET-15 and LEAK-41 on a realized denominator)**

- **Problem:** the denominator is `zero_balance_removal_upb`, the balance at removal, which is recorded with the outcome. The prediction-point quantity is `current_upb_at_default` (the EAD), and it differs from the removal balance by more than 1% on 3.8% of rows (claim 5).
- **Effect:** the extremes come from this denominator. The −6.46 row has a removal UPB of $19,655 against $146,100 at default. On the EAD it is −0.87. The 3.72 maximum becomes 1.63, and the full range becomes −1.51 to 3.60 (domain practitioner, gap 3).
- **Second effect:** `MIN_REMOVAL_UPB` drops 12 rows on this disposition-time field, which is a selection on part of the outcome. Its stated range is also wrong: it runs from −0.33, not 5.8 (claim 8).
- **Evidence:**
  - The blind reviewer, without our notes, read the −6.46 value as "impossible".
  - The practitioner states the convention: economic loss per dollar of EAD (12 CFR 217.101, quoted from memory and not verified).
  - MET-15 says: "a realized denominator is part of the label".
- **Remedy:**
  - Set `lgd = actual_loss / current_upb_at_default`, raw and not clipped. This follows minimal preprocessing, and LEAK-26 is not engaged.
  - Drop `MIN_REMOVAL_UPB` and recheck those 12 rows.
  - With the denominator fixed, the clip/winsorise options of issue 2 lose their main motivation.

**3. Before 2014, "not recorded" is shipped as "no" in two flags (LEAK-25, Must)**

- **Problem:** the user guide says `disaster_delinquency_at_default` and `borrower_assistance_plan_at_default` are "Only populated for January 2014 and following periods". `FLAG_FILLS` fills them with "no" and "none" in every year. That is 15,455 rows (81%), all on the train sides, while every test window holds recorded rows only.
- **Effect:** the same value means "unknown" in training and "no" in test.
- **Evidence and precedents:** column auditor problem 1 and precedent checker P3. The same definition already sets MI cancellation to missing before 2015, and prosper_loan_data keeps date-limited fields "missing before, as recorded".
- **Remedy:** apply `FLAG_FILLS` only from `default_month` ≥ 2014-01 and leave the flags missing before. The date rule does not read the label, so this counts as "recovered" under the 2026-10-21 amendment. This is a one-line repair.

**4. The newest training rows are the fast, cheap dispositions, and nothing offsets that (SPLIT-10, Should here, Must under the "train as deployed" rewrite on PR #185; precedents sf_permit_time and fugaku_hpc_job_failure_1m)**

- **Problem:** `label_known_on` without a gap admits a recent default only if it was disposed fast. LGD rises with time to disposition (claim 20: r = 0.33; 0.30 within 6 months, 0.66 at 36-48 months).
- **New measurement:** defaults in the months just before each window. "All" is every such default, valued as read in 2026; "kept" is the part the filter admits.

  | Window | Last 12 months: kept / mean all → kept | Last 24 months: kept / mean all → kept | Last 24 months as share of the train side |
  |---|---|---|---|
  | 2014 | 9.9% / 0.476 → 0.296 | 35.8% / 0.468 → 0.365 | 9.7% |
  | 2016 | 5.7% / 0.475 → 0.333 | 31.0% / 0.477 → 0.387 | 3.3% |
  | 2019 | 4.7% / 0.361 → 0.118 | 24.4% / 0.375 → 0.314 | 1.1% |
  | 2021 | 1.4% / 0.240 → 0.098 | 20.6% / 0.281 → 0.297 | 0.6% |
  | 2022 | 11.0% / 0.284 → 0.028 | 15.8% / 0.254 → 0.103 | 0.3% |

- **What it shows:** SPLIT-10 names this as its trigger: "a selection by the outcome at the release end ... the newest training rows are the fast ones, and a model that sees the time as a number is biased". `default_month` is a feature. The split auditor's truncation test only looked at the test side, at 2014-2018 complete years.
- **Size:** the lean is small in rows (≤1.1% of train for the last 12 months) but large in level (−0.10 to −0.26 in the last 12 months).
- **Remedy (mildest first):**
  1. `gap` of 12 months with the filter kept. This removes the extreme slice at under 1.1% of each train side, so the SPLIT-14 floor is not at risk.
  2. A 24-month gap, as sf_permit_time and fugaku would suggest, with the train shares checked against the floor.
  3. Otherwise, write the measured lean into the splits comment as a recorded exception.

**5. The metric is set by a few rows and ignores dollars (MET-15, Must; MET-1; MET-5 wording; TP-9 noise on small windows)**

- **Problem:** unweighted `rmse` on the raw ratio. The 11-18% of test rows outside [0, 1] carry 46-61% of the dummy's squared error (claim 36). In the 97- and 109-row windows, two rows carry 31-40% of the squared error (task gamer, flaw C).
- **Effect:** the decision quantity of reserves and CRT pricing is a sum of dollar losses, which is MET-15's "a sum over it". Dollar-weighted severity is far below the per-loan mean: 0.15 against 0.27 in 2022 (domain practitioner).
- **Remedy:**
  - After point 2, add `current_upb_at_default` as the metric's row weight. It is a feature, so under MET-15 it needs no sample weight. Declare it as a scoring column.
  - Reword the fallback reason. Baesens et al. call R² "the primary LGD metric" (claim 34 refuted "one among several"). `rmse` stays because the target scale differs (MET-3), and within a fold R² ranks models as RMSE does.
  - Point 2 removes most of the tail without clipping.
  - The small-window noise is a value point, not an exclusion reason. The full Standard Dataset (about 40× the credit events, issue 7) is the real cure, and its cost goes to the curator.

**6. Two columns hold values a refit cannot learn or a coding outside the scale (SPLIT-32, Should; CLEAN-11/12; USE-7)**

- **ELTV:** the 2014-2017 windows train on no value at all, and the newest train side is 96% missing (`splits_feature_missing_in_test`). The same curator dropped lending_club's equivalent fields and kept fremtpl2's (P4). The warning may be accepted only with a recorded decision. Remedy: the curator decides, and the CC line records the fremtpl2 fact, that later windows learn it. Add `Features: Revised Later` as possible, because of the AVM revision quote.
- **Delinquency status at REO acquisition:** coded 999 inside a 3-99 months-past-due column (22 rows). Their default month is already the REO month, so no 90-day snapshot exists for them (column auditor problem 2, blind reviewer concern 3). Remedy: drop the 22, as the definition already drops the 232 code-03 events without a spell.

**7. Metadata and text that are wrong (PROV-9, Must; EV-7; tags)**

- **Source year:** `year="2013"` in the definition and BibTeX, against PROV-9. A growing source takes the year of the pinned release, which is 2026, release 48. The record already has it right (precedent: bondora_p2p_loan_default).
- **Missing tag:** `Target: Revised Later`. Freddie Mac updates disposed losses with trailing expenses and recoveries.
- **Sentences refuted by the claim audit:**
  - HARP: it is "40 of 1,871 pre-HARP loans in the sample, none a credit event or defect", not "none".
  - Null losses: 56 fall in Apr-Jun 2026, 3 in Jul 2026 and 1 in Mar 2026.
  - `MIN_REMOVAL_UPB` range: moot after point 2.
- **Code quality:** `pd.concat(loans, ignore_index=True)` in `_prepare_raw_files`, so `--raw` lineage maps rows correctly (CLEAN).
- **Remedy:** text fixes only.

**Not raised**

- **Task gamer exploit 1 (labels that arrive late):** the kit omits `label_known_on`. The split auditor verified 0 train rows with a loss disclosed at or after the window start (claim 16).
- **Public lookup of rows in Freddie Mac's files:** this is true of any public source, not a defect of this definition.
- **The crisis-heavy train history:** right per SPLIT-20 and SPLIT-21. Cutting it on window scores would be tuning.

**Critic, rebuttal: freddie_mac_single_family_lgd (2026-12-16)**

The advocate and I now agree on almost everything. Both briefs ask for the same fixes:

- the severity rename with `Selection Bias`;
- the denominator changed to the UPB at default, with `MIN_REMOVAL_UPB` dropped;
- the LEAK-25 flag fix;
- the 22 REO-acquisition rows dropped;
- the curator's decision on ELTV, written on the fremtpl2 fact;
- `Target: Revised Later`;
- `year="2026"`;
- the reworded metric reason;
- the wording fixes.

Two disputes remain. On one I concede and on the other I partly concede. Neither stands in the way of shipping once the fixes above are in.

**Advocate 1: no gap beyond the per-row filter. **Conceded on the rule; a note is still asked for.****

- **The rule text.** I checked the advocate's quote. It comes from SPLIT-10 as rewritten on PR #185 (Must, "Train as deployed"): "Training only on the rows whose outcome is known by the window's start ... meets the rule without a further gap."
  - This is the curator's newest stance, and it outranks the sf_permit_time and fugaku precedents (principles, Conflicts).
  - This branch still has the older Should text, which sets a gap "where a measurement shows ... a selection by the outcome at the release end". But PR #185 replaces that text, so I drop my request for a 12-month or 24-month gap.
- **Measurements.** The advocate's measurement and mine agree on the size of the lean. The defaults of the 24 months before each window that train have mean LGD 0.10-0.42, against 0.25-0.47 for the same months read at the cutoff. In the last 12 months the drop is 0.10 to 0.26.
- **Still disputed:** the splits comment says only "no slow, costly disposition still open then trains the model". It does not say what follows from that. The newest training rows are the fast, cheap dispositions, and `default_month` is a feature, which is exactly the bias SPLIT-10's "Why" names.
- **Remedy:** one sentence in the splits comment with the measured lean (2022: 52 of 329 such defaults train, mean 0.10 against 0.25). PR #185 also says "every dataset's review raises its gap", so this goes into the gap issue together with option E. That is EV-7: the definition states what it does.

**My point 5 (the advocate's point 4 is silent on weighting): rmse weighted by UPB at default. **Partly conceded.****

- **What I concede.** MET-15's Must applies to a *realized* denominator. Once the denominator is the UPB at default (my point 2, which the advocate accepts), the denominator is a feature. MET-15 then requires no sample weight and does not force a metric weight.
- MET-15 also says "per loan ... scored unweighted". The practitioner says an unweighted RMSE matches Basel's default-weighted average, and the sibling `lgd` scores unweighted rmse. So unweighted rmse is defensible, and I withdraw it as a condition.
- **What I keep, as a curator option rather than a requirement.** Reserves and CRT pricing act on dollars, and dollar-weighted severity is 0.15 against 0.27 per loan in 2022 (practitioner). Remedy: list "rmse weighted by `current_upb_at_default`" as an option in the metric issue (MET-1, the decision fit), beside the reworded fallback reason.

**The advocate's other points: agreed**

- **2, no leak:** agreed. I raised no leak.
- **3, severity rename, `direct` + `Selection Bias`:** agreed. This was my point 1, mildest remedy.
- **4, raw target, clipping rejected, denominator fixed:** agreed. The advocate concedes my point 2.
- **5, signal and windows:** agreed. The small windows of 97 and 109 rows meet SPLIT-14, and the full Standard Dataset is the later cure.
- **6, provenance and year:** agreed. This was my point 7.
- **7, fixes table:** agreed row by row (my points 3, 6 and 7). The only addition is `pd.concat(..., ignore_index=True)`, listed there as optional.

**Net position**

Ship after these fixes:

1. Severity rename and `Selection Bias`.
2. Denominator = UPB at default, `MIN_REMOVAL_UPB` dropped.
3. Flags missing before 2014-01.
4. Drop the 22 REO-acquisition rows.
5. ELTV decision recorded.
6. `year="2026"` and `Target: Revised Later`.
7. Metric reason reworded, with the dollar weight as an option.
8. A sentence on the train-tail lean in the splits comment.
9. The claim-audit wording fixes.

Nothing is left that argues for exclusion.

</details>

<details><summary>Mediator</summary>

**Mediator: freddie_mac_single_family_lgd (2026-12-16)**

Tier: full panel (claim, column and split auditors, domain practitioner, blind reviewer, task gamer, precedent checker,
advocate and critic with one rebuttal each). SPLIT-10 is read as rewritten on draft PR #185 (Must, "train as
deployed"), Andrej's current stance. Decisive experiment: the target on the balance at default, with and without a
floor, scored on the nine shipped windows (review issue 7).

**Recommendation (judgment record)**

```text
Verdict: ship after changes.
Validity: SEL holds (real US mortgage losses, a regression task); USE-5/USE-8 triggered: the rows are the defaults that
  ended in a credit event, so `fit="direct"` contradicts the definition's own fit_reason; fixed now to `approximate`,
  and the rename to loss severity given a credit event (USE-9, direct) goes to the curator (issue 1); the denominator
  is the balance removed at disposition, recorded with the outcome (USE-5, issue 2); LEAK-10 holds (41 features, all
  origination fields or the loan's own record in the default month; timing tests on 1.46M monthly records found nothing
  later); LEAK-25 triggered, fixed now (disaster and assistance flags missing before 2014); LEAK-24 holds (cut at
  2022-12, 12.5% open, measured tilt about -0.01 to -0.02 on the newest window's mean); SPLIT-9 holds (one row per
  loan, no own-entity link); SPLIT-10 (PR #185) holds: the exact per-row known-by filter (zero-balance month + 3,
  confirmed to the month in the release) meets the rule without a further gap; SPLIT-14/15 hold (9 windows, train
  62-97%, test 97-920 rows); PROV-9 triggered, fixed now (year 2026, the pinned release 48).
Value: TP-2, a real signal: LightGBM 0.366 against 0.438 for the train mean (R2 0.20 mean over windows); no single
  feature close; no_spread flag only.
Quality: text corrections (HARP, null-loss months, MIN_REMOVAL_UPB range, metric reason, splits comment on the
  fast-disposition lean); `ignore_index=True` in the prepare step.
Weighed: source + (the agency's own loss field, rebuilt to the cent on 19,681 losses), use case + (severity leg of
  every mortgage loss model), size - (newest windows 97-109 rows), licence: one note, only the definition ships.
For the curator: 8 issues below; the population/rename (issue 1) and the denominator (issue 2) change the task.
```

**Changes made now (no decision needed; applied to the definition)**

Each follows a Must's own clause or corrects text the data refuted; nothing here was disputed in the panel.

1. **USE-8 (Must): `fit="approximate"`.** As written (LGD at default for reserves and capital, cures included), the
   rows are chosen by an outcome after the prediction point, which `fit_reason` itself says; the panel agreed it
   cannot ship `direct` as written. Drop the code comment "option C of the review"; keep `fit_reason` (it already names
   the selection). Issue 1 may restore `direct` with the rename.
2. **LEAK-25 (Must): the disaster-delinquency and borrower-assistance-plan flags are missing before January 2014.**
   The user guide: "Only populated for January 2014 and following periods"; 15,455 rows (81%), all on train sides,
   read "no"/"none" for "not recorded". The rule's own clause: recovered by a rule that does not read the label.
   In `_clean`, after step 6 (where `default_month` exists):
   ```python
   NOT_RECORDED_BEFORE = {
       "disaster_delinquency_at_default": pd.Timestamp("2014-01-01"),
       "borrower_assistance_plan_at_default": pd.Timestamp("2014-01-01"),
   }
   for column, start in NOT_RECORDED_BEFORE.items():
       df.loc[df["default_month"] < start, column] = np.nan
   ```
   Rewrite the `FLAG_FILLS` docstring ("kept as 'no' until the curator decides" goes) and the "Recording breaks" bullet.
   Matches this definition's own MI-cancellation handling (7 → missing before 2015) and prosper_loan_data. Resolves
   record issue 5 for these two flags.
3. **PROV-9 (Must): `year="2026"`** in `Source` and the BibTeX (`year = {2026}`; keep "First released March 2013;
   loan-level Actual Loss from the July 2016 refresh; General User Guide, release 48" in the note). A source that grows
   over time takes the year of the snapshot we pin (bondora_p2p_loan_default). Clears the record/definition drift.
4. **Record tag `Target: Revised Later`** (a fact, no choice): the user guide's "Actual Loss": trailing expenses or
   recoveries "will be updated in subsequent data refreshes"; and 1,472 credit events lose their loss to a defect
   found later (56% more than 3 months after disposition). Add one sentence on both to the notes (split auditor
   problem 2): past refits saw first-disclosure values; one release cannot size it.
5. **Text corrections (EV-7):**
   - HARP: "40 of the 1,871 HARP loans among the credit events and defects have their pre-HARP loan in the sample;
     none of those is itself a credit event or defect" (claim 23).
   - Null losses: "60 with Actual Loss null (56 disposed April to June 2026, 3 with a zero-balance date in July 2026,
     after the cutoff, 1 in March 2026)" (claim 6).
   - `MIN_REMOVAL_UPB` docstring and comment: "LGD from -0.33 to 657,341" (claim 8); as long as it stays (issue 2).
   - Metric reason: "Baesens et al. 2026 (LGD1) call R2 the primary LGD metric and rank on it, on a target and
     predictions clipped to [0, 1]; our target is not clipped (MET-3), and within a fold R2 ranks models as RMSE does,
     so the fallback rmse." (claim 34).
   - Splits comment: replace "so no slow, costly disposition still open then trains the model" with what the filter
     does and its measured side effect: each train side keeps only losses disclosed before the window; the defaults of
     the last one to two years before a window therefore train only when they were disposed fast and cheaply (2022
     window: the 2020-2021 defaults that train have mean LGD 0.10 against 0.25 for the same months read in 2026; they
     are 0.3-9.7% of each train side), the deployed model's own position (SPLIT-10).
6. **Quality: `pd.concat(loans, ignore_index=True)`** (and the same for `outcomes`) in `_prepare_raw_files`, so raw
   lineage maps rows correctly. No task effect.

Not made now, because they change the task (rows or target) on a ground no rule's own clause forces: the denominator,
`MIN_REMOVAL_UPB`, the rename and the `Selection Bias` marker, dropping the 22 REO-acquisition rows. They are issues
1-3 below, with the panel's agreed recommendation.

**Issues for the curator**

The mediator's eight issues are the review's issues, renumbered: mediator 1 (population) = review issue 2, 2 (denominator) = 7, 3 (default month) = 4, 4 (ELTV) = 6, 5 (horizon) = H, 6 (target scale) = 3, 7 (metric weight) = 8, 8 (sample or full data) = 9; the record's issue 1 (download) is resolved and its issue 5 (date-limited flags) is settled by change 2 below, with the warning it raises as review issue 5. The issue numbers in the sections below are the mediator's.

**Disputed points**

1. **A gap on top of the label filter** (critic, precedent checker P2: sf_permit_time six months, fugaku one day) vs
   none (advocate). Settled by rule: SPLIT-10 on PR #185 (Must, the curator's newest text) says the exact known-by
   filter meets the rule without a further gap; a rule wins over a precedent. The critic conceded; the measured lean
   (newest training rows are the fast ones: 2022 window 0.10 against 0.25) goes into the splits comment (change 5) and
   the H block. Not an issue beyond issue 5.
2. **Dropping `MIN_REMOVAL_UPB`** (advocate and critic agreed) — refuted by the experiment: the EAD target needs its
   own floor ($1,000 at default, 9 rows). Settled by data, carried in issue 2.
3. **"The EAD denominator removes the tail, so clipping loses its reason"** (critic, advocate) — refuted: the
   out-of-range rows still give 51% of the dummy's squared error. Issue 6 stays open.
4. **`Selection Bias` either way** (panel) vs no marker under the rename (mediator, from selection.md's granted-loans
   clause, Andrej 2026-10-15). A reading of the pattern, for the curator in issue 1. Best evidence for the marker:
   selection.md "the marker stays either way" (Lennart, 2026-10-27) when rows are not drawn from the population the
   use case predicts for; against: under severity the use case predicts for liquidated loans, and the label exists
   only for them.
5. **Metric weight** (critic first: MET-15 Must) — conceded by the critic once the denominator is the UPB at default;
   a weighing call (issue 7).

**Task gamer, mapped**

| Exploit / flaw | Rule | New or known | Outcome |
|---|---|---|---|
| 1 Training labels known after the test start (+0.002 / +0.011, sign mixed) | SPLIT-9, SPLIT-10 | known; the kit lacked `loss_known_month`, and the shipped split already applies the filter (0 train rows with a loss disclosed at or after the window start, all 9 splits) | no issue; not an exploit of the shipped split |
| 2 Rows per default month counted over train and test (+0.002, at the noise floor) | LEAK-30 (a statistic over test rows, transductive) | new | carried only by other test rows: no note, no issue |
| A Recency: last 5 years beat all rows (+0.010) | SPLIT-20, SPLIT-21 | known | modelling choice; full history kept (IRB downturn practice) |
| B Heavy tails decide RMSE | MET-1, LEAK-26 | known (record issue 3) | issue 6 |
| C Newest windows 97-109 rows | SPLIT-14, TP-9 | known | issue 8 |
| Public lookup of loans in Freddie Mac's files | any public source | known in kind | not ranked, no issue |

No `Potential leak, kept on purpose:` note exists in the definition; issue 4 A would add the first (ELTV revision).

**Agreed facts**

- 19,141 rows, 41 features, one row per loan; no outcome field among the features; `loss_known_month` split-only.
- Actual Loss rebuilds from its components to the cent on all 19,681 disclosed losses.
- The loss is disclosed at zero-balance month + 3, confirmed in release 48.
- Drop chain 21,213 → 19,141 recounted exactly; windows 97-920 test rows, train 61.7-96.9%.
- Timing tests: loan age, remaining months, rate, cumulative modification cost, servicer and ELTV are as of the
  default month; no value from after it.
- Mean LGD falls from about 0.49 (train sides) to 0.24-0.28 (2020-2022 windows); third-party sales fell from 0.42 to
  0.06-0.15 while REO stayed at 0.47-0.63: a real level shift, plus a small truncation tilt (-0.01 to -0.02).
- No leak found by five agents; best exploit at the noise floor.
- Licence (one note): Freddie Mac terms of 2025-11-03, internal and noncommercial research use, no redistribution of
  data or derived products; only the definition ships.

**Consistency with precedent**

- Followed: lgd (rmse fallback); prosper_loan_data (date-limited fields missing before their start, change 2);
  bondora_p2p_loan_default (year of the pinned snapshot, change 3); sf_permit_time (release-end cut at ~10-12% open);
  mortgage, lgd, lucas_topsoil (licence as a note); chicago_traffic_crashes (`Target: Revised Later`).
- Departs, with the fact: sf_permit_time and fugaku_hpc_job_failure_1m add a gap to the filter; here none, because
  SPLIT-10 as rewritten on PR #185 (2026-12-04) says the exact filter suffices; once #185 lands, those two may deserve a
  look under the new text (not this dataset's item).
- Between two precedents: ELTV sits between lending_club (dropped, no window could learn it) and fremtpl2 (kept, later
  windows learn it); the distinguishing fact for A is that the 2018-2022 train sides hold ELTV values. The curator
  decides (issue 4).
- Granted-loans clause (Andrej, 2026-10-15) against the panel's marker: issue 1.

**Cross-dataset items**

- `fannie_mae_single_family_loan_performance`'s record has year 2013 on the same reasoning PROV-9 rejects here
  (precedent checker); one sibling only, so a note for that record's own review, not a cross item.
- sf_permit_time and fugaku_hpc_job_failure_1m: their added gaps rest on SPLIT-10's older wording; after #185 merges,
  a decision-register pass on SPLIT-10 (principles, "After an amendment") would reopen or reword them. Several
  datasets, so a cross item if the curator wants it.

</details>
