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

## Review

**Outcome:** added as a draft only: definition drafted, not checked: blocked on data. The Freddie Mac sample files need a sign-in to Clarity and were not on the machine, so no dataset check, probe or review panel has run; the definition carries 32 `TODO(verify)` markers, and nothing in it is measured yet.

**Main points:** Download the sample files (issue 1), then settle what the definition had to guess: the population (issue 2), the target's scale (issue 3), the default month (issue 4) and two feature questions (issues 5 and 6). The horizon and the test windows wait for the data: they need the defaults per year and the share still open at the cutoff (`dataset windows` on the built rows), so this review has no horizon block yet.

**Record fields that disagree with the definition:**

- `year`: record `2026`, definition `2013`.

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
     | A | Sample files (implemented) | the definition reads `sample_orig_*.txt` and `sample_perf_*.txt`, 50,000 loans per year | small download; one pass per year; the size Baesens et al.'s 16,002-loan LGD set suggests | a few thousand credit events outside the crisis years |
     | B | Full Standard dataset | quarterly `historical_data_YYYYQn` files, about 49 million loans | every credit event of 27 years; enough rows for every test window | tens of GB; a long monthly join; the definition's file pattern changes |
     | C | Park the dataset | the record waits, no build | no download work now | the LGD task stays without real data |

     Effort: B changes the file pattern and `_prepare_raw_files` to the quarterly files.
   * **Recommendation:** A: the sample files are enough to build and check the task; B stays open if the windows turn out too thin. **Decision:** A, B or C?

   **Notes for the AI:** once the files are in, fill the download description (release, cutoff, file count, sha256), run the dataset check and resolve the `TODO(verify)` markers in order; then the probes, the review panel and a horizon block.

2. **Which defaults are in: only those that ended in a credit event, or every default?**

   * **Problem:**
     - The definition keeps only loans that went 90 days past due and were later disposed of with a loss (a third-party sale, short sale or charge-off, REO sale or whole-loan sale); loans that defaulted and then cured, prepaid or were modified and performed carry no Actual Loss and are left out.
     - At the default month the holder does not know which loans will cure, so the rows are chosen by what happens after the prediction point[^i2leak22].
   * **Effect on the task:** a model trained on credit events only predicts the loss given a disposition, not the loss given default, and overstates the loss of loans that would cure; the holder's reserve and capital LGD includes cures.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Credit events only (implemented) | loans with zero-balance codes 02, 03, 09 or 15 and a disclosed Actual Loss | the publisher's own loss field; the population of Baesens et al.'s LGD1 | rows chosen by the outcome; not what the holder predicts at default |
     | B | Every 90-day default, cures at LGD 0 | adds loans that defaulted and cured, prepaid or performed, with target 0; defaults still open at the cutoff stay out | the loss given default the holder estimates; no selection on the outcome | many exact zeros (a two-regime target); a cure needs a definition (issue 4) |
     | C | As A, with fit `approximate` | rows as A, the task summary names the gap | the loss field as published; the gap stated | the selection stays |

   * **Recommendation:** B: it is the quantity the holder acts on at default; A or C if the cure definition cannot be built cleanly from the monthly records. **Decision:** A, B or C?

   **Notes for the AI:** on B, build the target from `default_outcomes.parquet` (zero-balance codes 01, 16 and loans current again after the spell as 0), set `fit` and `fit_reason`, and check the `Two-Regime Zeros` tag; on C, set `fit="approximate"`.

   [^i2leak22]: **LEAK-22** (Must): a competing event after the prediction point is no reason to drop a row; dropping it selects the cohort on the future. **USE-5** (Must): predict what the actor would act on; check how the label was built before accepting it.

3. **How is the loss scaled into the target?**

   * **Problem:**
     - The target is Actual Loss over the balance removed at disposition, kept as published: below 0 for a sale above the balance and above 1 when expenses and delinquent interest exceed what is recovered.
     - Baesens et al. 2026 clip it to [0, 1] (their LGD1), and the denominator could instead be the balance in the default month, what the holder knows then.
   * **Effect on the task:** a few losses far above 1 on small balances can dominate the root mean squared error; clipping hides them, and a removal balance changed by modifications after the default mixes later events into the ratio.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Raw ratio over the removal balance (implemented) | `actual_loss / zero_balance_removal_upb`, unbounded | the publisher's loss as published | outliers may dominate the score |
     | B | Clip to [0, 1] | as A, then bounded at 0 and 1 | Baesens et al.'s LGD1; the bounds most LGD models use | a cap that hides real losses above the balance[^i3leak26] |
     | C | Winsorise | as A, bounded at percentiles fixed once and documented | keeps the order of the extremes; limits their weight | the percentiles are our choice |
     | D | Denominator: balance in the default month | `actual_loss / current_upb_at_default`, combinable with A, B or C | the exposure at default the holder knows | differs from the publisher's ratio after a modification |

   * **Recommendation:** A with the removal balance until the distribution is measured; then B or C if the share outside [0, 1] is large, and D if the two balances differ often. **Decision:** A, B, C or D (D combines with the others)?

   **Notes for the AI:** report the share below 0 and above 1, the 99th percentile, and how often the removal balance differs from the balance at default by more than 1%; on B or C, document the bound in the notes.

   [^i3leak26]: **LEAK-26** (Must): a target capped at a maximum is dropped at the cap or the cap is documented.

4. **Which month is the default?**

   * **Problem:**
     - The definition dates a default by the start of the loan's last spell of 90 or more days past due before the disposition, so a loan that defaulted, cured and defaulted again is dated by the spell that led to the loss, which the holder knows only in hindsight.
     - Loans that reach a credit event without any 90-day spell (a short sale or third-party sale at under 90 days past due) are dropped, because they have no default month the holder would see.
   * **Effect on the task:** the last spell drops the earlier spells that cured, the same selection as issue 2; the first spell ever dates some losses years before the disposition; dropping the loans without a spell removes the quick, often cheaper sales.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Last 90-day spell before disposition (implemented) | one row per disposed loan, dated at its last spell; no-spell loans dropped | the spell that led to the loss | chosen in hindsight |
     | B | First 90-day spell ever | one row per loan, dated at its first spell | known at that month; no hindsight | far from the disposition for loans that cured in between |
     | C | Basel cure rule | a spell after a cure counts as the same default unless the loan stayed current for a probation period (three months or more under the EBA's guidelines) | the regulatory default definition | a probation length to choose |
     | D | Keep the no-spell credit events | as A, plus loans without a 90-day spell, dated at their last record before disposition | no quick sales lost | a date the holder would not mark as a default |

   * **Recommendation:** C, which fits B of issue 2 (every default, cures at 0); A if issue 2 stays at A. Keep the no-spell loans dropped unless they are a large share. **Decision:** A, B or C, and D or not?

   **Notes for the AI:** count the loans with more than one spell, the months between the first and last spell, and the no-spell credit events by zero-balance code; on C, change `default_state` and take a probation of three months unless Andrej names another.

5. **What about features the source records only from a date on?**

   * **Problem:**
     - The estimated LTV is filled only from April 2017, the disaster-delinquency and borrower-assistance flags from 2014, the MI-cancellation flag from 2015, and VantageScore only for recent originations.
     - The definition fills empty flags as "no" or "none" in every year, so before their start "not recorded" reads as "no"[^i5leak25].
   * **Effect on the task:** a temporal split trains on the crisis defaults, where these columns are empty or "no", and tests on later years where they are filled, so the model meets them in test without having learned them.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep as recorded, empty flags as "no" (implemented) | the columns stay; flags before their start read "no" | no rows lost | "not recorded" mixed with "no" |
     | B | Missing before the start date | the flags stay; before their start they are missing | the recording process stated; nothing invented | still empty in most training years |
     | C | Drop the columns | ELTV, the two flags, MI cancellation and VantageScore leave | one feature set over all years | ELTV is the strongest LGD input known at default |
     | D | Only defaults from April 2017 | every column recorded on every row | a clean feature set | drops the crisis years, most of the credit events |

   * **Recommendation:** B: it keeps ELTV for the years it exists and does not invent "no" where nothing was recorded. **Decision:** A, B, C or D?

   **Notes for the AI:** on B, apply `FLAG_FILLS` only from each flag's first recorded month (read from the data); check `splits_feature_missing_in_test` after the build.

   [^i5leak25]: **LEAK-25** (Must): "no event" mixed with "not recorded" is a censoring bias, kept only when the recording process can be recovered.

6. **Keep the estimated LTV, which later model updates may have revised?**

   * **Problem:**
     - ELTV comes from Freddie Mac's automated valuation model, and the user guide says "Enhancements to our Automated Valuation Model (AVM) may also impact the estimated value of a property over time".
     - Whether a past month's ELTV in a release is the value seen then or a later re-estimate is not stated[^i6split32].
   * **Effect on the task:** a re-estimated ELTV can carry price information from after the default, making the loss easier to predict than at the default month.
   * **Unknown:** whether ELTV values of the same loan-month differ between two releases; comparing two downloads would settle it.
   * **Options:**

     | | Option | What it does | Pro | Con |
     |---|---|---|---|---|
     | A | Keep (implemented) | ELTV in the default month is a feature | the holder's current LTV at default | possibly a later estimate |
     | B | Keep and tag `Features: Revised Later` | as A; the record states the revision | the risk stated | the risk stays in the data |
     | C | Drop ELTV | the column leaves | no revised values | loses the main input known at default |

   * **Recommendation:** B, and C if two releases show past values changed. **Decision:** A, B or C?

   **Notes for the AI:** compare ELTV of the same loan-months in two releases when an older one is at hand; on B add the tag to the record.

   [^i6split32]: **SPLIT-32** (Should): `Features: Revised Later` marks rows rewritten after their date and asks for an as-of check whatever the split. **LEAK-10** (Must): attributes looked up after the outcome are out unless the data shows they did not change.
